# Quasi Frobenius

Area `PaperLib.RingTheory.QuasiFrobenius` of DeepMind's PaperLib: 10 modules, 534 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Annihilator` | 80 | Subset Annihilators, Galois Connections, and the Ikeda--Nakayama Criterion |
| `BassPapp` | 52 | The Bass--Papp Direct-Sum Theorem and Frobenius Calibration of Module Categories |
| `BilinearDuality` | 92 | Bilinear Pairings, Orthogonal Submodules, and Quasi-Frobenius Module Duality |
| `ChainRing` | 37 | Generator Ranks, Chain Rings, and Free Hulls |
| `Defs` | 58 | Self-Injective and Quasi-Frobenius Rings |
| `Faith` | 20 | Faith's One-Sided Noetherian Theorems and Osofsky's Commutative Perfect Theorem |
| `FaithWalker` | 39 | The Faith--Walker Projective-Injective Equivalence and Frobenius Module Categories |
| `FiniteFrobenius` | 34 | Frobenius Rings, Dual Cardinality, and Sesquilinear Submodule Duality |
| `GeneratingCharacter` | 47 | Generating Characters of Finite Frobenius Rings |
| `Nakayama` | 75 | Nakayama's Socle Bijection, Cogenerator Theorem, and Eilenberg--Nakayama Symmetry |

### Subset Annihilators, Galois Connections, and the Ikeda--Nakayama Criterion

