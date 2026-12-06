# Alexander

Area `PaperLib.KnotTheory.Alexander` of DeepMind's PaperLib: 10 modules, 469 public theorems, 127 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Borromean` | 57 | Borromean Link Group, Wirtinger Symmetry, and Fox Jacobian |
| `ConwaySkeinInterop/AlexanderConwayBridge` | 57 | Alexander–Conway Substitution Bridge, Skein Parity, and Palindromic Reciprocity |
| `FoxFreeCalculusBurde/FoxAlexanderModule` | 62 | Fox Free Differential Calculus, Alexander Modules, and Torres–Seifert Reciprocity |
| `FoxFreeDerivConwaySymm/FoxCalculusDeterminant` | 71 | Fox Free Differential Calculus, Wirtinger Jacobians, and Alexander–Conway Symmetry |
| `GridRecutPairingInterop/RecutSquareZero` | 77 | Grid Rectangle Recut Pairing, Square-Zero Cancellation, and Alexander Euler Characteristic Bridge |
| `KnotComplement/Asphericity` | 26 | Asphericity of Knot Complements, Infinite Cyclic Coverings, and Sharpness Witnesses |
| `KnotComplement/Basic` | 23 | Connectivity, Singular Homology, and Homological Double-Commutator Criterion for Knot Complements |
| `KnotComplement/InfiniteCyclicCover` | 7 | Higher Homology Vanishing of the Infinite Cyclic Knot Covering |
| `KnotComplement/Peripheral` | 39 | Peripheral Meridian–Longitude Pair and Semidirect Decomposition of Knot Groups |
| `Whitehead` | 50 | $m$-Whitehead Link Groups, Two-Generator Models, and Heisenberg Representations |

### Borromean Link Group, Wirtinger Symmetry, and Fox Jacobian

`PaperLib.KnotTheory.Alexander.Borromean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/Borromean.lean) · 57 public theorems · 23 definitions · 494 lines

Group presentation, Wirtinger product identity and third-relator redundancy, order-$3$ cyclic symmetry, abelianization, split Brunnian quotient, and $2 \times 3$ Fox Jacobian factorization for the Borromean link group $G_B = \langle x_0, x_1, x_2 \mid r, s \rangle$.

**Main definitions**

- `PaperLib.KnotTheory.BorromeanGroup`, `PaperLib.KnotTheory.BorromeanGroup.relR`, `PaperLib.KnotTheory.BorromeanGroup.relS`, `PaperLib.KnotTheory.BorromeanGroup.relW`, `PaperLib.KnotTheory.BorromeanGroup.a`, `PaperLib.KnotTheory.BorromeanGroup.b`, `PaperLib.KnotTheory.BorromeanGroup.c`, `PaperLib.KnotTheory.BorromeanGroup.lift`, `PaperLib.KnotTheory.BorromeanGroup.wirtingerEquiv`, `PaperLib.KnotTheory.BorromeanGroup.rotEquiv`, `PaperLib.KnotTheory.BorromeanGroup.abelianizationEquiv`, `PaperLib.KnotTheory.BorromeanGroup.brunnianQuot`, `PaperLib.KnotTheory.BorromeanGroup.brunnianSection`, `PaperLib.KnotTheory.BorromeanGroup.toGroupRingHom`, `PaperLib.KnotTheory.BorromeanGroup.foxJacobian`, `PaperLib.KnotTheory.BorromeanGroup.reducedMinorZero`.

**Main results**

- `PaperLib.KnotTheory.borromean_relator_product_eq_one`, `PaperLib.KnotTheory.borromean_third_relator_eq_one`, `PaperLib.KnotTheory.BorromeanGroup.rotEquiv_pow_three`, `PaperLib.KnotTheory.BorromeanGroup.brunnianQuot_comp_brunnianSection`, `PaperLib.KnotTheory.BorromeanGroup.brunnianQuot_surjective`, `PaperLib.KnotTheory.BorromeanGroup.foxJacobian_eq`, `PaperLib.KnotTheory.BorromeanGroup.foxJacobian_submatrix_zero_eq`.

**Literature-linked results**

- *theorem, close match* — Split Brunnian quotient G_B ->> F_2 upon killing a meridian, Z^3 abelianization, and order-3 cyclic symmetry of the Borromean link group. (4 declarations; Rolfsen 1976)
- *theorem, close match* — Explicit Fox derivative matrix and factorization of the column-0-deleted 2 x 2 minor over Z[G_B]. (2 declarations; Fox 1953)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Milnor 1954](https://doi.org/10.2307/1969685), *Link Groups*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*


### Alexander–Conway Substitution Bridge, Skein Parity, and Palindromic Reciprocity

`PaperLib.KnotTheory.Alexander.ConwaySkeinInterop.AlexanderConwayBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/ConwaySkeinInterop/AlexanderConwayBridge.lean) · 57 public theorems · 3 definitions · 942 lines

This module connects the reduced/normalized Burau Alexander invariant of a closed braid with the Seifert-matrix Conway polynomial across the Laurent polynomial ring `ℤ[T;T⁻¹]` and arbitrary commutative rings `R`.

