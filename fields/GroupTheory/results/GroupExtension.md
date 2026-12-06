# Group Extension

Area `PaperLib.GroupTheory.GroupExtension` of DeepMind's PaperLib: 9 modules, 415 public theorems, 115 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 88 | Central Group Extensions, the Short Five Lemma, and Inhomogeneous Two-Cocycles |
| `BorelTorusLevi` | 46 | Borel–Torus Levi Decompositions and Split Group Extensions |
| `EllisWiegold` | 29 | Ellis–Wiegold Commutator Map and Nilpotent Schur Multiplier Bound |
| `GaneaSequence` | 57 | Functoriality, Hopf's Formula, Capability, and Ganea's Five-Term Sequence |
| `IteratedJacobi` | 11 | Iterated Jacobi Identity in Arbitrary Lie Rings |
| `KaloujnineKrasner` | 43 | The Kaloujnine–Krasner Embedding, Semidirect Free Products, and Torsion-Free Group Rings |
| `SchurMultiplier` | 44 | Homological Schur Multiplier, Bar Transgression, and Finite Cover Bounds |
| `SplitSummand` | 55 | Split Exact Sequences, Dual-Family Direct Summands, and Signed Root-Basis Actions |
| `StemExtension` | 42 | Stem Central Extensions, Quasisimple Groups, and Universal Central Extensions |

### Central Group Extensions, the Short Five Lemma, and Inhomogeneous Two-Cocycles

`PaperLib.GroupTheory.GroupExtension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupExtension/Basic.lean) · 88 public theorems · 8 definitions · 882 lines

This module develops central group extensions on top of `Mathlib` and `TauCeti`, together with curried inhomogeneous $2$-cocycles, $1$-cochain coboundaries, antisymmetrized pairings, and bilinear character cup products bridged to low-degree group cohomology:

1. **Central Group Extensions, `TauCeti` Bridges, and the Short Five Lemma**: We introduce `GroupExtension.IsCentral` on a short exact sequence $1 \to Z \xrightarrow{i} E \xrightarrow{p} G \to 1$, prove its equivalence with `MonoidHom.IsCentralExtension` on $p$ and on `GroupExtension.ofSurjective` as well as with triviality of `GroupExtension.conjAct`, establish fiber uniqueness, subgroup preimage containment and topological openness, construct the direct product extension `GroupExtension.prod` and its canonical equivalence `GroupExtension.semidirectOneEquivProd` with `SemidirectProduct.toGroupExtension` for the trivial action, and record Short Five Lemma evaluation/inverse lemmas and centrality invariance across `GroupExtension.Equiv` (via `GroupExtension.Equiv.inl_range_le_center`), together with nontrivial positive and negative witnesses on $\mathbb{Z}/2\mathbb{Z}$ and $\mathfrak{S}_3$.
2. **Inhomogeneous $2$-Cocycles, Cohomology Bridges, and Character Cup Products**: We define curried inhomogeneous $2$-cocycles (`groupCohomology.IsTwoCocycle`), $1$-cochain coboundaries (`groupCohomology.coboundary`, `groupCohomology.IsCoboundary`), antisymmetrized $2$-cochains (`groupCohomology.antisymCup`), and bilinear character cup-product $2$-cocycles (`groupCohomology.cupCocycle`), prove additive closure and alternating coboundary obstructions on commuting pairs, bridge uncurried cochains to `groupCohomology.IsCocycle₂`, `groupCohomology.IsCoboundary₂`, `groupCohomology.d₁₂`, `groupCohomology.cocycles₂`, and `groupCohomology.coboundaries₂` for trivial actions, and exhibit nontrivial witnesses on $\mathbb{Z}/3\mathbb{Z}$.

**Main declarations**

- `GroupExtension.IsCentral`, `GroupExtension.isCentral_iff_isCentralExtension_rightHom`, `GroupExtension.isCentral_ofSurjective_iff`, `GroupExtension.isCentral_iff_conjAct_eq_one`, `GroupExtension.Equiv.isCentral_iff`: central group extensions, bridges to `MonoidHom.IsCentralExtension` and `GroupExtension.ofSurjective`, conjugation criterion, and invariance under equivalences of extensions.
- `GroupExtension.prod`, `GroupExtension.semidirectOneEquivProd`, `GroupExtension.prod_isCentral_iff`, `GroupExtension.isCentral_prod`: direct product group extensions, equivalence with trivial-action semidirect product extensions, and centrality characterization.
- `groupCohomology.IsTwoCocycle`, `groupCohomology.coboundary`, `groupCohomology.IsCoboundary`, `groupCohomology.isCocycle₂_uncurry_iff_isTwoCocycle`, `groupCohomology.isCoboundary₂_uncurry_iff_isCoboundary`, `groupCohomology.d₁₂_trivial_apply`, `groupCohomology.mem_cocycles₂_trivial_iff_isTwoCocycle`, `groupCohomology.mem_coboundaries₂_trivial_iff_isCoboundary`: curried inhomogeneous $2$-cocycles and $2$-coboundaries and their comparison with low-degree group cohomology for trivial actions.
- `groupCohomology.antisymCup`, `groupCohomology.cupCocycle`: antisymmetrized $2$-cochains and bilinear character cup-product $2$-cocycles.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Borel–Torus Levi Decompositions and Split Group Extensions

`PaperLib.GroupTheory.GroupExtension.BorelTorusLevi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupExtension/BorelTorusLevi.lean) · 46 public theorems · 10 definitions · 653 lines

