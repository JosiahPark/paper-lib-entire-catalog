# Nearring

Area `PaperLib.Algebra.Nearring` of DeepMind's PaperLib: 10 modules, 715 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 114 | Right Nearrings, Left-Constant Nearrings, and One-Sided Subgroups |
| `Decomposition` | 50 | Zero-Symmetric Decomposition, Transformation Nearrings, and Cayley Embedding |
| `DicksonNearField` | 49 | Dickson Left Near-Fields |
| `DicksonPair` | 48 | Dickson Pairs, Geometric Exponent Sums, and Finite-Field Frobenius Arithmetic |
| `Distributive` | 22 | Distributive Nearrings and Classical Ring Ideals |
| `Hom` | 126 | Nearring Homomorphisms, Subnearrings, Unital Nearrings, and Congruence Quotients |
| `Ideal` | 120 | Normal Additive Subgroups and Nearring Ideals |
| `LeftNearAlgebra` | 91 | Left Near Algebras, Null Elements, and Affine-Operator Models |
| `QuasiIdeal` | 57 | Quasi-Ideals and Bi-Ideals of Nearrings |
| `Regular` | 38 | Regular and $P$-Regular Nearrings |

### Right Nearrings, Left-Constant Nearrings, and One-Sided Subgroups

`PaperLib.Algebra.Nearring.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/Basic.lean) · 114 public theorems · 11 definitions · 926 lines

Foundational algebraic theory of (right) nearrings, direct products of nearrings, left-constant nearrings on additive groups, triple pointwise subset products in magmas and semigroups, and additive subgroup subsets together with left and right $N$-subgroups:

1. Right nearrings `(N, +, *)` (`Nearring`), canonical nearring instances on non-unital associative rings (`NonUnitalRing.toNearring`), binary direct products (`Prod.instNearring`), and indexed direct products (`Pi.instNearring`), together with the unconditional right-distributive laws for zero, negation, subtraction, and natural/integer scalar multiples (`Nearring.zero_mul`, `Nearring.neg_mul`, `Nearring.sub_mul`, `Nearring.nsmul_mul`, `Nearring.zsmul_mul`).
2. The left-constant carrier `Nearring.LeftConst G` equipping any additive monoid or group `G` with coordinatewise operations, left-constant multiplication `a * b = a`, equivalences `Nearring.LeftConst.equiv` and `Nearring.LeftConst.addEquiv`, and right nearring structure.
3. Triple pointwise subset products `A * B * C` in `Set`, monotonicity, and universal absorption inclusions (`Set.mem_mul_mul_iff`, `Set.mul_mul_mem_mul_mul`, `Set.mul_mul_subset_mul_mul`, `Set.mul_univ_mul_subset_mul_univ`, `Set.mul_univ_mul_subset_univ_mul`).
4. Subset predicates for additive subgroups of additive groups (`Nearring.IsAddSubgroupSet`), left $N$-subgroups (`Nearring.IsLeftNSubgroup`), and right $N$-subgroups (`Nearring.IsRightNSubgroup`), order-isomorphic to `AddSubgroup N` (`Nearring.addSubgroupSetOrderIso`), with intersection closure and proper nontrivial witnesses.

**Main declarations**

- `Nearring`: class of right nearrings extending `AddGroup`, `Semigroup`, and `RightDistribClass`.
- `NonUnitalRing.toNearring`, `Prod.instNearring`, `Pi.instNearring`: canonical right nearring instances on non-unital associative rings and binary/indexed direct products.
- `Nearring.add_mul`, `Nearring.zero_mul`, `Nearring.neg_mul`, `Nearring.sub_mul`, `Nearring.nsmul_mul`, `Nearring.zsmul_mul`: right-distributive algebraic and scalar identities.
- `Nearring.LeftConst`, `Nearring.LeftConst.equiv`, `Nearring.LeftConst.addEquiv`, `Nearring.LeftConst.instAddMonoid`, `Nearring.LeftConst.instAddCommMonoid`, `Nearring.LeftConst.instAddGroup`, `Nearring.LeftConst.instAddCommGroup`, `Nearring.LeftConst.instNearring`: left-constant carrier and right nearring structure.
- `Set.mem_mul_mul_iff`, `Set.mul_mul_mem_mul_mul`, `Set.mul_mul_subset_mul_mul`, `Set.mul_univ_mul_subset_mul_univ`, `Set.mul_univ_mul_subset_univ_mul`: membership, monotonicity, and universal absorption for triple pointwise subset products.
- `Nearring.IsAddSubgroupSet`, `Nearring.IsAddSubgroupSet.toAddSubgroup`, `Nearring.toAddSubgroup_carrier`, `Nearring.addSubgroupSetOrderIso`, `Nearring.isAddSubgroupSet_iff_exists_addSubgroup`: additive subgroup subsets of an additive group and their order isomorphism with `AddSubgroup N`.
- `Nearring.IsLeftNSubgroup`, `Nearring.IsRightNSubgroup`: left and right $N$-subgroups of a right nearring.
- `Nearring.leftConstFstZeroSet`, `Nearring.prodFstZeroSet`, `Nearring.exists_nontrivial_isAddSubgroupSet`, `Nearring.exists_nontrivial_isLeftNSubgroup`, `Nearring.exists_nontrivial_isRightNSubgroup`: proper, nonzero witnesses on nontrivial non-distributive right nearrings.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Clay 1992](https://openalex.org/W563145829), *Nearrings: Geneses and Applications*; [Birkenmeier, Heatherly & Lee 1994](https://doi.org/10.1007/bf01299701), *Prime ideals and prime radicals in near-rings*


### Zero-Symmetric Decomposition, Transformation Nearrings, and Cayley Embedding

`PaperLib.Algebra.Nearring.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/Decomposition.lean) · 50 public theorems · 8 definitions · 577 lines

Structure theory of general right nearrings via zero-symmetric and constant subnearrings, unital transformation nearrings on additive groups, and Cayley's embedding theorem:

1. Zero-symmetric right nearrings (`Nearring.IsZeroSymmetric`, `DistributiveNearring.toIsZeroSymmetric`), universal right-absorption of `a * 0` (`Nearring.mul_zero_mul`), bounded meet-semilattice operations on `Subnearring`, the zero-symmetric subnearring `Nearring.zeroSymmetricSubnearring` (normal in `(N, +)`), the constant subnearring `Nearring.constantSubnearring`, and the Peirce decomposition `N = N₀ + N_c` with trivial intersection and unique additive splitting (`Nearring.sub_mul_zero_mem_zeroSymmetricSubnearring`, `Nearring.mul_zero_mem_constantSubnearring`, `Nearring.eq_sub_mul_zero_add_mul_zero`, `Nearring.zeroSymmetricSubnearring_inf_constantSubnearring`, `Nearring.zeroSymmetric_add_constant_eq_univ`, `Nearring.existsUnique_mem_zeroSymmetric_and_constant`).
2. The transformation carrier `Nearring.Transf G` (`M(G)`) of all self-maps `G → G` equipped with pointwise additive group structure and composition monoid structure, forming a `UnitalNearring` whenever `G` is an `AddGroup`, together with constant self-maps (`Nearring.Transf.const`) and non-zero-symmetry / non-distributivity witnesses (`Nearring.not_isZeroSymmetric_transf`, `Nearring.exists_mul_zero_ne_zero_transf`, `Nearring.exists_mul_neg_ne_neg_mul_transf_int`, `Nearring.not_leftDistribClass_transf_int`).
3. Cayley's embedding theorem for arbitrary right nearrings (`Nearring.cayleyEmbedding`, `Nearring.cayleyEmbedding_injective`, `Nearring.cayleyEquivRange`), embedding any right nearring `A` injectively into `Nearring.Transf (A × ℤ)` without extra typeclass assumptions on `A`.

**Main declarations**

- `Subnearring.instBot`, `Subnearring.instTop`, `Subnearring.instMin`, `Subnearring.instSemilatticeInf`: trivial, improper, and intersection subnearring operations.
- `Nearring.IsZeroSymmetric`, `Nearring.mul_zero_of_isZeroSymmetric`, `DistributiveNearring.toIsZeroSymmetric`, `Nearring.mul_zero_mul`: zero-symmetric nearrings and right-constant behavior of `a * 0`.
- `Nearring.zeroSymmetricSubnearring`, `Nearring.constantSubnearring`, `Nearring.mem_constantSubnearring_iff_mul_zero_eq`, `Nearring.coe_constantSubnearring_eq_range_mul_zero`: zero-symmetric and constant subnearrings.
- `Nearring.sub_mul_zero_mem_zeroSymmetricSubnearring`, `Nearring.mul_zero_mem_constantSubnearring`, `Nearring.eq_sub_mul_zero_add_mul_zero`, `Nearring.zeroSymmetricSubnearring_inf_constantSubnearring`, `Nearring.zeroSymmetric_add_constant_eq_univ`, `Nearring.existsUnique_mem_zeroSymmetric_and_constant`: Peirce decomposition of a right nearring.
- `Nearring.Transf`, `Nearring.Transf.equiv`, `Nearring.Transf.instNearring`, `Nearring.Transf.instUnitalNearring`, `Nearring.Transf.const`, `Nearring.not_isZeroSymmetric_transf`, `Nearring.exists_mul_zero_ne_zero_transf`, `Nearring.exists_mul_neg_ne_neg_mul_transf_int`, `Nearring.not_leftDistribClass_transf_int`: transformation nearring `M(G)` and non-zero-symmetric / non-distributive witnesses.
- `Nearring.cayleyEmbedding`, `Nearring.cayleyEmbedding_apply_zero`, `Nearring.cayleyEmbedding_apply_of_ne_zero`, `Nearring.cayleyEmbedding_injective`, `Nearring.cayleyEquivRange`: Cayley embedding of an arbitrary right nearring into `Nearring.Transf (A × ℤ)`.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Clay 1992](https://openalex.org/W563145829), *Nearrings: Geneses and Applications*; [Berman & Silverman 1959](https://doi.org/10.2307/2309918), *Near-Rings*


### Dickson Left Near-Fields

`PaperLib.Algebra.Nearring.DicksonNearField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/DicksonNearField.lean) · 49 public theorems · 5 definitions · 743 lines

Algebraic theory of Dickson's finite coupled left near-fields `Nearring.DicksonNearField`:

1. The coupled structure `Nearring.DicksonNearField F hqn hcard χ`, equipped with `AddCommGroup`, `GroupWithZero` (hence `MonoidWithZero`, `MulZeroClass`, `Nontrivial`, and two-sided multiplicative inverses `mul_inv_cancel₀` and `inv_mul_cancel₀`), `LeftDistribClass`, `Fintype` / `Finite`, left Noetherianity (`WellFoundedGT` and chain stabilization on left-closed additive subgroups), and left $s$-unitality (`∀ x, ∃ a, a * x = x`).
2. Specialization to `n = 1` recovering the field `F` (`RightDistribClass`), alongside concrete separating witnesses: `(q, n) = (3, 2)` on `GaloisField 3 2` with the quadratic character (`Nearring.not_rightDistribClass_dicksonNearField_three_two`), and `(q, n) = (2, 1)` on `ZMod 2` (`Nearring.rightDistribClass_dicksonNearField_two_one`).

**Main declarations**

- `Nearring.DicksonNearField`, `Nearring.DicksonNearField.equiv`, `Nearring.DicksonNearField.addEquiv`, `Nearring.DicksonNearField.couplingExp`: coupled carrier, equivalences with `F`, and coupling exponent.
- `Nearring.DicksonNearField.instAddCommGroup`, `Nearring.DicksonNearField.instLeftDistribClass`, `Nearring.DicksonNearField.instMonoidWithZero`, `Nearring.DicksonNearField.instGroupWithZero`, `Nearring.DicksonNearField.wellFoundedGT_leftClosedAddSubgroup`, `Nearring.DicksonNearField.leftClosedAddSubgroup_chain_stabilizes`, `Nearring.DicksonNearField.exists_mul_eq_self`, `Nearring.DicksonNearField.rightDistribClass_of_eq_one`: algebraic structure, two-sided inverses, left Noetherianity, left $s$-unitality, and field specialization.
- `Nearring.galoisField_three_two_card`, `Nearring.galoisFieldThreeTwoChar`, `Nearring.not_rightDistribClass_dicksonNearField_three_two`, `Nearring.rightDistribClass_dicksonNearField_two_one`: concrete non-right-distributive and right-distributive witnesses.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Clay 1992](https://openalex.org/W563145829), *Nearrings: Geneses and Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Lidl & Niederreiter 1996](https://openalex.org/W2613956024), *Finite fields*


### Dickson Pairs, Geometric Exponent Sums, and Finite-Field Frobenius Arithmetic

`PaperLib.Algebra.Nearring.DicksonPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/DicksonPair.lean) · 48 public theorems · 4 definitions · 627 lines

