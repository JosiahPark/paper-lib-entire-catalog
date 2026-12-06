# Nary Hyperstructure

Area `PaperLib.Algebra.NaryHyperstructure` of DeepMind's PaperLib: 10 modules, 645 public theorems, 106 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 96 | Morphisms, Bijection Transport, and `(m, n)`-Hypermodules |
| `Defs` | 87 | `(m, n)`-ary Hyperoperations, Canonical `m`-ary Hypergroups, and Krasner `(m, n)`-Hyperrings |
| `Examples` | 98 | Concrete Multivalued Commutative Krasner `(m, n)`-Hyperring Models |
| `Expansion` | 104 | Hyperideal Expansions, Colon Hyperideals, Morphism Push-Pull, and `J`-Hyperideals |
| `Hyperideal` | 66 | Hyperideals, Finite-Set Products, Subhypergroup Equivalence, and Lattice Structure |
| `Instances` | 14 | Instances and Binary Bridges for Krasner `(m, n)`-Hyperrings |
| `Localization` | 50 | Localization of Commutative Krasner (m, n)-Hyperrings |
| `MaximalPrime` | 38 | Maximal and Prime Hyperideals, Jacobson Radical, Local Hyperrings, and Discrete Spectrum |
| `Quotient` | 51 | Quotient Krasner `(m, n)`-Hyperrings, Correspondence, and Quotient Expansions |
| `RadicalPrimary` | 41 | Radical, `n`-ary Primary, `N`-Hyperideals, and `δ`-Primary Hyperideals |

### Morphisms, Bijection Transport, and `(m, n)`-Hypermodules

`PaperLib.Algebra.NaryHyperstructure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/Basic.lean) · 96 public theorems · 21 definitions · 1,391 lines

Building on the `(m, n)`-ary hyperoperations and commutative Krasner `(m, n)`-hyperrings in `PaperLib.Algebra.NaryHyperstructure.Defs`, this module develops bundled morphisms, isomorphisms, bijection transport, and `(m, n)`-hypermodules:

1. **Unital good homomorphisms (`NaryHyper.KrasnerMnHom`)**: bundled maps preserving `0`, `1`, `haddN` (as exact image equality), and `nmul`, with `FunLike`, `@[ext]`, identity, composition, setwise compatibility (`image_haddNSet`, `image_nmulSet`), automatic negation preservation (`map_neg`), preservation of `nmulBin`, `nmulPow`, and `iterNmul`, and the kernel injectivity criterion (`injective_iff_ker_eq_zero`).
2. **Isomorphisms and bijection transport (`NaryHyper.KrasnerMnEquiv`, `Equiv.commKrasnerMnHyperring`)**: bundled equivalences extending `G₁ ≃ G₂` with `EquivLike`, `refl`, `symm`, `trans`, derived-operation preservation, pushforward of `NaryHyper.CommKrasnerMnHyperring` along any bijection `e : G ≃ G'`, and the induced isomorphism `Equiv.krasnerMnEquiv`.
3. **`(m, n)`-hypermodules (`NaryHyper.NaryHypermodule`)**: canonical `m`-ary hypergroups `M` equipped with a nonempty, doubly distributive, `nmul`-associative, zero-absorbing external `(n - 1)`-ary hyperaction `smulN : (Fin (n - 1) → G) → M → Set M`, setwise hyperactions `smulSetN` and `smulBinSet`, derived binary hyperaction `smulBin` with mixed associativity (`smulBin_nmulBin_assoc`) and iteration/nilpotency collapse (`smulBinSet_nmulBin_iterate`, `eq_zero_of_univ_eq_smulBinSet_of_iterNmul_eq_zero`), unitality (`NaryHypermodule.IsUnital`), and the regular hypermodule `NaryHypermodule.self`.

**Main declarations**

