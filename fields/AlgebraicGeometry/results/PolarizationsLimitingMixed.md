# Polarizations Limiting Mixed

Area `PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed` of DeepMind's PaperLib: 12 modules, 608 public theorems, 115 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 21 | Mixed Tate Twists, Graded Monodromy Morphisms, and Polarized Limiting MHS |
| `GradedWeilForm` | 41 | Monodromy-Twisted Graded Weil Forms and Opposite Graded Pairings |
| `LimitingMixed` | 60 | Pure Specialization, Twisted Lefschetz Polarizations, and Graded Semisimplicity |
| `LimitingSignature` | 40 | Steenbrink's Limiting Mixed Hodge Signature Formulas |
| `NodalCurve` | 51 | Degenerating Weight-One Nodal Elliptic Curve Witness |
| `OppositeFiltration` | 72 | Opposite Filtrations, Filtration Convolutions, and Unipotent Period Orbits |
| `Polarization` | 69 | Rational Polarizations of Pure Hodge Structures |
| `Primitive` | 46 | Primitive Subspaces, Lefschetz Decompositions, and Graded Weil Nondegeneracy |
| `RealSplittingIsometry` | 48 | Cattani–Kaplan–Schmid Real Splittings and All-Weight Polarized Isometry |
| `RealSplittingSl2` | 35 | Real `𝔰𝔩₂`-Triples, Parity Involutions, and the Nodal Curve Witness |
| `SteenbrinkSignature` | 70 | Realification, Isotropic Signature Reduction, and the Pure Hodge Index Theorem |
| `WeightFiltration` | 55 | Monodromy Weight Filtration of a Nilpotent Endomorphism |

### Mixed Tate Twists, Graded Monodromy Morphisms, and Polarized Limiting MHS

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/Defs.lean) · 21 public theorems · 8 definitions · 582 lines

This module develops Tate twists `mhs.tateTwist m` of mixed Hodge structures, the shift law `(mhs.tateTwist m).deligneSplitting p q = mhs.deligneSplitting (p + m) (q + m)` on Deligne's bigrading, twisted mixed Hodge morphisms `N : V → V(-1)` satisfying `N_ℂ(I^{p,q}) ⊆ I^{p - 1, q - 1}`, the induced pure weight-`k` Hodge morphisms `Gr^W_k(N ^ r) : Gr^W_k V → (Gr^W_{k - 2r} V)(-r)`, the primitive and Lefschetz rational Hodge substructures `P_{w + r}(N, W)` and `N ^ j (P_{w + r + 2j}(N, W))`, and the core predicate and bundled structure (`IsPolarizedLimitingMHS`, `PolarizedLimitingMHS`) of a polarized limiting mixed Hodge structure of weight `w`.

**Main declarations**

- `TauCeti.Hodge.monodromyWeightFiltration_zero_rat`, `TauCeti.Hodge.rationalToComplexSubmodule_endMonodromyWeightFiltration`: `ℚ → ℂ` scalar-extension compatibility with `Module.End.monodromyWeightFiltration`.
- `TauCeti.Hodge.HodgeStructureOn.tateTwistOfEq`, `TauCeti.Hodge.IsRatPolarization.tateTwistOfEq`: weight-adjusted pure Tate twists avoiding propositional weight casts.
- `TauCeti.Hodge.IsHodgeBigrading.tateTwist`, `TauCeti.Hodge.MixedHodgeStructure.tateTwist`, `TauCeti.Hodge.MixedHodgeStructure.deligneSplitting_tateTwist`: `m`-th Tate twist of a mixed Hodge structure and Deligne bigrading shift.
- `TauCeti.Hodge.MixedHodgeStructure.twistedPowHom`, `TauCeti.Hodge.MixedHodgeStructure.twistedEndHom`, `TauCeti.Hodge.MixedHodgeStructure.map_deligneSplitting_twistedEnd_le`: `N ^ r : V → V(-r)` as a morphism of mixed Hodge structures shifting `I^{p,q}` to `I^{p - r, q - r}`.
- `TauCeti.Hodge.MixedHodgeStructure.isMorphism_weightFiltrationGradedMap`, `TauCeti.Hodge.MixedHodgeStructure.primitiveRationalSubstructure`, `TauCeti.Hodge.MixedHodgeStructure.lefschetzRationalSubstructure`: pure graded shift morphisms and primitive / Lefschetz rational Hodge substructures.
- `TauCeti.Hodge.IsPolarizedLimitingMHS`, `TauCeti.Hodge.PolarizedLimitingMHS`: polarized limiting mixed Hodge structures of weight `w`.

**Literature-linked results**

- *theorem, exact match* — Q-to-C scalar extension of monodromy weight filtrations, Deligne bigrading shift I^(p+m, q+m) under Tate twists, I^(p,q) -> I^(p-r, q-r) shift under N^r, and pure graded Hodge morphisms. (21 declarations; Schmid 1973; Cattani, Kaplan & Schmid 1986; Peters & Steenbrink 2008)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*


### Monodromy-Twisted Graded Weil Forms and Opposite Graded Pairings

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.GradedWeilForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/GradedWeilForm.lean) · 41 public theorems · 9 definitions · 611 lines