Arithmetic theory of Dickson pairs `(q, n)`, the geometric exponent sum `Nearring.dicksonExp`, its divisibility and bijectivity modulo `n`, and iterated Frobenius power identities over finite fields of cardinality `q ^ n`:

1. Dickson pairs (`Nearring.IsDicksonPair`), geometric exponent sums (`Nearring.dicksonExp`), their multiplicative factorization, prime-power divisibility (`Nearring.pow_dvd_dicksonExp_iff`), divisibility equivalence (`Nearring.dvd_dicksonExp_iff`), bijectivity modulo `n` (`Nearring.bijective_dicksonExp`), and inverse map `Nearring.dicksonLog` together with its coupling addition and negation laws.
2. Finite-field Frobenius identities derived from `Fintype.card F = q ^ n`, showing `q` is a power of `ringChar F` so `y ↦ y ^ (q ^ r)` is additive and periodic of period `n`.

**Main declarations**

- `Nearring.IsDicksonPair`, `Nearring.IsDicksonPair.coprime`, `Nearring.dicksonPair_three_two`, `Nearring.dicksonPair_two_one`: Dickson pair predicate, coprimality, and concrete witnesses.
- `Nearring.dicksonExp`, `Nearring.dicksonExp_mul`, `Nearring.sub_one_mul_dicksonExp`: geometric exponent sums, multiplicative factorization, and telescoping identity.
- `Nearring.pow_dvd_dicksonExp_iff`, `Nearring.pow_dvd_dicksonExp_iff_of_odd_or_four_dvd`, `Nearring.not_pow_dvd_dicksonExp_iff_three_two`, `Nearring.dvd_dicksonExp_iff`, `Nearring.bijective_dicksonExp`, `Nearring.dicksonExpEquiv`, `Nearring.dicksonLog`, `Nearring.dicksonLog_add_mul_pow`, `Nearring.dicksonLog_neg_mul_pow`: prime-power and modulo-`n` divisibility criteria, sharpness witness, bijection onto `ZMod n`, and coupling identities for `dicksonLog`.
- `Nearring.exists_eq_pow_ringChar_of_card_eq`, `Nearring.add_pow_pow_of_card_eq`, `Nearring.pow_pow_card_eq_self`, `Nearring.pow_pow_mul_eq_self`, `Nearring.pow_pow_mod_eq_pow_pow`: iterated Frobenius additivity and periodicity over finite fields of cardinality `q ^ n`.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Lidl & Niederreiter 1996](https://openalex.org/W2613956024), *Finite fields*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Clay 1992](https://openalex.org/W563145829), *Nearrings: Geneses and Applications*


### Distributive Nearrings and Classical Ring Ideals

`PaperLib.Algebra.Nearring.Distributive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/Distributive.lean) · 22 public theorems · 2 definitions · 321 lines

Algebraic theory of distributive nearrings (right nearrings satisfying left distributivity), their elementary right-side annihilation, negation, subtraction, and scalar-multiple identities, structural simplifications of left and two-sided nearring ideals under left distributivity, and equivalences with classical ring ideals, formalized under standard Lean axioms:

1. Distributive nearrings `(N, +, *)` (`DistributiveNearring`), canonical instances on non-unital associative rings (`NonUnitalRing.toDistributiveNearring`), binary direct products (`Prod.instDistributiveNearring`), and indexed direct products (`Pi.instDistributiveNearring`), together with the constructor `DistributiveNearring.ofLeftDistribClass` and the extension criterion `Nearring.exists_distributiveNearring_iff_leftDistribClass`.
2. Right-side algebraic identities (`DistributiveNearring.mul_add`, `DistributiveNearring.mul_zero`, `DistributiveNearring.mul_neg`, `DistributiveNearring.mul_sub`, `DistributiveNearring.mul_nsmul`, `DistributiveNearring.mul_zsmul`, `DistributiveNearring.add_mul_mul_add`), ideal status of the zero singleton (`DistributiveNearring.isLeftNSubgroup_singleton_zero`, `DistributiveNearring.isLeftIdeal_singleton_zero`, `DistributiveNearring.isIdeal_singleton_zero`), left and two-sided ideal characterizations without the explicit left-multiplier difference condition (`DistributiveNearring.isLeftIdeal_iff_isNormalAddSubgroup_and_isLeftNSubgroup`, `DistributiveNearring.isIdeal_iff_isNormalAddSubgroup_and_isLeftNSubgroup_and_isRightNSubgroup`), and positive and negative witnesses on nontrivial carriers (`Nearring.exists_distributiveNearring_int`, `Nearring.not_exists_distributiveNearring_leftConst_int`, `Nearring.not_exists_distributiveNearring_leftConst_int_prod`).
3. Bridges between nearring ideals and classical ring ideals: two-sided ideals in non-unital associative rings (`TwoSidedIdeal.isIdeal_coe`, `Nearring.isIdeal_iff_exists_twoSidedIdeal`) and left ideals in unital associative rings (`Ideal.isLeftIdeal_coe`, `Nearring.isLeftIdeal_iff_exists_ideal`).

**Main declarations**

- `DistributiveNearring`: class of distributive nearrings extending `Nearring` and `LeftDistribClass`.
- `NonUnitalRing.toDistributiveNearring`, `Prod.instDistributiveNearring`, `Pi.instDistributiveNearring`, `DistributiveNearring.ofLeftDistribClass`: canonical distributive nearring instances and constructor from `LeftDistribClass`.
- `Nearring.leftDistribClass_iff`, `Nearring.exists_distributiveNearring_iff_leftDistribClass`: characterizations of left distributivity and extension of a `Nearring` structure to `DistributiveNearring`.
- `DistributiveNearring.mul_add`, `DistributiveNearring.mul_zero`, `DistributiveNearring.mul_neg`, `DistributiveNearring.mul_sub`, `DistributiveNearring.mul_nsmul`, `DistributiveNearring.mul_zsmul`, `DistributiveNearring.add_mul_mul_add`: left-distributive algebraic, scalar-multiple, and four-term product identities.
- `DistributiveNearring.isLeftNSubgroup_singleton_zero`, `DistributiveNearring.isLeftIdeal_singleton_zero`, `DistributiveNearring.isIdeal_singleton_zero`: left `N`-subgroup, left ideal, and two-sided ideal structure of `{0}` in a distributive nearring.
- `DistributiveNearring.isLeftIdeal_iff_isNormalAddSubgroup_and_isLeftNSubgroup`, `DistributiveNearring.isIdeal_iff_isNormalAddSubgroup_and_isLeftNSubgroup_and_isRightNSubgroup`: characterizations of left and two-sided ideals in distributive nearrings via normal additive subgroups and one-sided `N`-subgroups.
- `Nearring.exists_distributiveNearring_int`, `Nearring.not_exists_distributiveNearring_leftConst_int`, `Nearring.not_exists_distributiveNearring_leftConst_int_prod`: positive and negative nontrivial witnesses for `DistributiveNearring`.
- `TwoSidedIdeal.isIdeal_coe`, `Nearring.isIdeal_iff_exists_twoSidedIdeal`, `Ideal.isLeftIdeal_coe`, `Nearring.isLeftIdeal_iff_exists_ideal`: compatibility equivalences between nearring ideals and classical two-sided and left ring ideals.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Clay 1992](https://openalex.org/W563145829), *Nearrings: Geneses and Applications*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Birkenmeier, Heatherly & Lee 1994](https://doi.org/10.1007/bf01299701), *Prime ideals and prime radicals in near-rings*


### Nearring Homomorphisms, Subnearrings, Unital Nearrings, and Congruence Quotients

`PaperLib.Algebra.Nearring.Hom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/Hom.lean) · 126 public theorems · 42 definitions · 1,215 lines

