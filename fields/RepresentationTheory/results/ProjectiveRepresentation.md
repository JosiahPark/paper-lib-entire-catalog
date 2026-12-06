# Projective Representation

Area `PaperLib.RepresentationTheory.ProjectiveRepresentation` of DeepMind's PaperLib: 12 modules, 513 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abelian` | 67 | Abelian Skew-Pairings, Cyclic Triviality, and the Klein Four-Group Pauli Realization |
| `AbelianClifford` | 7 | Abelian Clifford Restriction of Projective Representations |
| `Character` | 32 | Projective Characters, Non-Regular Vanishing, and Schur's Determinant Bound |
| `Degree` | 6 | Schur Projective and Clifford–Ito Relative Degree Divisibility |
| `Dihedral` | 68 | Schur Multipliers, Central Covers, and Projective Lifting for Odd Dihedral Groups |
| `FiniteAbelian` | 15 | Finite Abelian Projective Representations, Degrees, and Central-Scalar Classification |
| `Induction` | 55 | Conjugate, Induced, and Inflated Projective Representations |
| `Maschke` | 62 | Twisted Maschke Splitting and Semisimplicity of Twisted Group Algebras |
| `OuterTensor` | 10 | Outer Tensor Products of Projective Representations |
| `RegularElement` | 51 | Regular Elements and the Center of the Twisted Group Algebra |
| `Schur` | 28 | Projective Equivalence Invariants, Matrix Conjugacy, and Projective Schur's Lemma |
| `Submodule` | 112 | Projective Submodules, Intertwiners, Equivalence, and Contragredient Duals |

### Abelian Skew-Pairings, Cyclic Triviality, and the Klein Four-Group Pauli Realization

`PaperLib.RepresentationTheory.ProjectiveRepresentation.Abelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/Abelian.lean) · 67 public theorems · 12 definitions · 1,024 lines

Building on `TauCeti.RepresentationTheory.ProjectiveRepresentation`, `PaperLib.RepresentationTheory.ProjectiveRepresentation.Submodule`, `PaperLib.RepresentationTheory.ProjectiveRepresentation.Maschke`, and `PaperLib.RepresentationTheory.ProjectiveRepresentation.RegularElement`, this module develops the abelian theory of factor sets, twisted group algebras, Schur cohomology of finite cyclic groups, and the Klein four-group Pauli projective representation:

1. **Antisymmetric bicharacter pairing (`TauCeti.skewPairing`)**: for `α : G → G → kˣ` on an abelian monoid or group `G`, `ω_α(x, y) = α(x, y) α(y, x)⁻¹` is alternating, skew-symmetric, bimultiplicative (`TauCeti.skewPairingHom`), coboundary- and cohomology-invariant, and cuts out the radical subgroup `TauCeti.skewPairingRadical α` coinciding with `IsAlphaRegular α` and governing commutativity of `twistedMonoidAlgebra k G α`.
2. **Central simplicity (`TauCeti.TwistedMonoidAlgebra.isSimpleRing_of_skewPairingRadical_eq_bot`, `TauCeti.TwistedMonoidAlgebra.isSimpleRing_iff_skewPairingRadical_eq_bot`)**: over any field `k` and abelian group `G`, `skewPairingRadical α = ⊥` forces trivial center and simplicity of `k_α[G]`, with the converse holding when `G` is finite and `k` is algebraically closed.
3. **Cyclic triviality (`TauCeti.IsFactorSet.exists_coboundary_of_isCyclic`, `TauCeti.schurMultiplier_eq_zero_of_isCyclic`, `TauCeti.IsProjectiveRep.exists_monoidHom_of_isCyclic`)**: over an algebraically closed field, every normalized factor set on a finite cyclic group is a normalized coboundary, trivializing `schurMultiplier k G` and linearizing every projective representation up to scalar rescaling.
4. **Klein four-group Pauli realization (`TauCeti.KleinFour`, `TauCeti.kleinFourCocycle`, `TauCeti.pauliX`, `TauCeti.pauliZ`, `TauCeti.kleinPauliRep`, `TauCeti.kleinTwistedAlgEquivEnd`, `TauCeti.kleinRescale`)**: over any commutative ring `k`, `kleinPauliRep k` realizes `kleinFourCocycle k` on `k × k`; over any field `k` with `ringChar k ≠ 2`, it is irreducible, represents a nonzero `2`-torsion class in `schurMultiplier k KleinFour`, induces `k_α[V₄] ≃ₐ[k] Module.End k (k × k)`, and separates projective from linear equivalence.

**Main declarations**

- `TauCeti.skewPairing`, `TauCeti.skewPairingHom`, `TauCeti.skewPairingRadical`, `TauCeti.mem_skewPairingRadical_iff_isAlphaRegular`, `TauCeti.FactorSet.skewPairing_eq_of_cohomologyClass_eq`, `TauCeti.TwistedMonoidAlgebra.mul_comm_iff_forall_eq`, `TauCeti.forall_eq_swap_iff_skewPairingRadical_eq_top`, `TauCeti.TwistedMonoidAlgebra.mul_comm_iff_skewPairingRadical_eq_top`.
- `TauCeti.TwistedMonoidAlgebra.center_eq_bot_of_skewPairingRadical_eq_bot`, `TauCeti.TwistedMonoidAlgebra.isSimpleRing_of_skewPairingRadical_eq_bot`, `TauCeti.TwistedMonoidAlgebra.isSimpleRing_iff_skewPairingRadical_eq_bot`.
- `TauCeti.IsFactorSet.exists_coboundary_of_isCyclic`, `TauCeti.schurMultiplier_eq_zero_of_isCyclic`, `TauCeti.schurMultiplier_subsingleton_of_isCyclic`, `TauCeti.IsProjectiveRep.exists_monoidHom_of_isCyclic`.
- `TauCeti.KleinFour`, `TauCeti.kleinFourCocycle`, `TauCeti.pauliX`, `TauCeti.pauliZ`, `TauCeti.kleinPauliRep`, `TauCeti.instIsFactorSetKleinFourCocycle`, `TauCeti.isProjectiveRep_kleinPauliRep`, `TauCeti.isIrreducibleProjectiveRep_kleinPauliRep`, `TauCeti.skewPairingRadical_kleinFourCocycle`, `TauCeti.two_nsmul_cohomologyClass_kleinPauliRep`, `TauCeti.cohomologyClass_kleinPauliRep_ne_zero`, `TauCeti.kleinTwistedAlgEquivEnd`, `TauCeti.kleinRescale`, `TauCeti.areProjectivelyEquiv_kleinPauliRep_rescale`, `TauCeti.not_isLinearlyProjectiveEquiv_kleinPauliRep_rescale`, `TauCeti.exists_nontrivial_kleinPauli_separation_rat`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Conlon 1964](https://doi.org/10.1017/s1446788700023363), *Twisted group algebras and their representations*


### Abelian Clifford Restriction of Projective Representations

`PaperLib.RepresentationTheory.ProjectiveRepresentation.AbelianClifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/AbelianClifford.lean) · 7 public theorems · 11 definitions · 1,360 lines

