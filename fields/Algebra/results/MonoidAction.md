# Monoid Action

Area `PaperLib.Algebra.MonoidAction` of DeepMind's PaperLib: 7 modules, 728 public theorems, 170 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Coherent` | 54 | Coherent Monoids, Annihilator Congruences, and Gould's Characterization |
| `Congruence` | 170 | Congruences, Isomorphism Theorems, Rees Quotients, and Amalgamations of Monoid Actions |
| `Endomorphism` | 32 | Endomorphism Monoids and Power Congruences of Monoid Acts |
| `Equation` | 221 | Equations over Monoid Acts, Consistency, Universal Quotients, and Retracts |
| `Free` | 138 | Free, Finitely Generated, Monogenic, and Finitely Presented Monoid Actions |
| `Projectivity` | 20 | Projective, Quasi-Injective, and Quasi-Projective Monoid Acts |
| `Purity` | 93 | Purity Hierarchy, Local Fixed Points, Injective Acts, and Gould's Diagram Criteria |

### Coherent Monoids, Annihilator Congruences, and Gould's Characterization

`PaperLib.Algebra.MonoidAction.Coherent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAction/Coherent.lean) · 54 public theorems · 16 definitions · 1,469 lines

This module develops left and right annihilator congruences of elements in monoid acts (`MulAction.annihilatorCon`, `MulAction.rightAnnihilatorCon`), finite-presentation permanence under finitely generated quotients, binary amalgamations, and sub-act unions, left and right coherent monoids (`Monoid.IsLeftCoherent`, `Monoid.IsRightCoherent`), universe-polymorphic sub-act elimination, Gould's four-way characterization of coherent monoids (`Monoid.isLeftCoherent_tfae`, `Monoid.isRightCoherent_tfae`), monoid-isomorphism invariance and commutative left-right symmetry, coherency of finite monoids and groups (`Monoid.isLeftCoherent_of_finite`, `Monoid.isRightCoherent_of_finite`, `Group.isLeftCoherent`, `Group.isRightCoherent`), and `[Nontrivial]` witnesses separating coherent and non-coherent commutative monoids (`Monoid.AdjoinNilZero`, `Monoid.exists_commMonoid_not_isRightCoherent`).

**Main declarations**

- **Annihilator congruences**: `MulAction.annihilatorCon`, `MulAction.annihilatorCon_mk'_rel`, `MulAction.quotientAnnihilatorConEquivClosure`, `MulAction.finitePresentation_closure_singleton_iff`, `MulAction.rightAnnihilatorCon`, `MulAction.rightAnnihilatorCon_mk'_rel`, `MulAction.congr_opMulActionEquiv_rightAnnihilatorCon`, `MulAction.quotientRightAnnihilatorConEquivClosure`, `MulAction.rightAnnihilatorCon_fg_iff`, `MulAction.finitePresentation_rightClosure_singleton_iff`.
- **Quotient and pushout finite presentation**: `MulAction.FinitePresentation.quotient_of_fg`, `MulAction.Amalgam.finitePresentation`, `SubMulAction.infInclLeft`, `SubMulAction.infInclRight`, `SubMulAction.amalgamInfEquivSup`, `SubMulAction.finitePresentation_sup_of_fg_inf`.
- **Coherent monoids & Gould's TFAE**: `Monoid.IsLeftCoherent`, `Monoid.IsRightCoherent`, `Monoid.isLeftCoherent_iff`, `Monoid.isRightCoherent_iff`, `Monoid.IsLeftCoherent.finitePresentation_subact`, `Monoid.IsRightCoherent.finitePresentation_subact`, `MulAction.forall_fg_subact_finitePresentation_iff`, `MulAction.forall_fg_rightSubact_finitePresentation_iff`, `Monoid.isLeftCoherent_tfae`, `Monoid.isRightCoherent_tfae`, `Monoid.isLeftCoherent_iff_forall_finite_freeAct`, `Monoid.isRightCoherent_iff_forall_finite_freeRightAct`, `MulEquiv.isLeftCoherent_iff`, `MulEquiv.isRightCoherent_iff`, `Monoid.isRightCoherent_iff_isLeftCoherent`.
- **Coherent classes & witnesses**: `Monoid.isLeftCoherent_of_finite`, `Monoid.isRightCoherent_of_finite`, `Group.smulConOrderIsoSubgroup`, `Group.fg_smulCon_iff`, `Group.isLeftCoherent`, `Group.isRightCoherent`, `Monoid.isRightCoherent_zmod_two`, `Monoid.isRightCoherent_multiplicative_int`, `Monoid.isRightCoherent_and_not_fg_multiplicative_rat`, `Monoid.AdjoinNilZero`, `Monoid.AdjoinNilZero.not_isRightCoherent_of_not_fg`, `Monoid.not_isRightCoherent_adjoinNilZero_multiplicative_rat`, `Monoid.exists_commMonoid_not_isRightCoherent`.

**Literature-linked results**

- *theorem, close match* — Finite-presentation permanence under pushouts and Gould's characterization of coherent monoids via annihilator congruences. (54 declarations; Gould 1992; Stenström 1971)

**Sources**: [Kilp, Knauer & Mikhalev 2000](https://doi.org/10.1515/9783110812909), *Monoids, Acts and Categories*; [Clifford & Preston 1967](https://doi.org/10.1090/surv/007.2), *The Algebraic Theory of Semigroups, Volume II*; [Gould 1992](https://doi.org/10.1017/s1446788700035771), *Coherent Monoids*; [Stenström 1971](https://doi.org/10.1002/mana.19710480124), *Flatness and localization over monoids*


### Congruences, Isomorphism Theorems, Rees Quotients, and Amalgamations of Monoid Actions

`PaperLib.Algebra.MonoidAction.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAction/Congruence.lean) · 170 public theorems · 53 definitions · 1,459 lines