**Main definitions**

- `KnotTheory.BraidMarkovInterop.markovAlexanderLaurent`: the Conway-normalized Alexander Laurent polynomial `Δ_L(s) ∈ ℤ[T;T⁻¹]` in the half-power variable `s = t^{1/2} = T`.
- `KnotTheory.BraidMarkovInterop.evenHalfPoly`: the compressed polynomial `q` extracting the even-degree coefficients of a polynomial `p ∈ ℤ[X]`, satisfying `p = q(X²)` when all odd coefficients vanish.
- `KnotTheory.BraidMarkovInterop.knotAlexanderLaurent`: the integer-variable Alexander Laurent polynomial `Δ_L(t) ∈ ℤ[T;T⁻¹]` obtained by evaluating `evenHalfPoly (∇_L)` at `t - 2 + t⁻¹ = (t^{1/2} - t^{-1/2})²`.

**Main results**

- `KnotTheory.BraidMarkovInterop.alexander_eq_conway_substitution_bridge`: canonical substitution identity `Δ_L(s) = ∇_L(s⁻¹ - s)` in `ℤ[T;T⁻¹]`, together with its universal specialization `alexander_eq_conway_substitution_eval₂` over any commutative ring `R` and the bidirectional uniqueness theorem `conwayPolynomial_eq_iff_markovAlexanderLaurent_eq`.
- `KnotTheory.BraidMarkovInterop.conwayPolynomial_comp_neg_X` and `KnotTheory.BraidMarkovInterop.conwayPolynomial_coeff_parity`: sign symmetry `∇_L(-z) = (-1)^(c(L) - 1) ∇_L(z)` and exact degree-parity vanishing of Conway coefficients.
- `KnotTheory.BraidMarkovInterop.conwayPolynomial_eval_zero` and `KnotTheory.BraidMarkovInterop.normalizedBurauAlexander_eval_one`: constant-term and `s = 1` evaluation theorem (`1` for knots, `0` for multi-component links).
- `KnotTheory.BraidMarkovInterop.alexander_palindromic_symmetry`, `KnotTheory.BraidMarkovInterop.alexander_reciprocity_signed`, and `KnotTheory.BraidMarkovInterop.invert_knotAlexanderLaurent`: palindromic reciprocity `Δ_L(t⁻¹) = Δ_L(t)` for odd-component links (in particular every knot) and signed reciprocity `Δ_L(s⁻¹) = (-1)^(c(L) - 1) Δ_L(s)` in full generality.
- `KnotTheory.BraidMarkovInterop.conway_skeinRelation_trefoil_figureEight` and closed-form Conway/Alexander evaluations for the unknot, `2`-component unlink, positive and negative Hopf links, right- and left-handed trefoil knots, and the figure-eight knot, yielding Markov inequivalence witnesses separating them.

**Literature-linked results**

