# Monoid Algebra

Area `PaperLib.Algebra.MonoidAlgebra` of DeepMind's PaperLib: 24 modules, 929 public theorems, 149 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianRigidity` | 10 | Abelian Jennings Filtration Formula and Passman's Modular Abelian Rigidity |
| `AugmentationPower` | 29 | Powers of the Augmentation Ideal and Idempotence |
| `BermanHigman` | 5 | The Berman–Higman Theorem for Torsion Units of Integral Group Rings |
| `CentralContraction` | 33 | Central Subgroup Ideal Contraction and Monomial Units over `ZMod 2` |
| `ClassTrace` | 52 | Conjugacy-Class Projections, Universal Hattori–Stallings Trace, and the FC-Center |
| `ConnellArtinian` | 21 | Dietzmann's Lemma and Connell's Prime, Artinian, and Semisimple Group-Ring Theorems |
| `EulerianIdempotent` | 122 | Symmetric-Group Descents, Eulerian Idempotents, and Loday's Cyclic Norm Identity |
| `FinitelyGeneratedAbelian` | 36 | Finitely Generated Abelian Group Algebras, Grothendieck Embeddings, and Affine Component Splitting |
| `FrobeniusDuality` | 8 | Symmetric Frobenius Self-Duality of Group Algebras |
| `Jennings` | 15 | Jennings' Filtration Invariants and Modular Poincaré Polynomial |
| `JenningsBasis` | 11 | Modular Dimension Subgroups and Jennings' PBW Basis Theorem |
| `Laurent` | 47 | Multivariate Laurent Polynomial Algebras, Monomial Units, and Automorphism Groups |
| `NilAugmentation` | 13 | Nil Augmentation Ideals and the Connell–Passman Local Finiteness Conjecture |
| `PartialAugmentation` | 39 | Partial Augmentations, Luthar–Passi Character Expansion, and Torsion/Idempotent Bounds |
| `PartialAugmentationPower` | 16 | Partial Augmentation Power Formula and Prime Spectrum of Normalized Units |
| `SemilatticeAlgebra/Atoms` | 67 | Upper-Even Subsets, Atoms of `V(L)`, Parity Hyperplanes, and Finite Meet-Semilattices |
| `SemilatticeAlgebra/Boolean` | 89 | Semilattice Algebras, Boolean Structure over `𝔽₂`, and Unconditional Boolean Division |
| `SemilatticeAlgebra/FormalSum` | 64 | Bilinear Formal Sum Semirings and Commutative Kernels |
| `SplitAbelian` | 79 | Canonical Gradings, Splitting of Finite Abelian Group Algebras, and Kochetov's Theorem |
| `SubgroupAnnihilator` | 73 | Subgroup Augmentation Ideals, Coset Annihilators, and Finite Generation |
| `SubgroupAverage` | 58 | Normalized Subgroup Averages, Involution Positivity, and Regular Actions |
| `TorsionUnitSupport` | 3 | Torsion-Unit Partial-Augmentation Support Theorem |
| `TorsionUnits` | 18 | Torsion Units in Integral Group Rings |
| `TwistedPresentation` | 21 | Presentations of Twisted Monoid Algebras |

### Abelian Jennings Filtration Formula and Passman's Modular Abelian Rigidity

`PaperLib.Algebra.MonoidAlgebra.AbelianRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/AbelianRigidity.lean) · 10 public theorems · 0 definitions · 605 lines

For a commutative group $G$ and prime $p$, Lazard's formula collapses Zassenhaus's restricted lower $p$-central series $\Gamma_n(G)$ to the agemo subgroups $\mho_k(G)$ for $p^{k-1} < n \le p^k$. Combining Jennings' recovery of $|\Gamma_w(G)/\Gamma_{w+1}(G)|$ from the modular group algebra $F[G]$ (`PaperLib.Algebra.MonoidAlgebra.Jennings`) with Ulm's classification of finite abelian groups (`PaperLib.GroupTheory.FiniteAbelian.PrimaryUlm`) yields Passman's abelian rigidity theorem: two finite commutative $p$-groups with isomorphic modular group algebras $F[G] \cong_F F[H]$ over a field $F$ of characteristic $p$ are isomorphic as groups. We also compute the graded augmentation quotients on $\mathbb{F}_2[C_4]$ and $\mathbb{F}_2[V_4]$ and deduce $\mathbb{F}_2[C_4] \not\cong \mathbb{F}_2[V_4]$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Subgroup.restrictedLowerPCentralSeries_eq_agemo_of_isMulCommutative`, `Subgroup.restrictedLowerPCentralSeries_prime_pow_of_isMulCommutative`, `Subgroup.restrictedLowerPCentralSeries_prime_pow_add_one_of_isMulCommutative`: abelian identification $\Gamma_n(G) = \mho_k(G)$.
- `IsPGroup.nonempty_mulEquiv_of_restrictedLowerPCentralSeries_quotient_card_eq`, `IsPGroup.nonempty_mulEquiv_of_algEquiv_of_isMulCommutative`: Passman's abelian rigidity theorem.
- `MonoidAlgebra.dimensionSubgroup_zmod_two_multiplicative_zmod_four_two_ne_bot`, `MonoidAlgebra.dimensionSubgroup_zmod_two_multiplicative_zmod_two_prod_two_eq_bot`, `MonoidAlgebra.finrank_ker_augmentation_pow_quotient_zmod_four`, `MonoidAlgebra.finrank_ker_augmentation_pow_quotient_zmod_two_prod`, `MonoidAlgebra.isEmpty_algEquiv_zmod_two_zmod_four_zmod_two_prod`: concrete separation witnesses on $C_4$ and $V_4$ over $\mathbb{F}_2$.

**Literature-linked results**

- *theorem, close match* — Collapse of the restricted lower p-central series to agemo subgroups for abelian groups and Passman's modular isomorphism rigidity for finite abelian p-groups. (10 declarations; Jennings 1941; Lazard 1954; Passman 1965)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Jennings 1941](https://doi.org/10.1090/s0002-9947-1941-0004626-6), *The structure of the group ring of a p-group over a modular field*; [Lazard 1954](https://doi.org/10.24033/asens.1021), *Sur les groupes nilpotents et les anneaux de Lie*; [Passman 1965](https://doi.org/10.2140/pjm.1965.15.561), *Isomorphic groups and group rings*


### Powers of the Augmentation Ideal and Idempotence

`PaperLib.Algebra.MonoidAlgebra.AugmentationPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/AugmentationPower.lean) · 29 public theorems · 3 definitions · 921 lines

This module develops canonical infrastructure for the augmentation ideal `I[G]` and its powers `I[G]^n` in a monoid or group algebra `MonoidAlgebra R G`:

1. **Augmentation ideal, two-sidedness, and `⋆`-closure**: defines `MonoidAlgebra.augIdeal R G := RingHom.ker (MonoidAlgebra.augmentation R G)`, proves two-sidedness (`MonoidAlgebra.instIsTwoSidedAugIdeal`), and shows that over a `StarRing` `R` and a group `G` (under `open scoped GroupStarAlgebra`), the augmentation commutes with `star` and every power `augIdeal R G ^ n` is closed under `star`.
2. **Word products and spanning families**: defines `MonoidAlgebra.augWordProd R w` for tuples `w : Fin n → G` as the ordered product `∏ i, (1 - single (w i) 1)`, proves that `augWordProd R w ∈ augIdeal R G ^ n`, and characterizes `(augIdeal R G ^ n).restrictScalars R` over a commutative ring as the `R`-linear span of all length-`n` word products (`1 ≤ n`).
3. **Left, right, and two-sided generation from a group generating set**: for a group `G` generated by `S ⊆ G`, characterizes `augIdeal R G` as the left ideal generated by `{1 - single s 1 | s ∈ S}`, characterizes `(augIdeal R G ^ n).restrictScalars R` by both right- and left-translated length-`n` words over `S`, establishes the symmetric sandwich spanning family for `(augIdeal R G ^ (2 * n)).restrictScalars R`, and gives the finite matrix representation `∑ s, ∑ t, star (1 - s) * ξ s t * (1 - t)` with `ξ s t ∈ augIdeal R G ^ m` for elements of `augIdeal R G ^ (m + 2)` when `S` is a finite generating set.
4. **Idempotence and finite abelianization**: shows that idempotence `(augIdeal R G) ^ 2 = augIdeal R G` collapses all positive powers `augIdeal R G ^ n = augIdeal R G` (`1 ≤ n`), characterizes idempotence over any field `K` by the vanishing of all additive homomorphisms `Additive G →+ K` (equivalently `G →* Multiplicative K` or `Group.Abelianization G →* Multiplicative K`), deduces idempotence unconditionally over a characteristic-zero field from `Finite (Group.Abelianization G)`, and proves the exact equivalence `(augIdeal K G) ^ 2 = augIdeal K G ↔ Finite (Group.Abelianization G)` for finitely generated groups `[Group.FG G]`.
5. **Concrete witnesses**: proves non-idempotence on `Multiplicative ℤ` over `ℝ` and idempotence on `Equiv.Perm (Fin 3)` over `ℝ`.

**Main declarations**

- **Augmentation ideal and `⋆`-closure**: `MonoidAlgebra.augIdeal`, `MonoidAlgebra.augIdeal_def`, `MonoidAlgebra.mem_augIdeal_iff`, `MonoidAlgebra.instIsTwoSidedAugIdeal`, `MonoidAlgebra.one_sub_single_mem_augIdeal`, `MonoidAlgebra.single_sub_one_mem_augIdeal`, `MonoidAlgebra.augmentation_star`, `MonoidAlgebra.star_mem_augIdeal`, `MonoidAlgebra.star_mem_augIdeal_pow`.
- **Word products and `R`-spanning sets**: `MonoidAlgebra.augWordProd`, `MonoidAlgebra.augWordProd_def`, `MonoidAlgebra.augWordProd_zero`, `MonoidAlgebra.augWordProd_succ`, `MonoidAlgebra.augWordProd_append`, `MonoidAlgebra.augWordProd_mem_augIdeal_pow`, `MonoidAlgebra.augIdeal_restrictScalars_eq_span`, `MonoidAlgebra.augIdeal_pow_restrictScalars_eq_span`.
- **Generation from a group generating set**: `MonoidAlgebra.augIdeal_eq_span_one_sub_single_of_closure_eq_top`, `MonoidAlgebra.augIdeal_restrictScalars_eq_span_mul_right`, `MonoidAlgebra.augIdeal_restrictScalars_eq_span_mul_left`, `MonoidAlgebra.augIdeal_pow_restrictScalars_eq_span_mul_right`, `MonoidAlgebra.augIdeal_pow_restrictScalars_eq_span_mul_left`, `MonoidAlgebra.augIdeal_two_mul_restrictScalars_eq_span_sandwich`, `MonoidAlgebra.exists_matrix_repr_of_mem_augIdeal_pow_add_two`.
- **Idempotence and finite abelianization**: `MonoidAlgebra.augIdeal_pow_eq_self_of_sq_eq_self`, `MonoidAlgebra.augIdeal_sq_eq_self_iff_forall_hom_eq_zero`, `MonoidAlgebra.augIdeal_sq_eq_self_iff_forall_monoidHom_eq_one`, `MonoidAlgebra.augIdeal_sq_eq_self_iff_forall_abelianizationHom_eq_one`, `MonoidAlgebra.augIdeal_sq_eq_self_of_finite_abelianization`, `MonoidAlgebra.augIdeal_sq_eq_self_iff_finite_abelianization`.
- **Witnesses**: `MonoidAlgebra.augIdeal_sq_ne_self_int`, `MonoidAlgebra.augIdeal_sq_eq_self_perm_fin_three`.

**Literature-linked results**

- *theorem, close match* — involution invariance, spanning sets, and idempotence criteria for powers of the augmentation ideal. (29 declarations; Passman 1977; Connell 1963)

**Sources**: Okniński 1991, *Semigroup algebras*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Connell 1963](https://doi.org/10.4153/cjm-1963-067-0), *On the Group Ring*


### The Berman–Higman Theorem for Torsion Units of Integral Group Rings

`PaperLib.Algebra.MonoidAlgebra.BermanHigman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/BermanHigman.lean) · 5 public theorems · 1 definitions · 473 lines

This module establishes unit-conjugation invariance of the universal conjugacy-class trace `MonoidAlgebra.classTraceLinearMap` and proves the **Berman–Higman theorem** for torsion units in integral group rings `ℤ[G]` of finite groups `G` via an elementary Fourier-projection trace argument over `ℂ`:

1. **Unit-conjugation invariance (`prop:bh-class-trace-units-conj`)**: for any commutative ring `R`, group `G`, and unit `w : (MonoidAlgebra R G)ˣ`, conjugating `x : MonoidAlgebra R G` by `w` preserves `MonoidAlgebra.classTraceLinearMap R G`.
2. **Berman–Higman theorem (`thm:bh-units`, `cor:bh-normalized`)**: if `G` is a finite group and `u : (MonoidAlgebra ℤ G)ˣ` is a torsion unit with `u ≠ 1` and `u ≠ -1` (in particular, if `u ∈ normalizedUnits ℤ G` is nontrivial and has finite order), then its identity coefficient `(u : MonoidAlgebra ℤ G).coeff 1` vanishes, and hence `MonoidAlgebra.classTraceLinearMap ℤ G (u : MonoidAlgebra ℤ G) (ConjClasses.mk 1) = 0`.
3. **Non-vacuity witness (`ex:bh-zmod-two`)**: in `ℤ[Multiplicative (ZMod 2)]`, the nontrivial group element `Multiplicative.ofAdd 1` gives a normalized unit of order `2` with vanishing identity coefficient and identity-class trace.

**Main declarations**

- `MonoidAlgebra.classTraceLinearMap_units_conj`: invariance of `classTraceLinearMap` under conjugation by units of `MonoidAlgebra R G`.
- `MonoidAlgebra.coeff_one_eq_zero_of_isOfFinOrder_units`: Berman–Higman vanishing of the identity coefficient for finite-order units `u ≠ ±1` in `ℤ[G]`.
- `MonoidAlgebra.coeff_one_eq_zero_of_isOfFinOrder`: Berman–Higman vanishing of the identity coefficient for nontrivial torsion normalized units in `ℤ[G]`.
- `MonoidAlgebra.classTraceLinearMap_mk_one_eq_zero_of_isOfFinOrder`: Berman–Higman vanishing of `classTraceLinearMap ℤ G (u : MonoidAlgebra ℤ G) (ConjClasses.mk 1)`.
- `MonoidAlgebra.exists_normalizedUnits_isOfFinOrder_zmod_two`: concrete non-vacuity witness for `G = Multiplicative (ZMod 2)`.

**Literature-linked results**