`PaperLib.RingTheory.QuasiFrobenius.Annihilator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/Annihilator.lean) · 80 public theorems · 4 definitions · 923 lines

For a subset `S` of a semiring `R`, this module defines the left annihilator `Ring.leftAnnihilator S : Ideal R` (`{x : R | ∀ s ∈ S, x * s = 0}`) and the right annihilator `Ring.rightAnnihilator S : Submodule Rᵐᵒᵖ R` (`{x : R | ∀ s ∈ S, s * x = 0}`), bundles the two-sided ideal view `Ring.rightAnnihilatorIdeal J : Ideal R` for right ideals `J`, establishes opposite-ring compatibility and the antitone Galois connection between subsets and one-sided ideals, constructs `Ring.annihilatorOrderIso` under full double-annihilator hypotheses, and proves the Ikeda--Nakayama annihilator characterizations of left and right self-injectivity.

**Main declarations**

- `Ring.leftAnnihilator`, `Ring.rightAnnihilator`, `Ring.rightAnnihilatorIdeal`: left and right annihilators of `S : Set R` and bundled two-sided ideal view for `J : Submodule Rᵐᵒᵖ R`, with `Ring.leftAnnihilator_def`, `Ring.rightAnnihilator_def`, `Ring.rightAnnihilatorIdeal_def`, `Ring.mem_leftAnnihilator`, `Ring.mem_rightAnnihilator`, `Ring.mem_rightAnnihilatorIdeal`, `Ring.coe_leftAnnihilator`, `Ring.coe_rightAnnihilator`, `Ring.coe_rightAnnihilatorIdeal`, `Ring.rightAnnihilator_eq_comap_bot_colon`, `Ring.mul_mem_left_rightAnnihilator`, `Ring.instIsTwoSidedLeftAnnihilator`, and `Ring.instIsTwoSidedRightAnnihilatorIdeal`.
- `Ring.op_mem_leftAnnihilator_iff`, `Ring.op_mem_rightAnnihilator_iff`, `Ring.mem_leftAnnihilator_preimage_unop`, `Ring.mem_rightAnnihilator_preimage_unop`, `Ring.mem_rightAnnihilator_iff_mem_leftAnnihilator`, `Ring.leftAnnihilator_span_eq_annihilator`, `Ring.leftAnnihilator_coe_ideal_span`: opposite-ring duality and commutative specializations.
- `Ring.rightAnnihilator_coe_span`, `Ring.leftAnnihilator_coe_span`, `Ring.rightAnnihilator_sup`, `Ring.leftAnnihilator_sup`, `Ring.rightAnnihilator_iSup`, `Ring.leftAnnihilator_iSup`: span invariance and supremum-to-infimum laws.
- `Ring.subset_leftAnnihilator_iff`, `Ring.subset_leftAnnihilator_rightAnnihilator`, `Ring.subset_rightAnnihilator_leftAnnihilator`, `Ring.le_leftAnnihilator_rightAnnihilator`, `Ring.le_rightAnnihilator_leftAnnihilator`, `Ring.le_rightAnnihilator_iff`, `Ring.annihilatorGaloisConnection`, `Ring.leftAnnihilator_rightAnnihilator_leftAnnihilator`, `Ring.rightAnnihilator_leftAnnihilator_rightAnnihilator`: subset and ideal Galois adjunctions, double-annihilator inflation, and triple-annihilator identities.
- `Ring.annihilatorOrderIso`, `Ring.rightAnnihilator_inf_of_double_annihilator`, `Ring.leftAnnihilator_inf_of_double_annihilator`, `Ring.rightAnnihilator_iInf_of_double_annihilator`, `Ring.leftAnnihilator_iInf_of_double_annihilator`: bundled order anti-isomorphism `Ideal R ≃o (Submodule Rᵐᵒᵖ R)ᵒᵈ` and binary and indexed intersection-to-sum laws.
- `Ring.rightAnnihilator_leftAnnihilator_eq_of_fg`, `Ring.rightAnnihilator_leftAnnihilator_span_singleton`, `Ring.rightAnnihilator_inf`, `Ring.leftAnnihilator_rightAnnihilator_eq_of_fg`, `Ring.leftAnnihilator_rightAnnihilator_span_singleton`, `Ring.leftAnnihilator_inf`, `Ring.exists_mulRight_of_fg_of_ikeda_nakayama`, `Ring.exists_mulLeft_of_fg_of_ikeda_nakayama`, `Ring.baer_self_of_ikeda_nakayama`, `Ring.moduleInjective_self_of_ikeda_nakayama`, `Ring.moduleInjective_self_iff_ikeda_nakayama`, `Ring.baer_op_self_of_ikeda_nakayama`, `Ring.moduleInjective_op_self_of_ikeda_nakayama`, `Ring.moduleInjective_op_self_iff_ikeda_nakayama`: Ikeda--Nakayama theorems and converses.
- `Ring.leftAnnihilator_zmod_four_two`, `Ring.leftAnnihilator_rightAnnihilator_zmod_four_span_two`, `Ring.moduleInjective_zmod_four`, `Ring.leftAnnihilator_rightAnnihilator_int_span_two_ne`, `Ring.not_moduleInjective_int`: concrete nontrivial witnesses on `ZMod 4` and `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Ikeda–Nakayama theorem: a ring R is left (resp. right) self-injective iff finitely generated right (resp. left) ideals satisfy double-annihilator closure and the annihilator intersection rule r(I₁ ∩ I₂) = r(I₁) + r(I₂) (6 declarations; Ikeda & Nakayama 1954)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*; [Ikeda & Nakayama 1954](https://doi.org/10.1090/s0002-9939-1954-0060489-9), *On Some Characteristic Properties of Quasi-Frobenius and Regular Rings*


### The Bass--Papp Direct-Sum Theorem and Frobenius Calibration of Module Categories

`PaperLib.RingTheory.QuasiFrobenius.BassPapp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/BassPapp.lean) · 52 public theorems · 1 definitions · 767 lines

Over an associative ring `R`, direct products of injective left modules are always injective, whereas direct sums of injective modules are injective if and only if `R` is left Noetherian (Bass--Papp). Combining Bass--Papp direct sums with retracts of Baer modules shows that over any left Noetherian left self-injective ring, every free and every projective left module—without finite-generation or universe-smallness assumptions—satisfies Baer's extension criterion and is injective. Conversely, if projective and injective left `R`-modules coincide (equivalently, if `ModuleCat R` with its abelian exact structure is Frobenius), then `R` is both left self-injective and left Noetherian.

**Main declarations**

- `Module.Baer.dfinsupp`, `Module.Injective.dfinsupp`, `Module.Baer.finsupp`, `Module.Injective.finsupp`, `iSupIndep.dfinsuppLinearEquiv`, `iSupIndep.moduleBaer_iSup`, `iSupIndep.moduleInjective_iSup`: Bass--Papp forward theorem and independent submodule suprema.
- `Ring.isNoetherianRing_of_forall_nat_dfinsupp_injective`, `Ring.isNoetherianRing_iff_forall_nat_dfinsupp_injective`, `Ring.isNoetherianRing_iff_forall_dfinsupp_injective`, `Ring.isNoetherianRing_iff_forall_dfinsupp_baer`: Bass--Papp converse and full equivalences.
- `Module.Baer.of_projective`, `Module.Injective.of_projective`, `Module.Baer.of_free`, `Module.Injective.of_free`, `Ring.isLeftSelfInjective_iff_forall_projective_injective`, `Ring.isLeftSelfInjective_iff_forall_finsupp_injective`: projective-to-injective permanence and converse over left Noetherian left self-injective rings.
- `ModuleCat.abelian_enoughProjectives`, `ModuleCat.abelian_enoughInjectives`, `ModuleCat.abelian_isFrobenius_iff`, `ModuleCat.abelian_isFrobenius_iff_univ`, `Ring.isLeftSelfInjective_and_isNoetherian_of_projective_iff_injective`, `ModuleCat.isLeftSelfInjective_of_abelian_isFrobenius`, `ModuleCat.isNoetherianRing_of_abelian_isFrobenius`: Frobenius calibration of `ModuleCat R` and the Faith--Walker converse, with nontrivial witnesses on `AdjoinRoot (X ^ 2 : Polynomial ℚ)`, `ZMod 4`, `ℤ`, and `ℕ → ℚ`.

**Literature-linked results**

- *theorem, exact match* — Bass–Papp theorem (R is left Noetherian iff direct sums of injective left R-modules are injective) and equivalence of Frobenius module categories with left Noetherian left self-injective rings (6 declarations; Bass 1960)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Bass 1960](https://doi.org/10.1090/s0002-9947-1960-0157984-8), *Finitistic Dimension and a Homological Generalization of Semi-Primary Rings*


### Bilinear Pairings, Orthogonal Submodules, and Quasi-Frobenius Module Duality

`PaperLib.RingTheory.QuasiFrobenius.BilinearDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/BilinearDuality.lean) · 92 public theorems · 9 definitions · 1,151 lines

This module develops two-sided `(R, R)`-bilinear pairings between left and right modules over an associative ring `R`, together with finite-length composition-series combinatorics and the Anderson--Fuller / Curtis--Reiner duality theory for nondegenerate pairings over quasi-Frobenius rings:

- **Modular law and intermediate-length submodules**: establishes the unconditional `ℕ∞` modular law `Module.length R ↥(A ⊔ B) + Module.length R ↥(A ⊓ B) = Module.length R A + Module.length R B` for submodules of any `R`-module, its `ℕ`-valued specialization under `IsFiniteLength R M`, and existence of submodules of every intermediate length `r ≤ (Module.length R M).toNat`.
- **Two-sided `(R, R)`-bilinear pairings and orthogonals**: defines `Ring.IsBilinearPairing R f` for `f : M → N → R` (`M` a left `R`-module, `N` a left `Rᵐᵒᵖ`-module), induced dual maps `toLeftDual : N →ₗ[Rᵐᵒᵖ] (M →ₗ[R] R)` and `toRightDual : M →ₗ[R] (N →ₗ[Rᵐᵒᵖ] R)`, orthogonal submodule operators `Ring.rightOrthogonal` and `Ring.leftOrthogonal` with Galois-adjunction and supremum-to-infimum laws, nondegeneracy `Ring.IsNondegeneratePairing`, finite coordinate sum pairings `Ring.piPairing` with coordinatewise product orthogonals, and regular multiplication `Ring.mulPairing` recovering `Ring.rightAnnihilator` and `Ring.leftAnnihilator`.
- **Quasi-Frobenius module duality**: over `[Ring.IsQuasiFrobenius R]`, proves exact length preservation under `Hom_R(-, R)` and `Hom_{Rᵐᵒᵖ}(-, R)` on finite-length modules, equality of regular composition lengths `Module.length R R = Module.length Rᵐᵒᵖ R`, bijectivity of `toLeftDual` and `toRightDual` for finite-length nondegenerate pairings, complementary orthogonal length formulas, double-orthogonal closure `${}^\perp(A^\perp) = A` and `({}^\perp B)^\perp = B`, the bundled lattice anti-isomorphism `orthogonalOrderIso`, and the signed intersection length balance identity.
- **Concrete witnesses**: verifies non-semisimple quasi-Frobenius duality on `ZMod 4` for `mulPairing (ZMod 4)` and `Ideal.span {2}` of length `1`, and exhibits failure of double-orthogonal closure on `2ℤ` for `mulPairing ℤ` over the non-quasi-Frobenius ring `ℤ`.

**Main declarations**

- `Submodule.length_sup_add_length_inf`, `Submodule.toNat_length_sup_add_inf`, `Submodule.toNat_length_le_of_le`, `Submodule.toNat_length_eq_iff_of_le`, `Submodule.toNat_length_le`, `Submodule.exists_submodule_length_eq`, `Submodule.exists_submodule_toNat_length_eq`.
- `Ring.IsBilinearPairing`, `Ring.isBilinearPairing_iff`, `Ring.IsBilinearPairing.toLeftDual`, `Ring.IsBilinearPairing.toRightDual`, `Ring.rightOrthogonal`, `Ring.leftOrthogonal`, `Ring.subset_leftOrthogonal_iff`, `Ring.le_rightOrthogonal_iff`, `Ring.le_leftOrthogonal_rightOrthogonal`, `Ring.le_rightOrthogonal_leftOrthogonal`.
- `Ring.IsNondegeneratePairing`, `Ring.isNondegeneratePairing_def`, `Ring.isNondegeneratePairing_iff`, `Ring.IsNondegeneratePairing.toLeftDual_injective`, `Ring.IsNondegeneratePairing.toRightDual_injective`, `Ring.piPairing`, `Ring.IsBilinearPairing.piPairing`, `Ring.IsNondegeneratePairing.piPairing`, `Ring.rightOrthogonal_piPairing`, `Ring.leftOrthogonal_piPairing`, `Ring.mulPairing`, `Ring.isBilinearPairing_mulPairing`, `Ring.isNondegeneratePairing_mulPairing`, `Ring.rightOrthogonal_mulPairing`, `Ring.leftOrthogonal_mulPairing`.
- `Module.length_dual_eq`, `IsFiniteLength.dual`, `Module.toNat_length_dual_eq`, `Module.length_opDual_eq`, `IsFiniteLength.opDual`, `Module.toNat_length_opDual_eq`, `Module.length_self_eq_length_op_self`, `Module.toNat_length_self_eq_toNat_length_op_self`, `Ring.IsNondegeneratePairing.length_eq`, `Ring.IsNondegeneratePairing.toNat_length_eq`, `Ring.IsNondegeneratePairing.toLeftDual_bijective`, `Ring.IsNondegeneratePairing.toRightDual_bijective`, `Ring.length_rightOrthogonal_add`, `Ring.toNat_length_rightOrthogonal`, `Ring.length_leftOrthogonal_add`, `Ring.toNat_length_leftOrthogonal`, `Ring.leftOrthogonal_rightOrthogonal`, `Ring.rightOrthogonal_leftOrthogonal`, `Ring.IsNondegeneratePairing.orthogonalOrderIso`, `Ring.rightOrthogonal_inf`, `Ring.leftOrthogonal_inf`, `Ring.toNat_length_inf_leftOrthogonal_sub`.
- `Ring.toNat_length_zmod_four_span_two`, `Ring.zmod_four_mulPairing_witness`, `Ring.leftOrthogonal_rightOrthogonal_int_span_two_ne`.

**Literature-linked results**

- *theorem, exact match* — Length preservation under Hom-duality, Grassmannian orthogonal length formula, and double-orthogonal closure for nondegenerate pairings over quasi-Frobenius rings (7 declarations; Nicholson & Yousif 2003)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*