- `NaryHyper.KrasnerMnHom`, `NaryHyper.KrasnerMnHom.id`, `NaryHyper.KrasnerMnHom.comp`, `NaryHyper.KrasnerMnHom.map_neg`, `NaryHyper.KrasnerMnHom.image_haddNSet`, `NaryHyper.KrasnerMnHom.map_nmulBin`, `NaryHyper.KrasnerMnHom.map_nmulPow`, `NaryHyper.KrasnerMnHom.map_iterNmul`, `NaryHyper.KrasnerMnHom.image_nmulBinSet`, `NaryHyper.KrasnerMnHom.image_nmulBinSetPow`, `NaryHyper.KrasnerMnHom.injective_iff_ker_eq_zero`, `NaryHyper.KrasnerMnHom.surjective_exists`, `NaryHyper.KrasnerMnHom.mem_haddN_map_iff`
- `NaryHyper.KrasnerMnEquiv`, `NaryHyper.KrasnerMnEquiv.toKrasnerMnHom`, `NaryHyper.KrasnerMnEquiv.refl`, `NaryHyper.KrasnerMnEquiv.symm`, `NaryHyper.KrasnerMnEquiv.trans`
- `Equiv.naryHyperAdd`, `Equiv.canonicalNaryHypergroup`, `Equiv.naryMul`, `Equiv.narySemigroup`, `Equiv.commKrasnerMnHyperring`, `Equiv.krasnerMnEquiv`
- `NaryHyper.CommKrasnerMnHyperring.nmulBinSet`, `NaryHyper.CommKrasnerMnHyperring.nmulBinSetPow`
- `NaryHyper.NaryHypermodule`, `NaryHyper.NaryHypermodule.smulSetN`, `NaryHyper.NaryHypermodule.smulBin`, `NaryHyper.NaryHypermodule.smulBinSet`, `NaryHyper.NaryHypermodule.smulBin_nmulBin_assoc`, `NaryHyper.NaryHypermodule.smulBinSet_assoc`, `NaryHyper.NaryHypermodule.smulBin_zero_left`, `NaryHyper.NaryHypermodule.smulBinSet_zero_left`, `NaryHyper.NaryHypermodule.smulBinSet_nmulBin_iterate`, `NaryHyper.NaryHypermodule.eq_zero_of_univ_eq_smulBinSet_of_iterNmul_eq_zero`, `NaryHyper.NaryHypermodule.IsUnital`, `NaryHyper.NaryHypermodule.smulN_perm`, `NaryHyper.NaryHypermodule.self`, `NaryHyper.NaryHypermodule.self_smulBin_eq`

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Mirvakili & Davvaz 2009](https://doi.org/10.1016/j.ejc.2009.07.006), *Relations on Krasner (m,n)-hyperrings*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Ameri & Norouzi 2012](https://doi.org/10.1016/j.ejc.2012.08.002), *Prime and primary hyperideals in Krasner (m, n)-hyperrings*


### `(m, n)`-ary Hyperoperations, Canonical `m`-ary Hypergroups, and Krasner `(m, n)`-Hyperrings

`PaperLib.Algebra.NaryHyperstructure.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/Defs.lean) · 87 public theorems · 22 definitions · 1,410 lines

Flags: 3 formalization caveats

This module develops foundational algebraic infrastructure for `(m, n)`-ary hyperstructures:

1. **Tuple and setwise lifting helpers (`NaryHyper`)**: padded tuples `singlePad` and `pairPad`, associativity slices `innerSlice` and `outerSlice`, reversibility vector `revVec`, and setwise liftings `setEvalN` and `mulSetN` with `@[simp, grind =]` / `@[simp]` evaluation APIs.
2. **Canonical `m`-ary hypergroups (`NaryHyperAdd`, `haddNSet`, `CanonicalNaryHypergroup`)**: `m`-ary hyperaddition (`2 ≤ m`) with scalar identity `0`, unique inverses, and reversibility, deriving full permutation invariance (`haddN_perm`), all-slot scalar neutrality (`haddN_zero_at`), involutive negation (`instInvolutiveNeg`, `neg_neg`), pair-pad inverse uniqueness (`zero_mem_haddN_pairPad_iff`), reproduction (`haddN_reprod`), setwise associativity and permutation invariance (`haddNSet_assoc`, `haddNSet_perm`), and negation distributivity (`image_neg_haddN`).
3. **`n`-ary multiplication (`NaryMul`, `nmulSet`, `NarySemigroup`, `CommNarySemigroup`, `NaryMonoidWithZero`)**: associative and commutative `n`-ary multiplication with identity `1` and absorbing `0`.
4. **Commutative Krasner `(m, n)`-hyperrings (`CommKrasnerMnHyperring`)**: all-slot distributivity (`nmul_haddN_at`), sign absorption (`nmul_neg_at`), induced binary multiplication `nmulBin` with `CommMonoidWithZero`-style and distributive calculus, `List.ofFn`-fold decomposition (`nmul_eq_list_foldr`), iterated products `iterNmul`, and `n`-ary powers `nmulPow`.

**Main declarations**

- `NaryHyper.singlePad`, `NaryHyper.pairPad`, `NaryHyper.innerSlice`, `NaryHyper.outerSlice`, `NaryHyper.revVec`, `NaryHyper.setEvalN`, `NaryHyper.mulSetN`
- `NaryHyper.NaryHyperAdd`, `NaryHyper.haddNSet`, `NaryHyper.CanonicalNaryHypergroup`, `NaryHyper.CanonicalNaryHypergroup.haddN_perm`, `NaryHyper.CanonicalNaryHypergroup.haddN_zero_at`, `NaryHyper.CanonicalNaryHypergroup.instInvolutiveNeg`, `NaryHyper.CanonicalNaryHypergroup.neg_neg`, `NaryHyper.CanonicalNaryHypergroup.zero_mem_haddN_pairPad_iff`, `NaryHyper.CanonicalNaryHypergroup.haddN_reprod`, `NaryHyper.CanonicalNaryHypergroup.haddNSet_assoc`, `NaryHyper.CanonicalNaryHypergroup.haddNSet_perm`, `NaryHyper.CanonicalNaryHypergroup.image_neg_haddN`
- `NaryHyper.NaryMul`, `NaryHyper.nmulSet`, `NaryHyper.NarySemigroup`, `NaryHyper.CommNarySemigroup`, `NaryHyper.NaryMonoidWithZero`
- `NaryHyper.CommKrasnerMnHyperring`, `NaryHyper.CommKrasnerMnHyperring.nmul_haddN_at`, `NaryHyper.CommKrasnerMnHyperring.nmul_neg_at`, `NaryHyper.CommKrasnerMnHyperring.nmulBin`, `NaryHyper.CommKrasnerMnHyperring.nmul_eq_list_foldr`, `NaryHyper.CommKrasnerMnHyperring.iterNmul`, `NaryHyper.CommKrasnerMnHyperring.nmulPow`

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Mirvakili & Davvaz 2009](https://doi.org/10.1016/j.ejc.2009.07.006), *Relations on Krasner (m,n)-hyperrings*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*


### Concrete Multivalued Commutative Krasner `(m, n)`-Hyperring Models

`PaperLib.Algebra.NaryHyperstructure.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/Examples.lean) · 98 public theorems · 6 definitions · 1,468 lines

This module constructs and verifies two genuine multivalued families of commutative Krasner `(m, n)`-hyperrings on real intervals:

1. **Upper-ray models `NaryHyper.IciOrZero α`** (`[α, ∞) ∪ {0}` for `1 ≤ α`): equipped with self-inverse negation `-x = x`, ordinary real multiplication, and multivalued hyperaddition `x + y = [x, ∞) ∪ {0}` when `x = y ≠ 0`, `{y}` / `{x}` for zero summands, and `{min x y}` otherwise. For every `1 ≤ α`, `IciOrZero α` forms a non-unital commutative Krasner hyperring with no zero divisors; at `α = 1`, it becomes a unital commutative Krasner `(m, n)`-hyperring and `n`-ary hyperintegral domain (`CommKrasnerMnHyperring (IciOrZero 1) m n`), whereas for `1 < α` no multiplicative identity exists (`IciOrZero.not_exists_one_of_one_lt`).
2. **Unit-interval models `NaryHyper.IccUnit a`** (`[0, a]` for `0 < a ≤ 1`): equipped with self-inverse negation `-p = p`, ordinary real multiplication, and multivalued hyperaddition `p + q = [0, p]` when `p = q` and `{max p q}` when `p ≠ q`. For every `0 < a ≤ 1`, `IccUnit a` forms a non-unital commutative Krasner hyperring with no zero divisors; at `a = 1`, it becomes a unital commutative Krasner `(m, n)`-hyperring and `n`-ary hyperintegral domain (`CommKrasnerMnHyperring (IccUnit 1) m n`), whereas for `0 < a < 1` no multiplicative identity exists (`IccUnit.not_exists_one_of_lt_one`).