- *theorem, exact match* — Conjugation invariance of the class trace and the Berman–Higman theorem on the identity coefficient of finite-order units in Z[G]. (5 declarations; Higman 1940; Marciniak, Ritter, Sehgal & Weiss 1987; Hertweck 2006)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Higman 1940](https://doi.org/10.1112/plms/s2-46.1.231), *The Units of Group-Rings*; [Marciniak, Ritter, Sehgal & Weiss 1987](https://doi.org/10.1016/0022-314x(87)90037-0), *Torsion units in integral group rings of some metabelian groups, II*; [Hertweck 2006](https://doi.org/10.1142/s1005386706000290), *On the Torsion Units of Some Integral Group Rings*


### Central Subgroup Ideal Contraction and Monomial Units over `ZMod 2`

`PaperLib.Algebra.MonoidAlgebra.CentralContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/CentralContraction.lean) · 33 public theorems · 1 definitions · 601 lines

For a group `G`, subgroup `H ≤ G`, and semiring `R`, this module develops subgroup support restriction `R[G] →ₗ[R] R[H]`, left and right ideal contraction along subgroup and injective group homomorphism inclusions, ring-homomorphism pushforward of cyclic left quotients, two-sidedness and annihilator/quotient classification for central subgroups, and monomial units in additive group rings over `ZMod 2`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.MonoidAlgebra.restrictSubgroup`, `PaperLib.MonoidAlgebra.restrictSubgroup_def`, `PaperLib.MonoidAlgebra.restrictSubgroup_apply`, `PaperLib.MonoidAlgebra.restrictSubgroup_single_of_mem`, `PaperLib.MonoidAlgebra.restrictSubgroup_single_of_not_mem`, `PaperLib.MonoidAlgebra.restrictSubgroup_mapDomain_subtype`, `PaperLib.MonoidAlgebra.restrictSubgroup_mul_mapDomain_subtype_right`, `PaperLib.MonoidAlgebra.restrictSubgroup_mapDomain_subtype_mul_left`, `PaperLib.MonoidAlgebra.restrictSubgroup_mem_of_mem_map`, `PaperLib.MonoidAlgebra.comap_map_mapDomainRingHom_subtype`, `PaperLib.MonoidAlgebra.exists_mul_mapDomain_subtype_eq_iff`, `PaperLib.MonoidAlgebra.exists_mapDomain_subtype_mul_eq_iff`, `PaperLib.MonoidAlgebra.comap_map_mapDomainRingHom_of_injective`, `PaperLib.MonoidAlgebra.map_mapDomainRingHom_eq_iff_of_injective`, `PaperLib.MonoidAlgebra.map_mapDomainRingHom_eq_top_iff_of_injective`.
- `PaperLib.Ideal.nonempty_linearEquiv_quotient_span_singleton_map`, `PaperLib.Ideal.nontrivial_quotient_span_singleton_of_ringHom`.
- `PaperLib.MonoidAlgebra.mem_submonoidCenter_mapDomain`, `PaperLib.MonoidAlgebra.mem_center_mapDomain_of_le_center`, `PaperLib.MonoidAlgebra.isTwoSided_map_mapDomainRingHom_of_range_le_center`, `PaperLib.MonoidAlgebra.annihilator_quotient_map_mapDomainRingHom`, `PaperLib.MonoidAlgebra.nonempty_linearEquiv_quotient_map_iff`, `PaperLib.MonoidAlgebra.nontrivial_quotient_map_iff`, `PaperLib.MonoidAlgebra.nonempty_linearEquiv_quotient_span_singleton_mapDomain_iff`, `PaperLib.MonoidAlgebra.nontrivial_quotient_span_singleton_mapDomain_iff`, `PaperLib.MonoidAlgebra.nonempty_linearEquiv_quotient_span_singleton_mapDomain_iff_associated`, `PaperLib.MonoidAlgebra.ideal_span_eq_of_linearEquiv_quotient_of_mapDomain_eq`, `PaperLib.MonoidAlgebra.associated_of_linearEquiv_quotient_of_mapDomain_eq`, `PaperLib.MonoidAlgebra.nontrivial_quotient_of_mapDomain_eq`, `PaperLib.MonoidAlgebra.nonempty_linearEquiv_quotient_span_singleton_toMultiplicative_iff`, `PaperLib.MonoidAlgebra.nontrivial_quotient_span_singleton_toMultiplicative_iff`, `PaperLib.MonoidAlgebra.associated_of_linearEquiv_quotient_toMultiplicative`.
- `PaperLib.AddMonoidAlgebra.isUnit_iff_exists_single_zmod_two`, `PaperLib.AddMonoidAlgebra.associated_iff_exists_mul_single_zmod_two`.

**Literature-linked results**

- *theorem, close match* — Ideal contraction and pushforward properties along central and general subgroups and ZMod 2 group ring units. (33 declarations; Passman 1977; Connell 1963; Gilmer 1984)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Connell 1963](https://doi.org/10.4153/cjm-1963-067-0), *On the Group Ring*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*


### Conjugacy-Class Projections, Universal Hattori–Stallings Trace, and the FC-Center

`PaperLib.Algebra.MonoidAlgebra.ClassTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/ClassTrace.lean) · 52 public theorems · 11 definitions · 868 lines

This module develops the conjugacy-class projection calculus, the universal Hattori–Stallings trace isomorphism, and Passman's finite-conjugacy-center structure theorem for the group algebra `R[G]` of an arbitrary (possibly infinite, nonabelian) group `G`, building on `TauCeti.Algebra.MonoidAlgebra`, `TauCeti.RepresentationTheory.CharacterTable.ClassSum`, `PaperLib.Algebra.Algebra.CyclicQuotient`, and `PaperLib.GroupTheory.Geometric.WreathProduct`:

1. **Universal conjugacy-class trace and finite conjugacy-class sums (`def:ma-class-trace`)**: defines the surjective `R`-linear projection `MonoidAlgebra.classTraceLinearMap R G : R[G] →ₗ[R] (ConjClasses G →₀ R)` sending `single g r` to `Finsupp.single (ConjClasses.mk g) r`, characterizes finite conjugacy classes via the finite-conjugacy center `Group.fcCenter G` (`ConjClasses.finite_carrier_iff`, `ConjClasses.finite_carrier_mk_iff`), and defines the finite conjugacy-class sum `MonoidAlgebra.fcClassSum R C : R[G]` for `C : {C : ConjClasses G // C.carrier.Finite}` with compatibility bridge `MonoidAlgebra.fcClassSum_eq_classSum` to `TauCeti.classSum`.
2. **Traciality and coordinate identities (`lem:ma-class-trace-properties`)**: proves symmetry on monomial products and general elements (`MonoidAlgebra.classTraceLinearMap_mul_comm`), group conjugation invariance (`MonoidAlgebra.classTraceLinearMap_conj`), vanishing on the commutator submodule `TauCeti.commutatorSubmodule R R[G]`, recovery of the identity coefficient at `ConjClasses.mk 1` (`MonoidAlgebra.classTraceLinearMap_mk_one`), and recovery of `TauCeti.MonoidAlgebra.augmentation` by summing coordinates (`MonoidAlgebra.sum_classTraceLinearMap_eq_augmentation`).
3. **Hattori–Stallings universal trace isomorphism (`thm:ma-hattori-stallings`)**: identifies `LinearMap.ker (MonoidAlgebra.classTraceLinearMap R G)` with `TauCeti.commutatorSubmodule R R[G]` over any commutative ring `R` and constructs the canonical `R`-linear equivalence `MonoidAlgebra.cyclicQuotientClassTraceEquiv R G` between `TauCeti.cyclicQuotient R R[G]` (`HH₀(R[G])`) and `ConjClasses G →₀ R`, natural in `G`.
4. **Passman's FC-center theorem and finite-class-sum basis (`thm:ma-center-fc-basis`)**: over any commutative semiring `R`, characterizes central elements of `R[G]` by conjugacy-constant coefficients (`MonoidAlgebra.mem_center_iff_coeff_conj`), proves central elements are supported in `Group.fcCenter G` (`PaperLib.MonoidAlgebra.support_subset_fcCenter_of_mem_center`, `MonoidAlgebra.center_le_range_fcCenter`), constructs the `R`-linear equivalence `MonoidAlgebra.centerEquivFinsuppFCClass R G` onto `{C : ConjClasses G // C.carrier.Finite} →₀ R`, and equips `Subalgebra.center R R[G]` with the canonical `R`-module basis `MonoidAlgebra.fcClassSumBasis R G`.
5. **Scalar-center and ICC group-algebra characterizations (`cor:ma-icc-center`)** and **domain-authentic witnesses (`rem:ma-class-trace-witnesses`)**: characterizes when `Subalgebra.center R R[G] = ⊥` via `Group.fcCenter G = ⊥` and `Group.IsICC G`, and separates finite nonabelian (`Equiv.Perm (Fin 3)`) from infinite ICC (lamplighter group `StandardRestrictedWreathProduct (Multiplicative (ZMod 2)) (Multiplicative ℤ)`) group rings over `ℤ`.

**Main declarations**

- `ConjClasses.carrier_mk`, `ConjClasses.finite_carrier_mk_iff`, `ConjClasses.finite_carrier_iff`, `ConjClasses.mk_eq_mk_one_iff`: carrier and FC-center finiteness characterizations for conjugacy classes.
- `MonoidAlgebra.classTraceLinearMap`, `MonoidAlgebra.fcClassSum`: universal conjugacy-class trace and finite conjugacy-class sums for arbitrary groups.
- `MonoidAlgebra.classTraceLinearMap_mul_comm`, `MonoidAlgebra.classTraceLinearMap_conj`, `MonoidAlgebra.commutatorSubmodule_le_ker_classTraceLinearMap`, `MonoidAlgebra.classTraceLinearMap_mk_one`, `MonoidAlgebra.sum_classTraceLinearMap_eq_augmentation`: traciality and coordinate identities.
- `MonoidAlgebra.single_sub_single_mem_commutatorSubmodule_of_isConj`, `MonoidAlgebra.ker_classTraceLinearMap_eq_commutatorSubmodule`, `MonoidAlgebra.mem_commutatorSubmodule_iff_classTraceLinearMap_eq_zero`, `MonoidAlgebra.cyclicQuotientOfConjClasses`, `MonoidAlgebra.cyclicQuotientClassTraceEquiv`, `MonoidAlgebra.cyclicQuotientClassTraceEquiv_map`: Hattori–Stallings trace kernel and isomorphism.
- `MonoidAlgebra.mem_center_iff_coeff_conj`, `MonoidAlgebra.mem_center_iff_coeff_eq_of_isConj`, `PaperLib.MonoidAlgebra.support_subset_fcCenter_of_mem_center`, `MonoidAlgebra.center_le_range_fcCenter`, `MonoidAlgebra.fcClassSum_mem_center`, `MonoidAlgebra.fcClassSumCenter`, `MonoidAlgebra.centerToFinsuppFCClass`, `MonoidAlgebra.finsuppFCClassToCenter`, `MonoidAlgebra.centerEquivFinsuppFCClass`, `MonoidAlgebra.fcClassSumBasis`: Passman's FC-center support theorem and finite-class-sum basis of `Subalgebra.center R R[G]`.
- `MonoidAlgebra.center_eq_bot_of_fcCenter_eq_bot`, `MonoidAlgebra.center_eq_bot_of_isICC`, `MonoidAlgebra.center_eq_bot_iff_fcCenter_eq_bot`, `MonoidAlgebra.center_eq_bot_iff_isICC`: scalar-center characterizations for trivial FC-center and ICC groups.
- `MonoidAlgebra.center_perm_fin_three_ne_bot`, `MonoidAlgebra.fcClassSum_swap_mem_center_and_notMem_bot`, `MonoidAlgebra.center_lamplighter_eq_bot`, `MonoidAlgebra.lamplighter_inr_cyclicQuotient_witness`: finite nonabelian (`S₃`) and infinite ICC (lamplighter) witnesses over `ℤ`.

**Literature-linked results**

- *theorem, close match* — Universal Hattori–Stallings trace isomorphism on R[G]/[R[G], R[G]] and Passman's theorem identifying the center of R[G] via finite conjugacy classes. (52 declarations; Passman 1977; Hattori 1965; Stallings 1965)

**Sources**: [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Hattori 1965](https://doi.org/10.1017/s002776300001148x), *Rank Element of a Projective Module*; [Stallings 1965](https://doi.org/10.1016/0040-9383(65)90060-1), *Centerless groups—an algebraic formulation of Gottlieb's theorem*


### Dietzmann's Lemma and Connell's Prime, Artinian, and Semisimple Group-Ring Theorems

`PaperLib.Algebra.MonoidAlgebra.ConnellArtinian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/ConnellArtinian.lean) · 21 public theorems · 1 definitions · 971 lines

This module establishes A. P. Dietzmann's lemma on finite conjugation-invariant torsion subsets of groups and Ian G. Connell's theorems characterizing prime, left Artinian, and semisimple Artinian group rings `MonoidAlgebra R G` over arbitrary (possibly noncommutative) unital rings `R`.

**Main declarations**

- `Group.normal_closure_of_conj_mem`, `Group.finite_closure_of_finite_of_conj_mem_of_isOfFinOrder`, `Group.exists_finite_normal_subgroup_mem_iff`, `Group.forall_normal_finite_eq_bot_iff_isMulTorsionFree_fcCenter`.
- `MonoidAlgebra.isPrimeRing_iff`, `MonoidAlgebra.isPrimeRing_iff_isMulTorsionFree_fcCenter`, `MonoidAlgebra.isPrimeRing_tfae`.
- `MonoidAlgebra.isArtinianRing_of_subgroup`, `MonoidAlgebra.isArtinianRing_iff`, `MonoidAlgebra.isArtinianRing_iff_of_nontrivial`, `MonoidAlgebra.isSemisimpleRing_iff`, `MonoidAlgebra.isSemisimpleRing_iff_of_nontrivial`.

**Literature-linked results**

- *theorem, exact match* — Dietzmann's lemma on finite invariant torsion subsets and Connell's theorems characterizing prime, left Artinian, and semisimple group rings. (21 declarations; Connell 1963; Passman 1977)

**Sources**: Okniński 1991, *Semigroup algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Connell 1963](https://doi.org/10.4153/cjm-1963-067-0), *On the Group Ring*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*


### Symmetric-Group Descents, Eulerian Idempotents, and Loday's Cyclic Norm Identity

`PaperLib.Algebra.MonoidAlgebra.EulerianIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/EulerianIdempotent.lean) · 122 public theorems · 19 definitions · 1,419 lines

This module develops the symmetric-group Eulerian idempotent theory inside `MonoidAlgebra ℚ (Equiv.Perm (Fin n))` (generalizing descent strata, descent sums, cyclic norms, and inversion duality to arbitrary semirings and commutative semirings), directly reusing `Equiv.Perm.descentSet` and `Equiv.Perm.descentCount` from `PaperLib.Combinatorics.Derangements.Excedance`.

**Main declarations**

- **Descent slices, cyclic shifts, and circular descents (`Equiv.Perm`)**: `permDescentSlice`, `descentCount_eq_zero_iff`, `permDescentSlice_one_eq_singleton_one`, `disjoint_permDescentSlice`, `biUnion_permDescentSlice_eq_univ`; `cyclePerm`, `cyclePerm_pow_apply`, `cyclePerm_pow_card`, `IsCircDescentAt`, `circDescentSet`, `circDescentCount`, `circDescentSlice`, `descentSet_eq_circDescentSet_erase_last`, `circDescentCount_mul_cyclePerm`, `circDescentCount_cyclePerm_mul`; `embedPermSucc`, `circDescentCount_embedPermSucc`, `rightCosetEquiv`, `leftCosetEquiv`, `descentCount_mul_cyclePerm_pow`, `card_filter_embedPermSucc_mul_cyclePerm_pow_eq`, `card_filter_embedPermSucc_mul_cyclePerm_pow_eq_succ`, `descentCount_embedPermSucc_mul_cyclePerm_pow_mem`.
- **Descent sums, cyclic norm, and commutation (`MonoidAlgebra`)**: `descentSum`, `circDescentSum`, `cyclicNorm`, `embedPermSuccAlgHom`, `embedPermSuccAlgHom_descentSum_mul_cyclicNorm`, `cyclicNorm_mul_embedPermSuccAlgHom_descentSum`, `embedPermSuccAlgHom_descentSum_mul_cyclicNorm_comm`, `descentSum_mul_cyclicNorm`, `descentSum_mul_cyclicNorm_eq_cyclicNorm_mul`.
- **Worpitzky polynomials and Eulerian idempotents (`MonoidAlgebra`)**: `worpitzkyPoly`, `worpitzkyCoeff`, `worpitzkyPoly_natDegree_le`, `worpitzkyPoly_eval_zero`, `worpitzkyPoly_eval_one`, `worpitzkyPoly_cyclic_recurrence`, `worpitzkyCoeff_cyclic_recurrence`, `eulerianIdempotent`, `sum_eulerianIdempotent_eq_one`, `eulerianIdempotent_mul_cyclicNorm`, `eulerianIdempotent_mul_cyclicNorm_eq_cyclicNorm_mul`.
- **Inversion anti-automorphism and dual idempotents (`MonoidAlgebra`)**: `invLinearEquiv`, `invLinearEquiv_mul`, `invLinearEquiv_cyclicNorm`, `invEulerianIdempotent`, `sum_invEulerianIdempotent_eq_one`, `cyclicNorm_mul_invEulerianIdempotent`, `cyclicNorm_mul_invEulerianIdempotent_eq_mul_cyclicNorm`.
- **Explicit small-`n` computations and witnesses**: `Equiv.Perm.exists_isCircDescentAt`, `Equiv.Perm.exists_not_isCircDescentAt`, complete orthogonal idempotent verification at `n = 2`, explicit expansions at `n = 1, 2, 3`, and non-vanishing witness `eulerianIdempotent_three_two_mul_cyclicNorm_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Solomon descent-sum multiplication, Worpitzky polynomial identities, orthogonality of Eulerian idempotents, and Loday's cyclic norm identity. (122 declarations; Gerstenhaber & Schack 1987; Loday 1989; Solomon 1976; Patras 1993)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Gerstenhaber & Schack 1987](https://doi.org/10.1016/0022-4049(87)90112-5), *A Hodge-type decomposition for commutative algebra cohomology*; [Loday 1989](https://doi.org/10.1007/bf01393976), *Opérations sur l'homologie cyclique des algèbres commutatives*; [Solomon 1976](https://doi.org/10.1016/0021-8693(76)90182-4), *A Mackey formula in the group ring of a Coxeter group*; [Patras 1993](https://doi.org/10.5802/aif.1365), *La décomposition en poids des algèbres de Hopf*


### Finitely Generated Abelian Group Algebras, Grothendieck Embeddings, and Affine Component Splitting

`PaperLib.Algebra.MonoidAlgebra.FinitelyGeneratedAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/FinitelyGeneratedAbelian.lean) · 36 public theorems · 4 definitions · 759 lines

This module develops four interconnected structural results on finite-dimensional subalgebras and product-of-domains decompositions over algebraically closed fields:

1. **Scalar rigidity and finiteness for products of domains (`Pi`, `Subalgebra`)**: every finite-dimensional subalgebra of a domain over an algebraically closed field is `⊥`; every finite-dimensional subalgebra of a product `∀ i, D i` of domains lies inside the image of `Pi.algebraMapAlgHom K D : (ι → K) →ₐ[K] ∀ i, D i`, whence the type of finite-dimensional `K`-subalgebras is finite whenever `ι` is finite; and `∀ i, D i` embeds injectively into `∀ i, FractionRing (D i)`.
2. **Structure of finitely generated abelian group algebras (`CommGroup`, `MonoidAlgebra`)**: over an algebraically closed field `K` of characteristic zero, every finitely generated abelian group algebra `MonoidAlgebra K G` decomposes as a finite nonempty product of Laurent polynomial domains `Fin m → MonoidAlgebra K (Fin r → Multiplicative ℤ)`, has only finitely many finite-dimensional `K`-subalgebras, and embeds injectively into a finite product of field extensions of `K` in the same universe as `MonoidAlgebra K G`.
3. **Cancellative commutative monoids via Grothendieck groups (`Algebra.GrothendieckGroup`, `MonoidAlgebra`)**: any finitely generated cancellative commutative monoid embeds into its finitely generated Grothendieck group, inducing an injective `K`-algebra homomorphism `MonoidAlgebra K M →ₐ[K] MonoidAlgebra K (Algebra.GrothendieckGroup M)` and transferring finiteness of finite-dimensional subalgebras and finite-field-product embeddings to `MonoidAlgebra K M`.
4. **Affine Zariski Chinese Remainder decomposition (`MvPolynomial`)**: over an algebraically closed field `K` with finite coordinate type `σ`, if a radical ideal `I` has zero locus covered by finitely many pairwise-disjoint Zariski-closed irreducible subsets `V i`, then the vanishing ideals `vanishingIdeal K (V i)` are pairwise coprime primes, `MvPolynomial σ K ⧸ I` is isomorphic as a `K`-algebra to `∀ i, MvPolynomial σ K ⧸ vanishingIdeal K (V i)`, has only finitely many finite-dimensional `K`-subalgebras, and embeds injectively into a finite product of field extensions of `K`.
5. **Non-vacuity and sharpness witnesses**: concrete `[Nontrivial]` witnesses on `Multiplicative ℤ` and `Multiplicative (ZMod 2)` over `ℂ`, a sharpness counterexample on `ℂ` over `ℝ` showing `IsAlgClosed` cannot be omitted, and a two-component affine Zariski witness over `ℂ`.

**Main declarations**

- **Products of domains (`Pi`, `Subalgebra`)**: `Pi.algebraMapAlgHom`, `Pi.algebraMapAlgHom_def`, `Pi.algebraMapAlgHom_apply`, `Pi.algebraMapAlgHom_injective`, `Pi.toFractionRingAlgHom`, `Pi.toFractionRingAlgHom_def`, `Pi.toFractionRingAlgHom_apply`, `Pi.toFractionRingAlgHom_injective`, `Pi.exists_injective_algHom_pi_fractionRing`, `Subalgebra.eq_bot_of_finiteDimensional_of_isDomain`, `Subalgebra.le_range_algebraMapAlgHom_of_finiteDimensional_pi_of_isDomain`, `Subalgebra.finite_finiteDimensional_pi_of_isDomain`, `Subalgebra.finite_finiteDimensional_of_injective`.
- **Finitely generated abelian group algebras (`CommGroup`, `MonoidAlgebra`)**: `MonoidAlgebra.piAlgEquiv`, `MonoidAlgebra.piAlgEquiv_def`, `MonoidAlgebra.coeff_piAlgEquiv`, `MonoidAlgebra.piAlgEquiv_single`, `MonoidAlgebra.coeff_piAlgEquiv_symm`, `CommGroup.exists_mulEquiv_free_prod_finite_of_fg`, `MonoidAlgebra.nonempty_algEquiv_pi_fin_of_finite`, `MonoidAlgebra.isDomain_pi_multiplicative_int`, `MonoidAlgebra.exists_algEquiv_pi_laurent_of_fg`, `MonoidAlgebra.finite_finiteDimensional_subalgebra_of_fg`, `MonoidAlgebra.exists_injective_algHom_pi_field_of_fg`.
- **Cancellative commutative monoids (`Algebra.GrothendieckGroup`, `MonoidAlgebra`)**: `MonoidAlgebra.injective_mapDomainAlgHom_grothendieckGroup`, `Algebra.GrothendieckGroup.fg_of_fg`, `MonoidAlgebra.finite_finiteDimensional_subalgebra_of_cancel_fg`, `MonoidAlgebra.exists_injective_algHom_pi_field_of_cancel_fg`.
- **Affine Zariski Chinese Remainder decomposition (`MvPolynomial`)**: `MvPolynomial.isCoprime_vanishingIdeal_of_disjoint`, `MvPolynomial.isDomain_quotient_vanishingIdeal_of_isIrreducible`, `MvPolynomial.eq_iInf_vanishingIdeal_of_isRadical_of_cover`, `MvPolynomial.quotientAlgEquivPiQuotientVanishingIdeal`, `MvPolynomial.quotientAlgEquivPiQuotientVanishingIdeal_mk`, `MvPolynomial.finite_finiteDimensional_subalgebra_quotient_of_disjoint_components`, `MvPolynomial.exists_injective_algHom_pi_field_quotient_of_disjoint_components`.
- **Witnesses**: `MonoidAlgebra.subalgebra_eq_bot_complex_int`, `MonoidAlgebra.nonempty_algEquiv_complex_zmod_two_fin_two`, `MonoidAlgebra.exists_finiteDimensional_subalgebra_ne_bot_complex_zmod_two`, `Subalgebra.exists_finiteDimensional_ne_bot_real_complex`, `MvPolynomial.exists_disjoint_components_complex_fin_one`.

**Literature-linked results**

- *theorem, close match* — Scalar rigidity in domains over algebraically closed fields and structure of finitely generated abelian group algebras. (36 declarations; Gilmer 1984; Eisenbud 1995; Atiyah & Macdonald 1969)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*


### Symmetric Frobenius Self-Duality of Group Algebras

`PaperLib.Algebra.MonoidAlgebra.FrobeniusDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/FrobeniusDuality.lean) · 8 public theorems · 2 definitions · 230 lines

For any commutative ring `k` and group `G`, the group algebra `MonoidAlgebra k G` carries a canonical `k`-bilinear pairing `(x, y) ↦ (x * y).coeff 1` induced by extracting the identity coefficient. This module establishes the fundamental properties of this pairing for arbitrary (possibly infinite) groups `G` and constructs the explicit symmetric Frobenius self-duality isomorphism `MonoidAlgebra k G ≃ₗ[k] Module.Dual k (MonoidAlgebra k G)` when `G` is finite:

1. **Frobenius trace pairing (`PaperLib.Algebra.MonoidAlgebra.frobeniusTracePairing`)**: defines the `k`-linear map `x ↦ (y ↦ (x * y).coeff 1)` into `Module.Dual k (MonoidAlgebra k G)` and gives its monomial evaluation formula `frobeniusTracePairing_single_single`.
2. **Symmetry, Frobenius associativity, and injectivity**: proves `frobeniusTracePairing_symm`, `frobeniusTracePairing_mul_left`, and `frobeniusTracePairing_injective` for arbitrary (possibly infinite) groups `G`.
3. **Finite-group self-duality equivalence**: upgrades `frobeniusTracePairing` to the `k`-linear equivalence `frobeniusTraceLinearEquiv` for `[Finite G]`, with explicit inverse formula `φ ↦ ∑ g : G, MonoidAlgebra.single g (φ (MonoidAlgebra.single g⁻¹ 1))` and coefficient formula `((frobeniusTraceLinearEquiv k G).symm φ).coeff g = φ (MonoidAlgebra.single g⁻¹ 1)`.

**Main definitions**

- `PaperLib.Algebra.MonoidAlgebra.frobeniusTracePairing`: the `k`-linear Frobenius trace pairing `MonoidAlgebra k G →ₗ[k] Module.Dual k (MonoidAlgebra k G)` sending `x` to `y ↦ (x * y).coeff 1`.
- `PaperLib.Algebra.MonoidAlgebra.frobeniusTraceLinearEquiv`: the `k`-linear self-duality isomorphism `MonoidAlgebra k G ≃ₗ[k] Module.Dual k (MonoidAlgebra k G)` for a finite group `G`.

**Main results**

- `PaperLib.Algebra.MonoidAlgebra.frobeniusTracePairing_apply`, `PaperLib.Algebra.MonoidAlgebra.frobeniusTracePairing_single_single`: evaluation and monomial formulas for `frobeniusTracePairing`.
- `PaperLib.Algebra.MonoidAlgebra.frobeniusTracePairing_symm`, `PaperLib.Algebra.MonoidAlgebra.frobeniusTracePairing_mul_left`, `PaperLib.Algebra.MonoidAlgebra.frobeniusTracePairing_injective`: symmetry, Frobenius associativity, and injectivity for arbitrary groups `G`.
- `PaperLib.Algebra.MonoidAlgebra.frobeniusTraceLinearEquiv_apply`, `PaperLib.Algebra.MonoidAlgebra.frobeniusTraceLinearEquiv_symm_apply`, `PaperLib.Algebra.MonoidAlgebra.frobeniusTraceLinearEquiv_symm_coeff`: forward evaluation, inverse sum formula, and `[Fintype]`-free coefficient formula for `frobeniusTraceLinearEquiv`.

**Literature-linked results**

- *theorem, close match* — Proves monomial evaluation, symmetry, Frobenius associativity, and injectivity of the trace pairing for arbitrary groups G, plus explicit inverse formulas for finite group self-duality. (8 declarations; Lam 1999; Dwyer, Greenlees & Iyengar 2006)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Dwyer, Greenlees & Iyengar 2006](https://doi.org/10.1016/j.aim.2005.11.004), *Duality in algebra and topology*


### Jennings' Filtration Invariants and Modular Poincaré Polynomial

`PaperLib.Algebra.MonoidAlgebra.Jennings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/Jennings.lean) · 15 public theorems · 0 definitions · 947 lines

