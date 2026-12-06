# Triangulated

Area `PaperLib.CategoryTheory.Triangulated` of DeepMind's PaperLib: 41 modules, 1,959 public theorems, 579 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abelianisation` | 24 | Cohomological Functors, Verdier Quotients, and the Abelianisation of a Triangulated Category |
| `CalabiYauOrthogonal` | 49 | Calabi–Yau Orthogonal Decompositions and Adjoint Internal-Hom Intertwining |
| `ClusterTilting` | 58 | Higher Cluster-Tilting Subcategories, $d\mathbb{Z}$-Periodicity, and Keller–Reiten Resolutions |
| `CoTStructure/Basic` | 70 | Co-`t`-Structures, Orthogonal Recovery, Boundedness, and Special Approximation Bijections |
| `CoTStructure/Suspended` | 92 | Suspended Subcategories, Finite Triangulated Resolutions, and Special Approximations |
| `CoefficientLocalization` | 25 | Central Coefficient Torsion and Localization in Pretriangulated Categories |
| `ComplementaryIdempotent` | 75 | Complementary Idempotents in Triangulated Monoidal Categories |
| `Complexity` | 77 | DHKK Complexity, Graded Hom-Finiteness, and Ext-Distance on Triangulated Categories |
| `DerivedCategory/ChainInjectiveModel` | 29 | The Unbounded Injective Model Structure on Cochain and Chain Complexes |
| `DerivedCategory/HomComplex` | 14 | Total Hom-Complex Functoriality, Projective Derivability, and $D^-(\mathcal{A})$ Localization |
| `DerivedCategory/HyperLeftDerived` | 25 | Hyper-Left-Derived Functors and Comparison with Ordinary Left-Derived Functors |
| `Entropy` | 20 | Categorical Entropy of Triangulated Endofunctors |
| `ExtriangulatedK0Bridge/ExtensionClosedK0` | 55 | Extension-Closed Subcategories, Conflation Filtrations, and `K₀` Dimension Bridges |
| `GorensteinShift` | 54 | Categorical Gorenstein Shifts and Tensor-Hom Shift Adjunctions |
| `GorensteinShiftProd` | 10 | Categorical Gorenstein Shifts on Product Categories |
| `GorensteinShiftPullback` | 13 | Categorical Gorenstein Shifts Along Shift Pullbacks |
| `GradedExactSerreInterop/GradedExactRadicalSerrePairingBridge` | 57 | Graded Exact Structures, Categorical Radical Orthogonality, and Serre Pairings |
| `GradedLinearShift` | 51 | Order Topology on Posets, Graded Linear Categories, and Shift Additive Hulls |
| `HigherAngulated` | 70 | $n$-$\Sigma$-Sequences, Morphisms, Weak Isomorphisms, and Identity Shifts |
| `HomotopySingleHom` | 22 | Single-Degree Internal-Hom Bifunctors on the Homotopy Category |
| `Level` | 86 | Inductive Thickenings, Triangulated Level, Opposite Invariance, and Local Endomorphism Rigidity |
| `LinearEquivalence` | 7 | Linear Triangulated Equivalences |
| `NineLemma` | 10 | The 3×3 Lemma and Weak Idempotent Completeness of Pretriangulated Categories |
| `ObjectAdaptedCellular` | 66 | Object-Adapted Cellular Categories and Mixed Derived Categories |
| `PostnikovSplitting` | 48 | Postnikov Truncations and Splitting in Triangulated Categories |
| `ProperTriangle/Basic` | 90 | Proper Classes of Triangles, Octahedral Base Change, and Relative Projectives/Injectives |
| `ProperTriangle/ExactSequence` | 92 | Proper-Class Exact Sequences, Composition of Inflations/Deflations, and Resolutions |
| `ProperTriangle/Gorenstein` | 43 | Relative Gorenstein Projective and Injective Objects in Triangulated Categories |
| `RecollementEquivalence` | 50 | Triangulated Essential Images, Localization–Kernel Equivalences, and Recollement Transfer |
| `RightTriangulated` | 35 | Right Triangulated Categories |
| `Semiorthogonal` | 77 | Semiorthogonal Decompositions, Admissible Subcategories, and Bondal–Kapranov Mutations |
| `SerreFunctor` | 61 | Bondal–Kapranov Serre Functors, Trace Duality, and Fractional Calabi–Yau Categories |
| `ShiftingNumber` | 51 | Shifting Numbers and Legendre–Fenchel Transform of Categorical Entropy |
| `StandardWeightStructure` | 15 | Standard Weight Structure on the Bounded Homotopy Category |
| `StrongGeneration` | 44 | Strong Generators, Permanence, and Finite Ordered Semiorthogonal Decompositions |
| `TorsionTStructure` | 64 | Abelian `ℤ`-Torsion, HRS Tilting, Induced `t`-Structures, and Fracture Detection |
| `TowerVanishing` | 59 | Step-Nilpotent Sequential Towers, Thick Tower-Vanishing Closure, and Torsion Propagation |
| `TriangleFunctor` | 56 | Retract Closure, Functor-Acyclic Kernels, and Distinguished Triangle Functors |
| `TwistedPeriodic` | 78 | Two-Periodic and Twisted Two-Periodic Structures |
| `VerdierQuotient` | 18 | Morphism-Generated Verdier Quotients, Localizing Closures, and Local Objects |
| `WeightStructure` | 19 | Weight Structures (Co-$t$-Structures), Orthogonality, Duality, and Core Filtrations |

### Cohomological Functors, Verdier Quotients, and the Abelianisation of a Triangulated Category

`PaperLib.CategoryTheory.Triangulated.Abelianisation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/Abelianisation.lean) · 24 public theorems · 13 definitions · 869 lines

Following Verdier (`[Ve1996, II.1.2, II.2, & II.3]`) and Freyd (`[Fr1966, §3]`), a covariant functor `F : T ⥤ A` from a pretriangulated category `T` into an abelian category `A` that sends every distinguished triangle `X ⟶ Y ⟶ Z ⟶ X⟦1⟧` to an exact sequence `F X ⟶ F Y ⟶ F Z` is called a *cohomological functor* ($\mathcal{H}\mathit{om}_{\mathrm{coh}}(\mathcal{T}, \mathcal{A})$), represented in Mathlib by the mixin `CategoryTheory.Functor.IsHomological F`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.homologicalFunctor`, `CategoryTheory.HomologicalFunctor`, `CategoryTheory.HomologicalFunctor.of`, `CategoryTheory.HomologicalFunctor.precomp`: bundled cohomological functors and precomposition along triangulated functors.
- `CategoryTheory.Triangulated.Abelianisation`, `CategoryTheory.Triangulated.toAbelianisation`, `CategoryTheory.Triangulated.abelianisationPrecomp`, `CategoryTheory.Triangulated.abelianisationExtend`, `CategoryTheory.Triangulated.abelianisationEquivalence`: the Verdier–Freyd abelianisation, its Yoneda embedding, and its restriction and exact-extension functors.
- `CategoryTheory.Triangulated.homotopyDegreeZeroCohomology`: degree-zero cohomology `H⁰` on `HomotopyCategory AddCommGrpCat.{0} (ComplexShape.up ℤ)` as a bundled cohomological functor.

**Main results**

- `CategoryTheory.Triangulated.instIsHomologicalZero`, `CategoryTheory.Triangulated.instIsHomologicalCompExact`: zero and exact-postcomposition closure of cohomological functors.
- `CategoryTheory.ObjectProperty.trW_isInvertedBy_iff_le_kernel`, `CategoryTheory.HomologicalFunctor.fullyFaithfulPrecompOfIsLocalization`, `CategoryTheory.HomologicalFunctor.essImage_precomp_of_isLocalization`: Verdier's characterization of cohomological functors factoring through a triangulated quotient.
- `CategoryTheory.Triangulated.instAbelianAbelianisation`, `CategoryTheory.Triangulated.instIsHomologicalToAbelianisation`, `CategoryTheory.Triangulated.locallySmall_abelianisation_iff`, `CategoryTheory.Triangulated.preservesFiniteLimits_modExtend_iff_isHomological`, `CategoryTheory.Triangulated.instIsEquivalenceAbelianisationPrecomp`: abelianness of `Abelianisation T`, cohomologicality of `toAbelianisation T`, local `w`-smallness invariance, weak-kernel exactness characterization, and Verdier's universal equivalence.
- `CategoryTheory.Triangulated.not_isZero_homotopyDegreeZeroCohomology_obj`, `CategoryTheory.Triangulated.instNontrivialHomologicalFunctorHomotopyAddCommGrp`, `CategoryTheory.Triangulated.instNontrivialAbelianisationHomotopyAddCommGrp`, `CategoryTheory.Triangulated.instNontrivialExactFunctorAbelianisationHomotopyAddCommGrp`, `CategoryTheory.Triangulated.essImage_homotopyDegreeZeroCohomology_subcategoryAcyclic`: nontriviality and Verdier-descent witnesses on `HomotopyCategory AddCommGrpCat.{0} (ComplexShape.up ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Cohomological functors Hom_coh(T, A), universal Freyd abelianization T -> Mod(T)^{fp}, extension functor, and H^0 on the homotopy category. (10 declarations; Beligiannis 2000; Verdier 1996)
- *theorem, close match* — Verdier localization criterion via homological kernels, full-faithfulness along localizations, and Freyd-Verdier exactness equivalence between abelianization-exact extensions and cohomological functors. (7 declarations; Freyd 1966; Beligiannis 2000; Verdier 1996; Neeman 2001)

**Sources**: [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*; Freyd 1964, *Abelian categories*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Beligiannis 2000](https://doi.org/10.4310/hha.2000.v2.n1.a11), *On the Freyd categories of an additive category*; [Freyd 1966](https://doi.org/10.1007/978-3-642-99902-4_4), *Representations in Abelian Categories*


### Calabi–Yau Orthogonal Decompositions and Adjoint Internal-Hom Intertwining

`PaperLib.CategoryTheory.Triangulated.CalabiYauOrthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/CalabiYauOrthogonal.lean) · 49 public theorems · 10 definitions · 898 lines

Orthogonal decompositions of pretriangulated categories, Calabi–Yau collapse of semiorthogonal decompositions under shift duality or a Bondal–Kapranov Serre functor, a categorical indecomposability criterion from non-vanishing shifted morphisms on direct summands, Yoneda intertwining for adjoint pushforwards of internal-Hom objects, and concrete `[Nontrivial]` witnesses (building on strong-generation theory in `PaperLib.CategoryTheory.Triangulated.StrongGeneration`):

**Main declarations**