**Main declarations**

- `NaryHyper.IciOrZero`, `NaryHyper.IciOrZero.val`, `NaryHyper.IciOrZero.property`, `NaryHyper.IciOrZero.ofReal`, `NaryHyper.IciOrZero.instAddCanonicalHypergroup`, `NaryHyper.IciOrZero.instNonUnitalKrasnerHyperring`, `NaryHyper.IciOrZero.instCommKrasnerHyperring`, `NaryHyper.IciOrZero.instCommKrasnerMnHyperring`, `NaryHyper.IciOrZero.not_exists_one_of_one_lt`: the upper-ray Krasner `(m, n)`-hyperring family.
- `NaryHyper.IccUnit`, `NaryHyper.IccUnit.val`, `NaryHyper.IccUnit.nonneg`, `NaryHyper.IccUnit.le_bound`, `NaryHyper.IccUnit.ofReal`, `NaryHyper.IccUnit.instAddCanonicalHypergroup`, `NaryHyper.IccUnit.instNonUnitalKrasnerHyperring`, `NaryHyper.IccUnit.instCommKrasnerHyperring`, `NaryHyper.IccUnit.instCommKrasnerMnHyperring`, `NaryHyper.IccUnit.not_exists_one_of_lt_one`: the unit-interval Krasner `(m, n)`-hyperring family.
- `NaryHyper.exists_multivalued_commKrasnerMnHyperring`, `NaryHyper.exists_proper_multivalued_commKrasnerMnHyperring`, `NaryHyper.exists_nonunital_krasnerHyperring_not_unital`: non-vacuity and separation witnesses for all `m, n ≥ 2`.

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Mirvakili & Davvaz 2009](https://doi.org/10.1016/j.ejc.2009.07.006), *Relations on Krasner (m,n)-hyperrings*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Ameri & Norouzi 2012](https://doi.org/10.1016/j.ejc.2012.08.002), *Prime and primary hyperideals in Krasner (m, n)-hyperrings*


### Hyperideal Expansions, Colon Hyperideals, Morphism Push-Pull, and `J`-Hyperideals

`PaperLib.Algebra.NaryHyperstructure.Expansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/Expansion.lean) · 104 public theorems · 15 definitions · 1,084 lines

This module develops colon hyperideals, morphism push-pull, hyperideal expansions, intersection- preserving expansions, compatible homomorphisms, and `n`-ary `J`-hyperideals on commutative Krasner `(m, n)`-hyperrings under standard Lean axioms:

1. **Colon hyperideals (`NaryHyper.NaryHyperideal.colonSet`, `NaryHyper.NaryHyperideal.colonElem`)**: ideal quotients `(A : R) = {x | ∀ r ∈ R, nmulBin x r ∈ A}` and `(A : a) = A.colonSet {a}` with `@[simp]` membership, monotonicity, antitonicity, top characterization, lattice meet preservation, and iterated colon identities.
2. **Pullback, pushforward, and kernel (`NaryHyper.NaryHyperideal.comap`, `NaryHyper.NaryHyperideal.map`, `NaryHyper.KrasnerMnHom.ker`)**: functorial action of `NaryHyper.KrasnerMnHom` on hyperideals, including kernel invariance, meet and colon pullback, and primality pullback.
3. **Hyperideal expansions (`NaryHyper.HyperidealExpansion`)**: extensive, monotone endomaps on `NaryHyper.NaryHyperideal G m n` equipped with `PartialOrder`, `id` (`δ₀`), `top` (`δ_G`), `maxInter` (`δ_M`, meeting maximal hyperideals above `A`), `colon` (`I ↦ (I : R)`), composition `comp`, intersection preservation (`IsIntersectionPreserving`), and compatible homomorphisms (`IsCompatHom`).
4. **`n`-ary `J`-hyperideals (`NaryHyper.NaryHyperideal.IsJHyperideal`)**: proper hyperideals absorbing cofactors whose removed entry avoids the Jacobson radical, binary characterization, inclusion `A ≤ jacobson G m n`, and multivalued / non-prime witnesses.

**Main definitions**

- `NaryHyper.NaryHyperideal.colonSet`, `NaryHyper.NaryHyperideal.colonElem`: set and element colon hyperideals.
- `NaryHyper.NaryHyperideal.comap`, `NaryHyper.NaryHyperideal.map`, `NaryHyper.KrasnerMnHom.ker`: pullback, surjective pushforward, and kernel of unital good homomorphisms.
- `NaryHyper.HyperidealExpansion`, `NaryHyper.HyperidealExpansion.instPartialOrder`, `NaryHyper.HyperidealExpansion.id`, `NaryHyper.HyperidealExpansion.top`, `NaryHyper.HyperidealExpansion.maxInter`, `NaryHyper.HyperidealExpansion.colon`, `NaryHyper.HyperidealExpansion.comp`, `NaryHyper.HyperidealExpansion.IsIntersectionPreserving`, `NaryHyper.HyperidealExpansion.IsCompatHom`: hyperideal expansions, pointwise partial order, standard constructions, intersection preservation, and `δγ`-homomorphisms.
- `NaryHyper.NaryHyperideal.IsJHyperideal`: `n`-ary `J`-hyperideals relative to `jacobson`.

**Main results**

- `NaryHyper.NaryHyperideal.mem_colonSet`, `NaryHyper.NaryHyperideal.colonSet_eq_top_iff`, `NaryHyper.NaryHyperideal.colonSet_eq_colonSet_span`, `NaryHyper.NaryHyperideal.colonSet_eq_iInf_colonElem`, `NaryHyper.NaryHyperideal.colonElem_colonElem`: calculus and lattice laws for colon hyperideals.
- `NaryHyper.NaryHyperideal.comap_map_eq_of_ker_le`, `NaryHyper.NaryHyperideal.comap_colonElem`, `NaryHyper.NaryHyperideal.ker_le_comap`, `NaryHyper.NaryHyperideal.IsPrime.comap`: push-pull and primality preservation along `KrasnerMnHom`.
- `NaryHyper.HyperidealExpansion.maxInter_bot`, `NaryHyper.HyperidealExpansion.IsCompatHom.map_eq`, `NaryHyper.HyperidealExpansion.isCompatHom_iff_map_eq_of_surjective`, `NaryHyper.HyperidealExpansion.IsIntersectionPreserving.colon`, `NaryHyper.HyperidealExpansion.IsIntersectionPreserving.map_biInf_finset`: expansion order, intersection preservation, and compatible-homomorphism transport.
- `NaryHyper.NaryHyperideal.isJHyperideal_iff_nmulBin`, `NaryHyper.NaryHyperideal.IsJHyperideal.le_jacobson`, `NaryHyper.exists_isJHyperideal_not_isPrime`, `NaryHyper.exists_nontrivial_hyperidealExpansion`, `NaryHyper.exists_nontrivial_colonElem`: `J`-hyperideal characterizations and nontrivial witnesses.

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Davvaz 2012](https://doi.org/10.1142/8593), *Polygroup Theory and Related Systems*; [Mirvakili & Davvaz 2009](https://doi.org/10.1016/j.ejc.2009.07.006), *Relations on Krasner (m,n)-hyperrings*; [Ameri & Norouzi 2012](https://doi.org/10.1016/j.ejc.2012.08.002), *Prime and primary hyperideals in Krasner (m, n)-hyperrings*; [Jaber 2018](https://doi.org/10.1142/s1793557120500266), *Properties of ϕ-δ-primary and 2-absorbing δ-primary ideals of commutative rings*


### Hyperideals, Finite-Set Products, Subhypergroup Equivalence, and Lattice Structure

`PaperLib.Algebra.NaryHyperstructure.Hyperideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/Hyperideal.lean) · 66 public theorems · 9 definitions · 948 lines