This module develops the domain-agnostic theory of scalar and monoid-action congruences (`SMulCon`), generated congruences, equivariant quotient isomorphism and correspondence theorems, Rees congruences and quotients of `SubMulAction`s, and binary and indexed amalgamated coproducts (pushouts) of `S`-acts with injectivity and intersection transfer for monomorphic spans.

**Main declarations**

- **Equivariant bijection helper**: `PaperLib.MulActionEquiv.ofBijective`, `PaperLib.MulActionEquiv.ofBijective_def`, `PaperLib.MulActionEquiv.ofBijective_apply`.
- **Core `SMulCon` lattice and closure API**: `SMulCon.Inductive`, `SMulCon.instFunLike`, `SMulCon.toSetoid_injective`, `SMulCon.toSetoid_inj`, `SMulCon.rel_eq_coe`, `SMulCon.rel_mk`, `SMulCon.ext`, `SMulCon.ext_iff`, `SMulCon.coe_inj`, `SMulCon.refl`, `SMulCon.symm`, `SMulCon.trans`, `SMulCon.smul_rel`, `SMulCon.ker_apply`, `SMulCon.instCompleteLattice`, `SMulCon.le_def`, `SMulCon.bot_rel`, `SMulCon.top_rel`, `SMulCon.inf_rel`, `SMulCon.sInf_rel`, `SMulCon.iInf_rel`, `SMulCon.eq_bot_iff`, `SMulCon.eq_top_iff`, `SMulCon.ker_eq_bot_iff`, `SMulCon.smulConGen`, `SMulCon.smulConGen_def`, `SMulCon.smulConGen_rel_iff_inductive`, `SMulCon.smulConGen_eq`, `SMulCon.rel_smulConGen_of`, `SMulCon.smulConGen_le`, `SMulCon.smulConGen_mono`, `SMulCon.smulConGen_induction`, `SMulCon.gi`, `SMulCon.sup_eq_smulConGen`, `SMulCon.sSup_eq_smulConGen`, `SMulCon.comap`, `SMulCon.comap_def`, `SMulCon.comap_rel`, `SMulCon.comap_mono`.
- **Sub-act image/preimage/range and Rees quotients**: `SubMulAction.map`, `SubMulAction.map_comp`, `SubMulAction.comap`, `SubMulAction.gc_map_comap`, `SubMulAction.range`, `SubMulAction.codRestrict`, `SubMulAction.rangeRestrict`, `SubMulAction.rangeRestrict_surjective`, `SubMulAction.reesCon`, `SubMulAction.reesCon_rel`, `SubMulAction.reesCon_mono`, `SubMulAction.reesCon_mk'_eq_of_mem`, `SubMulAction.reesCon_mk'_eq_iff_of_notMem`, `SubMulAction.injOn_compl_reesCon_mk'`, `SubMulAction.reesZero`, `SubMulAction.reesCon_mk'_eq_reesZero_of_mem`, `SubMulAction.smul_reesZero`, `SubMulAction.preimage_reesZero`, `SubMulAction.reesLift`, `SubMulAction.reesLiftEquiv`, `SubMulAction.natCard_reesCon_quotient_eq_compl_add_one`, `SubMulAction.natCard_reesCon_quotient_add_natCard`.
- **Quotient morphisms and the three isomorphism + correspondence theorems**: `SMulCon.mk'`, `SMulCon.mk'_def`, `SMulCon.mk'_apply`, `SMulCon.quotient_mk_eq_mk'`, `SMulCon.mk'_surjective`, `SMulCon.eq_iff`, `SMulCon.ker_mk'`, `SMulCon.Quotient.inductionOn`, `SMulCon.Quotient.inductionOn₂`, `SMulCon.hom_ext`, `SMulCon.lift`, `SMulCon.lift_mk'`, `SMulCon.lift_unique`, `SMulCon.liftEquiv`, `SMulCon.mapOfLE`, `SMulCon.quotientBotEquiv`, `SMulCon.kerLift`, `SMulCon.kerLift_mk'`, `SMulCon.kerLift_injective`, `SMulCon.quotientKerEquivRange`, `SMulCon.quotientKerEquivOfRightInverse`, `SMulCon.quotientKerEquivOfSurjective`, `SMulCon.quotientCon`, `SMulCon.quotientQuotientEquiv`, `SMulCon.correspondenceOrderIso`, `SMulCon.saturation`, `SMulCon.le_saturation`, `SMulCon.quotientComapSubtypeEquivMapMk'`, `SMulCon.mapMk'EquivQuotientComapSaturation`, `SMulCon.mapMk'EquivQuotientComapSaturation_apply_of_mem`, `SMulCon.diamondEquiv`.
- **Coproduct combinators and binary/indexed amalgamated pushouts**: `MulActionHom.inl`, `MulActionHom.inr`, `MulActionHom.sumElim`, `MulActionHom.sigmaMk`, `MulActionHom.sigmaDesc`, `MulAction.amalgamCon`, `MulAction.Amalgam`, `MulAction.Amalgam.inl`, `MulAction.Amalgam.inr`, `MulAction.Amalgam.inl_apply_eq_inr_apply`, `MulAction.Amalgam.inl_comp_eq_inr_comp`, `MulAction.Amalgam.range_inl_union_range_inr`, `MulAction.Amalgam.desc`, `MulAction.Amalgam.descEquiv`, `MulAction.Amalgam.hom_ext`, `MulAction.Amalgam.inl_injective_of_right_injective`, `MulAction.Amalgam.inr_injective_of_left_injective`, `MulAction.Amalgam.inl_eq_inr_iff`, `MulAction.Amalgam.range_inl_inter_range_inr`, `MulAction.indexedAmalgamCon`, `MulAction.IndexedAmalgam`, `MulAction.IndexedAmalgam.mk`, `MulAction.IndexedAmalgam.mk_apply_eq`, `MulAction.IndexedAmalgam.mk_comp_eq`, `MulAction.IndexedAmalgam.desc`, `MulAction.IndexedAmalgam.descEquiv`, `MulAction.IndexedAmalgam.hom_ext`, `MulAction.IndexedAmalgam.mk_injective`, `MulAction.IndexedAmalgam.mk_eq_iff`, `MulAction.IndexedAmalgam.mk_eq_iff_of_ne`.
- **Non-vacuity and hypothesis-sharpness witnesses**: `SMulCon.exists_strict_chain_perm_bool`, `SubMulAction.exists_nontrivial_reesCon_perm_bool`, `MulAction.Amalgam.exists_nontrivial_injective_amalgam`, `MulAction.Amalgam.exists_not_injective_inl_of_not_injective_right`.

