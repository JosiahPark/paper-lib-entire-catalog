# Quotient

Area `PaperLib.GroupTheory.Quotient` of DeepMind's PaperLib: 8 modules, 377 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlanchfieldLyndon` | 46 | The Blanchfield--Lyndon Isomorphism and Relation Module Criteria |
| `Hopfian` | 37 | Residually Finite Permanence, Hopfian Groups, Malcev's Theorem, and Free-Product Functoriality |
| `NormalClosure` | 60 | Joint Normal-Closure Quotients, Universal Descent, and Congruence Extension |
| `PeriodicQuotient` | 83 | Periodic Burnside Quotients, Burnside Free Products, and Asymptotic Equationally Noetherianity |
| `RelationModule` | 25 | Conjugation on Subgroup Conjugacy Classes and the Relation Module Isomorphism |
| `SQUniversal` | 31 | Property F(2), SQ-Universal Groups, and Non-Simplicity Criteria |
| `SurfaceRACG` | 72 | Embeddability of Surface Groups and Free Products into Finite Right-Angled Coxeter Groups |
| `TwoGenerator` | 23 | Neumann–Neumann Two-Generator Embeddings and Rank-Two Free Quotients of Countable Groups |

### The Blanchfield--Lyndon Isomorphism and Relation Module Criteria