- `ObjectProperty.IsOrthogonalPair`, `ObjectProperty.IsTrivialDecomposition`, `ObjectProperty.IsOrthogonalDecomposition`, `ObjectProperty.sodBiprodIso`, `ObjectProperty.IsOrthogonalDecomposition.symm`: orthogonal pairs, triviality, orthogonal decompositions, and biproduct splitting of decomposition triangles.
- `SerreFunctor.hom_eq_zero_iff_shift_of_isCalabiYau`, `ObjectProperty.isOrthogonalPair_of_shift_duality`, `ObjectProperty.isOrthogonalDecomposition_of_shift_duality`, `ObjectProperty.isOrthogonalPair_of_isCalabiYau`, `ObjectProperty.isOrthogonalDecomposition_of_isCalabiYau`, `ObjectProperty.isTrivialDecomposition_of_shift_duality`, `ObjectProperty.isTrivialDecomposition_of_isCalabiYau`: Calabi–Yau collapse and indecomposability transfer.
- `ObjectProperty.isTrivialDecomposition_of_orthogonal_family`, `ObjectProperty.isTrivialDecomposition_of_leftAdmissible_family`: indecomposability from non-vanishing shifted morphisms on retracts of a detecting family.
- `adjointPushforwardIsoOfHomEquiv`, `adjointPushforwardIsoOfEquiv`, `internalHomEquivIso`, `adjointPushforwardInternalHomIso`: Yoneda intertwining for adjoint pushforwards and internal Homs.
- `ObjectProperty.exists_nontrivial_isOrthogonalDecomposition_intHomotopy`, `ObjectProperty.isSemiorthogonalPair_and_not_isOrthogonalPair_derivedInt`, `ObjectProperty.isOrthogonalPair_evenOdd_gradedFGModuleCat_of_isCalabiYau`, `ObjectProperty.boundedDerivedFGModuleCatRat_shift_duality`, `ObjectProperty.isTrivialDecomposition_boundedDerivedFGModuleCatRat`: nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Orthogonal pairs, trivial decompositions, orthogonal decompositions with direct-sum splittings, and adjoint/internal-Hom transport. (6 declarations; Bondal 1990; Bondal & Kapranov 1990; Kuznetsov 2017)
- *theorem, close match* — Two-sided orthogonality forcing vanishing connecting maps and biproduct splitting, symmetry of Calabi-Yau semiorthogonal decompositions, and Bridgeland-type indecomposability criterion. (10 declarations; Bondal 1990; Reiten & Van den Bergh 2002; Kuznetsov 2017; Huybrechts 2006)

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Bondal 1990](https://doi.org/10.1070/im1990v034n01abeh000583), *Representation of associative algebras and coherent sheaves*; [Bondal & Kapranov 1990](https://doi.org/10.1070/im1990v035n03abeh000716), *Representable functors, Serre functors, and mutations*; [Kuznetsov 2017](https://doi.org/10.1515/crelle-2017-0004), *Calabi–Yau and fractional Calabi–Yau categories*; [Reiten & Van den Bergh 2002](https://doi.org/10.1090/s0894-0347-02-00387-9), *Noetherian hereditary abelian categories satisfying Serre duality*


### Higher Cluster-Tilting Subcategories, $d\mathbb{Z}$-Periodicity, and Keller–Reiten Resolutions

`PaperLib.CategoryTheory.Triangulated.ClusterTilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/ClusterTilting.lean) · 58 public theorems · 18 definitions · 1,486 lines

This module develops Iyama's theory of $d$-rigid, $d$-cluster-tilting, and $d\mathbb{Z}$-cluster-tilting object properties ($d \in \mathbb{N}$) in categories with zero morphisms and a $\mathbb{Z}$-shift and in pretriangulated categories, establishing their categorical closure properties, $d$-shift periodicity under $d\mathbb{Z}$-cluster-tilting, Keller–Reiten $(d - 1)$-step resolution towers directly from right shifted-orthogonality, and alternating-sum presentations in the triangulated Grothendieck group `TauCeti.TriangulatedK0`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.ObjectProperty.IsHigherRigid`: $d$-rigidity typeclass requiring $\mathrm{Hom}_{\mathcal{C}}(X, Y[i]) = 0$ for all $X, Y \in \mathcal{P}$ and $1 \le i < d$.
- `PaperLib.CategoryTheory.ObjectProperty.IsClusterTilting`: $d$-cluster-tilting typeclass combining functorial finiteness (`IsFunctoriallyFinite`) with the left and right shifted-orthogonality characterizations of membership in $\mathcal{P}$: $\mathrm{Hom}_{\mathcal{C}}(X, Q[i]) = 0$ and $\mathrm{Hom}_{\mathcal{C}}(Q, X[i]) = 0$ for all $Q \in \mathcal{P}$ and $1 \le i < d$.
- `PaperLib.CategoryTheory.ObjectProperty.IsDZClusterTilting`: $d\mathbb{Z}$-cluster-tilting typeclass extending `IsClusterTilting` with $d$-shift stability `IsStableUnderShiftBy (d : ℤ)`.
- `PaperLib.CategoryTheory.ObjectProperty.ResolutionTower`: bundled $\mathcal{P}$-resolution tower of length $m$ for an object $X$, carrying syzygy objects $Y_0, \dots, Y_m$, $\mathcal{P}$-terms $P_0, \dots, P_m$, and distinguished step triangles $Y_{k+1} \to P_k \to Y_k \to Y_{k+1}[1]$.
- `PaperLib.CategoryTheory.ObjectProperty.kellerReitenTower`: Keller–Reiten $(d - 1)$-step $\mathcal{P}$-resolution tower for an arbitrary object when $2 \le d$.
- `PaperLib.CategoryTheory.ObjectProperty.divCohomologyProp`: object property on `HomotopyCategory A (ComplexShape.up ℤ)` consisting of complexes whose cohomology is concentrated in degrees divisible by $d$ ($H^n(X) = 0$ whenever $d \nmid n$).

**Main results**

- `PaperLib.CategoryTheory.ObjectProperty.isHigherRigid_of_isClusterTilting`, `PaperLib.CategoryTheory.ObjectProperty.isStableUnderRetracts_of_isClusterTilting`, `PaperLib.CategoryTheory.ObjectProperty.isClosedUnderLimitsOfShape_of_isClusterTilting`, `PaperLib.CategoryTheory.ObjectProperty.isClosedUnderColimitsOfShape_of_isClusterTilting`, `PaperLib.CategoryTheory.ObjectProperty.prop_biprod_iff_of_isClusterTilting`: rigidity and closure of $d$-cluster-tilting object properties under zero objects, retracts, limits, colimits, and biproducts.
- `PaperLib.CategoryTheory.ObjectProperty.prop_shift_natCast_iff`, `PaperLib.CategoryTheory.ObjectProperty.prop_shift_neg_natCast_iff`, `PaperLib.CategoryTheory.ObjectProperty.prop_shift_mul_iff`, `PaperLib.CategoryTheory.ObjectProperty.prop_iff_pos_shift_hom_eq_zero`: $d$-shift periodicity $X[k d] \in \mathcal{P} \iff X \in \mathcal{P}$ ($k \in \mathbb{Z}$) and characterization of $d\mathbb{Z}$-cluster-tilting via $\mathrm{Hom}(Q[i], X) = 0$.
- `PaperLib.CategoryTheory.ObjectProperty.nonempty_resolutionTower`, `PaperLib.CategoryTheory.ObjectProperty.exists_distTriang_of_isClusterTilting_two`, `PaperLib.CategoryTheory.ObjectProperty.ResolutionTower.triangulatedK0_of_eq`, `PaperLib.CategoryTheory.ObjectProperty.triangulatedK0_closure_eq_top`: existence of $(d - 1)$-step resolution towers, the alternating-sum formula $[X] = \sum_{k=0}^m (-1)^k [P_k]$ $K_0^{\triangle}(\mathcal{C})$, and generation of $K_0^{\triangle}(\mathcal{C})$ by $\{[Q] \mid Q \in \mathcal{P}\}$.
- `PaperLib.CategoryTheory.ObjectProperty.isDZClusterTilting_divCohomologyProp_of_split`, `PaperLib.CategoryTheory.ObjectProperty.instIsDZClusterTiltingDivCohomologyPropModuleCat`, `PaperLib.CategoryTheory.ObjectProperty.not_isClusterTilting_top_homotopy`, `PaperLib.CategoryTheory.ObjectProperty.exists_kellerReitenTower_homotopy`: positive, negative, resolution-tower, and Grothendieck-group witnesses on `HomotopyCategory (ModuleCat.{v} k) (ComplexShape.up ℤ)` over an arbitrary field `k` and `2 ≤ d`.

**Literature-linked results**

- *theorem, exact match* — d-rigid, d-cluster-tilting, and dℤ-cluster-tilting subcategories together with (d-1)-step Keller-Reiten resolution towers and d-divisible cohomology witness properties on homotopy categories. (6 declarations; Iyama 2006; Keller & Reiten 2006; Koenig & Zhu 2007)
- *theorem, close match* — Rigidity, limit/colimit, and biproduct closure of d-cluster-tilting subcategories; dℤ-cluster-tilting d-shift periodicity and Hom(Q[i], X) = 0 orthogonality; Keller-Reiten (d-1)-step resolution towers and K_0^△ generation; d-divisible cohomology dℤ-cluster-tilting witnesses over arbitrary split abelian categories and arbitrary fields; and a separation witness between d-cluster-tilting and dℤ-cluster-tilting. (15 declarations; Iyama 2006; Keller & Reiten 2006; Koenig & Zhu 2007)

**Sources**: [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Iyama 2006](https://doi.org/10.1016/j.aim.2006.06.002), *Higher-dimensional Auslander–Reiten theory on maximal orthogonal subcategories*; [Keller & Reiten 2006](https://doi.org/10.1016/j.aim.2006.07.013), *Cluster-tilted algebras are Gorenstein and stably Calabi–Yau*; [Koenig & Zhu 2007](https://doi.org/10.1007/s00209-007-0165-9), *From triangulated categories to abelian categories: cluster tilting in a general framework*


### Co-`t`-Structures, Orthogonal Recovery, Boundedness, and Special Approximation Bijections

`PaperLib.CategoryTheory.Triangulated.CoTStructure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/CoTStructure/Basic.lean) · 70 public theorems · 25 definitions · 1,432 lines

This module formalizes Pauksztello–Bondarko co-`t`-structures (`PaperLib.CategoryTheory.Triangulated.CoTStructure`) on pretriangulated categories, Pauksztello's Proposition 2.1 (zero-object containment, Hom-orthogonal recovery formulas, left/right extensionality, suspendedness of the right class, cosuspendedness of the left class), the coheart and its positive-shift Hom-vanishing, shift and opposite-category duality, bounded-above / bounded-below / bounded co-`t`-structures and their characterizations via Wei's shift-union theorem, ambient and full-subcategory equivalences with suspended retract-stable specially covariantly finite subcategories, Bondarko's stupid-truncation co-`t`-structure on homotopy categories of cochain complexes, and concrete `[Nontrivial]` positive and negative separation witnesses on `HomotopyCategory (ModuleCat.{0} ℚ) (.up ℤ)`.

**Main declarations**

- `PaperLib.CategoryTheory.Triangulated.CoTStructure`: Pauksztello–Bondarko co-`t`-structures `(𝒜, ℬ)` on a pretriangulated category `D`.
- `PaperLib.CategoryTheory.Triangulated.CoTStructure.containsZero_left`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.containsZero_right`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.right_eq_rightOrthogonal`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.left_shift_one_eq_leftOrthogonal`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.left_eq`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.ext_right`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.ext_left`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.isSuspended_right`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.isCosuspended_left`: Pauksztello's Proposition 2.1 orthogonal recovery, uniqueness, and suspended/cosuspended closures.
- `PaperLib.CategoryTheory.Triangulated.CoTStructure.coheart`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.coheart_hom_shift_pos_eq_zero`: coheart `𝒜 ⊓ ℬ` and positive-shift Hom-vanishing.
- `PaperLib.CategoryTheory.Triangulated.CoTStructure.shift`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.topZero`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.zeroTop`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.op`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.unop`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.opEquiv`: shift actions, extremal co-`t`-structures, and opposite-category duality.
- `PaperLib.CategoryTheory.Triangulated.CoTStructure.IsBoundedAbove`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.IsBoundedBelow`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.IsBounded`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.isBoundedAbove_iff_exists_iso_shift`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.isBoundedAbove_iff_triangCores_eq_top`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.isBoundedBelow_iff_exists_iso_shift`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.isBoundedBelow_iff_triangRes_eq_top`: boundedness predicates and Wei shift-union / coresolution characterizations.
- `PaperLib.CategoryTheory.Triangulated.CoTStructure.isSpeciallyCovariantlyFiniteIn_top_right`, `PaperLib.CategoryTheory.Triangulated.CoTStructure.ofSpeciallyCovariantlyFinite`, `PaperLib.CategoryTheory.Triangulated.coTStructureEquivSpeciallyCovariantlyFinite`, `PaperLib.CategoryTheory.Triangulated.coTStructureFullSubcategoryEquiv`, `PaperLib.CategoryTheory.Triangulated.boundedAboveCoTStructureFullSubcategoryEquiv`: ambient and full-subcategory equivalences between (bounded-above) co-`t`-structures and suspended retract-stable specially covariantly finite subcategories.
- `PaperLib.HomotopyCategory.bondarkoLeft`, `PaperLib.HomotopyCategory.bondarkoRight`, `PaperLib.HomotopyCategory.bondarkoCoTStructure`, and concrete `[Nontrivial]` and separation theorems on `HomotopyCategory (ModuleCat.{0} ℚ) (.up ℤ)`.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Pauksztello 2008](https://doi.org/10.2478/s11533-008-0003-2), *Compact corigid objects in triangulated categories and co-t-structures*; [Bondarko 2010](https://doi.org/10.1017/is010012005jkt083), *Weight structures vs. t-structures; weight filtrations, spectral sequences, and complexes*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*


### Suspended Subcategories, Finite Triangulated Resolutions, and Special Approximations

`PaperLib.CategoryTheory.Triangulated.CoTStructure.Suspended` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/CoTStructure/Suspended.lean) · 92 public theorems · 10 definitions · 1,488 lines

This module develops the theory of suspended and cosuspended object properties in a pretriangulated category, finite triangulated resolutions and coresolutions (`triangResLE`, `triangCoresLE`, `triangRes`, `triangCores`), Wei's shift-union theorem identifying the finite coresolution hull of a suspended subcategory with its two-sided shift union and proving that it is a triangulated subcategory without appealing to the octahedral axiom, subcategory-relative ordinary and special approximations (`IsCovariantlyFiniteIn`, `IsContravariantlyFiniteIn`, `IsSpeciallyCovariantlyFiniteIn`, `IsSpeciallyContravariantlyFiniteIn`), and Eilenberg's swindle for intersections of suspended subcategories with retract-stable subcategories.

**Main declarations**

- `PaperLib.CategoryTheory.ObjectProperty.IsSuspended`, `PaperLib.CategoryTheory.ObjectProperty.IsCosuspended`: suspended ($\mathcal{W}[1] \subseteq \mathcal{W}$) and cosuspended ($\mathcal{W}[-1] \subseteq \mathcal{W}$) object properties, cone/fiber closure (`IsSuspended.isTriangulatedClosed₃`, `IsCosuspended.isTriangulatedClosed₁`), iterated shifts, binary biproduct closure and summand cancellation (`IsSuspended.of_biprod_left`), and opposite duality (`isSuspended_op_iff`, `isCosuspended_op_iff`).
- `PaperLib.CategoryTheory.ObjectProperty.triangResLE`, `PaperLib.CategoryTheory.ObjectProperty.triangCoresLE`, `PaperLib.CategoryTheory.ObjectProperty.triangRes`, `PaperLib.CategoryTheory.ObjectProperty.triangCores`: finite triangulated resolutions $(\widehat{\mathcal{B}})_n, \widehat{\mathcal{B}}$ and coresolutions $(\widecheck{\mathcal{B}})_n, \widecheck{\mathcal{B}}$, finite-sequence characterizations (`triangResLE_iff_exists_seq`, `triangCoresLE_iff_exists_seq`), monotonicity, binary biproducts, one-sided shift steps, opposite duality, and inclusion in `triangEnvelope`.
- `PaperLib.CategoryTheory.ObjectProperty.triangCoresLE_iff_shift_of_isSuspended`, `PaperLib.CategoryTheory.ObjectProperty.triangCores_iff_exists_shift_int_of_isSuspended`, `PaperLib.CategoryTheory.ObjectProperty.triangCores_iff_exists_obj_shift_iso_of_isSuspended`, `PaperLib.CategoryTheory.ObjectProperty.instIsTriangulatedTriangCoresOfIsSuspended`: Wei's shift-union theorem for suspended subcategories and its cosuspended dual.
- `PaperLib.CategoryTheory.ObjectProperty.IsCovariantlyFiniteIn`, `PaperLib.CategoryTheory.ObjectProperty.IsContravariantlyFiniteIn`, `PaperLib.CategoryTheory.ObjectProperty.IsSpeciallyCovariantlyFiniteIn`, `PaperLib.CategoryTheory.ObjectProperty.IsSpeciallyContravariantlyFiniteIn`: subcategory-relative ordinary and special approximations with factorization and opposite duality.
- `PaperLib.CategoryTheory.ObjectProperty.isStableUnderRetracts_inf_of_isSuspended`: Eilenberg's swindle proving retract stability of $\mathcal{Y} \cap \mathcal{Q}$ when $\mathcal{Y}$ is suspended, $\mathcal{Q}$ is retract-stable, and $\mathcal{Y} \cap \mathcal{Q}$ is closed under countable coproducts.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Auslander & Smalø 1980](https://doi.org/10.1016/0021-8693(80)90113-1), *Preprojective modules over Artin algebras*; [Auslander & Smalø 1981](https://doi.org/10.1016/0021-8693(81)90214-3), *Almost split sequences in subcategories*; [Pauksztello 2008](https://doi.org/10.2478/s11533-008-0003-2), *Compact corigid objects in triangulated categories and co-t-structures*; [Bondarko 2010](https://doi.org/10.1017/is010012005jkt083), *Weight structures vs. t-structures; weight filtrations, spectral sequences, and complexes*


### Central Coefficient Torsion and Localization in Pretriangulated Categories

`PaperLib.CategoryTheory.Triangulated.CoefficientLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/CoefficientLocalization.lean) · 25 public theorems · 3 definitions · 419 lines

This module develops central coefficient torsion, $S$-local objects, and scalar multiplication cone classes in preadditive and pretriangulated categories relative to a multiplicative submonoid `S : Submonoid ℤ`, together with domain-authentic `[Nontrivial]` witnesses on `HomotopyCategory (ModuleCat.{0} ℤ) (.up ℤ)` at `Submonoid.powers (2 : ℤ)`.

**Main declarations**

- `CategoryTheory.ObjectProperty.isStrictlyTorsion`, `CategoryTheory.ObjectProperty.isStrictlyTorsion_mono`, `CategoryTheory.ObjectProperty.isStrictlyTorsion_bot`, `CategoryTheory.ObjectProperty.isLocalCoeff`, `CategoryTheory.ObjectProperty.isLocalCoeff_anti`, `CategoryTheory.ObjectProperty.isLocalCoeff_bot`, `CategoryTheory.ObjectProperty.scalarConeClass`, `CategoryTheory.ObjectProperty.instIsClosedUnderIsomorphismsScalarConeClass`, `CategoryTheory.ObjectProperty.instIsStableUnderShiftScalarConeClass`: central coefficient torsion, $S$-local objects, and shift-stable scalar multiplication cone classes.
- `CategoryTheory.ObjectProperty.sq_zsmul_id_eq_zero_of_distTriang_scalar`, `CategoryTheory.ObjectProperty.scalarConeClass_le_isStrictlyTorsion`, `CategoryTheory.ObjectProperty.exists_retract_scalarConeClass_of_isStrictlyTorsion`, `CategoryTheory.ObjectProperty.retractClosure_scalarConeClass`, `CategoryTheory.ObjectProperty.instIsStableUnderRetractsIsStrictlyTorsion`, `CategoryTheory.ObjectProperty.instIsTriangulatedIsStrictlyTorsion`, `CategoryTheory.ObjectProperty.instIsThickIsStrictlyTorsion`, `CategoryTheory.ObjectProperty.isStrictlyTorsion_biprod_iff`: `s ^ 2`-annihilation of scalar cones, retract-closure identification, and thick triangulated closure of strict $S$-torsion.
- `CategoryTheory.ObjectProperty.isLocalCoeff_iff_rightOrthogonal_scalarConeClass`, `CategoryTheory.ObjectProperty.isLocalCoeff_eq_rightOrthogonal_scalarConeClass`, `CategoryTheory.ObjectProperty.isLocalCoeff_eq_rightOrthogonal_isStrictlyTorsion`, `CategoryTheory.ObjectProperty.instIsStableUnderRetractsIsLocalCoeff`, `CategoryTheory.ObjectProperty.instIsTriangulatedIsLocalCoeff`, `CategoryTheory.ObjectProperty.instIsThickIsLocalCoeff`, `CategoryTheory.ObjectProperty.isLocalCoeff_biprod_iff`: right-orthogonal characterizations and thick triangulated closure of $S$-local objects.
- `HomotopyCategory.isStrictlyTorsion_single_zmod_two`, `HomotopyCategory.not_isStrictlyTorsion_single_int`, `HomotopyCategory.isLocalCoeff_single_rat`, `HomotopyCategory.not_isLocalCoeff_single_int`, `HomotopyCategory.exists_scalarConeClass_powers_two`, `HomotopyCategory.not_scalarConeClass_single_int`: non-vacuity and non-tautology witnesses on `HomotopyCategory (ModuleCat.{0} ℤ) (.up ℤ)` at `Submonoid.powers (2 : ℤ)`.

**Literature-linked results**

- *theorem, close match* — S-torsion objects, S-local objects (invertible scalar multiplication by s in S), and cones of s * id_X morphisms. (3 declarations; Bousfield 1979; Neeman 2001)
- *theorem, close match* — Characterization of S-local objects as right orthogonals to scalar cones and strictly S-torsion objects, retract closure, and concrete homotopy-category witnesses. (9 declarations; Bousfield 1979; Neeman 1992; Neeman 1996)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Bousfield 1979](https://doi.org/10.1016/0040-9383(79)90018-1), *The localization of spectra with respect to homology*; [Neeman 1992](https://doi.org/10.24033/asens.1659), *The connection between the K-theory localization theorem of Thomason, Trobaugh and Yao and the smashing subcategories of Bousfield and Ravenel*; [Neeman 1996](https://doi.org/10.1090/s0894-0347-96-00174-9), *The Grothendieck duality theorem via Bousfield’s techniques and Brown representability*


### Complementary Idempotents in Triangulated Monoidal Categories

`PaperLib.CategoryTheory.Triangulated.ComplementaryIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/ComplementaryIdempotent.lean) · 75 public theorems · 21 definitions · 1,311 lines

Following Hogancamp, Boyarchenko–Drinfeld, and Bergh–Schnürer, this module develops weak idempotents, complementary idempotent pairs, idempotent triangles, Boyarchenko–Drinfeld monoidal structures on two-sided idempotent subcategories `E D E`, Hogancamp shifted orthogonality and endomorphism cohomology, and semiorthogonal decompositions with thick closures and canonical SOD projection isomorphisms induced by complementary endofunctors and triangulated monoidal actions.

**Main declarations**

- `IsWeakIdempotent`, `isWeakIdempotent_iff`, `isWeakIdempotent_tensorUnit`, `IsWeakIdempotent.of_iso`, `leftIdemSubcat`, `rightIdemSubcat`, `twoSidedIdemSubcat`, `twoSidedIdemSubcat_left`, `twoSidedIdemSubcat_right`.
- `IsIdempotentTriangle`, `IsComplementaryIdempotentPair`, `IsIdempotentTriangle.isIdempotentCounit`, `IsIdempotentTriangle.isIdempotentUnit`, `IsComplementaryIdempotentPair.iso_right_of_iso_left`, `IsComplementaryIdempotentPair.iso_left_of_iso_right`, `IsComplementaryIdempotentPair.conjugate`.
- `twoSidedIdemMonoidalOfUnit`, `twoSidedIdemMonoidalOfCounit`.
- `IsComplementaryIdempotentPair.hom_shift_eq_zero`, `IsComplementaryIdempotentPair.hom_eq_zero`, `IsComplementaryIdempotentPair.homSelfAddEquivHomUnit`, `IsComplementaryIdempotentPair.homSelfAddEquivUnitHom`.
- `instIsStableUnderShiftEssImage`, `isSemiorthogonalDecomposition_essImage_of_endofunctor`, `isThick_essImage_left_of_endofunctor`, `isThick_essImage_right_of_endofunctor`, `thickClosure_essImage_left_of_endofunctor`, `thickClosure_essImage_right_of_endofunctor`, `isSemiorthogonalDecomposition_thickClosure_essImage_of_endofunctor`, `sodTriangleIsoOfEndofunctor`, `sodRightProjCompIotaIsoOfEndofunctor`, `sodLeftProjCompIotaIsoOfEndofunctor`, `isSemiorthogonalDecomposition_essImage_of_act`, `isThick_essImage_left_of_act`, `isThick_essImage_right_of_act`, `thickClosure_essImage_left_of_act`, `thickClosure_essImage_right_of_act`, `isSemiorthogonalDecomposition_thickClosure_essImage_of_act`, `sodRightProjCompIotaIsoOfAct`, `sodLeftProjCompIotaIsoOfAct`.
- `isComplementaryIdempotentPair_prod`, `not_isComplementaryIdempotentPair_unit_self`, `exists_nontrivial_compIdemPair_periodicVector_rat`, `exists_nontrivial_compIdem_homotopyCategory_rat`.

**Literature-linked results**

- *theorem, close match* — Weak, open/closed/two-sided idempotent objects, idempotent triangles P -> 1 -> Q -> P[1], and complementary idempotent pairs in monoidal pretriangulated categories. (8 declarations; Boyarchenko & Drinfeld 2013; Hogancamp 2017)
- *theorem, close match* — Equivalence between idempotent triangles and complementary idempotent pairs, idempotent monad/comonad characterization, induced semiorthogonal decompositions, and HomotopyCategory witnesses. (11 declarations; Boyarchenko & Drinfeld 2013; Hogancamp 2017; Bergh & Schnürer 2019)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Boyarchenko & Drinfeld 2013](https://doi.org/10.4171/qt/45), *A duality formalism in the spirit of Grothendieck and Verdier*; [Hogancamp 2017](https://doi.org/10.48550/arxiv.1703.01001), *Idempotents in triangulated monoidal categories*; [Bergh & Schnürer 2019](https://doi.org/10.1016/j.aim.2019.106882), *Conservative descent for semi-orthogonal decompositions*


### DHKK Complexity, Graded Hom-Finiteness, and Ext-Distance on Triangulated Categories

`PaperLib.CategoryTheory.Triangulated.Complexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/Complexity.lean) · 77 public theorems · 24 definitions · 1,476 lines

Flags: 3 formalization caveats

This module develops the Dimitrov–Haiden–Katzarkov–Kontsevich (DHKK) complexity function $\delta_t(E_1, E_2)$ and the Fan–Fu–Ouchi Ext-distance function $\varepsilon_t(E_1, E_2)$ together with the upper and lower Ext-distances $\varepsilon^\pm(E_1, E_2)$ on pretriangulated and triangulated categories.

**Main declarations**

- `CategoryTheory.Triangulated.ExtensionTower`, `ExtensionTower.weight`: finite extension towers $0 \cong A_0 \to A_1 \to \cdots \to A_m \cong E_2 \oplus F$ with shift cones $E_1[n_i]$ and exponential weights $\sum_i e^{n_i t} \in [0, \infty]$.
- `CategoryTheory.Triangulated.complexity`, `CategoryTheory.Triangulated.IsSplitGenerator`: DHKK complexity $\delta_t(E_1, E_2)$ with shift, functorial, triangle-subadditive, and submultiplicative laws, plus split generation ($\delta_t(G, E) < \infty$ for all $E$).
- `CategoryTheory.Triangulated.IsGradHomFinite`, `extSupport`, `extDistance`, `extTopShift`, `extBotShift`: graded $\mathrm{Hom}$-finiteness, Ext-distance $\varepsilon_t(E_1, E_2)$, and maximal/minimal Ext shifts $\varepsilon^\pm(E_1, E_2)$, with log-convexity, sandwich bounds, complexity upper bound, and Serre duality inversion.
- `boundedDerivedRatLine`, `isSplitGenerator_boundedDerivedRatLine`, `isGradHomFinite_boundedDerivedRat`: concrete `[Nontrivial]` witnesses on `DerivedCategory.Bounded (FGModuleCat.{0} ℚ)`.

**Literature-linked results**

- *theorem, exact match* — DHKK extension towers, exponential weight and complexity delta_t(E_1, E_2), split generators, and Fan-Fu-Ouchi Ext-distance epsilon_t and extreme shift invariants. (9 declarations; Dimitrov, Haiden, Katzarkov & Kontsevich 2014; Fan, Fu & Ouchi 2021)
- *theorem, close match* — Triangle inequality and submultiplicativity for DHKK complexity, finiteness criterion for split generators, log-convexity of Ext-distance, Serre symmetry, and Ext-complexity upper bound. (9 declarations; Dimitrov, Haiden, Katzarkov & Kontsevich 2014; Fan, Fu & Ouchi 2021)

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Dimitrov, Haiden, Katzarkov & Kontsevich 2014](https://doi.org/10.1090/conm/621/12421), *Dynamical Systems and Categories*; [Fan, Fu & Ouchi 2021](https://doi.org/10.1016/j.aim.2021.107655), *Categorical polynomial entropy*


### The Unbounded Injective Model Structure on Cochain and Chain Complexes

`PaperLib.CategoryTheory.Triangulated.DerivedCategory.ChainInjectiveModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/DerivedCategory/ChainInjectiveModel.lean) · 29 public theorems · 17 definitions · 981 lines

Let `C` be a Grothendieck abelian category (`IsGrothendieckAbelian.{w} C`). This module constructs the cofibrantly generated unbounded injective Quillen model category structure on both `CochainComplex C ℤ` and `ChainComplex C ℤ`, identifies generating cofibrations and generating trivial cofibrations with `HasSmallObjectArgument.{w}`, connects the localization of `ChainComplex C ℤ` at quasi-isomorphisms to `DerivedCategory C`, and establishes compatibility of the non-negative embedding `ChainComplex C ℕ ⥤ ChainComplex C ℤ` with colimits, cofibrations, weak equivalences, and homology.

**Main definitions**

- `PaperLib.CochainComplex.modelCategoryInjective`: scoped `ModelCategory (CochainComplex C ℤ)` with `generatingCofibrations`, `generatingTrivialCofibrations`, `smallCardinal`, and `universalGen`.
- `PaperLib.ChainComplex.modelCategoryInjective`: transported `ModelCategory (ChainComplex C ℤ)` via `ChainComplex.cochainComplexEquivalence C`, with `generatingCofibrations`, `generatingTrivialCofibrations`, `addCommGrpModelCategory`, and `addCommGrpCochainModelCategory`.
- `PaperLib.ChainComplex.toDerivedCategory`, `PaperLib.DerivedCategory.chainHomologyFunctor`, and `PaperLib.DerivedCategory.toDerivedCategoryCompChainHomologyFunctorIso`: localization of `ChainComplex C ℤ` at quasi-isomorphisms onto `DerivedCategory C`, identifying chain homology in degree $n$ with derived cohomology in degree $-n$.
- `PaperLib.ChainComplex.extendDownNatToDownIntHomologyIso`: canonical identification of degree-$n$ homology for the non-negative extension `ChainComplex C ℕ ⥤ ChainComplex C ℤ`.

**Main results**

- `PaperLib.CategoryTheory.IsGrothendieckAbelian.hasSmallObjectArgument_ofHoms_of_mono`: any `Type w`-indexed family of monomorphisms in a Grothendieck abelian category satisfies `HasSmallObjectArgument.{w}`.
- `PaperLib.CochainComplex.exists_eq_δ_of_homotopy_id_zero`, `PaperLib.CochainComplex.hasLiftingProperty_of_quasiIso_right`, and `PaperLib.CochainComplex.rlp_monomorphisms_eq`: acyclic $K$-injective complexes are contractible, so every $1$-cocycle into them is a coboundary, and right lifting against monomorphisms characterizes trivial fibrations.
- `PaperLib.CochainComplex.modelCategoryInjective.generatingCofibrations_rlp`, `PaperLib.CochainComplex.modelCategoryInjective.generatingTrivialCofibrations_rlp`, `PaperLib.ChainComplex.modelCategoryInjective.fibration_iff`, `PaperLib.ChainComplex.modelCategoryInjective.isFibrant_iff`, `PaperLib.ChainComplex.modelCategoryInjective.generatingCofibrations_rlp`, and `PaperLib.ChainComplex.modelCategoryInjective.generatingTrivialCofibrations_rlp`: lifting characterizations and small-object generation for both unbounded injective model structures.
- `PaperLib.ChainComplex.isLocalization_toDerivedCategory_weakEquivalences`: localization of `ChainComplex C ℤ` at weak equivalences onto `DerivedCategory C`.
- `PaperLib.ComplexShape.Embedding.preservesColimitsOfShape_extendFunctor`, `PaperLib.ComplexShape.Embedding.preservesColimitsOfSize_extendFunctor`, `PaperLib.ChainComplex.cofibration_extendDownNatToDownInt_map`, `PaperLib.ChainComplex.weakEquivalence_extendDownNatToDownInt_map_iff`, `PaperLib.ChainComplex.isZero_extendDownNatToDownInt_X_of_neg`, and `PaperLib.ChainComplex.isZero_extendDownNatToDownInt_homology_of_neg`: colimit, cofibration, weak-equivalence, and homology properties of `ChainComplex C ℕ ⥤ ChainComplex C ℤ`.
- `PaperLib.ChainComplex.exists_fibrant_replacement_intSingleZero_not_nonneg`: existence of fibrant replacements and impossibility of non-negative fibrant replacements for $\mathbb{Z}[0]$ in `AddCommGrpCat.{0}`.

**Literature-linked results**

- *theorem, exact match* — Small object argument for monomorphisms in Grothendieck categories, lifting characterizations of fibrations/fibrant complexes, and derived-category localization. (6 declarations; Hovey 2001; Beke 2000)

**Sources**: [Hovey 1999](https://doi.org/10.1090/surv/063), *Model Categories*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*; [Hovey 2001](https://doi.org/10.1090/s0002-9947-01-02721-0), *Model category structures on chain complexes of sheaves*; [Beke 2000](https://doi.org/10.1017/s0305004100004722), *Sheafifiable homotopy model categories*


### Total Hom-Complex Functoriality, Projective Derivability, and $D^-(\mathcal{A})$ Localization

`PaperLib.CategoryTheory.Triangulated.DerivedCategory.HomComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/DerivedCategory/HomComplex.lean) · 14 public theorems · 15 definitions · 831 lines

This module develops the homological-algebra infrastructure underlying the derived $\mathrm{RHom}$ bifunctor: the bifunctorial action, bounded-below stability, and quasi-isomorphism invariance of `CochainComplex.HomComplex`, the opposite-category duality between bounded-above projective complexes in $\mathcal{A}$ and bounded-below injective complexes in $\mathcal{A}^{\mathrm{op}}$, the projective left derivability structure and bounded-above projective resolutions on `CochainComplex.Minus A`, and the localization universal property of `DerivedCategory.Minus A` (Weibel, *An Introduction to Homological Algebra*, Ch. 10; Kahn–Maltsiniotis, *Structures de dérivabilité*).

**Main definitions**

