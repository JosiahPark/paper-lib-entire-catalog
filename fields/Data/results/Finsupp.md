# Finsupp

Area `PaperLib.Data.Finsupp` of DeepMind's PaperLib: 3 modules, 90 public theorems, 9 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Accumulation` | 31 | List Accumulation and Free Commutative Monoids |
| `Mass` | 18 | Total Mass and Proportional Surplus Transfer for Finitely Supported Functions |
| `Monad` | 41 | The Semiring-Weighted Multiset Monad on Finitely Supported Functions |

### List Accumulation and Free Commutative Monoids

`PaperLib.Data.Finsupp.Accumulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finsupp/Accumulation.lean) · 31 public theorems · 3 definitions · 315 lines

This module defines list accumulation `List.toFinsuppCount` into finitely supported functions `α →₀ R`, establishes its monoid homomorphism, length-to-mass, pushforward naturality, permutation invariance, and multiset compatibility laws, lifts accumulation to a multiplicative homomorphism `FreeMonoid.toFinsuppHom : FreeMonoid α →* Multiplicative (α →₀ ℕ)`, and proves the universal property `Finsupp.freeAddCommMonoidLift` exhibiting `α →₀ ℕ` as the free commutative additive monoid on `α`.

**Main declarations**

- `List.toFinsuppCount`: accumulates a list `l : List α` into `α →₀ R` by summing unit Dirac masses `Finsupp.single x 1`.
- `List.toFinsuppCount_def`, `List.toFinsuppCount_nil`, `List.toFinsuppCount_cons`, `List.toFinsuppCount_singleton`, `List.toFinsuppCount_append`, `List.toFinsuppCount_apply`, `List.totalMass_toFinsuppCount`, `List.toFinsuppCount_map`, `List.Perm.toFinsuppCount_eq`, `List.toFinsuppCount_eq_iff`, `List.toMultiset_toFinsuppCount`, `List.toFinsuppCount_surjective`: algebraic, mass, naturality, permutation, and multiset identities for `List.toFinsuppCount`.
- `FreeMonoid.toFinsuppHom`, `FreeMonoid.toFinsuppHom_def`, `FreeMonoid.toFinsuppHom_of`, `FreeMonoid.toFinsuppHom_ofList`, `FreeMonoid.toFinsuppHom_apply`, `FreeMonoid.toFinsuppHom_naturality`, `FreeMonoid.toFinsuppHom_naturality_apply`, `FreeMonoid.toFinsuppHom_surjective`: the canonical monoid homomorphism from `FreeMonoid α` to `Multiplicative (α →₀ ℕ)` and its naturality with respect to `FreeMonoid.map` and `Finsupp.mapDomain`.
- `Finsupp.freeAddCommMonoidLift`, `Finsupp.freeAddCommMonoidLift_apply`, `Finsupp.freeAddCommMonoidLift_apply_single`, `Finsupp.freeAddCommMonoidLift_symm_apply`, `Finsupp.freeAddCommMonoidLift_single`, `Finsupp.freeAddCommMonoidLift_unique`, `Finsupp.freeAddCommMonoidLift_comp_mapDomain`, `Finsupp.freeAddCommMonoidLift_mapDomain`, `Finsupp.comp_freeAddCommMonoidLift`, `Finsupp.map_freeAddCommMonoidLift`, `Finsupp.freeAddCommMonoidLift_toFinsuppCount`, `Finsupp.freeAddCommMonoidLift_const_one`, `Finsupp.freeAddCommMonoidLift_const_one_nat`: the universal property of `α →₀ ℕ` as the free commutative additive monoid on `α`, its naturality, list-fold compatibility, and specialization to `Finsupp.totalMass`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Total Mass and Proportional Surplus Transfer for Finitely Supported Functions

`PaperLib.Data.Finsupp.Mass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finsupp/Mass.lean) · 18 public theorems · 1 definitions · 221 lines

This module defines the total mass homomorphism `Finsupp.totalMass` on finitely supported functions `φ : α →₀ R` over an additive commutative monoid `R`, establishes its algebraic, pushforward, filtering, multiset, and cast identities, and proves single-subset and pairwise-disjoint multi-subset proportional surplus transfer identities over `ℚ≥0`.

**Main declarations**