When $F$ is a field of prime characteristic $p$ and $G$ is a finite $p$-group, Jennings' PBW basis (`PaperLib.Algebra.MonoidAlgebra.JenningsBasis`) filters $\Delta_F(G)^m$. This yields nilpotency of $\Delta_F(G)$, locality of $F[G]$, uniqueness of the maximal two-sided ideal $\Delta_F(G)$, generation from $\Delta_F(G)/\Delta_F(G)^2$, $\dim_F(\Delta_F(G)/\Delta_F(G)^2) = \mathrm{rank}(G)$, and the Jennings Poincaré polynomial recovering $|\Gamma_w(G)/\Gamma_{w+1}(G)|$ from $F[G]$.

**Main declarations**

- `MonoidAlgebra.augmentationIdeal_pow_eq_bot_of_isPGroup`, `MonoidAlgebra.isUnit_iff_augmentation_ne_zero`, `MonoidAlgebra.isLocalRing_of_isPGroup`, `MonoidAlgebra.isMaximal_ker_augmentation_of_isPGroup`, `MonoidAlgebra.eq_ker_augmentation_of_isMaximal`, `MonoidAlgebra.subalgebra_eq_top_of_ker_le_sup_sq`, `MonoidAlgebra.adjoin_eq_top_of_span_quotient_sq`, `MonoidAlgebra.span_units_eq_top_of_ker_le_sup_sq`, `MonoidAlgebra.subgroup_eq_top_of_ker_le_sup_sq`, `MonoidAlgebra.finrank_ker_augmentation_quotient_sq_eq_rank`, `MonoidAlgebra.finrank_ker_augmentation_sub_finrank_sq_eq_rank`, `MonoidAlgebra.jennings_poincare_polynomial`, `MonoidAlgebra.restrictedLowerPCentralSeries_quotient_card_eq_of_finrank_pow_eq`, `MonoidAlgebra.restrictedLowerPCentralSeries_quotient_card_eq_of_finrank_quotient_eq`, `MonoidAlgebra.restrictedLowerPCentralSeries_quotient_card_eq_of_algEquiv`.

**Literature-linked results**

- *theorem, close match* — Nilpotency and maximality of the modular augmentation ideal of a finite p-group, locality of F[G], and Jennings' graded dimension invariants. (15 declarations; Jennings 1941; Lazard 1954)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Jennings 1941](https://doi.org/10.1090/s0002-9947-1941-0004626-6), *The structure of the group ring of a p-group over a modular field*; [Lazard 1954](https://doi.org/10.24033/asens.1021), *Sur les groupes nilpotents et les anneaux de Lie*


### Modular Dimension Subgroups and Jennings' PBW Basis Theorem

`PaperLib.Algebra.MonoidAlgebra.JenningsBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/JenningsBasis.lean) · 11 public theorems · 5 definitions · 1,187 lines

For a ring $R$ and group $G$ with augmentation ideal $\Delta_R(G) = \ker(\varepsilon_{R,G})$, the $n$-th modular dimension subgroup is $D_n(R[G]) = \{g \in G \mid g - 1 \in \Delta_R(G)^n\}$. Over a prime-characteristic commutative ring, $D_n(R[G])$ satisfies commutator and $p$-power filtration laws, whence Zassenhaus's restricted lower $p$-central series satisfies $\Gamma_n(G) \le D_n(R[G])$.

**Main declarations**

- `MonoidAlgebra.dimensionSubgroup`, `MonoidAlgebra.dimensionSubgroup_def`, `MonoidAlgebra.mem_dimensionSubgroup_iff`, `MonoidAlgebra.dimensionSubgroup_zero`, `MonoidAlgebra.dimensionSubgroup_one`, `MonoidAlgebra.dimensionSubgroup_antitone`, `MonoidAlgebra.instNormalDimensionSubgroup`, `MonoidAlgebra.commutator_dimensionSubgroup_le`, `MonoidAlgebra.pow_prime_mem_dimensionSubgroup`, `MonoidAlgebra.restrictedLowerPCentralSeries_le_dimensionSubgroup`, `MonoidAlgebra.exists_restrictedLowerPCentralSeries_eq_bot`, `MonoidAlgebra.exists_jenningsBasis`, `MonoidAlgebra.dimensionSubgroup_eq_restrictedLowerPCentralSeries`.

**Literature-linked results**

- *theorem, close match* — Commutator and p-power filtration properties of modular dimension subgroups and Jennings' basis theorem. (11 declarations; Jennings 1941; Lazard 1954)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Jennings 1941](https://doi.org/10.1090/s0002-9947-1941-0004626-6), *The structure of the group ring of a p-group over a modular field*; [Lazard 1954](https://doi.org/10.24033/asens.1021), *Sur les groupes nilpotents et les anneaux de Lie*


### Multivariate Laurent Polynomial Algebras, Monomial Units, and Automorphism Groups

`PaperLib.Algebra.MonoidAlgebra.Laurent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/Laurent.lean) · 47 public theorems · 13 definitions · 727 lines

Given a commutative ring `R` and a finite index type `ι`, the multivariate Laurent polynomial algebra `R[x_i^{\pm 1} \mid i \in \iota]` is modeled canonically as `AddMonoidAlgebra R (ι → ℤ)`:

1. **Two unique sums and unit classification** (`AddMonoidAlgebra.instTwoUniqueSumsFunInt`, `AddMonoidAlgebra.laurentX`, `AddMonoidAlgebra.laurentUnit`, `AddMonoidAlgebra.laurentXUnit`, `AddMonoidAlgebra.laurent_isUnit_iff_exists_smul_single`, `AddMonoidAlgebra.laurentUnitsEquiv`): via `Finsupp.equivFunOnFinite`, any finite product `ι → ℤ` has `TwoUniqueSums`, so over an integral domain `R` every unit of `AddMonoidAlgebra R (ι → ℤ)` is a scalar multiple `c • single α 1` (`c ∈ Rˣ`, `α : ι → ℤ`), identifying `(AddMonoidAlgebra R (ι → ℤ))ˣ ≃* Rˣ × Multiplicative (ι → ℤ)`.
2. **Monomial–matrix automorphisms** (`AddMonoidAlgebra.pullbackScale`, `AddMonoidAlgebra.laurentAut`, `AddMonoidAlgebra.laurentAut_mul`, `AddMonoidAlgebra.laurentAut_symm`, `AddMonoidAlgebra.laurentAut_injective`): for `λ : ι → Rˣ` and `M ∈ GL ι ℤ`, `laurentAut λ M` is the `R`-algebra automorphism sending `x_i` to `λ_i • x^{M e_i}` and `x^α` to `(∏ i, λ_i^{α_i}) • x^{M α}`, with explicit composition and inversion laws.
3. **Semidirect product classification** (`AddMonoidAlgebra.laurentAutAction`, `AddMonoidAlgebra.semidirectToLaurentAut`, `AddMonoidAlgebra.existsUnique_laurentAut`, `AddMonoidAlgebra.laurentAutMulEquivSemidirect`, `AddMonoidAlgebra.laurentAutMatrixHom`, `AddMonoidAlgebra.laurentAutScale`): over any integral domain `R`, `(ι → Rˣ) ⋊[laurentAutAction R ι] GL ι ℤ ≃* (AddMonoidAlgebra R (ι → ℤ) ≃ₐ[R] ...)` with explicit matrix and scaling projections.
4. **Domain-authentic witnesses** on `AddMonoidAlgebra ℚ (Fin 2 → ℤ)`.

**Main declarations**