- *theorem, close match* — The substitution Δ_L(s) = ∇_L(s⁻¹ − s) relating the Alexander and Conway polynomials, and the oriented skein relation Δ₊ − Δ₋ = (s⁻¹ − s)Δ₀, stated for closed braids. (2 declarations; Conway 1970)
- *theorem, close match* — Parity of the Conway polynomial, ∇_L(−z) = (−1)^{c(L)−1}∇_L(z), and its constant term: 1 for a knot, 0 for a link with at least two components. (3 declarations; Lickorish 1997)
- *theorem, close match* — Symmetry of the Alexander polynomial of a link under t ↦ t⁻¹ up to the sign (−1)^{c(L)−1} (first Torres condition), in Conway normalization. (1 declaration; Torres 1953)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Torres 1953](https://doi.org/10.2307/1969726), *On the Alexander polynomial*; [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*


### Fox Free Differential Calculus, Alexander Modules, and Torres–Seifert Reciprocity

`PaperLib.KnotTheory.Alexander.FoxFreeCalculusBurde.FoxAlexanderModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/FoxFreeCalculusBurde/FoxAlexanderModule.lean) · 62 public theorems · 22 definitions · 1,378 lines

This module develops Fox free differential calculus over the integral group ring of a free group without decidable-equality assumptions on the generator alphabet, the Blanchfield–Fox augmentation-ideal presentation, the Alexander module and elementary Fitting ideals of finite group presentations, compatible finite Tietze and Reidemeister invariance, the Wirtinger presentation of an oriented PD-code, and Torres–Seifert symmetry and unit evaluation of the Alexander polynomial for Seifert matrices, closed-braid knots, and oriented link reversals, using standard Lean axioms.

**Main declarations**

- `foxGroupDeriv`, `foxFreeDerivative`, `foxFreeDerivative_mul`, `foxGroupDeriv_lift`, `foxFreeDerivative_lift`, `foxFreeDerivative_uniqueAugmentation_leibniz`: semidirect-product Fox free derivatives, twisted Leibniz rule, chain rule, and uniqueness.
- `augIdeal`, `foxFreeDerivativeAugLinear`, `fundamentalFormula`, `augIdealFreeEquiv`, `blanchfieldFox_fundamentalFormula_augIdeal`: Blanchfield–Fox freeness of the augmentation ideal.
- `laurentAbelianization`, `foxJacobianLaurent`, `FoxAlexanderModule`, `foxAlexanderFittingIdeal`, `PresentedAlexanderModule`, `foxAlexanderModuleEquivPresented`: abelianized Fox Jacobian and presentation modules.
- `CompatibleTietzeEquiv`, `CompatibleTietzeEquiv.nonempty_alexanderModuleEquiv`, `wirtingerRelator`, `wirtingerAlexanderModuleEquiv`, `alexanderIdeal_elementaryFitting_invariance`: Tietze, Wirtinger, and Reidemeister invariance of elementary ideals.
- `alexanderWeight_reverse`, `elementaryIdeal_reverse`, `normalizedBurauAlexander_invert`, `normalizedBurauAlexander_one`, `alexanderPoly_symmetric_evalOne_pmOne`: orientation-reversal conjugation, closed-braid Conway–Alexander reciprocity, and Torres–Seifert normalization.

**Literature-linked results**

- *theorem, exact match* — Fundamental formula u − ε(u) = Σ_i (∂u/∂x_i)(x_i − 1), the product rule ∂(uv) = ∂u·ε(v) + u·∂v, and uniqueness of the derivation with prescribed values on the generators. (3 declarations; Fox 1953)
- *theorem, close match* — Consequence of the fundamental formula: the augmentation ideal of the group ring of a free group is free on the elements x_i − 1. (1 declaration; Fox 1953)
- *theorem, close match* — The elementary ideals do not depend on the presentation: invariance under Tietze operations. (2 declarations; Crowell & Fox 1977)
- *theorem, close match* — Reciprocity Δ(t⁻¹) ≐ Δ(t) and Δ(1) = ±1 for the Alexander polynomial of a knot (Seifert–Torres), stated for Seifert matrices and closed-braid knots. (1 declaration; Torres 1953)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Torres 1953](https://doi.org/10.2307/1969726), *On the Alexander polynomial*


### Fox Free Differential Calculus, Wirtinger Jacobians, and Alexander–Conway Symmetry

`PaperLib.KnotTheory.Alexander.FoxFreeDerivConwaySymm.FoxCalculusDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/FoxFreeDerivConwaySymm/FoxCalculusDeterminant.lean) · 71 public theorems · 16 definitions · 1,422 lines

This module develops Fox free differential calculus results over the canonical `KnotTheory.ZeckendorfTaitFox.foxGroupDeriv` and `KnotTheory.ZeckendorfTaitFox.foxFreeDerivative` operators from `PaperLib.KnotTheory.Alexander.FoxFreeCalculusBurde.FoxAlexanderModule`, meridional abelianization on free groups and group rings, Wirtinger relator Fox Jacobians and their elementary ideals via `PaperLib.Matrix.elementaryIdeal`, palindromic reciprocity, normalization at $T = 1$, and block connected-sum multiplicativity of the Alexander--Conway polynomial, together with a unified trefoil and figure-eight span and determinant witness under standard Lean axioms.

**Main declarations**

- `foxGroupDeriv_of_inv`, `foxGroupDeriv_conj`: inverse-generator and conjugation rules for `KnotTheory.ZeckendorfTaitFox.foxGroupDeriv`.
- `foxFreeDerivative_fundamentalIdentity_simp`, `foxGroupDerivative_fundamentalIdentity_simp`: simp-normal Fox fundamental identities on $\mathbb{Z}[\mathrm{FreeGroup}\,\alpha]$ and $\mathrm{FreeGroup}\,\alpha$.
- `meridionalAbelianizeGroup`, `meridionalAbelianize`, `evalOne_meridionalAbelianize`: meridional abelianization compatible with `MonoidAlgebra.augmentation` at $T = 1$.
- `wirtingerRelator`, `abelianizedFoxJacobian`: Wirtinger Fox derivatives, row-sum/determinant vanishing, cofactor invariance, principal `PaperLib.Matrix.elementaryIdeal M 1`, and $3_1$/$4_1$ Jacobians.
- `evenHalfPoly`, `knotAlexanderLaurent`, `alexanderPolynomial_palindromic_evalOne_one`, `seifertAlexander_palindromic_evalOne_pm_one`, `seifertAlexander_connectedSum_fromBlocks`: palindromic reciprocity, $T = 1$ normalization, and block Seifert connected-sum multiplicativity.
- `figureEightTrefoil_spanDet_witness`: unified $3_1$/$4_1$ witness across Kauffman spread, writhe, Alexander polynomials, spans, Fox determinants, Seifert matrices, braids, PD codes, and Fox Jacobians.

**Literature-linked results**

