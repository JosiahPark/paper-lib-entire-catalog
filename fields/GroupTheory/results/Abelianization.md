# Abelianization

Area `PaperLib.GroupTheory.Abelianization` of DeepMind's PaperLib: 10 modules, 526 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 88 | Exactness, Perfectness, Nilpotent Generation, and Ambient-Commutator Sequences of Abelianization |
| `Coinvariants` | 58 | Multiplicative Action Displacements and Abelianized Coinvariants |
| `Coprod` | 50 | Abelianization of Free Products and Higman–Neumann–Neumann Extensions |
| `ExponentResidual` | 70 | $n$-Torsion Subgroups, Exponent Residuals $G^{[n]}$, and Coprime Splitting |
| `PerfectQuotient` | 11 | Low-Degree Integral Group Homology, Perfect Quotients, and Hopf's Schur Multiplier |
| `ProfiniteSemidirectInterop/CrossedHomProfiniteSemidirectSplitBridge` | 45 | Crossed Homomorphism Torsors, Semidirect Factors, and Profinite Splitting Bridges |
| `SemidirectProduct` | 84 | Abelianization of Semidirect Products |
| `TorsionDuality` | 40 | Roots of Unity, Pontryagin Duality for $G / G^{[n]}$, and Character Restriction Fibers |
| `TorsionFree` | 41 | Torsion-Free Abelianization |
| `Transfer` | 39 | The Abelianized Transfer (Verlagerung) and Coprime-Index Splitting |

### Exactness, Perfectness, Nilpotent Generation, and Ambient-Commutator Sequences of Abelianization

`PaperLib.GroupTheory.Abelianization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/Basic.lean) · 88 public theorems · 13 definitions · 973 lines

This module develops the foundational kernel, image, right-exactness, perfectness, nilpotent generation, and normal-subgroup five-term exactness theory of the group abelianization functor `Abelianization`:

1. **Ambient-commutator subgroups and quotients**: For any subgroup `N ≤ G`, `Subgroup.ambientCommutator N := (⁅(⊤ : Subgroup G), N⁆).subgroupOf N` is normal in `N` and satisfies `_root_.commutator N ≤ N.ambientCommutator ≤ (_root_.commutator G).subgroupOf N`, making `Subgroup.AmbientCommutatorQuotient N := N ⧸ N.ambientCommutator` a commutative group equipped with canonical projection `Subgroup.ambientCommutatorMk` and universal lift `Subgroup.ambientCommutatorLift`.
2. **Surjectivity, kernel, image, and right-exactness of `Abelianization.map`**: Coset equality criteria for `Abelianization.of`, subgroup lattice preimage formula `(S.map of).comap of = S ⊔ commutator G`, kernel and image formulas for `Abelianization.map f`, necessary and sufficient conditions for surjectivity and injectivity of `Abelianization.map f`, and right-exactness `(map f).range = (map g).ker` when `f.range = g.ker` and `g` is surjective.
3. **Commutativity, perfectness, nilpotent generation, and concrete witnesses**: Injectivity and bijectivity characterizations of `Abelianization.of` via `IsMulCommutative G`, triviality characterizations via `Group.IsPerfect G`, triviality of solvable groups with trivial abelianization, P. Hall's nilpotent surjectivity and generation criteria for `[Group.IsNilpotent H]`, and concrete witnesses on `alternatingGroup (Fin 5)` and `Equiv.Perm (Fin 3)` (`Abelianization (Equiv.Perm (Fin 3)) ≃* ℤˣ`).
4. **Normal-subgroup exact sequence and Hopf's intersection-commutator kernel**: Identification `↥(map N.subtype).range ≃* N ⧸ (commutator G).subgroupOf N`, canonical surjections `Abelianization N ↠ N.AmbientCommutatorQuotient ↠ N ⧸ (commutator G).subgroupOf N`, exactness of `N.AmbientCommutatorQuotient →* Abelianization G →* Abelianization (G ⧸ N) → 1` for `N ◁ G`, and Hopf's kernel isomorphism `kerAmbientCommutatorQuotientMulEquiv`.

**Main declarations**

- `Subgroup.ambientCommutator`, `Subgroup.commutator_le_ambientCommutator`, `Subgroup.ambientCommutator_le_commutator_subgroupOf`, `Subgroup.map_subtype_ambientCommutator`, `Subgroup.AmbientCommutatorQuotient`, `Subgroup.ambientCommutatorMk`, `Subgroup.ambientCommutatorLift`, `Subgroup.ambientCommutatorLiftEquiv`
- `Abelianization.of_surjective`, `Abelianization.of_eq_of_iff`, `Abelianization.of_eq_of_iff_mul_inv`, `Abelianization.comap_of_map`, `Abelianization.map_of_eq_top_iff`, `Abelianization.of_mem_ker_map_iff`, `Abelianization.comap_of_ker_map`, `Abelianization.range_map`, `Abelianization.map_surjective_iff`, `Abelianization.map_surjective`, `Abelianization.map_injective_iff`, `Abelianization.map_injective_iff_eq`, `Abelianization.range_map_le_ker_map`, `Abelianization.range_map_eq_ker_map`
- `Abelianization.of_injective_iff`, `Abelianization.of_bijective_iff`, `Abelianization.subsingleton_iff_isPerfect`, `Abelianization.subsingleton_iff_commutator_eq_top`, `Abelianization.nontrivial_iff_not_isPerfect`, `Abelianization.nontrivial_iff_commutator_ne_top`, `Abelianization.instSubsingletonOfIsPerfect`, `Abelianization.subsingleton_of_isSolvable`, `Abelianization.surjective_iff_map_surjective`, `Abelianization.closure_eq_top_iff_closure_image_of_eq_top`, `Abelianization.permFinThreeAbelianizationMulEquiv`
- `Abelianization.ker_of_comp_subtype`, `Abelianization.of_mem_ker_map_subtype_iff`, `Abelianization.rangeMapSubtypeMulEquiv`, `Abelianization.abelianizationToAmbientCommutatorQuotient`, `Abelianization.ambientCommutatorQuotientToModCommutator`, `Abelianization.ambientCommutatorQuotientToAbelianization`, `Abelianization.range_ambientCommutatorQuotientToAbelianization_eq_ker_map_mk'`, `Abelianization.kerAmbientCommutatorQuotientMulEquiv`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*