**Literature-linked results**

- *theorem, close match* — First, third, and lattice correspondence isomorphism theorems, Rees quotient universal properties, and pushout descriptions for monoid actions. (170 declarations; Kilp, Knauer & Mikhalev 2000; Berthiaume 1967)

**Sources**: [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Grillet 2001](https://doi.org/10.1007/978-1-4757-3389-1), *Commutative Semigroups*; [Kilp, Knauer & Mikhalev 2000](https://doi.org/10.1515/9783110812909), *Monoids, Acts and Categories*; [Berthiaume 1967](https://doi.org/10.4153/cmb-1967-026-1), *The Injective Envelope of S-Sets*


### Endomorphism Monoids and Power Congruences of Monoid Acts

`PaperLib.Algebra.MonoidAction.Endomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAction/Endomorphism.lean) · 32 public theorems · 6 definitions · 295 lines

This module develops the endomorphism monoid infrastructure and associated kernel and image-Rees congruences for scalar and monoid actions (`[SMul S A]` and `[Monoid S] [MulAction S A]`, specializing to right `S`-acts via `Sᵐᵒᵖ`):

- **Endomorphism monoids** (`MulActionEnd`): bundled `S`-equivariant self-maps `A →[S] A` with composition monoid structure, iteration formula `(f ^ n) a = f^[n] a`, conjugation isomorphism `MulActionEnd.congr : MulActionEnd S A ≃* MulActionEnd S B`, and the canonical monoid isomorphism `MulActionEnd.leftMulEquiv : S ≃* MulActionEnd Sᵐᵒᵖ S` identifying left multiplications with endomorphisms of the regular right act `S_S`.
- **Kernel and image-Rees congruences** (`MulActionEnd.kerCon`, `MulActionEnd.imReesCon`): ascending kernel congruence chains `(f ^ n).kerCon`, descending image subact and image-Rees congruence chains `(f ^ n).imReesCon`, injectivity/surjectivity characterizations, and the unconditional equivalence `(f ^ m).imReesCon = (f ^ n).imReesCon ↔ range (f ^ m) = range (f ^ n)` for `m ≤ n`.

**Main declarations**

- `MulActionEnd`, `MulActionEnd.instFunLike`, `MulActionEnd.instMulActionHomClass`, `MulActionEnd.instMonoid`, `MulActionEnd.pow_apply`, `MulActionEnd.congr`.
- `MulActionEnd.leftMulEnd`, `MulActionEnd.leftMulEquiv`, `MulActionEnd.leftMulEnd_pow`, `MulActionEnd.ker_leftMulEnd`.
- `MulActionEnd.kerCon`, `MulActionEnd.kerCon_eq_bot_iff`, `MulActionEnd.kerCon_pow_mono`.
- `MulActionEnd.imReesCon`, `MulActionEnd.range_eq_top_iff`, `MulActionEnd.range_pow_antitone`, `MulActionEnd.imReesCon_pow_antitone`, `MulActionEnd.range_pow_eq_of_imReesCon_le`, `MulActionEnd.imReesCon_pow_eq_iff_range_eq`.

**Literature-linked results**

- *theorem, close match* — Monoid isomorphism S ≃* End_{Sᵒᵖ}(S) and ascending/descending stabilization laws for endomorphism kernel and Rees congruences. (32 declarations; Kilp, Knauer & Mikhalev 2000; Knauer 1971)

**Sources**: [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Clifford & Preston 1967](https://doi.org/10.1090/surv/007.2), *The Algebraic Theory of Semigroups, Volume II*; [Kilp, Knauer & Mikhalev 2000](https://doi.org/10.1515/9783110812909), *Monoids, Acts and Categories*; [Knauer 1971](https://doi.org/10.1007/bf02572973), *Projectivity of acts and Morita equivalence of monoids*


### Equations over Monoid Acts, Consistency, Universal Quotients, and Retracts

`PaperLib.Algebra.MonoidAction.Equation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAction/Equation.lean) · 221 public theorems · 46 definitions · 1,484 lines

