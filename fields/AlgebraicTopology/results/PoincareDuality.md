# Poincare Duality

Area `PaperLib.AlgebraicTopology.PoincareDuality` of DeepMind's PaperLib: 6 modules, 385 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConjugateDual` | 74 | Conjugate Duals, Twisted Augmentation Ideals, and Transpose Cokernels |
| `FundamentalTriple` | 99 | Orientation Characters, Twisted Group Homology, and Fundamental Triples |
| `IntersectionForm` | 80 | Graded Symmetry of Intersection Forms, Half-Lives-Half-Dies, and Trilinear Cup Pairings |
| `ProjectiveHomotopy` | 47 | Projective Homotopy Equivalences, Stable-Category Bridge, and Torsion Cancellation |
| `ShriekPushforward/Umkehr` | 24 | Cohomological Shriek Pushforward, Projection Formulas, and Thom–Excision Bridge |
| `TuraevHomomorphism` | 61 | Twisted Chain Homology, Turaev's Fundamental-Class Homomorphism, and Syzygy Splitting |

### Conjugate Duals, Twisted Augmentation Ideals, and Transpose Cokernels

`PaperLib.AlgebraicTopology.PoincareDuality.ConjugateDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PoincareDuality/ConjugateDual.lean) · 74 public theorems · 23 definitions · 1,217 lines

Coalgebraic and cochain-level duality over group rings $R[G]$ with an orientation character $w : G \to R^\times$, providing the module-theoretic backbone for equivariant Poincaré duality and Turaev's fundamental-class invariant:

1. **$w$-twisted anti-involution, augmentation ideals, conjugate duals $M^\dagger$, and reflexivity**: the $R$-linear anti-involution $\bar{x}$ (`MonoidAlgebra.twistedInvolution`), twisted and untwisted augmentation ideals $I_w(G)$ and $I_R(G)$, left $R[G]$-modules $M^\dagger$ (`MonoidAlgebra.ConjugateDual`), contravariant transpose (`MonoidAlgebra.conjugateTranspose`), preservation of finite generation and projectivity, projective separation, and bidual reflexivity (`MonoidAlgebra.conjugateBidualEquiv`).
2. **Auslander–Bridger transpose cokernels $D_w(d)$ and dual cochain quotients $F^{q+1}(C_*)$**: presentation invariance of $D_w(d) = P_1^\dagger / \mathrm{im}(d^\dagger)$ and contravariant functoriality, biproduct splitting, and chain-homotopy invariance of $F^{q+1}(C_*)$ on `ChainComplex (ModuleCat (MonoidAlgebra R G)) ℕ`, together with `[Nontrivial]` witnesses over $\mathbb{Z}[C_2]$.

**Main declarations**

- `MonoidAlgebra.twistedInvolution`, `MonoidAlgebra.twistedAugmentation`, `MonoidAlgebra.twistedAugIdeal`, `MonoidAlgebra.untwistedAugIdeal`
- `MonoidAlgebra.ConjugateDual`, `MonoidAlgebra.conjugateTranspose`, `MonoidAlgebra.conjugateBidualEquiv`
- `MonoidAlgebra.twistedTransposeCokernel`, `MonoidAlgebra.dualCochainQuotient`, `MonoidAlgebra.dualCochainCoboundary`, `MonoidAlgebra.dualCochainQuotientMap`, `MonoidAlgebra.dualCochainQuotientBiprodEquiv`

**Literature-linked results**

- *theorem, close match* — Involution identity, biduality reflexivity, and projective-homotopy equivalence of twisted transpose cokernels. (5 declarations; Wall 1967; Turaev 1990)

**Sources**: [Wall 1967](https://doi.org/10.2307/1970688), *Poincare Complexes: I*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Turaev 1990](https://doi.org/10.1070/sm1990v067n01abeh001364), *THREE-DIMENSIONAL POINCARÉ COMPLEXES: HOMOTOPY CLASSIFICATION AND SPLITTING*


### Orientation Characters, Twisted Group Homology, and Fundamental Triples

`PaperLib.AlgebraicTopology.PoincareDuality.FundamentalTriple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PoincareDuality/FundamentalTriple.lean) · 99 public theorems · 27 definitions · 1,119 lines