### Multiplicative Action Displacements and Abelianized Coinvariants

`PaperLib.GroupTheory.Abelianization.Coinvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/Coinvariants.lean) · 58 public theorems · 12 definitions · 653 lines

Given a multiplicative distributive action of a monoid `Q` on a group `M`, this module constructs the displacement normal subgroup `D(Q, M) ◁ M`, the coinvariant commutator subgroup `K_ab(Q, M) = D(Q, M) ⊔ [M, M] ◁ M`, and the abelianized coinvariant quotient `M^ab_Q = M ⧸ K_ab(Q, M)`. We establish its universal property with respect to `Q`-invariant homomorphisms into commutative groups, its functoriality along equivariant homomorphisms, the induced `Q`-action on `Abelianization M` together with the canonical isomorphism `(M^ab)_Q ≃* M^ab_Q`, its collapse to `Abelianization M` under a trivial action, and the identification `(N^ab)_{G ⧸ N} ≃* N ⧸ (⁅⊤, N⁆.subgroupOf N)` for the conjugation action on the abelianization of a normal subgroup `N ◁ G`.

**Main declarations**

- `MulDistribMulAction.displacementSet`, `MulDistribMulAction.displacementSubgroup`, `MulDistribMulAction.coinvariantKer`, `MulDistribMulAction.AbelianizedCoinvariants`, `MulDistribMulAction.AbelianizedCoinvariants.mk`: action displacements, coinvariant commutator subgroup, and abelianized coinvariant quotient `M^ab_Q`.
- `MulDistribMulAction.AbelianizedCoinvariants.desc`, `MulDistribMulAction.AbelianizedCoinvariants.lift`, `MulDistribMulAction.AbelianizedCoinvariants.map`, `MulDistribMulAction.AbelianizedCoinvariants.congr`, `MulDistribMulAction.AbelianizedCoinvariants.mulEquivAbelianizationOfTrivial`: universal property, functoriality, and trivial-action collapse.
- `Abelianization.instMulDistribMulAction`, `Abelianization.smul_of`, `Abelianization.coinvariantsMulEquiv`, `Abelianization.conjCoinvariantsMulEquiv`: induced `Q`-action on `Abelianization M`, canonical isomorphism `(M^ab)_Q ≃* M^ab_Q`, and conjugation coinvariant isomorphism `(N^ab)_{G ⧸ N} ≃* N ⧸ (⁅⊤, N⁆.subgroupOf N)`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Abelianization of Free Products and Higman–Neumann–Neumann Extensions

`PaperLib.GroupTheory.Abelianization.Coprod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/Coprod.lean) · 50 public theorems · 12 definitions · 905 lines

Because the abelianization functor is left adjoint to the forgetful inclusion of commutative groups into groups, it preserves binary and arbitrary indexed coproducts as well as coequalizers and HNN pushout presentations. Under standard Lean axioms, this module establishes the explicit group isomorphisms describing the abelianization of binary free products `G ∗ H`, arbitrary indexed free products `Monoid.CoprodI G`, and Higman–Neumann–Neumann extensions `HNNExtension G A B φ`, together with their commutator preimages, perfectness criteria, universal stable-letter exponent homomorphisms, identity-automorphism splittings, and Baumslag–Solitar doubling computations.

**Main definitions**