- `AddMonoidAlgebra.instTwoUniqueSumsFunInt`, `AddMonoidAlgebra.laurentX`, `AddMonoidAlgebra.laurentUnit`, `AddMonoidAlgebra.laurentXUnit`, `AddMonoidAlgebra.laurentUnitsEquiv`, `AddMonoidAlgebra.laurent_isUnit_iff_exists_smul_single`: generators, monomial units, and unit group classification.
- `AddMonoidAlgebra.scalePow`, `AddMonoidAlgebra.pullbackScale`, `AddMonoidAlgebra.laurentAutHom`, `AddMonoidAlgebra.laurentAut`, `AddMonoidAlgebra.laurentAut_mul`, `AddMonoidAlgebra.laurentAut_symm`, `AddMonoidAlgebra.laurentAut_injective`: monomial–matrix automorphisms and their algebraic calculus.
- `AddMonoidAlgebra.laurentAutAction`, `AddMonoidAlgebra.semidirectToLaurentAut`, `AddMonoidAlgebra.existsUnique_laurentAut`, `AddMonoidAlgebra.laurentAutMulEquivSemidirect`, `AddMonoidAlgebra.laurentAutMatrixHom`, `AddMonoidAlgebra.laurentAutScale`: semidirect product decomposition of `Aut_R(R[ι → ℤ])` over an integral domain.

**Literature-linked results**

- *theorem, close match* — Trivial-units theorem for multivariate Laurent polynomial rings over domains and classification of R-algebra automorphisms via GL_n(Z) ⋉ (R×)^n. (47 declarations; Gilmer 1984; Bruns & Gubeladze 2009)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*


### Nil Augmentation Ideals and the Connell–Passman Local Finiteness Conjecture

`PaperLib.Algebra.MonoidAlgebra.NilAugmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/NilAugmentation.lean) · 13 public theorems · 1 definitions · 512 lines

Flags: states conjecture(s)

This module defines `PaperLib.MonoidAlgebra.NilAugmentationLocallyFiniteConjecture`, the open problem of Connell (1963) and Passman asking whether a group $G$ whose group-algebra augmentation ideal $\ker(\varepsilon \colon F[G] \to F)$ over a field $F$ is nil must be locally finite. All structural theorems and sharpness witnesses in this module are proved unconditionally under standard Lean axioms:

- In prime characteristic $p$, nilness of the augmentation ideal forces $G$ to be a $p$-group.
- In characteristic $0$, nilness of the augmentation ideal forces $G$ to be trivial (and hence locally finite), yielding equivalence between the general-field and prime-characteristic $p$-group formulations of the conjecture.
- For commutative groups $G$, nilness of the augmentation ideal unconditionally implies local finiteness.
- Realizability and sharpness witnesses demonstrate that nilness holds on $\mathbb{F}_2[C_2]$, whereas local finiteness fails without nilness ($\mathbb{F}_2[\mathbb{Z}]$) and nilness fails on finite groups when $\mathrm{char}(F) \nmid |G|$ ($\mathbb{F}_3[C_2]$).

**Main definitions**

- `PaperLib.MonoidAlgebra.NilAugmentationLocallyFiniteConjecture`: the Connell–Passman nil augmentation conjecture over fields.

**Main results**

- `PaperLib.MonoidAlgebra.nilAugmentationLocallyFiniteConjecture_def` and `PaperLib.MonoidAlgebra.nilAugmentationLocallyFiniteConjecture_iff`: definitional and unfolding APIs.
- `PaperLib.MonoidAlgebra.isPGroup_of_charP_of_nil_ker_augmentation`: in prime characteristic $p$, a nil augmentation ideal forces $G$ to be a $p$-group.
- `PaperLib.MonoidAlgebra.subsingleton_of_charZero_of_nil_ker_augmentation` and `PaperLib.MonoidAlgebra.isLocallyFinite_of_charZero_of_nil_ker_augmentation`: in characteristic $0$, a nil augmentation ideal forces $G$ to be trivial and locally finite.
- `PaperLib.MonoidAlgebra.nilAugmentationLocallyFiniteConjecture_iff_charP_isPGroup`: equivalence of the general conjecture with its restriction to prime-characteristic fields and $p$-groups.
- `PaperLib.MonoidAlgebra.isLocallyFinite_of_commGroup_of_nil_ker_augmentation`: unconditional abelian case.
- `PaperLib.MonoidAlgebra.forall_mem_ker_augmentation_isNilpotent_zmod_two`, `PaperLib.MonoidAlgebra.not_isLocallyFinite_multiplicative_int`, and `PaperLib.MonoidAlgebra.not_isNilpotent_single_sub_one_zmod_three`: realizability and sharpness results.

**Literature-linked results**

- *conjecture, exact match* — The open Connell–Passman nil augmentation ideal conjecture asking whether every group G whose group-algebra augmentation ideal ker(ε : F[G] → F) over a field F is nil must be locally finite. (1 declaration; Connell 1963; Passman 1977)
- *theorem, close match* — Characteristic-0 triviality, characteristic-p p-group reduction, unconditional abelian local finiteness, and sharpness witnesses for nil augmentation ideals. (13 declarations; Connell 1963; Passman 1977)

**Sources**: Okniński 1991, *Semigroup algebras*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Connell 1963](https://doi.org/10.4153/cjm-1963-067-0), *On the Group Ring*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*


### Partial Augmentations, Luthar–Passi Character Expansion, and Torsion/Idempotent Bounds

`PaperLib.Algebra.MonoidAlgebra.PartialAugmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/PartialAugmentation.lean) · 39 public theorems · 3 definitions · 650 lines

This module develops the conjugacy-class partial augmentation calculus on group rings `MonoidAlgebra R G`, together with the Luthar–Passi character expansion, the weighted Parseval identity, the Hales–Luthar–Passi bounds on finite-order elements, and the Zalesskii and Weiss bounds on group-ring idempotents over finite groups under standard Lean axioms:

1. **Partial augmentations (`def:pa-partial-augmentation`, `lem:pa-basic-properties`)**: defines `MonoidAlgebra.partialAugmentation y u` via `MonoidAlgebra.classTraceLinearMap`, proving its support-sum formula, conjugacy invariance, basis evaluations, linearity, traciality, ring-map functoriality, and augmentation decomposition.
2. **Luthar–Passi formula and Parseval identity (`thm:pa-luthar-passi-parseval`)**: extends irreducible complex characters to `ℂ[G]` via `MonoidAlgebra.irreducibleCharEval` and proves the Luthar–Passi character expansion and weighted Parseval identity.
3. **Hales–Luthar–Passi torsion bounds (`thm:pa-torsion-bounds`)**: bounds character norms and partial augmentations of finite-order elements in `ℂ[G]` and `ℤ[G]`.
4. **Zalesskii, Weiss, and Cauchy–Schwarz idempotent bounds (`thm:pa-idempotent-bounds`)**: relates `ε_1(e)` to `finrank_ℂ (ℂ[G] e)`, proves Zalesskii's rationality and strict `[0, 1]` theorem, establishes the idempotent Parseval and Weiss bounds, and proves the Cauchy–Schwarz conjugacy-class subset-sum bound `(∑_{C ∈ S} ε_C(e))² ≤ |G|` in `ℚ[G]`.
5. **Symmetric-group witness (`rem:pa-s3-witness`)**: exhibits the non-central idempotent `(1 / 2) • (1 + (0 1))` in `ℚ[S₃]` with partial augmentations `1 / 2` at `1` and `(0 1)`.

**Main declarations**

- `MonoidAlgebra.partialAugmentation`, `MonoidAlgebra.partialAugmentation_eq_sum`, `MonoidAlgebra.partialAugmentation_mul_comm`, `MonoidAlgebra.partialAugmentation_mapRingHom`, `MonoidAlgebra.sum_classTrace_conjClasses_eq_augmentation`.
- `MonoidAlgebra.irreducibleCharEval`, `MonoidAlgebra.irreducibleCharEval_eq_sum_conjClasses`, `MonoidAlgebra.card_mul_partialAugmentation_eq_sum_characterTable`, `MonoidAlgebra.card_mul_sum_norm_sq_classTrace_div_eq_sum_norm_sq_char`.
- `MonoidAlgebra.norm_irreducibleCharEval_le_characterDegree`, `MonoidAlgebra.sum_norm_sq_classTrace_div_le_one_of_pow_eq_one`, `MonoidAlgebra.norm_sq_partialAugmentation_le_card_conjClass_of_pow_eq_one`, `MonoidAlgebra.sq_partialAugmentation_int_le_card_conjClass_of_isOfFinOrder`, `MonoidAlgebra.sq_partialAugmentation_int_le_card_of_isOfFinOrder`.
- `MonoidAlgebra.card_mul_partialAugmentation_one_eq_finrank_of_isIdempotentElem`, `MonoidAlgebra.exists_rat_partialAugmentation_one_of_isIdempotentElem`, `MonoidAlgebra.sum_norm_sq_classTrace_div_le_of_isIdempotentElem`, `MonoidAlgebra.norm_sq_partialAugmentation_le_of_isIdempotentElem`, `MonoidAlgebra.sq_sum_classTrace_rat_le_card_of_isIdempotentElem`, `MonoidAlgebra.sq_partialAugmentation_rat_le_card_of_isIdempotentElem`.
- `MonoidAlgebra.permFinThreeSwapIdempotent`, `MonoidAlgebra.isIdempotentElem_permFinThreeSwapIdempotent`.

**Literature-linked results**

- *theorem, close match* — Luthar–Passi character formula, Parseval identity, and Zalesskii–Weiss bounds on partial augmentations of idempotents and torsion units. (39 declarations; Luthar & Passi 1989; Marciniak, Ritter, Sehgal & Weiss 1987; Weiss 1988)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Luthar & Passi 1989](https://doi.org/10.1007/bf02874643), *Zassenhaus conjecture for A5*; [Marciniak, Ritter, Sehgal & Weiss 1987](https://doi.org/10.1016/0022-314x(87)90037-0), *Torsion units in integral group rings of some metabelian groups, II*; [Weiss 1988](https://doi.org/10.2307/2007056), *Rigidity of p-adic p-Torsion*


### Partial Augmentation Power Formula and Prime Spectrum of Normalized Units

`PaperLib.Algebra.MonoidAlgebra.PartialAugmentationPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/PartialAugmentationPower.lean) · 16 public theorems · 2 definitions · 818 lines

For a finite group `G` and torsion units in the integral group ring `ℤ[G]`, this module establishes three foundational results on conjugacy-class partial augmentations `MonoidAlgebra.classTraceLinearMap ℤ G`:

1. **Integer powers of conjugacy classes**: `ConjClasses.zpow` lifts `g ↦ g ^ k` (`k : ℤ`) to `ConjClasses G`, extending `ConjClasses.pow` and `ConjClasses.orderOf`.
2. **Prime-order partial augmentations and the prime spectrum of `V(ℤ[G])`**: for a normalized torsion unit `u ∈ normalizedUnits ℤ G` of prime order `p`, partial augmentations vanish off conjugacy classes of order `p` and sum to `1` over classes of order `p`, yielding `Monoid.primeSpectrum (normalizedUnits ℤ G) = Monoid.primeSpectrum G`.
3. **Coprime-power partial augmentation formula (Margolis–del Río)**: for a torsion unit `u` satisfying `u ^ n = 1` (`0 < n`) and any `r` coprime to `n` (in `ℕ` or `ℤ`), the partial augmentation of `u ^ r` at a conjugacy class `C` equals the sum of the partial augmentations of `u` over all conjugacy classes `D` whose `r`-th power equals `C`. The proof proceeds directly under standard Lean axioms via the Galois action of `CyclotomicField (n * Nat.card G) ℚ` on Fourier projections of the bimodule endomorphism `L_u R_{g⁻¹}`.

**Main declarations**

- `ConjClasses.zpow`, `ConjClasses.zpow_def`, `ConjClasses.zpow_mk`, `ConjClasses.zpow_natCast`, `ConjClasses.zpow_zero`, `ConjClasses.zpow_one`, `ConjClasses.zpow_neg_one`, `ConjClasses.zpow_mul`, `ConjClasses.zpow_eq_of_modEq_orderOf`, `ConjClasses.orderOf_zpow_of_coprime`: integer-power operations on conjugacy classes.
- `MonoidAlgebra.sum_classTraceLinearMap_finset_eq_augmentation`: finite-sum augmentation identity.
- `MonoidAlgebra.classTraceLinearMap_eq_zero_of_prime_order_ne`, `MonoidAlgebra.sum_classTraceLinearMap_prime_order_eq_one`, `MonoidAlgebra.primeSpectrum_normalizedUnits`: prime-order vanishing, unit-sum identity, and equality of prime spectra between `normalizedUnits ℤ G` and `G`.
- `MonoidAlgebra.classTraceLinearMap_pow_eq_sum_of_coprime`, `MonoidAlgebra.classTraceLinearMap_zpow_eq_sum_of_coprime`: coprime-power partial augmentation formulas for natural and integer exponents.
- `MonoidAlgebra.partialAugmentationPower_perm_fin_three_witness`: concrete non-vacuity witness in `ℤ[Equiv.Perm (Fin 3)]`.

**Literature-linked results**

- *theorem, close match* — Power formulas and prime-divisor constraints for partial augmentations of normalized torsion units in integral group rings. (16 declarations; Luthar & Passi 1989; Hertweck 2006; Valenti 1994)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Luthar & Passi 1989](https://doi.org/10.1007/bf02874643), *Zassenhaus conjecture for A5*; [Hertweck 2006](https://doi.org/10.1142/s1005386706000290), *On the Torsion Units of Some Integral Group Rings*; [Valenti 1994](https://doi.org/10.1090/s0002-9939-1994-1186996-9), *Torsion Units in Integral Group Rings*


### Upper-Even Subsets, Atoms of `V(L)`, Parity Hyperplanes, and Finite Meet-Semilattices

`PaperLib.Algebra.MonoidAlgebra.SemilatticeAlgebra.Atoms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/SemilatticeAlgebra/Atoms.lean) · 67 public theorems · 17 definitions · 990 lines