- *theorem, exact match* — Fox's fundamental formula Σ_i (∂u/∂x_i)(x_i − 1) = u − ε(u), for group-ring elements and for words. (2 declarations; Fox 1953)
- *theorem, close match* — The knot polynomial is reciprocal, Δ(t⁻¹) ≐ Δ(t), and satisfies Δ(1) = ±1. (2 declarations; Crowell & Fox 1977)
- *theorem, close match* — The Alexander polynomial is multiplicative under connected sum; here via the block sum of Seifert matrices. (1 declaration; Lickorish 1997)

**Sources**: [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*


### Grid Rectangle Recut Pairing, Square-Zero Cancellation, and Alexander Euler Characteristic Bridge

`PaperLib.KnotTheory.Alexander.GridRecutPairingInterop.RecutSquareZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/GridRecutPairingInterop/RecutSquareZero.lean) · 77 public theorems · 16 definitions · 1,337 lines

This module under standard Lean axioms bridges the juxtaposition recut pairing on two-step grid rectangle decompositions, mod-2 cancellation and diagonal vanishing for the unblocked and fully blocked grid differentials, and the specialization of the graded grid homology Euler characteristic to the compressed Alexander Laurent polynomial and Seifert-matrix Alexander polynomial.

**Main definitions**

- `KnotTheory.GridRecutPairingInterop.EmptyOneCommonSideDecomp`, `recutPairing`, `recutEquiv`: fixed-point-free recut involution on empty one-common-side two-step decompositions.
- `KnotTheory.GridRecutPairingInterop.EmptyRectangleDecomp`, `juxtapositionPairing`, `juxtapositionEquiv`: off-diagonal juxtaposition involution combining column commutation and recutting.
- `KnotTheory.GridRecutPairingInterop.gridAlexanderLaurent`: compressed Alexander Euler characteristic `∑ a ∈ G.alexanderSupport, G.alexanderHomologyEulerChar a • T a ∈ ℤ[T;T⁻¹]`.

**Main results**

- `sameSideOverlap_iff_recutOrientation`, `mixedSideOverlap_iff_recutOrientation`, `sameMixedOverlap_dichotomy_partition`, `offDiagonal_threeWay_partition`: side-overlap orientation dichotomy and three-way Finset partitions.
- `recutPairing_fixedPointFree_involution`, `juxtapositionPairing_fixedPointFree_involution`, `unblockedDecompositions_evenCard_modTwo`, `fullyBlockedCount_modTwo_diagonal`, `fullyBlockedDecompositions_evenCard_modTwo`: fixed-point-free involutions, diagonal annulus vanishing, and mod-2 pair cancellation.
- `gradedHomologyEulerChar_eq_euler_poincareSeries`, `gradedHomologyEulerChar_stabilizeX`, `gradedHomologyEulerChar_swapColumns`, `gradedHomologyEulerChar_eq_of_isColumnCommutation`, `gridEulerChar_alexanderPoly_specialization`, `gridEulerChar_trefoil_alexander_bridge`, `gridEulerChar_figureEight_alexander_bridge`, `gridEulerChar_unknot_stabilization_bridge`: Poincaré series Euler bridge, stabilization and column-commutation laws, universal specialization `s ↦ s ^ 2`, and trefoil, figure-eight, and unknot Seifert-matrix bridges.

**Literature-linked results**

- *theorem, close match* — Combinatorial proof that the grid differentials square to zero: the two-step empty-rectangle decompositions of a domain cancel in pairs modulo 2. (4 declarations; Manolescu, Ozsváth, Szabó & Thurston 2007)
- *theorem, narrower than source* — Grid homology is invariant under commutation and stabilization moves; Lean proves the corresponding invariance of its graded Euler characteristic. (2 declarations; Ozsváth, Stipsicz & Szabó 2015)

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*


### Asphericity of Knot Complements, Infinite Cyclic Coverings, and Sharpness Witnesses

`PaperLib.KnotTheory.Alexander.KnotComplement.Asphericity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/KnotComplement/Asphericity.lean) · 26 public theorems · 5 definitions · 693 lines

Flags: 9 results depend on megatheorems

Foundational asphericity pillar, unconditional infinite-cyclic-cover homology vanishing, `@[megatheorem_corollary]` consequences, and unconditional base-case and sharpness results (under standard Lean axioms) for smooth knot complements $S^3 \setminus K(S^1)$ in the unit $3$-sphere $S^3 \subset \mathbb{R}^4$:

1. **Papakyriakopoulos's Asphericity Theorem** (`papakyriakopoulos_knot_asphericity`): the universal covering space $\widetilde{X}_{K, x_0}$ of the complement of any smooth knot $K \colon S^1 \hookrightarrow S^3$ is contractible.
2. **Milnor's Infinite Cyclic Covering Theorem** (`milnor_infinite_cyclic_cover_homology`, proved unconditionally under standard Lean axioms via `InfiniteCyclicCover.isZero_singularHomology_infiniteCyclicCover`): the integral singular homology $H_q(\widetilde{E}_{K, x_0}; \mathbb{Z})$ of the infinite cyclic covering associated to $[\pi_K(x_0), \pi_K(x_0)]$ vanishes for every degree $q \ge 2$.
3. **Proved `@[megatheorem_corollary]` consequences**: asphericity of $S^3 \setminus K(S^1)$, canonical comparison $H_q(S^3 \setminus K(S^1); R) \cong H_q(\pi_K(x_0); R)$ and vanishing $H_q(\pi_K(x_0); R) = 0$ for $q \ge 2$, vanishing $H_q([\pi_K(x_0), \pi_K(x_0)]; \mathbb{Z}) = 0$ for $q \ge 2$, and membership of the preferred longitude $\mathfrak{l}_\Phi$ in the second derived subgroup $[[\pi_K, \pi_K], [\pi_K, \pi_K]]$.
4. **Unconditional great-circle (unknot) base case and sharpness witnesses** (under standard Lean axioms): contractibility of the universal cover and group-homology vanishing for great circles and the standard unknot in $S^3$, disconnection of the complement of the equatorial circle $S^1 \hookrightarrow S^2$, and non-asphericity of the closed $3$-manifold $S^1 \times S^2$.

**Main definitions**

- In `PaperLib.KnotTheory.Alexander.KnotComplement.Asphericity`:
- `singularHomologyComplRangeIsoGroupHomology`, `singularHomologyInfiniteCyclicCoverIsoGroupHomology`: canonical comparison isomorphisms between singular homology of the knot complement / infinite cyclic covering and group homology.
- `equatorCircleS2`: the equatorial embedding $S^1 \hookrightarrow S^2 \subset \mathbb{R}^3$.
- `circleProdSphere2Basepoint`, `fundamentalGroupCircleProdSphere2MulEquiv`: basepoint and identification $\pi_1(S^1 \times S^2, m_0) \simeq^* \mathrm{Multiplicative}\ \mathbb{Z}$.

**Main results**

- In `PaperLib.KnotTheory.Alexander.KnotComplement.Asphericity`:
- `papakyriakopoulos_knot_asphericity` (`@[megatheorem]`): contractibility of the universal cover of $S^3 \setminus K(S^1)$ for any smooth knot $K$.
- `milnor_infinite_cyclic_cover_homology`: unconditional vanishing of $H_q(\widetilde{E}_{K, x_0}; \mathbb{Z})$ for $q \ge 2$.
- `isAspherical_compl_range`, `isZero_groupHomology_knotGroup`, `subsingleton_groupHomology_knotGroup`, `isTorsion_groupHomology_knotGroup_int`, `isZero_groupHomology_commutator_knotGroup`, `isTorsion_groupHomology_commutator_knotGroup`, `preferredLongitude_mem_secondDerived` (`@[megatheorem_corollary]`): group-homological and peripheral consequences for smooth knots in $S^3$.
- `contractibleSpace_of_homotopyEquiv_addCircle`, `contractibleSpace_universalCover_compl_range_greatCircle`, `isAspherical_compl_range_greatCircle`, `commutator_knotGroup_greatCircle_eq_bot`, `isZero_groupHomology_knotGroup_greatCircle`, `isZero_groupHomology_commutator_knotGroup_greatCircle`, `contractibleSpace_universalCover_compl_range_unknot`: unconditional standard-axiom base cases for great circles and the unknot in $S^3$.
- `coe_equatorCircleS2_apply`, `continuous_equatorCircleS2`, `injective_equatorCircleS2`, `not_isPreconnected_compl_range_equatorCircleS2`, `not_pathConnectedSpace_compl_range_equatorCircleS2`: equatorial circle properties and codimension-$1$ connectivity sharpness in $S^2$.
- `circleProdSphere2Basepoint_fst`, `coe_circleProdSphere2Basepoint_snd`, `commutator_fundamentalGroup_circleProdSphere2_eq_bot`, `not_isZero_singularHomology_two_circleProdSphere2`, `isZero_groupHomology_two_fundamentalGroup_circleProdSphere2`, `not_contractibleSpace_universalCover_circleProdSphere2`: basepoint coordinates and non-asphericity sharpness on $S^1 \times S^2$.

**Literature-linked results**

- *theorem, exact match* — Megatheorem: contractibility of the universal cover and asphericity K(pi_K, 1) of every smooth knot complement in S^3, identifying singular homology with knot group homology. (6 declarations; Papakyriakopoulos 1957; Rolfsen 1976; Burde & Zieschang 2003)
- *theorem, broader than source* — Unconditional proof of vanishing of H_q(tilde{E}_K; Z) for q >= 2 on the infinite cyclic covering corresponding to [pi_K, pi_K], together with commutator-subgroup homology vanishing and longitude containment in the second derived subgroup via Papakyriakopoulos asphericity. (5 declarations; Crowell & Fox 1977; Rolfsen 1976; Burde & Zieschang 2003; Hatcher 2002)
- *theorem, narrower than source* — Unconditional proof of asphericity for the great-circle unknot complement in S^3. (3 declarations; Rolfsen 1976; Hatcher 2002)
- *theorem, narrower than source* — Sharpness counterexamples showing why ambient dimension 3 and trivial H_2 are essential: disconnected complement of S^1 in S^2 and non-asphericity of S^1 x S^2. (3 declarations; Hatcher 2002; Rolfsen 1976)