- `PaperLib.CochainComplex.HomComplex.map`: bifunctorial action of `HomComplex` on morphisms of cochain complexes.
- `PaperLib.CategoryTheory.ProjectiveObject`, `PaperLib.CategoryTheory.ProjectiveObject.ι`, `PaperLib.CategoryTheory.ProjectiveObject.opEquivalenceInjectiveObject`: full subcategory of projective objects and its opposite equivalence with injective objects in $\mathcal{A}^{\mathrm{op}}$.
- `PaperLib.CochainComplex.Minus.opEquivalencePlus`, `PaperLib.CochainComplex.Minus.localizerMorphism`: opposite duality between bounded-above and bounded-below cochain complexes and the projective localizer morphism on `CochainComplex.Minus A`.
- `PaperLib.DerivedCategory.opEquivalence`, `PaperLib.DerivedCategory.opEquivalenceCompQIso`, `PaperLib.DerivedCategory.Minus.Q`, `PaperLib.DerivedCategory.Minus.QCompιIso`, `PaperLib.DerivedCategory.Minus.opEquivalencePlus`: opposite duality of derived categories and the localization functor `CochainComplex.Minus A ⥤ DerivedCategory.Minus A`.

**Main results**

- `PaperLib.CochainComplex.HomComplex.map_f_apply`, `PaperLib.CochainComplex.HomComplex.map_f_apply_v`, `PaperLib.CochainComplex.HomComplex.map_id`, `PaperLib.CochainComplex.HomComplex.map_comp`, `PaperLib.CochainComplex.HomComplex.map_zero_left`, `PaperLib.CochainComplex.HomComplex.map_zero_right`, `PaperLib.CochainComplex.HomComplex.map_add_left`, `PaperLib.CochainComplex.HomComplex.map_add_right`, `PaperLib.CochainComplex.HomComplex.isStrictlyGE_of_isStrictlyLE_of_isStrictlyGE`, `PaperLib.CochainComplex.HomComplex.quasiIso_map`: functoriality, bounded-below stability, and quasi-isomorphism invariance of `HomComplex`.
- `PaperLib.CochainComplex.isStrictlyGE_opEquivalence_obj_iff`, `PaperLib.CochainComplex.isStrictlyLE_opEquivalence_inverse_obj_iff`, `PaperLib.CochainComplex.quasiIso_opEquivalence_map_iff`, `PaperLib.CochainComplex.Minus.instIsLeftDerivabilityStructureLocalizerMorphism`, `PaperLib.CochainComplex.Minus.exists_quasiIso_projective`: projective left derivability structure on `CochainComplex.Minus A` and existence of bounded-above projective resolutions.
- `PaperLib.DerivedCategory.instIsLocalizationOpEquivInvCompQ`, `PaperLib.DerivedCategory.isGE_opEquivalence_obj_iff`, `PaperLib.DerivedCategory.Minus.instIsLocalizationQ`: localization universal property of `DerivedCategory.Minus A`.

**Literature-linked results**

- *theorem, exact match* — Quasi-isomorphism invariance of the total Hom complex and existence of bounded-above projective resolutions. (2 declarations; Weibel 1994; Kahn & Maltsiniotis 2008; Verdier 1996)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Kahn & Maltsiniotis 2008](https://doi.org/10.1016/j.aim.2008.03.010), *Structures de dérivabilité*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*


### Hyper-Left-Derived Functors and Comparison with Ordinary Left-Derived Functors

`PaperLib.CategoryTheory.Triangulated.DerivedCategory.HyperLeftDerived` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/DerivedCategory/HyperLeftDerived.lean) · 25 public theorems · 10 definitions · 787 lines

This module develops the theory of hyper-left-derived functors $\mathbb{L}_i F(X)$ of an additive functor $F : \mathcal{A} \to \mathcal{B}$ between abelian categories evaluated on bounded-below $\mathbb{Z}$-indexed chain complexes $X \in \mathrm{Ch}_{\ge}(\mathcal{A})$ (Weibel, *An Introduction to Homological Algebra*, §5.7 and Exercise 5.7.1):

1. **Extension of complexes and functorial compatibility**: we introduce the canonical embedding `PaperLib.ComplexShape.embeddingDownNatToDownInt` from `ComplexShape.down ℕ` to `ComplexShape.down ℤ` and prove for an arbitrary complex-shape embedding `e : c.Embedding c'` and any functor `F : C ⥤ D` preserving zero morphisms that `F.mapHomologicalComplex` commutes naturally with `e.extendFunctor` (`PaperLib.ComplexShape.Embedding.extendFunctorCompMapIso`).
2. **Bounded-below projective resolutions, existence, and resolution independence**: we define bounded-below chain complexes (`PaperLib.ChainComplex.IsBoundedBelow`) and bounded-below projective resolutions (`PaperLib.ChainComplex.BoundedBelowProjectiveResolution`). Using the equivalence `ChainComplex.cochainComplexEquivalence` with bounded-above cochain complexes and the $K$-projective machinery of Mathlib and `PaperLib.CategoryTheory.Triangulated.DerivedCategory.HomComplex`, we prove:
- every bounded-below chain complex in an abelian category with enough projectives admits a bounded-below projective resolution (`PaperLib.ChainComplex.exists_boundedBelow_projective_resolution`);
- any two bounded-below projective resolutions of the same chain complex are homotopy equivalent (`PaperLib.ChainComplex.BoundedBelowProjectiveResolution.nonempty_homotopyEquiv`), so the hyper-left-derived objects $\mathbb{L}_i F(X) = H_i(F(P_\bullet))$ are independent of the choice of resolution up to isomorphism (`PaperLib.ChainComplex.BoundedBelowProjectiveResolution.nonempty_hyperLeftDerivedObj_iso`).
3. **Single-degree comparison with ordinary left-derived functors** (Weibel, Exercise 5.7.1): extending an ordinary `ProjectiveResolution A` along `embeddingDownNatToDownInt` produces a canonical bounded-below projective resolution of the single complex $A[0]$. Combining this explicit construction with resolution independence shows that for **every** bounded-below projective resolution $P$ of $A[0]$, we have $\mathbb{L}_i F(A[0]) \cong (L_i F)(A)$ for every $i \in \mathbb{N}$, $\mathbb{L}_i F(A[0]) \cong 0$ for every $i < 0$, and $\mathbb{L}_0 F(A[0]) \cong F(A)$ whenever $F$ is right exact (`[PreservesFiniteColimits F]`).
4. **Boundedness witness on `ModuleCat.{0} ℤ`**: the constant chain complex with $\mathbb{Z}$ in every degree fails `PaperLib.ChainComplex.IsBoundedBelow`.

**Main definitions**

- `PaperLib.ComplexShape.embeddingDownNatToDownInt`: embedding of `down ℕ` into `down ℤ` sending `n ↦ n`.
- `PaperLib.HomologicalComplex.mapExtendXIso`, `PaperLib.HomologicalComplex.mapExtendIso`, and `PaperLib.ComplexShape.Embedding.extendFunctorCompMapIso`: natural commutation of `F.mapHomologicalComplex` with `e.extendFunctor`.
- `PaperLib.ChainComplex.IsBoundedBelow`: bounded-below `ℤ`-indexed chain complexes.
- `PaperLib.ChainComplex.BoundedBelowProjectiveResolution` and `PaperLib.ChainComplex.BoundedBelowProjectiveResolution.hyperLeftDerivedObj`: bounded-below projective resolutions and hyper-left-derived objects.
- `PaperLib.CategoryTheory.ProjectiveResolution.toBoundedBelow` and `PaperLib.CategoryTheory.ProjectiveResolution.toBoundedBelowHyperLeftDerivedObjIso`: canonical bounded-below projective resolution of a degree-zero complex and comparison isomorphism.

**Main results**

- `PaperLib.ChainComplex.isBoundedBelow_iff`, `PaperLib.ChainComplex.isBoundedBelow_iff_isStrictlyLE_cochainComplexEquivalence`, `PaperLib.ChainComplex.isBoundedBelow_single`, and `PaperLib.ChainComplex.isBoundedBelow_extend_embeddingDownNatToDownInt`: characterizations and basic examples of bounded-below chain complexes.
- `PaperLib.ChainComplex.exists_boundedBelow_projective_resolution`, `PaperLib.ChainComplex.BoundedBelowProjectiveResolution.nonempty_homotopyEquiv`, and `PaperLib.ChainComplex.BoundedBelowProjectiveResolution.nonempty_hyperLeftDerivedObj_iso`: existence and resolution independence of hyper-left-derived objects.
- In namespace `PaperLib.ChainComplex.BoundedBelowProjectiveResolution`: `nonempty_hyperLeftDerivedObj_single_zero_iso_leftDerived`, `isZero_hyperLeftDerivedObj_single_zero_of_neg`, and `nonempty_hyperLeftDerivedObj_single_zero_zero_iso`, together with `PaperLib.CategoryTheory.hyperLeftDerived_single_zero_iso_leftDerived`: comparison between hyper-left-derived functors on a degree-zero complex and ordinary left-derived functors.
- `PaperLib.CategoryTheory.not_isBoundedBelow_const_int`: negative witness on `ModuleCat.{0} ℤ`.

**Literature-linked results**

- *theorem, exact match* — Existence and homotopy uniqueness of bounded-below projective resolutions, independence of hyper-left-derived objects, and agreement with classical left derived functors on complexes concentrated in degree 0. (4 declarations; Weibel 1994; Cartan & Eilenberg 1956)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Cartan & Eilenberg 1956, *Homological algebra*


### Categorical Entropy of Triangulated Endofunctors

`PaperLib.CategoryTheory.Triangulated.Entropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/Entropy.lean) · 20 public theorems · 3 definitions · 620 lines

Flags: 1 formalization caveat

Dimitrov–Haiden–Katzarkov–Kontsevich (DHKK) categorical entropy $h_t(F)$ on `Pretriangulated` / `IsTriangulated` categories: Ext-complexity lower bounds and transfer across split generators, non-virtually-zero endofunctors, Fekete subadditive convergence, the Ext-distance asymptotic formula, generator independence, convexity in $t \in \mathbb{R}$, nonnegativity at $t = 0$, and linear upper growth bounds.

**Main declarations**

- `HasExtComplexityLowerBound`, `hasExtComplexityLowerBound_def`, `hasExtComplexityLowerBound_iff`, `HasExtComplexityLowerBound.of_isSplitGenerator`, `extDistance_triangle_left_le`, `extDistance_le_biprod_left_arg`, `extDistance_le_complexity_neg_mul`, `extDistance_pos_of_lowerBound`, `complexity_toReal_pos_of_lowerBound`.
- `IsNotVirtuallyZero`, `isNotVirtuallyZero_def`, `isNotVirtuallyZero_iff`, `not_isZero_iter_of_isSplitGenerator`.
- `categoricalEntropy`, `categoricalEntropy_def`, `categoricalEntropy_zero_obj`, `tendsto_categoricalEntropy`, `tendsto_log_extDistance_div_categoricalEntropy`, `categoricalEntropy_eq_of_isSplitGenerator`, `convexOn_categoricalEntropy`, `categoricalEntropy_zero_nonneg`, `exists_linear_upper_bound_categoricalEntropy`.
- Concrete `[Nontrivial]` witness `categoricalEntropy_shiftFunctor_boundedDerivedRat` on `DerivedCategory.Bounded (FGModuleCat.{0} ℚ)`.

**Literature-linked results**

- *theorem, exact match* — DHKK categorical entropy h_t(F), Ext-complexity lower bound condition, and non-virtually-zero endofunctors. (3 declarations; Dimitrov, Haiden, Katzarkov & Kontsevich 2014; Fan, Fu & Ouchi 2021)
- *theorem, exact match* — Fekete subadditive convergence of categorical entropy, Ext-distance asymptotic formula, split-generator independence, convexity and nonnegativity at t=0, and exact entropy of shift functors. (9 declarations; Dimitrov, Haiden, Katzarkov & Kontsevich 2014; Fan, Fu & Ouchi 2021; Kikuta & Takahashi 2017)

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Dimitrov, Haiden, Katzarkov & Kontsevich 2014](https://doi.org/10.1090/conm/621/12421), *Dynamical Systems and Categories*; [Fan, Fu & Ouchi 2021](https://doi.org/10.1016/j.aim.2021.107655), *Categorical polynomial entropy*; [Kikuta & Takahashi 2017](https://doi.org/10.1093/imrn/rnx131), *On the Categorical Entropy and the Topological Entropy*


### Extension-Closed Subcategories, Conflation Filtrations, and `K₀` Dimension Bridges

`PaperLib.CategoryTheory.Triangulated.ExtriangulatedK0Bridge.ExtensionClosedK0` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/ExtriangulatedK0Bridge/ExtensionClosedK0.lean) · 55 public theorems · 16 definitions · 1,165 lines

This module bridges extension-closed full subcategories between Quillen exact structures (`TauCeti.ExactStructure.IsExtensionClosed`, `TauCeti.ExactStructure.fullSubcategory`) and extriangulated structures (`CategoryTheory.ExtriangulatedStructure.IsExtensionClosed`, `restrictToExtensionClosedOfBiproducts`), develops the induced `ExactK0` inclusion homomorphism `extensionClosed_exactK0Hom` and conflation-filtration invariance (including Jordan--Hölder multiplicities), and provides concrete finite-dimensional vector-space `K₀` isomorphism and even-dimension witnesses.

**Main declarations**

- `CategoryTheory.ConflationK0Interop.isExtensionClosed_exact_iff_extriangulated`: equivalence between Quillen and extriangulated extension closure for `ofExactStructure E`.
- `CategoryTheory.ConflationK0Interop.ofExactStructure_fullSubcategory_isConflation_iff_restrict`: identification of conflations of `ofExactStructure (E.fullSubcategory P hP)` with restricted extriangulated conflations.
- `CategoryTheory.ConflationK0Interop.extensionClosed_exactK0Hom`: induced homomorphism `TauCeti.ExactK0 (E.fullSubcategory P hP) →+ TauCeti.ExactK0 E` together with inclusion monotonicity, naturality, surjectivity, and Euler-lift compatibility.
- `CategoryTheory.ConflationK0Interop.ConflationFiltration`: finite conflation filtrations with extension-closed inheritance, `ExactK0` graded-piece decomposition, Jordan--Hölder filtration invariance, and multiplicity additivity via `TauCeti.jordanHolderCoordinate`.
- `CategoryTheory.ConflationK0Interop.fgModuleCatAbelianExactK0EquivInt`, `CategoryTheory.ConflationK0Interop.evenDimProperty`: explicit dimension isomorphisms and strictly intermediate extension-closed subcategory witnesses over fields.

**Literature-linked results**

- *theorem, close match* — Restricted exact structures on extension-closed subcategories, universal K_0 homomorphisms, finite conflation filtrations, and concrete K_0(Mod_Q^{fd}) ≅ Z identifications. (6 declarations; Nakaoka & Palu 2019; Liu & Nakaoka 2019; Bühler 2010; Quillen 1973)
- *theorem, close match* — Extension-closed exact subcategories of extriangulated categories, additive invariants and K_0 additivity along conflation filtrations, Jordan-Hölder invariance, and non-splitting extension-closed K_0 witness. (8 declarations; Bühler 2010; Nakaoka & Palu 2019; Quillen 1973; Enomoto 2021)

**Sources**: Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Nakaoka & Palu 2019](https://arxiv.org/abs/1605.05607), *Extriangulated categories, Hovey twin cotorsion pairs and model structures*; [Liu & Nakaoka 2019](https://doi.org/10.1016/j.jalgebra.2019.03.005), *Hearts of twin cotorsion pairs on extriangulated categories*; [Bühler 2010](https://doi.org/10.1016/j.exmath.2009.04.004), *Exact categories*; [Quillen 1973](https://doi.org/10.1007/bfb0067053), *Higher algebraic K-theory: I*; [Enomoto 2021](https://doi.org/10.1016/j.aim.2021.108167), *The Jordan-Hölder property and Grothendieck monoids of exact categories*


### Categorical Gorenstein Shifts and Tensor-Hom Shift Adjunctions

`PaperLib.CategoryTheory.Triangulated.GorensteinShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/GorensteinShift.lean) · 54 public theorems · 10 definitions · 659 lines

This module develops categorical Gorenstein and relative Gorenstein shift predicates in a category equipped with a shift by an additive monoid or additive group `A` and internal-Hom bifunctors `Cᵒᵖ ⥤ C ⥤ C`. We establish zero-shift characterizations, invariance under object and bifunctor isomorphisms, transport and reflection along shift-commuting functors, zero-object reflection and shift uniqueness over additive groups, tensor-Hom shift transport isomorphisms, and relative Gorenstein shift descent and ascent. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.IsRelativelyGorensteinOfShift`, `PaperLib.CategoryTheory.IsRelativelyGorenstein`, `PaperLib.CategoryTheory.IsGorensteinOfShift`, `PaperLib.CategoryTheory.IsGorenstein`: categorical relative Gorenstein and Gorenstein shift predicates, together with isomorphism and shift extractors `.iso` and `.shift`.
- `PaperLib.CategoryTheory.relGorensteinHomIso`, `PaperLib.CategoryTheory.relGorensteinShiftIso`: tensor-Hom adjunction isomorphism and relative Gorenstein shift transport isomorphism.

**Main results**

- `PaperLib.CategoryTheory.isRelativelyGorensteinOfShift_zero_iff`, `PaperLib.CategoryTheory.isGorensteinOfShift_zero_iff`: zero-shift characterizations.
- `PaperLib.CategoryTheory.isRelativelyGorensteinOfShift_congr`, `PaperLib.CategoryTheory.isRelativelyGorensteinOfShift_congr_natIso`, `PaperLib.CategoryTheory.isRelativelyGorensteinOfShift_map_iff`: invariance under object and bifunctor isomorphisms and functoriality along shift-commuting functors.
- `PaperLib.CategoryTheory.IsRelativelyGorensteinOfShift.isZero_of_isZero`, `PaperLib.CategoryTheory.not_isRelativelyGorensteinOfShift_of_isZero`, `PaperLib.CategoryTheory.IsRelativelyGorensteinOfShift.eq_of_shift_iso_self`, `PaperLib.CategoryTheory.existsUnique_shift_of_isRelativelyGorenstein`: zero-object reflection and uniqueness of Gorenstein shifts over an additive group.
- `PaperLib.CategoryTheory.isGorensteinOfShift_of_isRelativelyGorensteinOfShift`, `PaperLib.CategoryTheory.isRelativelyGorensteinOfShift_of_isGorensteinOfShift`, `PaperLib.CategoryTheory.isGorensteinOfShift_iff_of_isRelativelyGorensteinOfShift`, `PaperLib.CategoryTheory.isGorenstein_iff_of_isRelativelyGorensteinOfShift`: relative Gorenstein shift descent over additive monoids and full ascent/descent equivalence over additive groups.

**Sources**: [Hartshorne 1966](https://doi.org/10.1007/bfb0080482), *Residues and Duality*; [Conrad 2000](https://doi.org/10.1007/b75857), *Grothendieck Duality and Base Change*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Dwyer, Greenlees & Iyengar 2006](https://doi.org/10.1016/j.aim.2005.11.004), *Duality in algebra and topology*; [Avramov & Foxby 1997](https://doi.org/10.1112/s0024611597000348), *Ring Homomorphisms and Finite Gorenstein Dimension*


### Categorical Gorenstein Shifts on Product Categories

`PaperLib.CategoryTheory.Triangulated.GorensteinShiftProd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/GorensteinShiftProd.lean) · 10 public theorems · 1 definitions · 193 lines

This module defines the coordinatewise internal-Hom bifunctor `PaperLib.CategoryTheory.prodHomBifunctor` on a product category `C × D` and characterizes categorical Gorenstein and relative Gorenstein shifts with respect to the componentwise `A`-shift from `TauCeti.CategoryTheory.Shift.Prod`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.prodHomBifunctor`: componentwise internal-Hom bifunctor on `C × D`, equipped with unfolding lemma `PaperLib.CategoryTheory.prodHomBifunctor_def` and `@[simp, grind =]` evaluation lemmas `PaperLib.CategoryTheory.prodHomBifunctor_obj_obj`, `PaperLib.CategoryTheory.prodHomBifunctor_obj_map`, and `PaperLib.CategoryTheory.prodHomBifunctor_map_app`.

**Main results**

- `PaperLib.CategoryTheory.isRelativelyGorensteinOfShift_prodHomBifunctor_iff`, `PaperLib.CategoryTheory.isGorensteinOfShift_prodHomBifunctor_iff`: shift-indexed Gorenstein equivalences on `C × D` under `prodHomBifunctor`.
- `PaperLib.CategoryTheory.isRelativelyGorenstein_prodHomBifunctor_iff`, `PaperLib.CategoryTheory.isGorenstein_prodHomBifunctor_iff`: common-shift existential characterizations of Gorenstein and relative Gorenstein properties on `C × D`.
- `PaperLib.CategoryTheory.IsRelativelyGorenstein.of_prodHomBifunctor`, `PaperLib.CategoryTheory.IsGorenstein.of_prodHomBifunctor`: coordinate descent of Gorenstein and relative Gorenstein properties from `C × D` to `C` and `D`.

**Literature-linked results**

- *theorem, broader than source* — Componentwise internal-Hom bifunctor on product shift categories C × D. (1 declaration; Christensen 2000; Beligiannis & Reiten 2007)
- *theorem, broader than source* — Componentwise characterizations of relative Gorenstein and Gorenstein shifts on product categories C × D under prodHomBifunctor. (6 declarations; Christensen 2000; Beligiannis & Reiten 2007)

**Sources**: [Christensen 2000](https://doi.org/10.1007/bfb0103980), *Gorenstein Dimensions*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Beligiannis & Reiten 2007](https://doi.org/10.1090/memo/0883), *Homological and homotopical aspects of torsion theories*


### Categorical Gorenstein Shifts Along Shift Pullbacks

`PaperLib.CategoryTheory.Triangulated.GorensteinShiftPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/GorensteinShiftPullback.lean) · 13 public theorems · 1 definitions · 211 lines

This module transfers internal-Hom bifunctors and categorical Gorenstein and relative Gorenstein shift predicates along `CategoryTheory.PullbackShift C φ` for an additive monoid homomorphism `φ : A →+ B`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.pullbackShiftHomBifunctor`: internal-Hom bifunctor transported to `PullbackShift C φ`, equipped with `@[simp, grind =]` evaluation lemmas `PaperLib.CategoryTheory.pullbackShiftHomBifunctor_obj_obj`, `PaperLib.CategoryTheory.pullbackShiftHomBifunctor_obj_map`, and `PaperLib.CategoryTheory.pullbackShiftHomBifunctor_map_app`.

**Main results**

- `PaperLib.CategoryTheory.isRelativelyGorensteinOfShift_pullbackShift_iff`, `PaperLib.CategoryTheory.isGorensteinOfShift_pullbackShift_iff`: shift-indexed Gorenstein equivalences on `PullbackShift C φ` at shift `a : A` versus `φ a : B`.
- `PaperLib.CategoryTheory.isRelativelyGorenstein_pullbackShift_iff`, `PaperLib.CategoryTheory.isGorenstein_pullbackShift_iff`, `PaperLib.CategoryTheory.isRelativelyGorenstein_of_pullbackShift`, `PaperLib.CategoryTheory.isGorenstein_of_pullbackShift`: existential characterizations and descent of unindexed Gorenstein properties along arbitrary `φ : A →+ B`.
- `PaperLib.CategoryTheory.isRelativelyGorenstein_pullbackShift_iff_of_surjective`, `PaperLib.CategoryTheory.isGorenstein_pullbackShift_iff_of_surjective`: unindexed Gorenstein equivalences when `φ : A →+ B` is surjective.
- `PaperLib.CategoryTheory.not_isRelativelyGorenstein_pullbackShift_of_not_mem_range`, `PaperLib.CategoryTheory.not_isGorenstein_pullbackShift_of_not_mem_range`: sharpness obstructions showing surjectivity cannot be dropped in general over an additive group `B`.

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*


### Graded Exact Structures, Categorical Radical Orthogonality, and Serre Pairings

`PaperLib.CategoryTheory.Triangulated.GradedExactSerreInterop.GradedExactRadicalSerrePairingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/GradedExactSerreInterop/GradedExactRadicalSerrePairingBridge.lean) · 57 public theorems · 18 definitions · 911 lines