Flags: 2 formalization caveats

This module develops the group-theoretic structure of internal Borel–torus Levi decompositions $B = T \ltimes U$ of subgroups $B, T, U \le G$ of a group $G$, including uniqueness of Levi torus and unipotent factors, complementarity of $T_{\le B}$ and $U_{\le B}$ inside $B$, the canonical Levi projection $\pi_{B, T, U} : B \to^* T$, the canonical quotient isomorphism $B / U_{\le B} \simeq^* T$, the bundled split group extension $1 \to U_{\le B} \to B \to T \to 1$, $\Gamma$-equivariance under multiplicative actions stabilizing $B$, $T$, and $U$, and concrete instances on commutative groups and semidirect products $U \rtimes_\varphi T$.

**Main declarations**

- `Subgroup.IsBorelTorusLevi`, `Subgroup.isBorelTorusLevi_iff`: `Prop` mixin asserting that a subgroup triple $(B, T, U)$ in a group $G$ forms an internal Borel–torus Levi decomposition $B = T \ltimes U$ ($T \le B$, $U \le B$, $B$ solvable, $T$ commutative, $U$ normalized by $B$, $T \cap U = \bot$, and $B = T U$).
- `Subgroup.IsBorelTorusLevi.leviFactor`, `Subgroup.IsBorelTorusLevi.unipotentFactor`, `Subgroup.IsBorelTorusLevi.existsUnique_mul_decomposition`, `Subgroup.IsBorelTorusLevi.isComplement'_subgroupOf`, `Subgroup.IsBorelTorusLevi.isComplement'_subgroupOf_symm`: canonical torus and unipotent factors of $b \in B$, unique factorization $b = t u$, and subgroup complementarity of $T_{\le B}$ and $U_{\le B}$ inside $B$.
- `Subgroup.borelTorusLeviProj`, `Subgroup.borelTorusQuotientEquiv`, `Subgroup.borelTorusGroupExtension`, `Subgroup.borelTorusSplitting`: the surjective Levi projection $\pi_{B, T, U} : B \to^* T$ with kernel $U_{\le B}$, the canonical quotient isomorphism $B / U_{\le B} \simeq^* T$, and the bundled split `GroupExtension` $1 \to U_{\le B} \to B \to T \to 1$ with section $T \hookrightarrow B$.
- `Subgroup.smulSubgroupEndo`, `Subgroup.quotientSmulEndo`, `Subgroup.borelTorusLeviProj_smul`, `Subgroup.borelTorusQuotientEquiv_quotientSmulEndo`: induced subgroup and quotient endomorphisms for $\Gamma$-actions stabilizing $B$ and $U$, and $\Gamma$-equivariance of $\pi_{B, T, U}$ and $B / U_{\le B} \simeq^* T$.
- `Subgroup.instIsBorelTorusLeviTopTopBot`, `Subgroup.instIsBorelTorusLeviSemidirectProduct`, `Subgroup.exists_isBorelTorusLevi_semidirectProduct`, `Subgroup.not_isBorelTorusLevi_top`, `Subgroup.exists_not_isBorelTorusLevi`: canonical instances on commutative groups and semidirect products $U \rtimes_\varphi T$, together with non-abelian non-vacuity and non-tautology witnesses.