**Sources**: [Papakyriakopoulos 1957](https://doi.org/10.2307/1970113), *On Dehn's Lemma and the Asphericity of Knots*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; Hatcher 2002, *Algebraic topology*


### Connectivity, Singular Homology, and Homological Double-Commutator Criterion for Knot Complements

`PaperLib.KnotTheory.Alexander.KnotComplement.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/KnotComplement/Basic.lean) · 23 public theorems · 3 definitions · 683 lines

Unconditional theory (under standard Lean axioms) for complements of embedded circles $K \colon S^1 \hookrightarrow S^3$ in the unit $3$-sphere $S^3 \subset \mathbb{R}^4$:

1. Point-set and local homotopy properties of $X_K = S^3 \setminus K(S^1)$: openness, nonemptiness, path-connectedness, local path-connectedness, strong local contractibility, and semilocal simple connectedness (`prop:knot-complement-connectivity`).
2. Reduced and ordinary singular homology of $X_K$: $\widetilde{H}_i(X_K; M) = 0$ for $i \neq 1$, $\widetilde{H}_1(X_K; M) \cong M$, and $H_q(X_K; R) = 0$ for all $q \ge 2$ (`prop:knot-complement-higher-homology`).
3. Homological double-commutator criterion for cyclic semidirect products $G \rtimes_\sigma \mathbb{Z}$: vanishing (respectively torsion) of $H_2(G \rtimes_\sigma \mathbb{Z}; \mathbb{Z})$ forces every $\sigma$-fixed element $l_0 \in G$ to lie in $[G, G]$ (respectively $l_0^r \in [G, G]$ for some $r \ge 1$) (`prop:homological-double-commutator`).

**Main declarations**

- In `PaperLib.KnotTheory.Alexander.KnotComplement`:
- `isZero_reducedSingularHomology_sphere3_one`, `isZero_reducedSingularHomology_sphere3_two`, `isZero_reducedSingularHomology_compl_range_circle_sphere3`, `reducedSingularHomologyOneComplRangeCircleSphere3Iso`, `isZero_singularHomology_compl_range_circle_sphere3`: reduced and ordinary singular homology computations for circle complements in $S^3$.
- `isOpen_compl_range_circle_sphere3`, `nonempty_compl_range_circle_sphere3`, `pathConnectedSpace_compl_range_circle_sphere3`, `stronglyLocallyContractibleSpace_compl_range_circle_sphere3`, `locallyPathConnectedSpace_compl_range_circle_sphere3`, `semilocallySimplyConnectedSpace_compl_range_circle_sphere3`: connectivity and local homotopy properties of circle complements in $S^3$.
- `exists_coboundary_of_cocycle_of_isZero_two`, `exists_coboundary_of_cocycle_of_isTorsion_two`, `exists_coboundary_of_isZero_groupHomology_two`, `exists_coboundary_of_isTorsion_groupHomology_two`, `mem_commutator_of_fixed_of_isZero_groupHomology_two`, `exists_pow_mem_commutator_of_fixed_of_isTorsion_groupHomology_two`: homological coboundary surjectivity and commutator membership for $G \rtimes_\sigma \mathbb{Z}$.
- In `PaperLib.KnotTheory.Alexander.KnotComplement.SmoothCircleEmbedding`:
- `isOpen_compl_range`, `nonempty_compl_range`, `pathConnectedSpace_compl_range`, `stronglyLocallyContractibleSpace_compl_range`, `locallyPathConnectedSpace_compl_range`, `semilocallySimplyConnectedSpace_compl_range`, `isZero_singularHomology_compl_range`: specializations to smooth knots $K \colon S^1 \hookrightarrow S^3$.

**Literature-linked results**

- *theorem, narrower than source* — Singular homology of S^3 \ K(S^1): H_1 = Z, reduced H_0 = 0, and H_q = 0 for q >= 2 via Alexander duality. (4 declarations; Hatcher 2002; Rolfsen 1976; Crowell & Fox 1977)
- *theorem, broader than source* — Group-homological criterion showing that fixed points of the meridional action lie in the second commutator subgroup when H_2 vanishes. (2 declarations; Weibel 1994; Crowell & Fox 1977)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; Hatcher 2002, *Algebraic topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Higher Homology Vanishing of the Infinite Cyclic Knot Covering

`PaperLib.KnotTheory.Alexander.KnotComplement.InfiniteCyclicCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/KnotComplement/InfiniteCyclicCover.lean) · 7 public theorems · 6 definitions · 1,492 lines

Unconditional formalization (under standard Lean axioms) of Milnor's theorem that the integral singular homology $H_q(\widetilde{E}_{K, x_0}; \mathbb{Z})$ of the infinite cyclic covering space of any smooth knot complement $X_K := S^3 \setminus K(S^1)$ vanishes for every degree $q \ge 2$.

**Main results**

