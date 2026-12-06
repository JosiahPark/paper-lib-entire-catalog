# Schur Ring

Area `PaperLib.Algebra.SchurRing` of DeepMind's PaperLib: 7 modules, 414 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abelian` | 18 | Schur Rings over Abelian Groups and the Infinite Cyclic Group |
| `Basic` | 118 | Schur Rings over Finite Groups |
| `BasicExt` | 45 | Schur Rings: Schur--Wielandt Principle, Characterization, and Quotients |
| `CayleyAut` | 52 | Basic Cayley Digraphs, Muzychuk–Ponomarenko Duality, and Weisfeiler's GRR Criterion |
| `Defs` | 116 | Schur Rings: Operations on Group Algebras and Core Definitions |
| `Stabilizer` | 10 | Schur Rings: Left Stabilizers of Finite Subsets and Group-Algebra Elements |
| `Traditional` | 55 | Schur Rings: Traditional Constructions and Wedge Products |

### Schur Rings over Abelian Groups and the Infinite Cyclic Group

`PaperLib.Algebra.SchurRing.Abelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SchurRing/Abelian.lean) · 18 public theorems · 2 definitions · 893 lines

This module develops the theory of Schur rings over abelian groups and infinite cyclic groups over a field `F` of characteristic `0`.

**Main declarations**

- `Algebra.SchurRing.isASet_zpow_image_of_frobeniusMap`: invariance of finite `A`-sets under injective Frobenius maps.
- `Algebra.SchurRing.frobeniusMap_prime_mem`, `Algebra.SchurRing.frobeniusMap_prime_mem_of_pow_eq_one`, `Algebra.SchurRing.frobeniusMap_mem`, `Algebra.SchurRing.frobeniusMap_mem_of_torsionFree`: the Schur--BBHMT multiplier (Frobenius) theorem for abelian groups in characteristic `0`.
- `Algebra.SchurRing.isASet_zpow_image_of_coprime`, `Algebra.SchurRing.isASet_image_zpow_of_coprime`, `Algebra.SchurRing.isASet_zpow_image_of_torsionFree`, `Algebra.SchurRing.isASet_image_zpow_of_torsionFree`: closure of finite `A`-sets under coprime (and nonzero torsion-free) power maps.
- `Algebra.SchurRing.isASubgroup_torsion`, `Algebra.SchurRing.isASubgroup_torsion_of_exponent_ne_zero`: the torsion subgroup of an abelian group of finite torsion exponent is an `A`-subgroup.
- `Algebra.SchurRing.schurRing_multiplicativeInt_dichotomy`, `Algebra.SchurRing.schurRing_infiniteCyclic_mem_dichotomy`, `Algebra.SchurRing.schurRing_infiniteCyclic_dichotomy`, `Algebra.SchurRing.basicSet_zpow_or_inv_of_infiniteCyclic`, `Algebra.SchurRing.basicSet_zpow_eq_singleton_of_infiniteCyclic`, `Algebra.SchurRing.basicSet_zpow_eq_pair_of_infiniteCyclic`, `Algebra.SchurRing.isASet_zpow_pair_of_infiniteCyclic`: classification of Schur rings over infinite cyclic groups as either discrete or symmetric.

**Literature-linked results**

- *theorem, exact match* — Schur rings over abelian and infinite cyclic groups in characteristic 0, Frobenius power-map invariance of A-sets, torsion A-subgroups, and the multiplicative ℤ-dichotomy. (18 declarations; Wielandt 1964; Leung & Man 1996; Leung & Man 1998; Bastian, Brewer, Humphries et al. 2019)

**Sources**: Wielandt 1964, *Finite Permutation Groups*; [Curtis & Reiner 2006](https://doi.org/10.1090/chel/356), *Representation Theory of Finite Groups and Associative Algebras*; [Leung & Man 1996](https://doi.org/10.1006/jabr.1996.0220), *On Schur Rings over Cyclic Groups, II*; [Leung & Man 1998](https://doi.org/10.1007/bf02773471), *On Schur rings over cyclic groups*; [Bastian, Brewer, Humphries et al. 2019](https://doi.org/10.1007/s10468-019-09859-7), *On Schur Rings over Infinite Groups*


### Schur Rings over Finite Groups

`PaperLib.Algebra.SchurRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SchurRing/Basic.lean) · 118 public theorems · 17 definitions · 1,338 lines