- `Finsupp.totalMass`: the additive monoid homomorphism `(α →₀ R) →+ R` summing all values of a finitely supported function via `Finsupp.liftAddHom`.
- `Finsupp.totalMass_def`, `Finsupp.totalMass_apply`, `Finsupp.totalMass_zero`, `Finsupp.totalMass_add`, `Finsupp.totalMass_single`, `Finsupp.totalMass_finsetSum`, `Finsupp.totalMass_finsuppSum`, `Finsupp.totalMass_smul`, `Finsupp.totalMass_mapDomain`, `Finsupp.totalMass_filter_add_filter_not`, `Finsupp.totalMass_eq_card_toMultiset`, `Finsupp.totalMass_mapRange_natCast`: fundamental identities for `Finsupp.totalMass`.
- `Finsupp.totalMass_tsub_of_le`: compatibility of `Finsupp.totalMass` with truncated subtraction when `ψ ≤ φ` in an ordered cancellative canonically ordered monoid.
- `Finsupp.sub_smul_filter_le`, `Finsupp.sub_smul_filter_eq_add`, `Finsupp.totalMass_sub_smul_filter`: single-subset proportional surplus transfer over `ℚ≥0`.
- `Finsupp.sum_smul_filter_le_of_pairwiseDisjoint`, `Finsupp.totalMass_sub_sum_smul_filter`: multi-subset proportional surplus transfer over pairwise-disjoint filtered supports in `ℚ≥0`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### The Semiring-Weighted Multiset Monad on Finitely Supported Functions

`PaperLib.Data.Finsupp.Monad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finsupp/Monad.lean) · 41 public theorems · 5 definitions · 407 lines

This module defines the monad operations `Finsupp.unit`, `Finsupp.flatten`, `Finsupp.bind`, and `Finsupp.kleisliComp` on finitely supported functions `α →₀ R` over a semiring `R`, establishes the Kleisli triple laws, monad multiplication and pushforward laws, total mass identities, and `ℕ`-multiset compatibility, and bundles `CategoryTheory.Monad.finsuppMonad` on `Type u`.

**Main declarations**

- `Finsupp.unit`, `Finsupp.unit_def`, `Finsupp.unit_apply`: the unit Dirac embedding `x ↦ single x 1` into `α →₀ R`.
- `Finsupp.flatten`, `Finsupp.flatten_def`, `Finsupp.flatten_apply`, `Finsupp.flatten_single`, `Finsupp.flatten_unit`, `Finsupp.flatten_smul`, `Finsupp.flatten_mapDomain_unit`, `Finsupp.flatten_flatten`, `Finsupp.mapDomain_flatten`, `Finsupp.flatten_mapDomain_mapDomain`: monadic flattening `((α →₀ R) →₀ R) →+ (α →₀ R)` and its algebraic, unit, associativity, and pushforward laws.
- `Finsupp.bind`, `Finsupp.bind_def`, `Finsupp.bind_zero_left`, `Finsupp.bind_zero_right`, `Finsupp.bind_single`, `Finsupp.bind_unit_left`, `Finsupp.bind_unit_right`, `Finsupp.bind_add_left`, `Finsupp.bind_add_right`, `Finsupp.smul_bind`, `Finsupp.bind_smul`, `Finsupp.bind_assoc`, `Finsupp.bind_eq_flatten_mapDomain`, `Finsupp.mapDomain_eq_bind_unit`, `Finsupp.mapDomain_bind`, `Finsupp.bind_mapDomain`: Kleisli bind on `α →₀ R`, its linearity, Kleisli monad laws, and bridge identities with `Finsupp.flatten` and `Finsupp.mapDomain`.
- `Finsupp.kleisliComp`, `Finsupp.kleisliComp_def`, `Finsupp.kleisliComp_apply`, `Finsupp.kleisliComp_unit_left`, `Finsupp.kleisliComp_unit_right`, `Finsupp.kleisliComp_assoc`: Kleisli composition of `R`-weighted kernels and its category laws.
- `Finsupp.totalMass_unit`, `Finsupp.totalMass_flatten`, `Finsupp.totalMass_bind`: compatibility of `Finsupp.totalMass` with `unit`, `flatten`, and `bind`.
- `Finsupp.toMultiset_unit`, `Finsupp.toMultiset_flatten`, `Finsupp.toMultiset_bind`: compatibility of `Finsupp.toMultiset` over `ℕ` with `unit`, `flatten`, and `bind`.
- `CategoryTheory.Monad.finsuppMonad`, `CategoryTheory.Monad.finsuppMonad_obj`, `CategoryTheory.Monad.finsuppMonad_map`, `CategoryTheory.Monad.finsuppMonad_η_app`, `CategoryTheory.Monad.finsuppMonad_μ_app`: the induced `CategoryTheory.Monad (Type u)`.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Manes 1976](https://doi.org/10.1007/978-1-4612-9860-1), *Algebraic Theories*


