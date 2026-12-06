# Hodge Structure

Area `PaperLib.LinearAlgebra.HodgeStructure` of DeepMind's PaperLib: 6 modules, 466 public theorems, 86 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DeligneTorus` | 78 | Deligne's Torus Representation on Pure Hodge Structures |
| `Lefschetz` | 104 | Hard Lefschetz Operators, Primitive Decompositions, and Primitive Sub-Hodge Structures |
| `Level` | 92 | Associated Hodge Filtration Gradeds, Hodge Support, and Hodge Level |
| `LimitingHodge` | 51 | Scalar Extension of Monodromy Weight Filtrations and Limiting Mixed Hodge Structures |
| `MonodromyWeight` | 50 | Deligne's Monodromy Weight Filtration for Nilpotent Module Endomorphisms |
| `TypedMorphism` | 91 | Morphisms of Bidegree $(r, r)$ and $(p, p)$-Hodge Classes |

### Deligne's Torus Representation on Pure Hodge Structures

`PaperLib.LinearAlgebra.HodgeStructure.DeligneTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/HodgeStructure/DeligneTorus.lean) · 78 public theorems · 13 definitions · 946 lines

This module develops the linear-algebraic representation theory of **Deligne's torus** $\mathbb{S}(\mathbb{R}) = \mathbb{C}^\times$ on pure Hodge structures (`TauCeti.Hodge.HodgeStructureOn` and `TauCeti.Hodge.HodgeStructure`), establishing Deligne's equivalence between pure Hodge structures of weight $n$ and conjugation-equivariant group representations of $\mathbb{C}^\times$ concentrated in total weight $n$ and bounded below:

1. `HodgeStructureOn.deligneTorusEnd` acts on `hs.piece p` by $z^p \bar{z}^{n-p}$, bundles into `HodgeStructureOn.deligneTorusRep : ℂˣ →* (W ≃ₗ[ℂ] W)`, commutes with `ω`, and descends to `HodgeStructureOn.realDeligneTorusRep` on `realPoints ω.toEquiv.toLinearMap`.
2. Real units $r \in \mathbb{R}^\times$ act globally by $r^n$, `deligneUnitI` ($i$) evaluates to `hs.weilOperator` and `hs.weilOperatorEquiv`, and `deligneTorusRep` intertwines Hodge morphisms, `comap`, `tate m`, and `hs.tateTwist m`.
3. For polarized pure Hodge structures, `hs.deligneTorusRep z` scales `P.Q` and `P.hodgeForm` by $(\mathrm{normSq}\,z)^n$, acting orthogonally on `P.Q` and unitarily on `P.hodgeForm` along $\mathrm{normSq}\,z = 1$ (equivalently $\|z\| = 1$).
4. For any $\rho : \mathbb{C}^\times \to \mathrm{Aut}_{\mathbb{C}}(W)$ without finite-dimensionality assumptions, `deligneWeightSpace ρ p q` is unconditionally independent over $\mathbb{Z} \times \mathbb{Z}$, and `deligneTorusEquiv` identifies `HodgeStructureOn W ω n` with representations satisfying `IsDeligneTorusHodgeRep ω n ρ`.
5. Explicit positive and negative `[Nontrivial]` witnesses for `IsDeligneTorusHodgeRep` on $\mathbb{C} \times \mathbb{C}$.

**Main declarations**

- `TauCeti.Hodge.HodgeStructureOn.deligneTorusEnd`, `TauCeti.Hodge.HodgeStructureOn.deligneTorusRep`, `TauCeti.Hodge.HodgeStructureOn.conj_deligneTorusRep`, `TauCeti.Hodge.HodgeStructureOn.realDeligneTorusRep`, `TauCeti.Hodge.HodgeStructureOn.realPointsEquiv_baseChange_realDeligneTorusRep_apply`.
- `TauCeti.Hodge.deligneUnitI`, `TauCeti.Hodge.HodgeStructureOn.deligneTorusRep_ofReal_apply`, `TauCeti.Hodge.HodgeStructureOn.deligneTorusEnd_deligneUnitI`, `TauCeti.Hodge.HodgeStructureOn.deligneTorusRep_deligneUnitI`, `TauCeti.Hodge.HodgeStructureOn.IsMorphism.commutes_deligneTorusRep`, `TauCeti.Hodge.HodgeStructure.Hom.commutes_deligneTorusRep`, `TauCeti.Hodge.tate_deligneTorusRep_apply`, `TauCeti.Hodge.HodgeStructureOn.tateTwist_deligneTorusRep_apply`.
- `TauCeti.Hodge.IsPolarization.bilinForm_deligneTorusRep`, `TauCeti.Hodge.Polarization.Q_deligneTorusRep`, `TauCeti.Hodge.Polarization.hodgeForm_deligneTorusRep`, `TauCeti.Hodge.Polarization.isOrthogonal_deligneTorusRep_of_normSq_eq_one`, `TauCeti.Hodge.Polarization.hodgeForm_deligneTorusRep_of_normSq_eq_one`.
- `TauCeti.Hodge.deligneWeightSpace`, `TauCeti.Hodge.iSupIndep_deligneWeightSpace`, `TauCeti.Hodge.map_conj_deligneWeightSpace`, `TauCeti.Hodge.IsDeligneTorusHodgeRep`, `TauCeti.Hodge.HodgeStructureOn.deligneWeightSpace_deligneTorusRep`, `TauCeti.Hodge.HodgeStructureOn.ofDeligneTorusRep`, `TauCeti.Hodge.deligneTorusEquiv`.
- `TauCeti.Hodge.exists_isDeligneTorusHodgeRep_complexProd`, `TauCeti.Hodge.exists_not_isDeligneTorusHodgeRep_complexProd`.

**Sources**: [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*; [Deligne 1972](https://doi.org/10.1007/bf01404126), *La conjecture de Weil pour les surfaces K3*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*


### Hard Lefschetz Operators, Primitive Decompositions, and Primitive Sub-Hodge Structures

`PaperLib.LinearAlgebra.HodgeStructure.Lefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/HodgeStructure/Lefschetz.lean) · 104 public theorems · 21 definitions · 1,069 lines