This module classifies the atoms of `V(L) = PaperLib.FormalSum.SemilatticeAlgebra (ZMod 2) L` for any finite bounded lattice `L` (and more generally any finite meet-semilattice with top) without assuming distributivity or modularity, develops the atom-coordinate hyperplanes `P_l(L)` and parity-check code `P_⊥(L)`, and extends the Boolean algebra structure and atom classification to arbitrary finite meet-semilattices `S` via Mathlib's top-adjunction `WithTop S`:

1. **Upper-even subsets of finite posets with top**: `PaperLib.Order.existsUnique_upperEvenFinset` constructs the unique subset `PaperLib.Order.upperEvenFinset D` (`a^*(D)`) of any finite poset `D` with top element `⊤` satisfying `⊤ ∈ PaperLib.Order.upperEvenFinset D` and `Even {x ∈ PaperLib.Order.upperEvenFinset D | m ≤ x}.ncard` for every `m ≠ ⊤`.
2. **Atoms of `V(L)`**: for any finite meet-semilattice `L` with top, `PaperLib.FormalSum.SemilatticeAlgebra.latticeAtom l` (`a^l`) is an atom of `V(L)` (`isAtom_latticeAtom`), every atom `b` equals `latticeAtom (minMulIndex b)`, and when `L` is a bounded lattice `minMulIndex` agrees with `supSupport` (`⋁ b`), yielding the canonical bijection `PaperLib.FormalSum.SemilatticeAlgebra.atomEquiv : L ≃ {a : V(L) // IsAtom a}`.
3. **Atom-coordinate hyperplanes and parity-check codes**: `PaperLib.FormalSum.SemilatticeAlgebra.atomCoord l` (`|x|_l`) and `PaperLib.FormalSum.SemilatticeAlgebra.paritySublattice l` (`P_l(L)`) satisfy `paritySublattice l = Set.Iic (latticeAtom l + 1)`, the closed-interval splitting identities `Icc_inter_paritySublattice` and `Icc_diff_paritySublattice`, the top coordinate formula `atomCoord_top` (`|x|_⊤ = x.coeff ⊤`), and when `[BoundedOrder L]` the bottom parity-check formula `atomCoord_bot` (`x ∈ P_⊥(L) ↔ Even x.support.card`).
4. **Finite meet-semilattices without top (`WithTop S`)**: Mathlib's top-adjunction `WithTop S` carries explicit bounded-lattice operations `withTopLattice` and `withTopBoundedOrder`, and `embedAdjoinTop : V(S) →ₙ+* V(WithTop S)` identifies `V(S)` onto `paritySublattice (⊤ : WithTop S) = Set.Iic (of ⊤ + latticeAtom ⊤)`, equipping `V(S)` with `finiteBooleanRing`, `finiteBooleanAlgebra`, `orderIsoAdjoinTopIic`, and `finiteAtomEquiv`.

**Main definitions**

- `PaperLib.Order.upperEvenFinset`: unique upper-even subset of a finite poset with top.
- `PaperLib.FormalSum.SemilatticeAlgebra.supSupport`, `PaperLib.FormalSum.SemilatticeAlgebra.latticeAtom`, `PaperLib.FormalSum.SemilatticeAlgebra.atomEquiv`: support supremum, canonical atoms `a^l`, and atom bijection of `V(L)`.
- `PaperLib.FormalSum.SemilatticeAlgebra.atomCoord`, `PaperLib.FormalSum.SemilatticeAlgebra.paritySublattice`: atom-coordinate functionals and codimension-one parity hyperplanes.
- `PaperLib.FormalSum.SemilatticeAlgebra.withTopLattice`, `PaperLib.FormalSum.SemilatticeAlgebra.withTopBoundedOrder`, `PaperLib.FormalSum.SemilatticeAlgebra.embedAdjoinTop`, `PaperLib.FormalSum.SemilatticeAlgebra.retractAdjoinTop`, `PaperLib.FormalSum.SemilatticeAlgebra.finiteOne`, `PaperLib.FormalSum.SemilatticeAlgebra.finiteBooleanRing`, `PaperLib.FormalSum.SemilatticeAlgebra.finiteBooleanAlgebra`, `PaperLib.FormalSum.SemilatticeAlgebra.orderIsoAdjoinTopIic`, `PaperLib.FormalSum.SemilatticeAlgebra.finiteAtomEquiv`: Boolean algebra and atom bijection for finite meet-semilattices via `WithTop S`.

**Main results**

- `PaperLib.Order.existsUnique_upperEvenFinset`, `PaperLib.Order.upperEvenFinset_spec`, `PaperLib.Order.upperEvenFinset_unique`: existence and uniqueness of upper-even subsets.
- `PaperLib.FormalSum.SemilatticeAlgebra.of_mul_eq_zero_of_isAtom_of_lt`, `PaperLib.FormalSum.SemilatticeAlgebra.supSupport_latticeAtom`, `PaperLib.FormalSum.SemilatticeAlgebra.latticeAtom_bot`, `PaperLib.FormalSum.SemilatticeAlgebra.latticeAtom_of_isAtom`, `PaperLib.FormalSum.SemilatticeAlgebra.isAtom_latticeAtom`, `PaperLib.FormalSum.SemilatticeAlgebra.latticeAtom_of_isAtom_orderTop`, `PaperLib.FormalSum.SemilatticeAlgebra.setOf_isAtom`, `PaperLib.FormalSum.SemilatticeAlgebra.card_zmod_two_eq_two_pow`: classification of atoms of `V(L)`.
- `PaperLib.FormalSum.SemilatticeAlgebra.paritySublattice_eq_Iic`, `PaperLib.FormalSum.SemilatticeAlgebra.Icc_inter_paritySublattice`, `PaperLib.FormalSum.SemilatticeAlgebra.Icc_diff_paritySublattice`, `PaperLib.FormalSum.SemilatticeAlgebra.atomCoord_bot`, `PaperLib.FormalSum.SemilatticeAlgebra.mem_paritySublattice_bot_iff`, `PaperLib.FormalSum.SemilatticeAlgebra.atomCoord_top`: hyperplane interval splitting and parity-check code.
- `PaperLib.FormalSum.SemilatticeAlgebra.range_embedAdjoinTop_eq_paritySublattice`, `PaperLib.FormalSum.SemilatticeAlgebra.range_embedAdjoinTop_eq_Iic`, `PaperLib.FormalSum.SemilatticeAlgebra.setOf_coe_isAtom_adjoinTopIic`: top-adjunction range and atom identification.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Solomon 1967](https://doi.org/10.1016/s0021-9800(67)80064-4), *The Burnside algebra of a finite group*


### Semilattice Algebras, Boolean Structure over `𝔽₂`, and Unconditional Boolean Division

`PaperLib.Algebra.MonoidAlgebra.SemilatticeAlgebra.Boolean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/SemilatticeAlgebra/Boolean.lean) · 89 public theorems · 9 definitions · 822 lines

This module constructs the semilattice algebra `PaperLib.FormalSum.SemilatticeAlgebra R L` (`R[L]`) of an arbitrary meet-semilattice `L` over a semiring `R`, together with its specialization `V(L) = PaperLib.FormalSum.SemilatticeAlgebra (ZMod 2) L` over `𝔽₂` and the unconditional closed-interval formula for linear equations `a * x = b` in any Boolean ring:

1. **Unconditional Boolean ring division**: for any `BooleanRing B` endowed with `BooleanRing.toBooleanAlgebra`, the equation `a * x = b` has solution set `Set.Icc b (a + b + 1)` unconditionally (`PaperLib.BooleanRing.mul_eq_iff_mem_Icc`, `PaperLib.BooleanRing.setOf_mul_eq`), and `(∃ x, a * x = b) ↔ b ≤ a ↔ b ≤ a + b + 1`.
2. **Semilattice algebras over general semirings**: `PaperLib.FormalSum.SemilatticeAlgebra R L` carries `NonUnitalSemiring` / `NonUnitalCommSemiring` / `NonUnitalRing` / `NonUnitalCommRing` structures with `of l * of m = of (l ⊓ m)`, and when `[OrderTop L]` upgrades to `Semiring` / `CommSemiring` / `Ring` / `CommRing` / `Algebra R` with `1 = of ⊤`, canonically isomorphic to `PaperLib.FormalSum.FormalSumAlgebra R (PaperLib.FormalSum.semilatticeFormalSumKernel R L)` via `PaperLib.FormalSum.SemilatticeAlgebra.equivFormalSumAlgebra`.
3. **Boolean ring, Boolean algebra, and support bijection over `ZMod 2`**: for any (finite or infinite) meet-semilattice `L`, `PaperLib.FormalSum.SemilatticeAlgebra (ZMod 2) L` satisfies `x + x = 0` and `x * x = x`, corresponds bijectively to `Finset L` via `PaperLib.FormalSum.SemilatticeAlgebra.supportEquiv` with `(x + y).support = x.support ∆ y.support`, satisfies the diagonal filter formula `PaperLib.FormalSum.SemilatticeAlgebra.coeff_of_mul_self`, and when `[OrderTop L]` carries global `BooleanRing` and `BooleanAlgebra` instances with `of l ≤ of m ↔ l ≤ m` and the multiplicative basis criterion `PaperLib.FormalSum.SemilatticeAlgebra.isAtom_iff_forall_of_mul_mem` for atoms.

**Main definitions**

- `PaperLib.FormalSum.semilatticeFormalSumKernel`, `PaperLib.FormalSum.instIsCommFormalSumKernelSemilattice`: formal-sum kernel of a meet-semilattice.
- `PaperLib.FormalSum.SemilatticeAlgebra`, `PaperLib.FormalSum.SemilatticeAlgebra.coeff`, `PaperLib.FormalSum.SemilatticeAlgebra.ofFinsupp`, `PaperLib.FormalSum.SemilatticeAlgebra.single`, `PaperLib.FormalSum.SemilatticeAlgebra.of`, `PaperLib.FormalSum.SemilatticeAlgebra.support`, `PaperLib.FormalSum.SemilatticeAlgebra.equivFormalSumAlgebra`: semilattice algebra carrier and `FormalSumAlgebra` bridge.
- `PaperLib.FormalSum.SemilatticeAlgebra.supportEquiv`, `PaperLib.FormalSum.SemilatticeAlgebra.instBooleanRing`, `PaperLib.FormalSum.SemilatticeAlgebra.instBooleanAlgebra`: `𝔽₂` support equivalence and global Boolean ring/algebra structures when `[OrderTop L]`.

**Main results**

- `PaperLib.BooleanRing.le_iff_mul_eq_left`, `PaperLib.BooleanRing.mul_eq_iff_mem_Icc`, `PaperLib.BooleanRing.setOf_mul_eq`, `PaperLib.BooleanRing.le_add_add_one_iff_le`, `PaperLib.BooleanRing.exists_mul_eq_iff_le_add_add_one`, `PaperLib.BooleanRing.exists_mul_eq_iff_le`: unconditional Boolean division theorem.
- `PaperLib.FormalSum.SemilatticeAlgebra.support_add`, `PaperLib.FormalSum.SemilatticeAlgebra.coeff_of_mul_self`, `PaperLib.FormalSum.SemilatticeAlgebra.eq_zero_of_forall_coeff_of_mul_self_eq_zero`: symmetric difference support rule and diagonal filter vanishing criterion.
- `PaperLib.FormalSum.SemilatticeAlgebra.of_le_of_iff`, `PaperLib.FormalSum.SemilatticeAlgebra.mul_eq_iff_mem_Icc`, `PaperLib.FormalSum.SemilatticeAlgebra.isAtom_iff_forall_of_mul_mem`: order embedding, Boolean division in `V(L)`, and multiplicative atom basis criterion.

**Sources**: [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Solomon 1967](https://doi.org/10.1016/s0021-9800(67)80064-4), *The Burnside algebra of a finite group*


### Bilinear Formal Sum Semirings and Commutative Kernels

`PaperLib.Algebra.MonoidAlgebra.SemilatticeAlgebra.FormalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/SemilatticeAlgebra/FormalSum.lean) · 64 public theorems · 11 definitions · 759 lines

