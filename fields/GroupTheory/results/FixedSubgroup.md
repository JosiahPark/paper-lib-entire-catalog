# Fixed Subgroup

Area `PaperLib.GroupTheory.FixedSubgroup` of DeepMind's PaperLib: 6 modules, 212 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 45 | Fixed Subgroups, Automorphisms, Iterates, Intertwiners, and Products |
| `Lang` | 58 | The Lang Map, Twisted Conjugacy, and Pointed First Nonabelian Cohomology |
| `LocalStructure` | 14 | Local Structure of Conjugate Fixed Subgroups, Trivial Quotient Actions, and Vanishing `H¹` |
| `Orbit` | 32 | Lang–Steinberg Orbit Correspondence and Quotient Descent of Twisted Conjugacy Classes |
| `Quotient` | 34 | Quotient Fixed-Point Exact Sequences and Connecting Lang Obstructions |
| `SubgroupTransfer` | 29 | Lang–Steinberg Subgroup Conjugation Transfer and Normalizer Cocycles |

### Fixed Subgroups, Automorphisms, Iterates, Intertwiners, and Products

`PaperLib.GroupTheory.FixedSubgroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FixedSubgroup/Basic.lean) · 45 public theorems · 6 definitions · 626 lines

This module develops foundational structural properties of the fixed subgroup `TauCeti.fixedSubgroup F` of a group endomorphism `F : G →* G`, extending `TauCeti.GroupTheory.FixedSubgroup` with fixed-point-free characterizations, inner and outer automorphism symmetries, Euclidean greatest-common-divisor intersection laws for iterates of injective endomorphisms, functorial restriction along intertwining homomorphisms and commuting endomorphisms, and canonical group isomorphisms on binary and indexed products.

**Main declarations**

- `TauCeti.coe_fixedSubgroup_eq_fixedPoints`: the underlying set of `fixedSubgroup F` is `Function.fixedPoints F`.
- `TauCeti.fixedSubgroup_id`: the fixed subgroup of `MonoidHom.id G` is `⊤`.
- `TauCeti.fixedSubgroup_one`: the fixed subgroup of the trivial endomorphism `1 : G →* G` is `⊥`.
- `TauCeti.fixedSubgroup_eq_bot_iff_fixedPointFree`: `fixedSubgroup F = ⊥` iff `MonoidHom.FixedPointFree F`.
- `TauCeti.subsingleton_fixedSubgroup_iff_fixedPointFree`: `Subsingleton ↥(fixedSubgroup F)` iff `MonoidHom.FixedPointFree F`.
- `MulAut.fixedSubgroup_symm`: an automorphism and its inverse have the same fixed subgroup.
- `MulAut.fixedSubgroup_conj`: the fixed subgroup of inner conjugation `MulAut.conj g` is `Subgroup.centralizer {g}`.
- `MulAut.iInf_fixedSubgroup_conj_mem`: the intersection over `g ∈ S` of fixed subgroups of `MulAut.conj g` is `Subgroup.centralizer S`.
- `MulAut.iInf_fixedSubgroup_conj`: the intersection over all `g : G` of fixed subgroups of `MulAut.conj g` is `Subgroup.center G`.
- `MulAut.fixedSubgroup_conj_end`: the fixed subgroup of the conjugate endomorphism `α ∘ F ∘ α⁻¹` is `(fixedSubgroup F).map α`.
- `MulAut.fixedSubgroupConjEndMulEquiv`: the group isomorphism between `fixedSubgroup F` and `fixedSubgroup (α ∘ F ∘ α⁻¹)` induced by restricting `α : MulAut G`.
- `TauCeti.fixedSubgroup_pow_le_of_dvd`: iterate monotonicity `fixedSubgroup (F ^ m) ≤ fixedSubgroup (F ^ n)` whenever `m ∣ n`.
- `TauCeti.fixedSubgroup_pow_inf_eq_gcd`: Euclidean GCD intersection law `fixedSubgroup (F ^ m) ⊓ fixedSubgroup (F ^ n) = fixedSubgroup (F ^ m.gcd n)` for injective `F`.
- `TauCeti.fixedSubgroup_pow_inf_eq_of_coprime`: coprime iterate intersection `fixedSubgroup (F ^ m) ⊓ fixedSubgroup (F ^ n) = fixedSubgroup F` for injective `F`.
- `MulAut.fixedSubgroup_pow_inf_eq_gcd`: Euclidean GCD intersection law for powers of `φ : MulAut G`.
- `TauCeti.bijective_of_pow_eq_one`: an endomorphism `F` satisfying `F ^ r = 1` with `0 < r` is bijective.
- `TauCeti.fixedSubgroup_pow_eq_of_pow_eq_one_of_coprime`: if `F ^ r = 1` and `k.Coprime r`, then `fixedSubgroup (F ^ k) = fixedSubgroup F` for all `k, r : ℕ`.
- `MonoidHom.fixedSubgroupMap`: functorial restriction of an intertwining homomorphism `ψ : G →* G'` to `↥(fixedSubgroup F) →* ↥(fixedSubgroup F')`, with `ker_fixedSubgroupMap` and `injective_fixedSubgroupMap_iff`.
- `MonoidHom.comap_fixedSubgroup_of_injective`: preimage identity `(fixedSubgroup F').comap ψ = fixedSubgroup F` for an injective intertwiner `ψ`.
- `MonoidHom.restrictFixedSubgroup`: endomorphism restriction `↥(fixedSubgroup F) →* ↥(fixedSubgroup F)` of an endomorphism `E` commuting with `F`, with `map_subtype_fixedSubgroup_restrictFixedSubgroup`.
- `MulAut.restrictFixedSubgroup`: automorphism restriction `MulAut ↥(fixedSubgroup F)` of an automorphism `α` commuting with `F`.
- `MonoidHom.fixedSubgroup_prodMap` and `MonoidHom.fixedSubgroupProdMapMulEquiv`: product subgroup identity and canonical isomorphism for `F₁.prodMap F₂`.
- `MonoidHom.mem_fixedSubgroup_piMap_iff`, `MonoidHom.fixedSubgroup_piMap`, and `MonoidHom.fixedSubgroupPiMapMulEquiv`: coordinatewise membership, indexed product subgroup identity, and canonical isomorphism for `MonoidHom.piMap F`.
- `TauCeti.fixedSubgroup_inv_multiplicative_int_witness` and `TauCeti.fixedSubgroup_conj_perm_fin_three_witness`: nontrivial fixed-point-free and proper intermediate fixed-subgroup witnesses.

**Literature-linked results**

- *theorem, close match* — Centralizer and conjugate-endomorphism identities and Euclidean GCD iterate-intersection laws for fixed subgroups. (7 declarations; Steinberg 1968)

**Sources**: [Digne & Michel 2020](https://doi.org/10.1017/9781108673655), *Representations of Finite Groups of Lie Type*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*


### The Lang Map, Twisted Conjugacy, and Pointed First Nonabelian Cohomology

`PaperLib.GroupTheory.FixedSubgroup.Lang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FixedSubgroup/Lang.lean) · 58 public theorems · 11 definitions · 595 lines

For a group endomorphism `F : G →* G`, Mathlib defines the Lang (or `F`-commutator) map `MonoidHom.commutatorMap F : G → G` by `g ↦ g / F g`, and `TauCeti.GroupTheory.FixedSubgroup.Lang` proves the commutative iterate-telescoping surjectivity and invariant-subgroup lifting lemmas. This module develops the general nonabelian cocycle, coset-fiber, twisted-conjugation, Steinberg inner-twist, and pointed first cohomology (`H¹(F, G)`) theory of `MonoidHom.commutatorMap F` over arbitrary groups:

1. **Cocycle identities, commutative Lang homomorphism, and left-coset fibers**: identity and multiplicative cocycle rules for `MonoidHom.commutatorMap F`, unit-fiber identification with `TauCeti.fixedSubgroup F`, the bundled endomorphism `MonoidHom.commLangHom F : T →* T` on commutative groups, left-coset fiber characterization `commutatorMap F x = commutatorMap F y ↔ x⁻¹ * y ∈ fixedSubgroup F`, sharp injectivity (and finite-group bijectivity) characterizations via `fixedSubgroup F = ⊥` and `MonoidHom.FixedPointFree F`, the injective descent `MonoidHom.langQuotientLift F : G ⧸ fixedSubgroup F → G`, canonical bijections with `Set.range (commutatorMap F)` and (when surjective) `G`, and the finite-group cardinality formula `Nat.card G = Nat.card ↥(fixedSubgroup F) * Nat.card ↥(Set.range (commutatorMap F))`.
2. **Twisted conjugation, stabilizers, and Steinberg inner-twist isomorphism**: the twisted conjugation action `MonoidHom.twistedConj F g x = g * x * (F g)⁻¹`, equivariance along intertwining homomorphisms, identification of the twisted stabilizer of `a : G` with `TauCeti.fixedSubgroup ((MulAut.conj a).toMonoidHom.comp F)`, and Steinberg's inner-conjugation isomorphism `MonoidHom.fixedSubgroupConjCommutatorMapMulEquiv F c` between `fixedSubgroup (((MulAut.conj (commutatorMap F c)).toMonoidHom).comp F)` and `fixedSubgroup F`.
3. **Twisted conjugacy classes (`H¹(F, G)`)**: the equivalence relation `MonoidHom.IsTwistedConj F`, setoid `MonoidHom.twistedConjSetoid F`, pointed quotient `MonoidHom.TwistedConjClasses F` with basepoint `1`, functorial pushforward `MonoidHom.TwistedConjClasses.map`, vanishing criterion `Subsingleton (TwistedConjClasses F) ↔ Function.Surjective (commutatorMap F)`, and nontrivial group witnesses for both vanishing and non-vanishing `TwistedConjClasses`.

**Main declarations**

- `MonoidHom.commutatorMap_one`, `MonoidHom.commutatorMap_mul`, `MonoidHom.commutatorMap_eq_one_iff`, `MonoidHom.commutatorMap_eq_iff`
- `MonoidHom.commLangHom`, `MonoidHom.ker_commLangHom`, `MonoidHom.coe_range_commLangHom`
- `MonoidHom.injective_commutatorMap_iff`, `MonoidHom.injective_commutatorMap_iff_fixedPointFree`, `MonoidHom.bijective_commutatorMap_iff`, `MonoidHom.bijective_commutatorMap_iff_fixedPointFree`
- `MonoidHom.langQuotientLift`, `MonoidHom.injective_langQuotientLift`, `MonoidHom.range_langQuotientLift`, `MonoidHom.quotientFixedSubgroupEquivRangeCommutatorMap`, `MonoidHom.quotientFixedSubgroupEquivOfSurjectiveCommutatorMap`, `MonoidHom.natCard_eq_natCard_fixedSubgroup_mul_range_commutatorMap`
- `MonoidHom.twistedConj`, `MonoidHom.map_twistedConj`, `MonoidHom.twistedConj_eq_self_iff`, `MonoidHom.conj_inv_comp_conj_commutatorMap_comp`, `MonoidHom.fixedSubgroupConjCommutatorMapMulEquiv`
- `MonoidHom.IsTwistedConj`, `MonoidHom.twistedConjSetoid`, `MonoidHom.TwistedConjClasses`, `MonoidHom.TwistedConjClasses.mk`, `MonoidHom.TwistedConjClasses.map`, `MonoidHom.TwistedConjClasses.subsingleton_iff_surjective_commutatorMap`
- `MonoidHom.TwistedConjClasses.subsingleton_multiplicative_zmod_three_witness`, `MonoidHom.TwistedConjClasses.nontrivial_multiplicative_int_id_witness`

**Literature-linked results**

- *theorem, close match* — Multiplicative cocycle rule, left-coset fiber characterization modulo G^F, and finite-group cardinality identity for the Lang map. (4 declarations; Lang 1956)
- *theorem, exact match* — Steinberg inner-twist intertwining identity and equivalence between surjectivity of the Lang map and triviality of F-twisted conjugacy. (3 declarations; Steinberg 1968)

**Sources**: [Digne & Michel 2020](https://doi.org/10.1017/9781108673655), *Representations of Finite Groups of Lie Type*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Lang 1956](https://doi.org/10.2307/2372673), *Algebraic Groups Over Finite Fields*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*


### Local Structure of Conjugate Fixed Subgroups, Trivial Quotient Actions, and Vanishing `H¹`

`PaperLib.GroupTheory.FixedSubgroup.LocalStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FixedSubgroup/LocalStructure.lean) · 14 public theorems · 13 definitions · 921 lines

Building on `PaperLib.GroupTheory.FixedSubgroup.SubgroupTransfer`, this module establishes the local normalizer and centralizer structure of `G`-conjugates of a subgroup `A ≤ TauCeti.fixedSubgroup F` relative to an `F`-invariant normal subgroup `C₀ ◁ N_G(A)` contained in `C_G(A)`:

1. **Conjugation transport of normalizers, centralizers, and normal subgroups**: canonical conjugation isomorphisms `Subgroup.normalizerConjMulEquiv` and `Subgroup.centralizerConjMulEquiv`, together with transported normal subgroups `Subgroup.conjNormalSubgroup`, `Subgroup.normalSubgroupInCentralizer`, and `Subgroup.conjNormalSubgroupInCentralizer`.
2. **Twisted fixed-subgroup isomorphisms**: for `g : G` with `wdot = g⁻¹ * F g ∈ N_G(A)`, conjugation by `g⁻¹` gives `C₀_w ⊓ fixedSubgroup F ≃* C₀^(wdot F)`, independent up to isomorphism of the coset lift `wdot` in `wdot * C₀` (under surjective twisted Lang map on `C₀`), and isomorphic to `C₀^F` whenever `wdot` induces an inner automorphism of `C₀`.
3. **Normalizer and centralizer quotient transfers**: under surjective `wdot`-twisted Lang map on `C₀`, canonical group isomorphisms `N_G(A_w)^F ⧸ (C₀_w)^F ≃* (N_G(A) ⧸ C₀)^(w F)` and `C_G(A_w)^F ⧸ (C₀_w)^F ≃* (C_G(A) ⧸ C₀)^(w F)` via `QuotientGroup.quotientFixedSubgroupMulEquivOfSurjectiveCommutatorMap`.
4. **Trivial quotient action and vanishing `H¹(N_G(A), C_G(A))`**: simplification to ordinary conjugacy classes and centralizers when `F` acts as the identity on `N_G(A) ⧸ C₀`, and existence of a `G`-conjugate `B ≤ fixedSubgroup F` with `N_G(B) ≤ fixedSubgroup F` and preserved normalizer and centralizer quotients when `Subsingleton (NonabelianH1 ↥(normalizer (A : Set G)) ↥(centralizer (A : Set G)))`.

**Main declarations**

- `Subgroup.map_end_map_conj_eq_self_of_inv_mul_mem_normalizer`
- `Subgroup.normalizerConjMulEquiv`, `Subgroup.centralizerConjMulEquiv`, `Subgroup.conjNormalSubgroup`, `Subgroup.normalSubgroupInCentralizer`, `Subgroup.conjNormalSubgroupInCentralizer`
- `Subgroup.conjSubgroupFixedSubgroupMulEquiv`, `Subgroup.fixedSubgroupTwistedLiftMulEquiv`, `Subgroup.conjSubgroupFixedSubgroupMulEquivOfInner`
- `Subgroup.normalizerFixedSubgroupQuotientMulEquiv`, `Subgroup.centralizerFixedSubgroupQuotientMulEquiv`
- `Subgroup.fixedConjOrbitQuotientEquivCentralizerConjClasses`, `Subgroup.normalizerFixedSubgroupQuotientMulEquivCentralizer`, `Subgroup.centralizerFixedSubgroupQuotientMulEquivCentralizer`
- `Subgroup.exists_conj_normalizer_le_fixedSubgroup_of_subsingleton_H1`, `Subgroup.exists_conj_quotient_iso_of_subsingleton_H1`
- `Subgroup.exists_conj_quotient_iso_zmod_three_witness`

**Literature-linked results**

- *theorem, close match* — F-stability of conjugates via normalizer Lang defects and existence of normalizer-fixed conjugates under vanishing H^1(N_G(A), C_G(A)). (3 declarations; Steinberg 1968)

**Sources**: [Digne & Michel 2020](https://doi.org/10.1017/9781108673655), *Representations of Finite Groups of Lie Type*; [Carter 1993](https://openalex.org/W1602350096), *Finite Groups of Lie Type: Conjugacy Classes and Complex Characters*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*


### Lang–Steinberg Orbit Correspondence and Quotient Descent of Twisted Conjugacy Classes

`PaperLib.GroupTheory.FixedSubgroup.Orbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FixedSubgroup/Orbit.lean) · 32 public theorems · 5 definitions · 791 lines

For a group endomorphism `F : G →* G` whose Lang map `MonoidHom.commutatorMap F` is surjective, the right-Lang map `g ↦ g⁻¹ * F g` is likewise surjective. This yields the pure group-theoretic core of the Lang–Steinberg theorem for transitive `G`-actions equipped with an `F`-compatible self-map `F_M : M → M` (`∀ g m, F_M (g • m) = F g • F_M m`):

1. **Right-Lang map and untwisted conjugacy**: equivalence between surjectivity of `g ↦ g⁻¹ * F g` and surjectivity of `MonoidHom.commutatorMap F`, the right-multiplication twisted-conjugacy cocycle rule `(g * h)⁻¹ * F (g * h) = twistedConj F h⁻¹ (g⁻¹ * F g)`, identification of `MonoidHom.TwistedConjClasses (MonoidHom.id G)` with ordinary conjugacy classes `ConjClasses G`, and an explicit witness on `Equiv.Perm (Fin 3)` separating `{ u⁻¹ * w * F u }` from the reversed convention `{ F u * w * u⁻¹ }`.
2. **Quotient descent of twisted conjugacy classes**: for an `F`-invariant normal subgroup `N ◁ G`, the canonical pushforward from `MonoidHom.TwistedConjClasses F` to `MonoidHom.TwistedConjClasses (QuotientGroup.descendEnd N F hN)` is bijective whenever every inner-twisted restriction `N.restrictEnd ((MulAut.conj w).toMonoidHom.comp F) _` has surjective Lang map.
3. **Lang–Steinberg fixed-point existence and orbit bijection**: construction of the `fixedSubgroup F`-invariant subaction `MulAction.fixedPointsSubMulAction F F_M hF_M`, existence of an `F_M`-fixed point on any nonempty pretransitive `G`-set under surjective `commutatorMap F`, canonical bijection `MulAction.orbitQuotientEquivTwistedConjClasses` between `G^F`-orbits on `M^F` and `MonoidHom.TwistedConjClasses ((stabilizer G m₀).restrictEnd F _)`, and its quotient descent `MulAction.orbitQuotientEquivDescendEndTwistedConjClasses` along a normal subgroup `H₀ ◁ stabilizer G m₀`.

**Main declarations**

- `MonoidHom.commutatorMap_inv`, `MonoidHom.surjective_inv_mul_iff_surjective_commutatorMap`, `MonoidHom.inv_mul_mul_right`, `MonoidHom.inv_mul_mul_left_of_mem_fixedSubgroup`
- `MonoidHom.twistedConj_id`, `MonoidHom.isTwistedConj_id_iff_isConj`, `MonoidHom.TwistedConjClasses.equivConjClasses`
- `QuotientGroup.mem_normal_conj_comp`, `QuotientGroup.descendEnd_conj_comp`, `QuotientGroup.bijective_twistedConjClasses_map_mk'`, `QuotientGroup.twistedConjClassesEquivDescendEnd`
- `MulAction.fixedPointsSubMulAction`, `MulAction.exists_fixed_of_surjective_commutatorMap`, `MulAction.nonempty_fixedPointsSubMulAction_of_surjective_commutatorMap`, `MulAction.mem_stabilizer_map_of_fixed`, `MulAction.smul_mem_fixedPointsSubMulAction_iff`, `MulAction.orbitQuotientEquivTwistedConjClasses`, `MulAction.orbitQuotientEquivDescendEndTwistedConjClasses`
- `MonoidHom.reversed_twistedConj_ne_twistedConj_perm_fin_three_witness`, `MulAction.orbitQuotientEquivTwistedConjClasses_zmod_nine_witness`, `MulAction.not_exists_fixed_without_surjective_commutatorMap_witness`

**Literature-linked results**

- *theorem, exact match* — Lang-Steinberg fixed-point existence on transitive G-sets and bijective quotient descent of twisted conjugacy classes. (4 declarations; Steinberg 1968)

**Sources**: [Digne & Michel 2020](https://doi.org/10.1017/9781108673655), *Representations of Finite Groups of Lie Type*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*


### Quotient Fixed-Point Exact Sequences and Connecting Lang Obstructions

`PaperLib.GroupTheory.FixedSubgroup.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FixedSubgroup/Quotient.lean) · 34 public theorems · 8 definitions · 613 lines

For a group endomorphism `F : G →* G` preserving a subgroup `S ≤ G`, `F` restricts to an endomorphism `Subgroup.restrictEnd S F hS : S →* S` whose fixed subgroup embeds isomorphically onto `S ⊓ TauCeti.fixedSubgroup F`. When `N ◁ G` is an `F`-invariant normal subgroup, `F` descends to a quotient endomorphism `QuotientGroup.descendEnd N F hN : G ⧸ N →* G ⧸ N`. Taking `F`-fixed points is left exact, and the obstruction to lifting a fixed coset in `(G ⧸ N)^F̄` back to `G^F` is measured canonically by a connecting Lang defect map into the pointed first nonabelian cohomology set `MonoidHom.TwistedConjClasses (N.restrictEnd F hN)`.

**Main declarations**

- `Subgroup.restrictEnd`, `Subgroup.map_subtype_fixedSubgroup_restrictEnd`, `Subgroup.fixedSubgroupRestrictEndMulEquiv`: restriction of an endomorphism to an invariant subgroup and isomorphism of its fixed subgroup with `S ⊓ fixedSubgroup F`.
- `MonoidHom.mem_ker_of_intertwining`, `MonoidHom.kerFixedSubgroupMapMulEquiv`: `F`-invariance of the kernel of an intertwining homomorphism `ψ` and canonical group isomorphism `↥((ψ.fixedSubgroupMap hψ).ker) ≃* ↥(fixedSubgroup (ψ.ker.restrictEnd F _))`.
- `QuotientGroup.descendEnd`, `QuotientGroup.fixedSubgroupMk`, `QuotientGroup.ker_fixedSubgroupMk`: induced quotient endomorphism `G ⧸ N →* G ⧸ N` and induced fixed-subgroup projection `↥(fixedSubgroup F) →* ↥(fixedSubgroup (QuotientGroup.descendEnd N F hN))`.
- `QuotientGroup.mk_mem_fixedSubgroup_descendEnd_iff`, `QuotientGroup.mk_mem_fixedSubgroup_descendEnd_iff_inv_mul_mem`, `MonoidHom.commutatorMap_mul_left_eq_twistedConj`: Lang-defect characterizations of fixed cosets and left-multiplication twisted-conjugation rule.
- `QuotientGroup.connectingLangClass`, `QuotientGroup.connectingLangClass_mk`, `QuotientGroup.connectingLangClass_one`, `QuotientGroup.mem_range_fixedSubgroupMk_iff`: connecting Lang defect map into `MonoidHom.TwistedConjClasses (N.restrictEnd F hN)` and exactness at `↥(fixedSubgroup (QuotientGroup.descendEnd N F hN))`.
- `QuotientGroup.surjective_fixedSubgroupMk_of_subsingleton_twistedConjClasses`, `QuotientGroup.surjective_fixedSubgroupMk_of_surjective_commutatorMap`, `QuotientGroup.quotientFixedSubgroupMulEquivOfSurjectiveCommutatorMap`, `QuotientGroup.natCard_fixedSubgroup_eq_mul_of_surjective_commutatorMap`: surjectivity, First Isomorphism Theorem equivalence, and order product formula under a surjective restricted Lang map (complementing `MonoidHom.exists_fixed_lift_of_surjective_commutatorMap` and `MonoidHom.fixedSubgroupCongrOfFiniteKer` in `TauCeti`).
- `QuotientGroup.surjective_fixedSubgroupMk_multiplicative_zmod_nine_witness`, `QuotientGroup.obstructed_fixedSubgroupMk_multiplicative_zmod_four_witness`: nontrivial group witnesses for both surjective and obstructed quotient fixed-point descent.

**Literature-linked results**

- *theorem, exact match* — Exactness of G^F -> (G/N)^F -> H^1(F, N) and surjectivity together with |G^F| = |N^F| |(G/N)^F| when the Lang map on N is surjective. (4 declarations; Digne & Michel 2020)

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Digne & Michel 2020](https://doi.org/10.1017/9781108673655), *Representations of Finite Groups of Lie Type*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*


### Lang–Steinberg Subgroup Conjugation Transfer and Normalizer Cocycles

`PaperLib.GroupTheory.FixedSubgroup.SubgroupTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FixedSubgroup/SubgroupTransfer.lean) · 29 public theorems · 5 definitions · 936 lines

For a group `G`, an endomorphism `F : G →* G`, a subgroup `A ≤ G`, and an `F`-invariant normal subgroup `C₀ ◁ N_G(A)` contained in `C_G(A)`, this module establishes the subgroup conjugation correspondence and normalizer–centralizer cocycle laws:

1. **Conjugation equivariance and `F`-invariance**: conjugation formulas for `Subgroup.normalizer`, `Subgroup.centralizer`, and `Subgroup.map F`; `F`-invariance of `N_G(A)` and `C_G(A)` whenever `A.map F = A`; and the transitive conjugation `G`-set `Subgroup.ConjOrbit A` with stabilizer `N_G(A)`.
2. **Normalizer–centralizer `1`-cocycle**: for `A ≤ TauCeti.fixedSubgroup F`, the right-Lang map `n ↦ n⁻¹ * F n` maps `N_G(A)` into `C_G(A)` with cocycle law `ϕ(n₁ * n₂) = (n₂⁻¹ * ϕ(n₁) * n₂) * ϕ(n₂)`, while `n ↦ F n * n⁻¹` defines a canonical `MulDistribMulAction.NonabelianOneCocycle ↥(normalizer (A : Set G)) ↥(centralizer (A : Set G))` under the left conjugation action of `N_G(A)` on `C_G(A)`, and `F` induces the identity on `N_G(A) ⧸ C_G(A)`.
3. **Existence of `F`-stable and `G^F`-contained conjugates**: existence of an `F`-stable `G`-conjugate whenever `A.map F` is `G`-conjugate to `A` and `MonoidHom.commutatorMap F` is surjective; criterion for a `G`-conjugate to lie inside `fixedSubgroup F` via `N_G(B)`-conjugacy and via surjectivity of `Subgroup.normalizerMonoidHom` (or finite `Nat.card` equality with `MulAut ↥A`).
4. **`G^F`-conjugacy class correspondence**: canonical bijection between `G^F`-conjugacy classes of subgroups of `G^F` that are `G`-conjugate to `A`, and the `F`-twisted conjugacy classes in `N_G(A) ⧸ C₀` represented by elements of `C_G(A) ⧸ C₀`.

**Main declarations**

- `Subgroup.mem_map_conj_iff`, `Subgroup.map_conj_eq_self_iff`, `Subgroup.map_end_map_conj`, `Subgroup.normalizer_map_conj`, `Subgroup.centralizer_map_conj`, `Subgroup.map_eq_self_of_le_fixedSubgroup`, `Subgroup.mem_normalizer_map_of_map_eq`, `Subgroup.mem_centralizer_map_of_map_eq`
- `Subgroup.ConjOrbit`, `Subgroup.ConjOrbit.self`, `Subgroup.ConjOrbit.stabilizer_self`, `Subgroup.FixedConjOrbit`
- `Subgroup.instMulDistribMulActionNormalizerCentralizer`, `Subgroup.inv_mul_map_mem_centralizer_of_le_fixedSubgroup`, `Subgroup.map_mul_inv_mem_centralizer_of_le_fixedSubgroup`, `Subgroup.inv_mul_map_cocycle_rule`, `Subgroup.normalizerCentralizerCocycle`, `Subgroup.descendEnd_normalizer_quotient_centralizer_eq_id`
- `Subgroup.exists_conj_map_eq_self_of_isConj_map`, `Subgroup.map_conj_le_fixedSubgroup_iff`, `Subgroup.exists_conj_le_fixedSubgroup_iff`, `Subgroup.exists_conj_le_fixedSubgroup_iff_of_surjective_normalizerMonoidHom`, `Subgroup.exists_conj_le_fixedSubgroup_iff_of_natCard_quotient_eq_natCard_mulAut`, `Subgroup.fixedConjOrbitQuotientEquivCentralizerTwistedClasses`
- `Subgroup.normalizerCentralizerCocycle_perm_fin_three_witness`, `Subgroup.not_exists_conj_le_fixedSubgroup_zmod_three_witness`

**Literature-linked results**

- *theorem, close match* — Existence of F-stable G-conjugates and normalizer-centralizer cocycle criteria for conjugates contained in G^F. (5 declarations; Steinberg 1968)

**Sources**: [Digne & Michel 2020](https://doi.org/10.1017/9781108673655), *Representations of Finite Groups of Lie Type*; [Carter 1993](https://openalex.org/W1602350096), *Finite Groups of Lie Type: Conjugacy Classes and Complex Characters*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*