This module develops orthogonal direct sums of bilinear forms along internal submodule decompositions (`LinearMap.BilinForm.ofIsInternal`), infinitesimal isometries (`Q (N x) y + Q x (N y) = 0`), weight-orthogonal bilinear forms (`Q(W_k, W_l) = 0` for `k + l < 2w`), opposite graded pairings `Gr^W_k × Gr^W_{2w - k} → R`, and monodromy-twisted graded Weil forms `Q_r([x], [y]) = Q(x, N^r y)` on `Gr^W_{w + r}`, proving their `(-1)^{w + r}` symmetry, `(-1)^j` Lefschetz power-shift identity, orthogonality of distinct Lefschetz primitive powers, and nondegeneracy on `M_•(N, w)` over fields.

**Main declarations**

- `LinearMap.BilinForm.ofIsInternal`: orthogonal direct sum of bilinear forms along an internal direct-sum decomposition of submodules.
- `LinearMap.BilinForm.IsInfinitesimalIsometry`, `LinearMap.BilinForm.IsWeightOrthogonal`: infinitesimal isometry and central-weight orthogonality predicates.
- `LinearMap.BilinForm.gradedOppositePairing`, `LinearMap.BilinForm.gradedShiftPowMap`, `LinearMap.BilinForm.gradedWeilForm`: opposite graded pairing `Gr^W_k × Gr^W_{2w - k} → R` and monodromy-twisted graded Weil form `Q_r` on `Gr^W_{w + r}`.
- `LinearMap.BilinForm.gradedWeilForm_symm_weight`, `LinearMap.BilinForm.gradedWeilForm_pow_shift`, `LinearMap.BilinForm.gradedWeilForm_gradedShiftPowMap_eq_zero_of_ne`: weight symmetry, power shift, and Lefschetz orthogonality.
- `LinearMap.BilinForm.nondegenerate_gradedWeilForm`, `LinearMap.BilinForm.separatingLeft_gradedOppositePairing_monodromy`, `LinearMap.BilinForm.separatingRight_gradedOppositePairing_monodromy`, `LinearMap.BilinForm.nondegenerate_gradedWeilForm_monodromy`: nondegeneracy on `Gr^W_{w + r}` and opposite graded pieces of `M_•(N, w)` over fields.

**Literature-linked results**

- *theorem, exact match* — (-1)^(w+r) symmetry, (-1)^j Lefschetz power-shift identity, orthogonality of distinct Lefschetz primitive powers, and nondegeneracy of gradedWeilForm on M_•(N, w). (41 declarations; Schmid 1973; Cattani & Kaplan 1982; Cattani, Kaplan & Schmid 1986)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*; [Cattani & Kaplan 1982](https://doi.org/10.1007/bf01393374), *Polarized mixed Hodge structures and the local monodromy of a variation of Hodge structure*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*


### Pure Specialization, Twisted Lefschetz Polarizations, and Graded Semisimplicity

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.LimitingMixed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/LimitingMixed.lean) · 60 public theorems · 17 definitions · 1,035 lines

Pure specialization (`N = 0`) and twisted Lefschetz graded polarization / semisimplicity for polarized limiting mixed Hodge structures (`IsPolarizedLimitingMHS`, `PolarizedLimitingMHS`).

**Main declarations**