`PaperLib.GroupTheory.Quotient.BlanchfieldLyndon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Quotient/BlanchfieldLyndon.lean) · 46 public theorems · 16 definitions · 1,174 lines

This module connects the abelianized relation subgroup $R_{\mathrm{ab}} = R / [R, R]$ of a group presentation `PresentedGroup S` (regarded as a left $\mathbb{Z}[G]$-module via conjugation) to the Fox-derivative relation module `TauCeti.MonoidAlgebra.relationModule ℤ (PresentedGroup S) PresentedGroup.of`, and establishes algebraic criteria for cyclicity of the relation module and right-cancellation of $(t - 1)$ in group rings `MonoidAlgebra R G`.

**Main declarations**

- `MonoidHom.RelationAbelianization`, `MonoidHom.RelationAbelianization.of`: the additive abelianized kernel `Additive (Abelianization φ.ker)` of a group homomorphism `φ : E →* G`, its canonical map `of : φ.ker → MonoidHom.RelationAbelianization φ`, and its conjugation `DistribMulAction G` and `Module (MonoidAlgebra ℤ G)` structures when `[Fact (Function.Surjective φ)]`.
- `PresentedGroup.RelationAbelianization`, `PresentedGroup.RelationAbelianization.single_one_smul_of`, `PresentedGroup.RelationAbelianization.span_relators_eq_top`: the left $\mathbb{Z}[G]$-module $R_{\mathrm{ab}}$ of a presentation `PresentedGroup S`, its conjugation action on relators, and generation by the images of `S`.
- `PresentedGroup.foxDerivVec`, `PresentedGroup.foxDerivVec_mem_relationModule`, `PresentedGroup.foxRelationModuleHom`, `PresentedGroup.foxRelationModuleEquiv`: the projected Fox derivative vector, its membership in the Fox relation module on `ker (PresentedGroup.mk S)`, and the Blanchfield--Lyndon $\mathbb{Z}[G]$-linear isomorphism `PresentedGroup.RelationAbelianization S ≃ₗ[MonoidAlgebra ℤ (PresentedGroup S)] TauCeti.MonoidAlgebra.relationModule ℤ (PresentedGroup S) PresentedGroup.of`.
- `PresentedGroup.isPrincipal_relationAbelianization_iff`, `PresentedGroup.isCyclic_relationAbelianization_iff`: equivalence of single-generator (`Module.IsPrincipal`) generation between the abelianized relation subgroup and the Fox relation module.
- `MonoidAlgebra.mul_single_sub_one_injective_of_orderOf_eq_zero`, `MonoidAlgebra.relationModuleProj`, `MonoidAlgebra.relationModule_proj_injective_of_orderOf_eq_zero`, `MonoidAlgebra.relationModuleProjEquivRange`, `MonoidAlgebra.isPrincipal_relationModule_iff_isPrincipal_range_proj`: injectivity of right multiplication by `single t 1 - 1` when `orderOf t = 0`, and coordinate projection injectivity, left-ideal isomorphism, and cyclicity transfer for two-generator relation modules.
- `PresentedGroup.nontrivial_relationAbelianization_commutator_finTwo`, `PresentedGroup.isPrincipal_relationAbelianization_commutator_finTwo`, `MonoidAlgebra.mul_single_sub_one_not_injective_zmodTwo`: concrete `[Nontrivial]` witnesses and a torsion sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Quotient.BlanchfieldLyndon` covering conjugation Z[G]-module structure on abelianized presentation kernels, the Blanchfield–Lyndon Fox-derivative relation module isomorphism, cyclicity criteria, and right-cancellation in group rings. (48 declarations; Lyndon 1950; Blanchfield 1957; Fox 1953; Lyndon & Schupp 2001)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Lyndon 1950](https://doi.org/10.2307/1969440), *Cohomology theory of groups with a single defining relation*; [Blanchfield 1957](https://doi.org/10.2307/1969966), *Intersection theory of manifolds with operators with applications to knot theory*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*


### Residually Finite Permanence, Hopfian Groups, Malcev's Theorem, and Free-Product Functoriality

`PaperLib.GroupTheory.Quotient.Hopfian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Quotient/Hopfian.lean) · 37 public theorems · 7 definitions · 612 lines

Permanence properties and divisible counterexamples for residually finite groups (`Group.ResiduallyFinite`, `AddGroup.ResiduallyFinite`), Hopfian groups (`Group.IsHopfian`, `AddGroup.IsHopfian`), Malcev's theorem bridged from `TauCeti` with applications to cyclic, free, right-angled Coxeter, and right-angled Artin groups, unilateral left shift counterexamples on `ℕ → G`, and functoriality, reduced-word injectivity, binary-to-indexed equivalence, and finite generation for free products (`Monoid.Coprod`, `Monoid.CoprodI`).

**Main declarations**

- `Group.residuallyFinite_iff_forall_exists_fintype_monoidHom`, `Group.ResiduallyFinite.of_injective`, `MulEquiv.residuallyFinite_iff`, `Group.instResiduallyFinitePi`, `AddGroup.instResiduallyFiniteInt`: homomorphism characterization, embedding/isomorphism permanence, direct products, and residual finiteness of `ℤ`.
- `Group.not_residuallyFinite_of_radicable`, `AddGroup.not_residuallyFinite_of_divisible`, `AddGroup.not_residuallyFinite_rat`: non-residual-finiteness of nontrivial radicable/divisible groups and `ℚ`.
- `Group.IsHopfian`, `AddGroup.IsHopfian`, `Group.isHopfian_iff`, `Group.IsHopfian.mulAutOfSurjective`: Hopfian group classes and automorphism promotion.
- `Group.ResiduallyFinite.instIsHopfian`, `AddGroup.ResiduallyFinite.instIsHopfian`, `Group.ResiduallyFinite.isHopfian`, `FreeGroup.instIsHopfian`, `SimpleGraph.instIsHopfianRightAngledCoxeterGroup`, `SimpleGraph.instIsHopfianRightAngledArtinGroup`: Malcev's theorem and concrete Hopfian groups.
- `Group.natShiftMonoidHom`, `Group.not_injective_natShiftMonoidHom`, `Group.not_isHopfian_nat_arrow`, `AddGroup.not_isHopfian_nat_arrow_int`, `Group.not_isHopfian_multiplicative_nat_arrow_int`: non-Hopfian unilateral left shifts.
- `Monoid.CoprodI.map`, `Monoid.CoprodI.map_injective`, `Monoid.Coprod.boolFamily`, `Monoid.Coprod.mulEquivCoprodIBool`, `Monoid.Coprod.instGroupFG`, `Monoid.CoprodI.instGroupFG`: functoriality, injectivity, binary-to-indexed isomorphism, and finite generation of free products.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Quotient.Hopfian` covering permanence properties and divisible counterexamples for residually finite groups, Hopfian groups, Malcev's theorem, unilateral shift counterexamples, and free-product functoriality. (51 declarations; Lyndon & Schupp 2001; Magnus, Karrass & Solitar 1966; Robinson 1996)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Joint Normal-Closure Quotients, Universal Descent, and Congruence Extension

`PaperLib.GroupTheory.Quotient.NormalClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Quotient/NormalClosure.lean) · 60 public theorems · 12 definitions · 647 lines

Given two subgroups `H, K ≤ G` of a group `G`, quotients of `G` annihilating both `H` and `K` factor canonically through the normal closure `Subgroup.jointNormalClosure H K` of `H ∪ K`. Dual to collapsing two subgroups simultaneously is extending congruences from a single subgroup `H ≤ G` to all of `G` without introducing new relations inside `H`, captured by the congruence extension property `Subgroup.HasCongruenceExtension H`.

**Main declarations**

- `Subgroup.jointNormalClosure`: the normal closure `normalClosure (H ⊔ K : Set G)` generated as a normal subgroup of `G` by `H` and `K`.
- `Subgroup.NormalClosureSupQuotient`, `Subgroup.normalClosureSupMk`: the quotient group `G ⧸ jointNormalClosure H K` and its canonical projection, with single-subgroup specialization `Subgroup.NormalClosureQuotient` and `Subgroup.normalClosureQuotientMk`.
- `Subgroup.normalClosureSupLift`, `Subgroup.normalClosureSupHomEquiv`: universal descent of group homomorphisms `ρ : G →* Q` satisfying `H ≤ ρ.ker` and `K ≤ ρ.ker`, and the induced equivalence.
- `Subgroup.normalClosureSupMap`: functoriality of `NormalClosureSupQuotient` along group homomorphisms `f : G₁ →* G₂` satisfying `H₁ ≤ H₂.comap f` and `K₁ ≤ K₂.comap f`.
- `Subgroup.normalClosureSupQuotientEquiv`, `Subgroup.normalClosureQuotientEquiv`: third-isomorphism group equivalences `(NormalClosureSupQuotient H K) ⧸ N.map (normalClosureSupMk H K) ≃* G ⧸ N` and `(NormalClosureQuotient H) ⧸ N.map (normalClosureQuotientMk H) ≃* G ⧸ N`.
- `Subgroup.quotientToNormalClosureQuotient`, `Subgroup.HasCongruenceExtension`: canonical map `H ⧸ N →* G ⧸ normalClosure (N.map H.subtype : Set G)` for `N ◁ H`, kernel and injectivity criteria, retract criterion `Subgroup.HasCongruenceExtension.of_retract`, isomorphism invariance, and proper nontrivial positive and negative witnesses in `DihedralGroup 4`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Quotient.NormalClosure` covering joint normal-closure quotients G / &lt;&lt;H u K>>, universal homomorphism descent, functoriality, and the congruence extension property for subgroups. (65 declarations; Robinson 1996; Lyndon & Schupp 2001; Lang 2002)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Periodic Burnside Quotients, Burnside Free Products, and Asymptotic Equationally Noetherianity

`PaperLib.GroupTheory.Quotient.PeriodicQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Quotient/PeriodicQuotient.lean) · 83 public theorems · 20 definitions · 886 lines

This module develops the power subgroup $G^n = \langle x^n : x \in G \rangle$, the periodic Burnside quotient $G / G^n$ with its universal property, functoriality, automorphism and outer automorphism actions, the Burnside free product $A \ast^n B = (A \ast B) / (A \ast B)^n$ with injectivity of factor embeddings and universal property in the variety of $n$-periodic groups, Burnside free (in)decomposability, asymptotic equationally Noetherian periodic quotients, and non-elementary word-hyperbolic groups.

**Main declarations**

- `Group.powerSubgroup`, `Group.powerSubgroup_characteristic`, `Group.instNormalPowerSubgroup`, `Group.powerSubgroup_le_of_dvd`, `Group.powerSubgroup_map_eq_of_surjective`, `Group.powerSubgroup_eq_bot_iff`: the characteristic subgroup $G^n$ generated by $n$-th powers.
- `Group.BurnsideQuotient`, `Group.burnsideQuotientMk`, `Group.burnsideQuotientLift`, `Group.burnsideQuotientMap`, `Group.burnsideQuotientCongr`, `Group.burnsideQuotientAutHom`, `Group.burnsideQuotientOutAutHom`: the periodic Burnside quotient $G / G^n$ and induced actions of $\mathrm{Aut}(G)$ and $\mathrm{Out}(G)$.
- `Group.IsPeriodicOfExponent`: the predicate $\forall g \in G,\, g^n = 1$ and its equivalence with `Group.HasExponentDividing` for $n \ge 1$.
- `Group.BurnsideFreeProduct`, `Group.BurnsideFreeProduct.inl_injective`, `Group.BurnsideFreeProduct.inr_injective`, `Group.BurnsideFreeProduct.exists_universal`, `Group.BurnsideFreeProduct.mulEquivBurnsideQuotientCoprod`: the Burnside free product in the variety of groups of exponent dividing $n$.
- `Group.IsBurnsideFreelyDecomposable`, `Group.IsBurnsideFreelyIndecomposable`: Burnside free (in)decomposability and isomorphism invariance.
- `Group.ArePeriodicQuotientsAsympEqNoetherian`: asymptotic equationally Noetherian property for odd-exponent periodic quotients of a group.
- `Group.IsNonElementaryHyperbolic`: non-elementary word-hyperbolic groups, together with positive and negative witnesses under standard Lean axioms.
- `Group.not_isMulCommutative_freeBurnsideGroup_odd`: non-commutativity of the free Burnside group $B(r, 2p - 1)$ for $r \ge 2$ and $p \ge 2$.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Quotient.PeriodicQuotient` covering characteristic power subgroups G^n, periodic Burnside quotients G / G^n, Burnside free products A *^n B, induced Aut and Out actions, and asymptotic equationally Noetherian periodic quotients. (85 declarations; Olshanskii 1991; Baumslag, Myasnikov & Remeslennikov 1999; Lyndon & Schupp 2001)

**Sources**: [Olshanskii 1991](https://doi.org/10.1007/978-94-011-3618-1), *Geometry of Defining Relations in Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*


### Conjugation on Subgroup Conjugacy Classes and the Relation Module Isomorphism

`PaperLib.GroupTheory.Quotient.RelationModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Quotient/RelationModule.lean) · 25 public theorems · 6 definitions · 433 lines

For a group homomorphism `φ : E →* G` with kernel `N = φ.ker`, ambient conjugation in `E` induces a well-defined action of `G` on the `N`-conjugacy classes `conjugatesOf n` (`n : N`), independent of the choice of lift in `φ ⁻¹' {g}`. Factoring `φ` through `E ⧸ Subgroup.normalClosure W` for `W ⊆ φ.ker` yields a quotient extension whose kernel is canonically isomorphic to `N ⧸ ((Subgroup.normalClosure W).subgroupOf N)`. For any group `N` and normal subgroup `K ◁ N`, `Group.Abelianization (N ⧸ K)` is canonically isomorphic to the commutative quotient `N ⧸ (K ⊔ commutator N)`, recovering absolute and relative Gruenberg–Lyndon relation modules of group presentations when `E` is free.

**Main definitions**

- `PaperLib.Subgroup.normalSubgroupConjOrbit`: the ambient `E`-conjugate orbit of `W : Set N` inside a normal subgroup `N ◁ E`.
- `PaperLib.MonoidHom.quotientExtensionProj`, `PaperLib.MonoidHom.quotientKerMulEquiv`: the induced quotient extension projection `E ⧸ Subgroup.normalClosure W →* G` and kernel quotient isomorphism `φ.ker ⧸ (Subgroup.normalClosure W).subgroupOf φ.ker ≃* (quotientExtensionProj φ hW).ker`.
- `PaperLib.QuotientGroup.instIsMulCommutativeSupCommutator`: commutativity of `N ⧸ (K ⊔ commutator N)` for any normal subgroup `K ◁ N` (scoped under `PaperLib.QuotientGroup`).
- `PaperLib.Abelianization.quotientToMod`, `PaperLib.Abelianization.modToQuotient`, `PaperLib.Abelianization.quotientMulEquiv`: the relation module isomorphism `Group.Abelianization (N ⧸ K) ≃* N ⧸ (K ⊔ commutator N)`.

**Main results**

- `PaperLib.Subgroup.conj_image_conjugatesOf_eq_image`, `PaperLib.Subgroup.conjugatesOf_conjNormal_eq_of_apply_eq`, `PaperLib.Subgroup.conj_image_conjugatesOf_eq_of_apply_eq`: coset-lift invariance of ambient conjugation on subgroup conjugacy classes `conjugatesOf n` along `φ : E →* G`.
- `PaperLib.Subgroup.conjNormal_image_normalSubgroupConjOrbit`, `PaperLib.Subgroup.normalClosure_image_eq_map_normalClosure_orbit`: conjugation invariance of ambient conjugate orbits and normal-closure identity `normalClosure (N.subtype '' W) = ...`.
- `PaperLib.MonoidHom.quotientExtensionProj_comp_mk'`, `PaperLib.MonoidHom.surjective_quotientExtensionProj_iff`, `PaperLib.MonoidHom.ker_quotientExtensionProj_eq_map`: universal factorization, surjectivity, and kernel characterization for the induced quotient extension projection.
- `PaperLib.Abelianization.subsingleton_quotient_iff_sup_commutator_eq_top`, `PaperLib.Abelianization.nontrivial_quotient_iff_sup_commutator_ne_top`: triviality criteria for `Group.Abelianization (N ⧸ K)`.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Property F(2), SQ-Universal Groups, and Non-Simplicity Criteria

`PaperLib.GroupTheory.Quotient.SQUniversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Quotient/SQUniversal.lean) · 31 public theorems · 2 definitions · 481 lines

Combining subgroup congruence extension (`Subgroup.HasCongruenceExtension`) with the Neumann–Neumann realization of every countable group inside a quotient of `FreeGroup (Fin 2)` shows that any group containing a congruence-extendable rank-two free subgroup is SQ-universal (subquotient-universal), meaning every countable group embeds injectively into one of its quotients. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Group.HasPropertyF2`, `PaperLib.Group.hasPropertyF2_iff`: groups containing a congruence-extendable subgroup isomorphic to `FreeGroup (Fin 2)`.
- `PaperLib.Group.IsSQUniversal`, `PaperLib.Group.isSQUniversal_iff`: groups whose quotients embed every countable group in the same universe.

**Main results**

- `PaperLib.Group.IsSQUniversal.exists_normal_and_injective_univ`, `PaperLib.Group.isSQUniversal_iff_forall_univ`: universe-independent countable quotient embeddings via `FreeGroup (Fin 2)` quotients.
- `PaperLib.Group.IsSQUniversal.of_surjective`, `PaperLib.Group.IsSQUniversal.of_quotient`, `PaperLib.Group.IsSQUniversal.of_mulEquiv`, `PaperLib.MulEquiv.isSQUniversal_iff`, `PaperLib.Group.HasPropertyF2.of_mulEquiv`, `PaperLib.MulEquiv.hasPropertyF2_iff`: surjective pullback and cross-universe isomorphism invariance.
- `PaperLib.Group.HasPropertyF2.of_retract`, `PaperLib.Group.HasPropertyF2.of_split_freeGroup_fin_two`, `PaperLib.FreeGroup.instHasPropertyF2FinTwo`, `PaperLib.Group.HasPropertyF2.instIsSQUniversal`, `PaperLib.Group.HasPropertyF2.isSQUniversal`, `PaperLib.Group.IsSQUniversal.exists_injective_freeGroup_fin_two`, `PaperLib.Group.IsSQUniversal.exists_subgroup_mulEquiv_freeGroup_fin_two`: retract criteria, SQ-universality of groups with Property `F(2)`, and rank-two free subgroups of SQ-universal groups.
- `PaperLib.Group.IsSQUniversal.exists_injective_of_isSimpleGroup`, `PaperLib.Group.IsSQUniversal.exists_injective_prod_freeGroup_fin_two_of_isSimpleGroup`, `PaperLib.Group.IsSQUniversal.not_isSimpleGroup_of_not_exists_injective_prod_freeGroup_fin_two`: embeddings of countable groups and `FreeGroup (Fin 2) × FreeGroup (Fin 2)` into simple SQ-universal groups.
- `PaperLib.Group.finite_of_zpowers_eq_top_of_pow_eq_one`, `PaperLib.Group.finite_of_zpowers_eq_top_of_zpow_eq_one`, `PaperLib.Group.not_isSimpleGroup_of_infinite_of_isCyclic`, `PaperLib.DihedralGroup.not_isSimpleGroup`, `PaperLib.DihedralGroup.not_isSimpleGroup_zero`, `PaperLib.DihedralGroup.not_isSimpleGroup_of_mulEquiv_zero`, `PaperLib.Group.not_isSimpleGroup_of_trichotomy`: non-simplicity of infinite cyclic groups, dihedral groups `DihedralGroup n` (`n ≠ 1`), and groups satisfying the cyclic, infinite dihedral, or SQ-universal trichotomy without `FreeGroup (Fin 2) × FreeGroup (Fin 2)` subgroups.
- `PaperLib.FreeGroup.instIsSQUniversalFinTwo`, `PaperLib.Group.not_hasPropertyF2_of_isMulCommutative`, `PaperLib.Group.not_hasPropertyF2_of_commGroup`, `PaperLib.Group.not_isSQUniversal_of_isMulCommutative`, `PaperLib.Group.not_isSQUniversal_of_commGroup`, `PaperLib.Group.not_hasPropertyF2_multiplicative_int`, `PaperLib.Group.not_isSQUniversal_multiplicative_int`: positive witness on `FreeGroup (Fin 2)` and failure on commutative groups and `Multiplicative ℤ`.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Embeddability of Surface Groups and Free Products into Finite Right-Angled Coxeter Groups

`PaperLib.GroupTheory.Quotient.SurfaceRACG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Quotient/SurfaceRACG.lean) · 72 public theorems · 28 definitions · 1,136 lines

`Group.EmbedsInFiniteRACG` characterizes groups embedding into the right-angled Coxeter group of a finite simple graph. We prove permanence, residual finiteness, Hopficity, and free-product closure, develop Klein four-group semidirect representations and presented-group endomorphism descent, and construct explicit finite RACG embeddings for free groups and closed surface groups.

**Main declarations**

- `SimpleGraph.racgCongr`, `Group.EmbedsInFiniteRACG`, `Group.EmbedsInFiniteRACG.of_injective_racg`, `Group.embedsInFiniteRACG_iff_exists_fin`, `Group.embedsInFiniteRACG_iff_univ`, `Group.EmbedsInFiniteRACG.of_injective`, `MulEquiv.embedsInFiniteRACG_iff`, `Group.EmbedsInFiniteRACG.residuallyFinite`, `Group.EmbedsInFiniteRACG.isHopfian`, `Group.multiplicativeIntToEdgelessFinTwoRACG`, `Group.not_embedsInFiniteRACG_multiplicative_rat`
- `Group.kleinFourAction`, `Group.kleinFourPerm`, `Group.kleinFourLeftReg`, `SimpleGraph.injective_of_racgLift_comp_eq_kleinFourLeftReg`, `PresentedGroup.endomorphismLift`, `FreeGroup.toEdgelessBoolRACG`, `FreeGroup.toEdgelessBoolRACG_injective`
- `TauCeti.SurfaceGroup.nonorientableRACGGraph`, `TauCeti.SurfaceGroup.Nonorientable.toRACGHom`, `TauCeti.SurfaceGroup.Nonorientable.toRACGHom_injective`, `TauCeti.SurfaceGroup.orientableRACGGraph`, `TauCeti.SurfaceGroup.orientableRACGQ`, `TauCeti.SurfaceGroup.Orientable.toRACGHom`, `Group.instEmbedsInFiniteRACGMultiplicativeZModTwo`, `TauCeti.SurfaceGroup.Orientable.toRACGHom_injective`
- `SimpleGraph.sigmaGraph`, `SimpleGraph.coprodIRACGEquiv`, `Monoid.Coprod.instEmbedsInFiniteRACG`, `Monoid.CoprodI.instEmbedsInFiniteRACG`, `Monoid.Coprod.surface_freeGroup_embedsInFiniteRACG_residuallyFinite_isHopfian`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Quotient.SurfaceRACG` covering embeddability of free groups, closed orientable and non-orientable surface groups, and finite free products into right-angled Coxeter groups on finite simple graphs, yielding residual finiteness and Hopficity. (89 declarations; Davis 2025; Crisp & Wiest 2004; Haglund & Wise 2007; Björner & Brenti 2005)

**Sources**: [Davis 2025](https://doi.org/10.1007/978-3-031-91303-7), *The Geometry and Topology of Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Crisp & Wiest 2004](https://doi.org/10.2140/agt.2004.4.439), *Embeddings of graph braid and surface groups in right-angled Artin groups and braid groups*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Neumann–Neumann Two-Generator Embeddings and Rank-Two Free Quotients of Countable Groups

`PaperLib.GroupTheory.Quotient.TwoGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Quotient/TwoGenerator.lean) · 23 public theorems · 6 definitions · 371 lines

This module formalizes the unrestricted shift wreath extension $\mathcal{W}(G) = G^{\mathbb{Z}} \rtimes_\sigma \mathbb{Z}$ of a group $G$, the commutator identity $[\psi(g), t] = \delta_0(g)$ between half-line step elements and the shift generator, and the B. H. Neumann–H. Neumann theorem embedding every countable group (in any universe $u$) into a $2$-generated group in the same universe and hence into a quotient $F_2 / K$ of the rank-$2$ free group `FreeGroup (Fin 2)`.

**Main declarations**

- `Group.shiftIntAction`: the right-shift action `Multiplicative ℤ →* MulAut (ℤ → G)` sending `k` to `f ↦ (fun x ↦ f (x - Multiplicative.toAdd k))`.
- `Group.ShiftWreath`: the unrestricted shift wreath extension `(ℤ → G) ⋊[shiftIntAction G] Multiplicative ℤ`.
- `Group.shiftWreathGen`: the shift generator `SemidirectProduct.inr (Multiplicative.ofAdd 1)` of `ShiftWreath G`, together with `Group.shiftWreathGen_zpow`, `Group.shiftWreathGen_zpow_conj_inl`, and `Group.shiftWreathGen_conj_inl`.
- `Group.shiftWreathSingle₀`, `Group.shiftWreathSingle₀_injective`: the injective point-mass homomorphism `G →* ShiftWreath G` supported at coordinate `0 : ℤ`.
- `Group.shiftWreathStep`, `Group.commutatorElement_shiftWreathStep_gen`: the half-line step element supported on `{x : ℤ | 0 ≤ x}` and its commutator identity `⁅shiftWreathStep g, shiftWreathGen G⁆ = shiftWreathSingle₀ G g`.
- `Group.exists_injective_shiftWreath_and_two_generators_of_seq`, `Group.exists_injective_and_two_generators_of_seq`: embeds any group `C` into `ShiftWreath (ShiftWreath C)` so that a given countable sequence lies in a $2$-generated subgroup.
- `Group.exists_two_generated_overgroup_and_injective`: every countable group embeds injectively into a $2$-generated overgroup in the same universe.
- `Group.exists_normal_freeGroup_fin_two_and_injective`: every countable group `C` embeds injectively into `FreeGroup (Fin 2) ⧸ K` for some normal subgroup `K` of `FreeGroup (Fin 2)`.
- `Group.exists_normal_freeGroup_fin_two_and_injective_multiplicative_rat`, `Group.not_exists_injective_multiplicative_rat_to_freeGroup_fin_two`: non-vacuity and sharpness witnesses on `Multiplicative ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Quotient.TwoGenerator` covering unrestricted shift wreath extensions G^Z rtimes Z, half-line step commutator identities, and the B. H. Neumann–H. Neumann theorem embedding every countable group into a 2-generator group and quotient of F_2. (24 declarations; Neumann & Neumann 1959; Higman, Neumann & Neumann 1949; Lyndon & Schupp 2001)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Neumann & Neumann 1959](https://doi.org/10.1112/jlms/s1-34.4.465), *Embedding Theorems for Groups*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*