### Generator Ranks, Chain Rings, and Free Hulls

`PaperLib.RingTheory.QuasiFrobenius.ChainRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/ChainRing.lean) · 37 public theorems · 3 definitions · 1,139 lines

This module develops finite generator-rank bounds (`Submodule.spanFinrank`) over general rings and principal left ideal rings, introduces left, right, and two-sided chain rings (`Ring.IsLeftChainRing`, `Ring.IsRightChainRing`, `Ring.IsChainRing`), proves that every two-sided chain ring is quasi-Frobenius (`Ring.IsQuasiFrobenius`), and establishes the socle-length formula and existence of intersection-rank-preserving free hulls for submodules of finitely generated free modules over a two-sided chain ring.

**Main declarations**

- `Submodule.spanFinrank` API: `Submodule.spanFinrank_le_card_of_span_eq`, `Submodule.spanFinrank_top_eq_of_linearEquiv`, `Submodule.spanFinrank_sup_le`, `Submodule.spanFinrank_sup_span_singleton_le`, `Submodule.spanFinrank_pi_top_le`, `Submodule.exists_submodule_spanFinrank_eq`, `Submodule.exists_submodule_spanFinrank_eq_of_le_top`, `Submodule.exists_submodule_spanFinrank_pred_and_quotient_one`, `Submodule.spanFinrank_le_add_quotient`, `Submodule.spanFinrank_top_le_toNat_length`, `Submodule.spanFinrank_le_top`, `Submodule.spanFinrank_mono`, `Submodule.exists_superset_spanFinrank_eq`, `Submodule.spanFinrank_quotient_le_of_le`.
- Chain rings and structural properties: `Ring.IsLeftChainRing`, `Ring.isLeftChainRing_iff`, `Ring.IsRightChainRing`, `Ring.isRightChainRing_iff`, `Ring.IsChainRing`, `Ring.isChainRing_iff`, `RingEquiv.isLeftChainRing`, `RingEquiv.isLeftChainRing_iff`, `RingEquiv.isRightChainRing`, `RingEquiv.isRightChainRing_iff`, `RingEquiv.isChainRing`, `RingEquiv.isChainRing_iff`, `Ring.IsChainRing.instMulOpposite`, `Ring.IsLeftChainRing.isChainRing_of_commRing`, `Ring.IsLeftChainRing.instIsPrincipalIdealRing`, `Ring.IsLeftChainRing.le_total`, `Ring.IsLeftChainRing.finite_ideals`, `Ring.IsLeftChainRing.instIsNoetherianRing`, `Ring.IsLeftChainRing.instIsArtinianRing`, `Ring.IsLeftChainRing.isFiniteLength`, `Ring.IsLeftChainRing.isLocalRing`, `Ring.IsLeftChainRing.instIsTwoSided`, `Ring.IsRightChainRing.mul_mem_left`, `Ring.IsChainRing.instIsQuasiFrobenius`.
- Canonical instances and sharpness witnesses: `Ring.instIsLeftChainRingDivisionRing`, `Ring.instIsChainRingDivisionRing`, `Ring.instIsChainRingZModPrimePow`, `Ring.isChainRing_zmod_four_and_not_isSemisimpleRing`, `Ring.isQuasiFrobenius_and_pir_not_isLeftChainRing_zmod_two_prod`.
- Projective modules, socle lengths, and free hulls over two-sided chain rings: `Module.exists_fin_pi_linearEquiv_of_projective`, `Submodule.spanFinrank_fin_pi_of_isChainRing`, `Module.toNat_length_eq_spanFinrank_mul_of_projective`, `Submodule.spanFinrank_eq_socle_length_of_isChainRing`, `Submodule.exists_free_hull_and_socle_eq_of_isChainRing`, `Submodule.exists_free_hull_of_isChainRing`.

**Literature-linked results**

- *theorem, exact match* — Structure of modules over chain rings: every Artinian chain ring is QF, minimal generator count equals socle length, and every finitely generated submodule of R^n embeds essentially in a free summand (free hull) (6 declarations; Honold & Landjev 1999)
- *theorem, close match* — Commutative Artinian chain rings and prime-power residue ring examples (2 declarations; Clark & Liang 1973)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*; [Honold & Landjev 1999](https://doi.org/10.37236/1489), *Linear Codes over Finite Chain Rings*; [Clark & Liang 1973](https://doi.org/10.1016/0021-8693(73)90055-0), *Enumeration of finite commutative chain rings*


### Self-Injective and Quasi-Frobenius Rings

`PaperLib.RingTheory.QuasiFrobenius.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/Defs.lean) · 58 public theorems · 6 definitions · 888 lines

A ring `R` is **left self-injective** (`Ring.IsLeftSelfInjective R`) when its regular left module is injective (`Module.Injective R R`), **right self-injective** (`Ring.IsRightSelfInjective R`) when its regular right module is injective (`Module.Injective Rᵐᵒᵖ R`), **two-sided self-injective** (`Ring.IsSelfInjective R`) when both conditions hold, and **quasi-Frobenius** (`Ring.IsQuasiFrobenius R`) when it is two-sided Artinian and two-sided self-injective.

**Main declarations**