Algebraic foundations of orientation characters, character-twisted group homology, and Turaev's fundamental-triple invariant $(G, w, \nu)$ for Poincaré duality spaces and manifolds:

1. **Orientation characters** (`MonoidHom.IsOrientationCharacter`): involutive unit-valued characters $w : G \to R^\times$ satisfying $w(g)^2 = 1$, their $\pm 1$ value dichotomy and finite-index $[G : \ker(w)] \le 2$ subgroup law over rings without zero divisors, and exact characterization via `MonoidAlgebra.twistedInvolution`.
2. **Twisted group homology** (`Rep.ofLinearCharacter`, `Rep.ofLinearCharacterResIso`, `groupHomology.twistedMap`, `groupHomology.twistedH0LinearEquiv`): functoriality of $H_n(G; k_w)$ along character-compatible group homomorphisms and isomorphisms, together with degree-$0$ coinvariant identifications $H_0(G; k_w) \simeq_k k / \langle w(g) - 1 \rangle$ and $H_0(G; \mathbb{Z}_w) \simeq_{\mathbb{Z}} \mathbb{Z}/2$ whenever $w$ takes the value $-1$.
3. **Fundamental triples and amalgamation pushforwards** (`groupHomology.FundamentalTripleIso`, `groupHomology.IsFundamentalTripleEquiv`, `groupHomology.twistedAmalgamatedClass`): bundled isomorphisms of triples $(G, w, \nu)$, invariance of orientation and scalar annihilators, and connected-sum amalgamation pushforwards.
4. **Non-vacuity and separation witnesses**: nontrivial $2$-torsion $H_0(C_2; \mathbb{Z}_-)$ for `TauCeti.cyclicTwoSign ℤˣ`, non-orientation characters over $\mathbb{Q}^\times$, and degree-$1$ generator equivalence $(1, \nu_{\mathrm{gen}}) \simeq (1, -\nu_{\mathrm{gen}}) \not\simeq (1, 2 \cdot \nu_{\mathrm{gen}})$ on $\mathrm{Multiplicative}\,\mathbb{Z}$.

**Main declarations**

- `MonoidHom.IsOrientationCharacter`
- `Rep.ofLinearCharacter`, `Rep.ofLinearCharacterResHom`, `Rep.ofLinearCharacterResIso`
- `groupHomology.twistedMap`, `groupHomology.twistedIso`, `groupHomology.twistedLinearEquiv`
- `groupHomology.twistedH0LinearEquiv`, `groupHomology.twistedH0TrivialLinearEquiv`, `groupHomology.twistedH0IntLinearEquivZModTwo`
- `groupHomology.FundamentalTripleIso`, `groupHomology.IsFundamentalTripleEquiv`, `groupHomology.twistedAmalgamatedClass`
- `groupHomology.multiplicativeIntH1Gen`, `groupHomology.multiplicativeIntH1LinearEquiv`

**Literature-linked results**

- *theorem, exact match* — Index-at-most-two orientable subgroup, +-1 dichotomy, characterization via twisted anti-involution, and H_0(Z^w; Z) = Z/2. (5 declarations; Turaev 1990)