Flags: 1 formalization caveat

This module develops the foundational algebraic theory of **Schur rings** (or **S-rings**) over a finite group `Γ`, realized as unital `ℤ`-subrings of the integral group ring `MonoidAlgebra ℤ Γ` spanned over `ℤ` by the simple quantities of an inversion-closed partition of `Γ` containing `{1}`.

**Main declarations**

- `SchurRing.simpleQuantity`, `SchurRing.groupInv`, `SchurRing.levelSet`: simple quantities, group-ring inversion, and Schur–Wielandt level-set elements.
- `SchurRing`, `SchurRing.basicSets`, `SchurRing.basicElements`, `SchurRing.rank`: Schur rings, intrinsic canonical basic partition, basis elements `𝓑[S]`, and rank.
- `SchurRing.mem_iff_const_on_basicSets`, `SchurRing.simpleQuantity_mem_iff`, `SchurRing.linearIndependent_simpleQuantity_basicSets`, `SchurRing.existsUnique_zsmul_basicSets`: blockwise constancy, simple-quantity union decomposition, and unique integer coordinates.
- `SchurRing.IsIsolated`, `SchurRing.isolatedSubgroup`, `SchurRing.IsTrivial`, `SchurRing.isTrivial_of_closure_eq_top`, `SchurRing.mem_basicElements_or_isolated_of_pair`, `SchurRing.isolated_or_pair_mem_basicElements_of_triple`: isolated elements and pair/triple basis dichotomies.
- `SchurRing.structConst`, `SchurRing.coeff_mul_simpleQuantity`, `SchurRing.mul_simpleQuantity_eq_finsum`: structure constants and convolution product expansion.
- `SchurRing.levelSet_mem`, `SchurRing.ofLevelSetClosed`: the Schur–Wielandt principle and level-set subring constructor.
- `SchurRing.instCompleteLattice`, `SchurRing.le_iff_basicSets_refines`, `SchurRing.isTrivial_iff_eq_top`, `SchurRing.closure`, `SchurRing.ofElement`, `SchurRing.ofSet`: complete lattice structure, partition-refinement duality, and generated Schur rings `⟨⟨C⟩⟩`.
- `SchurRing.ofMulAutSubgroup`, `SchurRing.conjClasses`, `SchurRing.bot_lt_conjClasses_dihedralGroup_three`, `SchurRing.conjClasses_lt_top_dihedralGroup_three`: automorphism-orbit and conjugacy-class Schur rings and strict lattice separation on `DihedralGroup 3`.

**Literature-linked results**

- *theorem, exact match* — Integral Schur rings over finite groups, simple quantities, inversion-closed basic-set partitions, structure constants, closure, and automorphism-orbit Schur rings. (118 declarations; Wielandt 1964; Muzychuk & Ponomarenko 2009; Tamaschke 1962)