This module bridges natural-isomorphism transport of Bondal–Kapranov Serre pairings, Serre orthogonality of two-sided morphism ideals and the categorical Jacobson radical, quotient descent with bilateral nondegeneracy over a field, graded exact structures driven by Serre autoequivalences, and concrete computations on dual numbers and finitely generated modules.

**Main declarations**

- `serreOrthogonal`, `radicalOrthogonal`, `serrePairing_radicalOrthogonal_traceZero`
- `serrePairingQuotientLinearEquiv`, `serrePairing_quotientDescent_nondegenerate`
- `serreFunctorGradedExactSplit`, `serreFunctorGradedExactAbelian`, `gradedExact_splitToAbelian_refinement`
- `dualNumberSerrePairing`, `radicalOrthogonal_dualNumber_eq`

**Literature-linked results**

- *theorem, close match* — Serre trace orthogonals, Jacobson radical trace orthogonals, quotient descent linear equivalences, graded exact structures under Serre functors, and dual-number Frobenius Serre pairing. (8 declarations; Bondal & Kapranov 1990; Reiten & Van den Bergh 2002; Kelly 1964; Bühler 2010)
- *theorem, close match* — Compatibility of Jacobson radical ideals with Serre pairings, trace-orthogonality under nilpotent radical square J^2 = 0, nondegenerate quotient descent, and dual-number Frobenius witnesses. (9 declarations; Kelly 1964; Bondal & Kapranov 1990; Reiten & Van den Bergh 2002; Bühler 2010)

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Bondal & Kapranov 1990](https://doi.org/10.1070/im1990v035n03abeh000716), *Representable functors, Serre functors, and mutations*; [Reiten & Van den Bergh 2002](https://doi.org/10.1090/s0894-0347-02-00387-9), *Noetherian hereditary abelian categories satisfying Serre duality*; [Kelly 1964](https://doi.org/10.1017/s1446788700024071), *On the radical of a category*; [Bühler 2010](https://doi.org/10.1016/j.exmath.2009.04.004), *Exact categories*


### Order Topology on Posets, Graded Linear Categories, and Shift Additive Hulls

`PaperLib.CategoryTheory.Triangulated.GradedLinearShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/GradedLinearShift.lean) · 51 public theorems · 12 definitions · 1,041 lines

This module develops two foundational components used in stratified and cellular category theory:

1. **Order topology on a poset**: For a partially ordered set `(Λ, ≤)`, order-closed (`IsOrderClosed`, lower sets), order-open (`IsOrderOpen`, upper sets), order-locally closed (`IsOrderLocallyClosed`), and order-closure (`orderClosure`) predicates, together with lattice properties and the canonical closed-difference decomposition `I = orderClosure I \ (orderClosure I \ I)`.
2. **Graded linear categories, shift categories, and additive hulls**: `GradedLinearCategory` packages a `ℤ`-grading on Hom spaces of an `R`-linear category compatible with composition and a `ℤ`-graded commutative ring `𝒜`. The shift category `ShiftObj 𝒜 C` (objects `X(n)` with degree `m - n` homogeneous morphisms) carries `Category`, `Preadditive`, and `HasShift ... ℤ`. Any additive `ℤ`-shift on a preadditive category `D` lifts to `Mat_ D` (`matHasShift`); in particular, the additive hull `GradedAdditiveHull 𝒜 C := Mat_ (ShiftObj 𝒜 C)` carries finite biproducts and an internal `ℤ`-shift.

**Main declarations**

- `CategoryTheory.IsOrderClosed`, `CategoryTheory.IsOrderOpen`, `CategoryTheory.IsOrderLocallyClosed`, `CategoryTheory.orderClosure`, `CategoryTheory.isOrderLocallyClosed_iff_sdiff_closed`.
- `CategoryTheory.GradedLinearCategory`, `CategoryTheory.ShiftObj`, `CategoryTheory.ShiftObj.Hom`, `CategoryTheory.ShiftObj.shiftEndo`, `CategoryTheory.ShiftObj.instHasShift`.
- `CategoryTheory.matHasShift`, `CategoryTheory.GradedAdditiveHull`, `CategoryTheory.GradedAdditiveHull.embedding`, `CategoryTheory.GradedAdditiveHull.ofObj`, `CategoryTheory.GradedAdditiveHull.instHasShift`.

**Literature-linked results**

- *theorem, exact match* — Alexandrov/order topology on posets, Z-graded R-linear categories, shift category ShiftObj A C, and additive matrix hull GradedAdditiveHull = Mat_(ShiftObj). (11 declarations; Davey & Priestley 2002; Elias & Lauda 2015; Achar, Makisumi, Riche & Williamson 2018)
- *theorem, close match* — Characterization of order-locally-closed poset intervals as differences of closed lower sets I = cl(I) \ (cl(I) \ I) and graded matrix shift laws. (7 declarations; Davey & Priestley 2002; Elias & Lauda 2015; Achar, Makisumi, Riche & Williamson 2018)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Elias & Lauda 2015](https://doi.org/10.1016/j.jalgebra.2015.11.028), *Trace decategorification of the Hecke category*; [Achar, Makisumi, Riche & Williamson 2018](https://doi.org/10.1090/jams/905), *Koszul duality for Kac–Moody groups and characters of tilting modules*


### $n$-$\Sigma$-Sequences, Morphisms, Weak Isomorphisms, and Identity Shifts

`PaperLib.CategoryTheory.Triangulated.HigherAngulated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/HigherAngulated.lean) · 70 public theorems · 23 definitions · 921 lines

This module develops the category of Geiss–Keller–Oppermann $n$-$\Sigma$-sequences (`PaperLib.CategoryTheory.HigherAngulated.NAngle`) in categories equipped with a $\mathbb{Z}$-shift:

1. **$n$-$\Sigma$-sequences and morphisms**: objects `NAngle C n`, raw morphism commutativity `IsNAngleMorphism`, bundled morphisms `NAngleMorphism`, weak isomorphisms `NAngleMorphism.IsWeakIso`, the category instance `NAngle.instCategory`, and object evaluation functors `NAngle.evalFunctor`.
2. **Componentwise isomorphisms and transport**: `NAngle.isoMk`, `NAngle.componentIso`, `NAngle.isIso_iff_forall_isIso_hom`, `NAngle.isIso_shift_iff`, weak-isomorphism stability under composition with isomorphisms, and object-family transport `NAngle.transportIso` / `NAngle.transportIsoIso`.
3. **Preadditive structure and zero object**: componentwise `AddCommGroup` and `Preadditive` instances on `NAngle C n`, additivity of `NAngle.evalFunctor`, sign involution `PaperLib.CategoryTheory.HigherAngulated.negOnePow_smul_self`, and the explicit zero sequence `NAngle.zero` equipping `NAngle C n` with `HasZeroObject`.
4. **Identity-shift wrapper and `[Nontrivial]` witnesses**: `TrivialShift C` endowing any category with the identity $\mathbb{Z}$-shift, together with separating non-vacuity and non-tautology witnesses for `IsNAngleMorphism`, `NAngleMorphism.IsWeakIso`, and `IsIso`.

**Main declarations**

- `PaperLib.CategoryTheory.HigherAngulated.lastIdx`, `PaperLib.CategoryTheory.HigherAngulated.NAngle`, `PaperLib.CategoryTheory.HigherAngulated.IsNAngleMorphism`, `PaperLib.CategoryTheory.HigherAngulated.NAngleMorphism`, `PaperLib.CategoryTheory.HigherAngulated.NAngleMorphism.IsWeakIso`.
- `PaperLib.CategoryTheory.HigherAngulated.NAngle.instCategory`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.homMk`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.evalFunctor`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.isoMk`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.componentIso`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.isIso_iff_forall_isIso_hom`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.isIso_shift_iff`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.transportIso`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.transportIsoIso`.
- `PaperLib.CategoryTheory.HigherAngulated.NAngle.instPreadditive`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.instAdditiveEvalFunctor`, `PaperLib.CategoryTheory.HigherAngulated.negOnePow_smul_self`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.zero`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.isZero_iff_forall_isZero`, `PaperLib.CategoryTheory.HigherAngulated.NAngle.instHasZeroObject`.
- `PaperLib.CategoryTheory.HigherAngulated.TrivialShift`, `PaperLib.CategoryTheory.HigherAngulated.TrivialShift.shiftIso`, `PaperLib.CategoryTheory.HigherAngulated.exists_isNAngleMorphism_nontrivial`, `PaperLib.CategoryTheory.HigherAngulated.exists_not_isNAngleMorphism_nontrivial`, `PaperLib.CategoryTheory.HigherAngulated.exists_isWeakIso_nontrivial`, `PaperLib.CategoryTheory.HigherAngulated.exists_isWeakIso_not_isIso_nontrivial`, `PaperLib.CategoryTheory.HigherAngulated.exists_not_isWeakIso_nontrivial`.

**Sources**: [Geiss, Keller & Oppermann 2012](https://doi.org/10.1515/crelle.2011.177), *n-Angulated categories*; Verdier 1996, *Des categories derivees des categories abeliennes*


### Single-Degree Internal-Hom Bifunctors on the Homotopy Category

`PaperLib.CategoryTheory.Triangulated.HomotopySingleHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/HomotopySingleHom.lean) · 22 public theorems · 4 definitions · 446 lines

For a commutative ring `R` and an integer degree `n : ℤ`, we construct the `R`-linear internal-Hom bifunctor `PaperLib.CategoryTheory.homotopySingleHomBifunctor R n` on the homotopy category `HomotopyCategory (ModuleCat.{u} R) (ComplexShape.up ℤ)` sending `(X, Y)` to the `R`-module of homotopy classes of cochain maps `X ⟶ Y` concentrated as a single complex in cohomological degree `n`.

**Main definitions**

- `PaperLib.CategoryTheory.homotopySingleHomBifunctor`: the single-degree internal-Hom bifunctor on `HomotopyCategory (ModuleCat.{u} R) (ComplexShape.up ℤ)` in cohomological degree `n`, with definitional and evaluation API `PaperLib.CategoryTheory.homotopySingleHomBifunctor_def`, `PaperLib.CategoryTheory.homotopySingleHomBifunctor_obj_obj`, `PaperLib.CategoryTheory.homotopySingleHomBifunctor_obj_map`, and `PaperLib.CategoryTheory.homotopySingleHomBifunctor_map_app`.
- `PaperLib.CategoryTheory.homotopySingleFunctorHomLinearEquiv`: the `R`-linear equivalence on morphism modules induced by `HomotopyCategory.singleFunctor (ModuleCat.{u} R) n`, with API `PaperLib.CategoryTheory.homotopySingleFunctorHomLinearEquiv_def`, `PaperLib.CategoryTheory.homotopySingleFunctorHomLinearEquiv_apply`, and `PaperLib.CategoryTheory.homotopySingleFunctorHomLinearEquiv_symm_apply_map`.
- `PaperLib.CategoryTheory.homotopySingleSelfEndIso`: canonical `ModuleCat R` isomorphism between the endomorphism module of `R[n]` in the homotopy category and `R`, with API `PaperLib.CategoryTheory.homotopySingleSelfEndIso_def`, `PaperLib.CategoryTheory.homotopySingleSelfEndIso_hom_apply_map`, and `PaperLib.CategoryTheory.homotopySingleSelfEndIso_inv_apply`.
- `PaperLib.CategoryTheory.homotopySingleHomBifunctorSelfIso`: canonical isomorphism identifying the degree `-a` internal endomorphism complex of `R[0]` with `R[0]⟦a⟧`, with API `PaperLib.CategoryTheory.homotopySingleHomBifunctorSelfIso_def`, `PaperLib.CategoryTheory.homotopySingleHomBifunctorSelfIso_hom`, and `PaperLib.CategoryTheory.homotopySingleHomBifunctorSelfIso_inv`.

**Main results**

- `PaperLib.CategoryTheory.isZero_homotopySingleHomBifunctor_of_isZero_left`, `PaperLib.CategoryTheory.isZero_homotopySingleHomBifunctor_zero_left`, `PaperLib.CategoryTheory.isZero_homotopySingleHomBifunctor_of_isZero_right`, `PaperLib.CategoryTheory.isZero_homotopySingleHomBifunctor_zero_right`: vanishing of `PaperLib.CategoryTheory.homotopySingleHomBifunctor R n` when either argument is zero.
- `PaperLib.CategoryTheory.bijective_homotopySingleFunctor_map`: bijectivity of `HomotopyCategory.singleFunctor (ModuleCat.{u} R) n` on morphism modules.
- `PaperLib.CategoryTheory.not_isZero_homotopySingleFunctor_self`, `PaperLib.CategoryTheory.nonempty_iso_homotopySingleFunctor_self_iff`, `PaperLib.CategoryTheory.nonempty_iso_shift_homotopySingleFunctor_self_iff`, `PaperLib.CategoryTheory.nonempty_iso_shift_self_homotopySingleFunctor_iff`: non-vanishing and shift orthogonality of `R[n]` over a nontrivial commutative ring `R`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*


### Inductive Thickenings, Triangulated Level, Opposite Invariance, and Local Endomorphism Rigidity

`PaperLib.CategoryTheory.Triangulated.Level` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/Level.lean) · 86 public theorems · 6 definitions · 1,218 lines

This module develops the Bondal–Van den Bergh and Avramov–Buchweitz–Iyengar–Miller theory of inductive thickenings $\langle \mathcal{P} \rangle_n$ ($n \in \mathbb{N}$) and triangulated level $\mathrm{level}_{\mathcal{C}}^{\mathcal{P}}(E) \in \mathbb{N} \cup \{\infty\}$ on pretriangulated and triangulated categories, building directly on `ObjectProperty.triangEnvelopeIter` and `ObjectProperty.triangEnvelope` from `Mathlib.CategoryTheory.Triangulated.Generators`.

**Main declarations**

- `CategoryTheory.ObjectProperty.thickening`, `CategoryTheory.ObjectProperty.thickening_zero`, `CategoryTheory.ObjectProperty.thickening_one`, `CategoryTheory.ObjectProperty.thickening_succ`, `CategoryTheory.ObjectProperty.thickening_succ_succ`, `CategoryTheory.ObjectProperty.thickening_add`, `CategoryTheory.ObjectProperty.thickening_one_thickening`, `CategoryTheory.ObjectProperty.thickening_thickening_le`, `CategoryTheory.ObjectProperty.prop_triangEnvelope_iff_exists_pos_thickening`, `CategoryTheory.ObjectProperty.prop_triangEnvelope_iff_exists_thickening`.
- `CategoryTheory.ObjectProperty.triangLevel`, `CategoryTheory.ObjectProperty.triangLevel_eq_zero_iff`, `CategoryTheory.ObjectProperty.triangLevel_le_coe_iff`, `CategoryTheory.ObjectProperty.triangLevel_eq_one_iff`, `CategoryTheory.ObjectProperty.triangLevel_lt_top_iff`, `CategoryTheory.ObjectProperty.triangLevel_eq_top_iff`, `CategoryTheory.ObjectProperty.triangLevel_biprod`, `CategoryTheory.ObjectProperty.triangLevel_obj₂_le_add`.
- `CategoryTheory.Triangulated.objLevel`, `CategoryTheory.Triangulated.objLevel_eq_zero_iff`, `CategoryTheory.Triangulated.objLevel_le_coe_iff`, `CategoryTheory.Triangulated.objLevel_eq_one_iff`, `CategoryTheory.Triangulated.objLevel_lt_top_iff`, `CategoryTheory.Triangulated.objLevel_eq_top_iff`, `CategoryTheory.Triangulated.objLevel_self_le_one`, `CategoryTheory.Triangulated.objLevel_self_eq_one`, `CategoryTheory.Triangulated.objLevel_iso_left`, `CategoryTheory.Triangulated.objLevel_iso_right`, `CategoryTheory.Triangulated.objLevel_shift_left`, `CategoryTheory.Triangulated.objLevel_shift_right`, `CategoryTheory.Triangulated.objLevel_eq_left_of_thickening_one`, `CategoryTheory.Triangulated.objLevel_eq_right_of_thickening_one`, `CategoryTheory.Triangulated.mem_thickening_one_of_retract_biproduct`, `CategoryTheory.Triangulated.mem_thickening_one_of_retract_biprod`, `CategoryTheory.Triangulated.objLevel_biprod_self_eq`, `CategoryTheory.Triangulated.objLevel_le_mul`, `CategoryTheory.Triangulated.objLevel_le_mul_iff`.
- `CategoryTheory.ObjectProperty.thickening_map_le`, `CategoryTheory.ObjectProperty.triangLevel_map_le`, `CategoryTheory.ObjectProperty.triangLevel_equiv_eq`, `CategoryTheory.ObjectProperty.thickening_fullSubcategory_iff`, `CategoryTheory.Triangulated.objLevel_map_le`, `CategoryTheory.Triangulated.objLevel_equiv_eq`, `CategoryTheory.Triangulated.objLevel_fullSubcategory_eq`.
- `CategoryTheory.ObjectProperty.thickening_op_iff`, `CategoryTheory.ObjectProperty.triangLevel_op_eq`, `CategoryTheory.Triangulated.objLevel_op_eq`, `CategoryTheory.Triangulated.objLevel_contraEquiv_eq`.
- `CategoryTheory.Triangulated.exists_retract_shift_of_isLocalRing_end`, `CategoryTheory.Triangulated.exists_retract_shift_singleton_of_isLocalRing_end`.
- `CategoryTheory.Triangulated.objLevel_single_int_self`, `CategoryTheory.Triangulated.objLevel_single_zmod2_zmod4`, `CategoryTheory.Triangulated.objLevel_single_zmod2_zmod3`.

**Literature-linked results**

- *theorem, exact match* — Inductive Bondal-Van den Bergh thickenings &lt;P>_n and ABIM triangulated level level^P_C(E) / single-generator object level. (3 declarations; Bondal & Van den Bergh 2003; Avramov, Buchweitz, Iyengar & Miller 2009; Rouquier 2007)
- *theorem, exact match* — Additivity of thickenings, triangle subadditivity and composition submultiplicativity of levels, opposite/contravariant equivalence invariance, and local-endomorphism-ring direct-summand rigidity. (14 declarations; Bondal & Van den Bergh 2003; Avramov, Buchweitz, Iyengar & Miller 2009; Rouquier 2007)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Bondal & Van den Bergh 2003](https://doi.org/10.17323/1609-4514-2003-3-1-1-36), *Generators and representability of functors in commutative and noncommutative geometry*; [Avramov, Buchweitz, Iyengar & Miller 2009](https://doi.org/10.1016/j.aim.2009.10.009), *Homology of perfect complexes*; [Rouquier 2007](https://doi.org/10.1017/is008004024jkt010), *Dimensions of triangulated categories*


### Linear Triangulated Equivalences

`PaperLib.CategoryTheory.Triangulated.LinearEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/LinearEquivalence.lean) · 7 public theorems · 4 definitions · 199 lines

Let `R` be a commutative semiring and let `C` and `D` be `R`-linear pretriangulated categories. This module defines `PaperLib.Triangulated.LinearTriangulatedEquivalence R C D`, packaging an equivalence `C ≌ D` whose forward functor commutes with `ℤ`-shifts, preserves distinguished triangles, and is `R`-linear, together with its inverse functor instances (`Additive`, `CommShift ℤ`, `IsTriangulated`, `Linear R`), identity (`refl`), inversion (`symm`), and composition (`trans`).

**Main definitions**

- `PaperLib.Triangulated.LinearTriangulatedEquivalence`: `R`-linear triangulated equivalence between `R`-linear pretriangulated categories `C` and `D`.
- `PaperLib.Triangulated.LinearTriangulatedEquivalence.{refl, refl_eqv, symm, symm_eqv, trans, trans_eqv}`: identity, inversion, and composition of `R`-linear triangulated equivalences.

**Main results**

- `PaperLib.Triangulated.LinearTriangulatedEquivalence.{instAdditiveFunctor, instAdditiveInverse, instCommShiftInverse, instCommShiftEquivalence, instIsTriangulatedEquivalence, instIsTriangulatedInverse, instLinearInverse}`: induced additivity, shift commutation, triangulation, and `R`-linearity instances on the inverse functor and equivalence.
- `PaperLib.Triangulated.LinearTriangulatedEquivalence.{symm_symm_eqv, assoc_eqv, refl_trans_eqv, trans_refl_eqv}`: categorical equivalence laws on underlying functors and non-vacuous examples.

**Literature-linked results**

- *theorem, exact match* — R-linear triangulated equivalence structure together with identity, inversion, and composition. (4 declarations; Neeman 2001; Yekutieli 2019)
- *theorem, exact match* — Derived inverse functor instances and categorical groupoid equivalence laws for LinearTriangulatedEquivalence. (3 declarations; Neeman 2001; Huybrechts 2006)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*


### The 3×3 Lemma and Weak Idempotent Completeness of Pretriangulated Categories

`PaperLib.CategoryTheory.Triangulated.NineLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/NineLemma.lean) · 10 public theorems · 0 definitions · 556 lines

This module develops three structural foundations for pretriangulated and triangulated categories, proved unconditionally under standard Lean axioms:

1. **Beilinson–Bernstein–Deligne 3×3 lemma**: completing a commutative square whose four sides sit in distinguished triangles to a `3 × 3` diagram of distinguished triangles with commuting rows and columns except for a single anti-commuting bottom-right square, together with a horseshoe-ready corollary for lifting filtrations across distinguished triangles.
2. **Weak idempotent completeness of pretriangulated categories and retract-closed subcategories**: every pretriangulated category is weakly idempotent complete (Le–Chen 2007, Lemma 2.2), retract-closed full subcategories of weakly idempotent complete preadditive categories inherit weak idempotent completeness, and `PaperLib.CategoryTheory.IsWeaklyIdempotentComplete` is equivalent in any preadditive category to complementary-idempotent splitting (`e` splits whenever `𝟙 X - e` splits).
3. **Nontrivial homotopy-category witnesses**: explicit non-degenerate witnesses on `HomotopyCategory (ModuleCat.{0} ℚ) (ComplexShape.up ℤ)` for weak idempotent completeness, retract-closed subcategories, `CategoryTheory.Triangulated.exists_nine_diagram`, and `CategoryTheory.Triangulated.exists_nine_diagram_of_comm_mor₃`.