Flags: 1 formalization caveat

This module develops the equational theory of monoid actions over a general scalar monoid `S` (specializing directly to right `S`-acts via `Sᵐᵒᵖ` and `MulAction.RightEquation`): retracts of `S`-acts, formal equations over `A` in variables `X`, variable/scalar/constant supports, solutions and consistency, the universal congruences `ρ_Σ` (`rhoCon`) and `κ_Σ` (`kappaCon`) with quotients `C(Σ)` (`varQuot`) and `A(Σ)` (`adjQuot`), consistency TFAE and pushout realization `A ⊔_{B(Σ)} C(Σ) ≃[S] A(Σ)`, the retract and extension criteria for solvability in `A`, functoriality and variable-support restriction transfer, and separating witnesses over `ℕ`.

**Main declarations**

- `MulAction.IsRetractOf`, `MulAction.IsRetract`: retracts of scalar acts and basic closure API.
- `MulAction.Equation`, `MulAction.RightEquation`, `MulAction.Equation.equivTermPair`: equations over `A` in `X` and bijection with `((A ⊕ FreeAct S X) × (A ⊕ FreeAct S X)) \ (A × A)`.
- `MulAction.Equation.vars`, `MulAction.Equation.supportVars`, `MulAction.Equation.varCount`, `MulAction.Equation.IsConstantFree`, `MulAction.Equation.scalars`, `MulAction.Equation.supportScalars`, `MulAction.Equation.constants`, `MulAction.Equation.supportConstants`, `MulAction.Equation.mapConst`, `MulAction.Equation.mapVar`: supports, variable count, and covariant functoriality.
- `MulAction.Equation.HoldsIn`, `MulAction.Equation.evalHom`, `MulAction.Equation.IsSolutionIn`, `MulAction.Equation.IsSolution`, `MulAction.Equation.HasSolution`, `MulAction.Equation.IsConsistent`: satisfaction, solutions, retract transfer, and consistency.
- `MulAction.Equation.varRel`, `MulAction.Equation.constRel`, `MulAction.Equation.rhoCon`, `MulAction.Equation.varQuot`, `MulAction.Equation.kappaCon`, `MulAction.Equation.adjQuot`, `MulAction.Equation.constSubact`, `MulAction.Equation.tauHom`, `MulAction.Equation.nuHom`, `MulAction.Equation.varToAdjHom`, `MulAction.Equation.univSol`, `MulAction.Equation.adjQuotDesc`.
- `MulAction.Equation.thetaHom`, `MulAction.Equation.amalgamEquivAdjQuot`, `MulAction.Equation.isConsistent_tfae`, `MulAction.Equation.kappaCon_inr_iff`, `MulAction.Equation.hasSolution_iff_isRetractOf_nuHom`, `MulAction.Equation.hasSolution_tfae`, `MulAction.Equation.IsConsistent.mapConst`, `MulAction.Equation.restrictSupport`.
- `MulAction.Equation.consistent_and_not_hasSolution_nat_shift`, `MulAction.Equation.not_isConsistent_nat_double_shift`, `MulAction.Equation.hasSolution_nat_shift_one`, `MulAction.exists_nontrivial_isRetract_and_not_isRetract`: separating and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Consistency criteria, universal solution properties of adjunction quotients, and pushout realizations of consistent equation systems. (221 declarations; Gould 1987; Banaschewski 1974)