Flags: 1 formalization caveat

Algebraic and Hodge-theoretic Hard Lefschetz theory (`lefschetzStepMap`, `lefschetzIterMap`, `lefschetzReflMap`, `IsHardLefschetz`, `primitiveSubmodule`, `primitivePieceSubmodule`, `lefschetzSummand`): two-term step splitting and `lefschetzSummandEquiv` without boundedness or finite-dimensionality; unconditional `iSupIndep`, bounded-below `DirectSum.IsInternal` and `lefschetzPrimitiveDecompEquiv`, and bilateral shift sharpness on `⨁ _ : ℤ, ℤ`; bidegree-`(k, k)` Hodge iterates, Hodge-number symmetry/monotonicity, primitive/summand sub-Hodge structures, and `ℂ × ℂ × ℂ` models of $H^*(\mathbb{CP}^2)$.

**Main declarations**

- `LinearMap.lefschetzStepMap`, `LinearMap.lefschetzIterMap`, `LinearMap.lefschetzReflMap`, `LinearMap.IsHardLefschetz`, `LinearMap.IsHardLefschetz.hardLefschetzEquiv`, `LinearMap.primitiveSubmodule`, `LinearMap.primitivePieceSubmodule`, `LinearMap.lefschetzSummand`, `LinearMap.IsHardLefschetz.isCompl_primitivePieceSubmodule`, `LinearMap.IsHardLefschetz.lefschetzSummandEquiv`, `LinearMap.IsHardLefschetz.iSupIndep_lefschetzSummand`, `LinearMap.IsHardLefschetz.isInternal_lefschetzSummand`, `LinearMap.IsHardLefschetz.lefschetzPrimitiveDecompEquiv`, `LinearMap.bilateralShiftPiece`, `LinearMap.bilateralStepTwoShift`.
- `TauCeti.Hodge.HodgeStructureOn.isTypedMorphism_lefschetzIterMap`, `TauCeti.Hodge.HodgeStructureOn.hardLefschetzPieceEquiv`, `TauCeti.Hodge.HodgeStructureOn.hardLefschetz_hodgeNumber_eq`, `TauCeti.Hodge.HodgeStructureOn.hardLefschetz_hodgeNumber_mono`, `TauCeti.Hodge.HodgeStructureOn.isSubstructure_primitivePieceSubmodule`, `TauCeti.Hodge.HodgeStructureOn.primitiveHodgeStructure`, `TauCeti.Hodge.HodgeStructureOn.isSubstructure_lefschetzSummand`, `TauCeti.Hodge.HodgeStructureOn.lefschetzSummand_submoduleOf_inf_piece`, `TauCeti.Hodge.HodgeStructureOn.piece_eq_iSup_inf_lefschetzSummand`, `TauCeti.Hodge.cp2Conj`, `TauCeti.Hodge.cp2Piece`, `TauCeti.Hodge.cp2Hodge`, `TauCeti.Hodge.cp2LefschetzOp`.

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Associated Hodge Filtration Gradeds, Hodge Support, and Hodge Level