- `TauCeti.Hodge.HodgeStructureOn.IsMorphism.symm`, `TauCeti.Hodge.isMorphism_rationalMapToComplex_symm`, `TauCeti.Hodge.weightGradedRatEquivOfEqBotOfEqTop`
- `TauCeti.Hodge.IsPolarizedLimitingMHS.WQ_eq_concentratedWeightFiltration`, `TauCeti.Hodge.IsPolarizedLimitingMHS.toPureHodgeStructure`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isRatPolarization_of_zero`, `TauCeti.Hodge.IsRatPolarization.isPolarizedLimitingMHS_ofPure`, `TauCeti.Hodge.PolarizedLimitingMHS.ofRatPolarization`, `TauCeti.Hodge.isPolarizedLimitingMHS_ofPure_zero_iff`
- `TauCeti.Hodge.IsPolarizedLimitingMHS.primitiveLefschetzEquiv`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isMorphism_primitiveLefschetzEquiv`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isMorphism_primitiveLefschetzEquiv_symm`, `TauCeti.Hodge.IsPolarizedLimitingMHS.lefschetzForm_comp_primitiveLefschetzEquiv`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isRatPolarization_lefschetzRationalSubstructure`
- `TauCeti.Hodge.IsPolarizedLimitingMHS.lefschetzAlternatingForm`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isGradedRatPolarization_lefschetzAlternatingForm`, `TauCeti.Hodge.IsPolarizedLimitingMHS.lefschetzGradedEquiv`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isMorphism_lefschetzGradedEquiv`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isMorphism_lefschetzGradedEquiv_symm`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isGradedRatPolarization_sub_nat`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isGradedRatPolarizable`, `TauCeti.Hodge.IsPolarizedLimitingMHS.exists_finset_isAtom_sup_eq_top_gradedHodgeStructure`

**Literature-linked results**

- *theorem, exact match* — Equivalence of N = 0 polarized limiting MHS with pure rational polarizations, Hodge-isomorphism Lefschetz decomposition of Gr^W, graded polarizability in all weights, and atomic semisimplicity. (60 declarations; Schmid 1973; Cattani, Kaplan & Schmid 1986; Peters & Steenbrink 2008)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2003](https://doi.org/10.1017/cbo9780511615177), *Hodge Theory and Complex Algebraic Geometry II*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*


### Steenbrink's Limiting Mixed Hodge Signature Formulas

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.LimitingSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/LimitingSignature.lean) · 40 public theorems · 5 definitions · 1,453 lines

This module defines the monodromy-twisted real bilinear form `monodromyTwistedRealForm` (`(x, y) ↦ Q_ℝ(x, N_ℝ y)`) and the primitive graded Kähler signature sum `IsPolarizedLimitingMHS.primitiveKaehlerSignature`, establishes parity symmetry and alternating vanishing of `untwistedRealForm` and `monodromyTwistedRealForm` on polarized limiting mixed Hodge structures (`TauCeti.Hodge.IsPolarizedLimitingMHS` and `TauCeti.Hodge.PolarizedLimitingMHS`), proves Steenbrink's limiting mixed Hodge signature formulas in both even and odd central weights, and evaluates them on the degenerating weight-one nodal elliptic curve witness `nodalCurvePolarizedLimitingMHS`.

**Main declarations**

- `TauCeti.Hodge.monodromyTwistedRealForm`, `TauCeti.Hodge.isSymm_monodromyTwistedRealForm_of_odd`, `TauCeti.Hodge.monodromyTwistedRealForm_self_eq_zero_of_even`: monodromy-twisted real bilinear form `(x, y) ↦ S_ℝ(x, N_ℝ y)` on `RatRealification Vℚ` and its weight-`(w + 1)` symmetry and even-weight alternating vanishing.
- `TauCeti.Hodge.IsPolarizedLimitingMHS.bilinSignature_untwistedRealForm_of_odd`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isSymm_monodromyTwistedRealForm_of_odd`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isSymm_untwistedRealForm_of_even`, `TauCeti.Hodge.IsPolarizedLimitingMHS.bilinSignature_monodromyTwistedRealForm_of_even`: parity symmetry and alternating signature vanishing for polarized limiting mixed Hodge structures.
- `TauCeti.Hodge.IsPolarizedLimitingMHS.primitiveKaehlerSignature`, `TauCeti.Hodge.PolarizedLimitingMHS.primitiveKaehlerSignature`, `TauCeti.Hodge.IsPolarizedLimitingMHS.signedBilinSignature_gradedWeilForm_of_even`, `TauCeti.Hodge.IsPolarizedLimitingMHS.primitiveKaehlerSignature_of_even`, `TauCeti.Hodge.IsPolarizedLimitingMHS.primitiveKaehlerSignature_of_odd`: primitive graded Kähler signature sum and graded Weil signature formula in even graded weights.
- `TauCeti.Hodge.IsPolarizedLimitingMHS.signedBilinSignature_kaehlerRealForm_of_even`, `TauCeti.Hodge.IsPolarizedLimitingMHS.signedBilinSignature_monodromyTwistedRealForm_of_odd`, `TauCeti.Hodge.PolarizedLimitingMHS.signedBilinSignature_kaehlerRealForm_of_even`, `TauCeti.Hodge.PolarizedLimitingMHS.signedBilinSignature_monodromyTwistedRealForm_of_odd`: Steenbrink's limiting mixed Hodge signature theorems in even and odd central weights.
- `TauCeti.Hodge.nodalCurveMHS_hodgeNumber`, `TauCeti.Hodge.nodalCurveMHS_hodgeSupport`, `TauCeti.Hodge.signedBilinSignature_nodalCurve`: mixed Hodge numbers and Steenbrink signature evaluation on `nodalCurvePolarizedLimitingMHS τ` for every `τ : ℂ`.

**Literature-linked results**

- *theorem, exact match* — Parity symmetry and alternating vanishing of untwisted and monodromy-twisted real forms, and Steenbrink's formulas equating real signatures with primitive graded Hodge-Riemann sums. (40 declarations; Steenbrink 1976; Schmid 1973; Peters & Steenbrink 2008)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Steenbrink 1976](https://doi.org/10.1007/bf01403146), *Limits of Hodge structures*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*


### Degenerating Weight-One Nodal Elliptic Curve Witness

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.NodalCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/NodalCurve.lean) · 51 public theorems · 9 definitions · 972 lines

This module constructs the canonical degenerating weight-one nodal elliptic curve witness for polarized limiting mixed Hodge structures (`TauCeti.Hodge.IsPolarizedLimitingMHS`, `TauCeti.Hodge.PolarizedLimitingMHS`) on the standard rank-two coordinate lattice triple `(ℤ × ℤ, ℚ × ℚ, ℂ × ℂ)`, together with its Deligne bigrading `I_τ^{p,q}`, the specialization to an `ℝ`-split limit at `τ = 0` versus a non-`ℝ`-split mixed extension at `τ = i`, and the negative `[Nontrivial]` non-tautology witness `-Q` failing Hodge–Riemann positivity on `P_2`.

**Main declarations**

- `TauCeti.Hodge.nodalCurveRatMap`, `TauCeti.Hodge.nodalCurveComplexMap`, `TauCeti.Hodge.isBaseChange_nodalCurveRatMap`, `TauCeti.Hodge.isBaseChange_nodalCurveComplexMap`, `TauCeti.Hodge.latticeConj_nodalCurveComplexMap`, `TauCeti.Hodge.rationalToComplexLinearEquiv_nodalCurve_one_tmul`: standard base-change triple on `(ℤ × ℤ, ℚ × ℚ, ℂ × ℂ)`.
- `TauCeti.Hodge.nodalCurveMonodromy`, `TauCeti.Hodge.nodalCurveFiltration`: nilpotent monodromy logarithm `N(x₁, x₂) = (-x₂, 0)` and one-parameter Hodge filtration `F_τ^•`.
- `TauCeti.Hodge.nodalCurveMHS`: limiting mixed Hodge structure `(M_•(N, 1), F_τ^•)` on `(ℤ × ℤ, ℚ × ℚ, ℂ × ℂ)` for every `τ : ℂ`.
- `TauCeti.Hodge.nodalCurveGradedGen`, `TauCeti.Hodge.primitiveGradedPos_nodalCurveMonodromy_one`, `TauCeti.Hodge.gradedWeilForm_nodalCurveGradedGen`: primitive generator `ē₂ ∈ P_2(N, M(N, 1))` satisfying `Q_1(ē₂, ē₂) = 1`.
- `TauCeti.Hodge.isPolarizedLimitingMHS_nodalCurve`, `TauCeti.Hodge.nodalCurvePolarizedLimitingMHS`: positive `[Nontrivial]` witness of a weight-one polarized limiting mixed Hodge structure for every `τ : ℂ`.
- `TauCeti.Hodge.deligneSplitting_nodalCurveMHS_eq_bot`, `TauCeti.Hodge.deligneSplitting_nodalCurveMHS_zero_zero`, `TauCeti.Hodge.deligneSplitting_nodalCurveMHS_one_one`, `TauCeti.Hodge.map_deligneSplitting_nodalCurveMHS_one_one`, `TauCeti.Hodge.map_latticeConj_deligneSplitting_nodalCurveMHS_zero`, `TauCeti.Hodge.map_latticeConj_deligneSplitting_nodalCurveMHS_I_ne`: explicit Deligne bigrading, monodromy shift `N_ℂ(I_τ^{1,1}) = I_τ^{0,0}`, `ℝ`-split limit at `τ = 0`, and non-`ℝ`-split extension at `τ = i`.
- `TauCeti.Hodge.not_isPolarizedLimitingMHS_nodalCurve_neg`: negative `[Nontrivial]` non-tautology witness showing `-Q` does not polarize `(nodalCurveMHS τ, nodalCurveMonodromy)`.

**Literature-linked results**

- *theorem, exact match* — Polarized limiting MHS axioms on nodalCurveMHS for all τ in C, explicit Deligne bigrading pieces, R-split specialization at τ = 0, and non-R-split mixed extension witness at τ = i. (51 declarations; Schmid 1973; Steenbrink 1976; Cattani, Kaplan & Schmid 1986)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2003](https://doi.org/10.1017/cbo9780511615177), *Hodge Theory and Complex Algebraic Geometry II*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*; [Steenbrink 1976](https://doi.org/10.1007/bf01403146), *Limits of Hodge structures*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*


### Opposite Filtrations, Filtration Convolutions, and Unipotent Period Orbits

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.OppositeFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/OppositeFiltration.lean) · 72 public theorems · 12 definitions · 1,410 lines

This module develops opposite filtrations, filtration convolutions, mixed Tate mixed Hodge structures, Pearlstein–Fernandez opposite filtrations (`conjWeightFiltration` and `pearlsteinOppositeFiltration`), unique unipotent period representations via `IsNilpotent.log`, Deligne-bigrading `Q_ℂ`-orthogonality, and the nilpotent-orbit-invariant convolution formula on polarized limiting mixed Hodge structures.

**Main declarations**

- `TauCeti.Hodge.IsOppositeFiltration`, `TauCeti.Hodge.oppositePiece`, `TauCeti.Hodge.IsOppositeDecreasingFiltration`, `TauCeti.Hodge.filtrationConv`: opposite decreasing/increasing filtrations, induced grading slices `F^p ⊓ U_p`, and filtration convolution `(A * B)_q = ⨆ r, A_r ⊓ B_{q - r}`.
- `TauCeti.Hodge.MixedHodgeStructure.IsMixedTate`, `TauCeti.Hodge.MixedHodgeStructure.conjWeightFiltration`, `TauCeti.Hodge.MixedHodgeStructure.isOppositeFiltration_F_conjWeightFiltration`: mixed Tate mixed Hodge structures and the unconditional conjugate-weight opposite filtration `Ū_q = ⨆ k, conjF^{k - q} ⊓ W_k`.
- `TauCeti.Hodge.MixedHodgeStructure.pearlsteinOppositeFiltration`, `TauCeti.Hodge.MixedHodgeStructure.pearlsteinMinusSubspace`, `TauCeti.Hodge.MixedHodgeStructure.conjDualFiltration`, `TauCeti.Hodge.IsPolarizedLimitingMHS.deligneSplitting_orthogonal_of_ne`, `TauCeti.Hodge.IsPolarizedLimitingMHS.pearlsteinOppositeFiltration_eq_filtrationConv`: Pearlstein–Fernandez opposite filtration `U'_p = ⨆_{a ≤ p, q} I^{a,q}`, unique unipotent period representation, Deligne-splitting `Q_ℂ`-orthogonality, and the nilpotent-orbit-invariant convolution identity `U' = conjDualFiltration Q w * WC`.

**Literature-linked results**

- *theorem, exact match* — Internal direct-sum grading from opposite filtrations, mixed Tate characterization, Deligne-splitting Q_C-orthogonality, and nilpotent-orbit invariance U' = conjDualFiltration * WC. (72 declarations; Pearlstein 2006; Deligne 1971; Cattani, Kaplan & Schmid 1986)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Pearlstein 2006](https://doi.org/10.4310/jdg/1175266181), *SL2-orbits and degenerations of mixed Hodge structure*; [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*


### Rational Polarizations of Pure Hodge Structures

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.Polarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/Polarization.lean) · 69 public theorems · 8 definitions · 1,025 lines

This module develops rational polarizations (`TauCeti.Hodge.IsRatPolarization`, `TauCeti.Hodge.RatPolarization`, `TauCeti.Hodge.IsRatPolarizable`) of pure Hodge structures on abstract `(Vℤ, Vℚ, Vℂ)` base-change triples, proving Hodge component orthogonality, Weil operator isometry, Hermitian symmetry and positive definiteness of the Hodge form, permanence under positive scalings, Tate twists, injective rational Hodge morphisms, rational Hodge substructures, orthogonal complements (`RationalHodgeSubstructure.ratOrthogonal`, semisimplicity over finite-dimensional `Vℚ`), orthogonal direct sums, and equivalence with integral polarizability on finite free `ℤ`-lattices.

**Main declarations**

- `TauCeti.Hodge.isBaseChange_ratId`, `TauCeti.Hodge.ratBilinFormToComplex`: `ℚ → ℂ` scalar extension of rational bilinear forms on `(Vℤ, Vℚ, Vℂ)`.
- `TauCeti.Hodge.IsRatPolarization`, `TauCeti.Hodge.RatPolarization`, `TauCeti.Hodge.IsRatPolarizable`, `TauCeti.Hodge.IsGradedRatPolarization`, `TauCeti.Hodge.IsGradedRatPolarizable`: rational Hodge–Riemann polarization predicates and structures.
- `TauCeti.Hodge.RatPolarization.hodgeForm`, `TauCeti.Hodge.RatPolarization.isSymm_hodgeForm`, `TauCeti.Hodge.RatPolarization.hodgeForm_self_pos`: positive-definite Hermitian Hodge form.
- `TauCeti.Hodge.IsRatPolarization.smul`, `TauCeti.Hodge.IsRatPolarization.tateTwist`, `TauCeti.Hodge.IsRatPolarization.comp`, `TauCeti.Hodge.IsRatPolarization.restrictSubstructure`: rescaling, Tate twist, and pullback functoriality.
- `TauCeti.Hodge.RationalHodgeSubstructure.disjoint_WQ_ratOrthogonal`, `TauCeti.Hodge.RationalHodgeSubstructure.ratOrthogonal`, `TauCeti.Hodge.RationalHodgeSubstructure.isCompl_ratOrthogonal`, `TauCeti.Hodge.RationalHodgeSubstructure.isRatPolarization_ratOrthogonal`, `TauCeti.Hodge.RationalHodgeSubstructure.complementedLattice_of_isRatPolarizable`, `TauCeti.Hodge.exists_finset_isAtom_sup_eq_top_of_isRatPolarizable`: orthogonal complements and semisimplicity of rationally polarizable pure Hodge structures.
- `TauCeti.Hodge.IsRatPolarization.of_isInternal_orthogonal`, `TauCeti.Hodge.isRatPolarizable_of_isInternal`, `TauCeti.Hodge.isRatPolarizable_iff_isPolarizable`: orthogonal direct-sum assembly and integral lattice equivalence.

**Literature-linked results**

- *theorem, exact match* — Hodge component orthogonality, Weil operator isometry, Hermitian positive definiteness of hodgeForm, Tate-twist/substructure permanence, complemented semisimplicity, and Z-lattice equivalence. (69 declarations; Deligne 1971; Voisin 2002; Peters & Steenbrink 2008)

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*


### Primitive Subspaces, Lefschetz Decompositions, and Graded Weil Nondegeneracy

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.Primitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/Primitive.lean) · 46 public theorems · 14 definitions · 1,069 lines

For `N : Module.End R V` and `W` satisfying `LinearMap.IsMonodromyWeightFiltration` centered at `w : ℤ`, the kernels of `Gr^W_{w + r}(N ^ (r + 1))` define the primitive graded submodules `P_{w + r}(N, W)` and yield the algebraic Lefschetz primitive decomposition of `Gr^W_k V`, Jordan-partition dimension formulas, and primitive `gradedWeilForm` nondegeneracy.

**Main declarations**

- `Module.End.JordanChainBasis.monodromyWeightGradedBasis`, `primitiveGradedPosBasis`, `Module.End.primitiveGradedPos`, `Module.End.primitiveGraded`, `Module.End.lefschetzSummand`, `Module.End.lefschetzSummandPos`
- `LinearMap.IsMonodromyWeightFiltration.injective_weightFiltrationGradedMap`, `LinearMap.IsMonodromyWeightFiltration.primitiveGradedPosMapEquiv`, `LinearMap.IsMonodromyWeightFiltration.isCompl_primitiveGradedPos_range`, `LinearMap.IsMonodromyWeightFiltration.isInternal_lefschetzSummand`, `LinearMap.IsMonodromyWeightFiltration.isInternal_lefschetzSummandPos`, `LinearMap.IsMonodromyWeightFiltration.isInternal_lefschetzSummand_sub_nat`
- `Module.End.finrank_primitiveGradedPos_eq_count_jordanPartition`, `Module.End.natCast_finrank_primitiveGradedPos_eq`, `Module.End.finrank_primitiveGradedPos_eq_ker_sub`, `Module.End.finrank_weightFiltrationGraded_add_nat_eq_finsum`
- `LinearMap.BilinForm.gradedWeilForm_eq_zero_of_mem_lefschetzSummandPos`, `LinearMap.BilinForm.lefschetzSummandPos_le_orthogonal_gradedWeilForm`, `LinearMap.BilinForm.nondegenerate_restrict_primitiveGradedPos`, `LinearMap.BilinForm.nondegenerate_restrict_primitiveGradedPos_monodromy`, `LinearMap.BilinForm.nondegenerate_restrict_primitiveGradedPos_monodromy_of_symm_weight`

**Literature-linked results**

- *theorem, exact match* — Internal Lefschetz direct-sum decomposition of Gr^W_k V in all weights, Jordan-block multiplicity dimension formulas for P_{w+r}, and nondegeneracy of gradedWeilForm restricted to primitive subspaces. (44 declarations; Schmid 1973; Deligne 1980; Cattani, Kaplan & Schmid 1986)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*; [Deligne 1980](https://doi.org/10.1007/bf02684780), *La conjecture de Weil : II*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*


### Cattani–Kaplan–Schmid Real Splittings and All-Weight Polarized Isometry

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.RealSplittingIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/RealSplittingIsometry.lean) · 48 public theorems · 4 definitions · 771 lines

This module develops the Cattani–Kaplan–Schmid real splitting operator `cksDelta` (`δ = -(i/2) log u`) and the associated `ℝ`-split mixed Hodge structure `cksRealSplitting` (`F₁ = exp(i δ) F`) under standard Lean axioms, and proves all-weight `Q_ℂ`-isometry of Deligne's real-splitting flow together with preservation of polarized limiting mixed Hodge structures of arbitrary central weight `w : ℤ`.

**Main declarations**

- `TauCeti.Hodge.MixedHodgeStructure.cksDelta`, `TauCeti.Hodge.MixedHodgeStructure.cksRealSplitting`: the real CKS splitting operator `δ = -(i/2) • realSplittingLog` and the associated `ℝ`-split mixed Hodge structure `(WQ, exp(i δ) F)` whose Deligne bigrading is `mhs.realSplitting`.
- `TauCeti.Hodge.MixedHodgeStructure.cksRealSplitting_deligneSplitting`, `TauCeti.Hodge.MixedHodgeStructure.cksRealSplitting_complexGradedHodgeStructure`, `TauCeti.Hodge.MixedHodgeStructure.cksRealSplitting_gradedHodgeStructure`: Deligne bigrading identification `I_{H₁}^{p, q} = J₁^{p, q}` and equality of complex and rational weight-graded pure Hodge structures.
- `TauCeti.Hodge.IsPolarizedLimitingMHS.ratBilinFormToComplex_swappedConj`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isInfinitesimalIsometry_cksDelta`, `TauCeti.Hodge.IsPolarizedLimitingMHS.ratBilinFormToComplex_realSplittingMod`, `TauCeti.Hodge.IsPolarizedLimitingMHS.cksRealSplitting`, `TauCeti.Hodge.PolarizedLimitingMHS.cksRealSplitting`: all-weight `Q_ℂ`-isometry of `swappedConj`, `realSplittingUnipotent`, `realSplittingFlow`, and `realSplittingMod`, infinitesimal `Q_ℂ`-isometry of `realSplittingLog` and `cksDelta`, and preservation of polarized limiting mixed Hodge structures.