Structure-preserving morphisms, equivalences, bundled subnearrings, unital right nearrings, and congruence quotients for (right) nearrings:

1. The Laxton–Lockheart associativity criterion on additive groups equipped with a right-distributive multiplication (`RightDistribClass.zero_mul`, `RightDistribClass.neg_mul`, `Nearring.leftAssocAddSubgroup`, `Nearring.ofMulAssocOnAddGenerators`), reducing global associativity to left-associativity on an additive generating set without assuming `Semigroup`.
2. Bundled nearring homomorphisms `M →ₙᵣ N` (`NearringHom`, `NearringHomClass`), including the additive-cancellation constructor `NearringHom.mk'`, identity and composition laws, the zero nearring homomorphism `0 : M →ₙᵣ N` (`NearringHom.instZero`), and nearring equivalences `M ≃ₙᵣ N` (`NearringEquiv`, `NearringEquiv.ofBijective`).
3. Bundled subnearrings `Subnearring N`, induced nearring structure (`Subnearring.instNearring`), inclusion homomorphism (`Subnearring.subtype`), homomorphic image subnearring (`NearringHom.range`, `NearringHom.rangeRestrict`), and injective range equivalence (`NearringEquiv.ofInjective`).
4. Unital right nearrings (`UnitalNearring`), canonical instances on associative rings and direct products (`Ring.toUnitalNearring`, `Prod.instUnitalNearring`, `Pi.instUnitalNearring`), unital nearring homomorphisms `M →ₙᵣ₁ N` (`UnitalNearringHom`, `UnitalNearringHomClass`) and equivalences `M ≃ₙᵣ₁ N` (`UnitalNearringEquiv`), and initiality of `ℤ` via `k ↦ k • (1 : N)` (`UnitalNearring.intCastHom`, `UnitalNearring.eq_intCastHom`).
5. Congruence quotients on right-distributive carriers, nearrings, and unital nearrings via `RingCon` (`RingCon.instRightDistribClass`, `RingCon.instNearring`, `RingCon.instUnitalNearring`, `RingCon.nearringQuotientMk`, `RingCon.nearringLift`, `RingCon.unitalNearringQuotientMk`, `RingCon.unitalNearringLift`), together with kernel congruences and the first isomorphism equivalence (`NearringHom.ker`, `NearringHom.quotientKerEquivRange`).
6. Concrete benchmarks: the non-unital subnearring `Nearring.evenIntSubnearring` (`2ℤ ⊆ ℤ`) having no left multiplicative identity (`Nearring.not_exists_mul_one_evenIntSubnearring`), and the nontrivial non-identity doubling homomorphism `Nearring.leftConstDoubleHom` on `Nearring.LeftConst ℤ` witnessing `f 0 = 0` alongside `f ⟨1⟩ * 0 ≠ 0`.

**Main declarations**