This module develops foundational hyperideal theory for commutative Krasner `(m, n)`-hyperrings:

1. **Finite-set binary products (`nmulFinset`)**: order-independent `Finset.fold nmulBin 1` calculus, compatibility with `iterNmul` and `nmul`, hyperideal absorption, `haddN` distributivity, and preservation under `KrasnerMnHom`.
2. **Hyperideals and smart constructors (`NaryHyperideal`)**: additive `m`-ary subhypergroups closed under `n`-ary multiplication in every slot, together with `ofBinary`, `ofSubhypergroup`, `exists_hyperideal_eq_iff_subhypergroup`, `SetLike`, `CompleteLattice`, `span`, `spanSingleton`, `mem_spanSingleton`, `mem_sup_iff`, and `mem_sSup_of_directedOn`.

**Main declarations**

- `NaryHyper.CommKrasnerMnHyperring.nmulFinset`, `NaryHyper.CommKrasnerMnHyperring.nmulFinset_univ_eq_nmul`, `NaryHyper.CommKrasnerMnHyperring.nmulFinset_univ_eq_iterNmul`, `NaryHyper.CommKrasnerMnHyperring.nmulFinset_mem_of_mem`, `NaryHyper.CommKrasnerMnHyperring.nmulFinset_haddN`, `NaryHyper.KrasnerMnHom.map_nmulFinset`
- `NaryHyper.NaryHyperideal`, `NaryHyper.NaryHyperideal.ofBinary`, `NaryHyper.NaryHyperideal.ofSubhypergroup`, `NaryHyper.NaryHyperideal.exists_hyperideal_eq_iff_subhypergroup`
- `NaryHyper.NaryHyperideal.instCompleteLattice`, `NaryHyper.NaryHyperideal.span`, `NaryHyper.NaryHyperideal.spanSingleton`, `NaryHyper.NaryHyperideal.mem_spanSingleton`, `NaryHyper.NaryHyperideal.mem_sup_iff`, `NaryHyper.NaryHyperideal.mem_sSup_of_directedOn`

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Mirvakili & Davvaz 2009](https://doi.org/10.1016/j.ejc.2009.07.006), *Relations on Krasner (m,n)-hyperrings*; [Ameri & Norouzi 2012](https://doi.org/10.1016/j.ejc.2012.08.002), *Prime and primary hyperideals in Krasner (m, n)-hyperrings*


### Instances and Binary Bridges for Krasner `(m, n)`-Hyperrings

`PaperLib.Algebra.NaryHyperstructure.Instances` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/Instances.lean) · 14 public theorems · 2 definitions · 890 lines

This module constructs the canonical examples, binary-to-`(m, n)`-ary bridges, and direct products of canonical `m`-ary hypergroups, `n`-ary semigroups, `n`-ary monoids with zero, and commutative Krasner `(m, n)`-hyperrings:

1. **Discrete Krasner `(m, n)`-hyperrings (`DiscreteHyper`)**: equips `DiscreteHyper α` with `NaryHyperAdd` (`{⟨(List.ofFn (fun i ↦ (v i).val)).sum⟩}`), `NaryMul` (`⟨(List.ofFn (fun i ↦ (v i).val)).prod⟩`), `CanonicalNaryHypergroup`, `NarySemigroup`, `CommNarySemigroup`, `NaryMonoidWithZero`, and `CommKrasnerMnHyperring`, together with `@[simp, grind =]` reductions for `nmulBin`, `nmulPow`, and `iterNmul`.
2. **Binary-to-`(m, n)`-ary and `(m, n)`-ary-to-binary bridges**:
- `CommKrasnerHyperring.toCommKrasnerMnHyperring`: lifts any ordinary `CommKrasnerHyperring R` to a `NaryHyper.CommKrasnerMnHyperring R m n` for `2 ≤ m, n` via `haddList (List.ofFn v)` and `(List.ofFn v).foldr (· * ·) 1`, recovering `*` as `nmulBin` (`CommKrasnerHyperring.toCommKrasnerMnHyperring_nmulBin_eq`).
- `NaryHyper.CommKrasnerMnHyperring.toCommKrasnerHyperring`: extracts the derived binary `CommKrasnerHyperring G` via `hadd x y := haddN (pairPad 0 x y)` and `mul := nmulBin`.
- `NaryHyper.exists_commKrasnerMnHyperring`: nontrivial `(2, 3)`-hyperring witness via `DiscreteHyper ℤ`.
3. **Direct products (`Prod`)**: componentwise `NaryHyper.NaryHyperAdd`, `NaryHyper.NaryMul`, `NaryHyper.CanonicalNaryHypergroup`, `NaryHyper.NarySemigroup`, `NaryHyper.CommNarySemigroup`, `NaryHyper.NaryMonoidWithZero`, and `NaryHyper.CommKrasnerMnHyperring` instances on `G × H`, together with componentwise evaluation lemmas for `haddN`, `nmul`, `nmulBin`, `nmulPow`, and `iterNmul`.