This module constructs the formal sum algebra `PaperLib.FormalSum.FormalSumAlgebra R μ` (`R[G; μ]`) on finitely supported functions `G →₀ R` equipped with the bilinear convolution product determined by a multiplication kernel `μ : G → G → (G →₀ R)`:

1. **Commutative formal sum kernels**: `PaperLib.FormalSum.IsCommFormalSumKernel μ` axiomatizes symmetry (`μ g h = μ h g`), existence of a two-sided basis identity element `e : G` (`μ e g = Finsupp.single g 1` and `μ g e = Finsupp.single g 1`), and the four-index structure constant identity `(μ g h).sum (fun j c ↦ c * (μ j i) k) = (μ h i).sum (fun j c ↦ c * (μ j g) k)`, together with equivalence to the `∑ᶠ` formulation (`PaperLib.FormalSum.assoc_sum_iff_finsum_eq`, `PaperLib.FormalSum.IsCommFormalSumKernel.finsum_assoc`).
2. **Formal sum modules and bilinear multiplication**: `PaperLib.FormalSum.FormalSumAlgebra R μ` carries additive monoid (and group when `[Ring R]`), `R`-module, and bilinear multiplication structures with coordinate APIs (`coeff`, `ofFinsupp`, `single`, `support`), `sum` linearity lemmas, and the bidirectional equivalence between basis associativity `(single g * single h) * single i = single g * (single h * single i)` and the four-index sum identity when `μ` is symmetric.
3. **Commutative semiring and ring structures**: under `[PaperLib.FormalSum.IsCommFormalSumKernel μ]`, `PaperLib.FormalSum.FormalSumAlgebra R μ` is a `CommSemiring` (and a `CommRing` when `[CommRing R]`), and any basis index `e` satisfying `∀ g, μ e g = Finsupp.single g 1` satisfies `single e = 1` unconditionally (including when `Subsingleton R`).
4. **Monoid algebra specialization and scalar base change from `ℕ`**: `PaperLib.FormalSum.monoidFormalSumKernel` on a commutative monoid `G` satisfies `IsCommFormalSumKernel` and yields the ring isomorphism `PaperLib.FormalSum.formalSumAlgebraEquivMonoidAlgebra` onto `MonoidAlgebra R G`; pushing a natural-number kernel `μ₀` along `Nat.cast` via `PaperLib.FormalSum.mapNatKernel R μ₀` preserves `IsCommFormalSumKernel` and induces the canonical ring homomorphism `PaperLib.FormalSum.castNatFormalSumHom`.

**Main definitions**

- `PaperLib.FormalSum.IsCommFormalSumKernel`: commutative formal sum kernel class.
- `PaperLib.FormalSum.FormalSumAlgebra`, `PaperLib.FormalSum.FormalSumAlgebra.coeff`, `PaperLib.FormalSum.FormalSumAlgebra.ofFinsupp`, `PaperLib.FormalSum.FormalSumAlgebra.single`, `PaperLib.FormalSum.FormalSumAlgebra.support`: carrier and coordinate API.
- `PaperLib.FormalSum.FormalSumAlgebra.instCommSemiring`, `PaperLib.FormalSum.FormalSumAlgebra.instCommRing`: commutative semiring and ring instances.
- `PaperLib.FormalSum.monoidFormalSumKernel`, `PaperLib.FormalSum.formalSumAlgebraEquivMonoidAlgebra`: specialization to `MonoidAlgebra R G`.
- `PaperLib.FormalSum.mapNatKernel`, `PaperLib.FormalSum.castNatFormalSumHom`: scalar base change from `ℕ` to any commutative semiring `R`.

**Main results**

- `PaperLib.FormalSum.assoc_sum_iff_finsum_eq`, `PaperLib.FormalSum.IsCommFormalSumKernel.finsum_assoc`: equivalence between `Finsupp.sum` and `∑ᶠ` associativity formulations.
- `PaperLib.FormalSum.FormalSumAlgebra.single_mul_assoc_iff_assoc_sum`, `PaperLib.FormalSum.FormalSumAlgebra.single_mul_assoc_iff_finsum_eq`: basis associativity vs four-index sum identity.
- `PaperLib.FormalSum.FormalSumAlgebra.single_eq_one_of_forall_mul`: canonical basis identity characterization.
- `PaperLib.FormalSum.instIsCommFormalSumKernelMonoid`, `PaperLib.FormalSum.instIsCommFormalSumKernelMapNat`: kernel closure under commutative monoids and `Nat.cast` pushforward.

**Sources**: [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*


### Canonical Gradings, Splitting of Finite Abelian Group Algebras, and Kochetov's Theorem

`PaperLib.Algebra.MonoidAlgebra.SplitAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/SplitAbelian.lean) · 79 public theorems · 16 definitions · 1,020 lines

Flags: 1 formalization caveat

Develops canonical internal `Additive G`-gradings on `MonoidAlgebra K M` and `TauCeti.twistedMonoidAlgebra K G α`, the five-way splitting `TFAE` for finite abelian group algebras, uniqueness of Fourier splitting up to coordinate permutation, Kochetov's coboundary and splitting theorem for twisted group algebras, and concrete `[Nontrivial]` separating witnesses (`C₂` over `ℚ`, `C₂` over `ZMod 2`, `C₄` over `ℚ`, and `S₃` over `ℚ`).

**Main declarations**

- **Gradings (`MonoidAlgebra`)**: `gradeBy`, `gradeByEquivFinsupp`, `finrank_gradeBy`, `instGradedMonoidGradeBy`, `gradeByDecompose`, `instGradedAlgebraGradeBy`, `isInternal_gradeBy`, `grade`, `finrank_grade`, `instGradedAlgebraGrade`, `isInternal_grade`, `subgroupGrade`, `finrank_subgroupGrade`, `instGradedAlgebraSubgroupGrade`, `isInternal_subgroupGrade`.
- **Gradings (`TauCeti.TwistedMonoidAlgebra`)**: `grade`, `gradeLinearEquiv`, `finrank_grade`, `gradeDecompose`, `instGradedAlgebraGrade`, `isInternal_grade`, `gradedEquivOfCoboundary`, `monoidAlgebraGradedEquiv`.
- **Splitting `TFAE` & uniqueness (`MonoidAlgebra`)**: `hasEnoughRootsOfUnity_exponent_iff`, `natCard_ne_zero_of_hasEnoughRootsOfUnity`, `card_monoidHom_le_card`, `hasEnoughRootsOfUnity_of_card_le`, `algHomEquivChar`, `fourierAlgHom`, `charIdem`, `charIdem_mul_single`, `single_mul_charIdem`, `fourierAlgHom_charIdem`, `charIdem_mul_charIdem`, `isIdempotentElem_charIdem`, `sum_charIdem`, `fourierAlgEquiv`, `split_tfae`, `isMulCommutative_of_algEquiv_pi`, `comm_of_mulEquiv_monoidHom`, `algEquiv_pi_eq_comp_perm`, `algEquiv_pi_apply_eq_fourierAlgHom`.
- **Kochetov's theorem (`TauCeti.TwistedMonoidAlgebra`)**: `coboundaryOfAlgHom`, `exists_coboundary_of_algHom`, `gradedAlgEquivOfAlgHom`, `split_monoidAlgebra_of_pi_equiv`, `hasEnoughRootsOfUnity_of_algEquiv_pi`, `nonempty_monoidAlgebra_pi_self_of_algEquiv_pi`.
- **Witnesses (`MonoidAlgebra`)**: `hasEnoughRootsOfUnity_rat_zmod_two`, `nonempty_algEquiv_rat_zmod_two_fin_two`, `not_hasEnoughRootsOfUnity_zmod_two`, `not_nonempty_algEquiv_zmod_two`, `not_hasEnoughRootsOfUnity_rat_zmod_four`, `not_nonempty_algEquiv_rat_zmod_four`, `not_nonempty_algEquiv_perm_fin_three`.

**Literature-linked results**

- *theorem, close match* — Splitting criteria for finite abelian group algebras, uniqueness of Fourier decompositions, and Kochetov's splitting theorem for twisted group algebras. (79 declarations; Elduque & Kochetov 2013; Karpilovsky 1987)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Elduque & Kochetov 2013](https://doi.org/10.1090/surv/189), *Gradings on Simple Lie Algebras*; [Karpilovsky 1987](https://doi.org/10.1016/s0304-0208(08)x7098-7), *The Algebraic Structure of Crossed Products*


### Subgroup Augmentation Ideals, Coset Annihilators, and Finite Generation

`PaperLib.Algebra.MonoidAlgebra.SubgroupAnnihilator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/SubgroupAnnihilator.lean) · 73 public theorems · 9 definitions · 981 lines

For a unital associative ring `R` and a group `G` with subgroup `H ≤ G`, this module develops relative subgroup augmentation ideals, coset projections and quotient exactness, subgroup lattice order-embedding, normality `TFAE`, subset annihilators, Passman's cross-sided finite subgroup norm duality, ideal/group finite generation, and non-nilpotency over torsion-free rings.

**Main declarations**

- `MonoidAlgebra.leftSubgroupAugIdeal`, `MonoidAlgebra.rightSubgroupAugIdeal`, `MonoidAlgebra.leftCosetProj`, `MonoidAlgebra.rightCosetProj`, `MonoidAlgebra.quotientLeftSubgroupAugIdealEquiv`, `MonoidAlgebra.leftSubgroupAugIdealOrderEmbedding`, `MonoidAlgebra.normal_tfae`, `MonoidAlgebra.leftAnnihilatorIdeal`, `MonoidAlgebra.rightAnnihilatorIdeal`, `MonoidAlgebra.subgroupNorm`, `MonoidAlgebra.leftSubgroupAugIdeal_fg_iff`, `MonoidAlgebra.single_sub_one_pow_ne_zero`, `MonoidAlgebra.ker_augmentation_pow_ne_bot`.

**Literature-linked results**

- *theorem, close match* — Coset quotient exactness, subgroup-lattice embedding, normality characterizations, finite-subgroup norm annihilator duality, and finite-generation equivalence. (73 declarations; Passman 1977; Connell 1963)