**Sources**: [Wall 1967](https://doi.org/10.2307/1970688), *Poincare Complexes: I*; [Bieri & Eckmann 1978](https://doi.org/10.1016/0022-4049(78)90012-9), *Relative homology and poincaré duality for group pairs*; [Turaev 1990](https://doi.org/10.1070/sm1990v067n01abeh001364), *THREE-DIMENSIONAL POINCARÉ COMPLEXES: HOMOTOPY CLASSIFICATION AND SPLITTING*


### Graded Symmetry of Intersection Forms, Half-Lives-Half-Dies, and Trilinear Cup Pairings

`PaperLib.AlgebraicTopology.PoincareDuality.IntersectionForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PoincareDuality/IntersectionForm.lean) · 80 public theorems · 9 definitions · 948 lines

Koszul graded symmetry, symplectic Betti and Euler parity, Lagrangian half-lives-half-dies rank laws, Lefschetz–UCT boundary torsion vanishing, homology spheres, and symmetric trilinear polarization laws of singular cohomological intersection forms.

**Main declarations**

- `TopCat.singularIntersectionPairing_swap`, `TopCat.singularIntersectionPairing_mid_swap`, `TopCat.isSymm_singularIntersectionPairing_even`, `TopCat.singularIntersectionPairing_odd_swap`, `TopCat.two_nsmul_singularIntersectionPairing_odd_self`, `TopCat.isAlt_singularIntersectionPairing_odd`, `TopCat.isAlt_singularIntersectionPairing_odd_of_two_ne_zero`: Koszul graded symmetry, even symmetry, and odd skew-symmetry and alternativity of `TopCat.singularIntersectionPairing`.
- `TopologicalSpace.IsPoincareDualitySpace.even_bettiNumber_middle_of_four_mul_add_two`, `TopologicalSpace.IsPoincareDualitySpace.even_truncatedEulerChar_four_mul_add_two`, `TopologicalSpace.IsPoincareDualitySpace.even_bettiNumber_middle_of_finiteCWType`, `TopologicalSpace.IsPoincareDualitySpace.even_eulerChar_four_mul_add_two`, `AlgebraicTopology.stabilizedEulerChar`: $(4r + 2)$-dimensional Betti/Euler parity and connected-sum Euler stabilization.
- `LinearMap.BilinForm.IsLagrangian.finrank_range_eq_finrank_ker`, `LinearMap.BilinForm.IsLagrangian.two_mul_finrank_range`, `LinearMap.BilinForm.IsIsotropic.isLagrangian_ker_and_two_mul_finrank_range`, `LinearMap.BilinForm.cotangentPlane`: algebraic half-lives-half-dies and cotangent plane witness.
- `TopPair.IsLefschetzDualityPair.extToRelHomology`, `TopPair.IsLefschetzDualityPair.extToRelHomology_injective`, `TopPair.IsLefschetzDualityPair.isTorsionFree_ext_of_isTorsionFree_relHomology_one`, `TopPair.IsLefschetzDualityPair.subsingleton_ext_of_torsion_of_isTorsionFree_relHomology_one`, `TopPair.IsLefschetzDualityPair.subsingleton_ext_int_of_isAddTorsion_of_relHomology_one`, `TopPair.IsLefschetzDualityPair.subsingleton_ext_of_isZero_relHomology_zero`, `TopologicalSpace.IsHomologySphere`: Lefschetz–UCT boundary torsion vanishing and homology spheres.
- `TopCat.singularTrilinearCupPairing`, `LinearMap.IsSymmetricTrilinear`, `LinearMap.trilinearCubicEval`, `LinearMap.sphereQuatProjTrilinear`, `LinearMap.asymmetricRankTwoTrilinear`: trilinear cup-intersection forms, $6$-fold polarization, and rank-$2$ witnesses.

**Literature-linked results**

- *theorem, close match* — Koszul graded symmetry/alternativity of singular intersection forms, even middle Betti numbers in dim 4k+2, Lagrangian rank identity, and trilinear polarization. (8 declarations; Bredon 1993; Davis & Kirk 2001)

**Sources**: Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*


### Projective Homotopy Equivalences, Stable-Category Bridge, and Torsion Cancellation

`PaperLib.AlgebraicTopology.PoincareDuality.ProjectiveHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PoincareDuality/ProjectiveHomotopy.lean) · 47 public theorems · 6 definitions · 907 lines