**Literature-linked results**

- *theorem, exact match* — Real conjugation invariance and nilpotency of cksDelta, identification of I_{H_1}^(p,q) with Deligne's real splitting, infinitesimal Q_C-isometry of cksDelta, and preservation of IsPolarizedLimitingMHS. (48 declarations; Cattani, Kaplan & Schmid 1986; Pearlstein 2006; Peters & Steenbrink 2008)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*; [Pearlstein 2006](https://doi.org/10.4310/jdg/1175266181), *SL2-orbits and degenerations of mixed Hodge structure*


### Real `𝔰𝔩₂`-Triples, Parity Involutions, and the Nodal Curve Witness

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.RealSplittingSl2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/RealSplittingSl2.lean) · 35 public theorems · 12 definitions · 1,331 lines

Building on the Cattani–Kaplan–Schmid real splitting operator `cksDelta` and the `ℝ`-split mixed Hodge structure `cksRealSplitting` under standard Lean axioms, this module constructs the real `𝔰𝔩₂`-grading `cksGradingY` (`Y₁`) and real Lefschetz raising operator `cksRaisingN` (`N₁⁺`) forming an `𝔰𝔩₂`-triple `(Y₁, N₁⁺, N_ℂ)` whenever `N ≠ 0`, and analyzes the Deligne and CKS parity involutions (`deligneParitySign` and `cksParitySign`) together with an explicit non-`ℝ`-split counterexample on `nodalCurvePolarizedLimitingMHS Complex.I`.