`PaperLib.LinearAlgebra.HodgeStructure.Level` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/HodgeStructure/Level.lean) · 92 public theorems · 12 definitions · 926 lines

Flags: 2 formalization caveats

This module develops associated Hodge filtration gradeds, finite Hodge support, Deligne's Hodge level, and low-level rigidity for pure Hodge structures (`TauCeti.Hodge.HodgeStructureOn` and `TauCeti.Hodge.HodgeStructure`).

**Main declarations**

- `TauCeti.Hodge.HodgeStructureOn.pieceGradedEquiv`, `TauCeti.Hodge.HodgeStructureOn.hodgeSupport`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel`, `TauCeti.Hodge.HodgeType.support`, `TauCeti.Hodge.HodgeType.level`, `TauCeti.Hodge.HodgeStructureOn.hodgeType_level`.
- `TauCeti.Hodge.HodgeStructureOn.IsMorphism.pieceMap`, `TauCeti.Hodge.HodgeStructureOn.IsMorphism.gradedMap`, `TauCeti.Hodge.HodgeStructureOn.IsMorphism.gradedMap_comp_pieceGradedEquiv`, `TauCeti.Hodge.HodgeStructureOn.finrank_F_quotient_eq_hodgeNumber`, `TauCeti.Hodge.HodgeStructureOn.finrank_F_eq_finrank_F_succ_add_hodgeNumber`, `TauCeti.Hodge.HodgeStructureOn.finrank_F_eq_sum_hodgeSupport`.
- `TauCeti.Hodge.HodgeStructureOn.even_hodgeLevel_iff`, `TauCeti.Hodge.HodgeStructureOn.odd_hodgeLevel_iff`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_comap`, `TauCeti.Hodge.hodgeLevel_tate`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_tateTwist`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_prod`, `TauCeti.Hodge.HodgeStructureOn.IsSubstructure.hodgeLevel_eq_max`, `TauCeti.Hodge.HodgeStructureOn.IsMorphism.hodgeLevel_le_of_injective`, `TauCeti.Hodge.HodgeStructureOn.IsMorphism.hodgeLevel_le_of_surjective`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_dual`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_tensorProduct_le`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_tensorProduct`.
- `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_eq_zero_iff_exists_piece_eq_top`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_eq_zero_iff_exists_F_eq_ite`, `TauCeti.Hodge.HodgeStructureOn.weilOperator_eq_id_of_hodgeLevel_eq_zero`, `TauCeti.Hodge.swapConj`, `TauCeti.Hodge.swapBidegree`, `TauCeti.Hodge.levelFourTrivialWeil`, `TauCeti.Hodge.levelOneWitness`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_le_one_iff_of_odd`, `TauCeti.Hodge.HodgeStructureOn.hodgeLevel_le_one_iff_isEffective_tateTwist`.

**Sources**: [Deligne 1972](https://doi.org/10.1007/bf01404126), *La conjecture de Weil pour les surfaces K3*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*


### Scalar Extension of Monodromy Weight Filtrations and Limiting Mixed Hodge Structures

`PaperLib.LinearAlgebra.HodgeStructure.LimitingHodge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/HodgeStructure/LimitingHodge.lean) · 51 public theorems · 11 definitions · 771 lines

This module bridges Deligne's ring-general monodromy weight filtration (`PaperLib.LinearAlgebra.HodgeStructure.MonodromyWeight`) with mixed Hodge structures and typed pure Hodge morphisms (`PaperLib.LinearAlgebra.HodgeStructure.TypedMorphism`):