**Main results**

- `CategoryTheory.Triangulated.exists_nine_diagram_full`, `CategoryTheory.Triangulated.exists_nine_diagram`, `CategoryTheory.Triangulated.exists_nine_diagram_of_comm_mor₃`: Beilinson–Bernstein–Deligne `3 × 3` lemma (full-square and standard nine-condition forms) and horseshoe-ready `3 × 3` corollary.
- `CategoryTheory.isWeaklyIdempotentComplete_of_pretriangulated`, `CategoryTheory.instIsWeaklyIdempotentCompleteOfPretriangulated`, `CategoryTheory.isWeaklyIdempotentComplete_fullSubcategory_of_isStableUnderRetracts`, `CategoryTheory.instIsWeaklyIdempotentCompleteFullSubcategoryOfIsStableUnderRetracts`, `CategoryTheory.isWeaklyIdempotentComplete_iff_idempotent_splits_of_sub_splits`: Le–Chen weak idempotent completeness, retract-closed full-subcategory inheritance, and complementary idempotent-splitting equivalence.
- `CategoryTheory.Triangulated.nontrivial_homotopyCategory_rat_wic`, `CategoryTheory.Triangulated.exists_retractClosed_subcat_wic_homotopyCategory_rat`, `CategoryTheory.Triangulated.exists_nontrivial_nine_diagram_homotopyCategory_rat`, `CategoryTheory.Triangulated.exists_nontrivial_nine_diagram_of_comm_mor₃_homotopyCategory_rat`: concrete non-vacuous homotopy-category witnesses over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Full triangulated 3x3 nine-diagram completion with compatible connecting morphisms and weak idempotent completeness of pretriangulated categories. (12 declarations; Beilinson, Bernstein, Deligne & Gabber 2018; Le & Chen 2007; Bühler 2010; Neeman 2001)

**Sources**: Beilinson, Bernstein, Deligne & Gabber 2018, *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Le & Chen 2007](https://doi.org/10.1016/j.jalgebra.2006.11.027), *Karoubianness of a triangulated category*; [Bühler 2010](https://doi.org/10.1016/j.exmath.2009.04.004), *Exact categories*


### Object-Adapted Cellular Categories and Mixed Derived Categories

`PaperLib.CategoryTheory.Triangulated.ObjectAdaptedCellular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/ObjectAdaptedCellular.lean) · 66 public theorems · 38 definitions · 1,369 lines

Building on the poset order topology and graded linear shift hulls in `PaperLib.CategoryTheory.Triangulated.GradedLinearShift`, this module develops the foundational definitions and basic API for object-adapted cellular categories (OACCs) over a `ℤ`-graded commutative ring and their associated locally closed quotient categories and mixed derived categories:

1. **Object-adapted cellular categories**: `ObjectAdaptedCellularCategory` bundles the stratum poset `Λ`, reduced objects `reducedObj`, evaluation `eval`, contravariant `R`-linear involution `dual`, finite light-leaf index sets `E` and `EBar`, homogeneous light leaves `ll` and dual light leaves `llBar`, double leaves `doubleLeaf`, and the four cellular axioms (double-leaf basis, duality compatibility, singleton self-stratum with identity light leaf, and two-sided lower-set cellular ideals), together with reduced objects `IsReduced`.
2. **Cellular ideals, locally closed quotients, mixed derived categories, and standard objects**: Lower-set cellular ideals `cellularIdealOfClosed`, `shiftCellularIdeal`, and `cellularIdeal`, factoring ideals `factoringIdeal`, locally closed quotients `LocallyClosedQuotient`, bounded homotopy mixed derived categories `MixedDerivedCategory` and `TotalMixedDerivedCategory`, closed pushforward and open restriction functors, the generation assumption `HasGenerationAssumption`, and universal-property predicates `IsStandardObj` and `IsCostandardObj` together with uniqueness up to isomorphism.
3. **Nontrivial integral witness**: A complete `[Nontrivial]` instance `trivialIntOACC` on `SingleObj ℤ` over the trivially graded ring `ℤ` and singleton poset `Unit`, proved under standard Lean axioms with zero `sorry`.

**Main declarations**

- `CategoryTheory.ObjectAdaptedCellularCategory`, `CategoryTheory.ObjectAdaptedCellularCategory.dualMap`, `CategoryTheory.ObjectAdaptedCellularCategory.doubleLeaf`, `CategoryTheory.ObjectAdaptedCellularCategory.IsReduced`, `CategoryTheory.ObjectAdaptedCellularCategory.isReduced_reducedObj`.
- `CategoryTheory.ObjectAdaptedCellularCategory.doubleLeafSpan`, `CategoryTheory.ObjectAdaptedCellularCategory.cellularIdealOfClosed`, `CategoryTheory.ObjectAdaptedCellularCategory.shiftCellularIdeal`, `CategoryTheory.ObjectAdaptedCellularCategory.cellularIdeal`, `CategoryTheory.ObjectAdaptedCellularCategory.factoringIdeal`, `CategoryTheory.ObjectAdaptedCellularCategory.LocallyClosedQuotient`.
- `CategoryTheory.ObjectAdaptedCellularCategory.MixedDerivedCategory`, `CategoryTheory.ObjectAdaptedCellularCategory.TotalMixedDerivedCategory`, `CategoryTheory.ObjectAdaptedCellularCategory.HasGenerationAssumption`, `CategoryTheory.ObjectAdaptedCellularCategory.closedPushforward`, `CategoryTheory.ObjectAdaptedCellularCategory.stratumRestriction`, `CategoryTheory.ObjectAdaptedCellularCategory.IsStandardObj`, `CategoryTheory.ObjectAdaptedCellularCategory.IsCostandardObj`, `CategoryTheory.ObjectAdaptedCellularCategory.IsStandardObj.nonempty_iso`, `CategoryTheory.ObjectAdaptedCellularCategory.IsCostandardObj.nonempty_iso`.
- `CategoryTheory.trivialIntGrading`, `CategoryTheory.trivialIntOACC`, `CategoryTheory.nontrivial_end_trivialIntOACC`, `CategoryTheory.isReduced_trivialIntOACC`.

**Literature-linked results**

- *theorem, exact match* — Elias-Lauda strictly object-adapted cellular categories, double leaves, cellular ideals on poset-closed subsets, locally closed strata quotients, mixed derived categories, and standard/costandard objects. (10 declarations; Elias & Lauda 2015; Elias & Williamson 2016; Westbury 2008; Achar, Makisumi, Riche & Williamson 2018)
- *theorem, close match* — Anti-involution invariance of double leaves, reduced-object criterion, closed-interval strata decompositions, uniqueness of standard/costandard objects, and trivial-poset OACC realization. (8 declarations; Elias & Lauda 2015; Elias & Williamson 2016; Achar, Makisumi, Riche & Williamson 2018)

**Sources**: Beilinson, Bernstein, Deligne & Gabber 2018, *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Elias & Lauda 2015](https://doi.org/10.1016/j.jalgebra.2015.11.028), *Trace decategorification of the Hecke category*; [Elias & Williamson 2016](https://doi.org/10.1090/ert/481), *Soergel calculus*; [Westbury 2008](https://doi.org/10.1016/j.jalgebra.2008.07.004), *Invariant tensors and cellular categories*; [Achar, Makisumi, Riche & Williamson 2018](https://doi.org/10.1090/jams/905), *Koszul duality for Kac–Moody groups and characters of tilting modules*


### Postnikov Truncations and Splitting in Triangulated Categories

`PaperLib.CategoryTheory.Triangulated.PostnikovSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/PostnikovSplitting.lean) · 48 public theorems · 12 definitions · 1,087 lines

This module develops homological-convention Postnikov and Whitehead truncations, the Postnikov fiber–cofiber triangle, and degreewise Postnikov splitting criteria for a `t`-structure `t` on a pretriangulated or triangulated category `C`, together with concrete split and non-split examples and a hereditary splitting theorem on derived categories of modules.

**Main definitions**

- `CategoryTheory.Triangulated.TStructure.homTruncGE`, `CategoryTheory.Triangulated.TStructure.homTruncGEι`: homological `≥ a` Whitehead cover functor `t.truncLE (-a)` and canonical counit `t.homTruncGE a ⟶ 𝟭 C`.
- `CategoryTheory.Triangulated.TStructure.homTruncLE`, `CategoryTheory.Triangulated.TStructure.homTruncLEπ`: homological `≤ b` Postnikov truncation functor `t.truncGE (-b)` and canonical unit `𝟭 C ⟶ t.homTruncLE b`.
- `CategoryTheory.Triangulated.TStructure.homTruncIcc`: interval truncation functor `t.homTruncGE a ⋙ t.homTruncLE b`.
- `CategoryTheory.Triangulated.TStructure.postnikovConnecting`, `CategoryTheory.Triangulated.TStructure.postnikovTriangle`: Postnikov connecting morphism and distinguished Postnikov triangle at homological degree `m`.
- `CategoryTheory.Triangulated.TStructure.IsSplitAt`: predicate asserting that `(t.homTruncLEπ m).app X` admits a section.
- `CategoryTheory.Triangulated.TStructure.derivedIntBiprodWitness`, `CategoryTheory.Triangulated.TStructure.zmodFourDoubleSingleMap`, `CategoryTheory.Triangulated.TStructure.zmodFourConeComplex`, `CategoryTheory.Triangulated.TStructure.derivedZModFourConeWitness`: concrete split and non-split derived-category examples over `ℤ` and `ZMod 4`.

**Main results**

- `CategoryTheory.Triangulated.TStructure.postnikovTriangle_distinguished`, `CategoryTheory.Triangulated.TStructure.postnikovConnecting_naturality`: distinguishedness and naturality of the homological Postnikov triangle.
- `CategoryTheory.Triangulated.TStructure.isSplitAt_tfae`, `CategoryTheory.Triangulated.TStructure.isSplitAt_iff_postnikovConnecting_eq_zero`, `CategoryTheory.Triangulated.TStructure.isSplitAt_iff_exists_retraction`, `CategoryTheory.Triangulated.TStructure.isSplitAt_iff_exists_biprodIso`, `CategoryTheory.Triangulated.TStructure.isSplitAt_biprod_of_isGE_of_isLE`: four-way characterization of Postnikov splitting and splitting of separated biproducts.
- `CategoryTheory.Triangulated.TStructure.isSplitAt_of_iso`, `CategoryTheory.Triangulated.TStructure.isSplitAt_iff_of_iso`, `CategoryTheory.Triangulated.TStructure.isSplitAt_of_retract`, `CategoryTheory.Triangulated.TStructure.isSplitAt_homTruncGE_of_isSplitAt`, `CategoryTheory.Triangulated.TStructure.isSplitAt_of_commTrunc`, `CategoryTheory.Triangulated.TStructure.mor₁_eq_zero_of_isSplitEpi_mor₃`: permanence under isomorphisms, retracts, connected covers, and truncation-commuting functors.
- `CategoryTheory.Triangulated.TStructure.hom_postcomp_injective_of_distTriang`, `CategoryTheory.Triangulated.TStructure.isSplitAt_iff_forall_completion`, `CategoryTheory.Triangulated.TStructure.isSplitAt_of_factor_section`, `CategoryTheory.Triangulated.TStructure.isSplitAt_iff_factor_section`: completion-family detection and fiber-section factorization criteria.
- `CategoryTheory.Triangulated.TStructure.isSplitAt_one_derivedIntBiprodWitness`, `CategoryTheory.Triangulated.TStructure.isSplitAt_derivedCategory_int_of_bounded`, `CategoryTheory.Triangulated.TStructure.not_isSplitAt_zero_derivedZModFourConeWitness`: positive and hereditary splitting over `ℤ`, and non-splitting over `ZMod 4`.

**Literature-linked results**

- *theorem, exact match* — Homological Whitehead covers, Postnikov truncations, interval truncations [a,b], connecting obstruction morphisms, distinguished Postnikov triangles, and degree-m splitting predicate. (6 declarations; Beilinson, Bernstein, Deligne & Gabber 2018; Kashiwara & Schapira 2006)
- *theorem, close match* — Distinguishedness of homological Postnikov triangles, TFAE characterization of Postnikov splitting via vanishing connecting morphism and direct-sum isomorphism, and split vs non-split D(Z) and D(Z/4Z) witnesses. (9 declarations; Beilinson, Bernstein, Deligne & Gabber 2018; Neeman 2001; Kashiwara & Schapira 2006)

**Sources**: Beilinson, Bernstein, Deligne & Gabber 2018, *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Proper Classes of Triangles, Octahedral Base Change, and Relative Projectives/Injectives

`PaperLib.CategoryTheory.Triangulated.ProperTriangle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/ProperTriangle/Basic.lean) · 90 public theorems · 32 definitions · 1,321 lines

Beligiannis's theory of proper classes of triangles in pretriangulated and triangulated categories: product triangulated structure, split triangles and binary biproducts, octahedral base/cobase change, saturation equivalence, proper classes (`split`, `all`, `prod`), relative $\mathrm{Hom}$-exactness, relative projectives/injectives, and Beligiannis's recognition theorem.

**Main declarations**

- `PaperLib.CategoryTheory.Pretriangulated.isTriangulated_prod`: product triangulated theorem on `C × D`.
- `PaperLib.CategoryTheory.Triangulated.IsSplitTriangle`, `PaperLib.CategoryTheory.Triangulated.isSplitTriangle_tfae`, `PaperLib.CategoryTheory.Triangulated.splitTriangles`, `PaperLib.CategoryTheory.Triangulated.biproductTriangle`, `PaperLib.CategoryTheory.Triangulated.biproductTriangle_distinguished`: split triangles and biproducts.
- `PaperLib.CategoryTheory.Triangulated.BaseChangeDiagram`, `PaperLib.CategoryTheory.Triangulated.exists_baseChange`, `PaperLib.CategoryTheory.Triangulated.CobaseChangeDiagram`, `PaperLib.CategoryTheory.Triangulated.exists_cobaseChange`, `PaperLib.CategoryTheory.Triangulated.isBaseChangeSaturated_iff_isCobaseChangeSaturated`: base/cobase change.
- `PaperLib.CategoryTheory.Triangulated.ProperClass`, `PaperLib.CategoryTheory.Triangulated.ProperClass.split`, `PaperLib.CategoryTheory.Triangulated.ProperClass.all`, `PaperLib.CategoryTheory.Triangulated.ProperClass.prod`: proper classes of triangles, order bounds, and products.
- `PaperLib.CategoryTheory.Triangulated.IsContravariantHomExact`, `PaperLib.CategoryTheory.Triangulated.IsCovariantHomExact`, `PaperLib.CategoryTheory.Triangulated.ProperClass.projective`, `PaperLib.CategoryTheory.Triangulated.ProperClass.injective`, `PaperLib.CategoryTheory.Triangulated.ProperClass.HasEnoughProjectives`, `PaperLib.CategoryTheory.Triangulated.ProperClass.HasEnoughInjectives`, `PaperLib.CategoryTheory.Triangulated.ProperClass.mem_iff_isCovariantHomExact_projective`, `PaperLib.CategoryTheory.Triangulated.ProperClass.mem_iff_isContravariantHomExact_injective`: relative projectives/injectives and recognition theorem.

**Literature-linked results**

- *theorem, exact match* — Beligiannis's proper classes of triangles, octahedral base/cobase change diagrams and saturation, relative Hom-exactness, and ξ-projective and ξ-injective objects. (17 declarations; Beligiannis 2000)
- *theorem, exact match* — Product triangulated structure, self-duality of base/cobase-change saturation, and Beligiannis's recognition theorem characterizing proper-class membership via Hom-exactness on ξ-projectives or ξ-injectives. (9 declarations; Beligiannis 2000; Verdier 1996)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Beligiannis 2000](https://doi.org/10.1006/jabr.1999.8237), *Relative Homological Algebra and Purity in Triangulated Categories*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*


### Proper-Class Exact Sequences, Composition of Inflations/Deflations, and Resolutions

`PaperLib.CategoryTheory.Triangulated.ProperTriangle.ExactSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/ProperTriangle/ExactSequence.lean) · 92 public theorems · 52 definitions · 1,487 lines

Develops Beligiannis's calculus of `ξ`-inflations, `ξ`-deflations, `ξ`-exact sequences, resolutions, coresolutions, and finite `ξ`-exact sequences for a proper class of triangles `ξ` in a pretriangulated or triangulated category.

**Main declarations**

- `PaperLib.CategoryTheory.Triangulated.ProperClass.comp_inflation_mem`, `PaperLib.CategoryTheory.Triangulated.ProperClass.octahedron_triangle_mem`, `PaperLib.CategoryTheory.Triangulated.ProperClass.comp_deflation_mem`, `PaperLib.CategoryTheory.Triangulated.ProperClass.octahedron'_triangle_mem`: closure of `ξ`-inflations and `ξ`-deflations under composition and octahedral third-column membership.
- `PaperLib.CategoryTheory.Triangulated.isContravariantHomExact_iff_surj`, `PaperLib.CategoryTheory.Triangulated.isCovariantHomExact_iff_surj`, `PaperLib.CategoryTheory.Triangulated.isContravariantHomExact_shift_iff`, `PaperLib.CategoryTheory.Triangulated.isCovariantHomExact_shift_iff`, `PaperLib.CategoryTheory.Triangulated.isContravariantHomExactAt_biproduct_iff`, `PaperLib.CategoryTheory.Triangulated.isCovariantHomExactAt_biproduct_iff`: surjectivity, shift, and biproduct criteria for relative `Hom`-exactness.
- `PaperLib.CategoryTheory.Triangulated.ProperClass.ExactSeq`, `PaperLib.CategoryTheory.Triangulated.ProperClass.Resolution`, `PaperLib.CategoryTheory.Triangulated.ProperClass.Coresolution`, `PaperLib.CategoryTheory.Triangulated.ProperClass.FiniteExactSeq`: two-sided `ξ`-exact sequences, one-sided resolutions and coresolutions, and finite `ξ`-exact sequences together with their structural API.

**Literature-linked results**

- *theorem, exact match* — Two-sided ξ-exact sequences, one-sided ξ-resolutions and ξ-coresolutions, Yoneda splicing, and finite ξ-exact sequences in a triangulated category. (11 declarations; Beligiannis 2000)
- *theorem, exact match* — Beligiannis's octahedral closure of ξ-inflations and ξ-deflations under composition together with surjectivity and biproduct characterizations of relative Hom-exactness. (9 declarations; Beligiannis 2000)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Beligiannis 2000](https://doi.org/10.1006/jabr.1999.8237), *Relative Homological Algebra and Purity in Triangulated Categories*


### Relative Gorenstein Projective and Injective Objects in Triangulated Categories

`PaperLib.CategoryTheory.Triangulated.ProperTriangle.Gorenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/ProperTriangle/Gorenstein.lean) · 43 public theorems · 32 definitions · 1,245 lines

Develops Asadollahi–Salarian's relative Gorenstein homological algebra for a proper class of triangles `ξ` in a pretriangulated or triangulated category `C`:

- Gorenstein closures `ProperClass.gorensteinClosure` (both covariant and contravariant `Hom`-exactness) and `ProperClass.contravariantGorensteinClosure` (contravariant `Hom`-exactness), together with their iterated hierarchies `iterGorensteinClosure`, `iterContravariantGorensteinClosure`, `iterGP`, and `iterContraGP`.
- Relative `ξ`-Gorenstein projective (`ProperClass.gorensteinProjective`) and `ξ`-Gorenstein injective (`ProperClass.gorensteinInjective`) objects, together with shift, isomorphism, zero-object, and binary biproduct closures.
- Orthogonal vanishing `ext_zero_of_gorensteinProjective`: every `ξ`-triangle `P ⟶ E ⟶ G ⟶ P⟦1⟧` with `P ∈ ξ.projective` and `G ∈ ξ.gorensteinProjective` splits.
- Coinduction constructors for `Resolution` and `Coresolution`, the horseshoe extension theorem ([AS04, Thm. 3.11]) showing `ξ.gorensteinProjective` is closed under `ξ`-extensions, and retract (direct summand) closure ([AS04, Prop. 3.12]).
- Finite `ξ`-Gorenstein projective dimension `ProperClass.HasGorensteinProjDimLe` and `ProperClass.gpd : C → ℕ∞`.

**Main declarations**

- `PaperLib.CategoryTheory.Triangulated.ProperClass.gorensteinClosure`, `PaperLib.CategoryTheory.Triangulated.ProperClass.contravariantGorensteinClosure`, `PaperLib.CategoryTheory.Triangulated.ProperClass.iterGorensteinClosure`, `PaperLib.CategoryTheory.Triangulated.ProperClass.iterContravariantGorensteinClosure`, `PaperLib.CategoryTheory.Triangulated.ProperClass.iterGP`, `PaperLib.CategoryTheory.Triangulated.ProperClass.iterContraGP`.
- `PaperLib.CategoryTheory.Triangulated.ProperClass.gorensteinProjective`, `PaperLib.CategoryTheory.Triangulated.ProperClass.gorensteinInjective`, `PaperLib.CategoryTheory.Triangulated.ProperClass.ext_zero_of_gorensteinProjective`, `PaperLib.CategoryTheory.Triangulated.ProperClass.gorensteinProjective_extension`, `PaperLib.CategoryTheory.Triangulated.ProperClass.gorensteinProjective_of_retract`, `PaperLib.CategoryTheory.Triangulated.ProperClass.biprod_gorensteinProjective_iff` (`instIsStableUnderRetractsGorensteinProjective`).
- `PaperLib.CategoryTheory.Triangulated.ProperClass.HasGorensteinProjDimLe`, `PaperLib.CategoryTheory.Triangulated.ProperClass.gpd`, `PaperLib.CategoryTheory.Triangulated.ProperClass.gpd_le_iff`.

**Literature-linked results**

- *theorem, exact match* — Gorenstein closures of object classes, iterated Gorenstein hierarchies, relative ξ-Gorenstein projective and injective objects, and ξ-Gorenstein projective dimension. (10 declarations; Asadollahi & Salarian 2004; Sather-Wagstaff, Sharif & White 2008)
- *theorem, exact match* — Asadollahi–Salarian's orthogonal splitting, horseshoe extension closure, and direct-summand (retract) closure of ξ-Gorenstein projectives, together with Sather-Wagstaff–Sharif–White Gorenstein-closure iteration formulas. (11 declarations; Asadollahi & Salarian 2004; Sather-Wagstaff, Sharif & White 2008)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Asadollahi & Salarian 2004](https://doi.org/10.1016/j.jalgebra.2004.07.027), *Gorenstein objects in triangulated categories*; [Sather-Wagstaff, Sharif & White 2008](https://doi.org/10.1112/jlms/jdm124), *Stability of Gorenstein categories*


### Triangulated Essential Images, Localization–Kernel Equivalences, and Recollement Transfer

`PaperLib.CategoryTheory.Triangulated.RecollementEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/RecollementEquivalence.lean) · 50 public theorems · 0 definitions · 881 lines

Let `C` and `D` be pretriangulated categories and let `F : C ⥤ D` be a shift-commuting triangulated functor. This module develops general criteria for triangulated closure of essential images, equivalence transfer across localization–kernel triangles, and equivalence and conservativity transfer between triangulated recollements:

1. **Triangulated closure of essential images**: Building on Mathlib's `CategoryTheory.ObjectProperty.IsTriangulated` instance for `F.essImage` when `F` is full and triangulated, we provide the complete `Functor.essImage_*` dot-notation API: zero-object containment (`Functor.essImage_of_isZero`, `Functor.essImage_zero`, `Functor.essImage_containsZero`), group-shift stability (`Functor.essImage_shift`, `Functor.essImage_shift_iff`), intertwining essential-image inclusion (`Functor.essImage_of_comp_iso`, `Functor.essImage_le_of_comp_iso`), `2`-out-of-`3` closure on distinguished triangles (`Functor.essImage_extension`, `Functor.essImage_ext₁`, `Functor.essImage_ext₃`), binary biproduct closure (`Functor.essImage_biprod`), extension product idempotence (`Functor.extensionProduct_essImage_eq`, `Functor.extensionProduct_le_essImage`), and the packaged triangulated subcategory theorem (`Functor.essImage_isTriangulated`).
2. **Localization–kernel equivalence criteria**: A full triangulated functor `F : C ⥤ D` is essentially surjective whenever every object of `D` fits into a distinguished triangle whose outer vertices lie in `F.essImage` (`Functor.essSurj_of_full_triangulated_of_localization`, `Functor.essSurj_of_extensionProduct_eq_top`). When `F` is also faithful, `F` is an equivalence (`Functor.isEquivalence_of_fullyFaithful_triangulated_of_localization`, together with rotated forms `...₁`, `...₃`). In particular, if `F` intertwines functors `iLowerStar₀, iLowerStar` via an essentially surjective `F_Z` and `jLowerStar₀, jLowerStar` via an essentially surjective `F_U`, and every object of `D` fits into a distinguished triangle `iLowerStar.obj z ⟶ Y ⟶ jLowerStar.obj u ⟶ (iLowerStar.obj z)⟦1⟧`, then `F.IsEquivalence` (`Functor.isEquivalence_of_distinguished_factorization`). We also record general intertwining transfer of fullness, faithfulness, and equivalence (`Functor.faithful_of_intertwining`, `Functor.full_of_intertwining`, `Functor.isEquivalence_of_intertwining`).
3. **Recollement generation, equivalence transfer, and conservativity**: For a recollement `R : Recollement D_Z D_X D_U`, the three restriction functors `R.iStar`, `R.iShriek`, and `R.jStar` are essentially surjective, and both extension products `extensionProduct R.iLowerStar.essImage R.jLowerStar.essImage` and `extensionProduct R.jShriek.essImage R.iLowerStar.essImage` equal `⊤`, so any isomorphism-closed extension-closed subcategory containing either pair of pushforward images is all of `D_X`. Between two recollements `R₁` and `R₂`, a fully faithful triangulated functor `F : D_X₁ ⥤ D_X₂` intertwining `(iLowerStar, jLowerStar)` or `(iLowerStar, jShriek)` with essentially surjective `F_Z` and `F_U` is an equivalence (`Recollement.isEquivalence_of_fullyFaithful`, `Recollement.isEquivalence_of_fullyFaithful_jShriek`), and full faithfulness of `F` forces full faithfulness of `F_Z` and `F_U`. Conversely, essential surjectivity of `F` descends to `F_Z` and `F_U` along intertwining isomorphisms for `iStar`, `iShriek`, or `jStar` (and along `(iLowerStar, jStar)` when `F_U` reflects zero objects). Intertwining `(iStar, jStar)` or `(iShriek, jStar)` decomposes `F.kernel` and transfers `Functor.ReflectsIsomorphisms` via `Functor.reflectsIsomorphisms_iff_forall_isZero_of_kernel`.
4. **Nontrivial derived-category witnesses over `ℚ`**: On `D = DerivedCategory (ModuleCat.{0} ℚ)`, we exhibit a positive non-identity autoequivalence witness `(shiftFunctor D m).prod (shiftFunctor D n)` on `Recollement.prod D D` proved to be an equivalence via `Recollement.isEquivalence_of_fullyFaithful`, and a negative sharpness counterexample `F = (𝟭 D).prod (Prod.sectL D 0) : D × D ⥤ D × (D × D)` between `Recollement.prod D D` and `Recollement.prod D (D × D)` where `F` is fully faithful triangulated and `F_Z = 𝟭 D` is essentially surjective, yet `F_U` is not essentially surjective and `F` is not an equivalence.

**Main declarations**

- `CategoryTheory.Functor.essImage_of_comp_iso`, `CategoryTheory.Functor.essImage_le_of_comp_iso`, `CategoryTheory.Functor.essImage_of_isZero`, `CategoryTheory.Functor.essImage_zero`, `CategoryTheory.Functor.essImage_containsZero`, `CategoryTheory.Functor.essImage_shift`, `CategoryTheory.Functor.essImage_shift_iff`, `CategoryTheory.Functor.essImage_extension`, `CategoryTheory.Functor.essImage_ext₁`, `CategoryTheory.Functor.essImage_ext₃`, `CategoryTheory.Functor.essImage_isTriangulated`, `CategoryTheory.Functor.extensionProduct_essImage_eq`, `CategoryTheory.Functor.extensionProduct_le_essImage`, `CategoryTheory.Functor.essImage_biprod`: essential-image closure and triangulated-subcategory API for full triangulated functors.
- `CategoryTheory.Functor.essSurj_of_full_triangulated_of_localization`, `CategoryTheory.Functor.essSurj_of_extensionProduct_eq_top`, `CategoryTheory.Functor.isEquivalence_of_fullyFaithful_triangulated_of_localization`, `CategoryTheory.Functor.isEquivalence_of_fullyFaithful_triangulated_of_localization₁`, `CategoryTheory.Functor.isEquivalence_of_fullyFaithful_triangulated_of_localization₃`, `CategoryTheory.Functor.isEquivalence_of_distinguished_factorization`, `CategoryTheory.Functor.faithful_of_intertwining`, `CategoryTheory.Functor.full_of_intertwining`, `CategoryTheory.Functor.isEquivalence_of_intertwining`: localization–kernel equivalence criteria and intertwining full-faithfulness transfer.
- `CategoryTheory.Triangulated.Recollement.instEssSurjIStar`, `CategoryTheory.Triangulated.Recollement.instEssSurjIShriek`, `CategoryTheory.Triangulated.Recollement.instEssSurjJStar`, `CategoryTheory.Triangulated.Recollement.extensionProduct_essImage_iLowerStar_jLowerStar`, `CategoryTheory.Triangulated.Recollement.extensionProduct_essImage_jShriek_iLowerStar`, `CategoryTheory.Triangulated.Recollement.eq_top_of_iLowerStar_of_jLowerStar`, `CategoryTheory.Triangulated.Recollement.eq_top_of_jShriek_of_iLowerStar`, `CategoryTheory.Triangulated.Recollement.isEquivalence_of_fullyFaithful`, `CategoryTheory.Triangulated.Recollement.isEquivalence_of_fullyFaithful_jShriek`, `CategoryTheory.Triangulated.Recollement.full_closed_of_iLowerStar_iso`, `CategoryTheory.Triangulated.Recollement.faithful_closed_of_iLowerStar_iso`, `CategoryTheory.Triangulated.Recollement.isEquivalence_closed_of_iLowerStar_iso`, `CategoryTheory.Triangulated.Recollement.full_open_of_jLowerStar_iso`, `CategoryTheory.Triangulated.Recollement.faithful_open_of_jLowerStar_iso`, `CategoryTheory.Triangulated.Recollement.isEquivalence_open_of_jLowerStar_iso`, `CategoryTheory.Triangulated.Recollement.full_open_of_jShriek_iso`, `CategoryTheory.Triangulated.Recollement.faithful_open_of_jShriek_iso`, `CategoryTheory.Triangulated.Recollement.isEquivalence_open_of_jShriek_iso`, `CategoryTheory.Triangulated.Recollement.essSurj_closed_of_iStar_iso`, `CategoryTheory.Triangulated.Recollement.essSurj_closed_of_iShriek_iso`, `CategoryTheory.Triangulated.Recollement.essSurj_open_of_jStar_iso`, `CategoryTheory.Triangulated.Recollement.essSurj_closed_of_iLowerStar_jStar_iso`, `CategoryTheory.Triangulated.Recollement.mem_kernel_iff_jStar_and_iStar`, `CategoryTheory.Triangulated.Recollement.mem_kernel_iff_jStar_and_iShriek`, `CategoryTheory.Triangulated.Recollement.reflectsIsomorphisms_of_iStar_jStar`, `CategoryTheory.Triangulated.Recollement.reflectsIsomorphisms_of_iShriek_jStar`: recollement generation, equivalence transfer, full faithfulness of induced closed/open functors, essential-surjectivity descent, and conservativity transfer.
- `CategoryTheory.Triangulated.Recollement.isEquivalence_prod_shift_derivedRat`, `CategoryTheory.Triangulated.Recollement.not_essSurj_sectL_derivedRat`, `CategoryTheory.Triangulated.Recollement.not_isEquivalence_prod_sectL_derivedRat`, `CategoryTheory.Triangulated.Recollement.exists_recollement_not_isEquivalence_derivedRat`: nontrivial positive and negative derived-category witnesses over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Essential-image closure under extensions, detection of triangulated equivalences via recollement strata functors (i_*, j_*, j_!), isomorphism reflection by (i^*, j^*), and product/counterexample witnesses. (12 declarations; Beilinson, Bernstein, Deligne & Gabber 2018; Neeman 2001; Beligiannis & Reiten 2007)

**Sources**: Beilinson, Bernstein, Deligne & Gabber 2018, *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Beligiannis & Reiten 2007](https://doi.org/10.1090/memo/0883), *Homological and homotopical aspects of torsion theories*


### Right Triangulated Categories

`PaperLib.CategoryTheory.Triangulated.RightTriangulated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/RightTriangulated.lean) · 35 public theorems · 28 definitions · 974 lines

Right triangulated categories in the sense of Beligiannis–Marmaridis (1994) and Assem–Beligiannis–Marmaridis (1998): a preadditive category `C` with a zero object, an additive endofunctor `S : C ⥤ C` (not necessarily an equivalence), and a class of distinguished right triangles `X ⟶ Y ⟶ Z ⟶ S X` satisfying axioms (RTR1)–(RTR4).

**Main declarations**

- `CategoryTheory.RightTriangle`, `CategoryTheory.RightTriangle.mk`, `CategoryTheory.RightTriangle.Hom`, `CategoryTheory.RightTriangle.instCategory`, `CategoryTheory.RightTriangle.isoMk`, `CategoryTheory.RightTriangle.isIso_iff`, `CategoryTheory.RightTriangle.contractible`, `CategoryTheory.RightTriangle.rotate`, `CategoryTheory.RightTriangle.rotateFunctor`.
- `CategoryTheory.RightTriangulated.Octahedron`, `CategoryTheory.RightTriangulated`, `CategoryTheory.RightTriangulated.distinguished_iff_of_iso`, `CategoryTheory.RightTriangulated.comp_mor₁_mor₂_eq_zero`, `CategoryTheory.RightTriangulated.comp_mor₂_mor₃_eq_zero`, `CategoryTheory.RightTriangulated.comp_mor₃_map_mor₁_eq_zero`, `CategoryTheory.RightTriangulated.exact_hom_of_distinguished`, `CategoryTheory.RightTriangulated.isIso_hom₃_of_isIso_hom₁_hom₂`, `CategoryTheory.RightTriangulated.isoRightTriangleOfIso₁₂`, `CategoryTheory.RightTriangulated.zero_id_distinguished_of_essSurj`, `CategoryTheory.RightTriangulated.zero_id_distinguished_of_isEquivalence`, `CategoryTheory.RightTriangulated.distinguished_of_rotate_distinguished`, `CategoryTheory.RightTriangulated.rotate_distinguished_iff`.
- `CategoryTheory.RightTriangulated.triangleToRightTriangle`, `CategoryTheory.RightTriangulated.rightTriangleToTriangle`, `CategoryTheory.RightTriangulated.triangleEquivRightTriangle`, `CategoryTheory.RightTriangulated.rightTriangulatedOfTriangulated`, `CategoryTheory.RightTriangulated.pretriangulatedOfRightTriangulated`, `CategoryTheory.RightTriangulated.isTriangulated_of_rightTriangulated`, `CategoryTheory.RightTriangulated.pretriangulatedOfRightTriangulatedEquiv`, `CategoryTheory.RightTriangulated.isTriangulated_of_rightTriangulatedEquiv`.
- `CategoryTheory.RightTriangulated.zeroFunctor`, `CategoryTheory.RightTriangulated.rightTriangulatedOfCokernels`, `CategoryTheory.RightTriangulated.rightTriangulatedModuleCatRat`, `CategoryTheory.RightTriangulated.not_isEquivalence_zeroFunctor_moduleCat_rat`, `CategoryTheory.RightTriangulated.nontrivial_moduleCat_rat_witness`, `CategoryTheory.RightTriangulated.rightTriangulatedHomotopyCategoryRat`, `CategoryTheory.RightTriangulated.nontrivial_homotopyCategory_rat_witness`.

**Literature-linked results**

- *theorem, exact match* — Right-triangulated category axioms (Beligiannis-Marmaridis), right-triangle octahedra, functorial cokernel right-triangulated structures, and conversion to pretriangulated structures when Sigma is an equivalence. (6 declarations; Beligiannis & Marmaridis 1994; Beligiannis 2012)
- *theorem, close match* — Long exact Hom sequences and 5-lemma for right triangles, equivalence between right-triangulated categories with autoequivalence suspension and triangulated categories, and cokernel/homotopy examples. (8 declarations; Beligiannis & Marmaridis 1994; Beligiannis 2012)

**Sources**: [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Beligiannis & Marmaridis 1994](https://doi.org/10.1080/00927879408825119), *Left triangulated categories arising from contravariantly finite subcategories*; [Beligiannis 2012](https://doi.org/10.1007/s00209-012-1099-4), *Rigid objects, triangulated subfactors and abelian localizations*


### Semiorthogonal Decompositions, Admissible Subcategories, and Bondal–Kapranov Mutations

`PaperLib.CategoryTheory.Triangulated.Semiorthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/Semiorthogonal.lean) · 77 public theorems · 26 definitions · 1,212 lines

Semiorthogonal pairs and decompositions, right/left and two-sided admissible subcategories, triangulated Grothendieck group splittings, and Bondal–Kapranov mutation equivalences.

**Main declarations**

- `IsSemiorthogonalPair`, `IsSemiorthogonalDecomposition`, `sodTriangle`, `IsRightAdmissible`, `IsLeftAdmissible`, `IsTwoSidedAdmissible`, `isZero_rightAdjoint_obj_of_rightOrthogonal`, `isZero_leftAdjoint_obj_of_leftOrthogonal`, `leftOrthogonal_obj₁_of_bijective`, `sodLeftProj`, `sodRightProj`, `sodLeftAdjunction`, `sodRightAdjunction`, `isRightAdmissible_iff_isSemiorthogonalDecomposition`, `isLeftAdmissible_iff_isSemiorthogonalDecomposition`, `sodGrothendieckGroupAddEquiv`, `leftMutationFunctor`, `rightMutationFunctor`, `mutationEquivalence`.

**Literature-linked results**

- *theorem, exact match* — Semiorthogonal pairs and decompositions, admissible subcategories, Bondal projection functors, K_0 direct-sum isomorphism, and left/right mutation equivalences. (12 declarations; Bondal 1990; Bondal & Kapranov 1990; Kuznetsov 2011)
- *theorem, exact match* — Characterization of right/left admissibility via adjoints and orthogonal semiorthogonal decompositions, uniqueness of decomposition triangles, thickness of components, and non-admissible support witnesses. (9 declarations; Bondal 1990; Bondal & Kapranov 1990; Kuznetsov 2011; Kuznetsov 2009)

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Bondal 1990](https://doi.org/10.1070/im1990v034n01abeh000583), *Representation of associative algebras and coherent sheaves*; [Bondal & Kapranov 1990](https://doi.org/10.1070/im1990v035n03abeh000716), *Representable functors, Serre functors, and mutations*; [Kuznetsov 2011](https://doi.org/10.1112/s0010437x10005166), *Base change for semiorthogonal decompositions*; [Kuznetsov 2009](https://doi.org/10.48550/arxiv.0904.4330), *Hochschild homology and semiorthogonal decompositions*


### Bondal–Kapranov Serre Functors, Trace Duality, and Fractional Calabi–Yau Categories

`PaperLib.CategoryTheory.Triangulated.SerreFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/SerreFunctor.lean) · 61 public theorems · 18 definitions · 887 lines

Bondal–Kapranov Serre functors, canonical trace functionals, Yoneda uniqueness of Serre functors, automatic $\mathrm{Hom}$-finiteness and orthogonal complement admissibility over a field, Calabi–Yau and fractional Calabi–Yau structures on $k$-linear and pretriangulated categories, and concrete non-vacuity witnesses on finite-dimensional and graded vector spaces.

**Main declarations**

- `CategoryTheory.SerreFunctor`: Bondal–Kapranov Serre functor on a $k$-linear category $C$, extending a $k$-linear autoequivalence `C ≌ C` with bifunctorial $k$-linear trace dualities `homEquiv X Y : Module.Dual k (X ⟶ Y) ≃ₗ[k] (Y ⟶ S.functor.obj X)`.
- `CategoryTheory.SerreFunctor.trace`, `CategoryTheory.SerreFunctor.homEquiv_symm_apply`, `CategoryTheory.SerreFunctor.trace_comp_map`: canonical trace functional, pairing reconstruction, and cyclic trace symmetry.
- `CategoryTheory.SerreFunctor.uniqueHom`, `CategoryTheory.SerreFunctor.uniqueIso`, `CategoryTheory.SerreFunctor.existsUnique_natTrans_intertwine`, `CategoryTheory.SerreFunctor.existsUnique_natIso_intertwine`: canonical Yoneda uniqueness natural isomorphism between any two Serre functors intertwining their duality pairings.
- `CategoryTheory.SerreFunctor.CalabiYauStructure`, `CategoryTheory.SerreFunctor.FractionalCalabiYauStructure`, `CategoryTheory.SerreFunctor.IsCalabiYau`, `CategoryTheory.SerreFunctor.IsFractionalCalabiYau`, `CategoryTheory.SerreFunctor.CalabiYauStructure.toFractional`, `CategoryTheory.SerreFunctor.CalabiYauStructure.transport`, `CategoryTheory.SerreFunctor.FractionalCalabiYauStructure.transport`, `CategoryTheory.SerreFunctor.FractionalCalabiYauStructure.scale`: Calabi–Yau and fractional Calabi–Yau structures and predicates, unit embedding, Yoneda invariance, and scaling.
- `CategoryTheory.SerreFunctor.finiteDimensional_hom`, `CategoryTheory.SerreFunctor.finite_hom`, `CategoryTheory.SerreFunctor.bidualHomEquiv`, `CategoryTheory.SerreFunctor.hom_eq_zero_iff`, `CategoryTheory.SerreFunctor.leftOrthogonal_iff_rightOrthogonal_obj`, `CategoryTheory.SerreFunctor.rightOrthogonal_iff_leftOrthogonal_inverse_obj`, `CategoryTheory.SerreFunctor.isRightAdmissible_rightOrthogonal`, `CategoryTheory.SerreFunctor.isLeftAdmissible_leftOrthogonal`, `CategoryTheory.SerreFunctor.isTwoSidedAdmissible_rightOrthogonal`, `CategoryTheory.SerreFunctor.isTwoSidedAdmissible_leftOrthogonal`: automatic $\mathrm{Hom}$-finiteness over a field, natural biduality, morphism-vanishing duality, orthogonal exchange, and two-sided admissibility of left and right orthogonal complements.
- `CategoryTheory.idSerreFunctorFGModuleCat`, `CategoryTheory.isEmpty_serreFunctor_moduleCat_rat`, `CategoryTheory.idSerreFunctorGradedFGModuleCat`, `CategoryTheory.isCalabiYau_zero_idSerreFunctorGradedFGModuleCat`, `CategoryTheory.isFractionalCalabiYau_zero_two_idSerreFunctorGradedFGModuleCat`, `CategoryTheory.not_isCalabiYau_one_idSerreFunctorGradedFGModuleCat`, `CategoryTheory.not_isFractionalCalabiYau_one_two_idSerreFunctorGradedFGModuleCat`: domain-authentic `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Bondal-Kapranov Serre functors with canonical trace duality, uniqueness isomorphism, Calabi-Yau and fractional Calabi-Yau (p/q) structures, and finite-dimensional k-vector-space realization. (8 declarations; Bondal & Kapranov 1990; Reiten & Van den Bergh 2002; Kuznetsov 2017)
- *theorem, exact match* — Canonical uniqueness of Serre functors, finite-dimensionality of Hom spaces, automatic two-sided admissibility of left/right orthogonals when a Serre functor exists, and infinite-dimensional non-existence witness. (9 declarations; Bondal & Kapranov 1990; Reiten & Van den Bergh 2002; Kuznetsov 2017; Huybrechts 2006)

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Bondal & Kapranov 1990](https://doi.org/10.1070/im1990v035n03abeh000716), *Representable functors, Serre functors, and mutations*; [Reiten & Van den Bergh 2002](https://doi.org/10.1090/s0894-0347-02-00387-9), *Noetherian hereditary abelian categories satisfying Serre duality*; [Kuznetsov 2017](https://doi.org/10.1515/crelle-2017-0004), *Calabi–Yau and fractional Calabi–Yau categories*


### Shifting Numbers and Legendre–Fenchel Transform of Categorical Entropy

`PaperLib.CategoryTheory.Triangulated.ShiftingNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/ShiftingNumber.lean) · 51 public theorems · 7 definitions · 1,013 lines

Flags: 3 formalization caveats

Upper, lower, and average shifting numbers $\tau^+(F)$, $\tau^-(F)$, $\tau(F)$ of triangulated endofunctors, their characterization via Ext-distance shifts and entropy slopes as $t \to \pm\infty$, linear entropy envelope bounds, functorial invariance (shifts, iterates, Serre-duality inversion, cyclic and conjugacy invariance, bounded Hom-support vanishing), and the Legendre–Fenchel transform $h^*_s(F)$ via `TauCeti.fenchelConjugate`.

**Main declarations**

- `upperShiftingNumber`, `lowerShiftingNumber`, `shiftingNumber`, `entropyLegendreTransform` (with `_def` and `@[simp]` zero-object lemmas).
- `tendsto_categoricalEntropy_div_atTop_upperShiftingNumber`, `tendsto_categoricalEntropy_div_atBot_lowerShiftingNumber`, `tendsto_extTopShift_div_upperShiftingNumber`, `tendsto_extBotShift_div_lowerShiftingNumber`, `mul_upperShiftingNumber_le_categoricalEntropy`, `categoricalEntropy_le_zero_add_mul_upperShiftingNumber`, `mul_lowerShiftingNumber_le_categoricalEntropy`, `categoricalEntropy_le_zero_add_mul_lowerShiftingNumber`, `lowerShiftingNumber_le_upperShiftingNumber`, generator independence.
- Functorial invariance (`_comp_shiftFunctor`, `_iter`, `_equivalence_inverse`, `_comp_comm`, `_conjugate`, `_of_bounded_support`).
- `entropyLegendreTransform_effectiveDomain`, `neg_categoricalEntropy_zero_le_entropyLegendreTransform`, `exists_entropyLegendreTransform_eq_neg_zero`, `entropyLegendreTransform_comp_shiftFunctor`.
- Concrete `[Nontrivial]` witnesses for `shiftFunctor _ m` on `DerivedCategory.Bounded (FGModuleCat.{0} ℚ)`.

**Literature-linked results**

- *theorem, exact match* — Upper, lower, and average shifting numbers tau^+, tau^-, tau of triangulated endofunctors and the Legendre-Fenchel conjugate h^*_s(F) of categorical entropy. (4 declarations; Dimitrov, Haiden, Katzarkov & Kontsevich 2014; Fan, Fu & Ouchi 2021; Kikuta & Takahashi 2017)
- *theorem, exact match* — Slopes at infinity and Ext-shift asymptotics for tau^+ and tau^-, split-generator and conjugacy/iterate invariance, effective domain [tau^-, tau^+] of the Legendre transform, and D^b(Q) shift calculation. (12 declarations; Dimitrov, Haiden, Katzarkov & Kontsevich 2014; Fan, Fu & Ouchi 2021; Kikuta & Takahashi 2017)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Dimitrov, Haiden, Katzarkov & Kontsevich 2014](https://doi.org/10.1090/conm/621/12421), *Dynamical Systems and Categories*; [Fan, Fu & Ouchi 2021](https://doi.org/10.1016/j.aim.2021.107655), *Categorical polynomial entropy*; [Kikuta & Takahashi 2017](https://doi.org/10.1093/imrn/rnx131), *On the Categorical Entropy and the Topological Entropy*


### Standard Weight Structure on the Bounded Homotopy Category

`PaperLib.CategoryTheory.Triangulated.StandardWeightStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/StandardWeightStructure.lean) · 15 public theorems · 5 definitions · 924 lines