- `RightDistribClass.zero_mul`, `RightDistribClass.neg_mul`, `Nearring.leftAssocAddSubgroup`, `Nearring.ofMulAssocOnAddGenerators`: Laxton–Lockheart associativity criterion on additive generators of a right-distributive additive group.
- `NearringHomClass`, `NearringHom` (`→ₙᵣ`), `NearringHom.mk'`, `NearringHom.id`, `NearringHom.comp`, `NearringHom.instZero`: bundled nearring homomorphisms and zero morphism.
- `NearringEquiv` (`≃ₙᵣ`), `NearringEquiv.refl`, `NearringEquiv.symm`, `NearringEquiv.trans`, `NearringEquiv.toNearringHom`, `NearringEquiv.ofBijective`: bundled nearring equivalences.
- `Subnearring`, `Subnearring.instNearring`, `Subnearring.subtype`, `NearringHom.range`, `NearringHom.rangeRestrict`, `NearringEquiv.ofInjective`: bundled subnearrings and range factorization.
- `UnitalNearring`, `Ring.toUnitalNearring`, `Prod.instUnitalNearring`, `Pi.instUnitalNearring`, `UnitalNearringHomClass`, `UnitalNearringHom` (`→ₙᵣ₁`), `UnitalNearring.intCastHom`, `UnitalNearring.eq_intCastHom`, `UnitalNearringEquiv` (`≃ₙᵣ₁`): unital right nearrings, morphisms, equivalences, and initiality of `ℤ`.
- `RingCon.instRightDistribClass`, `RingCon.instNearring`, `RingCon.instUnitalNearring`, `RingCon.nearringQuotientMk`, `RingCon.nearringLift`, `RingCon.unitalNearringQuotientMk`, `RingCon.unitalNearringLift`, `NearringHom.ker`, `NearringHom.quotientKerEquivRange`: congruence quotients and universal lifting for nearrings and unital nearrings.
- `Nearring.evenIntSubnearring`, `Nearring.not_exists_mul_one_evenIntSubnearring`, `Nearring.leftConstDoubleHom`, `Nearring.leftConstDoubleHom_one_mul_zero_ne_zero`: concrete non-unital and non-zero-symmetric benchmarks.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Clay 1992](https://openalex.org/W563145829), *Nearrings: Geneses and Applications*; [Berman & Silverman 1959](https://doi.org/10.2307/2309918), *Near-Rings*


### Normal Additive Subgroups and Nearring Ideals

`PaperLib.Algebra.Nearring.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/Ideal.lean) · 120 public theorems · 10 definitions · 1,118 lines

Theory of normal additive subgroup subsets and left, right, and two-sided ideals in (right) nearrings, formalized under standard Lean axioms:

1. Normal additive subgroup subsets (`PaperLib.Nearring.IsNormalAddSubgroup`) of a right nearring `N`, closed under `0`, addition, negation, and additive conjugation `n + s - n`, together with automatic normality under additive commutativity (`PaperLib.Nearring.isNormalAddSubgroup_of_addComm`), order isomorphism with bundled normal subgroups `{H : AddSubgroup N // H.Normal}` (`PaperLib.Nearring.normalAddSubgroupOrderIso`, `PaperLib.Nearring.IsAddSubgroupSet.isNormalAddSubgroup_iff_normal`, `PaperLib.Nearring.isNormalAddSubgroup_iff_exists_normal_addSubgroup`), and closure under binary, set-family, indexed, and bounded indexed intersections.
2. Left ideals (`PaperLib.Nearring.IsLeftIdeal`), right ideals (`PaperLib.Nearring.IsRightIdeal`), and two-sided ideals (`PaperLib.Nearring.IsIdeal`) of a right nearring `N` following the canonical Pilz–Meldrum–Clay definitions: left ideals require normal additive subgroup closure and the left-multiplier difference condition `n₁ * (n₂ + s) - n₁ * n₂ ∈ S` (without assuming `Set.univ * S ⊆ S` unless `N` is zero-symmetric, i.e. `∀ n : N, n * 0 = 0`), right ideals require normal additive subgroup closure and `S * Set.univ ⊆ S` (which automatically implies the right-multiplier difference law `(n₂ + s) * n₁ - n₂ * n₁ ∈ S` by right distributivity, `PaperLib.Nearring.IsRightIdeal.mul_add_right_sub_mul_mem`), and two-sided ideals combine both. Includes `{0}` and `Set.univ` ideal status, one-sided `N`-subgroup characterizations under zero-symmetry, two-sided decomposition equivalences, and closure under all four intersection forms.
3. Concrete non-examples and separating witnesses across `ℤ`, general left-constant nearrings `Nearring.LeftConst G` (where `{0}` is a two-sided ideal yet not a left `N`-subgroup for nontrivial `G`), `Nearring.LeftConst (ℤ × ℤ)` (`Nearring.leftConstFstZeroSet`, a proper nonzero two-sided ideal that is not a left `N`-subgroup), `ℤ × Nearring.LeftConst ℤ` (`Nearring.prodFstZeroSet`), and nontrivial non-distributive separating witnesses for right vs. left ideals and normal additive subgroups.

**Main definitions**

- `PaperLib.Nearring.IsNormalAddSubgroup`, `PaperLib.Nearring.normalAddSubgroupOrderIso`: normal additive subgroup subsets of a right nearring and their order isomorphism with `AddSubgroup.Normal`.
- `PaperLib.Nearring.IsIdeal`, `PaperLib.Nearring.IsLeftIdeal`, `PaperLib.Nearring.IsRightIdeal`: two-sided, left, and right ideals of a right nearring.

**Main results**

- `PaperLib.Nearring.isNormalAddSubgroup_of_addComm`, `PaperLib.Nearring.IsAddSubgroupSet.isNormalAddSubgroup_iff_normal`, `PaperLib.Nearring.isNormalAddSubgroup_iff_exists_normal_addSubgroup`: commutativity and bundled-normal-subgroup characterizations.
- `PaperLib.Nearring.IsRightIdeal.mul_add_right_sub_mul_mem`: automatic right-multiplier difference closure for right ideals in a right nearring.
- `PaperLib.Nearring.IsLeftIdeal.isLeftNSubgroup`, `PaperLib.Nearring.IsIdeal.isLeftNSubgroup`, `PaperLib.Nearring.isIdeal_iff_isLeftIdeal_and_isRightIdeal`, `PaperLib.Nearring.isLeftIdeal_iff_isNormalAddSubgroup_and_isLeftNSubgroup_and_mul_add_sub`, `PaperLib.Nearring.isRightIdeal_iff_isNormalAddSubgroup_and_isRightNSubgroup`: structural characterizations of two-sided, left, and right nearring ideals and zero-symmetric absorption.
- `PaperLib.Nearring.isIdeal_singleton_zero`, `PaperLib.Nearring.isLeftIdeal_singleton_zero`, `PaperLib.Nearring.isRightIdeal_singleton_zero`: `{0}` is a left, right, and two-sided ideal in every right nearring.
- `PaperLib.Nearring.isIdeal_and_not_isLeftNSubgroup_singleton_zero_leftConst`, `PaperLib.Nearring.isIdeal_and_not_isLeftNSubgroup_leftConstFstZeroSet`, `PaperLib.Nearring.exists_isIdeal_not_isLeftNSubgroup`, `PaperLib.Nearring.exists_isRightIdeal_not_isLeftIdeal`, `PaperLib.Nearring.exists_isLeftIdeal_not_isRightIdeal`, `PaperLib.Nearring.exists_isNormalAddSubgroup_not_isLeftIdeal_not_isRightIdeal`: concrete separating witnesses on nontrivial non-distributive right nearrings.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Clay 1992](https://openalex.org/W563145829), *Nearrings: Geneses and Applications*; [Birkenmeier, Heatherly & Lee 1994](https://doi.org/10.1007/bf01299701), *Prime ideals and prime radicals in near-rings*


### Left Near Algebras, Null Elements, and Affine-Operator Models

`PaperLib.Algebra.Nearring.LeftNearAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/LeftNearAlgebra.lean) · 91 public theorems · 15 definitions · 815 lines

This module establishes the algebraic theory of **left near algebras** $(V, +, \cdot)$ over a semiring `R`—associative unital monoids on an `R`-module whose underlying additive group is abelian, satisfying left distributivity $x (y + z) = x y + x z$ and left scalar homogeneity $x (r \cdot y) = r \cdot (x y)$ without assuming right distributivity or right homogeneity—together with right-absorbing null elements, null-shifted unit groups, multiplication-opposite right nearrings, and canonical affine-product and endomorphism-pair models:

1. **Left near algebras and opposite right nearrings (`\label{def:lna-left-near-algebra}`)**: `LeftNearAlgebra R V`, the canonical bridge `Algebra.toLeftNearAlgebra` from associative unital algebras over commutative semirings, the opposite-multiplication right nearring bridge `LeftNearAlgebra.mulOppositeNearring` (`Nearring Vᵐᵒᵖ`), unconditional left-algebraic laws (`LeftNearAlgebra.mul_add`, `LeftNearAlgebra.mul_smul`, `LeftNearAlgebra.mul_zero`, `LeftNearAlgebra.mul_neg`, `LeftNearAlgebra.mul_sub`), and right-absorbing null elements `LeftNearAlgebra.IsNull` (`x * f = f` for all `x`) with closure under scalar multiplication and negation and non-invertibility on nontrivial carriers.
2. **Null-shifted units (`\label{prop:lna-null-shift-units}`)**: For any null element `f`, `1 + f` is a two-sided unit with inverse `1 - f` (`unitOneAddOfIsNull`), and for any unit `x : Vˣ`, `x + f` is a two-sided unit with inverse `(1 - f) * x⁻¹` (`unitAddOfIsNull`, `isUnit_add_of_isUnit_of_isNull`).
3. **Affine-product and endomorphism-pair models (`\label{prop:lna-affine-and-end-models}`)**:
- `LeftNearAlgebra.AffineProd R V` with `(α, a) * (β, b) = (β * α, β • a + b)`, its affine evaluation action `AffineProd.eval`, unit/null characterizations, equivalence of non-invertibility and nullity over division rings, and non-right-distributivity over `ℝ`.
- `LeftNearAlgebra.Pair L` with `(A₁, A₂) * (B₁, B₂) = (A₁ * B₁, A₂ * B₁ + B₂)`, unit/null characterizations, and the rank-1 projection witness `LeftNearAlgebra.projFstEnd` on `Fin 2 → ℝ` showing that non-invertible elements need not be null and right distributivity fails.

**Main declarations**

- `LeftNearAlgebra`, `Algebra.toLeftNearAlgebra`, `LeftNearAlgebra.mulOppositeNearring`, `LeftNearAlgebra.mul_add`, `LeftNearAlgebra.mul_smul`, `LeftNearAlgebra.mul_zero`, `LeftNearAlgebra.mul_neg`, `LeftNearAlgebra.mul_sub`, `LeftNearAlgebra.IsNull`, `LeftNearAlgebra.isNull_def`, `LeftNearAlgebra.isNull_iff`, `LeftNearAlgebra.IsNull.mul_eq`, `LeftNearAlgebra.isNull_zero`, `LeftNearAlgebra.IsNull.smul`, `LeftNearAlgebra.IsNull.neg`, `LeftNearAlgebra.IsNull.not_isUnit`.
- `LeftNearAlgebra.unitOneAddOfIsNull`, `LeftNearAlgebra.coe_unitOneAddOfIsNull`, `LeftNearAlgebra.coe_inv_unitOneAddOfIsNull`, `LeftNearAlgebra.isUnit_one_add_of_isNull`, `LeftNearAlgebra.unitAddOfIsNull`, `LeftNearAlgebra.coe_unitAddOfIsNull`, `LeftNearAlgebra.coe_inv_unitAddOfIsNull`, `LeftNearAlgebra.isUnit_add_of_isUnit_of_isNull`, `LeftNearAlgebra.mul_inv_add_of_isNull`, `LeftNearAlgebra.inv_mul_add_of_isNull`, `LeftNearAlgebra.coe_inv_eq_of_coe_eq_add_of_isNull`.
- `LeftNearAlgebra.AffineProd`, `LeftNearAlgebra.AffineProd.equiv`, `LeftNearAlgebra.AffineProd.linearEquiv`, `LeftNearAlgebra.AffineProd.eval`, `LeftNearAlgebra.AffineProd.eval_mul`, `LeftNearAlgebra.AffineProd.unit`, `LeftNearAlgebra.AffineProd.isUnit_iff_isUnit_fst`, `LeftNearAlgebra.AffineProd.isNull_iff_fst_eq_zero`, `LeftNearAlgebra.AffineProd.not_isUnit_iff_isNull`, `LeftNearAlgebra.AffineProd.not_rightDistribClass_real`.
- `LeftNearAlgebra.Pair`, `LeftNearAlgebra.Pair.equiv`, `LeftNearAlgebra.Pair.linearEquiv`, `LeftNearAlgebra.Pair.unit`, `LeftNearAlgebra.Pair.isUnit_iff_isUnit_fst`, `LeftNearAlgebra.Pair.isNull_iff_fst_eq_zero`, `LeftNearAlgebra.projFstEnd`, `LeftNearAlgebra.Pair.exists_not_isUnit_not_isNull`, `LeftNearAlgebra.Pair.not_rightDistribClass_endFinTwo`.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Prasad, Kedukodi, Panackal & Satyanarayana 2016](https://doi.org/10.1142/10375), *Nearrings, Nearfields and Related Topics*; [Brown 1968](https://doi.org/10.1215/ijm/1256054213), *Near algebras*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Clay 1992](https://openalex.org/W563145829), *Nearrings: Geneses and Applications*


### Quasi-Ideals and Bi-Ideals of Nearrings

`PaperLib.Algebra.Nearring.QuasiIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/QuasiIdeal.lean) · 57 public theorems · 2 definitions · 449 lines

Theory of quasi-ideals and bi-ideals in (right) nearrings, formalized under standard Lean axioms, unifying one-sided `N`-subgroups and one-sided or two-sided nearring ideals inside a hierarchy of additive subgroup subsets closed under arbitrary and finite intersections:

1. Quasi-ideals (`Nearring.IsQuasiIdeal`) of a right nearring `N`, defined as additive subgroup subsets `Q ⊆ N` satisfying `(Q * Set.univ) ∩ (Set.univ * Q) ⊆ Q`, together with elementwise characterization (`Nearring.isQuasiIdeal_iff_forall`), unconditional containment of left/right `N`-subgroups (`Nearring.IsLeftNSubgroup.isQuasiIdeal`, `Nearring.IsRightNSubgroup.isQuasiIdeal`), right ideals (`PaperLib.Nearring.IsRightIdeal.isQuasiIdeal`), and two-sided ideals (`PaperLib.Nearring.IsIdeal.isQuasiIdeal`), containment of left ideals in zero-symmetric right nearrings (`∀ n : N, n * 0 = 0`, `PaperLib.Nearring.IsLeftIdeal.isQuasiIdeal`), and closure under binary, set-family, indexed, bounded indexed, and `Finset`-indexed intersections.
2. Bi-ideals (`Nearring.IsBiIdeal`) of a right nearring `N`, defined as additive subgroup subsets `B ⊆ N` satisfying `B * Set.univ * B ⊆ B`, together with elementwise characterization (`Nearring.isBiIdeal_iff_forall`), the implication `Nearring.IsQuasiIdeal.isBiIdeal` and induced hierarchy from `N`-subgroups and right/two-sided ideals (and from left ideals under zero-symmetry `∀ n : N, n * 0 = 0`), and closure under arbitrary (`sInter`, `iInter`, `biInter`) and finite (`inter`, `Finset`-indexed `biInter`) intersections.
3. Non-tautology non-examples (`∅`, `{0, 1} ⊆ ℤ`) and proper, nonzero witnesses on `ℤ`, `Nearring.LeftConst (ℤ × ℤ)` (`Nearring.leftConstFstZeroSet`), and `ℤ × Nearring.LeftConst ℤ` (`Nearring.prodFstZeroSet`).

**Main declarations**

- `Nearring.IsQuasiIdeal`, `Nearring.isQuasiIdeal_iff`, `Nearring.isQuasiIdeal_iff_forall`: quasi-ideals of a right nearring and their set-level and elementwise characterizations.
- `Nearring.IsLeftNSubgroup.isQuasiIdeal`, `Nearring.IsRightNSubgroup.isQuasiIdeal`, `PaperLib.Nearring.IsLeftIdeal.isQuasiIdeal`, `PaperLib.Nearring.IsRightIdeal.isQuasiIdeal`, `PaperLib.Nearring.IsIdeal.isQuasiIdeal`: containment of one-sided `N`-subgroups and right/two-sided ideals in quasi-ideals, and of left ideals under zero-symmetry.
- `Nearring.IsQuasiIdeal.inter`, `Nearring.isQuasiIdeal_sInter`, `Nearring.isQuasiIdeal_iInter`, `Nearring.isQuasiIdeal_biInter`, `Nearring.isQuasiIdeal_biInter_finset`: binary, arbitrary, and finite intersection stability for quasi-ideals.
- `Nearring.IsBiIdeal`, `Nearring.isBiIdeal_iff`, `Nearring.isBiIdeal_iff_forall`: bi-ideals of a right nearring and their set-level and elementwise characterizations.
- `Nearring.IsQuasiIdeal.isBiIdeal`, `Nearring.IsLeftNSubgroup.isBiIdeal`, `Nearring.IsRightNSubgroup.isBiIdeal`, `PaperLib.Nearring.IsLeftIdeal.isBiIdeal`, `PaperLib.Nearring.IsRightIdeal.isBiIdeal`, `PaperLib.Nearring.IsIdeal.isBiIdeal`: hierarchy from quasi-ideals, `N`-subgroups, and ideals (with zero-symmetry for left ideals) to bi-ideals.
- `Nearring.isBiIdeal_sInter`, `Nearring.isBiIdeal_iInter`, `Nearring.isBiIdeal_biInter`, `Nearring.IsBiIdeal.inter`, `Nearring.isBiIdeal_biInter_finset`: arbitrary and finite intersection stability for bi-ideals.
- `Nearring.exists_nontrivial_isQuasiIdeal`, `Nearring.exists_nontrivial_isBiIdeal`: proper, nonzero witnesses on nontrivial non-distributive right nearrings.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Clay 1992](https://openalex.org/W563145829), *Nearrings: Geneses and Applications*; [Birkenmeier, Heatherly & Lee 1994](https://doi.org/10.1007/bf01299701), *Prime ideals and prime radicals in near-rings*


### Regular and $P$-Regular Nearrings

`PaperLib.Algebra.Nearring.Regular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Nearring/Regular.lean) · 38 public theorems · 5 definitions · 389 lines

Theory of von Neumann regular right nearrings and $P$-regular right nearrings modulo an arbitrary subset $P \subseteq N$:

1. Regular right nearrings (`Nearring.IsRegular`), witnessing the existence of `y : N` satisfying `x * y * x = x` for every `x : N` (`Nearring.IsRegular.witness`, `Nearring.IsRegular.witness_spec`), together with regularity of every division ring (`Nearring.isRegular_of_divisionRing`) and `ZMod 2` (`Nearring.isRegular_zmod_two`), and non-regularity of `ℤ` (`Nearring.not_isRegular_int`) and the non-distributive product nearring `ℤ × Nearring.LeftConst ℤ` (`Nearring.not_isRegular_int_prod_leftConst`).
2. $P$-regular right nearrings (`Nearring.IsPRegular`), witnessing `x * y * x - x ∈ P` for every `x : N` (`Nearring.IsPRegular.witness`, `Nearring.IsPRegular.witness_spec`), additive decomposition formulas and bidirectional equivalences (`Nearring.mul_sub_self_eq_iff_eq_neg_add`, `Nearring.IsPRegular.exists_mem_and_mul_sub_eq`, `Nearring.isPRegular_iff_exists_mem_and_mul_sub_eq`, `Nearring.IsPRegular.exists_eq_neg_add_mul_self`, `Nearring.isPRegular_iff_exists_eq_neg_add_mul_self`, `Nearring.IsPRegular.exists_mem_and_eq_add_mul_self`, `Nearring.IsAddSubgroupSet.isPRegular_iff_exists_eq_add_mul_self`), monotonicity in `P` (`Nearring.IsPRegular.mono`), equivalence between `{0}`-regularity and regularity (`Nearring.isPRegular_singleton_zero_iff_isRegular`), `{0}`-regularity of division rings (`Nearring.isPRegular_singleton_zero_of_divisionRing`), and the left-identity criterion for right $N$-subgroups (`Nearring.isPRegular_of_one_mem_of_isRightNSubgroup`).
3. Concrete separating witnesses across `{0}`, `2ℤ`, and `4ℤ` in `ℤ` (`Nearring.not_isPRegular_singleton_zero_int`, `Nearring.isPRegular_zmultiples_two_int`, `Nearring.not_isPRegular_zmultiples_four_int`) and the proper, nonzero two-sided ideal `Nearring.prodFstEvenSet` on the non-distributive, non-regular nearring `ℤ × Nearring.LeftConst ℤ` (`Nearring.isIdeal_prodFstEvenSet`, `Nearring.isPRegular_prodFstEvenSet`, `Nearring.exists_nontrivial_isPRegular`).

**Main declarations**

- `Nearring.IsRegular`, `Nearring.IsRegular.witness`, `Nearring.IsRegular.witness_spec`: regular right nearrings and chosen regularity witnesses.
- `Nearring.isRegular_of_divisionRing`, `Nearring.isRegular_zmod_two`, `Nearring.not_isRegular_int`, `Nearring.not_isRegular_int_prod_leftConst`: positive and negative regularity witnesses on division rings, `ZMod 2`, `ℤ`, and `ℤ × Nearring.LeftConst ℤ`.
- `Nearring.IsPRegular`, `Nearring.IsPRegular.witness`, `Nearring.IsPRegular.witness_spec`: $P$-regular right nearrings and chosen $P$-regularity witnesses.
- `Nearring.mul_sub_self_eq_iff_eq_neg_add`, `Nearring.IsPRegular.exists_mem_and_mul_sub_eq`, `Nearring.isPRegular_iff_exists_mem_and_mul_sub_eq`, `Nearring.IsPRegular.exists_eq_neg_add_mul_self`, `Nearring.isPRegular_iff_exists_eq_neg_add_mul_self`, `Nearring.IsPRegular.exists_mem_and_eq_add_mul_self`, `Nearring.IsAddSubgroupSet.isPRegular_iff_exists_eq_add_mul_self`: additive decompositions and two-way equivalences for $P$-regular nearrings.
- `Nearring.IsPRegular.mono`, `Nearring.isPRegular_singleton_zero_iff_isRegular`, `Nearring.isPRegular_singleton_zero_of_divisionRing`, `Nearring.isPRegular_of_one_mem_of_isRightNSubgroup`: monotonicity, `{0}`-regularity equivalence, division-ring specialization, and left-identity $P$-regularity criterion.
- `Nearring.not_isPRegular_singleton_zero_int`, `Nearring.isPRegular_zmultiples_two_int`, `Nearring.not_isPRegular_zmultiples_four_int`, `Nearring.prodFstEvenSet`, `Nearring.isIdeal_prodFstEvenSet`, `Nearring.isPRegular_prodFstEvenSet`, `Nearring.exists_nontrivial_isPRegular`: concrete $P$-regularity and non-$P$-regularity witnesses on `ℤ` and `ℤ × Nearring.LeftConst ℤ`.

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings - The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Mason 1980](https://doi.org/10.1017/s0013091500003564), *Strongly regular near-rings*; [Reddy & Murty 1984](https://doi.org/10.1017/s0013091500022136), *On strongly regular near-rings*