Building on `PaperLib.RepresentationTheory.ProjectiveRepresentation.{FiniteAbelian,OuterTensor}`, this module develops the Clifford restriction theory of irreducible projective representations of finite abelian groups along arbitrary subgroups `H ≤ G`:

1. **Radical containment and uniform Clifford decomposition**: `ProjectiveRep.subgroupOf_skewPairingRadical_le` and `ProjectiveRep.exists_abelian_clifford_restriction` proving that restricting an irreducible `α`-projective representation of `G` (`(|G| : k) ≠ 0`, `k` algebraically closed) to `H ≤ G` splits uniformly into `k_count = [R_β : R_α ∩ H]` pairwise inequivalent `G`-conjugates of an irreducible `β`-constituent `σ₀` (`β = α|_{H × H}`), with `dim V = e * k_count * d_H` and `e ^ 2 * k_count * [R_α : R_α ∩ H] = [G : H]`.
2. **Irreducibility, prime-index, and prime-square-index specializations**: `ProjectiveRep.abelian_restriction_isIrreducible_iff`, `ProjectiveRep.abelian_restriction_of_prime_index`, and `ProjectiveRep.abelian_restriction_of_prime_sq_index`.
3. **Domain-authentic `[Nontrivial]` witnesses over `ℂ`**: realizations of all prime and prime-square restriction branches on `KleinFour`, `KleinFour × Multiplicative (ZMod 2)`, and `KleinFour × KleinFour`.

**Main declarations**

- `ProjectiveRep.instIsFactorSetSubtype`, `ProjectiveRep.subgroupOf_skewPairingRadical_le`, `ProjectiveRep.exists_abelian_clifford_restriction`.
- `ProjectiveRep.abelian_restriction_isIrreducible_iff`, `ProjectiveRep.abelian_restriction_of_prime_index`, `ProjectiveRep.abelian_restriction_of_prime_sq_index`.
- `ProjectiveRep.exists_nontrivial_kleinPauli_finiteAbelian_complex`, `ProjectiveRep.exists_nontrivial_abelian_clifford_prime_sq_branches_complex`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*


### Projective Characters, Non-Regular Vanishing, and Schur's Determinant Bound

`PaperLib.RepresentationTheory.ProjectiveRepresentation.Character` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/Character.lean) · 32 public theorems · 3 definitions · 671 lines

Building on `PaperLib.RepresentationTheory.ProjectiveRepresentation.Submodule` and `PaperLib.RepresentationTheory.ProjectiveRepresentation.RegularElement`, this module develops the character theory and determinant cohomology bounds for projective representations on finite free modules.

**Main declarations**