**Sources**: [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; Okniński 1991, *Semigroup algebras*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Connell 1963](https://doi.org/10.4153/cjm-1963-067-0), *On the Group Ring*


### Normalized Subgroup Averages, Involution Positivity, and Regular Actions

`PaperLib.Algebra.MonoidAlgebra.SubgroupAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/SubgroupAverage.lean) · 58 public theorems · 6 definitions · 1,010 lines

Flags: 1 formalization caveat

Extends `TauCeti.groupAlgebraSubgroupAverage` (`TauCeti.Algebra.MonoidAlgebra.Torsion`) and the scoped `⋆`-algebra structure `GroupStarAlgebra` (`PaperLib.Algebra.Category.StarAlgCat.Adjunction`) with the algebraic, combinatorial, `⋆`-positivity, and regular-action calculus of finite subgroup averages in group algebras `k[G]` under standard Lean axioms:

1. **Algebraic API** (`def:ma-subgroup-average`, `prop:ma-subgroup-average-api`): definitional expansion, basis sum, `Fintype` independence, coefficient formulas, extreme cases (`⊥`, `⊤`), right `H`-invariance, conjugation bridging `ConjAct.toConjAct g • H` and `H.map (MulAut.conj g).toMonoidHom`, centrality for normal subgroups, and subgroup absorption.
2. **Fiber double-counting & products** (`thm:ma-subgroup-average-mul`): unconditional bijection `PaperLib.Subgroup.mulEquivProdInf` yielding `|H₁ * H₂| * |H₁ ⊓ H₂| = |H₁| * |H₂|`, product coefficients for trivial character sums and normalized averages, finite-set sum form, and `e_{H₁} * e_{H₂} = e_⊤` when `H₁ * H₂ = Set.univ`.
3. **Involution positivity & centered conjugation sums** (`thm:ma-star-positivity-conj-avg`): `(f * star f).coeff 1` and `(star f * f).coeff 1` over `ℂ`, faithful `C*`-positivity (`f * star f = 0 ↔ f = 0`, `star f * f = 0 ↔ f = 0`), self-adjointness of `e_H` over star-fields, and `PaperLib.MonoidAlgebra.conjAvgCentered k H` with centrality, class-sum expansion, self-adjointness, `e_⊤`-annihilation, identity coefficient `|G| / |H| - 1`, and mutual orthogonality.
4. **Regular left action on `G → R`** (`prop:ma-left-action-fun`): `PaperLib.MonoidAlgebra.leftActFun`, `leftActLinearMap`, and `leftActAlgHom : R[G] →ₐ[R] Module.End R (G → R)` (avoiding global `Module` diamonds), characterizing fixed points of `e_H` and the kernel of `e_⊤`.

**Main declarations**

- `PaperLib.Subgroup.fintypeTop` (scoped in `PaperLib.SubgroupAverage`), `PaperLib.Subgroup.conjAct_smul_eq_map_conj`, `PaperLib.Subgroup.mulEquivProdInf`, `PaperLib.Subgroup.card_mul_mul_card_inf`.
- `PaperLib.MonoidAlgebra.groupAlgebraSubgroupAverage_def`, `PaperLib.MonoidAlgebra.coeff_groupAlgebraSubgroupAverage`, `PaperLib.MonoidAlgebra.groupAlgebraSubgroupAverage_mul_single`, `PaperLib.MonoidAlgebra.single_mul_groupAlgebraSubgroupAverage_mul_single_inv`, `PaperLib.MonoidAlgebra.groupAlgebraSubgroupAverage_mul_of_le`, `PaperLib.MonoidAlgebra.groupAlgebraSubgroupAverage_mul_of_ge`, `PaperLib.MonoidAlgebra.coeff_groupAlgebraSubgroupAverage_mul`, `PaperLib.MonoidAlgebra.groupAlgebraSubgroupAverage_mul_eq_sum`, `PaperLib.MonoidAlgebra.groupAlgebraSubgroupAverage_mul_eq_top`, `PaperLib.MonoidAlgebra.star_groupAlgebraSubgroupAverage`.
- `PaperLib.MonoidAlgebra.coeff_mul_star_one`, `PaperLib.MonoidAlgebra.coeff_star_mul_one`, `PaperLib.MonoidAlgebra.mul_star_eq_zero_iff`, `PaperLib.MonoidAlgebra.star_mul_eq_zero_iff`, `PaperLib.MonoidAlgebra.conjAvgCentered`, `PaperLib.MonoidAlgebra.conjAvgCentered_mem_center`, `PaperLib.MonoidAlgebra.conjAvgCentered_eq_sum_fcClassSum`, `PaperLib.MonoidAlgebra.star_conjAvgCentered`, `PaperLib.MonoidAlgebra.coeff_conjAvgCentered_one`, `PaperLib.MonoidAlgebra.conjAvgCentered_ne_zero_of_lt_top`, `PaperLib.MonoidAlgebra.conjAvgCentered_mul_conjAvgCentered_eq_zero`.
- `PaperLib.MonoidAlgebra.leftActFun`, `PaperLib.MonoidAlgebra.leftActLinearMap`, `PaperLib.MonoidAlgebra.leftActAlgHom`, `PaperLib.MonoidAlgebra.leftActFun_groupAlgebraSubgroupAverage_eq_self_iff`, `PaperLib.MonoidAlgebra.leftActFun_groupAlgebraSubgroupAverage_top_eq_zero_iff`.

**Literature-linked results**

- *theorem, close match* — Idempotence, star-positivity, centrality, and regular-action trace properties of normalized finite subgroup averages in k[G]. (58 declarations; Passman 1977; Karpilovsky 1987)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Karpilovsky 1987](https://doi.org/10.1016/s0304-0208(08)x7098-7), *The Algebraic Structure of Crossed Products*


### Torsion-Unit Partial-Augmentation Support Theorem

`PaperLib.Algebra.MonoidAlgebra.TorsionUnitSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/TorsionUnitSupport.lean) · 3 public theorems · 1 definitions · 990 lines

For a finite group `G` and a torsion unit `u ∈ (ℤ[G])ˣ` satisfying `u ^ n = 1` with `0 < n`, this module proves Hertweck's support theorem: every element `g : G` whose order does not divide `n` has vanishing conjugacy-class partial augmentation `MonoidAlgebra.classTraceLinearMap ℤ G (u : MonoidAlgebra ℤ G) (ConjClasses.mk g) = 0`.

**Main declarations**

- `MonoidAlgebra.classTraceLinearMap_eq_zero_of_not_orderOf_dvd`: vanishing when `u ^ n = 1` (`0 < n`) and `¬ orderOf g ∣ n`.
- `MonoidAlgebra.classTraceLinearMap_eq_zero_of_not_orderOf_dvd_orderOf`: vanishing when `u` has finite order and `¬ orderOf g ∣ orderOf u`.
- `MonoidAlgebra.classTraceLinearMap_perm_fin_three_torsion_witness`: non-vacuity witness in `ℤ[Equiv.Perm (Fin 3)]` with a transposition of order `2` and a `3`-cycle class.

**Literature-linked results**

- *theorem, close match* — Vanishing of conjugacy-class partial augmentations of a torsion unit u ∈ Z[G]× on group elements whose order does not divide the order of u. (3 declarations; Hertweck 2006; Luthar & Passi 1989; Marciniak, Ritter, Sehgal & Weiss 1987)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Hertweck 2006](https://doi.org/10.1142/s1005386706000290), *On the Torsion Units of Some Integral Group Rings*; [Luthar & Passi 1989](https://doi.org/10.1007/bf02874643), *Zassenhaus conjecture for A5*; [Marciniak, Ritter, Sehgal & Weiss 1987](https://doi.org/10.1016/0022-314x(87)90037-0), *Torsion units in integral group rings of some metabelian groups, II*


### Torsion Units in Integral Group Rings

`PaperLib.Algebra.MonoidAlgebra.TorsionUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/TorsionUnits.lean) · 18 public theorems · 4 definitions · 912 lines

This module develops the classical structure theory of finite-order units and normalized units in integral group rings `MonoidAlgebra ℤ G` under standard Lean axioms:

1. **Berman–Higman theorem (`thm:tu-berman-higman`)**: for any finite group `G`, any finite-order element `u : MonoidAlgebra ℤ G` with `u.coeff 1 ≠ 0` satisfies `u = 1 ∨ u = -1`. Consequently, every nontrivial finite-order normalized unit `u : normalizedUnits ℤ G` has vanishing identity coefficient and partial augmentation at `1`, and has vanishing coefficient and partial augmentation at every central element `z ∈ Subgroup.center G` with `u ≠ single z 1`.
2. **Passman's prime-power modular class-trace congruence (`thm:tu-passman-congruence`)**: for an arbitrary (possibly infinite) group `G`, prime `p`, and `k : ℕ`, the conjugacy-class trace, partial augmentation, and identity coefficient of `u ^ (p ^ k)` in `MonoidAlgebra ℤ G` are congruent modulo `p` to the sum of `u.coeff g` over `g ∈ u.coeff.support` whose `p ^ k`-th power lies in the target conjugacy class (respectively equals `1`).
3. **Cohn–Livingstone exponent theorem (`thm:tu-cohn-livingstone`)**: for any finite group `G`, every normalized unit `u : normalizedUnits ℤ G` of prime-power order `p ^ k` (`k > 0`) is matched by a group element `g : G` of order `p ^ k`; hence `orderOf u ∣ Monoid.exponent G` and `u ^ Monoid.exponent G = 1` for every finite-order normalized unit `u`.
4. **Symmetric-group witnesses (`rem:tu-sharpness-witnesses`)**: explicit witnesses in `Equiv.Perm (Fin 3)` illustrating nontrivial normalized torsion of order `3` dividing `Monoid.exponent (Equiv.Perm (Fin 3)) = 6`, sharpness of the normalization hypothesis at `-1`, and sharpness of the centrality hypothesis on non-central conjugacy classes.

**Main declarations**

- `MonoidAlgebra.eq_one_or_neg_one_of_coeff_one_ne_zero_of_isOfFinOrder`, `MonoidAlgebra.coeff_one_eq_zero_of_mem_normalizedUnits_of_isOfFinOrder`, `MonoidAlgebra.partialAugmentation_one_eq_zero_of_mem_normalizedUnits_of_isOfFinOrder`, `MonoidAlgebra.coeff_center_eq_zero_of_mem_normalizedUnits_of_isOfFinOrder`, `MonoidAlgebra.partialAugmentation_center_eq_zero_of_mem_normalizedUnits_of_isOfFinOrder`.
- `MonoidAlgebra.classTrace_pow_prime_pow_modEq`, `MonoidAlgebra.partialAugmentation_pow_prime_pow_modEq`, `MonoidAlgebra.coeff_one_pow_prime_pow_modEq`.
- `MonoidAlgebra.exists_orderOf_eq_prime_pow_of_mem_normalizedUnits`, `MonoidAlgebra.orderOf_normalizedUnit_dvd_exponent`, `MonoidAlgebra.normalizedUnit_pow_exponent_eq_one`, `MonoidAlgebra.normalizedUnit_pow_eq_of_modEq_exponent`.
- `MonoidAlgebra.permFinThreeCycleNormalizedUnit`, `MonoidAlgebra.exponent_permFinThree`, `MonoidAlgebra.orderOf_permFinThreeCycleNormalizedUnit`, `MonoidAlgebra.neg_one_units_permFinThree_sharpness`, `MonoidAlgebra.partialAugmentation_noncenter_permFinThree_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Berman–Higman theorem, vanishing of central coefficients for nontrivial normalized torsion units, and p-power congruence laws for partial augmentations. (18 declarations; Higman 1940; Hertweck 2006; Hertweck 2001; Marciniak, Ritter, Sehgal & Weiss 1987)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Sehgal 1993](https://openalex.org/W3151406557), *Units in Integral Group Rings*; [Higman 1940](https://doi.org/10.1112/plms/s2-46.1.231), *The Units of Group-Rings*; [Hertweck 2006](https://doi.org/10.1142/s1005386706000290), *On the Torsion Units of Some Integral Group Rings*; [Hertweck 2001](https://doi.org/10.2307/3062112), *A Counterexample to the Isomorphism Problem for Integral Group Rings*; [Marciniak, Ritter, Sehgal & Weiss 1987](https://doi.org/10.1016/0022-314x(87)90037-0), *Torsion units in integral group rings of some metabelian groups, II*


### Presentations of Twisted Monoid Algebras

`PaperLib.Algebra.MonoidAlgebra.TwistedPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAlgebra/TwistedPresentation.lean) · 21 public theorems · 10 definitions · 840 lines

Derives a presentation of the twisted monoid algebra `TauCeti.twistedMonoidAlgebra R M α` from any monoid presentation of `M` over an arbitrary commutative semiring `R`, formalizing East's presentation-transfer theorem for twisted semigroup algebras and specializing it to two-sided ideal kernels over commutative rings.

**Main declarations**

- `TwistedMonoidAlgebra.isFactorSet_powUnit`: normalized factor set `u ^ c x y` induced by an additive `ℕ`-valued `2`-cocycle `c : M → M → ℕ` and a unit `u : Rˣ`.
- `TwistedMonoidAlgebra.freeMonoidToFreeAlgebra`: canonical monoid homomorphism `FreeMonoid X →* FreeAlgebra R X`.
- `TwistedMonoidAlgebra.wordWeight`: cumulative unit factor accumulated along a word in `FreeMonoid X` under a factor set `α`.
- `TwistedMonoidAlgebra.twistedRel`: scaled defining relations on `FreeAlgebra R X` associated with a monoid relation `rels` on `FreeMonoid X`.
- `TwistedMonoidAlgebra.ringQuotEquivOfKer`, `TwistedMonoidAlgebra.ringQuotEquivOfPresented`, `TwistedMonoidAlgebra.ringQuotEquivOfEqRelTwoSidedIdeal`: `R`-algebra presentation isomorphisms `RingQuot (twistedRel R α f rels) ≃ₐ[R] twistedMonoidAlgebra R M α`.
- `TwistedMonoidAlgebra.ker_freeAlgebraLift_of_eq_twoSidedIdeal_span`, `TwistedMonoidAlgebra.ker_monoidAlgebraLift_of_eq_twoSidedIdeal_span`: exact two-sided ideal kernels over a commutative ring `R`.
- `TwistedMonoidAlgebra.monoidAlgebraRingQuotEquivOfKer`, `TwistedMonoidAlgebra.zmod2ProdCocycle`, `TwistedMonoidAlgebra.zmod2ProdRels`, `TwistedMonoidAlgebra.zmod2ProdGen`, `TwistedMonoidAlgebra.exists_noncomm_twistedPresentation_witness`: untwisted specialization and nontrivial `ZMod 2 × ZMod 2` quaternion-cocycle witness over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Presentation transfer from monoid presentations to twisted monoid algebras and two-sided ideal kernel specializations. (21 declarations; East 2011; Wilcox 2007; Karpilovsky 1987)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; Okniński 1991, *Semigroup algebras*; [East 2011](https://doi.org/10.1016/j.jalgebra.2011.04.008), *Generators and relations for partition monoids and algebras*; [Wilcox 2007](https://doi.org/10.1016/j.jalgebra.2006.10.016), *Cellularity of diagram algebras as twisted semigroup algebras*; [Karpilovsky 1987](https://doi.org/10.1016/s0304-0208(08)x7098-7), *The Algebraic Structure of Crossed Products*