- `PaperLib.Monoid.Coprod.abelianizationMulEquiv`: canonical isomorphism `Abelianization (G ∗ H) ≃* Abelianization G × Abelianization H`.
- `PaperLib.Monoid.Coprod.mapToProdMulEquiv`: canonical isomorphism `Abelianization (G ∗ H) ≃* Abelianization (G × H)` induced by `Monoid.Coprod.toProd`.
- `PaperLib.Monoid.Coprod.abelianizationMulEquivProdOfComm`: specialization `Abelianization (G ∗ H) ≃* G × H` for commutative factors `G` and `H`.
- `PaperLib.Monoid.CoprodI.abelianizationDirectSumAddEquiv`: canonical additive isomorphism `Additive (Abelianization (Monoid.CoprodI G)) ≃+ ⨁ i, Additive (Abelianization (G i))` without `[DecidableEq ι]`.
- `PaperLib.Monoid.CoprodI.abelianizationPiMulEquiv`: finite-index product isomorphism `Abelianization (Monoid.CoprodI G) ≃* ∀ i, Abelianization (G i)`.
- `PaperLib.HNNExtension.abelianizationRelSubgroup`: the `φ`-coinvariant relation subgroup `R_φ ≤ Abelianization G` associated to a partial isomorphism `φ : A ≃* B`.
- `PaperLib.HNNExtension.exponentHom`: universal stable-letter exponent homomorphism `HNNExtension G A B φ →* Multiplicative ℤ`.
- `PaperLib.HNNExtension.abelianizationMulEquiv`: canonical HNN abelianization isomorphism `Abelianization (HNNExtension G A B φ) ≃* (Abelianization G ⧸ abelianizationRelSubgroup A B φ) × Multiplicative ℤ`.
- `PaperLib.HNNExtension.abelianizationMulEquivOfRefl`: identity-automorphism specialization `Abelianization (HNNExtension G A A (MulEquiv.refl A)) ≃* Abelianization G × Multiplicative ℤ`.
- `PaperLib.HNNExtension.sqSubgroup`, `PaperLib.HNNExtension.topEquivSqSubgroup`, `PaperLib.HNNExtension.abelianizationBaumslagSolitarTwoMulEquiv`: the doubling subgroup `2ℤ ≤ ℤ` and abelianization isomorphism `BS(1, 2)ᵃᵇ ≃* Multiplicative ℤ`.

**Main results**

- `PaperLib.Monoid.Coprod.bijective_map_toProd`, `PaperLib.Monoid.Coprod.comap_toProd_commutator`, `PaperLib.Monoid.Coprod.ker_toProd_eq_commutator`, `PaperLib.Monoid.Coprod.isPerfect_iff`: bijectivity of `Abelianization.map toProd`, commutator preimage and kernel formulas, and binary free product perfectness characterization.
- `PaperLib.Monoid.CoprodI.isPerfect_iff`: arbitrary-index free product perfectness criterion.
- `PaperLib.HNNExtension.abelianizationRelSubgroup_le_ker_iff`, `PaperLib.HNNExtension.exponentHom_surjective`, `PaperLib.HNNExtension.not_isPerfect`, `PaperLib.HNNExtension.abelianizationRelSubgroup_refl`, `PaperLib.HNNExtension.abelianizationRelSubgroup_top_sqSubgroup`: universal kernel criterion for `R_φ`, surjectivity of the stable-letter exponent homomorphism, unconditional non-perfectness and infinitude of HNN abelianizations, triviality of `R_{id}`, and full collapse of the base coinvariant quotient for `BS(1, 2)`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### $n$-Torsion Subgroups, Exponent Residuals $G^{[n]}$, and Coprime Splitting

`PaperLib.GroupTheory.Abelianization.ExponentResidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/ExponentResidual.lean) · 70 public theorems · 9 definitions · 812 lines

This module develops the $n$-torsion subgroup `Subgroup.nTorsion A n` of a commutative group, its identification with `rootsOfUnity n M` in unit groups, the $n$-exponent abelianization residual `Subgroup.exponentResidual G n` ($G^{[n]} = [G, G] \vee \langle g^n \mid g \in G \rangle$), its universal property and $n$-torsion homomorphism isomorphisms, coprime residual splitting, the prime-power order realization lemma `Nat.Prime.exists_orderOf_eq_pow_of_dvd_exponent`, and concrete witnesses on `Equiv.Perm (Fin 3)`, `Multiplicative (ZMod 12)`, `Multiplicative (ZMod 4)`, and `ℚˣ`.

**Main declarations**

- `Subgroup.nTorsion`: $n$-torsion subgroup API (`_def`, `mem_nTorsion_iff`, characteristicity, `nTorsion_dvd`, `nTorsion_inf`, `nTorsion_eq_nTorsion_gcd_exponent`, products, quotients).
- `Subgroup.exponentResidual`, `Subgroup.exponentResidual_le_iff_of_normal`, `Subgroup.exponentResidual_gcd_exponent_abelianization`, `QuotientGroup.quotientAbelianizationExponentResidualMulEquiv`: $G^{[n]}$ and its structural API.
- `QuotientGroup.exponentResidualLift`, `MonoidHom.nTorsionEquivMonoidHomNTorsion`, `MonoidHom.monoidHomNTorsionEquivQuotient`, `MonoidHom.quotientNTorsionEquivQuotient`, `MonoidHom.nTorsionEquivQuotient`, `MonoidHom.monoidHomNTorsionEquivQuotientTarget`: universal property and $n$-torsion homomorphism isomorphisms.
- `Nat.Prime.exists_orderOf_eq_pow_of_dvd_exponent`, `Subgroup.coprime_index_exponentResidual_relIndex_commutator`, `Subgroup.coprime_index_exponentResidual_relIndex_commutator_of_le`: prime-power element orders, coprimality of `[H : H^{[n]}]` and `[H^{[n]} : [H, H]]`, and witnesses.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Low-Degree Integral Group Homology, Perfect Quotients, and Hopf's Schur Multiplier

`PaperLib.GroupTheory.Abelianization.PerfectQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/PerfectQuotient.lean) · 11 public theorems · 8 definitions · 350 lines