Module-theoretic projective homotopy theory over an arbitrary associative unital ring $\Lambda$ under standard Lean axioms, bridging linear-map factorization through projectives with `TauCeti`'s projective stable category and establishing diagonal splitting and binary $\mathbb{Z}$-torsion cancellation:

1. **Projective factorization and homotopy equivalences**: maps factoring through projective $\Lambda$-modules (`PaperLib.LinearMap.FactorsThroughProjective`), projective homotopy (`PaperLib.LinearMap.ProjectiveHomotopic`), and projective homotopy equivalences (`PaperLib.LinearMap.IsProjectiveHomotopyEquiv`, `PaperLib.Module.IsProjectiveHomotopyEquiv`).
2. **Bridge to `TauCeti`'s projective stable category**: exact correspondence between vanishing / isomorphism under `ExactStructure.projectiveStableFunctor` on `ModuleCat Λ` and projective factorization / homotopy equivalence (`PaperLib.ModuleCat.projectiveStableFunctor_map_eq_zero_iff`, `PaperLib.ModuleCat.isIso_projectiveStableFunctor_map_iff_projective_homotopy`).
3. **Diagonal splitting and binary torsion cancellation**: binary and finite-product diagonal splitting (`PaperLib.LinearMap.isProjectiveHomotopyEquiv_prodMap_iff`, `PaperLib.LinearMap.isProjectiveHomotopyEquiv_pi_iff`), cancellation of additive torsion summands from binary linear equivalences (`PaperLib.Module.torsionQuotientStabilizedEquiv`, `PaperLib.Module.noZeroSMulDivisors_int_of_torsion_stabilized_equiv`, `PaperLib.LinearMap.isProjectiveHomotopyEquiv_of_torsion_stabilized_equiv`), and concrete separation examples over $\mathbb{Z}$.

**Main declarations**

- `PaperLib.LinearMap.FactorsThroughProjective`, `PaperLib.LinearMap.ProjectiveHomotopic`, `PaperLib.LinearMap.IsProjectiveHomotopyEquiv`, `PaperLib.Module.IsProjectiveHomotopyEquiv`
- `PaperLib.ModuleCat.projectiveStableFunctor_map_eq_zero_iff`, `PaperLib.ModuleCat.isIso_projectiveStableFunctor_map_iff_projective_homotopy`
- `PaperLib.LinearMap.isProjectiveHomotopyEquiv_prodMap_iff`, `PaperLib.LinearMap.isProjectiveHomotopyEquiv_pi_iff`, `PaperLib.Module.noZeroSMulDivisors_int_of_torsion_stabilized_equiv`, `PaperLib.Module.torsionQuotientStabilizedEquiv`, `PaperLib.LinearMap.isProjectiveHomotopyEquiv_of_torsion_stabilized_equiv`, `PaperLib.Module.isProjectiveHomotopyEquiv_of_torsion_stabilized_equiv`

**Literature-linked results**

- *theorem, close match* — Bridge between projective homotopy equivalence and isomorphism in the projective stable module category, diagonal splitting, binary torsion cancellation, and separation examples over Z. (9 declarations; Auslander & Bridger 1969; Turaev 1990)

**Sources**: [Auslander & Bridger 1969](https://doi.org/10.1090/memo/0094), *Stable module theory*; [Heller 1960](https://doi.org/10.1090/s0002-9947-1960-0116045-4), *The Loop-Space Functor in Homological Algebra*; [Wall 1967](https://doi.org/10.2307/1970688), *Poincare Complexes: I*; [Turaev 1990](https://doi.org/10.1070/sm1990v067n01abeh001364), *THREE-DIMENSIONAL POINCARÉ COMPLEXES: HOMOTOPY CLASSIFICATION AND SPLITTING*


### Cohomological Shriek Pushforward, Projection Formulas, and Thom–Excision Bridge

`PaperLib.AlgebraicTopology.PoincareDuality.ShriekPushforward.Umkehr` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PoincareDuality/ShriekPushforward/Umkehr.lean) · 24 public theorems · 3 definitions · 529 lines