This module formalizes Bondarko–Vostokov's standard bounded weight structure on the bounded homotopy category `TauCeti.HomotopyCategory.Bounded A` of a weakly idempotent complete additive category `A`:

1. **Retract stripping (`isStrictlyGE_of_homotopyRetract`, `isStrictlyLE_of_homotopyRetract`)**: when `A` is weakly idempotent complete, a cochain complex `K` strictly bounded below by `a` that is a homotopy retract of a complex `L` strictly `≥ 0` is homotopy equivalent to a complex strictly `≥ 0` (preserving any strict upper bound of `K`), and dually for strictly `≤ 0`. In `TauCeti.HomotopyCategory.Bounded A`, this yields retract stability of `stdGe A` and `stdLe A`.
2. **Standard weight structure (`standardWeightStructure`, `standardWeightStructure_isBounded`)**: the pair `(stdGe A, stdLe A)` of bounded complexes homotopy equivalent to complexes supported in degrees `≥ 0` and `≤ 0` respectively forms a bounded weight structure on `TauCeti.HomotopyCategory.Bounded A`, using brutal truncations for weight decompositions.
3. **Core identification (`standardWeightStructure_core_eq_essImage`)**: the core of `standardWeightStructure A` equals `(HomotopyCategory.Bounded.singleFunctor A 0).essImage`, so `(singleFunctor A 0).essImage` is stable under retracts in `HomotopyCategory.Bounded A` whenever `A` is weakly idempotent complete (`isStableUnderRetracts_singleFunctor_essImage`).
4. **Concrete `[Nontrivial]` witness on `FGModuleCat.{0} ℚ`**: `standardWeightStructure (FGModuleCat.{0} ℚ)` is a bounded weight structure with nonzero object `fgModuleCatRatSingleObj` in its core whose shift by `1` lies outside `ge` and outside `core`.

**Main declarations**

- `CategoryTheory.Triangulated.stdGe`, `CategoryTheory.Triangulated.stdGe_iff`, `CategoryTheory.Triangulated.stdLe`, `CategoryTheory.Triangulated.stdLe_iff`.
- `CategoryTheory.Triangulated.isStrictlyGE_of_homotopyRetract`, `CategoryTheory.Triangulated.isStrictlyLE_of_homotopyRetract`, `CategoryTheory.Triangulated.isStableUnderRetracts_stdGe`, `CategoryTheory.Triangulated.isStableUnderRetracts_stdLe`.
- `CategoryTheory.Triangulated.hom_eq_zero_of_stdGe_of_stdLe`, `CategoryTheory.Triangulated.exists_triangle_std`, `CategoryTheory.Triangulated.standardWeightStructure`, `CategoryTheory.Triangulated.standardWeightStructure_ge`, `CategoryTheory.Triangulated.standardWeightStructure_le`, `CategoryTheory.Triangulated.standardWeightStructure_isBounded`, `CategoryTheory.Triangulated.standardWeightStructure_core_eq_essImage`, `CategoryTheory.Triangulated.isStableUnderRetracts_singleFunctor_essImage`.
- `CategoryTheory.Triangulated.instNontrivialHomotopyCategoryBoundedFGModuleCatRat`, `CategoryTheory.Triangulated.fgModuleCatRatSingleObj`, `CategoryTheory.Triangulated.not_isZero_fgModuleCatRatSingleObj`, `CategoryTheory.Triangulated.fgModuleCatRatSingleObj_mem_core`, `CategoryTheory.Triangulated.not_ge_shift_fgModuleCatRatSingleObj`, `CategoryTheory.Triangulated.not_mem_core_shift_fgModuleCatRatSingleObj`.

**Literature-linked results**

- *theorem, exact match* — Standard stupid-truncation weight structure (K^{>= 0}, K^{&lt;= 0}) on the bounded homotopy category and single-degree Q[0] witness. (4 declarations; Bondarko 2010; Pauksztello 2008; Schnürer 2011; Aihara & Iyama 2012)
- *theorem, exact match* — Orthogonality, stupid-truncation weight decomposition triangles, boundedness, and core identification with the essential image of degree-0 complexes for the standard weight structure. (7 declarations; Bondarko 2010; Pauksztello 2008; Schnürer 2011)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bondarko 2010](https://doi.org/10.1017/is010012005jkt083), *Weight structures vs. t-structures; weight filtrations, spectral sequences, and complexes*; [Pauksztello 2008](https://doi.org/10.2478/s11533-008-0003-2), *Compact corigid objects in triangulated categories and co-t-structures*; [Schnürer 2011](https://doi.org/10.48550/arxiv.1107.1227), *Homotopy categories and idempotent completeness, weight structures and weight complex functors*; [Aihara & Iyama 2012](https://doi.org/10.1112/jlms/jdr055), *Silting mutation in triangulated categories*


### Strong Generators, Permanence, and Finite Ordered Semiorthogonal Decompositions

`PaperLib.CategoryTheory.Triangulated.StrongGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/StrongGeneration.lean) · 44 public theorems · 6 definitions · 743 lines

Strong generators in pretriangulated and triangulated categories, permanence of strong generation under retract-surjective triangulated functors and admissible projections, finite ordered semiorthogonal decompositions (`ObjectProperty.listExtension`, `ObjectProperty.IsOrderedSemiorthogonalDecomp`), strong-generation inheritance on every component of a finite ordered semiorthogonal decomposition, and concrete `[Nontrivial]` derived-category witnesses:

1. **Strong generators and equivalences**:
- `Triangulated.IsStrongGenerator` and `Triangulated.HasStrongGenerator`, with characterizations via positive thickenings (`Triangulated.isStrongGenerator_iff_exists_pos`), Mathlib's `ObjectProperty.IsStrongTriangulatedGenerator`, and uniform bounds on `Triangulated.objLevel`.
- Isomorphism and shift invariance (`Triangulated.isStrongGenerator_congr_iso`, `Triangulated.isStrongGenerator_shift_iff`).
2. **Permanence under triangulated projections and admissible subcategories**:
- Retract-surjective and essentially surjective triangulated functors (`Triangulated.thickening_singleton_map_eq_top`, `Triangulated.isStrongGenerator_obj_of_exists_retract`, `Triangulated.hasStrongGenerator_of_exists_retract`, `Triangulated.hasStrongGenerator_of_essSurj`, `Triangulated.hasStrongGenerator_equiv_iff`).
- Left- and right-admissible subcategories and binary semiorthogonal decompositions (`Triangulated.hasStrongGenerator_of_isLeftAdmissible`, `Triangulated.hasStrongGenerator_of_isRightAdmissible`, `Triangulated.hasStrongGenerator_left_of_isSemiorthogonalDecomposition`, `Triangulated.hasStrongGenerator_right_of_isSemiorthogonalDecomposition`).
3. **Finite ordered semiorthogonal decompositions**:
- Iterated extension products `ObjectProperty.listExtension` and finite ordered semiorthogonal decompositions `ObjectProperty.IsOrderedSemiorthogonalDecomp` generalizing `ObjectProperty.IsSemiorthogonalDecomposition`.
- `Triangulated.hasStrongGenerator_of_isOrderedSemiorthogonalDecomp`: every component of a finite ordered semiorthogonal decomposition inherits a strong generator from `C`.
4. **Domain-authentic `[Nontrivial]` derived witnesses**:
- Negative witness `Triangulated.not_isStrongGenerator_single_zmod2_derivedInt` on `DerivedCategory (ModuleCat.{0} ℤ)`.
- Cohomology splitting `Triangulated.exists_iso_biproduct_single_fgRat`, positive witness `Triangulated.hasStrongGenerator_boundedDerivedFGModuleCatRat`, and negative witness `Triangulated.not_isStrongGenerator_zero_boundedDerivedFGModuleCatRat` on `DerivedCategory.Bounded (FGModuleCat.{0} ℚ)`.

**Main declarations**

- `Triangulated.IsStrongGenerator`, `Triangulated.HasStrongGenerator`, `Triangulated.isStrongGenerator_iff_exists_pos`, `Triangulated.isStrongGenerator_iff_isStrongTriangulatedGenerator_singleton`, `Triangulated.isStrongGenerator_iff_exists_objLevel_le`.
- `Triangulated.thickening_singleton_map_eq_top`, `Triangulated.isStrongGenerator_obj_of_exists_retract`, `Triangulated.hasStrongGenerator_of_exists_retract`, `Triangulated.isStrongGenerator_obj_of_essSurj`, `Triangulated.hasStrongGenerator_of_essSurj`, `Triangulated.isStrongGenerator_obj_of_adjunction_right`, `Triangulated.hasStrongGenerator_of_adjunction_right`, `Triangulated.isStrongGenerator_obj_of_adjunction_left`, `Triangulated.hasStrongGenerator_of_adjunction_left`, `Triangulated.isStrongGenerator_equiv_iff`, `Triangulated.hasStrongGenerator_equiv_iff`.
- `Triangulated.isStrongGenerator_leftAdjoint_obj`, `Triangulated.hasStrongGenerator_of_isLeftAdmissible`, `Triangulated.isStrongGenerator_rightAdjoint_obj`, `Triangulated.hasStrongGenerator_of_isRightAdmissible`, `Triangulated.hasStrongGenerator_left_of_isSemiorthogonalDecomposition`, `Triangulated.hasStrongGenerator_right_of_isSemiorthogonalDecomposition`.
- `ObjectProperty.listExtension`, `ObjectProperty.IsOrderedSemiorthogonalDecomp`, `ObjectProperty.isOrderedSemiorthogonalDecomp_pair_iff`, `ObjectProperty.listExtension_le_of_isTriangulatedClosed₂`, `Triangulated.hasStrongGenerator_of_isOrderedSemiorthogonalDecomp`.
- `Triangulated.not_isStrongGenerator_single_zmod2_derivedInt`, `Triangulated.bRatLine`, `Triangulated.not_isZero_bRatLine`, `Triangulated.exists_iso_biproduct_single_fgRat`, `Triangulated.isStrongGenerator_boundedDerivedRatLine`, `Triangulated.hasStrongGenerator_boundedDerivedFGModuleCatRat`, `Triangulated.not_isStrongGenerator_zero_boundedDerivedFGModuleCatRat`.

**Literature-linked results**

- *theorem, exact match* — Strong generators (&lt;G>_n = T), finite iterated extension products, and finite ordered semiorthogonal decompositions T = &lt;A_1, ..., A_n>. (4 declarations; Bondal & Van den Bergh 2003; Rouquier 2007; Orlov 2009; Avramov, Buchweitz, Iyengar & Miller 2009)
- *theorem, exact match* — Characterization via uniform object level bounds, permanence under retract-surjective triangulated functors and admissible projections, inheritance on every component of an ordered SOD, and D^b(Q) vs D(Z) witnesses. (10 declarations; Bondal & Van den Bergh 2003; Rouquier 2007; Orlov 2009; Avramov, Buchweitz, Iyengar & Miller 2009)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Bondal & Van den Bergh 2003](https://doi.org/10.17323/1609-4514-2003-3-1-1-36), *Generators and representability of functors in commutative and noncommutative geometry*; [Rouquier 2007](https://doi.org/10.1017/is008004024jkt010), *Dimensions of triangulated categories*; [Orlov 2009](https://doi.org/10.17323/1609-4514-2009-9-1-143-149), *Remarks on Generators and Dimensions of Triangulated Categories*; [Avramov, Buchweitz, Iyengar & Miller 2009](https://doi.org/10.1016/j.aim.2009.10.009), *Homology of perfect complexes*


### Abelian `ℤ`-Torsion, HRS Tilting, Induced `t`-Structures, and Fracture Detection

`PaperLib.CategoryTheory.Triangulated.TorsionTStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/TorsionTStructure.lean) · 64 public theorems · 18 definitions · 1,224 lines

This module develops five domain-agnostic components connecting abelian $\mathbb{Z}$-torsion, tilted and induced $t$-structures, and triangulated rational-and-mod-$n$ fracture detection:

1. **Abelian $\mathbb{Z}$-torsion and torsion-free objects** (`CategoryTheory.Abelian`): `isTorsionFree`, `isNTorsion n`, `isRationalTorsion`, and `HasEnoughTorsionFree`, with isomorphism/zero/subobject/quotient/extension/biproduct closures, Hom-orthogonality (`isZero_hom_of_isRationalTorsion_of_isTorsionFree`), the mod-$n$ cokernel functor `modNFunctor` with reflection `modNTorsionAdjunction` and counit isomorphism `modNTorsionCounitIso`, and agreement with `ModuleCat.intTorsionFreeClass` and `NoZeroSMulDivisors ℤ` on `ModuleCat ℤ` plus `hasEnoughTorsionFree_moduleCat_int`.
2. **Happel–Reiten–Smalø (HRS) torsion-pair tilting** (`CategoryTheory.Triangulated.TStructure`): cohomological tilt `t.cohomologicalTilt T F hTF` of a `t`-structure `t` at a Dickson torsion pair `(T, F)` on `t.heart.FullSubcategory`, its membership/heart API, non-degeneracy transfer (`IsNonDegenerate.cohomologicalTilt`), and equivalence transport `IsDicksonTorsionPair.ofEquivalence`.
3. **Fully-faithful-induced and family-induced $t$-structures** (`CategoryTheory.Triangulated.TStructure`): `inducedOfFullyFaithful` and `inducedOfFamily`, `TExact` for structure functors, and non-degeneracy transfer under faithfulness / joint zero-reflection.
4. **Triangulated rational-and-mod-$n$ fracture detection** (`CategoryTheory.Functor`): isomorphism (`isIso_of_fracture`), conservativity (`reflectsIsomorphisms_of_fracture`), unit/counit full-faithfulness (`fullyFaithfulOfAdjunctionFracture`, `fullyFaithfulRightAdjointOfAdjunctionFracture`), and equivalence detection via distinguished-triangle covers, counit fracture, two-class extension covers, and strictly `S`-torsion / `S`-local generation (`isEquivalence_of_adjunction_fracture_of_rational_torsion`).
5. **Concrete `[Nontrivial]` witnesses**: witnesses on `ModuleCat.{0} ℤ` (`ℤ` vs `ZMod 2`), `DerivedCategory.heartEquivalence`, and `DerivedCategory.cohomologicalTilt_int_separation_witness` separating `cohomologicalTilt` from `t` on `(ZMod 2)[-1]` and `(ZMod 2)[0]`.

**Main declarations**

- `CategoryTheory.Abelian.isTorsionFree`, `CategoryTheory.Abelian.isNTorsion`, `CategoryTheory.Abelian.isRationalTorsion`, `CategoryTheory.Abelian.HasEnoughTorsionFree`, `CategoryTheory.Abelian.isZero_hom_of_isRationalTorsion_of_isTorsionFree`, `CategoryTheory.Abelian.modNFunctor`, `CategoryTheory.Abelian.modNTorsionFunctor`, `CategoryTheory.Abelian.modNTorsionAdjunction`, `CategoryTheory.Abelian.modNTorsionCounitIso`, `CategoryTheory.Abelian.isTorsionFree_moduleCat_int_eq`, `CategoryTheory.Abelian.isTorsionFree_moduleCat_int_iff_noZeroSMulDivisors`, `CategoryTheory.Abelian.hasEnoughTorsionFree_moduleCat_int`, `CategoryTheory.Abelian.IsDicksonTorsionPair.ofEquivalence`.
- `CategoryTheory.Triangulated.TStructure.cohomologicalTilt`, `CategoryTheory.Triangulated.TStructure.isLE_cohomologicalTilt_iff`, `CategoryTheory.Triangulated.TStructure.isGE_cohomologicalTilt_iff`, `CategoryTheory.Triangulated.TStructure.mem_heart_cohomologicalTilt_iff`, `CategoryTheory.Triangulated.TStructure.IsNonDegenerate.cohomologicalTilt`.
- `CategoryTheory.Triangulated.TStructure.inducedOfFullyFaithful`, `CategoryTheory.Triangulated.TStructure.tExact_inducedOfFullyFaithful`, `CategoryTheory.Triangulated.TStructure.isNonDegenerate_inducedOfFullyFaithful`, `CategoryTheory.Triangulated.TStructure.inducedOfFamily`, `CategoryTheory.Triangulated.TStructure.tExact_inducedOfFamily`, `CategoryTheory.Triangulated.TStructure.isNonDegenerate_inducedOfFamily`.
- `CategoryTheory.Functor.isIso_of_fracture`, `CategoryTheory.Functor.reflectsIsomorphisms_of_fracture`, `CategoryTheory.Functor.isIso_unit_of_fracture`, `CategoryTheory.Functor.fullyFaithfulOfAdjunctionFracture`, `CategoryTheory.Functor.isIso_counit_of_fracture`, `CategoryTheory.Functor.fullyFaithfulRightAdjointOfAdjunctionFracture`, `CategoryTheory.Functor.isEquivalence_of_adjunction_fracture_of_distTriang`, `CategoryTheory.Functor.isEquivalence_of_adjunction_fracture_of_counit`, `CategoryTheory.Functor.isEquivalence_of_adjunction_fracture_of_extension_cover`, `CategoryTheory.Functor.isEquivalence_of_adjunction_fracture_of_rational_torsion`.
- `DerivedCategory.heartEquivalence`, `CategoryTheory.Abelian.isTorsionFree_int`, `CategoryTheory.Abelian.not_isNTorsion_two_int`, `CategoryTheory.Abelian.isNTorsion_two_zmodTwo`, `CategoryTheory.Abelian.not_isTorsionFree_zmodTwo`, `DerivedCategory.cohomologicalTilt_int_separation_witness`.

**Literature-linked results**

- *theorem, exact match* — Dickson torsion pairs, n-torsion and rational-torsion subcategories, cohomological and family-induced t-structures, and Bousfield-style adjunction-fracture equivalences. (8 declarations; Dickson 1966; Happel, Reiten & SmaløSverre 1996; Bousfield 1979; Beligiannis & Reiten 2007)
- *theorem, close match* — Orthogonality and invariance of Dickson torsion pairs, nondegeneracy of cohomological tilts, family-induced t-exact structures, Bousfield fracture equivalences, and D(Z) cohomological tilt witness. (8 declarations; Dickson 1966; Happel, Reiten & SmaløSverre 1996; Zhou & Zhu 2013; Bousfield 1979)

**Sources**: Beilinson, Bernstein, Deligne & Gabber 2018, *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Dickson 1966](https://doi.org/10.1090/s0002-9947-1966-0191935-0), *A torsion theory for Abelian categories*; [Happel, Reiten & SmaløSverre 1996](https://doi.org/10.1090/memo/0575), *Tilting in abelian categories and quasitilted algebras*; [Bousfield 1979](https://doi.org/10.1016/0040-9383(79)90018-1), *The localization of spectra with respect to homology*; [Beligiannis & Reiten 2007](https://doi.org/10.1090/memo/0883), *Homological and homotopical aspects of torsion theories*; [Zhou & Zhu 2013](https://doi.org/10.1112/jlms/jdt059), *T-structures and torsion pairs in a 2-Calabi-Yau triangulated category*


### Step-Nilpotent Sequential Towers, Thick Tower-Vanishing Closure, and Torsion Propagation

`PaperLib.CategoryTheory.Triangulated.TowerVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/TowerVanishing.lean) · 59 public theorems · 7 definitions · 887 lines

This module develops pretriangulated, triangulated, and abelian theory for step-$d$ nilpotent sequential towers (`ℕᵒᵖ ⥤ C`), thick triangulated closure of eventually step-null object properties, octahedral prime-power scalar-cone propagation, and homotopy-category strict-torsion cone annihilation, together with concrete examples on `HomotopyCategory (ModuleCat.{0} ℤ) (.up ℤ)`.

**Main declarations**

- `CategoryTheory.IsStepNullTower`, `CategoryTheory.IsStepNullTower.map_eq_zero`, `CategoryTheory.IsStepNullTower.mono`, `CategoryTheory.IsStepNullTower.of_retract`, `CategoryTheory.IsStepNullTower.isProZero`, `CategoryTheory.isZero_of_isLimit_of_isStepNullTower`: step-$d$ nilpotent sequential towers, pro-zero bridge, and limit-cone vanishing.
- `CategoryTheory.ObjectProperty.isStepNullTower`, `CategoryTheory.ObjectProperty.eventuallyStepNullTower`, `CategoryTheory.ObjectProperty.isStepNullTower_obj₂_add_of_distTriang`, `CategoryTheory.ObjectProperty.instIsThickEventuallyStepNullTower`, `CategoryTheory.ObjectProperty.isZero_of_isLimit_of_eventuallyStepNullTower`: step-null object properties and thick triangulated closure for towers of triangulated functors.
- `CategoryTheory.ObjectProperty.annihilatedBy`, `CategoryTheory.ObjectProperty.singleScalarCone`, `CategoryTheory.ObjectProperty.sq_pow_zsmul_id_eq_zero_of_distTriang_pow_scalar`, `CategoryTheory.ObjectProperty.prop_of_distTriang_pow_scalar_of_isThick`, `CategoryTheory.ObjectProperty.thickClosure_singleScalarCone`, `CategoryTheory.ObjectProperty.isStrictlyTorsion_powers_le_of_sq_zsmul_id_eq_zero`, `CategoryTheory.ObjectProperty.isZero_of_isLimit_of_cone_scalar_pow`, `CategoryTheory.ObjectProperty.isStrictlyTorsion_powers_le_of_shortExact`: octahedral prime-power scalar-cone propagation, abelian short-exact torsion filtration, and tower collapse.
- `HomotopyCategory.zsmul_id_eq_zero_of_distTriang_scalar`, `HomotopyCategory.thickClosure_annihilatedBy_eq_isStrictlyTorsion`, `HomotopyCategory.isZero_of_isLimit_of_cone_scalar_pow`: strict `s`-torsion of scalar mapping cones in `HomotopyCategory A (.up ℤ)` and sharp tower-limit collapse.
- `HomotopyCategory.zmodFourDoubleTower`, `HomotopyCategory.doubleIdTower`, `HomotopyCategory.isStepNullTower_zmodFourDoubleTower`, `HomotopyCategory.not_isStepNullTower_const_zmod_two`, `HomotopyCategory.mem_thickClosure_two_torsion_single_zmod_four`, `HomotopyCategory.not_mem_thickClosure_two_torsion_single_int`, `HomotopyCategory.eventuallyStepNullTower_doubleIdTower_single_zmod_four`, `HomotopyCategory.not_eventuallyStepNullTower_doubleIdTower_single_int`: concrete positive and negative examples on `HomotopyCategory (ModuleCat.{0} ℤ) (.up ℤ)`.

**Literature-linked results**

- *theorem, close match* — d-step-null and eventually-step-null inverse towers, objects annihilated by a scalar, and single-scalar cones. (5 declarations; Christensen 1998; Bousfield 1979; Neeman 1996)
- *theorem, close match* — Pro-zero and categorical-limit vanishing of step-null towers, triangulated stability, scalar-power nilpotence on extensions, thick closure of scalar cones, and K(Z) tower witnesses. (9 declarations; Christensen 1998; Bousfield 1979; Neeman 1996; Neeman 2001)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Christensen 1998](https://doi.org/10.1006/aima.1998.1735), *Ideals in Triangulated Categories: Phantoms, Ghosts and Skeleta*; [Bousfield 1979](https://doi.org/10.1016/0040-9383(79)90018-1), *The localization of spectra with respect to homology*; [Neeman 1996](https://doi.org/10.1090/s0894-0347-96-00174-9), *The Grothendieck duality theorem via Bousfield’s techniques and Brown representability*


### Retract Closure, Functor-Acyclic Kernels, and Distinguished Triangle Functors

`PaperLib.CategoryTheory.Triangulated.TriangleFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/TriangleFunctor.lean) · 56 public theorems · 5 definitions · 980 lines