This module develops low-degree integral group homology $H_1(G; \mathbb{Z}) \simeq^+ G^{\mathrm{ab}}$, invariance of abelianization and $H_1(-; \mathbb{Z})$ under quotients by normal subgroups inside $[G, G]$ and by normal perfect subgroups, Hopf's Schur multiplier of a universal central extension together with its Serre finiteness criterion, and the sharpness counterexample $2\mathbb{Z} \trianglelefteq \mathbb{Z}$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.Abelianization.PerfectQuotient.H1TrivialIntAddEquiv`: canonical additive equivalence `groupHomology.H1 (Rep.trivial ℤ G ℤ) ≃+ Additive (Group.Abelianization G)`.
- `PaperLib.GroupTheory.Abelianization.PerfectQuotient.plusQuotientH1AddEquiv`: quotient invariance `groupHomology.H1 (Rep.trivial ℤ (G ⧸ N) ℤ) ≃+ groupHomology.H1 (Rep.trivial ℤ G ℤ)` for a normal perfect subgroup `N ◁ G`.
- `PaperLib.GroupTheory.Abelianization.PerfectQuotient.HopfSchurMultiplier`: abelianization of the kernel of the canonical central cover projection over `E`.
- `PaperLib.GroupTheory.Abelianization.PerfectQuotient.centralCoverKerMulEquivHopf`, `PaperLib.GroupTheory.Abelianization.PerfectQuotient.universalCentralExtKerMulEquiv`, `PaperLib.GroupTheory.Abelianization.PerfectQuotient.kerUniversalCentralExtEquivHopf`, `PaperLib.GroupTheory.Abelianization.PerfectQuotient.centralExtKerMulEquiv`: kernel identifications for universal central extensions and exact central sequences.
- `PaperLib.GroupTheory.Abelianization.PerfectQuotient.evenMulSubgroup`: the subgroup of even elements in `Multiplicative ℤ` (`2ℤ ◁ ℤ`).

**Main results**

- `H1TrivialIntAddEquiv_symm_of`, `isPerfect_iff_subsingleton_H1`, `bijective_abelianization_map_mk_iff`, `plusQuotientH1AddEquiv`.
- `isUniversalCentralExtension_canonicalCover`, `subsingleton_H1_of_isUniversalCentralExtension`, `coe_centralExtKerMulEquiv`, `finite_of_centralExt_exact`.
- `mem_evenMulSubgroup_iff`, `normal_and_not_isPerfect_evenMulSubgroup`, `finite_quotient_and_infinite_base_evenMulSubgroup`, `isEmpty_evenMulSubgroup_quotient_abelianization_mulEquiv`.

**Literature-linked results**

- *theorem, close match* — Proves generator formula and perfectness criterion for H₁(-; ℤ), quotient bijectivity iff N ≤ [G, G], universality of the canonical central cover, H₁ vanishing for universal central extensions, Serre finiteness for exact central extensions, and the 2ℤ ◁ ℤ sharpness counterexample. (11 declarations; Brown 1982; Weibel 1994)

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Crossed Homomorphism Torsors, Semidirect Factors, and Profinite Splitting Bridges