**Sources**: [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Carter 1993](https://openalex.org/W1602350096), *Finite Groups of Lie Type: Conjugacy Classes and Complex Characters*


### Ellis–Wiegold Commutator Map and Nilpotent Schur Multiplier Bound

`PaperLib.GroupTheory.GroupExtension.EllisWiegold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupExtension/EllisWiegold.lean) · 29 public theorems · 20 definitions · 1,440 lines

Building on `PaperLib.GroupTheory.GroupExtension.IteratedJacobi`, this module constructs the Ellis–Wiegold commutator map $\varepsilon_k \colon \bigotimes_{j=0}^{k+1} (G / Z(G))^{\mathrm{ab}} \to (\gamma_k(G) / \gamma_{k+1}(G)) \otimes_{\mathbb{Z}} (G / Z(G))^{\mathrm{ab}}$ on the $0$-indexed lower central series ($\gamma_0(G) = G$, $\gamma_1(G) = [G, G]$, $\gamma_{k+1}(G) = [\gamma_k(G), G]$), proves that Ganea's pairing on $(G / \gamma_{k+1}(G), \gamma_k(G) / \gamma_{k+1}(G))$ descends to $(\gamma_k(G) / \gamma_{k+1}(G)) \otimes_{\mathbb{Z}} (G / Z(G))^{\mathrm{ab}}$ and annihilates $\mathrm{im}(\varepsilon_k)$, and deduces the Ellis–Wiegold Schur multiplier inequality for finite nilpotent groups together with concrete nontriviality and sharpness witnesses.

**Main declarations**

- `Group.QbarAb`, `Group.LCFactor`, `Group.leftIterComm`, `Group.rightIterComm`, `Group.ellisWiegoldLeftComm`, `Group.ellisWiegoldMap`, `Group.ellisWiegoldMap_tprod`, `Group.ellisWiegoldMap_one_tprod`, `Group.ellisWiegoldMapTwo`, `Group.ellisWiegoldMapTwo_tmul`, `Group.range_ellisWiegoldMapTwo_eq`.
- `Group.lcFactorSubgroup`, `Group.lcFactorEquiv`, `Group.ellisWiegoldGaneaMap`, `Group.range_ellisWiegoldGaneaMap_eq`, `Group.ellisWiegoldGaneaMap_comp_ellisWiegoldMap_eq_zero`.
- `Group.natCard_schurMultiplier_mul_card_commutator_mul_prod_le`, `Group.natCard_schurMultiplier_mul_card_commutator_mul_range_le_of_nilpotencyClass_eq_two`, `Group.natCard_schurMultiplier_eq_abelianization_of_nilpotencyClass_le_one`.

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Ellis & Wiegold 1999](https://doi.org/10.1017/s0004972700036327), *A bound on the Schur multiplier of a prime-power group*


### Functoriality, Hopf's Formula, Capability, and Ganea's Five-Term Sequence

`PaperLib.GroupTheory.GroupExtension.GaneaSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupExtension/GaneaSequence.lean) · 57 public theorems · 17 definitions · 1,423 lines

This module develops functoriality of the homological Schur multiplier $M(G) = H_2(G; \mathbb{Z})$, universe-polymorphic Hopf's formula, unconditional stem transgression, the Beyl--Tappe epicenter $Z^*(G)$, and Ganea's five-term exact sequence for central extensions of arbitrary groups.

**Main declarations**