- `Ring.IsLeftSelfInjective`, `Ring.IsRightSelfInjective`, `Ring.IsSelfInjective`, `Ring.IsQuasiFrobenius`, `Ring.isLeftSelfInjective_iff`, `Ring.isLeftSelfInjective_iff_baer`, `Ring.isRightSelfInjective_iff`, `Ring.isRightSelfInjective_iff_baer`, `Ring.isSelfInjective_iff`, `Ring.isSelfInjective_iff_moduleInjective`, `Ring.isQuasiFrobenius_iff`, `Ring.isQuasiFrobenius_iff_moduleInjective`.
- `Ring.isLeftSelfInjective_mulOpposite_iff`, `Ring.isRightSelfInjective_mulOpposite_iff`, `Ring.isSelfInjective_mulOpposite_iff`, `Ring.isQuasiFrobenius_mulOpposite_iff`, `CommRing.isLeftSelfInjective_iff_isRightSelfInjective`, `CommRing.isSelfInjective_iff_isLeftSelfInjective`, `CommRing.isQuasiFrobenius_iff`, `CommRing.isQuasiFrobenius_iff_isQuasiFrobeniusRing`, `RingEquiv.isLeftSelfInjective_iff`, `RingEquiv.isRightSelfInjective_iff`, `RingEquiv.isSelfInjective_iff`, `RingEquiv.isQuasiFrobenius_iff`.
- `Ring.isLeftSelfInjective_prod_iff`, `Ring.isRightSelfInjective_prod_iff`, `Ring.isSelfInjective_prod_iff`, `Ring.isQuasiFrobenius_prod_iff`, `Ring.isLeftSelfInjective_pi_iff`, `Ring.isRightSelfInjective_pi_iff`, `Ring.isSelfInjective_pi_iff`, `Ring.isQuasiFrobenius_pi_iff`.
- `Ring.IsQuasiFrobenius.of_isSemisimpleRing`, `Ring.IsQuasiFrobenius.isNoetherianRing`, `Ring.IsQuasiFrobenius.isNoetherianRing_op`, `Ring.IsQuasiFrobenius.isSemiprimaryRing`, `Ring.IsQuasiFrobenius.isSemiprimaryRing_op`, `Ring.IsQuasiFrobenius.isSemiperfectRing`, `Ring.IsQuasiFrobenius.isSemiperfectRing_op`, `Ring.IsQuasiFrobenius.toIsIwanagaGorenstein`.
- `LinearMap.IsFrobeniusFunctional.isQuasiFrobenius`, `Matrix.isQuasiFrobenius`, `AdjoinRoot.isQuasiFrobenius`, `Ring.instIsQuasiFrobeniusZMod`, `Ring.isQuasiFrobenius_zmod_four_and_not_isSemisimpleRing`, `Ring.isNoetherianRing_int_and_not_isLeftSelfInjective`, `Ring.isSelfInjective_nat_arrow_rat_and_not_isQuasiFrobenius`, `Ring.isLocalRing_trivSqZeroExt_prod_and_not_isSelfInjective`, `Ring.isArtinianRing_trivSqZeroExt_rat_prod_and_not_isLeftSelfInjective`.

**Literature-linked results**

- *theorem, exact match* — Homological and structural properties of quasi-Frobenius rings, Frobenius algebras, and matrix rings M_n(R) (6 declarations; Eilenberg & Nakayama 1955)
- *theorem, close match* — Left-right symmetry and defining Artinian self-injective characterization of quasi-Frobenius rings (2 declarations; Nakayama 1939)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Eilenberg & Nakayama 1955](https://doi.org/10.1017/s0027763000023229), *On the Dimension of Modules and Algebras, II: (Frobenius Algebras and Quasi-Frobenius Rings)*; [Nakayama 1939](https://doi.org/10.2307/1968946), *On Frobeniusean Algebras. I*


### Faith's One-Sided Noetherian Theorems and Osofsky's Commutative Perfect Theorem

`PaperLib.RingTheory.QuasiFrobenius.Faith` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/Faith.lean) · 20 public theorems · 5 definitions · 990 lines

This module develops Utumi--Faith's right singular ideal characterization of the Jacobson radical of a right self-injective ring, Faith's one-sided Noetherian characterizations of quasi-Frobenius rings, and Osofsky's theorem that every commutative perfect self-injective ring is quasi-Frobenius:

- **Right singular ideal and Utumi--Faith**: `Ring.rightSingularIdeal R` is two-sided, equals `Ring.jacobson R` when `[IsRightSelfInjective R]`, and makes `R ⧸ Ring.jacobson R` von Neumann regular (hence semisimple Artinian under left or right Noetherianity).
- **Faith's one-sided Noetherian theorems**: `IsQuasiFrobenius` follows from `[IsNoetherianRing Rᵐᵒᵖ] [IsRightSelfInjective R]` (via ascending `rightAnnihilator {x ^ k}`, Levitzki, and Hopkins--Levitzki), from `[IsNoetherianRing R] [IsRightSelfInjective R]` (via stabilizing `rightAnnihilator (J ^ k)`, Nakayama, semiprimary simple-module embedding, and a Hom-quotient of `leftAnnihilator (J ^ (k + 1))`), and from left self-injective counterparts.
- **Osofsky's commutative perfect theorem**: decomposing `R` via `Ring.isLeftPerfect_tfae` into local self-injective factors `(S, 𝔪)` with `𝔪.IsTNilpotent`, the pairing between `𝔪 / 𝔪²` and `Ideal.socle (𝔪 ^ 2) S / TauCeti.socle S S` with `rank_lt_rank_dual` forces `FiniteDimensional (S ⧸ 𝔪) (𝔪 / 𝔪²)`, hence `𝔪.FG`, nilpotence of `𝔪`, and QF.