`PaperLib.GroupTheory.Abelianization.ProfiniteSemidirectInterop.CrossedHomProfiniteSemidirectSplitBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/ProfiniteSemidirectInterop/CrossedHomProfiniteSemidirectSplitBridge.lean) · 45 public theorems · 9 definitions · 999 lines

This module bridges low-degree group cohomology (`CrossedHom`, `FirstCohomology`, `TauCeti.FactorSet`, `SecondCohomology`), group extensions (`GroupExtension.ofSurjective`, `GroupExtension.ofMulEquivKer`, `AbelianExtension`), and topological/profinite semidirect factors (`ContinuousMonoidHom.IsSemidirectFactor`, `Subgroup.IsSemidirectFactor`, `ProfiniteGrp.IsFreeProP`) under standard Lean axioms.

**Main definitions and results**

- **Crossed homomorphism torsor on splittings**: `twistSplitting`, `splittingDiff`, `splittings_torsor_over_crossedHom`, `crossedHomEquivSplittingOfBasepoint`, `isConj_iff_splittingDiff_mem_principal`, `firstCohomologyEquivConjClassesOfSplitting`, `firstCohomology_bijects_conjClasses_of_splitting`, and specializations to `GroupExtension.ofSurjective` and `GroupExtension.ofMulEquivKer`.
- **Semidirect factors and vanishing of `H²`**: `isSemidirectFactor_of_continuousSplitting`, `range_isSemidirectFactor_of_continuousSplitting`, `exists_normal_complement_of_continuousSplitting`, `continuousSplitting_iff_splitting_of_discrete`, `retraction_iff_splitting_of_commGroup`, `isSemidirectFactor_iff_zeroH2Class`, `subgroup_isSemidirectFactor_iff_zeroH2Class`, and `abelianExtension_retraction_iff_zeroH2Class`.
- **Projective lifting splits for free pro-`p` quotients**: `freeProP_ofSurjective_splits`, `freeProP_ofSurjective_exists_semidirectFactor`, `freeProP_extension_of_proP_kernel_splits`, `freeProP_abelianExtension_factorSet_coboundary`, `freeProP_ofSurjective_kernel_isProP_splits`, and the positive profinite witness `freeProP_padicInt_prod_splits`.
- **Explicit non-splitting witness on `ℤ/2ℤ ↪ ℤ/4ℤ ↠ ℤ/2ℤ`**: `zmodFourToZModTwo`, `zmodTwoMulEquivKer`, `zmodFourCanonicalSection`, `zmodTwoCarryFactorSet`, `zmodTwoToZModFour_nonsplit_cocycle`, `zmodTwoToZModFour_range_not_isSemidirectFactor`, and `zmodTwoToZModFour_not_isFreeProP_obstruction`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*


### Abelianization of Semidirect Products

`PaperLib.GroupTheory.Abelianization.SemidirectProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/SemidirectProduct.lean) · 84 public theorems · 18 definitions · 1,033 lines

For any group homomorphism `φ : Q →* MulAut N`, this module constructs the homomorphism-indexed coinvariant quotient `PaperLib.SemidirectProduct.Coinvariants φ`, bridges it to `MulDistribMulAction.AbelianizedCoinvariants Q N` when `φ = MulDistribMulAction.toMulAut Q N`, and establishes the canonical decompositions `(N ⋊[φ] Q)^ab ≃* Coinvariants φ × Q^ab` and `(N ⋊[φ] Q)^ab ≃* Coinvariants (abelianizationAct φ) × Q^ab` under standard Lean axioms. We also characterize membership in the commutator subgroup `commutator (N ⋊[φ] Q)` and perfectness `Group.IsPerfect (N ⋊[φ] Q)`, and compute the concrete infinite-dihedral inversion action `Multiplicative ℤ ⋊ Multiplicative (ZMod 2)`, whose coinvariant quotient has cardinality `2` and whose abelianization is the Klein four-group of cardinality `4` (contrasting with the infinite abelianization of the direct product `Multiplicative ℤ × Multiplicative (ZMod 2)`).

**Main definitions**

- `PaperLib.SemidirectProduct.displacementSet`, `PaperLib.SemidirectProduct.displacementSubgroup`, `PaperLib.SemidirectProduct.coinvariantKer`, `PaperLib.SemidirectProduct.Coinvariants`, `PaperLib.SemidirectProduct.coinvariantsMk`, `PaperLib.SemidirectProduct.coinvariantsDesc`, `PaperLib.SemidirectProduct.coinvariantsToMulAutMulEquiv`: homomorphism-indexed coinvariant API for `φ : Q →* MulAut N` and bridge to `MulDistribMulAction.AbelianizedCoinvariants`.
- `PaperLib.SemidirectProduct.toCoinvariantsProdAbelianization`, `PaperLib.SemidirectProduct.abelianizationMulEquiv`, `PaperLib.SemidirectProduct.abelianizationMulEquivOfAction`, `PaperLib.SemidirectProduct.abelianizationAct`, `PaperLib.SemidirectProduct.coinvariantsAbelianizationMulEquiv`, `PaperLib.SemidirectProduct.abelianizationMulEquivAbelianizationCoinvariants`, `PaperLib.SemidirectProduct.abelianizationMulEquivAbelianizationCoinvariantsOfAction`: abelianization decompositions for `N ⋊[φ] Q`.
- `PaperLib.SemidirectProduct.zmodTwoInvAction`, `PaperLib.SemidirectProduct.coinvariantsZmodTwoInvActionMulEquiv`, `PaperLib.SemidirectProduct.abelianizationZmodTwoInvActionMulEquiv`: inversion action of `Multiplicative (ZMod 2)` on `Multiplicative ℤ` and explicit identifications of its coinvariant quotient and abelianization.

**Main results**