**Sources**: [Kilp, Knauer & Mikhalev 2000](https://doi.org/10.1515/9783110812909), *Monoids, Acts and Categories*; [Clifford & Preston 1967](https://doi.org/10.1090/surv/007.2), *The Algebraic Theory of Semigroups, Volume II*; [Gould 1987](https://doi.org/10.1093/qmath/38.2.189), *Model companions of S-systems*; [Banaschewski 1974](https://doi.org/10.4153/cmb-1974-003-2), *Equational Compactness of G-Sets*


### Free, Finitely Generated, Monogenic, and Finitely Presented Monoid Actions

`PaperLib.Algebra.MonoidAction.Free` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAction/Free.lean) · 138 public theorems · 29 definitions · 1,385 lines

This module develops the general theory of free monoid actions (`MulAction.FreeAct` and `MulAction.FreeRightAct`), explicit finite-chain generation and finite generation of action congruences (`SMulCon.smulConGen_rel_iff_exists_chain`, `SMulCon.FG`), closure and finite generation APIs for `SubMulAction`, finitely generated, monogenic, and finitely presented monoid acts (`MulAction.FG`, `MulAction.IsMonogenic`, `MulAction.FinitePresentation`), presentation independence of finite presentation (`MulAction.FinitePresentation.ker_fg`), and domain-authentic witnesses separating monogenic, free, finitely generated, and finitely presented acts.

**Main declarations**