**Main declarations**

- `Ring.rightSingularIdeal`, `Ring.rightSingularIdeal_def`, `Ring.mem_rightSingularIdeal_iff`, `Ring.instIsTwoSidedRightSingularIdeal`, `Ring.jacobson_eq_rightSingularIdeal`, `Ring.isVonNeumannRegular_quotient_jacobson_of_isRightSelfInjective`, `Ring.isSemisimpleRing_of_isVonNeumannRegular_of_isNoetherianRing`, `Ring.isSemisimpleRing_of_isVonNeumannRegular_of_isNoetherianRing_op`, `Ring.exists_injective_linearMap_of_isSimpleModule_of_isSemiprimaryRing`.
- `Ring.IsQuasiFrobenius.of_isNoetherianRing_op_of_isRightSelfInjective`, `Ring.IsQuasiFrobenius.of_isNoetherianRing_of_isRightSelfInjective`, `Ring.IsQuasiFrobenius.of_isNoetherianRing_of_isLeftSelfInjective`, `Ring.IsQuasiFrobenius.of_isNoetherianRing_op_of_isLeftSelfInjective`, `Ring.isQuasiFrobenius_faith_tfae`.
- `CommRing.isQuasiFrobenius_of_isLocalRing_of_isTNilpotent_of_isLeftSelfInjective`, `CommRing.isQuasiFrobenius_of_isLeftPerfect_of_isLeftSelfInjective`, `CommRing.isQuasiFrobenius_iff_isLeftPerfect_and_isLeftSelfInjective`.
- `Ring.rightSingularIdeal_zmod_four`, `Ring.rightSingularIdeal_int`, `Ring.isQuasiFrobenius_zmod_four_of_faith`, `Ring.isQuasiFrobenius_zmod_four_of_osofsky`, `Ring.not_isRightSelfInjective_int`.

**Literature-linked results**

- *theorem, exact match* — Faith's theorem: any one-sided Noetherian one-sided self-injective ring is two-sided Artinian and quasi-Frobenius (5 declarations; Faith 1966)
- *theorem, exact match* — Osofsky's theorem on semiprimary/perfect self-injective rings and simple-into-regular embeddings (2 declarations; Osofsky 1966)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Faith 1966](https://doi.org/10.1017/s0027763000011983), *Rings with Ascending Condition on Annihilators*; [Osofsky 1966](https://doi.org/10.1016/0021-8693(66)90028-7), *A generalization of quasi-frobenius rings*


### The Faith--Walker Projective-Injective Equivalence and Frobenius Module Categories

`PaperLib.RingTheory.QuasiFrobenius.FaithWalker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/FaithWalker.lean) · 39 public theorems · 0 definitions · 728 lines

Over a quasi-Frobenius ring `R`, every simple left `R`-module is isomorphic to the simple essential socle of an indecomposable projective-injective left ideal `Ideal.span {eᵢ}`, so any embedding of a simple module into an injective (or Baer) left `R`-module extends to an embedding of `Ideal.span {eᵢ}`. Applying Zorn's lemma together with Bass--Papp direct-sum injectivity shows that every Baer (in particular, every injective) left `R`-module—without any finite-generation restriction—decomposes as an internal direct sum of nonzero projective-injective submodules, embeds as a direct summand into a free left `R`-module, and is therefore projective.

**Main declarations**

- **Simple-socle extensions and direct-sum decompositions of injectives**: `CompleteOrthogonalIdempotents.exists_extension_of_isSimpleModule_of_baer`, `CompleteOrthogonalIdempotents.exists_extension_of_isSimpleModule`, `Ring.exists_isPrimitiveIdempotent_injective_extension_of_baer`, `Ring.exists_isPrimitiveIdempotent_injective_extension`, `Ring.IsQuasiFrobenius.exists_iSupIndep_projective_injective_of_baer`, `Ring.IsQuasiFrobenius.exists_dfinsupp_linearEquiv_of_baer`, `Ring.IsQuasiFrobenius.exists_iSupIndep_projective_injective`, `Ring.IsQuasiFrobenius.moduleProjective_of_baer`, `Ring.IsQuasiFrobenius.moduleProjective_of_injective`, `Ring.IsQuasiFrobenius.exists_split_injective_finsupp`.
- **Faith--Walker projective-injective equivalence and Frobenius `ModuleCat R`**: `Ring.IsQuasiFrobenius.moduleProjective_iff_moduleBaer`, `Ring.IsQuasiFrobenius.moduleProjective_iff_moduleInjective`, `Ring.IsQuasiFrobenius.moduleProjective_iff_moduleInjective_univ`, `Ring.IsQuasiFrobenius.moduleProjective_op_iff_moduleBaer`, `Ring.IsQuasiFrobenius.moduleProjective_op_iff_moduleInjective`, `ModuleCat.abelian_isFrobenius_of_isQuasiFrobenius`, `ModuleCat.abelian_isFrobenius_univ_of_isQuasiFrobenius`, `ModuleCat.abelian_isFrobenius_op_of_isQuasiFrobenius`.
- **Multi-way characterizations (`List.TFAE` and `iff`s) and separation witnesses**: `Ring.isQuasiFrobenius_tfae_of_isSemiprimaryRing`, `Ring.isQuasiFrobenius_tfae_of_isArtinianRing`, `CommRing.isQuasiFrobenius_tfae`, `Ring.isQuasiFrobenius_tfae_of_op`, `Ring.projective_iff_injective_zmod_four_and_isFrobenius`, `Ring.projective_iff_injective_matrix_rat_and_isFrobenius`, `Ring.moduleInjective_int_rat_and_not_moduleProjective`, `Ring.isArtinianRing_trivSqZeroExt_and_not_isFrobenius`.

**Literature-linked results**

- *theorem, exact match* — Faith–Walker theorem: R is quasi-Frobenius iff every injective R-module is projective iff projective and injective R-modules coincide (i.e. ModuleCat R is Frobenius) (8 declarations; Faith & Walker 1967)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Faith & Walker 1967](https://doi.org/10.1016/0021-8693(67)90035-x), *Direct-sum representations of injective modules*


### Frobenius Rings, Dual Cardinality, and Sesquilinear Submodule Duality

`PaperLib.RingTheory.QuasiFrobenius.FiniteFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/FiniteFrobenius.lean) · 34 public theorems · 6 definitions · 1,383 lines