- `PaperLib.SemidirectProduct.mem_commutator_iff`, `PaperLib.SemidirectProduct.inl_mul_inr_mem_commutator_iff`, `PaperLib.SemidirectProduct.inl_mem_commutator_iff`, `PaperLib.SemidirectProduct.inr_mem_commutator_iff`, `PaperLib.SemidirectProduct.isPerfect_iff`, `PaperLib.SemidirectProduct.isPerfect_toMulAut_iff`: commutator membership and perfectness criteria for `N ⋊[φ] Q`.
- `PaperLib.SemidirectProduct.natCard_coinvariants_zmodTwoInvAction`, `PaperLib.SemidirectProduct.natCard_abelianization_semidirectProduct_zmodTwoInvAction`, `PaperLib.SemidirectProduct.infinite_abelianization_prod_multiplicative_int_zmod_two`, `PaperLib.SemidirectProduct.displacementSubgroup_zmodTwoInvAction_ne_bot`, `PaperLib.SemidirectProduct.coinvariantKer_zmodTwoInvAction_ne_top`, `PaperLib.SemidirectProduct.not_isPerfect_semidirectProduct_zmodTwoInvAction`: cardinality, nontriviality, and non-perfectness results for the infinite dihedral semidirect product.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Roots of Unity, Pontryagin Duality for $G / G^{[n]}$, and Character Restriction Fibers

`PaperLib.GroupTheory.Abelianization.TorsionDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/TorsionDuality.lean) · 40 public theorems · 10 definitions · 806 lines

Building on `PaperLib.GroupTheory.Abelianization.ExponentResidual`, this module develops, under standard Lean axioms, the roots-of-unity identification for `Subgroup.nTorsion Mˣ n`, finite-abelian Pontryagin duality identifications for $G / G^{[n]}$, and the generalized Müller character restriction fiber theory:

1. **Roots-of-unity bridges**: `Subgroup.nTorsionUnitsEquivRootsOfUnity`, finiteness, cyclicity, and order divisibility in integral domains (`n ≠ 0`), `IsPrimitiveRoot.exists_iff_hasEnoughRootsOfUnity`, and the `n = 0` sharpness witness `IsPrimitiveRoot (0 : ℚ) 0 ∧ Infinite ↥(Subgroup.nTorsion ℚˣ 0)`.
2. **Pontryagin duality for $G / G^{[n]}$**: cyclic character isomorphism `(G →* C) ≃* G ⧸ Subgroup.exponentResidual G n` for finite cyclic `C` of order `n > 0`, functorial map `QuotientGroup.mapExponentResidual`, canonical evaluation double-dual isomorphism `QuotientGroup.evalNTorsionDualMulEquiv` with naturality in `G`, cyclic and domain-unit double dualities with `n = |Rˣ_{exp(G^ab)}|`.
3. **Subgroup restriction fibers and character sums**: generalized Müller restriction image isomorphism `MonoidHom.rangeDomRestrictHomNTorsionEquiv`, fiber cardinality `[G : H ⊔ G^{[n]}]` for both `nTorsion` and cyclic targets, and fiber character-sum evaluation on $H G^{[n]}$ versus $G \setminus H G^{[n]}$.

**Main definitions**

- `Subgroup.nTorsionUnitsEquivRootsOfUnity`: canonical isomorphism `(Mˣ)_n ≃* rootsOfUnity n M`.
- `QuotientGroup.mapExponentResidual`: functorial map $G / G^{[n]} \to^* H / H^{[n]}$.
- `QuotientGroup.evalNTorsionDualMulEquiv`: natural double-dual isomorphism $G / G^{[n]} \simeq^* \mathrm{Hom}(\mathrm{Hom}(G, (M^\times)_n), M^\times)$.
- `QuotientGroup.evalCyclicDualMulEquiv`: cyclic double-dual isomorphism $G / G^{[n]} \simeq^* \mathrm{Hom}(\mathrm{Hom}(G, C), M^\times)$.
- `MonoidHom.unitsEquivNTorsionExponentAbelianization`: identification $\mathrm{Hom}(G, R^\times) \simeq^* \mathrm{Hom}(G, (R^\times)_{\mathrm{exp}(G^{\mathrm{ab}})})$.
- `QuotientGroup.evalUnitsDualMulEquiv`: domain-unit double-dual isomorphism $G / G^{[n]} \simeq^* \mathrm{Hom}(\mathrm{Hom}(G, R^\times), M^\times)$ for $n = |(R^\times)_{\mathrm{exp}(G^{\mathrm{ab}})}|$.
- `MonoidHom.rangeDomRestrictHomNTorsionEquiv`: generalized Müller restriction image isomorphism $\mathrm{Im}(\mathrm{res}^G_H) \simeq^* \mathrm{Hom}(H G^{[n]} / G^{[n]}, M^\times)$.

**Main results**

- `Subgroup.instFiniteNTorsionUnits`, `Subgroup.instIsCyclicNTorsionUnits`, `Subgroup.natCard_nTorsion_units_dvd`, `IsPrimitiveRoot.exists_iff_hasEnoughRootsOfUnity`, `Subgroup.finite_nTorsion_units_of_hasEnoughRootsOfUnity`, `Subgroup.isCyclic_nTorsion_units_of_hasEnoughRootsOfUnity`, `Subgroup.natCard_nTorsion_units_of_hasEnoughRootsOfUnity`.
- `MonoidHom.nonempty_monoidHom_cyclic_mulEquiv_quotientExponentResidual`, `MonoidHom.card_monoidHom_cyclic_eq_index_exponentResidual`, `QuotientGroup.evalNTorsionDualMulEquiv_naturality`, `QuotientGroup.nonempty_quotientExponentResidual_mulEquiv_dual_cyclic`, `QuotientGroup.nonempty_quotientExponentResidual_mulEquiv_dual_units`.
- `MonoidHom.nonempty_range_domRestrictHom_nTorsion_mulEquiv_map`, `MonoidHom.nonempty_range_domRestrictHom_cyclic_mulEquiv_map`, `MonoidHom.card_ker_domRestrictHom_nTorsion`, `MonoidHom.card_fiber_domRestrictHom_nTorsion`, `MonoidHom.card_fiber_domRestrictHom_cyclic`, `MonoidHom.finsum_fiber_domRestrictHom_nTorsion_of_mem`, `MonoidHom.finsum_fiber_domRestrictHom_nTorsion_of_notMem`, `MonoidHom.sum_fiber_domRestrictHom_nTorsion_eq_ite`, `MonoidHom.sum_fiber_domRestrictHom_nTorsion_of_mul`, `MonoidHom.sum_fiber_domRestrictHom_nTorsion_eq_zero_of_notMem`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*


### Torsion-Free Abelianization

`PaperLib.GroupTheory.Abelianization.TorsionFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/TorsionFree.lean) · 41 public theorems · 15 definitions · 693 lines