**Main declarations**

- `TauCeti.Hodge.MixedHodgeStructure.deligneGradingY`, `TauCeti.Hodge.MixedHodgeStructure.cksGradingY`, `TauCeti.Hodge.IsPolarizedLimitingMHS.cksRaisingN`, `TauCeti.Hodge.IsPolarizedLimitingMHS.isSl2Triple_cksGradingY_cksRaisingN`: the `𝔰𝔩₂`-gradings `Y₀, Y₁`, the real `(1, 1)` Lefschetz raising operator `N₁⁺`, and the `𝔰𝔩₂`-triple `(Y₁, N₁⁺, N_ℂ)` when `N ≠ 0`.
- `TauCeti.Hodge.MixedHodgeStructure.deligneParitySign`, `TauCeti.Hodge.MixedHodgeStructure.cksParitySign`, `TauCeti.Hodge.MixedHodgeStructure.latticeConj_cksParitySign_of_mem`: Deligne and CKS parity involutions and even/odd weight conjugation parity.
- `TauCeti.Hodge.cksDelta_nodalCurveMHS_I_ne_zero`, `TauCeti.Hodge.isSl2Triple_nodalCurve_I`, `TauCeti.Hodge.ratBilinFormToComplex_deligneParitySign_ne_cksParitySign_nodalCurve_I`, `TauCeti.Hodge.exists_bilinForm_deligneParitySign_ne_cksParitySign_nodalCurve_I`: non-`ℝ`-split degenerating nodal curve witness at `τ = Complex.I`.