- `ProjectiveRepresentation.projectiveCharacter`, `ProjectiveRepresentation.projectiveCharacter_def`, `ProjectiveRepresentation.projectiveCharacter_trivial_monoidHom_one`, `ProjectiveRepresentation.projectiveCharacter_rescale`, `ProjectiveRepresentation.projectiveCharacter_eq_of_projectiveLinearEquiv`, `ProjectiveRepresentation.projectiveCharacter_eq_of_isLinearlyProjectiveEquiv`, `TauCeti.IsProjectiveRep.projectiveCharacter_one`, `ProjectiveRepresentation.projectiveCharacter_prod`, `ProjectiveRepresentation.projectiveCharacter_tensorProduct`, `ProjectiveRepresentation.projectiveCharacter_dualProjectiveRep`, `TauCeti.IsProjectiveRep.projectiveCharacter_dualProjectiveRep`.
- `TauCeti.IsProjectiveRep.conj_eq_twistedConjScalar_smul`, `TauCeti.IsProjectiveRep.twistedConjScalar_mul_projectiveCharacter_conj`, `TauCeti.IsProjectiveRep.projectiveCharacter_eq_zero_of_not_isAlphaRegular`.
- `TauCeti.IsProjectiveRep.det_one`, `TauCeti.IsProjectiveRep.det_toLinearMap_one`, `TauCeti.IsProjectiveRep.det_mul`, `TauCeti.IsProjectiveRep.det_toLinearMap_mul`, `ProjectiveRepresentation.card_nsmul_schurMultiplier_eq_zero`, `TauCeti.IsProjectiveRep.finrank_nsmul_cohomologyClass_eq_zero`, `TauCeti.IsProjectiveRep.addOrderOf_cohomologyClass_dvd_finrank`, `TauCeti.IsProjectiveRep.addOrderOf_cohomologyClass_ne_zero`, `TauCeti.IsProjectiveRep.cohomologyClass_eq_zero_of_finrank_eq_one`, `TauCeti.IsProjectiveRep.exists_monoidHom_of_finrank_eq_one`, `TauCeti.IsProjectiveRep.cohomologyClass_eq_zero_of_zsmul_eq_zero`, `TauCeti.IsProjectiveRep.exists_monoidHom_of_zsmul_eq_zero`, `TauCeti.IsProjectiveRep.cohomologyClass_eq_zero_of_nsmul_eq_zero`, `TauCeti.IsProjectiveRep.exists_monoidHom_of_nsmul_eq_zero`, `TauCeti.IsProjectiveRep.cohomologyClass_eq_zero_of_coprime_card`, `TauCeti.IsProjectiveRep.exists_monoidHom_of_coprime_card`, `TauCeti.IsProjectiveRep.exists_rescale_det_eq_one`.
- `ProjectiveRepresentation.exists_nontrivial_projectiveCharacter_vanishing`, `ProjectiveRepresentation.exists_nontrivial_coprime_linearizable_and_rank_two_torsion`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Conlon 1964](https://doi.org/10.1017/s1446788700023363), *Twisted group algebras and their representations*


### Schur Projective and Clifford–Ito Relative Degree Divisibility

`PaperLib.RepresentationTheory.ProjectiveRepresentation.Degree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/Degree.lean) · 6 public theorems · 0 definitions · 691 lines

Over an algebraically closed field `k` of characteristic zero, this module establishes Schur's projective degree divisibility and Clifford–Ito relative degree divisibility across normal subgroups, building on `Representation.finrank_dvd_index_of_le_center` from `PaperLib.RepresentationTheory.Character.Center`:

1. **Schur's projective degree divisibility**: for every finite-dimensional irreducible projective representation `ρ : G → V ≃ₗ[k] V` of a finite group `G` over `k` (universe-polymorphic in `{k G V : Type*}`), `Module.finrank k V ∣ Nat.card G`. Rescaling the factor set into `rootsOfUnity (Nat.card G) k` via `TauCeti.IsFactorSet.exists_rescale_pow_card_eq_one` yields a finite central extension `γ.Extension` of `G` by `rootsOfUnity (Nat.card G) k` on which the rescaled projective representation linearizes to an irreducible ordinary representation, and central-index divisibility applied to the central kernel subgroup of index `Nat.card G` yields the divisibility.
2. **Clifford–Ito relative degree divisibility**: for a normal subgroup `N ⊴ G`, a simple representation `W : FDRep k G`, and a simple constituent `V : FDRep k N` over which `W` lies (`W.LiesOver N.subtype V`), `Module.finrank k V ∣ Module.finrank k W`, `Module.finrank k W ∣ N.index * Module.finrank k V`, and `(Module.finrank k W / Module.finrank k V) ∣ N.index`, together with `∃ f, f ≠ 0` morphism and complex character-constituent formulations.
3. **Concrete witness**: a central-index divisibility witness on `DihedralGroup 4` exhibiting a faithful simple two-dimensional complex representation `W` satisfying `(Subgroup.center (DihedralGroup 4)).index = 4` and `Module.finrank ℂ W ∣ 4`.

**Main declarations**

- `TauCeti.IsProjectiveRep.finrank_dvd_card`: Schur's degree divisibility `Module.finrank k V ∣ Nat.card G` for finite-dimensional irreducible projective representations in arbitrary universes.
- `FDRep.clifford_finrank_dvd_index_mul_finrank`, `FDRep.clifford_finrank_div_dvd_index`, `FDRep.clifford_finrank_dvd_index_mul_finrank_of_hom`, `FDRep.clifford_character_degree_dvd_index_mul`: Clifford–Ito relative degree divisibility for normal subgroups in `FDRep` and complex character constituent form.
- `FDRep.exists_dihedralGroupFour_central_index_divisibility_witness`: concrete witness on `DihedralGroup 4`.

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Schur Multipliers, Central Covers, and Projective Lifting for Odd Dihedral Groups

`PaperLib.RepresentationTheory.ProjectiveRepresentation.Dihedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/Dihedral.lean) · 68 public theorems · 17 definitions · 1,152 lines