**Main declarations**

- `DiscreteHyper.instNaryHyperAdd`, `DiscreteHyper.haddN_eq`, `DiscreteHyper.instNaryMul`, `DiscreteHyper.nmul_eq`, `DiscreteHyper.instCanonicalNaryHypergroup`, `DiscreteHyper.instNarySemigroup`, `DiscreteHyper.instCommNarySemigroup`, `DiscreteHyper.instNaryMonoidWithZero`, `DiscreteHyper.instCommKrasnerMnHyperring`, `DiscreteHyper.nmulBin_eq`, `DiscreteHyper.nmulPow_eq`, `DiscreteHyper.iterNmul_eq`
- `CommKrasnerHyperring.toCommKrasnerMnHyperring`, `CommKrasnerHyperring.toCommKrasnerMnHyperring_nmulBin_eq`, `CommKrasnerHyperring.toCommKrasnerMnHyperring_haddN_pairPad_eq`, `NaryHyper.CommKrasnerMnHyperring.toCommKrasnerHyperring`, `NaryHyper.exists_commKrasnerMnHyperring`
- `Prod.instNaryHyperAdd`, `Prod.mem_haddN_iff`, `Prod.haddN_eq`, `Prod.instNaryMul`, `Prod.nmul_eq`, `Prod.instCanonicalNaryHypergroup`, `Prod.instNarySemigroup`, `Prod.instCommNarySemigroup`, `Prod.instNaryMonoidWithZero`, `Prod.instCommKrasnerMnHyperring`, `Prod.nmulBin_eq`, `Prod.nmulPow_eq`, `Prod.iterNmul_eq`

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Mirvakili & Davvaz 2009](https://doi.org/10.1016/j.ejc.2009.07.006), *Relations on Krasner (m,n)-hyperrings*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*


### Localization of Commutative Krasner (m, n)-Hyperrings

`PaperLib.Algebra.NaryHyperstructure.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/Localization.lean) · 50 public theorems · 12 definitions · 1,146 lines

This module develops localizations of commutative Krasner `(m, n)`-hyperrings at `n`-ary multiplicative subsets on top of `PaperLib.Algebra.NaryHyperstructure.Expansion` and `PaperLib.Algebra.NaryHyperstructure.RadicalPrimary` under standard Lean axioms:

1. **`n`-ary multiplicative subsets (`IsNaryMultiplicative`)**: subsets `S ⊆ G` containing `1` and closed under `NaryMul.nmul`, with binary characterization `isNaryMultiplicative_iff_nmulBin` and closure under `nmulBin`, `nmulFinset`, and `nmulPow`.
2. **Localization type and equivalence (`locSetoid`, `NaryLocalization`, `NaryLocalization.mk`)**: equivalence relation `NaryLocalization.rel` on `G × S`, induction principles `ind` and `ind₂`, equality characterization `mk_eq_mk_iff`, and denominator cancellation `mk_mul_den_eq`.
3. **Commutative Krasner `(m, n)`-hyperring structure (`NaryLocalization.instCommKrasnerMnHyperring`)**: common-denominator `m`-ary hyperaddition `haddN_mk` and `haddN_mk_same`, `n`-ary multiplication `nmul_mk`, derived binary calculus (`mk_zero`, `mk_one`, `mk_self`, `neg_mk`, `nmulBin_mk`, `nmulPow_mk`), and zero criterion `mk_eq_zero_iff`.
4. **Localization homomorphism, extended hyperideals, and localized expansions**: `NaryLocalization.locHom`, `NaryHyperideal.loc` (`mem_loc_iff`, `mem_loc_mk_iff`, `loc_mono`, `loc_bot`, `loc_top`, `loc_inf`, `loc_ne_top_iff`, `le_comap_locHom_loc`, `loc_comap_locHom`, `radical_loc`), and `HyperidealExpansion.loc` (`loc_apply`, `loc_bot_le`, `loc_loc_le`, `loc_apply_loc_of_comap_eq`, `loc_id`, `loc_rad`, `loc_top`, `loc_mono`, `IsIntersectionPreserving.loc`).
5. **Nontrivial and multivalued witnesses**: `exists_nontrivial_naryLocalization` on `DiscreteHyper ℤ`, `exists_multivalued_naryLocalization` on `IccUnit 1`, and `exists_multivalued_loc_rad_nontrivial` on `NatSignHyper` for all `m, n ≥ 2`.

**Main definitions**

- `NaryHyper.IsNaryMultiplicative`: `n`-ary multiplicative subsets of `G`.
- `NaryHyper.NaryLocalization.rel`, `NaryHyper.locSetoid`, `NaryHyper.NaryLocalization`, `NaryHyper.NaryLocalization.mk`, `NaryHyper.NaryLocalization.out`, `NaryHyper.NaryLocalization.instCommKrasnerMnHyperring`: fraction equivalence, quotient carrier, and localized commutative Krasner `(m, n)`-hyperring structure.
- `NaryHyper.NaryLocalization.locHom`, `NaryHyper.NaryHyperideal.loc`, `NaryHyper.HyperidealExpansion.loc`: canonical localization homomorphism, extended hyperideals, and localized hyperideal expansions.

**Main results**

- `NaryHyper.isNaryMultiplicative_iff_nmulBin`, `NaryHyper.IsNaryMultiplicative.nmulBin_mem`, `NaryHyper.IsNaryMultiplicative.nmulFinset_mem`, `NaryHyper.IsNaryMultiplicative.nmulPow_mem`
- `NaryHyper.NaryLocalization.ind`, `NaryHyper.NaryLocalization.ind₂`, `NaryHyper.NaryLocalization.mk_eq_mk_iff`, `NaryHyper.NaryLocalization.mk_mul_den_eq`, `NaryHyper.NaryLocalization.haddN_mk`, `NaryHyper.NaryLocalization.haddN_mk_same`, `NaryHyper.NaryLocalization.nmul_mk`, `NaryHyper.NaryLocalization.mk_zero`, `NaryHyper.NaryLocalization.mk_one`, `NaryHyper.NaryLocalization.mk_self`, `NaryHyper.NaryLocalization.neg_mk`, `NaryHyper.NaryLocalization.nmulBin_mk`, `NaryHyper.NaryLocalization.nmulPow_mk`, `NaryHyper.NaryLocalization.mk_eq_zero_iff`
- `NaryHyper.NaryLocalization.locHom_apply`, `NaryHyper.NaryHyperideal.mem_loc_iff`, `NaryHyper.NaryHyperideal.mem_loc_mk_iff`, `NaryHyper.NaryHyperideal.loc_mono`, `NaryHyper.NaryHyperideal.loc_bot`, `NaryHyper.NaryHyperideal.loc_top`, `NaryHyper.NaryHyperideal.loc_inf`, `NaryHyper.NaryHyperideal.loc_ne_top_iff`, `NaryHyper.NaryHyperideal.le_comap_locHom_loc`, `NaryHyper.NaryHyperideal.loc_comap_locHom`, `NaryHyper.NaryHyperideal.radical_loc`
- `NaryHyper.HyperidealExpansion.loc_apply`, `NaryHyper.HyperidealExpansion.loc_bot_le`, `NaryHyper.HyperidealExpansion.loc_loc_le`, `NaryHyper.HyperidealExpansion.loc_apply_loc_of_comap_eq`, `NaryHyper.HyperidealExpansion.loc_id`, `NaryHyper.HyperidealExpansion.loc_rad`, `NaryHyper.HyperidealExpansion.loc_top`, `NaryHyper.HyperidealExpansion.loc_mono`, `NaryHyper.HyperidealExpansion.IsIntersectionPreserving.loc`
- `NaryHyper.exists_nontrivial_naryLocalization`, `NaryHyper.exists_multivalued_naryLocalization`, `NaryHyper.exists_multivalued_loc_rad_nontrivial`

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Ameri, Kordi & Hošková-Mayerová 2017](https://doi.org/10.1515/auom-2017-0001), *Multiplicative hyperring of fractions and coprime hyperideals*; [Mirvakili & Davvaz 2009](https://doi.org/10.1016/j.ejc.2009.07.006), *Relations on Krasner (m,n)-hyperrings*; [Ameri & Norouzi 2012](https://doi.org/10.1016/j.ejc.2012.08.002), *Prime and primary hyperideals in Krasner (m, n)-hyperrings*


### Maximal and Prime Hyperideals, Jacobson Radical, Local Hyperrings, and Discrete Spectrum

`PaperLib.Algebra.NaryHyperstructure.MaximalPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/MaximalPrime.lean) · 38 public theorems · 7 definitions · 658 lines