An Artinian self-injective (quasi-Frobenius) ring `R` is **Frobenius** (`Ring.IsFrobenius R`) when its left socle `TauCeti.socle R R` is isomorphic as a left `R`-module to the radical quotient `R ⧸ Ring.jacobson R`. For a Frobenius ring `R` and a finite left `R`-module `M`, the `R`-dual `M →ₗ[R] R` has the same cardinality as `M`, and every nondegenerate sesquilinear pairing satisfies the double-orthogonal and cardinality-product duality of Szabo and Wood.

**Main declarations**

- `Ring.IsFrobenius`, `Ring.isFrobenius_iff`, `Ring.IsFrobenius.of_isSemisimpleRing`, `Ring.IsFrobenius.of_divisionRing`, `RingEquiv.isFrobenius`, `RingEquiv.isFrobenius_iff`, `Ring.IsFrobenius.prod`, `Ring.isFrobenius_prod_iff`: definition and permanence of Frobenius rings.
- `CommRing.isFrobenius_of_isQuasiFrobenius`, `CommRing.isFrobenius_iff_isQuasiFrobenius`, `Ring.instIsFrobeniusZMod`, `AdjoinRoot.isFrobenius`, `Matrix.isFrobenius`: every commutative quasi-Frobenius ring (in particular `ZMod n` and `AdjoinRoot g`) and every matrix ring over a division ring is Frobenius, plus concrete positive and negative witnesses.
- `IsSemisimpleRing.natCard_linearMap_self_of_isSimpleModule`, `Ring.IsFrobenius.natCard_linearMap_of_isSimpleModule`, `Ring.linearMapQuotientEquivSubmoduleVanish`, `Ring.natCard_linearMap_eq_mul_of_isLeftSelfInjective`, `Ring.IsFrobenius.natCard_linearMap_eq`: Wedderburn--Artin dual cardinality for simple modules and the full dual-cardinality equality `Nat.card (M →ₗ[R] R) = Nat.card M` for finite modules over a Frobenius ring.
- `Ring.leftOrtho`, `Ring.rightOrtho`, `Ring.IsFrobenius.sesquilinearDual_eq_and_card_mul`, `Ring.sesquilinearDual_zmod_four_witness`: left and right orthogonals for a `ζ`-sesquilinear pairing, the Szabo--Wood double-orthogonal and product-cardinality theorem, and a concrete witness over `ZMod 4`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of commutative Frobenius and QF rings, Morita/matrix stability, and Honold's cardinality identity for Hom_R(M, R) on simple modules (3 declarations; Honold 2001)
- *theorem, exact match* — Wood's cardinality identity |Hom_R(M, R)| = |M| and double-orthogonal/product-cardinality theorem |C|·|C^⊥| = |R|^n for finite Frobenius rings (3 declarations; Wood 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*; [Honold 2001](https://doi.org/10.1007/pl00000451), *Characterization of finite Frobenius rings*; [Wood 1999](https://doi.org/10.1353/ajm.1999.0024), *Duality for modules over finite rings and applications to coding theory*


### Generating Characters of Finite Frobenius Rings