- `Group.barC₁Map`, `Group.barC₂Map`, `Group.barC₃Map`, `Group.SchurMultiplier.map`, `Group.SchurMultiplier.congr`, `MonoidHom.IsCentralExtension.map_schurTransgression_of_comp_eq`.
- `MonoidHom.IsCentralExtension.coe_schurTransgression_mem_commutator`, `MonoidHom.IsCentralExtension.range_schurTransgression_map_subtype`, `Group.SchurMultiplier.hopfFreeAddEquiv`, `Group.SchurMultiplier.hopfFreeAddEquiv_naturality`.
- `MonoidHom.IsStemExtension.surjective_schurTransgression'`, `MonoidHom.IsStemExtension.card_ker_dvd_card_schurMultiplier'`, `MonoidHom.IsStemExtension.finite_ker'`, `MonoidHom.IsStemExtension.finite'`.
- `Group.epicenter`, `Group.epicenter_eq_map_center_free_quotient`, `Group.epicenter_le_center`, `Group.instIsCapableQuotientEpicenter`, `Group.epicenter_le_of_isCapable_quotient`, `Group.isLeast_isCapable_quotient`, `Group.epicenter_eq_sInf_isCapable_quotient`, `Group.isCapable_iff_epicenter_eq_bot`.
- `Group.ganeaMap`, `Group.schurTransgression_ganeaMap_tmul`, `Group.ganeaTransgression`, `Group.ganeaTransgression_surjective`, `Group.range_map_mk_eq_ker_ganeaTransgression`, `Group.range_ganeaMap_eq_ker_map_mk`, `Group.card_schurMultiplier_mul_card_inf_commutator`, `Group.le_epicenter_iff_ganeaMap_eq_zero`, `Group.le_epicenter_iff_injective_schurMultiplier_map`, `Group.card_schurMultiplier_mul_card_eq_of_le_epicenter`, `Group.exists_le_epicenter_card_eq_prime`.
- `Group.not_isCapable_multiplicative_zmod_four`, `Group.isCapable_multiplicative_zmod_two_prod`, `Group.exists_normal_epicenter_le_and_not_isCapable_quotient`.

**Sources**: [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Hopf 1941](https://doi.org/10.1007/bf02565622), *Fundamentalgruppe und zweite Bettische Gruppe*; [Stallings 1965](https://doi.org/10.1016/0021-8693(65)90017-7), *Homology and central series of groups*


### Iterated Jacobi Identity in Arbitrary Lie Rings

`PaperLib.GroupTheory.GroupExtension.IteratedJacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupExtension/IteratedJacobi.lean) · 11 public theorems · 7 definitions · 294 lines

This module establishes the Ellis–Wiegold iterated Jacobi identity in arbitrary Lie rings `L`, together with `ℤ`-multilinear realizations of left- and right-nested iterated Lie brackets on `Fin (n + 1) → L`.

**Main declarations**

- `LieRing.leftIter`, `LieRing.rightIter`: left- and right-nested iterated Lie brackets on `Fin (n + 1) → L`.
- `LieRing.ellisWiegoldLeftBracket`, `LieRing.ellisWiegoldJacobiTerm`, `LieRing.ellisWiegoldJacobiSum`: the $j$-th bracket factor, summand, and alternating sum for `1 ≤ n`.
- `LieRing.ellisWiegoldJacobiSum_eq_zero`, `LieRing.lie_lie_add_lie_lie_add_lie_lie_eq_zero`: vanishing of the iterated Jacobi sum and its $n = 2$ cyclic specialization.
- `LieRing.leftIterMultilinear`, `LieRing.rightIterMultilinear`: `ℤ`-multilinear realizations of `LieRing.leftIter` and `LieRing.rightIter`.

**Sources**: Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Ellis & Wiegold 1999](https://doi.org/10.1017/s0004972700036327), *A bound on the Schur multiplier of a prime-power group*


### The Kaloujnine–Krasner Embedding, Semidirect Free Products, and Torsion-Free Group Rings

`PaperLib.GroupTheory.GroupExtension.KaloujnineKrasner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupExtension/KaloujnineKrasner.lean) · 43 public theorems · 11 definitions · 840 lines

Flags: 1 formalization caveat

This module develops three foundational group-theoretic and group-ring constructions on top of `Mathlib`:

1. **The Kaloujnine–Krasner Wreath-Product Embedding Theorem [KK51] and Regular Wreath-Product Functoriality**: Given a surjective group homomorphism $\pi : G \to^* Q$, choosing a transversal $t : Q \to G$ yields an injective group homomorphism `RegularWreathProduct.kaloujnineKrasnerHom` from $G$ into the regular wreath product $\ker(\pi) \wr_r Q$ commuting with the quotient projection (`RegularWreathProduct.rightHom`), together with its normal-subgroup specialization `RegularWreathProduct.kaloujnineKrasnerSubgroupHom` into $B \wr_r (G / B)$. We also establish covariant functoriality `RegularWreathProduct.mapRightOfInjective` along injective homomorphisms $\iota : Q_1 \hookrightarrow Q_2$ of quotient groups and the canonical semidirect-product identification `RegularWreathProduct.mulEquivSemidirectProduct` between $D \wr_r Q$ and $(Q \to D) \rtimes Q$ under the left-shift action `RegularWreathProduct.leftShiftAction`.
2. **Semidirect Free-Product Decomposition**: For any semidirect product $B \rtimes_\varphi A$ and any generating set $X$, the free product $(B \rtimes_\varphi A) * F(X)$ decomposes canonically as $(B * F(A \times X)) \rtimes A$ (`SemidirectProduct.coprodFreeGroupMulEquiv`) with respect to the diagonal action `SemidirectProduct.coprodFreeGroupAction`, compatibly with the canonical projection to $A$ (`SemidirectProduct.rightHom_comp_coprodFreeGroupMulEquiv`).
3. **Torsion-Free Commutative Group Rings Are Integral Domains**: Every cancellative commutative monoid with unique roots has the two-unique-products property (`CancelCommMonoid.twoUniqueProds_of_hasUniqueRoots`), proved by restricting finite subsets to their finitely generated submonoid and invoking `AffineMonoid.to_twoUniqueProds`. Consequently, every torsion-free commutative group has `TwoUniqueProds` (`CommGroup.twoUniqueProds_of_isMulTorsionFree`), and the group ring $R[A]$ over any domain ring $R$ is a domain (`MonoidAlgebra.isDomain_of_isMulTorsionFree`).
4. **Nontrivial and Sharpness Witnesses**: The non-split cyclic extension $\mathbb{Z}/4\mathbb{Z} \to \mathbb{Z}/2\mathbb{Z}$ embeds via Kaloujnine–Krasner into a regular wreath product (`RegularWreathProduct.exists_nonSplit_kaloujnineKrasner_zmod_four`), while $\mathbb{Z}[\mathbb{Z}]$ is an integral domain (`MonoidAlgebra.isDomain_int_multiplicative_int`) and $\mathbb{Z}[\mathbb{Z}/2\mathbb{Z}]$ admits explicit nonzero zero divisors (`MonoidAlgebra.exists_zeroDivisor_int_multiplicative_zmod_two`, `MonoidAlgebra.not_isDomain_int_multiplicative_zmod_two`).

**Main declarations**

- `RegularWreathProduct.kaloujnineKrasnerHom`, `RegularWreathProduct.kaloujnineKrasnerHom_injective`, `RegularWreathProduct.rightHom_comp_kaloujnineKrasnerHom`: Kaloujnine–Krasner wreath-product embedding for surjective homomorphisms.
- `RegularWreathProduct.kaloujnineKrasnerSubgroupHom`, `RegularWreathProduct.kaloujnineKrasnerSubgroupHom_injective`, `RegularWreathProduct.rightHom_comp_kaloujnineKrasnerSubgroupHom`: Kaloujnine–Krasner embedding for a normal subgroup $B \trianglelefteq G$.
- `RegularWreathProduct.mapRightOfInjective`, `RegularWreathProduct.mapRightOfInjective_injective`, `RegularWreathProduct.rightHom_comp_mapRightOfInjective`: covariant embedding of regular wreath products along an injective homomorphism of quotient groups.
- `RegularWreathProduct.leftShiftAction`, `RegularWreathProduct.mulEquivSemidirectProduct`, `RegularWreathProduct.rightHom_comp_mulEquivSemidirectProduct`: semidirect-product isomorphism for the regular wreath product.
- `SemidirectProduct.coprodFreeGroupAction`, `SemidirectProduct.coprodFreeGroupMulEquiv`, `SemidirectProduct.rightHom_comp_coprodFreeGroupMulEquiv`, `SemidirectProduct.eq_symm_inl_of_lift_rightHom_eq_one`: semidirect free-product decomposition $(B \rtimes_\varphi A) * F(X) \simeq^* (B * F(A \times X)) \rtimes A$.
- `CancelCommMonoid.twoUniqueProds_of_hasUniqueRoots`, `CommGroup.twoUniqueProds_of_isMulTorsionFree`, `MonoidAlgebra.isDomain_of_isMulTorsionFree`: two-unique-products property for torsion-free commutative groups and domain property for their group rings.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*


### Homological Schur Multiplier, Bar Transgression, and Finite Cover Bounds