1. **Rational-to-complex scalar extension**: complexifying a nilpotent rational endomorphism `Nℚ : Vℚ →ₗ[ℚ] Vℚ` along abstract `IsBaseChange` models produces a nilpotent complex endomorphism `Nℂ`, and complexifying `LinearMap.monodromyWeightFiltration Nℚ hNℚ w` via `TauCeti.Hodge.rationalToComplexSubmodule` yields `LinearMap.monodromyWeightFiltration Nℂ hNℂ w`.
2. **Griffiths horizontality and limiting mixed Hodge structures**: when `mhs` has weight filtration `monodromyWeightFiltration Nℚ hNℚ w` and `Nℂ` shifts `mhs.F p` into `mhs.F (p - 1)`, the single-step graded maps have bidegree `(-1, -1)`, the `r`-th iterate reflection maps induce bidegree-`(-r, -r)` Hodge equivalences and limiting Hodge-number symmetry, and the monodromy-primitive kernels carry canonical sub-Hodge structures.
3. **Rank-`2` Tate degeneration and non-admissible witness**: explicit mixed Hodge structure $\mathbb{Z}(0) \oplus \mathbb{Z}(-1)$ on $\mathbb{Z}^2$ / $\mathbb{Q}^2$ / $\mathbb{C}^2$ with $N(x, y) = (y, 0)$ at center $w = 1$, alongside the negative witness $M(N_{\mathbb{Q}}, 0)$ failing admissibility at center $w = 1$.

**Main declarations**

- `TauCeti.Hodge.rationalMapToComplex_pow`, `TauCeti.Hodge.isNilpotent_rationalMapToComplex`, `TauCeti.Hodge.gradedComplexEquiv_baseChange_monodromyGradedMap`, `TauCeti.Hodge.isMonodromyWeightFiltration_rationalToComplexSubmodule`, `TauCeti.Hodge.rationalToComplexSubmodule_monodromyWeightFiltration`.
- `TauCeti.Hodge.MixedHodgeStructure.isTypedMorphism_baseChange_filtrationGradedStepMap`, `TauCeti.Hodge.MixedHodgeStructure.isTypedMorphism_baseChange_monodromyGradedMap`, `TauCeti.Hodge.MixedHodgeStructure.isTypedMorphism_baseChange_monodromyPrimitiveMap`, `TauCeti.Hodge.MixedHodgeStructure.isSubstructure_ker_baseChange_monodromyPrimitiveMap`, `TauCeti.Hodge.MixedHodgeStructure.monodromyGradedComplexEquiv`, `TauCeti.Hodge.MixedHodgeStructure.monodromyPieceLinearEquiv`, `TauCeti.Hodge.MixedHodgeStructure.gradedHodgeStructure_hodgeNumber_eq`.
- `TauCeti.Hodge.tateDegenerationNℚ`, `TauCeti.Hodge.tateDegenerationMHS`, `TauCeti.Hodge.not_isMonodromyWeightFiltration_tateDegeneration_zero_at_one`, `TauCeti.Hodge.exists_not_isMonodromyWeightFiltration_ratProd`.