This module develops the torsion-free abelianization $G^{\mathrm{ab}}_{\mathrm{tf}} := G^{\mathrm{ab}} / \mathrm{tors}(G^{\mathrm{ab}})$ of an arbitrary group `G`, its universal factoring property for homomorphisms into torsion-free commutative groups (including additive and positive-real characters), its structure theorem as a finitely generated free abelian group when `[Group.FG G]`, and the coordinate character pairing identifying real additive characters with $\mathbb{R}^k$, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Abelianization.TorsionFree`, `PaperLib.Abelianization.toTorsionFree`: the torsion-free abelianization quotient $G^{\mathrm{ab}} / \mathrm{tors}(G^{\mathrm{ab}})$ and its canonical surjective projection.
- `PaperLib.Abelianization.TorsionFree.lift`, `PaperLib.Abelianization.TorsionFree.liftEquiv`, `PaperLib.Abelianization.TorsionFree.liftAddReal`, `PaperLib.Abelianization.TorsionFree.addRealHomEquiv`, `PaperLib.Abelianization.TorsionFree.liftPosRealSub`, `PaperLib.Abelianization.TorsionFree.liftPosReal`: universal factoring maps and equivalences for homomorphisms into torsion-free commutative groups, additive real characters, and positive-real multiplicative characters.
- `PaperLib.Abelianization.torsionFreeRank`, `PaperLib.Abelianization.torsionFreeAddEquivPiInt`, `PaperLib.Abelianization.torsionFreeMulEquivPiInt`, `PaperLib.Abelianization.TorsionFree.coordAddRealHom`, `PaperLib.Abelianization.TorsionFree.coordAddRealEquiv`: torsion-free abelianization rank, integral coordinate isomorphisms for finitely generated groups, and the coordinate character pairing $(\mathrm{Fin}\ k \to \mathbb{R}) \simeq^+ (\mathrm{Additive}\ G \to^+ \mathbb{R})$.
- `PaperLib.Abelianization.torsionFreeMulEquivIntOfProdZModTwo`: explicit identification of `TorsionFree (Multiplicative ℤ × Multiplicative (ZMod 2))` with `Multiplicative ℤ`.

**Main results**

- `PaperLib.Abelianization.toTorsionFree_surjective`, `PaperLib.Abelianization.ker_toTorsionFree`, `PaperLib.Abelianization.mem_ker_toTorsionFree_iff`, `PaperLib.Abelianization.TorsionFree.hom_ext`: surjectivity, kernel characterization, and epimorphism extensionality for `toTorsionFree`.
- `PaperLib.Abelianization.TorsionFree.eq_one_of_pow_eq_one`, `PaperLib.Abelianization.TorsionFree.isTorsionFree_int_additive`, `PaperLib.Abelianization.TorsionFree.lift_toTorsionFree`, `PaperLib.Abelianization.TorsionFree.lift_comp_toTorsionFree`, `PaperLib.Abelianization.TorsionFree.lift_unique`, `PaperLib.Abelianization.TorsionFree.liftAddReal_toTorsionFree`, `PaperLib.Abelianization.TorsionFree.liftAddReal_unique`, `PaperLib.Abelianization.TorsionFree.liftPosReal_pos`, `PaperLib.Abelianization.TorsionFree.liftPosReal_toTorsionFree`, `PaperLib.Abelianization.TorsionFree.liftPosReal_unique`: torsion-freeness and universal factoring theorems.
- `PaperLib.Abelianization.fg_abelianization`, `PaperLib.Abelianization.fg_torsionFree`, `PaperLib.Abelianization.moduleFinite_additive_torsionFree`, `PaperLib.Abelianization.moduleFree_additive_torsionFree`, `PaperLib.Abelianization.torsionFreeRank_congr`, `PaperLib.Abelianization.torsionFreeRank_eq_finrank`: finite generation, $\mathbb{Z}$-freeness, isomorphism invariance, and rank identification.
- `PaperLib.Abelianization.nontrivial_torsionFree_int_prod_zmod_two`, `PaperLib.Abelianization.not_injective_toTorsionFree_int_prod_zmod_two`, `PaperLib.Abelianization.torsionFreeRank_int_prod_zmod_two`, `PaperLib.Abelianization.subsingleton_torsionFree_perm_fin_three`, `PaperLib.Abelianization.torsionFreeRank_perm_fin_three`: torsion annihilation and free-factor survival results on `Multiplicative ℤ × Multiplicative (ZMod 2)` and `Equiv.Perm (Fin 3)`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### The Abelianized Transfer (Verlagerung) and Coprime-Index Splitting

`PaperLib.GroupTheory.Abelianization.Transfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Abelianization/Transfer.lean) · 39 public theorems · 7 definitions · 757 lines