`PaperLib.RingTheory.QuasiFrobenius.GeneratingCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/GeneratingCharacter.lean) · 47 public theorems · 5 definitions · 706 lines

An additive character `χ : AddChar R Circle` on an associative unital ring `R` is a **generating character** (`Ring.IsGeneratingCharacter χ`) if the left-multiplication shift map `a ↦ (x ↦ χ (a * x))` is a bijection `R → AddChar R Circle`. A ring `R` is a **finite Frobenius ring** (`Ring.IsFrobeniusRing R`) if `R` is finite and admits a generating character.

**Main declarations**

- `AddChar.leftMulShift`, `AddChar.leftMulShift_def`, `AddChar.leftMulShift_apply`, `AddChar.leftMulShift_zero`, `AddChar.leftMulShift_one`, `AddChar.leftMulShift_add`, `AddChar.leftMulShift_leftMulShift`, `AddChar.leftMulShift_neg`: left-multiplication shifts on `AddChar R Circle`.
- `Ring.IsGeneratingCharacter`, `Ring.isGeneratingCharacter_def`, `Ring.isGeneratingCharacter_iff`, `Ring.IsGeneratingCharacter.existsUnique_leftMulShift`: generating characters on arbitrary rings.
- `Ring.IsFrobeniusRing`, `Ring.isFrobeniusRing_def`, `Ring.isFrobeniusRing_iff`, `Ring.IsFrobeniusRing.finite`, `Ring.IsFrobeniusRing.exists_isGeneratingCharacter`: finite Frobenius rings via generating characters.
- `Ring.IsGeneratingCharacter.sum_leftMul_eq_zero`, `Ring.IsGeneratingCharacter.sum_leftMul_eq_ite`, `AddChar.exists_ne_one_of_ne_zero`, `AddChar.forall_eq_one_iff`, `Ring.IsGeneratingCharacter.eq_zero_of_forall_left_mul_eq_one`, `Ring.IsGeneratingCharacter.sum_rightMul_eq_zero`, `Ring.IsGeneratingCharacter.sum_rightMul_eq_ite`: character orthogonality and two-sided separation over possibly non-commutative finite rings.
- `RingEquiv.isGeneratingCharacter_comp`, `RingEquiv.isGeneratingCharacter_comp_iff`, `RingEquiv.isFrobeniusRing`, `RingEquiv.isFrobeniusRing_iff`: invariance under ring isomorphisms.
- `ZMod.isGeneratingCharacter_toCircle`, `ZMod.isFrobeniusRing`, `FiniteField.traceCircleChar`, `FiniteField.traceCircleChar_def`, `FiniteField.traceCircleChar_apply`, `FiniteField.isGeneratingCharacter_traceCircle`, `FiniteField.isFrobeniusRing`, `Matrix.traceCircleChar`, `Matrix.traceCircleChar_def`, `Matrix.traceCircleChar_apply`, `Matrix.isGeneratingCharacter_traceCircleChar`, `Ring.IsFrobeniusRing.matrix`, `Matrix.isFrobeniusRing`: canonical finite Frobenius rings.
- `Ring.isFrobeniusRing_zmod_four`, `Ring.isFrobeniusRing_galoisField_two_two`, `Ring.isFrobeniusRing_matrix_fin_two_zmod_two`, `Ring.not_isFrobeniusRing_int`, `Ring.not_isFrobeniusRing_trivSqZeroExt`: nontrivial commutative, non-commutative, and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Wood's generating-character theory for finite Frobenius rings: left/right character orthogonality sums and explicit generating characters on ℤ/nℤ, finite fields, and matrix rings (7 declarations; Wood 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*; [Wood 1999](https://doi.org/10.1353/ajm.1999.0024), *Duality for modules over finite rings and applications to coding theory*


### Nakayama's Socle Bijection, Cogenerator Theorem, and Eilenberg--Nakayama Symmetry

`PaperLib.RingTheory.QuasiFrobenius.Nakayama` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/QuasiFrobenius/Nakayama.lean) · 75 public theorems · 9 definitions · 937 lines

Over a left Artinian, left self-injective ring `R`, decomposing `1 = e₁ + ⋯ + eₙ` into primitive orthogonal idempotents equips each indecomposable projective-injective left ideal `Ideal.span {eᵢ}` with a simple essential socle `TauCeti.socle R (Ideal.span {eᵢ})`. Comparing simple tops and simple socles via pigeonhole yields Nakayama's bijection between isomorphism classes of indecomposable projective left `R`-modules and simple left `R`-modules. Consequently every simple left `R`-module embeds into `R`, making `R` an injective cogenerator, forcing double-annihilator closure on all left and right ideals, and establishing the Ikeda--Nakayama and Eilenberg--Nakayama five-way characterization of quasi-Frobenius rings and the ideal-lattice order anti-isomorphism.

**Main declarations**

- `TauCeti.IsIndecomposableModule.isEssential_of_ne_bot`, `TauCeti.IsIndecomposableModule.isSimpleModule_socle`, `TauCeti.nonempty_linearEquiv_iff_socle`.
- `Ring.IndecomposableProjectiveIsoClass`, `Ring.SimpleModuleIsoClass`, `Ring.nakayamaSocleEquiv`, `Ring.isSimpleModule_iff_exists_isPrimitiveIdempotent_socle`.
- `Ring.exists_injective_linearMap_of_isSimpleModule`, `Ring.exists_linearMap_apply_ne_zero`, `Ring.opDualEval_injective`, `Ring.exists_injective_linearMap_fin_pi`.
- `Ring.IsQuasiFrobenius.of_isArtinianRing_of_isLeftSelfInjective`, `Ring.isQuasiFrobenius_tfae`.
- `Ring.qfAnnihilatorOrderIso`, `Ring.minimalLeftIdealEquivMaximalRightIdeal`, `Ring.minimalRightIdealEquivMaximalLeftIdeal`.

**Literature-linked results**

- *theorem, exact match* — Nakayama's structure theorems for quasi-Frobenius rings: simple essential socles of principal indecomposable projectives, Nakayama permutation, and unrestricted double-annihilator law (6 declarations; Nakayama 1939)
- *theorem, exact match* — Equivalence of Artinian self-injective and Noetherian double-annihilator definitions of quasi-Frobenius rings and minimal/maximal ideal duality (4 declarations; Nakayama 1941)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Nakayama 1939](https://doi.org/10.2307/1968946), *On Frobeniusean Algebras. I*; [Nakayama 1941](https://doi.org/10.2307/1968984), *On Frobeniusean Algebras. II*