Let `C` and `D` be categories, with `C` and `D` pretriangulated where triangulated structures are invoked. This module establishes the foundational structural properties of distinguished triangles, functor-acyclic object kernels (`CategoryTheory.Functor.kernel`), and diagram-valued distinguished triangle functors:

1. **Rickard–Neeman retract closure** (`CategoryTheory.Pretriangulated.distinguished_of_retract`): in any pretriangulated category `C`, every retract in `Triangle C` of a distinguished triangle is distinguished.
2. **Functor-acyclic kernels, thick closure, Verdier localizers, and conservativity** (`CategoryTheory.Functor.kernel`): for any functor `F : C ⥤ D`, Mathlib's `F.kernel` (`ObjectProperty.inverseImage IsZero F`) consists of the objects sent by `F` to zero objects. Building on Mathlib and `TauCeti`'s isomorphism, retract, and triangulated closure instances on `F.kernel`, we establish zero-containment without `HasZeroObject D` (`CategoryTheory.Functor.instContainsZeroKernel`), shift stability of `IsZero` and `F.kernel` (`CategoryTheory.instIsStableUnderShiftIsZero`, `CategoryTheory.Functor.kernel_shift_iff`), binary and finite biproduct characterizations (`CategoryTheory.Functor.kernel_biprod_iff`, `CategoryTheory.Functor.kernel_biproduct_iff`), `2`-out-of-`3` closure on distinguished triangles (`CategoryTheory.Functor.kernel_ext₁`, `CategoryTheory.Functor.kernel_ext₂`, `CategoryTheory.Functor.kernel_ext₃`), single-vertex vanishing criteria (`CategoryTheory.Functor.kernel_obj₃_iff_isIso_map_mor₁`, `CategoryTheory.Functor.kernel_obj₁_iff_isIso_map_mor₂`, `CategoryTheory.Functor.kernel_obj₂_iff_isIso_map_mor₃`), Verdier localizer characterization (`CategoryTheory.Functor.trW_kernel_iff`, `CategoryTheory.Functor.trW_kernel_eq`), and conservativity (`CategoryTheory.Functor.reflectsIsomorphisms_iff_forall_isZero_of_kernel`, `CategoryTheory.Functor.reflectsIsomorphisms_iff_kernel_eq_isZero`).
3. **Distinguished triangle functors and single-term concentration** (`CategoryTheory.Functor.IsDistinguishedTriangle`): a functor `T : J ⥤ Triangle C` is a distinguished triangle functor if every object `j : J` maps to a distinguished triangle in `C`. We establish closure under natural isomorphism, precomposition, rotation, inverse rotation, triangle shifts, and triangulated postcomposition (including fully faithful reflection `CategoryTheory.Functor.isDistinguishedTriangle_mapTriangle_iff`), instantiate contractible and `t`-structure truncation triangle functors, and construct vertex-concentration natural isomorphisms `T ⋙ Triangle.π₂ ≅ T ⋙ Triangle.π₃` and `T ⋙ Triangle.π₁ ≅ T ⋙ Triangle.π₂` when an outer vertex vanishes objectwise.
4. **Homotopy-category witnesses**: we characterize when a single-degree complex in `HomotopyCategory A (ComplexShape.up ℤ)` is zero (`HomotopyCategory.isZero_singleFunctor_obj_iff`), and on the nontrivial homotopy category `HomotopyCategory (ModuleCat.{0} ℤ) (ComplexShape.up ℤ)` we exhibit genuine positive and negative witnesses for `CategoryTheory.Pretriangulated.distinguished_of_retract`, `CategoryTheory.Functor.kernel`, and `CategoryTheory.Functor.IsDistinguishedTriangle`.

**Main declarations**

- `CategoryTheory.Pretriangulated.distinguished_of_retract`: Rickard–Neeman closure of distinguished triangles under retracts in `Triangle C`.
- `CategoryTheory.instIsStableUnderShiftIsZero`, `CategoryTheory.Functor.instContainsZeroKernel`, `CategoryTheory.Functor.kernel_def`, `CategoryTheory.Functor.mem_kernel_iff`, `CategoryTheory.Functor.kernel_of_isZero`, `CategoryTheory.Functor.kernel_zero`, `CategoryTheory.Functor.kernel_eq_of_natIso`, `CategoryTheory.Functor.kernel_of_full_of_faithful_iff`, `CategoryTheory.Functor.kernel_comp_iff_of_full_of_faithful`, `CategoryTheory.Functor.kernel_biprod_iff`, `CategoryTheory.Functor.kernel_biproduct_iff`, `CategoryTheory.Functor.kernel_shift_iff`: shift, zero, biproduct, and membership API for `Functor.kernel`.
- `CategoryTheory.Functor.kernel_ext₁`, `CategoryTheory.Functor.kernel_ext₂`, `CategoryTheory.Functor.kernel_ext₃`, `CategoryTheory.Functor.kernel_obj₃_iff_isIso_map_mor₁`, `CategoryTheory.Functor.kernel_obj₁_iff_isIso_map_mor₂`, `CategoryTheory.Functor.kernel_obj₂_iff_isIso_map_mor₃`, `CategoryTheory.Functor.trW_kernel_iff`, `CategoryTheory.Functor.trW_kernel_eq`, `CategoryTheory.Functor.reflectsIsomorphisms_iff_forall_isZero_of_kernel`, `CategoryTheory.Functor.reflectsIsomorphisms_iff_kernel_eq_isZero`: `2`-out-of-`3` closure, Verdier localizer characterization, and conservativity equivalence for `F.kernel`.
- `CategoryTheory.Functor.IsDistinguishedTriangle`, `CategoryTheory.Functor.isDistinguishedTriangle_iff`, `CategoryTheory.Functor.obj_distinguished`, `CategoryTheory.Pretriangulated.Triangle.obj₂IsoObj₃OfIsZero₁`, `CategoryTheory.Pretriangulated.Triangle.obj₂IsoObj₃OfIsZero₁_def`, `CategoryTheory.Pretriangulated.Triangle.obj₁IsoObj₂OfIsZero₃`, `CategoryTheory.Pretriangulated.Triangle.obj₁IsoObj₂OfIsZero₃_def`, `CategoryTheory.Functor.compPi₂IsoCompPi₃OfIsZero₁`, `CategoryTheory.Functor.compPi₂IsoCompPi₃OfIsZero₁_def`, `CategoryTheory.Functor.compPi₁IsoCompPi₂OfIsZero₃`, `CategoryTheory.Functor.compPi₁IsoCompPi₂OfIsZero₃_def`: distinguished triangle functor mixin, permanence instances, and single-term concentration isomorphisms.
- `HomotopyCategory.isZero_singleFunctor_obj_iff`, `CategoryTheory.Functor.nontrivial_homotopyCategory_moduleCat`, `CategoryTheory.Functor.nontrivial_homotopyCategory_moduleCat_int`, `CategoryTheory.Functor.exists_proper_retract_distinguished_homotopyCategory_int`, `CategoryTheory.Functor.kernel_homologyFunctor_singleFunctor_of_ne`, `CategoryTheory.Functor.not_kernel_homologyFunctor_singleFunctor_self`, `CategoryTheory.Functor.exists_kernel_homotopyCategory_int`, `CategoryTheory.Functor.exists_not_kernel_homotopyCategory_int`, `CategoryTheory.Functor.exists_isDistinguishedTriangle_homotopyCategory_int`, `CategoryTheory.Functor.exists_not_isDistinguishedTriangle_homotopyCategory_int`: single-complex zero characterization and nontrivial positive and negative homotopy-category witnesses over `ℤ`.

**Literature-linked results**

- *theorem, close match* — Object-property predicate characterizing triangles mapped into distinguished triangles by a functor. (1 declaration; Verdier 1996; Neeman 2001)
- *theorem, exact match* — Distinguishedness of retracts of distinguished triangles, thick triangulated kernel ker(F), conservativity iff ker(F) = 0, and homology-functor kernel witnesses. (9 declarations; Verdier 1996; Neeman 2001; Happel 1988; Krause 2021)

**Sources**: [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Two-Periodic and Twisted Two-Periodic Structures

`PaperLib.CategoryTheory.Triangulated.TwistedPeriodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/TwistedPeriodic.lean) · 78 public theorems · 19 definitions · 1,001 lines

For a category `C` with `[HasShift C ℤ]`, a `2`-periodic structure is a natural isomorphism `𝟭 C ≅ shiftFunctor C (2 : ℤ)`, and for an endofunctor `Λ : C ⥤ C`, a `Λ`-twisted `2`-periodic structure is a natural isomorphism `𝟭 C ≅ Λ ⋙ shiftFunctor C (2 : ℤ)`. We establish iterated even-shift periodicity (`isoEvenShift`), untwisting bijections (`equivTwoPeriodicId`, `untwistEquiv`), the simply transitive `(CatCenter C)ˣ`-torsor action (`diff`), equivariant transport along shift-commuting equivalences (`transport`, `PreservesTwoPeriodic`), and concrete positive and negative witnesses on matrix factorizations `HMF(S, w)` and `HomotopyCategory (ModuleCat R) (ComplexShape.up ℤ)`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.CatCenter.unitsToNatIso`, `PaperLib.CategoryTheory.CatCenter.natIsoToUnits`: central units as `𝟭 C ≅ 𝟭 C`.
- `PaperLib.CategoryTheory.TwoPeriodicStructure`, `PaperLib.CategoryTheory.TwoPeriodicStructure.toIso`, `PaperLib.CategoryTheory.TwoPeriodicStructure.isoEvenShift`, `PaperLib.CategoryTheory.TwoPeriodicStructure.prod`: `2`-periodic structures, iterated even-shift isomorphisms `𝟭 C ≅ shiftFunctor C (2 * n)`, and componentwise products.
- `PaperLib.CategoryTheory.TwistedTwoPeriodicStructure`, `PaperLib.CategoryTheory.TwistedTwoPeriodicStructure.toIso`, `PaperLib.CategoryTheory.TwistedTwoPeriodicStructure.equivTwoPeriodicId`, `PaperLib.CategoryTheory.TwistedTwoPeriodicStructure.untwistEquiv`: `Λ`-twisted `2`-periodic structures and untwisting bijections.
- `PaperLib.CategoryTheory.TwistedTwoPeriodicStructure.instMulActionCatCenterUnits`, `PaperLib.CategoryTheory.TwistedTwoPeriodicStructure.diff`, `PaperLib.CategoryTheory.TwoPeriodicStructure.instMulActionCatCenterUnits`, `PaperLib.CategoryTheory.TwoPeriodicStructure.diff`: simply transitive `(CatCenter C)ˣ`-torsor actions and difference ratios.
- `PaperLib.CategoryTheory.TwoPeriodicStructure.transport`, `PaperLib.CategoryTheory.PreservesTwoPeriodic`: transport along shift-commuting equivalences and the stabilizer predicate.
- `PaperLib.MatrixFactorization.HomotopyCategory.idIsoParityShiftCompParityShift`, `PaperLib.MatrixFactorization.HomotopyCategory.canonicalTwoPeriodicStructure`: canonical `2`-periodic structure on `HMF(S, w)`.

**Main results**

- `PaperLib.CategoryTheory.TwistedTwoPeriodicStructure.existsUnique_smul_eq`, `PaperLib.CategoryTheory.TwistedTwoPeriodicStructure.untwistEquiv_smul`, `PaperLib.CategoryTheory.TwoPeriodicStructure.existsUnique_smul_eq`: free and transitive `(CatCenter C)ˣ`-torsor actions and equivariance of untwisting.
- `PaperLib.CategoryTheory.TwoPeriodicStructure.transport_smul`, `PaperLib.CategoryTheory.TwoPeriodicStructure.transport_refl`, `PaperLib.CategoryTheory.TwoPeriodicStructure.transport_trans`, `PaperLib.CategoryTheory.preservesTwoPeriodic_iff`, `PaperLib.CategoryTheory.preservesTwoPeriodic_smul_iff`: functoriality and equivariance of transport and stabilizer characterization.
- `PaperLib.MatrixFactorization.HomotopyCategory.neg_one_smul_canonicalTwoPeriodicStructure_ne`, `PaperLib.MatrixFactorization.HomotopyCategory.preservesTwoPeriodic_refl_rat`, `PaperLib.MatrixFactorization.HomotopyCategory.not_preservesTwoPeriodic_braiding_rat`, `PaperLib.CategoryTheory.isEmpty_twoPeriodicStructure_homotopyCategory_moduleCat`, `PaperLib.CategoryTheory.isEmpty_twoPeriodicStructure_homotopyCategory_moduleCat_rat`: positive, nontrivial-action, and negative witnesses on `HMF(S, w)` and `HomotopyCategory (ModuleCat R) (ComplexShape.up ℤ)`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Eisenbud 1980](https://doi.org/10.1090/s0002-9947-1980-0570778-7), *Homological Algebra on a Complete Intersection, with an Application to Group Representations*; [Orlov 2009](https://doi.org/10.1007/978-0-8176-4747-6_16), *Derived Categories of Coherent Sheaves and Triangulated Categories of Singularities*


### Morphism-Generated Verdier Quotients, Localizing Closures, and Local Objects

`PaperLib.CategoryTheory.Triangulated.VerdierQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/VerdierQuotient.lean) · 18 public theorems · 5 definitions · 256 lines

Given any morphism property `W : MorphismProperty C` in a triangulated category `C`, this module constructs the cone-object property `W.coneObjects`, its localizing closure `W.localizingSubcategory = W.coneObjects.localizingClosure`, the triangulated Verdier quotient `W.VerdierLocalization`, the localization functor `W.verdierLocalizationFunctor`, and the right orthogonal class `W.localObjects = W.localizingSubcategory.rightOrthogonal` of `W`-local objects. We prove that `W.verdierLocalizationFunctor` inverts all morphisms in `W`, annihilates `W.localizingSubcategory`, induces bijections on Hom-sets into `W`-local objects, makes precomposition along `W`-morphisms bijective into `W`-local objects, and restricts to a fully faithful functor on `W.localObjects`, together with a non-zero `⊥`-local example in `DerivedCategory (ModuleCat ℤ)`.

**Main declarations**

- `CategoryTheory.MorphismProperty.coneObjects`, `CategoryTheory.MorphismProperty.localizingSubcategory`, `CategoryTheory.MorphismProperty.le_localizingSubcategory_trW`.
- `CategoryTheory.MorphismProperty.VerdierLocalization`, `CategoryTheory.MorphismProperty.verdierLocalizationFunctor`, `CategoryTheory.MorphismProperty.verdierLocalizationFunctor_inverts`, `CategoryTheory.MorphismProperty.isZero_verdierLocalizationFunctor_obj`.
- `CategoryTheory.MorphismProperty.localObjects`, `CategoryTheory.MorphismProperty.verdierLocalizationFunctor_map_bijective_of_local`, `CategoryTheory.MorphismProperty.precomp_bijective_of_local`, `CategoryTheory.MorphismProperty.full_ι_comp_verdierLocalizationFunctor`, `CategoryTheory.MorphismProperty.faithful_ι_comp_verdierLocalizationFunctor`.
- `CategoryTheory.MorphismProperty.localObjects_bot_eq_top`, `CategoryTheory.MorphismProperty.isZero_of_mem_localObjects_top`, `CategoryTheory.MorphismProperty.exists_nonZero_bot_localObject_derivedInt`.

**Literature-linked results**

- *theorem, exact match* — Cones of a morphism class, generated localizing subcategory, Verdier localization T/W, quotient functor, and W-local objects. (5 declarations; Verdier 1996; Neeman 2001; Krause 2010; Bousfield 1979)
- *theorem, exact match* — Universal inversion and kernel annihilation of Verdier quotient, Hom-bijection Hom_T(X, Y) ≅ Hom_{T/W}(QX, QY) for W-local targets, and full faithfulness of the W-local embedding. (7 declarations; Verdier 1996; Neeman 2001; Krause 2010; Bousfield 1979)

**Sources**: [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Krause 2010](https://arxiv.org/abs/0806.1324), *Triangulated Categories: Localization theory for triangulated categories*; [Bousfield 1979](https://doi.org/10.1016/0040-9383(79)90018-1), *The localization of spectra with respect to homology*


### Weight Structures (Co-$t$-Structures), Orthogonality, Duality, and Core Filtrations

`PaperLib.CategoryTheory.Triangulated.WeightStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Triangulated/WeightStructure.lean) · 19 public theorems · 5 definitions · 522 lines

This module develops Bondarko's theory of weight structures (Pauksztello's co-$t$-structures) on pretriangulated categories:

1. **Weight structures and core (`WeightStructure`, `WeightStructure.core`)**: axioms for a weight structure $(\mathcal{U}_{\ge 0}, \mathcal{U}_{\le 0})$, automatic zero-object, isomorphism, binary-product, retract, and extension closures, Bondarko's orthogonal characterizations `ge_iff_hom_eq_zero` and `le_iff_hom_eq_zero`, shift monotonicity (`ge_shift_of_le`, `le_shift_of_le`), and presilting orthogonality of the core (`hom_eq_zero_of_core_shift`).
2. **Opposite weight structure (`WeightStructure.op`)**: reversal $(\mathcal{U}_{\le 0}^{\mathrm{op}}, \mathcal{U}_{\ge 0}^{\mathrm{op}})$ on `Cᵒᵖ` preserving the core (`core_op`) and boundedness (`IsBounded.op`).
3. **Bounded weight structures and finite core filtrations (`WeightStructure.IsBounded`, `ObjectProperty.negShiftFilt`)**: characterization `isBounded_iff`, the Aihara–Iyama filtration `mem_negShiftFilt_core_of_ge_le` and `ge_eq_iSup_negShiftFilt_core`, and Bondarko's triangulated generation theorem `isBounded_triangulated_generation` showing that the core of a bounded weight structure generates `C` as a triangulated category.

**Main declarations**

- `CategoryTheory.Triangulated.WeightStructure`, `CategoryTheory.Triangulated.WeightStructure.core`, `CategoryTheory.Triangulated.WeightStructure.core_def`, `CategoryTheory.Triangulated.WeightStructure.core_iff`.
- `CategoryTheory.Triangulated.WeightStructure.ge_iff_hom_eq_zero`, `CategoryTheory.Triangulated.WeightStructure.le_iff_hom_eq_zero`, `CategoryTheory.Triangulated.WeightStructure.ge_shift_of_le`, `CategoryTheory.Triangulated.WeightStructure.le_shift_of_le`, `CategoryTheory.Triangulated.WeightStructure.hom_eq_zero_of_core_shift`.
- `CategoryTheory.Triangulated.WeightStructure.op`, `CategoryTheory.Triangulated.WeightStructure.core_op`.
- `CategoryTheory.Triangulated.WeightStructure.IsBounded`, `CategoryTheory.Triangulated.WeightStructure.isBounded_iff`, `CategoryTheory.Triangulated.WeightStructure.IsBounded.op`.
- `CategoryTheory.ObjectProperty.negShiftFilt`, `CategoryTheory.ObjectProperty.negShiftFilt_zero`, `CategoryTheory.ObjectProperty.negShiftFilt_succ`, `CategoryTheory.Triangulated.WeightStructure.mem_negShiftFilt_core_of_ge_le`, `CategoryTheory.Triangulated.WeightStructure.ge_eq_iSup_negShiftFilt_core`, `CategoryTheory.Triangulated.WeightStructure.isBounded_triangulated_generation`.

**Literature-linked results**

- *theorem, exact match* — Bondarko weight structures (Pauksztello co-t-structures) (C_{>=0}, C_{&lt;=0}), heart/core C_{>=0} ∩ C_{&lt;=0}, opposite duality, boundedness, and negative shift-filtered core hulls. (5 declarations; Bondarko 2010; Pauksztello 2008; Bondarko & Sosnilo 2017)
- *theorem, exact match* — Orthogonality characterization of weight halves, negative Ext vanishing in the heart, self-duality w^{op}, decomposition of [a,b]-bounded objects into core shifts, and triangulated generation by the heart. (9 declarations; Bondarko 2010; Pauksztello 2008; Bondarko & Sosnilo 2017; Bondarko & Sosnilo 2019)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Bondarko 2010](https://doi.org/10.1017/is010012005jkt083), *Weight structures vs. t-structures; weight filtrations, spectral sequences, and complexes*; [Pauksztello 2008](https://doi.org/10.2478/s11533-008-0003-2), *Compact corigid objects in triangulated categories and co-t-structures*; [Bondarko & Sosnilo 2017](https://doi.org/10.4310/hha.2018.v20.n1.a3), *On constructing weight structures and extending them to idempotent completions*; [Bondarko & Sosnilo 2019](https://doi.org/10.1016/j.jalgebra.2019.07.003), *On purely generated α-smashing weight structures and weight-exact localizations*; [Aihara & Iyama 2012](https://doi.org/10.1112/jlms/jdr055), *Silting mutation in triangulated categories*