Building on `TauCeti.RepresentationTheory.ProjectiveRepresentation.SchurMultiplier`, `TauCeti.RepresentationTheory.ProjectiveRepresentation.PGL.Lifting`, and `DihedralGroup`, this module develops the explicit cohomology, central lifting covers, and representation degree bounds for dihedral groups of odd index:

1. **Standard dihedral $2$-cocycles (`TauCeti.dihedralCocycle`)**: for any `n : ℕ` and commutative group `M` under trivial `DihedralGroup n`-action, the normalized factor set sending `(sr _, sr _) ↦ u` and all other pairs to `1`, with evaluation, product, and pushforward APIs.
2. **Exact Schur multiplier for odd `n` (`TauCeti.dihedralSchurMultiplierEquiv`, `TauCeti.natCard_schurMultiplier_dihedral_of_odd_card`, `TauCeti.dihedralSchurMultiplierEquivZModTwo`, `TauCeti.subsingleton_schurMultiplier_dihedral_of_forall_isSquare`)**: for every odd `n` and every commutative semiring `k`, `Multiplicative (schurMultiplier k (DihedralGroup n)) ≃* kˣ ⧸ (powMonoidHom 2).range`, yielding `schurMultiplier Fq (DihedralGroup n) ≃+ ZMod 2` over any odd finite field `Fq` and triviality whenever every unit of `k` is a square (including algebraically closed fields and finite fields of characteristic `2`).
3. **Central cover `TauCeti.DihedralCentralExt n r` and universal $\mathrm{PGL}$ lifting**: the central extension `1 → C_{2^r} → DihedralCentralExt n r → DihedralGroup n → 1` of order `n * 2 ^ (r + 1)` with index-`2` abelian normal rotation subgroup `rotSubgroup`; when `2 ^ r ∥ |Fq| - 1` for an odd finite field `Fq` and odd `n`, character transgression is surjective, lifting every `DihedralGroup n →* PGL(ι, Fq)` to `DihedralCentralExt n r →* GL ι Fq`.
4. **Index-`2` abelian subgroup degree bound and explicit representations**: every irreducible representation admitting a nonzero `H`-eigenvector for an index-`2` subgroup `H` (automatic over an algebraically closed field when `H` is abelian and `V` is finite-dimensional) has `Module.finrank k V ≤ 2`; specialized to `DihedralCentralExt n r` alongside its `1`-dimensional characters and explicit `2`-dimensional `GL (Fin 2) k` representations.
5. **Non-vacuity witnesses**: `DihedralGroup 5` over `ZMod 11` (`r = 1`, cover order `20`, explicit nontrivial cocycle class) and over `ZMod 2` (`Subsingleton`).

**Main declarations**

- `TauCeti.dihedralCocycle`, `TauCeti.dihedralCocycle_def`, `TauCeti.dihedralCocycle_one`, `TauCeti.dihedralCocycle_mul`, `TauCeti.dihedralCocycle_map`.
- `TauCeti.dihedralCocycle_cohomologyClass_eq_iff`, `TauCeti.exists_dihedralCocycle_cohomologyClass_eq`, `TauCeti.dihedralSchurMultiplierEquiv`, `TauCeti.natCard_schurMultiplier_dihedral_of_odd_card`, `TauCeti.dihedralSchurMultiplierEquivZModTwo`, `TauCeti.subsingleton_schurMultiplier_dihedral_of_forall_isSquare`, `TauCeti.subsingleton_schurMultiplier_dihedral_of_isAlgClosed`, `TauCeti.subsingleton_schurMultiplier_dihedral_of_char_two`.
- `TauCeti.dihedralCentralCocycle`, `TauCeti.DihedralCentralExt`, `TauCeti.DihedralCentralExt.rotGen`, `TauCeti.DihedralCentralExt.refGen`, `TauCeti.DihedralCentralExt.centralGen`, `TauCeti.natCard_dihedralCentralExt`, `TauCeti.DihedralCentralExt.orderOf_rotGen`, `TauCeti.DihedralCentralExt.orderOf_refGen`, `TauCeti.DihedralCentralExt.rotSubgroup`, `TauCeti.DihedralCentralExt.rotSubgroupEquiv`, `TauCeti.surjective_characterTransgression_dihedralCentralCocycle`, `TauCeti.exists_lift_pgl_dihedralCentralExt`.
- `TauCeti.indexTwoSpanSubrep`, `TauCeti.finrank_le_two_of_isIrreducible_of_exists_eigenvector`, `TauCeti.finrank_le_two_of_isIrreducible_of_index_two`, `TauCeti.DihedralCentralExt.map_rotGen_eq_one_of_odd`, `TauCeti.DihedralCentralExt.charOfRoot`, `TauCeti.DihedralCentralExt.twoDimGLHom`.
- `TauCeti.natCard_schurMultiplier_dihedralFive_zmodEleven`, `TauCeti.natCard_dihedralCentralExt_five_one`, `TauCeti.dihedralCocycle_five_zmodEleven_two_ne_zero`, `TauCeti.subsingleton_schurMultiplier_dihedralFive_zmodTwo`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*