**Literature-linked results**

- *theorem, exact match* — Real conjugation invariance, infinitesimal Q_C-isometry, and sl_2-commutation relations [Y_1, N_1^+] = 2 N_1^+, [Y_1, N] = -2 N, [N_1^+, N] = Y_1, plus non-R-split nodal witness at τ = i. (35 declarations; Cattani, Kaplan & Schmid 1986; Schmid 1973; Peters & Steenbrink 2008)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*


### Realification, Isotropic Signature Reduction, and the Pure Hodge Index Theorem

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.SteenbrinkSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/SteenbrinkSignature.lean) · 70 public theorems · 10 definitions · 1,293 lines

This module develops real scalar extension along `ℚ → ℝ → ℂ` for rational Hodge structures on integral-rational-complex base-change triples, establishes orthogonal additivity and isotropic orthogonal reduction for the inertia signature pair `bilinSignature` and signed integer signature `signedBilinSignature` of real bilinear forms, and proves Weil-twisted positive definiteness in arbitrary weight together with the even-weight pure Hodge index theorem and odd-weight untwisted vanishing for `TauCeti.Hodge.IsRatPolarization`.

**Main declarations**

- `TauCeti.Hodge.RatRealification`, `TauCeti.Hodge.ratRealificationMap`, `TauCeti.Hodge.ratRealificationComplexEquiv`, `TauCeti.Hodge.ratRealToComplex`, `TauCeti.Hodge.ratRealificationEquivRealPoints`: realification `ℝ ⊗[ℚ] Vℚ` of a rational vector space and its canonical identification with the real locus `realPoints (latticeConj hℂ)`.
- `TauCeti.Hodge.bilinSignature`, `TauCeti.Hodge.signedBilinSignature`, `TauCeti.Hodge.bilinSignature_of_isCompl_orthogonal`, `TauCeti.Hodge.bilinSignature_of_isInternal`, `TauCeti.Hodge.bilinSignature_liftQ₂`, `TauCeti.Hodge.bilinSignature_of_isotropic`, `TauCeti.Hodge.signedBilinSignature_of_isotropic`: inertia signature pair `(sigPos, sigNeg)` and signed integer signature `sigPos - sigNeg` of a real bilinear form, with orthogonal additivity, radical quotient invariance, and isotropic reduction.
- `TauCeti.Hodge.HodgeStructureOn.realWeilOperator`, `TauCeti.Hodge.untwistedRealForm`, `TauCeti.Hodge.weilTwistedRealForm`, `TauCeti.Hodge.RatPolarization.hodgeForm_ratRealToComplex`: real Weil operator `C_ℝ`, untwisted real form `S_ℝ`, and Weil-twisted real form `(x, y) ↦ S_ℝ(C_ℝ x, y)` agreeing on real vectors with the Hermitian Hodge form.
- `TauCeti.Hodge.IsRatPolarization.posDef_weilTwistedRealForm`, `TauCeti.Hodge.IsRatPolarization.bilinSignature_weilTwistedRealForm`, `TauCeti.Hodge.IsRatPolarization.bilinSignature_untwistedRealForm_of_odd`, `TauCeti.Hodge.IsRatPolarization.bilinSignature_untwistedRealForm_of_even`, `TauCeti.Hodge.IsRatPolarization.bilinSignature_kaehlerRealForm_of_even`, `TauCeti.Hodge.IsRatPolarization.signedBilinSignature_kaehlerRealForm_of_even`, `TauCeti.Hodge.signedBilinSignature_tate_neg_one_ne`, `TauCeti.Hodge.signedBilinSignature_standardWeightOne`: Weil-twisted positive definiteness, odd-weight untwisted vanishing, even-weight pure Hodge index formulas, and concrete Tate and genus-one witnesses.