- **Opposite regular action equivalence**: `MulOpposite.opMulActionEquiv`, `MulOpposite.opMulActionEquiv_def`, `MulOpposite.opMulActionEquiv_apply`, `MulOpposite.opMulActionEquiv_symm_apply`.
- **Congruence generation chains, finite generation, and equivalence transport**: `SMulCon.smulConGen_rel_iff_exists_chain`, `SMulCon.FG`, `SMulCon.fg_def`, `SMulCon.fg_iff_finset`, `SMulCon.fg_bot`, `SMulCon.fg_smulConGen_of_finite`, `SMulCon.FG.sup`, `SMulCon.fg_of_finite`, `SMulCon.congr`, `SMulCon.congr_smulConGen`, `SMulCon.quotientCongr`, `SMulCon.fg_congr_iff`.
- **`SubMulAction.closure` and `SubMulAction.FG` APIs**: `SubMulAction.mem_closure_iff`, `SubMulAction.closure_empty`, `SubMulAction.closure_coe`, `SubMulAction.mem_closure_singleton_iff`, `SubMulAction.closure_union`, `SubMulAction.closure_iUnion`, `SubMulAction.map_closure`, `SubMulAction.closure_univ`, `SubMulAction.fg_def`, `SubMulAction.fg_bot`, `SubMulAction.fg_singleton`, `SubMulAction.FG.sup`, `SubMulAction.FG.iSup`, `SubMulAction.FG.map`, `SubMulAction.fg_of_finite`, `SubMulAction.fg_iff_mulAction_fg`.
- **Free left and right monoid acts**: `MulAction.FreeAct`, `MulAction.FreeRightAct`, `MulAction.FreeRightAct.mk'`, `MulAction.FreeAct.equivProd`, `MulAction.FreeAct.of`, `MulAction.FreeAct.lift`, `MulAction.FreeAct.liftEquiv`, `MulAction.FreeAct.hom_ext`, `MulAction.FreeAct.mapVar`, `MulAction.FreeAct.congrVar`, `MulAction.FreeAct.unitEquiv`, `MulAction.FreeRightAct.unitEquiv`, `MulAction.FreeAct.sumEquiv`, `MulAction.FreeAct.sigmaEquiv`, `MulAction.FreeAct.exists_lift_of_surjective`.
- **Finitely generated, monogenic, and finitely presented acts**: `MulAction.FG`, `MulAction.IsMonogenic`, `MulAction.FinitePresentation`, `MulAction.fg_iff_exists_finite_generating_set`, `MulAction.fg_iff_exists_finite_surjective`, `MulAction.fg_iff_exists_finite_quotient`, `MulAction.fg_tfae`, `MulAction.orbitHom`, `MulAction.rightOrbitHom`, `MulAction.isMonogenic_tfae`, `MulAction.isMonogenic_right_tfae`, `MulAction.finitePresentation_iff_exists_finite_quotient`, `MulAction.finitePresentation_iff_exists_finite_surjective`, `MulAction.FG.of_surjective`, `MulAction.FG.of_equiv`, `MulAction.IsMonogenic.of_surjective`, `MulAction.IsMonogenic.of_equiv`, `MulAction.FinitePresentation.of_equiv`, `MulAction.IsMonogenic.nonempty`, `MulAction.IsMonogenic.fg`, `MulAction.FinitePresentation.fg`, `MulAction.FG.of_isEmpty`, `MulAction.FinitePresentation.of_isEmpty`, `MulAction.FG.of_finite`, `MulAction.FinitePresentation.of_finite`, `MulAction.FreeAct.fg`, `MulAction.FreeAct.finitePresentation`, `MulAction.FreeAct.fg_iff_finite`, `MulAction.FreeAct.finitePresentation_iff_finite`, `MulAction.FG.sum`, `MulAction.FG.sigma`, `MulAction.FinitePresentation.sum`, `MulAction.FinitePresentation.sigma`.
- **Presentation independence**: `MulAction.FinitePresentation.ker_fg`, `MulAction.finitePresentation_quotient_freeAct_iff`, `MulAction.finitePresentation_quotient_self_iff`, `MulAction.finitePresentation_rightQuotient_self_iff`.
- **Separating witnesses**: `MulAction.FreeAct.finitePresentation_and_not_isMonogenic_bool`, `MulAction.FreeRightAct.finitePresentation_and_not_isMonogenic_bool`, `MulAction.FreeAct.not_fg_nat`, `MulAction.isMonogenic_and_not_free_punit`, `MulAction.isMonogenic_and_not_free_multiplicative_nat`, `MulAction.exists_isMonogenic_not_finitePresentation`.

**Literature-linked results**

- *theorem, close match* — Explicit chain descriptions of generated congruences, universal properties of free acts, and characterizations of finitely generated and finitely presented acts. (138 declarations; Kilp, Knauer & Mikhalev 2000; Stenström 1971)