### Finite Abelian Projective Representations, Degrees, and Central-Scalar Classification

`PaperLib.RepresentationTheory.ProjectiveRepresentation.FiniteAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/FiniteAbelian.lean) · 15 public theorems · 4 definitions · 806 lines

Building on `PaperLib.RepresentationTheory.ProjectiveRepresentation.Induction`, this module develops the structure of twisted group algebras and irreducible projective representations of finite abelian groups:

1. **Center and radical**: `of g ∈ Z(k_α[G]) ↔ g ∈ R_α`, spanning `Z(k_α[G])` over domains, and `dim_k Z(k_α[G]) = |R_α|` for finite `G`.
2. **Dimension and classification of finite abelian irreps**: over algebraically closed `k`, irreps act by unique unit scalars on `R_α`, map coset representatives of `R_α` to linearly independent operators, satisfy `(dim V)^2 = [G : R_α]` in arbitrary characteristic, and are classified up to linear projective equivalence by their scalar character on `R_α`.
3. **Simple module enumeration and central type**: when `(|G| : k) ≠ 0`, `k_α[G]` has `|R_α|` simple module isomorphism classes, giving `|Hom(M, kˣ)| = |M|` and uniqueness of the simple module class (central type) iff `R_α = ⊥` (equivalently `IsSimpleRing k_α[G]`).
4. **Domain-authentic `[Nontrivial]` witness over `ℂ`**: degree, central-type uniqueness, and character cardinality on `KleinFour`.

**Main declarations**

- `TauCeti.TwistedMonoidAlgebra.of_mem_center_iff_mem_skewPairingRadical`, `TauCeti.TwistedMonoidAlgebra.span_of_skewPairingRadical_eq_center`, `TauCeti.TwistedMonoidAlgebra.finrank_center_commGroup`, `TauCeti.TwistedMonoidAlgebra.exists_simple_ideal`.
- `ProjectiveRep.existsUnique_unit_smul_of_mem_skewPairingRadical`, `ProjectiveRep.linearIndependent_on_transversal_skewPairingRadical`, `ProjectiveRep.finrank_sq_eq_index_skewPairingRadical`, `ProjectiveRep.finrank_eq_of_commGroup`, `ProjectiveRep.isLinearlyProjectiveEquiv_iff_forall_mem_skewPairingRadical`, `ProjectiveRep.exists_isIrreducibleProjectiveRep_finite`, `ProjectiveRep.natCard_simpleSubmoduleClasses_twistedMonoidAlgebra`, `ProjectiveRep.natCard_monoidHom_units_eq_card`, `ProjectiveRep.subsingleton_simpleSubmoduleClasses_twistedMonoidAlgebra_iff`, `ProjectiveRep.subsingleton_simpleSubmoduleClasses_twistedMonoidAlgebra_iff_isSimpleRing`.
- `ProjectiveRep.exists_nontrivial_kleinPauli_degree_and_centralType_complex`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; [Conlon 1964](https://doi.org/10.1017/s1446788700023363), *Twisted group algebras and their representations*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*


### Conjugate, Induced, and Inflated Projective Representations

`PaperLib.RepresentationTheory.ProjectiveRepresentation.Induction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/Induction.lean) · 55 public theorems · 13 definitions · 1,286 lines

Building on `PaperLib.RepresentationTheory.ProjectiveRepresentation.{Maschke,RegularElement, Schur,Abelian}`, this module develops Clifford conjugation (`ProjectiveRep.conjProjectiveScalar`, `ProjectiveRep.conjProjectiveRep`), projective induction and Frobenius reciprocity (`ProjectiveRep.indProjectiveScalar`, `ProjectiveRep.indProjectiveRep`, `ProjectiveRep.projectiveFrobeniusReciprocity`), normal restriction and Mackey's irreducibility criterion (`ProjectiveRep.resIndProjectiveIntertwiningEquiv`, `ProjectiveRep.isIrreducibleProjectiveRep_indProjectiveRep_iff`, `ProjectiveRep.isIrreducibleProjectiveRep_indProjectiveRep_transversal_iff`), inflation irreducibility and cohomological lifts (`ProjectiveRep.isIrreducibleProjectiveRep_comp_iff`, `ProjectiveRep.exists_isIrreducibleProjectiveRep_of_cohomologyClass_eq_comap`), projective Burnside density (`ProjectiveRep.toAlgHom_surjective`), and domain-authentic `[Nontrivial]` witnesses over `ℂ` and `ℚ` for `KleinFour` (`ProjectiveRep.kleinFirstSubgroup`).

**Main declarations**