**Sources**: Wielandt 1964, *Finite Permutation Groups*; [Curtis & Reiner 2006](https://doi.org/10.1090/chel/356), *Representation Theory of Finite Groups and Associative Algebras*; [Muzychuk & Ponomarenko 2009](https://doi.org/10.1016/j.ejc.2008.11.006), *Schur rings*; [Tamaschke 1962](https://doi.org/10.1007/bf01162390), *Zur Theorie der Permutationsgruppen mit regulärer Untergruppe. I*


### Schur Rings: Schur--Wielandt Principle, Characterization, and Quotients

`PaperLib.Algebra.SchurRing.BasicExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SchurRing/BasicExt.lean) · 45 public theorems · 6 definitions · 1,172 lines

This module develops the core structural theory of Schur rings (`SchurRing F G`) over an arbitrary group `G` and field `F`.

**Main declarations**

- `SchurRing.isASet_coeff_eq`, `SchurRing.isASet_support`: the Schur--Wielandt principle.
- `SchurRing.support_simpleQuantity_mul_eq`, `SchurRing.isASet_mul_finset`, `SchurRing.isASet_mul_set`: pointwise products of `A`-sets in characteristic `0`.
- `SchurRing.mul_left_mem_basicSets_of_singleton`, `SchurRing.mul_right_mem_basicSets_of_singleton`, `SchurRing.basicSet_mul_left_of_singleton`, `SchurRing.basicSet_mul_right_of_singleton`, `SchurRing.singleton_mul_mem_basicSets`, `SchurRing.singleton_inv_mem_basicSets`, `SchurRing.singleton_zpow_mem_basicSets`, `SchurRing.singletonSubgroup`, `SchurRing.isASubgroup_singletonSubgroup`, `SchurRing.mem_restrict_singletonSubgroup`: translation by singleton basic sets and the singleton `A`-subgroup.
- `SchurRing.ofSubalgebra`, `SchurRing.ofSubalgebra_toSubalgebra`, `SchurRing.mem_ofSubalgebra_iff`, `SchurRing.mem_basicSets_iff_minimal_support`, `SchurRing.exists_schurRing_toSubalgebra_eq_iff`, `SchurRing.exists_schurRing_eq_of_span_iff`: the Wielandt--BBHMT characterization of Schur rings.
- `SchurRing.isASubgroup_closure_support`, `SchurRing.isASubgroup_closure_of_isASet`, `SchurRing.isASubgroup_zpowers_of_singleton`: `A`-subgroups generated by supports, `A`-sets, and singleton basic elements.
- `SchurRing.exists_pos_mapDomain_simpleQuantity_eq`, `SchurRing.mapOfSurjective`, `SchurRing.mem_mapOfSurjective_basicSets_iff`, `SchurRing.mapOfSurjective_basicSet_coe`, `SchurRing.mem_mapOfSurjective_iff`, `SchurRing.isASet_comap_of_mapOfSurjective`, `SchurRing.isASubgroup_comap_of_mapOfSurjective`, `SchurRing.isASet_image_of_mapOfSurjective`, `SchurRing.isASubgroup_map_of_mapOfSurjective`, `SchurRing.map`, `SchurRing.quotient`: homomorphic images and quotient Schur rings in characteristic `0`.

**Literature-linked results**

- *theorem, exact match* — Schur–Wielandt level-set and support principle over arbitrary fields, singleton basic-set translation invariance, subgroup of singletons, and quotient Schur rings. (45 declarations; Wielandt 1964; Muzychuk & Ponomarenko 2009; Bastian, Brewer, Humphries et al. 2019)

**Sources**: Wielandt 1964, *Finite Permutation Groups*; [Curtis & Reiner 2006](https://doi.org/10.1090/chel/356), *Representation Theory of Finite Groups and Associative Algebras*; [Muzychuk & Ponomarenko 2009](https://doi.org/10.1016/j.ejc.2008.11.006), *Schur rings*; [Bastian, Brewer, Humphries et al. 2019](https://doi.org/10.1007/s10468-019-09859-7), *On Schur Rings over Infinite Groups*


### Basic Cayley Digraphs, Muzychuk–Ponomarenko Duality, and Weisfeiler's GRR Criterion

`PaperLib.Algebra.SchurRing.CayleyAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SchurRing/CayleyAut.lean) · 52 public theorems · 13 definitions · 672 lines

This module connects the algebraic theory of Schur rings over a finite group `Γ` to Cayley digraphs, two-step directed walk enumeration, permutation automorphism groups, and graphical regular representations (GRRs):

1. **Basic Cayley digraphs and walk-count interpretation of structure constants**: `SchurRing.basicCayleyDigraph`, the two-step walk bijection `SchurRing.twoStepWalkEquiv`, the general convolution walk-count formula `SchurRing.ncard_twoStepWalk_eq_coeff_mul_simpleQuantity`, and the structure-constant specialization `SchurRing.ncard_twoStepWalk_eq_structConst`.
2. **Permutation automorphism groups and regular left translations**: permutation automorphism subgroups `SchurRing.cayleyDigraphAut`, `SchurRing.cayleySimpleGraphAut`, and `SchurRing.autGroup`, canonical group isomorphisms with bundled relation/graph automorphisms (`SchurRing.cayleyDigraphAutMulEquiv`, `SchurRing.cayleySimpleGraphAutMulEquiv`), undirected-to-directed comparison identities, and the simply transitive left regular permutation subgroup `SchurRing.leftMulSubgroup`.
3. **Muzychuk–Ponomarenko automorphism duality**: antitonicity of `SchurRing.autGroup`, the permutation-invariant Schur ring `SchurRing.ofPerm`, the Galois polarity `SchurRing.le_ofPerm_iff_mem_autGroup`, and the duality theorems `SchurRing.cayleyDigraphAut_eq_autGroup_ofSet` and `SchurRing.cayleySimpleGraphAut_eq_autGroup_ofSet`.
4. **Automorphisms of `⊤` / `⊥`, Weisfeiler's GRR criterion, and witnesses**: `SchurRing.autGroup_top`, `SchurRing.autGroup_bot`, Weisfeiler's sufficient criterion `SchurRing.isGRR_mulCayley_of_isTrivial_ofSet`, a non-abelian `12`-vertex positive witness on `DihedralGroup 6` (`SchurRing.isTrivial_ofSet_dihedralSixGRRSet`), and a sharpness witness on `Multiplicative (ZMod 3)` (`SchurRing.exists_isTrivial_ofSet_not_isGRR_of_not_symm`) showing that symmetry `C⁻¹ = C` cannot be dropped for `SimpleGraph.mulCayley C`.