**Literature-linked results**

- *theorem, exact match* — Orthogonal additivity and isotropic radical reduction of bilinSignature, positive definiteness of weilTwistedRealForm in all weights, and the even-weight pure Hodge index signature formula. (70 declarations; Voisin 2002; Steenbrink 1976; Peters & Steenbrink 2008)

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Steenbrink 1976](https://doi.org/10.1007/bf01403146), *Limits of Hodge structures*


### Monodromy Weight Filtration of a Nilpotent Endomorphism

`PaperLib.AlgebraicGeometry.PolarizationsLimitingMixed.WeightFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PolarizationsLimitingMixed/WeightFiltration.lean) · 55 public theorems · 7 definitions · 940 lines

Given a nilpotent endomorphism `N` of a module `V` and an integer center weight `w : ℤ`, Deligne's monodromy weight filtration `M_k(N, w)` is the unique increasing, separated, exhaustive filtration `W` satisfying `N(W_k) ⊆ W_{k - 2}` such that `N ^ r` induces Hard Lefschetz isomorphisms `Gr^W_{w + r} V ≃ Gr^W_{w - r} V` for all `r : ℕ`.

**Main declarations**

- `Module.End.monodromyWeightFiltration`: kernel-image monodromy weight filtration `M_k(N, w)`.
- `Module.End.weightFiltrationGradedMap`, `Module.End.weightFiltrationGradedPow`, `Module.End.lefschetzGradedMap`, `Module.End.lefschetzGradedMap_eq_monodromyGradedMap`: induced `N ^ r` shift maps on `LinearMap.filtrationGraded W k` (`TauCeti.Hodge.weightGradedRat` over `ℚ`) and bridge to `LinearMap.monodromyGradedMap`.
- `LinearMap.IsMonodromyWeightFiltration.eq_kernelImage_monodromyWeightFiltration`, `Module.End.monodromyWeightFiltration_eq_linearMap`, `Module.End.isMonodromyWeightFiltration_monodromyWeightFiltration`, `Module.End.isMonodromyWeightFiltration_iff_eq`: ring-level bridge and equivalence between the explicit kernel-image formula `M(N, w)` and `LinearMap.IsMonodromyWeightFiltration`.
- `Module.End.isMonodromyWeightFiltration_zero`: ring-level zero-monodromy filtration.
- `Module.End.JordanChainBasis.monodromyWeightFiltrationBasis`, `Module.End.JordanChainBasis.lefschetzGradedEquiv`, `Module.End.JordanChainBasis.isMonodromyWeightFiltration_of_bddAbove`: Jordan-chain bases, unconditional Hard Lefschetz equivalence, and bounded-chain evaluation.
- `Module.End.baseChange_monodromyWeightFiltration`, `Module.End.bilinForm_eq_zero_of_mem_monodromyWeightFiltration`, `Module.End.orthogonal_monodromyWeightFiltration_eq`: flat base change and self-duality.

**Literature-linked results**

- *theorem, exact match* — Ring-level equivalence of kernel-image M_•(N, w) with IsMonodromyWeightFiltration, Hard Lefschetz graded bijectivity, flat scalar extension, and orthogonal duality M_k^⊥ = M_{2w-1-k}. (55 declarations; Deligne 1980; Schmid 1973; Peters & Steenbrink 2008)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Kiehl & Weissauer 2001](https://doi.org/10.1007/978-3-662-04576-3), *Weil Conjectures, Perverse Sheaves and l'adic Fourier Transform*; [Deligne 1980](https://doi.org/10.1007/bf02684780), *La conjecture de Weil : II*; [Schmid 1973](https://doi.org/10.1007/bf01389674), *Variation of hodge structure: The singularities of the period mapping*