- `ProjectiveRep.conjProjectiveScalar`, `ProjectiveRep.conjProjectiveScalar_eq_mul_inv`, `TauCeti.TwistedMonoidAlgebra.inv_ofUnit_mul_of_mul_ofUnit`, `ProjectiveRep.conjProjectiveRep`, `ProjectiveRep.isProjectiveRep_conjProjectiveRep`, `ProjectiveRep.conjProjectiveRep_one`, `ProjectiveRep.conjProjectiveRepLinearEquivOfMem`, `ProjectiveRep.isIrreducibleProjectiveRep_conjProjectiveRep_iff`.
- `ProjectiveRep.quotientSectionOne`, `ProjectiveRep.transversalSection`, `ProjectiveRep.indProjectiveScalar`, `TauCeti.TwistedMonoidAlgebra.of_mul_of_section`, `ProjectiveRep.indProjectiveRep`, `ProjectiveRep.isProjectiveRep_indProjectiveRep`, `ProjectiveRep.finrank_indProjectiveRep`, `ProjectiveRep.projectiveFrobeniusReciprocity`.
- `ProjectiveRep.indProjectiveRep_mem_normal_single`, `ProjectiveRep.resIndProjectiveIntertwiningEquiv`, `TauCeti.IsProjectiveRep.isIrreducibleProjectiveRep_of_finrank_endSubalgebra_eq_one`, `TauCeti.IsProjectiveRep.isIrreducibleProjectiveRep_iff_finrank_endSubalgebra_eq_one`, `ProjectiveRep.isIrreducibleProjectiveRep_indProjectiveRep_iff`, `ProjectiveRep.isIrreducibleProjectiveRep_indProjectiveRep_transversal_iff`.
- `ProjectiveRep.isIrreducibleProjectiveRep_comp_iff`, `ProjectiveRep.exists_isIrreducibleProjectiveRep_of_cohomologyClass_eq_comap`, `ProjectiveRep.toAlgHom_surjective`.
- `ProjectiveRep.kleinFirstSubgroup`, `ProjectiveRep.kleinTrivSubgroupRep`, `ProjectiveRep.exists_nontrivial_indProjectiveRep_kleinFour`, `ProjectiveRep.exists_nontrivial_conjProjectiveRep_sharpness`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; [Mackey 1953](https://doi.org/10.2307/1969786), *Induced Representations of Locally Compact Groups II. The Frobenius Reciprocity Theorem*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*


### Twisted Maschke Splitting and Semisimplicity of Twisted Group Algebras

`PaperLib.RepresentationTheory.ProjectiveRepresentation.Maschke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/Maschke.lean) · 62 public theorems · 7 definitions · 836 lines

Building on `PaperLib.RepresentationTheory.ProjectiveRepresentation.Submodule`, this module develops conjugation cancellation on `Module.End k V`, twisted Reynolds averaging, the relative and absolute twisted Maschke splitting theorems, semisimplicity of `twistedMonoidAlgebra k G α`, and the characteristic-`2` modular failure counterexample.

**Main declarations**

- `TauCeti.projectiveConjEnd`, `TauCeti.IsProjectiveRep.projectiveConjEnd_one`, `TauCeti.IsProjectiveRep.projectiveConjEnd_mul`, `TauCeti.IsProjectiveRep.projectiveConjEndHom`, `TauCeti.forall_projectiveConjEnd_eq_self_iff`.
- `TauCeti.twistedReynolds`, `TauCeti.IsProjectiveRep.isProjectiveIntertwining_twistedReynolds`, `TauCeti.twistedReynolds_eq_self_of_intertwining`, `TauCeti.range_twistedReynolds_le`, `TauCeti.IsProjectiveRep.twistedReynolds_apply_of_mem`, `TauCeti.IsProjectiveRep.range_twistedReynolds_eq`, `TauCeti.IsProjectiveRep.isIdempotentElem_twistedReynolds`.
- `TauCeti.TwistedMonoidAlgebra.instRing`, `TauCeti.TwistedMonoidAlgebra.idealOrderIso`, `TauCeti.projectiveMaschkeEquiv`, `TauCeti.IsProjectiveRep.exists_isProjectiveSubmodule_isCompl_iff`, `TauCeti.IsProjectiveRep.exists_isProjectiveSubmodule_isCompl`, `TauCeti.IsProjectiveRep.complementedLatticeIsProjectiveSubmodule`, `TauCeti.IsProjectiveRep.isSemisimpleModule_toTwistedModule`, `TauCeti.TwistedMonoidAlgebra.isSemisimpleRing`.
- `TauCeti.modularShearProjectiveRep`, `TauCeti.modularShearFixedLine`, `TauCeti.not_exists_isProjectiveSubmodule_isCompl_modularShearFixedLine`, `TauCeti.not_isSemisimpleRing_twistedMonoidAlgebra_zmod_two`, `TauCeti.exists_nontrivial_projectiveMaschke_split_and_nonsplit`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Outer Tensor Products of Projective Representations

`PaperLib.RepresentationTheory.ProjectiveRepresentation.OuterTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/OuterTensor.lean) · 10 public theorems · 2 definitions · 330 lines

Building on `PaperLib.RepresentationTheory.ProjectiveRepresentation.Induction`, this module develops the outer tensor product of projective representations:

1. **Outer tensor factor sets and lifts**: `ProjectiveRep.outerTensorFactorSet`, `ProjectiveRep.instIsFactorSetOuterTensorFactorSet`, `ProjectiveRep.outerTensorProjectiveRep`, and `TauCeti.IsProjectiveRep.outerTensor`.
2. **Outer tensor irreducibility**: necessity over any field (`ProjectiveRep.isIrreducibleProjectiveRep_and_of_outerTensorProjectiveRep`), sufficiency and equivalence over an algebraically closed field (`ProjectiveRep.isIrreducibleProjectiveRep_outerTensorProjectiveRep`, `ProjectiveRep.isIrreducibleProjectiveRep_outerTensorProjectiveRep_iff`) via projective Burnside density.
3. **Domain-authentic `[Nontrivial]` witness over `ℂ`**: `ProjectiveRep.exists_nontrivial_outerTensorProjectiveRep_kleinPauli_complex` separating the irreducible Pauli tensor square from a reducible trivial-factor tensor product on `KleinFour × KleinFour`.

**Main declarations**

- `ProjectiveRep.outerTensorFactorSet`, `ProjectiveRep.outerTensorFactorSet_def`, `ProjectiveRep.outerTensorFactorSet_apply`, `ProjectiveRep.outerTensorProjectiveRep`, `ProjectiveRep.outerTensorProjectiveRep_def`, `ProjectiveRep.outerTensorProjectiveRep_apply`, `ProjectiveRep.outerTensorProjectiveRep_tmul`, `ProjectiveRep.instIsFactorSetOuterTensorFactorSet`, `TauCeti.IsProjectiveRep.outerTensor`.
- `ProjectiveRep.isIrreducibleProjectiveRep_outerTensorProjectiveRep`, `ProjectiveRep.isIrreducibleProjectiveRep_and_of_outerTensorProjectiveRep`, `ProjectiveRep.isIrreducibleProjectiveRep_outerTensorProjectiveRep_iff`.
- `ProjectiveRep.exists_nontrivial_outerTensorProjectiveRep_kleinPauli_complex`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Regular Elements and the Center of the Twisted Group Algebra

`PaperLib.RepresentationTheory.ProjectiveRepresentation.RegularElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/RegularElement.lean) · 51 public theorems · 13 definitions · 870 lines

This module develops the theory of $\alpha$-regular elements of a group $G$ with respect to a normalized factor set $\alpha : G \to G \to k^\times$ and proves Karpilovsky's basis and dimension theorem for the center $Z(k_\alpha[G])$ of the twisted group algebra.

**Main declarations**

- `TauCeti.twistedConjScalar`: the scalar $\alpha(x, g)\,\alpha(xg, x^{-1})\,\alpha(x, x^{-1})^{-1}$ governing basis conjugation $e_x e_g e_x^{-1} = \mathrm{twistedConjScalar}(\alpha, x, g)\, e_{xgx^{-1}}$ in $k_\alpha[G]$, satisfying a multiplicative $1$-cocycle law along conjugation.
- `TauCeti.TwistedMonoidAlgebra.ofUnit`: the basis element $e_g \in k_\alpha[G]$ promoted to an explicit unit in $(k_\alpha[G])^\times$ with inverse $\alpha(g, g^{-1})^{-1} e_{g^{-1}}$.
- `TauCeti.IsAlphaRegular` and `TauCeti.IsAlphaRegularClass`: $\alpha$-regularity of group elements ($\alpha(x, g) = \alpha(g, x)$ for all $x \in C_G(g)$) and its descent to conjugacy classes `ConjClasses G`, invariant under conjugation, coboundary rescaling, and cohomology class in $H^2(G, k^\times)$.
- `TauCeti.twistedCosetConj`, `TauCeti.twistedClassSum`, `TauCeti.TwistedMonoidAlgebra.centerBasis`, `TauCeti.TwistedMonoidAlgebra.finrank_center`, and `TauCeti.TwistedMonoidAlgebra.rank_center`: coset-invariant twisted conjugates of $\alpha$-regular elements, central twisted class sums, the canonical basis of $Z(k_\alpha[G])$ indexed by $\alpha$-regular conjugacy classes over an integral domain, and Karpilovsky's dimension and rank formulas.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; [Conlon 1964](https://doi.org/10.1017/s1446788700023363), *Twisted group algebras and their representations*; [Busby & Smith 1970](https://doi.org/10.1090/s0002-9947-1970-0264418-8), *Representations of twisted group algebras*


### Projective Equivalence Invariants, Matrix Conjugacy, and Projective Schur's Lemma

`PaperLib.RepresentationTheory.ProjectiveRepresentation.Schur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/Schur.lean) · 28 public theorems · 8 definitions · 744 lines

Building on `PaperLib.RepresentationTheory.ProjectiveRepresentation.Submodule` and `TauCeti.RepresentationTheory.ProjectiveRepresentation`, this module establishes the factor-set, Schur-multiplier, and `PGL(ι, k)` matrix-conjugacy invariants of projective equivalence, transports irreducibility across projective equivalences, central linearizations, and `twistedMonoidAlgebra` modules, and proves projective Schur's lemma over arbitrary rings, commutative rings, and algebraically closed fields.

**Main declarations**