**Sources**: [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Clifford & Preston 1967](https://doi.org/10.1090/surv/007.2), *The Algebraic Theory of Semigroups, Volume II*; [Kilp, Knauer & Mikhalev 2000](https://doi.org/10.1515/9783110812909), *Monoids, Acts and Categories*; [Stenström 1971](https://doi.org/10.1002/mana.19710480124), *Flatness and localization over monoids*


### Projective, Quasi-Injective, and Quasi-Projective Monoid Acts

`PaperLib.Algebra.MonoidAction.Projectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAction/Projectivity.lean) · 20 public theorems · 6 definitions · 439 lines

This module develops projective, quasi-injective, and quasi-projective monoid acts (`[Monoid S] [MulAction S A]`, specializing directly to right `S`-acts via `Sᵐᵒᵖ`), complementing `MulAction.IsInjective` in `PaperLib.Algebra.MonoidAction.Purity`:

- **Projective `S`-acts** (`MulAction.IsProjective`): lifting across surjective `S`-morphisms, universe-polymorphic lifting (`MulAction.IsProjective.lift`), projectivity of free left and right acts (`MulAction.FreeAct.isProjective`, `MulAction.FreeRightAct.isProjective`), closure under retracts and equivariant bijections, and the retract-of-free characterization (`MulAction.isProjective_iff_retract_freeAct`).
- **Quasi-injective and quasi-projective `S`-acts** (`MulAction.IsQuasiInjective`, `MulAction.IsQuasiProjective`): universe-polymorphic extension and lifting theorems across arbitrary universes (`MulAction.IsQuasiInjective.extension`, `MulAction.IsQuasiProjective.lift`), subact-extension and quotient-lifting characterizations, implications from injectivity and projectivity, invariance under equivariant bijections, and separating witnesses.

**Main declarations**

- `MulAction.IsProjective`, `MulAction.isProjective_def`, `MulAction.FreeAct.isProjective`, `MulAction.FreeRightAct.isProjective`, `MulAction.IsProjective.isRetract_freeAct`, `MulAction.IsProjective.lift`, `MulAction.IsProjective.of_isRetract`, `MulAction.IsProjective.of_equiv`, `MulAction.isProjective_congr`, `MulAction.isProjective_iff_retract_freeAct`, `MulAction.isProjective_right_iff_retract_freeRightAct`.
- `MulAction.IsQuasiInjective`, `MulAction.isQuasiInjective_def`, `MulAction.IsQuasiInjective.extension`, `MulAction.isQuasiInjective_iff_subact_extension`, `MulAction.IsInjective.isQuasiInjective`, `MulAction.IsQuasiInjective.of_equiv`, `MulAction.isQuasiInjective_congr`.
- `MulAction.IsQuasiProjective`, `MulAction.isQuasiProjective_def`, `MulAction.IsQuasiProjective.lift`, `MulAction.isQuasiProjective_iff_quotient_lift`, `MulAction.IsProjective.isQuasiProjective`, `MulAction.IsQuasiProjective.of_equiv`, `MulAction.isQuasiProjective_congr`.
- `MulAction.exists_isQuasiProjective_not_isProjective`, `MulAction.exists_isQuasiInjective_not_isInjective`.

**Literature-linked results**

- *theorem, close match* — Retract characterizations of projective S-acts and structural properties of quasi-projective and quasi-injective acts. (20 declarations; Kilp, Knauer & Mikhalev 2000; Knauer 1971)

**Sources**: [Clifford & Preston 1967](https://doi.org/10.1090/surv/007.2), *The Algebraic Theory of Semigroups, Volume II*; [Grillet 2001](https://doi.org/10.1007/978-1-4757-3389-1), *Commutative Semigroups*; [Kilp, Knauer & Mikhalev 2000](https://doi.org/10.1515/9783110812909), *Monoids, Acts and Categories*; [Knauer 1971](https://doi.org/10.1007/bf02572973), *Projectivity of acts and Morita equivalence of monoids*


### Purity Hierarchy, Local Fixed Points, Injective Acts, and Gould's Diagram Criteria

`PaperLib.Algebra.MonoidAction.Purity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidAction/Purity.lean) · 93 public theorems · 14 definitions · 1,444 lines

This module develops the purity and injectivity hierarchy for monoid actions over a general scalar monoid `S` (specializing directly to right `S`-acts `[MulAction Sᵐᵒᵖ A]` via `Sᵐᵒᵖ`): `n`-absolutely pure acts (`MulAction.IsNAbsolutelyPure`), almost pure acts (`MulAction.IsAlmostPure`), absolutely pure acts (`MulAction.IsAbsolutelyPure`), local fixed points and local left zeros (`MulAction.HasLocalFixedPoints`, `MulAction.HasLocalLeftZeros`), injective monoid acts (`MulAction.IsInjective`) with Skornjakov's monogenic/ideal-congruence Baer criteria and the Skornjakov–Baer equational criterion, retract stability and relative finite-presentation characterizations, Gould's weak-injectivity diagram criteria (`MulAction.FinitePresentationLE` and the `n`-absolutely pure, almost pure, and absolutely pure diagram equivalences), and domain-authentic witnesses separating injectivity, absolute purity, almost purity, and local left zeros.

**Main declarations**