- In `PaperLib.KnotTheory.Alexander.KnotComplement.InfiniteCyclicCover`:
- `isQuotientCoveringMap_subgroupQuotientProj_commutator`: the projection $p \colon \widetilde{E}_{K, x_0} \to S^3 \setminus K(S^1)$ is a quotient covering map for $\mathrm{Multiplicative}\ \mathbb{Z}$.
- `noncompactSpace_infiniteCyclicCover`: $\widetilde{E}_{K, x_0}$ is noncompact.
- `nonempty_homologicalOrientation_infiniteCyclicCover`: $\widetilde{E}_{K, x_0}$ admits a homological orientation.
- `injective_compactSupportCohomologyToOrdinary_one`: one-endedness and injectivity of $H^1_c(\widetilde{E}_{K, x_0}; \mathbb{Z}) \to H^1(\widetilde{E}_{K, x_0}; \mathbb{Z})$.
- `surjective_id_sub_deckHomologyMap_one`: surjectivity of $1 - t_*$ on $H_1(\widetilde{E}_{K, x_0}; \mathbb{Z})$.
- `eq_zero_of_finite_support_orbit`: support-width vanishing lemma for $\mathbb{Z}$-equivariant homomorphisms.
- `isZero_singularHomology_infiniteCyclicCover`: $H_q(\widetilde{E}_{K, x_0}; \mathbb{Z}) = 0$ for all $q \ge 2$.

**Literature-linked results**

- *theorem, exact match* — Vanishing of H_q(tilde{E}_{K, x_0}; Z) for q >= 2 via noncompact Poincare duality, one-endedness, Milnor exact sequence surjectivity of 1 - t_*, and support-width vanishing. (4 declarations; Crowell & Fox 1977; Hatcher 2002; Rolfsen 1976)