**Sources**: [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of Hodge structure: the singularities of the period mapping*; [Deligne 1980](https://doi.org/10.1007/bf02684780), *La conjecture de Weil : II*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*


### Deligne's Monodromy Weight Filtration for Nilpotent Module Endomorphisms

`PaperLib.LinearAlgebra.HodgeStructure.MonodromyWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/HodgeStructure/MonodromyWeight.lean) · 50 public theorems · 15 definitions · 930 lines

This module develops Deligne's monodromy weight filtration for nilpotent endomorphisms of left modules over an arbitrary associative unital ring `R` (without commutativity, characteristic, or finite-dimensionality assumptions):

1. **Weight-graded shift maps and monodromy weight filtrations**: `LinearMap.filtrationGraded`, `LinearMap.filtrationGradedStepMap`, `LinearMap.monodromyGradedMap`, `LinearMap.monodromyPrimitiveMap`, and `LinearMap.IsMonodromyWeightFiltration`.
2. **Deligne's existence and uniqueness theorem**: `IsMonodromyWeightFiltration.isNilpotent`, `LinearMap.existsUnique_isMonodromyWeightFiltration` (proved inductively via the subquotient `ker (N ^ (m + 1)) ⧸ range (N ^ (m + 1))`), `LinearMap.monodromyWeightFiltration`, boundary identities for `N ^ d = 0`, and closed forms for `N = 0` and `N ^ 2 = 0`.
3. **Intertwining, direct sums, and commutant stability**: transport along intertwining `R`-linear equivalences, compatibility with `prodMap`, stability under every commuting endomorphism `Commute T N` via shear equivalences on `V × V`, and `[Nontrivial]` witnesses on `ℤ × ℤ`.

**Main declarations**

- `LinearMap.filtrationGraded`, `LinearMap.filtrationGradedStepMap`, `LinearMap.monodromyGradedMap`, `LinearMap.monodromyPrimitiveMap`, `LinearMap.IsMonodromyWeightFiltration`, `LinearMap.IsMonodromyWeightFiltration.monodromyGradedEquiv`, `LinearMap.existsUnique_isMonodromyWeightFiltration`, `LinearMap.monodromyWeightFiltration`, `LinearMap.monodromyWeightFiltration_of_sq_eq_zero`, `LinearMap.monodromyWeightOrderHom`, `LinearMap.ker_le_monodromyWeightFiltration`, `LinearMap.ker_le_monodromyWeightFiltration_self`, `LinearMap.monodromyWeightFiltration_map_equiv`, `LinearMap.monodromyWeightFiltration_prodMap`, `LinearMap.monodromyWeightFiltration_map_le_of_commute`, `LinearMap.exists_isMonodromyWeightFiltration_intProd`.

**Sources**: [Deligne 1980](https://doi.org/10.1007/bf02684780), *La conjecture de Weil : II*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of Hodge structure: the singularities of the period mapping*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*


### Morphisms of Bidegree $(r, r)$ and $(p, p)$-Hodge Classes

`PaperLib.LinearAlgebra.HodgeStructure.TypedMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/HodgeStructure/TypedMorphism.lean) · 91 public theorems · 14 definitions · 977 lines

This module develops cast-free bidegree-$(r, r)$ morphisms between pure Hodge structures of arbitrary weights and real, integral, and rational $(p, p)$-Hodge classes:

1. **Cast-free bidegree-$(r, r)$ morphisms**: `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism`, algebraic/categorical closure, `IsMorphism`/`tateTwist` bridges, and `HodgeStructure.TypedHom`.
2. **Internal-Hom, projections, and Weil intertwining**: `conjF` and `piece` shifts, projection and Weil intertwining, and `HodgeStructureOn.internalHom` characterizations.
3. **Strictness, subobjects, and typed equivalences**: kernel/image substructures, strictness for `F`/`conjF`/`piece`, typed invertibility, `pieceLinearEquiv`, and `hodgeNumber_eq`.
4. **$(p, p)$-Hodge classes**: `realHodgeClasses`, `integralHodgeClasses`, and `rationalHodgeClasses`, the single-step $F^p$ criterion in weight $2p$, $\mathbb{Z}(0)$ and $\mathbb{Z}(-p)$ representability, polarization positivity, pushforwards, and Tate witnesses.

**Main declarations**

- `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism`, `TauCeti.Hodge.HodgeStructure.TypedHom`, `TauCeti.Hodge.HodgeStructureOn.isTypedMorphism_zero_iff`, `TauCeti.Hodge.HodgeStructureOn.isTypedMorphism_tateTwist_id`.
- `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.map_proj`, `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.commutes_weilOperator`, `TauCeti.Hodge.HodgeStructureOn.isTypedMorphism_iff_mem_internalHom_piece`, `TauCeti.Hodge.HodgeStructureOn.isTypedMorphism_iff_mem_internalHom_F`.
- `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.isSubstructure_ker`, `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.isSubstructure_range`, `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.range_inf_F`, `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.range_inf_conjF`, `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.range_inf_piece`, `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.symm`, `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.pieceLinearEquiv`, `TauCeti.Hodge.HodgeStructureOn.IsTypedMorphism.hodgeNumber_eq`.
- `TauCeti.Hodge.HodgeStructureOn.realHodgeClasses`, `TauCeti.Hodge.integralHodgeClasses`, `TauCeti.Hodge.rationalHodgeClasses`, `TauCeti.Hodge.typedHomTateZeroEquivIntegralHodgeClasses`, `TauCeti.Hodge.homTateNegEquivIntegralHodgeClasses`, `TauCeti.Hodge.Polarization.Qint_nonneg_of_mem_integralHodgeClasses`, `TauCeti.Hodge.Polarization.Qint_pos_of_mem_integralHodgeClasses`.

**Sources**: [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*