This module develops the cohomological Poincaré–Gysin shriek (Umkehr) pushforward `TopologicalSpace.poincareShriek` and Poincaré dual cohomology class `TopologicalSpace.poincareDualClass` along a continuous map $f : C(Y, M)$ between $R$-oriented Poincaré duality spaces, together with functoriality, homotopy invariance, kernel/range/bijectivity characterizations, right and Koszul-signed left cup-product projection formulas, Kronecker integration, and tubular Thom–excision and zero-section Euler pullback bridges.

**Main declarations**

- `TopologicalSpace.poincareShriek`, `TopologicalSpace.poincareShriek_def`, `TopologicalSpace.poincareShriek_apply`, `TopologicalSpace.poincareCapEquiv_poincareShriek`: cohomological Umkehr pushforward $f_! : H^k(Y; R) \to_R H^m(M; R)$ and cap intertwining.
- `TopologicalSpace.ker_poincareShriek`, `TopologicalSpace.map_poincareCapEquiv_range_poincareShriek`, `TopologicalSpace.injective_poincareShriek_iff`, `TopologicalSpace.surjective_poincareShriek_iff`, `TopologicalSpace.bijective_poincareShriek_iff`: kernel, range, and bijectivity laws.
- `TopologicalSpace.poincareShriek_id`, `TopologicalSpace.poincareShriek_comp`, `TopologicalSpace.poincareShriek_comp_apply`, `TopologicalSpace.poincareShriek_eq_of_homotopic`: functoriality and homotopy invariance.
- `TopologicalSpace.poincareShriek_singularCup_pullback_right`, `TopologicalSpace.poincareShriek_singularCup_pullback_left`, `TopologicalSpace.poincareShriek_singularCup_pullback_left_of_even`, `TopologicalSpace.poincareShriek_singularCup_pullback_left_same_dim`: right and Koszul-signed left cup-product projection formulas.
- `TopologicalSpace.poincareDualClass`, `TopologicalSpace.poincareDualClass_def`, `TopologicalSpace.poincareCapEquiv_poincareDualClass`, `TopologicalSpace.poincareDualClass_id`, `TopologicalSpace.singularKronecker_poincareDualClass_cup`, `TopologicalSpace.singularKronecker_cup_poincareDualClass`: Poincaré dual cohomology class and Kronecker integration laws.
- `TopologicalSpace.poincareShriek_eq_of_thomIso_excision`, `TopologicalSpace.pullback_poincareShriek_eq_gysinCupEuler_of_thomIso_excision`, `TopologicalSpace.pullback_poincareShriek_eq_singularCup_eulerClass_of_thomIso_excision`: tubular Thom–excision and zero-section Euler pullback bridges.

**Literature-linked results**

- *theorem, exact match* — Functoriality, homotopy invariance, projection formulas with Koszul sign, Kronecker Poincare duality, and Thom-Euler Gysin bridge. (8 declarations; Bredon 1993; Spanier 1990)