**Sources**: [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; Hatcher 2002, *Algebraic topology*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Peripheral Meridian–Longitude Pair and Semidirect Decomposition of Knot Groups

`PaperLib.KnotTheory.Alexander.KnotComplement.Peripheral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/KnotComplement/Peripheral.lean) · 39 public theorems · 13 definitions · 620 lines

Theory (under standard Lean axioms) of the peripheral system $(\mathfrak{m}_\Phi, \mathfrak{l}_\Phi)$ on the boundary torus of a solid-torus neighborhood $\Phi \colon D^2 \times S^1 \hookrightarrow S^3$ of a knot $K \colon S^1 \hookrightarrow S^3$:

1. The boundary map $\iota_\partial \colon S^1 \times S^1 \to S^3 \setminus K(S^1)$, the boundary basepoint $x_\partial = \Phi(1, 1)$, the torus loop classes $\gamma_{p, q}$, the meridian $\mathfrak{m}_\Phi = (\iota_\partial)_*([\gamma_{1, 0}])$, and the preferred (Seifert) longitude $\mathfrak{l}_\Phi = (\iota_\partial)_*([\gamma_{-n_\Phi, 1}])$.
2. Commutation $\mathfrak{m}_\Phi \mathfrak{l}_\Phi = \mathfrak{l}_\Phi \mathfrak{m}_\Phi$, the canonical abelianization homomorphism $\epsilon_\Phi \colon \pi_K(x_\partial) \to \mathbb{Z}$ with $\ker(\epsilon_\Phi) = [\pi_K, \pi_K]$, $\epsilon_\Phi(\mathfrak{m}_\Phi) = 1$, and $\epsilon_\Phi(\mathfrak{l}_\Phi) = 0$ (hence $\mathfrak{l}_\Phi \in [\pi_K, \pi_K]$), the meridian-conjugation automorphism $\sigma_\Phi \in \mathrm{Aut}([\pi_K, \pi_K])$ fixing $\mathfrak{l}_\Phi$, the exact semidirect decomposition $[\pi_K, \pi_K] \rtimes_{\sigma_\Phi} \mathbb{Z} \simeq^* \pi_K(x_\partial)$, and basepoint transport along any path $\alpha \colon x_0 \leadsto x_\partial$.
3. Existence of a solid-torus neighborhood for every smooth knot $K \colon S^1 \hookrightarrow S^3$.

**Main definitions**

- In `PaperLib.KnotTheory.Alexander.KnotComplement.IsSolidTorusNeighborhood`:
- `boundaryToComplement`, `boundaryBasepoint`, `torusLoopClass`, `meridian`, `sphere3FramingNumber`, `preferredLongitude`: peripheral basepoint, Seifert framing number, and meridian–longitude classes in $\pi_1(S^3 \setminus K(S^1), x_\partial)$.
- `abelianizationEquiv`, `abelianizationHom`, `meridianConjAut`, `semidirectEquivOfSplit`, `fundamentalGroupSemidirectEquiv`, `meridianAt`, `preferredLongitudeAt`: canonical abelianization, meridian-conjugation action, semidirect product isomorphism, and basepoint-transported peripheral classes.

**Main results**

- In `PaperLib.KnotTheory.Alexander.KnotComplement.IsSolidTorusNeighborhood`:
- `torusLoopClass_comm`, `meridian_mul_preferredLongitude`: commutation of boundary-torus loop classes and of the peripheral meridian–longitude pair.
- `abelianizationHom_torusLoopClass`, `abelianizationHom_surjective`, `ker_abelianizationHom`, `preferredLongitude_mem_commutator`: identification of $\ker(\epsilon_\Phi) = [\pi_K, \pi_K]$ and longitudinal membership in the commutator subgroup.
- `meridianConjAut_preferredLongitude`, `fundamentalGroupSemidirectEquiv_inl`, `fundamentalGroupSemidirectEquiv_inr`: invariance of $\mathfrak{l}_\Phi$ under meridian conjugation and semidirect product decomposition $[\pi_K, \pi_K] \rtimes_{\sigma_\Phi} \mathbb{Z} \simeq^* \pi_K(x_\partial)$.
- In `PaperLib.KnotTheory.Alexander.KnotComplement.SmoothCircleEmbedding`:
- `exists_isSolidTorusNeighborhood`: every smooth knot in $S^3$ admits a solid-torus neighborhood.

**Literature-linked results**

- *theorem, exact match* — Commutation of peripheral meridian and longitude, identification of ker(ab) = [pi_K, pi_K], split semidirect product pi_K = [pi_K, pi_K] x| Z, and existence of solid-torus neighborhoods. (6 declarations; Burde & Zieschang 2003; Rolfsen 1976; Crowell & Fox 1977)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*


### $m$-Whitehead Link Groups, Two-Generator Models, and Heisenberg Representations

`PaperLib.KnotTheory.Alexander.Whitehead` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alexander/Whitehead.lean) · 50 public theorems · 20 definitions · 460 lines

$(1/m)$-Dehn filling $\theta_m : G_B \twoheadrightarrow G_{W_m}$ of the Borromean link group, two-generator presentation equivalence $G_{W_m} \xrightarrow{\sim} G_{W_m}^{(2)}$, abelianization $G_{W_m}^{\mathrm{ab}} \simeq \mathbb{Z}^2$, integer Heisenberg representations $\rho_m : G_{W_m} \to H_3(\mathbb{Z})$, and infinite-order and nontriviality theorems for `PaperLib.KnotTheory.WhiteheadLinkGroup` and `PaperLib.KnotTheory.BorromeanGroup`.

**Main definitions**

- `PaperLib.KnotTheory.WhiteheadLinkGroup`, `PaperLib.KnotTheory.WhiteheadLinkGroup.dehnRel`, `PaperLib.KnotTheory.WhiteheadLinkGroup.a`, `PaperLib.KnotTheory.WhiteheadLinkGroup.b`, `PaperLib.KnotTheory.WhiteheadLinkGroup.c`, `PaperLib.KnotTheory.WhiteheadLinkGroup.lift`, `PaperLib.KnotTheory.WhiteheadLinkGroup.dehnFillHom`, `PaperLib.KnotTheory.WhiteheadLinkGroup.WhiteheadLinkGroupTwo`, `PaperLib.KnotTheory.WhiteheadLinkGroup.twoGenEquiv`, `PaperLib.KnotTheory.WhiteheadLinkGroup.abelianizationEquiv`, `PaperLib.KnotTheory.WhiteheadLinkGroup.heisenbergRep`.

**Main results**

- `PaperLib.KnotTheory.WhiteheadLinkGroup.dehnFillHom_surjective`, `PaperLib.KnotTheory.WhiteheadLinkGroup.heisenbergRep_longitude_zpow`, `PaperLib.KnotTheory.WhiteheadLinkGroup.heisenbergRep_c_zpow`, `PaperLib.KnotTheory.WhiteheadLinkGroup.not_isOfFinOrder_a`, `PaperLib.KnotTheory.WhiteheadLinkGroup.not_isOfFinOrder_b`, `PaperLib.KnotTheory.WhiteheadLinkGroup.not_isOfFinOrder_longitude`, `PaperLib.KnotTheory.WhiteheadLinkGroup.not_isOfFinOrder_c`.
- `PaperLib.KnotTheory.BorromeanGroup.not_isOfFinOrder_a`, `PaperLib.KnotTheory.BorromeanGroup.not_isOfFinOrder_b`, `PaperLib.KnotTheory.BorromeanGroup.not_isOfFinOrder_c`, `PaperLib.KnotTheory.BorromeanGroup.not_isOfFinOrder_commutator_b_a_inv`, `PaperLib.KnotTheory.BorromeanGroup.not_isOfFinOrder_commutator_c_b_inv`, `PaperLib.KnotTheory.BorromeanGroup.not_isOfFinOrder_commutator_a_c_inv`, `PaperLib.KnotTheory.BorromeanGroup.instNontrivial`.

**Literature-linked results**

- *theorem, close match* — Integer Heisenberg nilpotent quotients witnessing nontriviality and infinite order of meridian-longitude commutators in Whitehead and Borromean link groups. (3 declarations; Milnor 1954)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Milnor 1954](https://doi.org/10.2307/1969685), *Link Groups*