This module builds maximal, local, prime, and hyperintegral-domain theory on top of `NaryHyper.NaryHyperideal` (`PaperLib.Algebra.NaryHyperstructure.Hyperideal`):

1. **Invertibility, maximality, Jacobson radical, and local hyperrings**: `NaryHyper.CommKrasnerMnHyperring.IsInvertible`, `NaryHyper.NaryHyperideal.IsMaximal`, Zorn's theorem `NaryHyper.NaryHyperideal.exists_le_maximal`, `NaryHyper.NaryHyperideal.jacobson`, and `NaryHyper.NaryHyperideal.IsLocal` with the non-invertibility characterization `NaryHyper.NaryHyperideal.IsLocal.notMem_maximal_iff_isInvertible`.
2. **Prime hyperideals and `n`-ary hyperintegral domains**: `NaryHyper.NaryHyperideal.IsPrime` with elementwise, binary (`nmulBin`), and hyperideal characterizations, `NaryHyper.NaryHyperideal.IsMaximal.isPrime`, and `NaryHyper.IsNaryHyperdomain` (`↔ (⊥ : NaryHyperideal G m n).IsPrime`).
3. **Discrete correspondence and nontrivial witnesses**: order isomorphism `DiscreteHyper.idealOrderIso` preserving primality, maximality, and domains, together with nontrivial multivalued domain, proper hyperideal, and non-local hyperring witnesses.

**Main declarations**