**Sources**: [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Twisted Chain Homology, Turaev's Fundamental-Class Homomorphism, and Syzygy Splitting

`PaperLib.AlgebraicTopology.PoincareDuality.TuraevHomomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PoincareDuality/TuraevHomomorphism.lean) · 61 public theorems · 17 definitions · 1,093 lines

Equivariant chain-level evaluation theory for Poincaré duality spaces and Turaev's fundamental-class invariant over group rings $R[G]$ with an orientation character $w : G \to R^\times$:

1. **$w$-twisted augmentation submodules and twisted chain homology**: $I_w(G) M \subseteq M$ (`MonoidAlgebra.twistedAugSubmodule`), projective detection (`MonoidAlgebra.mem_twistedAugSubmodule_iff`), twisted cycles/boundaries as `R[G]`-submodules, and `MonoidAlgebra.twistedChainHomology` with `R[G]`-linear functoriality and homotopy invariance (`MonoidAlgebra.twistedChainHomologyLinearEquiv`).
2. **Untwisted augmentation quotient and Turaev's cycle functional**: $R[G] / I_R(G)$ (`MonoidAlgebra.untwistedAugQuotient`), `MonoidAlgebra.untwistedAugQuotientLinearEquiv`, `MonoidAlgebra.untwistedAugQuotientRingEquiv`, and `MonoidAlgebra.turaevCycleEval` on $F^{q+1}(C_*)$.
3. **Boundary factorization, projective-stable descent, top-degree descent, and naturality**: additivity, $I_w(G) C_{q+1}$-vanishing, boundary factorization through $C_{q+2}^\dagger$ (`MonoidAlgebra.factorsThroughProjective_turaevCycleEval_of_mem_twistedBoundaries`), projective-homotopy well-definedness, projective-stable descent (`MonoidAlgebra.turaevStableHomologyEval`), `MonoidAlgebra.turaevTopHomologyEval`, and naturality.
4. **Augmentation exactness, projective lifting, and biproduct splitting**: short exactness of $0 \to I_R(G) \to R[G] \to R[G]/I_R(G) \to 0$, exact projective lifting characterization (`MonoidAlgebra.factorsThroughProjective_iff_exists_lift_untwistedAugQuotientMk`), biproduct evaluation decomposition, and `MonoidAlgebra.isProjectiveHomotopyEquiv_dualCochainQuotientMap_biprod_iff`.
5. **Concrete `[Nontrivial]` witnesses over $\mathbb{Z}[C_2]$**: non-projective-factoring twisted cycle witness and nonzero projective-factoring boundary witness for $w_{\mathrm{sgn}}$ (`TauCeti.cyclicTwoSign ℤˣ`).

**Main declarations**

- `MonoidAlgebra.twistedAugSubmodule`, `MonoidAlgebra.twistedCycles`, `MonoidAlgebra.twistedBoundaries`, `MonoidAlgebra.twistedChainHomology`, `MonoidAlgebra.twistedChainHomologyMap`, `MonoidAlgebra.twistedChainHomologyLinearEquiv`
- `MonoidAlgebra.untwistedAugQuotient`, `MonoidAlgebra.untwistedAugQuotientMk`, `MonoidAlgebra.untwistedAugQuotientLinearEquiv`, `MonoidAlgebra.untwistedAugQuotientRingEquiv`, `MonoidAlgebra.turaevCycleEval`
- `MonoidAlgebra.factorsThroughProjective_turaevCycleEval_d`, `MonoidAlgebra.factorsThroughProjective_turaevCycleEval_of_mem_twistedBoundaries`, `MonoidAlgebra.projectiveHomotopic_turaevCycleEval_of_twistedChainHomologyMk_eq`, `MonoidAlgebra.turaevStableHomologyEval`, `MonoidAlgebra.turaevTopHomologyEval`, `MonoidAlgebra.turaevCycleEval_map`
- `MonoidAlgebra.factorsThroughProjective_iff_exists_lift_untwistedAugQuotientMk`, `MonoidAlgebra.exists_lift_untwistedAugQuotientMk_of_factorsThroughProjective`, `MonoidAlgebra.turaevCycleEval_biprod_eq`, `MonoidAlgebra.isProjectiveHomotopyEquiv_dualCochainQuotientMap_biprod_iff`

**Literature-linked results**

- *theorem, exact match* — Homology invariance and projective-homotopy invariance of Turaev's evaluation homomorphism and syzygy splitting criterion. (5 declarations; Turaev 1990)

**Sources**: [Wall 1967](https://doi.org/10.2307/1970688), *Poincare Complexes: I*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Turaev 1990](https://doi.org/10.1070/sm1990v067n01abeh001364), *THREE-DIMENSIONAL POINCARÉ COMPLEXES: HOMOTOPY CLASSIFICATION AND SPLITTING*