- **Purity hierarchy**: `MulAction.IsNAbsolutelyPure`, `MulAction.IsAlmostPure`, `MulAction.IsAbsolutelyPure`, `MulAction.isNAbsolutelyPure_iff_fin`, `MulAction.IsNAbsolutelyPure.hasSolution_of_varCount_le`, `MulAction.IsNAbsolutelyPure.hasSolution_of_natCard_le`, `MulAction.isNAbsolutelyPure_iff_forall_varCount_le`, `MulAction.isAlmostPure_iff_fin_one`, `MulAction.isAlmostPure_iff_punit`, `MulAction.IsAbsolutelyPure.hasSolution_of_finite`, `MulAction.isAbsolutelyPure_iff_forall_finite`.
- **Local fixed points & left zeros**: `MulAction.HasLocalFixedPoints`, `MulAction.HasLocalLeftZeros`, `MulAction.HasLocalFixedPoints.hasSolution_of_constantFree`, `MulAction.IsAlmostPure.hasLocalFixedPoints`, `MulAction.IsAlmostPure.hasLocalLeftZeros`, `MulAction.HasLocalFixedPoints.exists_fixed_of_fg`, `MulAction.HasLocalLeftZeros.exists_fixed_of_fg`, `MulAction.exists_fixed_of_rightZero`, `MulAction.exists_rightFixed_of_leftZero`.
- **Injective monoid acts & Skornjakov–Baer criteria**: `MulAction.IsInjective`, `MulAction.isInjective_iff_monogenic_extension`, `MulAction.isInjective_iff_baer`, `MulAction.IsInjective.extension`, `MulAction.IsInjective.isRetractOf`, `MulAction.IsInjective.hasSolution_of_isConsistent`, `MulAction.isInjective_iff_forall_isConsistent_hasSolution`, `MulAction.IsInjective.isAbsolutelyPure`, `MulAction.IsInjective.pi`.
- **Retract stability & relative finite presentation**: `MulAction.HasLocalFixedPoints.of_isRetract`, `MulAction.IsNAbsolutelyPure.of_isRetract`, `MulAction.IsAlmostPure.of_isRetract`, `MulAction.IsAbsolutelyPure.of_isRetract`, `MulAction.IsInjective.of_isRetract`, `MulAction.IsAbsolutelyPure.isRetractOf_relativeFP`, `MulAction.isAbsolutelyPure_iff_retract_relativeFP`, `MulAction.isAbsolutelyPure_iff_retract_relativeFP_finite`.
- **Gould's weak-injectivity diagram criteria**: `MulAction.FinitePresentationLE`, `MulAction.finitePresentationLE_zero_iff`, `MulAction.finitePresentationLE_one_iff`, `MulAction.IsNAbsolutelyPure.exists_extension_of_fg`, `MulAction.isNAbsolutelyPure_iff_subact_extension`, `MulAction.isNAbsolutelyPure_iff_injective_extension`, `MulAction.IsAlmostPure.exists_extension_of_isMonogenic`, `MulAction.isAlmostPure_iff_subact_extension_monogenic`, `MulAction.isAlmostPure_iff_injective_extension_monogenic`, `MulAction.IsAbsolutelyPure.exists_extension_of_fg`, `MulAction.isAbsolutelyPure_iff_subact_extension`, `MulAction.isAbsolutelyPure_iff_injective_extension`.
- **Separating witnesses**: `MulAction.exists_isAbsolutelyPure_and_infinite_consistent_no_solution`, `MulAction.exists_nontrivial_isInjective`, `MulAction.hasLocalFixedPoints_and_not_isAlmostPure_nat_sum_punit`, `MulAction.hasLocalLeftZeros_and_not_isAlmostPure_right_nat_sum_punit`, `MulAction.not_hasLocalFixedPoints_nat`.

**Literature-linked results**

- *theorem, close match* — Purity hierarchy implications, product and retract permanence of injective acts, and Gould's equational/diagram criteria for absolute purity. (93 declarations; Gould 1987; Berthiaume 1967; Bulman-Fleming & McDowell 1983)

**Sources**: [Kilp, Knauer & Mikhalev 2000](https://doi.org/10.1515/9783110812909), *Monoids, Acts and Categories*; [Clifford & Preston 1967](https://doi.org/10.1090/surv/007.2), *The Algebraic Theory of Semigroups, Volume II*; [Gould 1987](https://doi.org/10.1093/qmath/38.2.189), *Model companions of S-systems*; [Berthiaume 1967](https://doi.org/10.4153/cmb-1967-026-1), *The Injective Envelope of S-Sets*; [Bulman-Fleming & McDowell 1983](https://doi.org/10.2140/pjm.1983.107.319), *Absolutely flat semigroups*