**Main declarations**

- `SchurRing.basicCayleyDigraph`, `SchurRing.twoStepWalkEquiv`, `SchurRing.ncard_twoStepWalk_eq_coeff_mul_simpleQuantity`, `SchurRing.ncard_twoStepWalk_eq_structConst`: basic Cayley digraphs and two-step walk enumeration.
- `SchurRing.cayleyDigraphAut`, `SchurRing.cayleyDigraphAutMulEquiv`, `SchurRing.cayleySimpleGraphAut`, `SchurRing.cayleySimpleGraphAutMulEquiv`, `SchurRing.cayleySimpleGraphAut_eq_cayleyDigraphAut_symmCore`, `SchurRing.cayleySimpleGraphAut_eq_cayleyDigraphAut`, `SchurRing.autGroup`, `SchurRing.leftMulPermHom`, `SchurRing.leftMulSubgroup`, `SchurRing.leftMulSubgroupMulEquiv`, `SchurRing.instIsSimplyTransitiveLeftMulSubgroup`: automorphism subgroups and regular left translations.
- `SchurRing.autGroup_le_cayleyDigraphAut_of_simpleQuantity_mem`, `SchurRing.autGroup_anti`, `SchurRing.ofPerm`, `SchurRing.mem_cayleyDigraphAut_iff_simpleQuantity_mem_ofPerm`, `SchurRing.le_ofPerm_iff_mem_autGroup`, `SchurRing.cayleyDigraphAut_eq_autGroup_ofSet`, `SchurRing.cayleyDigraphIsoAutGroupMulEquiv`, `SchurRing.cayleySimpleGraphAut_eq_autGroup_ofSet`, `SchurRing.cayleySimpleGraphIsoAutGroupMulEquiv`: Muzychuk–Ponomarenko duality.
- `SchurRing.autGroup_top`, `SchurRing.autGroup_bot`, `SchurRing.autGroup_eq_leftMulSubgroup_of_isTrivial`, `SchurRing.cayleyDigraphAut_eq_leftMulSubgroup_of_isTrivial_ofSet`, `SchurRing.cayleySimpleGraphAut_eq_leftMulSubgroup_of_isTrivial_ofSet`, `SchurRing.isGRR_mulCayley_of_isTrivial_ofSet`, `SchurRing.isGRR_mulCayley_of_isTrivial_ofSet_union_inv`, `SchurRing.isTrivial_ofSet_dihedralSixGRRSet`, `SchurRing.exists_isTrivial_ofSet_not_isGRR_of_not_symm`: Weisfeiler's GRR criterion and positive/sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Basic Cayley digraphs, two-step walk enumeration via structure constants, Muzychuk–Ponomarenko automorphism-group duality, and Weisfeiler's GRR criterion. (52 declarations; Muzychuk & Ponomarenko 2009; Weisfeiler 1976; Wielandt 1964)