- `TauCeti.IsProjectiveRep.factorSet_eq_of_equiv_smul`, `TauCeti.IsProjectiveRep.cohomologyClass_eq_of_areProjectivelyEquiv`.
- `TauCeti.IsProjectiveRep.areProjectivelyEquiv_iff_exists_pgl_conj`.
- `TauCeti.ProjectiveLinearEquiv.isIrreducibleProjectiveRep`, `TauCeti.ProjectiveLinearEquiv.isIrreducibleProjectiveRep_iff`, `TauCeti.IsLinearlyProjectiveEquiv.isIrreducibleProjectiveRep_iff`, `TauCeti.AreProjectivelyEquiv.isIrreducibleProjectiveRep_iff`, `TauCeti.IsProjectiveRep.isIrreducibleProjectiveRep_iff_isSimpleOrder_linearization`, `TauCeti.IsProjectiveRep.isIrreducibleProjectiveRep_iff_linearizationRepresentation`, `TauCeti.IsProjectiveRep.isIrreducibleProjectiveRep_iff_isSimpleOrder_twistedSubmodule`, `TauCeti.IsProjectiveRep.isIrreducibleProjectiveRep_iff_isSimpleModule`.
- `TauCeti.IsIrreducibleProjectiveRep.injective_of_ne_zero`, `TauCeti.IsIrreducibleProjectiveRep.surjective_of_ne_zero`, `TauCeti.IsIrreducibleProjectiveRep.bijective_of_ne_zero`, `TauCeti.IsIrreducibleProjectiveRep.projectiveLinearEquivOfNeZero`, `TauCeti.IsIrreducibleProjectiveRep.isProjectiveIntertwining_symm_projectiveLinearEquivOfNeZero`, `TauCeti.IsIrreducibleProjectiveRep.isUnit_endSubring_of_ne_zero`, `TauCeti.IsIrreducibleProjectiveRep.divisionRingEndSubring`, `TauCeti.IsIrreducibleProjectiveRep.isUnit_endSubalgebra_of_ne_zero`, `TauCeti.IsIrreducibleProjectiveRep.divisionRingEndSubalgebra`.
- `TauCeti.IsIrreducibleProjectiveRep.algebraMap_endSubalgebra_bijective`, `TauCeti.IsIrreducibleProjectiveRep.exists_eq_smul_id`, `TauCeti.IsIrreducibleProjectiveRep.existsUnique_eq_smul_id`, `TauCeti.IsIrreducibleProjectiveRep.endSubalgebraAlgEquiv`, `TauCeti.IsIrreducibleProjectiveRep.existsUnique_unit_smul_projectiveLinearEquiv`, `TauCeti.IsIrreducibleProjectiveRep.exists_unit_smul_projectiveLinearEquiv`.
- `TauCeti.exists_nontrivial_isIrreducibleProjectiveRep_and_not`, `TauCeti.exists_nontrivial_areProjectivelyEquiv_and_not`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Projective Submodules, Intertwiners, Equivalence, and Contragredient Duals

`PaperLib.RepresentationTheory.ProjectiveRepresentation.Submodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ProjectiveRepresentation/Submodule.lean) · 112 public theorems · 19 definitions · 1,013 lines

Building on `TauCeti.RepresentationTheory.ProjectiveRepresentation`, this module develops the submodule lattice, `twistedMonoidAlgebra` module dictionary, subrepresentations, quotients, contragredient duality, intertwiners, linear/projective equivalence, and core irreducibility.

**Main declarations**

- `TauCeti.IsProjectiveRep.inv_apply_apply`, `TauCeti.IsProjectiveRep.apply_inv_apply`, `TauCeti.IsProjectiveRep.symm_apply`, `TauCeti.rescale_one`, `TauCeti.rescale_mul`, `TauCeti.rescale_inv_rescale`.
- `TauCeti.IsProjectiveRep.prod`, `TauCeti.IsProjectiveRep.pi`, `TauCeti.IsProjectiveRep.directSum`, `TauCeti.dualProjectiveRep`, `TauCeti.IsProjectiveRep.dual`, `TauCeti.IsProjectiveRep.cohomologyClass_dual`.
- `TauCeti.IsProjectiveSubmodule`, `TauCeti.instCompleteLatticeIsProjectiveSubmodule`, `TauCeti.IsProjectiveRep.toTwistedModule`, `TauCeti.IsProjectiveRep.twistedSubmoduleOrderIso`, `TauCeti.projectiveSubrep`, `TauCeti.IsProjectiveRep.subrep`, `TauCeti.projectiveQuotient`, `TauCeti.IsProjectiveRep.quotient`.
- `TauCeti.IsProjectiveIntertwining`, `TauCeti.projectiveIntertwiningSubmodule`, `TauCeti.projectiveIntertwiningEndSubalgebra`, `TauCeti.projectiveIntertwiningEndSubring`, `TauCeti.ProjectiveLinearEquiv`, `TauCeti.IsLinearlyProjectiveEquiv`, `TauCeti.AreProjectivelyEquiv`, `TauCeti.IsIrreducibleProjectiveRep`, `TauCeti.swapZModTwoRatProdRep`, `TauCeti.isProjectiveRep_swapZModTwoRatProdRep`.

**Sources**: [Karpilovsky 1985](https://openalex.org/W641714024), *Projective Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Busby & Smith 1970](https://doi.org/10.1090/s0002-9947-1970-0264418-8), *Representations of twisted group algebras*