- `NaryHyper.CommKrasnerMnHyperring.IsInvertible`, `NaryHyper.CommKrasnerMnHyperring.isInvertible_iff_spanSingleton_eq_top`, `NaryHyper.CommKrasnerMnHyperring.isInvertible_nmulBin_iff`
- `NaryHyper.NaryHyperideal.IsMaximal`, `NaryHyper.NaryHyperideal.exists_le_maximal`, `NaryHyper.NaryHyperideal.jacobson`, `NaryHyper.NaryHyperideal.IsLocal`, `NaryHyper.NaryHyperideal.IsLocal.notMem_maximal_iff_isInvertible`
- `NaryHyper.NaryHyperideal.IsPrime`, `NaryHyper.NaryHyperideal.isPrime_iff_nmulBin`, `NaryHyper.NaryHyperideal.isPrime_iff_hyperideal`, `NaryHyper.NaryHyperideal.IsMaximal.isPrime`, `NaryHyper.IsNaryHyperdomain`, `NaryHyper.isNaryHyperdomain_iff_bot_isPrime`
- `DiscreteHyper.idealOrderIso`, `DiscreteHyper.idealOrderIso_isPrime_iff`, `DiscreteHyper.idealOrderIso_isMaximal_iff`, `DiscreteHyper.isNaryHyperdomain_iff`
- `NaryHyper.exists_naryHyperdomain`, `NaryHyper.exists_proper_nontrivial_hyperideal`, `NaryHyper.exists_not_isLocal`

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Ameri & Norouzi 2012](https://doi.org/10.1016/j.ejc.2012.08.002), *Prime and primary hyperideals in Krasner (m, n)-hyperrings*; [Bordbar & Cristea 2017](https://doi.org/10.2298/fil1719153b), *Height of prime hyperideals in Krasner hyperrings*


### Quotient Krasner `(m, n)`-Hyperrings, Correspondence, and Quotient Expansions

`PaperLib.Algebra.NaryHyperstructure.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/Quotient.lean) · 51 public theorems · 7 definitions · 1,016 lines

This module develops the quotient theory for commutative Krasner `(m, n)`-hyperrings by hyperideals `A : NaryHyperideal G m n` under standard Lean axioms:

1. **Hyperideal congruence and quotient carrier (`HyperQuotient.rel`, `HyperQuotient.quotSetoid`, `HyperQuotient`, `HyperQuotient.mk`)**: equivalence via reversibility and associativity, coset characterization `∃ a ∈ A, x ∈ haddN (pairPad 0 y a)`, induction principles, and `mk A x = 0 ↔ x ∈ A`.
2. **Quotient Krasner `(m, n)`-hyperring structure**: `CommKrasnerMnHyperring` on `HyperQuotient A` with `mk` evaluation laws on `0`, `1`, `-`, `haddN`, `nmul`, `nmulBin`, `nmulPow`, and `iterNmul`.
3. **Quotient homomorphism and correspondence (`HyperQuotient.mkHom`, `HyperQuotient.idealOrderIso`)**: surjective `mkHom A` with kernel `A`, lattice isomorphism `{B // A ≤ B} ≃o NaryHyperideal (HyperQuotient A) m n` preserving primality and maximality, contraction-extension cancellation, and domain characterization.
4. **Quotient hyperideal expansion (`HyperidealExpansion.quotient`)**: induced expansion `C ↦ (δ (C.comap (mkHom A))).map (mkHom A)` with automatic compatibility `isCompatHom_quotient`, uniqueness among compatible expansions, preservation of `id`, `top`, `rad`, composition, monotonicity, and intersection preservation.
5. **Nontrivial and multivalued quotient witnesses**: `exists_nontrivial_hyperQuotient` (`DiscreteHyper ℤ` mod `6ℤ`), `exists_multivalued_hyperQuotient` (`IccUnit 1` mod `[0, 1/2]`), and `exists_multivalued_quotient_rad_nontrivial` (`NatSignHyper` mod `4ℕ`).

**Main definitions**

- `NaryHyper.HyperQuotient.rel`, `NaryHyper.HyperQuotient.quotSetoid`, `NaryHyper.HyperQuotient`, `NaryHyper.HyperQuotient.mk`: hyperideal congruence and quotient carrier `G / A`.
- `NaryHyper.HyperQuotient.instCommKrasnerMnHyperring`: quotient `CommKrasnerMnHyperring` structure on `HyperQuotient A`.
- `NaryHyper.HyperQuotient.mkHom`, `NaryHyper.HyperQuotient.idealOrderIso`: canonical quotient homomorphism and lattice correspondence isomorphism.
- `NaryHyper.HyperidealExpansion.quotient`: quotient hyperideal expansion `δ.quotient A`.

**Main results**

- `NaryHyper.HyperQuotient.rel_def`, `NaryHyper.HyperQuotient.rel_refl`, `NaryHyper.HyperQuotient.rel_symm`, `NaryHyper.HyperQuotient.rel_trans`, `NaryHyper.HyperQuotient.rel_iff_exists_mem_haddN`, `NaryHyper.HyperQuotient.ind`, `NaryHyper.HyperQuotient.ind₂`, `NaryHyper.HyperQuotient.mk_surjective`, `NaryHyper.HyperQuotient.mk_eq_mk_iff`, `NaryHyper.HyperQuotient.mk_zero`, `NaryHyper.HyperQuotient.mk_eq_zero_iff`, `NaryHyper.HyperQuotient.mk_one`, `NaryHyper.HyperQuotient.neg_mk`, `NaryHyper.HyperQuotient.haddN_mk`, `NaryHyper.HyperQuotient.mem_haddN_mk_iff`, `NaryHyper.HyperQuotient.mk_mem_haddN_mk_iff`, `NaryHyper.HyperQuotient.nmul_mk`, `NaryHyper.HyperQuotient.nmulBin_mk`, `NaryHyper.HyperQuotient.nmulPow_mk`, `NaryHyper.HyperQuotient.iterNmul_mk`
- `NaryHyper.HyperQuotient.mkHom_apply`, `NaryHyper.HyperQuotient.mkHom_surjective`, `NaryHyper.HyperQuotient.ker_mkHom`, `NaryHyper.HyperQuotient.map_mkHom_self`, `NaryHyper.HyperQuotient.idealOrderIso_apply`, `NaryHyper.HyperQuotient.idealOrderIso_symm_apply`, `NaryHyper.HyperQuotient.mem_idealOrderIso`, `NaryHyper.HyperQuotient.mem_idealOrderIso_symm`, `NaryHyper.HyperQuotient.idealOrderIso_bot`, `NaryHyper.HyperQuotient.idealOrderIso_top`, `NaryHyper.HyperQuotient.idealOrderIso_symm_bot`, `NaryHyper.HyperQuotient.idealOrderIso_symm_top`, `NaryHyper.NaryHyperideal.comap_mkHom_map_eq`, `NaryHyper.NaryHyperideal.map_mkHom_ne_top_iff`, `NaryHyper.HyperQuotient.idealOrderIso_isPrime_iff`, `NaryHyper.HyperQuotient.idealOrderIso_isMaximal_iff`, `NaryHyper.HyperQuotient.isNaryHyperdomain_iff_isPrime`
- `NaryHyper.HyperidealExpansion.quotient_apply`, `NaryHyper.HyperidealExpansion.quotient_bot`, `NaryHyper.HyperidealExpansion.quotient_map_eq`, `NaryHyper.HyperidealExpansion.isCompatHom_quotient`, `NaryHyper.HyperidealExpansion.isCompatHom_mkHom_iff_eq_quotient`, `NaryHyper.HyperidealExpansion.quotient_id`, `NaryHyper.HyperidealExpansion.quotient_top`, `NaryHyper.HyperidealExpansion.quotient_comp`, `NaryHyper.HyperidealExpansion.quotient_rad`, `NaryHyper.HyperidealExpansion.quotient_mono`, `NaryHyper.HyperidealExpansion.IsIntersectionPreserving.quotient`
- `NaryHyper.exists_nontrivial_hyperQuotient`, `NaryHyper.exists_multivalued_hyperQuotient`, `NaryHyper.exists_multivalued_quotient_rad_nontrivial`

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Mirvakili & Davvaz 2009](https://doi.org/10.1016/j.ejc.2009.07.006), *Relations on Krasner (m,n)-hyperrings*; [Mirvakili & Davvaz 2012](https://doi.org/10.1016/j.jalgebra.2012.04.011), *Applications of the α*-relation to Krasner hyperrings*


### Radical, `n`-ary Primary, `N`-Hyperideals, and `δ`-Primary Hyperideals

`PaperLib.Algebra.NaryHyperstructure.RadicalPrimary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NaryHyperstructure/RadicalPrimary.lean) · 41 public theorems · 5 definitions · 861 lines

This module develops radical, primary, `N`-hyperideal, and `δ`-primary theory for commutative Krasner `(m, n)`-hyperrings on top of `PaperLib.Algebra.NaryHyperstructure.Expansion` under standard Lean axioms:

1. **Radical hyperideal (`NaryHyperideal.radical`)**: intersection of all `n`-ary prime hyperideals containing `A`, Krull-Zorn power and iterated `iterNmul` characterizations, two-branch `n`-ary form, meet preservation (`radical_inf`), radical expansion `HyperidealExpansion.rad` with idempotence (`rad_comp_rad`) and intersection preservation (`isIntersectionPreserving_rad`), and automatic homomorphism compatibility (`isCompatHom_rad`).
2. **`n`-ary primary hyperideals (`NaryHyperideal.IsPrimary`)**: canonical `∀ i` / binary `nmulBin` primary hyperideals, prime-implies-primary (`IsPrime.isPrimary`), and primality of the radical (`isPrime_radical_of_isPrimary`).
3. **`n`-ary `N`-hyperideals and `δ`-primary hyperideals (`NaryHyperideal.IsNHyperideal`, `NaryHyperideal.IsDeltaPrimary`)**: hyperideals defined relative to the nilradical `(⊥).radical` and to an arbitrary expansion `δ`, full `δ`-primary calculus (`isDeltaPrimary_iff`, `isDeltaPrimary_iff_nmulBin`, `IsDeltaPrimary.nmulBin_mem`, `isDeltaPrimary_top_iff`, `IsDeltaPrimary.mono_expansion`, `IsPrime.isDeltaPrimary`), and specialization to prime and primary hyperideals at `δ = id` and `δ = rad`.
4. **Discrete correspondence and witnesses**: `DiscreteHyper.idealOrderIso_radical` and `DiscreteHyper.idealOrderIso_isPrimary_iff`, separating witnesses for primary-not-prime (`DiscreteHyper ℤ`) and `N`-hyperideal-not-prime (`DiscreteHyper (ZMod 4)`), and a genuinely multivalued `rad`-primary-not-`id`-primary witness on `NatSignHyper` for all `m, n ≥ 2`.

**Main definitions**

- `NaryHyper.NaryHyperideal.radical`: intersection of all `n`-ary prime hyperideals containing `A`.
- `NaryHyper.HyperidealExpansion.rad`: radical hyperideal expansion `δ₁(A) = A.radical`.
- `NaryHyper.NaryHyperideal.IsPrimary`: `n`-ary primary hyperideals.
- `NaryHyper.NaryHyperideal.IsNHyperideal`: `n`-ary `N`-hyperideals relative to `(⊥).radical`.
- `NaryHyper.NaryHyperideal.IsDeltaPrimary`: `n`-ary `δ`-primary hyperideals for an expansion `δ`.

**Main results**

- `NaryHyper.NaryHyperideal.mem_radical_iff_exists_nmulPow`, `NaryHyper.NaryHyperideal.mem_radical_iff_exists_iterNmul`, `NaryHyper.NaryHyperideal.mem_radical_iff_nary`, `NaryHyper.NaryHyperideal.le_radical`, `NaryHyper.NaryHyperideal.radical_idem`, `NaryHyper.NaryHyperideal.radical_inf`
- `NaryHyper.HyperidealExpansion.rad_apply`, `NaryHyper.HyperidealExpansion.rad_comp_rad`, `NaryHyper.HyperidealExpansion.isIntersectionPreserving_rad`, `NaryHyper.HyperidealExpansion.isCompatHom_rad`
- `NaryHyper.NaryHyperideal.isPrimary_iff_nmulBin`, `NaryHyper.NaryHyperideal.IsPrime.isPrimary`, `NaryHyper.NaryHyperideal.isPrime_radical_of_isPrimary`
- `NaryHyper.NaryHyperideal.isNHyperideal_iff_nmulBin`, `NaryHyper.NaryHyperideal.IsNHyperideal.le_radical_bot`
- `NaryHyper.NaryHyperideal.isDeltaPrimary_iff`, `NaryHyper.NaryHyperideal.isDeltaPrimary_iff_nmulBin`, `NaryHyper.NaryHyperideal.IsDeltaPrimary.nmulBin_mem`, `NaryHyper.NaryHyperideal.isDeltaPrimary_id_iff_isPrime`, `NaryHyper.NaryHyperideal.isDeltaPrimary_rad_iff_isPrimary`, `NaryHyper.NaryHyperideal.isDeltaPrimary_top_iff`, `NaryHyper.NaryHyperideal.IsDeltaPrimary.mono_expansion`, `NaryHyper.NaryHyperideal.IsPrime.isDeltaPrimary`
- `DiscreteHyper.idealOrderIso_radical`, `DiscreteHyper.idealOrderIso_isPrimary_iff`, `NaryHyper.exists_isPrimary_not_isPrime`, `NaryHyper.exists_isNHyperideal_not_isPrime`, `NaryHyper.exists_multivalued_isDeltaPrimary_rad_not_id`

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Ameri & Norouzi 2012](https://doi.org/10.1016/j.ejc.2012.08.002), *Prime and primary hyperideals in Krasner (m, n)-hyperrings*; [Jaber 2018](https://doi.org/10.1142/s1793557120500266), *Properties of ϕ-δ-primary and 2-absorbing δ-primary ideals of commutative rings*; [Bordbar & Cristea 2017](https://doi.org/10.2298/fil1719153b), *Height of prime hyperideals in Krasner hyperrings*