**Sources**: Wielandt 1964, *Finite Permutation Groups*; [Weisfeiler 1976](https://doi.org/10.1007/bfb0089374), *On Construction and Identification of Graphs*; [Muzychuk & Ponomarenko 2009](https://doi.org/10.1016/j.ejc.2008.11.006), *Schur rings*


### Schur Rings: Operations on Group Algebras and Core Definitions

`PaperLib.Algebra.SchurRing.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SchurRing/Defs.lean) · 116 public theorems · 14 definitions · 1,007 lines

Flags: 1 formalization caveat

This module develops the foundational operations on monoid and group algebras `MonoidAlgebra F G` and defines Schur rings (`SchurRing F G`) over an arbitrary group `G` and field `F`.

**Main declarations**

- `SchurRing.simpleQuantity`, `SchurRing.simpleQuantity_def`, `SchurRing.coeff_simpleQuantity`, `SchurRing.coeff_simpleQuantity_of_mem`, `SchurRing.coeff_simpleQuantity_of_notMem`, `SchurRing.support_simpleQuantity`, `SchurRing.simpleQuantity_union_of_disjoint`, `SchurRing.simpleQuantity_sdiff`, `SchurRing.simpleQuantity_mul_coeff`, `SchurRing.simpleQuantity_injective`: simple quantities `\underline{D} \in F[G]`.
- `SchurRing.dual`, `SchurRing.dual_def`, `SchurRing.mem_dual`, `SchurRing.dual_dual`, `SchurRing.card_dual`: pointwise inversion on `Finset G`.
- `SchurRing.invMap`, `SchurRing.invMap_def`, `SchurRing.coeff_invMap`, `SchurRing.invMap_simpleQuantity`, `SchurRing.invMap_mul`, `SchurRing.support_invMap`: the involution `\alpha^*` on `F[G]` induced by `g ↦ g⁻¹`.
- `SchurRing.hadamard`, `SchurRing.hadamard_def`, `SchurRing.coeff_hadamard`, `SchurRing.hadamard_simpleQuantity`, `SchurRing.support_hadamard`: the Hadamard product on `F[G]`.
- `SchurRing.applyFun`, `SchurRing.applyFun_def`, `SchurRing.coeff_applyFun`, `SchurRing.applyFun_simpleQuantity`: entrywise application of functions `f : F → F` with `f 0 = 0`.
- `SchurRing.frobeniusMap`, `SchurRing.frobeniusMap_def`, `SchurRing.frobeniusMap_zero`, `SchurRing.frobeniusMap_comp`, `SchurRing.frobeniusMap_neg`, `SchurRing.frobeniusMap_simpleQuantity_of_injective`: the Frobenius power map `\alpha^{(n)}`.
- `SchurRing`, `SchurRing.ext`, `SchurRing.basicSet`, `SchurRing.toSubmodule`, `SchurRing.toSubalgebra`, `SchurRing.instSetLike`, `SchurRing.toSubalgebra_injective`, `SchurRing.mem_iff_const_on_basicSets`, `SchurRing.mem_iff_coeff_eq_basicSet`: Schur ring structure, basic sets, subalgebra embedding, and membership characterization.
- `SchurRing.structConst`, `SchurRing.structConst_eq_coeff`, `SchurRing.simpleQuantity_mul_eq_sum`: structure constants of a Schur ring.
- `SchurRing.IsASet`, `SchurRing.isASet_iff_exists_biUnion`, `SchurRing.isASet_finset_iff_simpleQuantity_mem`, `SchurRing.basicSet_eq_of_isASet_of_subset`, `SchurRing.singleton_mem_basicSets_of_isASet`: `A`-sets and Boolean/inversion closure.
- `SchurRing.IsASubgroup`, `SchurRing.isASubgroup_iff_forall_mem_basicSets`, `SchurRing.restrict`, `SchurRing.mem_restrict_basicSets`, `SchurRing.restrict_basicSet`, `SchurRing.mem_restrict_iff`: `A`-subgroups and restriction to an `A`-subgroup.

**Literature-linked results**

- *theorem, exact match* — Simple quantities, inversion map, Hadamard product, Frobenius map, A-sets, and structure constants for Schur rings SchurRing F G over arbitrary groups and fields. (116 declarations; Wielandt 1964; Muzychuk & Ponomarenko 2009; Leung & Man 1996; Leung & Man 1998)

**Sources**: Wielandt 1964, *Finite Permutation Groups*; [Curtis & Reiner 2006](https://doi.org/10.1090/chel/356), *Representation Theory of Finite Groups and Associative Algebras*; [Muzychuk & Ponomarenko 2009](https://doi.org/10.1016/j.ejc.2008.11.006), *Schur rings*; [Leung & Man 1996](https://doi.org/10.1006/jabr.1996.0220), *On Schur Rings over Cyclic Groups, II*; [Leung & Man 1998](https://doi.org/10.1007/bf02773471), *On Schur rings over cyclic groups*


### Schur Rings: Left Stabilizers of Finite Subsets and Group-Algebra Elements

`PaperLib.Algebra.SchurRing.Stabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SchurRing/Stabilizer.lean) · 10 public theorems · 2 definitions · 325 lines