`PaperLib.GroupTheory.GroupExtension.SchurMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupExtension/SchurMultiplier.lean) · 44 public theorems · 13 definitions · 1,038 lines

Building on `PaperLib.GroupTheory.GroupExtension.StemExtension`, we construct the universe-polymorphic homological Schur multiplier $M(G) = H_2(G; \mathbb{Z})$ (`Group.SchurMultiplier`) via the inhomogeneous bar resolution with its `Type 0` bridge `Group.schurMultiplierAddEquivH2` to Mathlib's `groupHomology.H2`, the canonical Schur transgression $\tau_E \colon M(G) \to \ker(p)$ identifying $M(G) \xrightarrow{\sim} \ker(u)$ for universal central extensions of perfect groups and surjecting onto $\ker(p)$ for all stem central extensions, and finiteness, exponent, and order bounds for Schur multipliers and stem covers of finite groups.

**Main declarations**

- `Group.barD₂`, `Group.barD₂_def`, `Group.barD₃`, `Group.barD₃_def`, `Group.barD₂_comp_barD₃`, `Group.SchurMultiplier`, `Group.SchurMultiplier.mk`, `Group.schurMultiplierAddEquivH2`
- `MonoidHom.IsCentralExtension.sectionChainMap`, `MonoidHom.IsCentralExtension.schurTransgression`, `MonoidHom.IsUniversalCentralExtension.bijective_schurTransgression`, `MonoidHom.IsUniversalCentralExtension.schurTransgressionEquiv`, `MonoidHom.IsStemExtension.surjective_schurTransgression`
- `Group.SchurMultiplier.instFinite`, `Group.SchurMultiplier.nsmul_card_eq_zero`, `Group.SchurMultiplier.exponent_dvd_card`, `Group.SchurMultiplier.card_dvd_card_pow_sq`, `MonoidHom.IsUniversalCentralExtension.card_eq_card_schurMultiplier_mul_card`, `MonoidHom.IsUniversalCentralExtension.finite`, `MonoidHom.IsStemExtension.finite_ker`, `MonoidHom.IsStemExtension.finite`, `MonoidHom.IsStemExtension.card_ker_dvd_card_schurMultiplier`

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Split Exact Sequences, Dual-Family Direct Summands, and Signed Root-Basis Actions

`PaperLib.GroupTheory.GroupExtension.SplitSummand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupExtension/SplitSummand.lean) · 55 public theorems · 24 definitions · 897 lines

Domain-agnostic (under standard Lean axioms) infrastructure for splitting exact sequences into direct products, detecting free abelian direct summands via dual families, and constructing equivariant signed permutation actions on free abelian groups supported on positive root half-systems:

1. **Split Exact Sequences**: Right-inverse splittings yield `MonoidHom.prodKerEquivOfSection` and `AddMonoidHom.prodKerEquivOfSection`. Left-split exact sequences $1 \to A \xrightarrow{f} G \xrightarrow{g} B \to 1$ with retraction $t : G \to A$ yield injectivity of $f$, `MonoidHom.kerEquivOfMulExactOfRetraction`, `MonoidHom.prodExactEquivOfRetraction`, and additive counterparts `AddMonoidHom.kerEquivOfExactOfRetraction` and `AddMonoidHom.prodExactEquivOfRetraction`.
2. **Dual-Family Free Summands**: Given $\varphi : G \to+ (\iota \to_0 \mathbb{Z})$ and $h$ with $\varphi(h(j)) = e_j$, `AddMonoidHom.sectionOfDualFamily` gives an injective right inverse, surjectivity of $\varphi$, and `AddMonoidHom.prodKerEquivOfDualFamily` (plus multiplicative `MonoidHom.prodKerEquivOfDualFamily` and countably infinite `Finsupp.domCongrNat` versions).
3. **Equivariant Signed Root-Basis Actions**: Given an involution $\nu$ on $\Delta$, positive half-system $P$, and commuting $\Gamma$-action, `Finsupp.signedRootDistribMulAction` extends the signed generator action on $P \to_0 M$, and `Finsupp.signedRootEval_smul` / `Finsupp.signedRootEvalMul_smul` give equivariance criteria.
4. **Positive and Negative Witnesses**: Nontrivial dual-family splitting, non-splitting of $\mathbb{Z} \to^+ \mathbb{Z}/2\mathbb{Z}$, equivariant action of $\mathbb{Z}^\times$ on $\mathrm{Bool}$, and failure of equivariance without covariance.