For a subgroup `H ≤ G` of finite index, applying the group-theoretic transfer construction `MonoidHom.transfer` to the canonical abelianization projection `Abelianization.of : H →* Hᵃᵇ` into the commutative group `Abelianization H` yields a homomorphism `G →* Abelianization H`, which factors uniquely through `Abelianization G` to define the classical *Verlagerung* (abelianized transfer) `Abelianization.transfer H : Abelianization G →* Abelianization H`.

**Main declarations**

- `Abelianization.transfer`, `Abelianization.transfer_def`, `Abelianization.transfer_of`, `Abelianization.transfer_comp_of`: the abelianized transfer `Gᵃᵇ →* Hᵃᵇ` for a finite-index subgroup `H ≤ G`.
- `Abelianization.map_top_subtype_comp_transfer`, `Abelianization.transfer_comp_map_top_subtype`, `Abelianization.topSubtypeMulEquiv`, `Abelianization.map_equivMapOfInjective_comp_transfer`, `Abelianization.transfer_map_of_mulEquiv`, `Abelianization.map_subgroupOfEquivOfLe_comp_transfer`: self-transfer on `⊤`, compatibility with ambient group isomorphisms `e : G ≃* G'`, and transitivity along finite-index subgroup towers `K ≤ H ≤ G`.
- `Abelianization.transfer_of_coe_eq_prod_smul`, `Abelianization.transfer_map_subtype_eq_pow_of_fixed`, `Abelianization.pow_index_mem_of_mem_center`, `Abelianization.transfer_of_mem_center`, `Abelianization.transfer_of_coe_of_mem_center`, `Abelianization.transfer_map_subtype_of_le_center`, `Abelianization.transfer_map_subtype_of_focalSubgroup_eq_commutator`, `Abelianization.transfer_comp_map_subtype_of_comm`, `Abelianization.map_subtype_comp_transfer_of_comm`: quotient-conjugation orbit-product formula for normal finite-index subgroups, central-element and focal-triviality power formulas, and both `[G : H]`-th power compositions for commutative groups.
- `Abelianization.transferRetraction`, `Abelianization.transferRetraction_comp_map_subtype`, `Abelianization.map_subtype_injective_of_bijective_pow`, `Abelianization.transfer_surjective_of_bijective_pow`, `Abelianization.inf_commutator_eq_of_bijective_pow`, `Abelianization.transferSplittingMulEquiv`, `Abelianization.transferSplittingMulEquivOfLeCenter`, `Abelianization.transferSplittingMulEquivOfCoprime`: normalized transfer retraction, injectivity of `Hᵃᵇ →* Gᵃᵇ`, commutator intersection `H ⊓ [G, G] = [H, H]`, and canonical direct-product splitting `Gᵃᵇ ≃* Hᵃᵇ × ker(V_{G, H})` when multiplication by `[G : H]` is bijective on `Hᵃᵇ`.
- `Abelianization.transfer_alternatingGroup_fin_three_eq_one`, `Abelianization.not_surjective_transfer_alternatingGroup_fin_three`, `Abelianization.bijective_transfer_stabilizer_perm_fin_three`, `Abelianization.transferStabilizerPermFinThreeMulEquiv`, `Abelianization.inf_commutator_stabilizer_perm_fin_three`: non-degenerate sharp witnesses in `Equiv.Perm (Fin 3)` contrasting `alternatingGroup (Fin 3)` (index `2`, order `3`, trivial transfer) against point stabilizers `MulAction.stabilizer (Equiv.Perm (Fin 3)) a` (index `3`, order `2`, bijective transfer isomorphism).

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*