This module develops the theory of left stabilizers in a Schur ring `Algebra.SchurRing F G` over an arbitrary group `G` and field `F` (Wielandt 1964, Proposition 23.2; Bastian--Brewer--Humphries-- Misseldine--Thompson 2020):

- For any finite subset `S : Finset G`, `Algebra.SchurRing.finsetLeftStabilizer S` is the subgroup `{g : G | ∀ x ∈ S, g * x ∈ S}` of elements leaving `S` invariant under left translation. When `S` is nonempty, `Algebra.SchurRing.finsetLeftStabilizer S` is finite (`Algebra.SchurRing.finite_finsetLeftStabilizer`), and in characteristic `0`, if `S` is an `A`-set then `Algebra.SchurRing.finsetLeftStabilizer S` is an `A`-subgroup (`Algebra.SchurRing.isASubgroup_finsetLeftStabilizer`).
- For any group-algebra element `α : MonoidAlgebra F G`, `Algebra.SchurRing.algebraLeftStabilizer F G α` is the subgroup `{g : G | MonoidAlgebra.single g 1 * α = α}`. When `α ≠ 0`, `Algebra.SchurRing.algebraLeftStabilizer F G α` is finite (`Algebra.SchurRing.finite_algebraLeftStabilizer`); for simple quantities it coincides with `Algebra.SchurRing.finsetLeftStabilizer` (`Algebra.SchurRing.algebraLeftStabilizer_simpleQuantity`); and in characteristic `0`, if `α ∈ A` then `Algebra.SchurRing.algebraLeftStabilizer F G α` is an `A`-subgroup (`Algebra.SchurRing.isASubgroup_algebraLeftStabilizer`).

**Main declarations**

- `Algebra.SchurRing.finsetLeftStabilizer`, `Algebra.SchurRing.finsetLeftStabilizer_def`, `Algebra.SchurRing.mem_finsetLeftStabilizer`, `Algebra.SchurRing.map_mulLeft_eq_self_of_mem_finsetLeftStabilizer`, `Algebra.SchurRing.finite_finsetLeftStabilizer`, `Algebra.SchurRing.isASubgroup_finsetLeftStabilizer`
- `Algebra.SchurRing.algebraLeftStabilizer`, `Algebra.SchurRing.algebraLeftStabilizer_def`, `Algebra.SchurRing.mem_algebraLeftStabilizer`, `Algebra.SchurRing.algebraLeftStabilizer_simpleQuantity`, `Algebra.SchurRing.finite_algebraLeftStabilizer`, `Algebra.SchurRing.isASubgroup_algebraLeftStabilizer`

**Literature-linked results**

- *theorem, exact match* — Left stabilizers finsetLeftStabilizer and algebraLeftStabilizer in SchurRing F G, finiteness, and A-subgroup closure. (10 declarations; Wielandt 1964; Bastian, Brewer, Humphries et al. 2019)