**Main declarations**

- `MonoidHom.prodKerEquivOfSection`, `AddMonoidHom.prodKerEquivOfSection`
- `MonoidHom.injective_of_retraction`, `AddMonoidHom.injective_of_retraction`
- `MonoidHom.kerEquivOfMulExactOfRetraction`, `AddMonoidHom.kerEquivOfExactOfRetraction`
- `MonoidHom.prodExactEquivOfRetraction`, `AddMonoidHom.prodExactEquivOfRetraction`
- `AddMonoidHom.sectionOfDualFamily`, `AddMonoidHom.surjective_of_dualFamily`, `AddMonoidHom.prodKerEquivOfDualFamily`, `AddMonoidHom.prodKerEquivOfDualFamilyNat`
- `MonoidHom.sectionOfDualFamily`, `MonoidHom.surjective_of_dualFamily`, `MonoidHom.prodKerEquivOfDualFamily`, `MonoidHom.prodKerEquivOfDualFamilyNat`
- `Finsupp.domCongrNat`, `Finsupp.signedRootEnd`, `Finsupp.signedRootHom`, `Finsupp.signedRootDistribMulAction`, `Finsupp.signedRootEval`, `Finsupp.signedRootEval_smul`, `Finsupp.signedRootEvalMul`, `Finsupp.signedRootEvalMul_smul`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Elements of Mathematics. Algebra I: Chapters 1--3*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Stem Central Extensions, Quasisimple Groups, and Universal Central Extensions

`PaperLib.GroupTheory.GroupExtension.StemExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupExtension/StemExtension.lean) · 42 public theorems · 5 definitions · 538 lines

Flags: 1 formalization caveat

A central extension $p \colon E \to G$ (`MonoidHom.IsCentralExtension`) is a **stem central extension** (`MonoidHom.IsStemExtension`) if $\ker(p) \le Z(E) \cap [E, E]$. A group $E$ is **quasisimple** (`Group.IsQuasisimple`) if $E = [E, E]$ is perfect and $E / Z(E)$ is simple. Building on `TauCeti.GroupTheory.GroupExtension.UniversalCentralExtension` and `TauCeti.GroupTheory.Commutator` (where `lem:central-extension-commutator-lifting`(ii) already appears as `MonoidHom.eq_of_comp_eq_of_ker_le_center`), we formalize stem extensions, quasisimple groups, commutator lifting and derived subgroups of central extensions, uniqueness of universal central extensions up to unique isomorphism over $G$, and the classification of stem central extensions as quotients of universal central extensions.

**Main declarations**

- `MonoidHom.IsStemExtension`, `MonoidHom.isStemExtension_iff`, `MonoidHom.IsStemExtension.ker_le_inf`, `MonoidHom.IsUniversalCentralExtension.isStemExtension`
- `Group.IsQuasisimple`, `Group.isQuasisimple_iff`, `Group.IsQuasisimple.nontrivial`, `Group.IsQuasisimple.not_isMulCommutative_quotient_center`, `Group.IsQuasisimple.of_isSimpleGroup`, `MonoidHom.IsStemExtension.isQuasisimple_of_isSimpleGroup`
- `MonoidHom.commutatorElement_eq_of_ker_le_center`, `MonoidHom.IsCentralExtension.map_commutator_eq_top`, `MonoidHom.IsCentralExtension.isPerfect_commutator`, `MonoidHom.IsCentralExtension.isStemExtension_comp_commutator_subtype`, `MonoidHom.IsCentralExtension.eq_commutator_of_isPerfect_of_map_eq_top`
- `MonoidHom.IsUniversalCentralExtension.lift`, `MonoidHom.IsUniversalCentralExtension.mulEquiv`, `MonoidHom.IsUniversalCentralExtension.existsUnique_mulEquiv_comp_eq`
- `MonoidHom.IsStemExtension.isPerfect`, `MonoidHom.IsUniversalCentralExtension.lift_surjective_of_isStemExtension`, `MonoidHom.IsUniversalCentralExtension.quotientKerLiftEquiv`, `MonoidHom.IsUniversalCentralExtension.existsUnique_ker_quotientEquiv_of_isStemExtension`

**Sources**: [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*; Gorenstein 2007, *Finite Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*