**Sources**: Wielandt 1964, *Finite Permutation Groups*; [Curtis & Reiner 2006](https://doi.org/10.1090/chel/356), *Representation Theory of Finite Groups and Associative Algebras*; [Bastian, Brewer, Humphries et al. 2019](https://doi.org/10.1007/s10468-019-09859-7), *On Schur Rings over Infinite Groups*


### Schur Rings: Traditional Constructions and Wedge Products

`PaperLib.Algebra.SchurRing.Traditional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SchurRing/Traditional.lean) · 55 public theorems · 16 definitions · 1,108 lines

This module develops the classical constructions and structural predicates for traditional Schur rings over an arbitrary group `G` and field `F`: transport along group isomorphisms, discrete and trivial Schur rings, external and internal tensor products, orbit Schur rings and the symmetric Schur ring over commutative groups, wedge decompositions and wedge products, and the finiteness of wedge-product kernels ruling out wedge products over torsion-free groups.

**Main declarations**

- `SchurRing.mapEquiv`, `SchurRing.mem_mapEquiv_basicSets`, `SchurRing.mapEquiv_basicSet`, `SchurRing.mem_mapEquiv_iff`, `SchurRing.mapEquiv_refl`, `SchurRing.mapEquiv_trans`, `SchurRing.mapEquiv_symm_mapEquiv`: transport of Schur rings along group isomorphisms `G₁ ≃* G₂`.
- `SchurRing.discrete`, `SchurRing.mem_discrete_basicSets`, `SchurRing.discrete_basicSet`, `SchurRing.discrete_toSubalgebra`, `SchurRing.mem_discrete`: the discrete Schur ring `F[G]`.
- `SchurRing.trivial`, `SchurRing.mem_trivial_basicSets`, `SchurRing.trivial_basicSet_one`, `SchurRing.trivial_basicSet_of_ne_one`, `SchurRing.IsTrivial`, `SchurRing.isTrivial_iff`, `SchurRing.isTrivial_trivial`, `SchurRing.not_isTrivial_of_infinite`: the trivial Schur ring over finite groups and its nonexistence over infinite groups.
- `SchurRing.tensorProd`, `SchurRing.mem_tensorProd_basicSets`, `SchurRing.tensorProd_basicSet`, `SchurRing.IsTensorProduct`, `SchurRing.isTensorProduct_tensorProd`, `SchurRing.card_basicSet_eq_mul_of_isTensorProduct`: external and internal tensor products.
- `SchurRing.orbit`, `SchurRing.mem_orbit_basicSets`, `SchurRing.mem_orbit_basicSet_iff`, `SchurRing.mem_orbit_iff`, `SchurRing.orbit_bot`, `SchurRing.IsOrbit`, `SchurRing.isOrbit_orbit`, `SchurRing.isOrbit_discrete`: orbit Schur rings for finite subgroups of `MulAut G`.
- `SchurRing.invAut`, `SchurRing.invAutSubgroup`, `SchurRing.instFiniteInvAutSubgroup`, `SchurRing.symmetric`, `SchurRing.mem_symmetric_basicSet_iff`, `SchurRing.symmetric_basicSet`, `SchurRing.isOrbit_symmetric`: the symmetric Schur ring over commutative groups.
- `SchurRing.IsWedgeDecomposition`, `SchurRing.IsWedgeProduct`, `SchurRing.finite_of_isWedgeDecomposition`, `SchurRing.not_isWedgeProduct_of_torsionFree`, `SchurRing.not_isWedgeProduct_of_isMulTorsionFree`: wedge decompositions and finiteness of wedge-product kernels.
- `SchurRing.IsTraditional`, `SchurRing.isTraditional_discrete`, `SchurRing.isTraditional_trivial`, `SchurRing.isTraditional_orbit`, `SchurRing.isTraditional_symmetric`, `SchurRing.isTraditional_tensorProd`, `SchurRing.isTraditional_of_isWedgeProduct`, `SchurRing.isTraditional_iff_of_torsionFree`: traditional Schur rings.

**Literature-linked results**

- *theorem, exact match* — Isomorphism transport, discrete and trivial Schur rings, external/internal tensor products, orbit and symmetric Schur rings, and wedge decompositions/products. (55 declarations; Leung & Man 1996; Leung & Man 1998; Muzychuk & Ponomarenko 2009; Bastian, Brewer, Humphries et al. 2019)

**Sources**: Wielandt 1964, *Finite Permutation Groups*; [Curtis & Reiner 2006](https://doi.org/10.1090/chel/356), *Representation Theory of Finite Groups and Associative Algebras*; [Leung & Man 1996](https://doi.org/10.1006/jabr.1996.0220), *On Schur Rings over Cyclic Groups, II*; [Leung & Man 1998](https://doi.org/10.1007/bf02773471), *On Schur rings over cyclic groups*; [Muzychuk & Ponomarenko 2009](https://doi.org/10.1016/j.ejc.2008.11.006), *Schur rings*; [Bastian, Brewer, Humphries et al. 2019](https://doi.org/10.1007/s10468-019-09859-7), *On Schur Rings over Infinite Groups*


