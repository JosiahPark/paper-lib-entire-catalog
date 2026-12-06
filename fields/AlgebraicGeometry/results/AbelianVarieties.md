# Abelian Varieties

Area `PaperLib.AlgebraicGeometry.AbelianVarieties` of DeepMind's PaperLib: 2 modules, 114 public theorems, 68 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `OrdinaryPairingLift` | 50 | Principal One-Units, Square-Zero Logarithms, and Formal-Torus Coordinate Pairings |
| `UnitarySignatureTorus` | 64 | Katz–Serre–Tate Formal-Torus Coordinates for Ordinary Unitary PEL Abelian Varieties |

### Principal One-Units, Square-Zero Logarithms, and Formal-Torus Coordinate Pairings

`PaperLib.AlgebraicGeometry.AbelianVarieties.OrdinaryPairingLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianVarieties/OrdinaryPairingLift.lean) · 50 public theorems · 18 definitions · 822 lines

This module develops reusable local-ring, bilinear-algebra, and multivariate power-series foundations for formal-torus coordinate pairings:

1. **Principal one-units (`1 + m_R`) and square-zero exponential/logarithm**: for a commutative local ring `R`, the subgroup `principalUnits R ≤ Rˣ` of units reducing to `1` in the residue field, functorial pushforward `principalUnitsMap` along local ring homomorphisms, nilpotent one-units `nilpotentOneUnit`, and the canonical first-order exponential `sqZeroExpEquiv` and logarithm `sqZeroLogEquiv` on `TrivSqZeroExt K M`.
2. **Multiplicative bilinear pairings and local base change**: multiplicative evaluation `mulPairingEval` and local-hom pushforward `baseChangePairing` for biadditive pairings valued in `Additive (principalUnits R)`.
3. **Coordinate matrices, rank formulas, and power-series coordinates**: `pairingMatrixEquiv` identifying bilinear pairings on `Fin g → Λ` with `Matrix (Fin g) (Fin g) M`, exact rank `finrank_coord_pairing_sq` (`g ^ 2`), universal multiplicative formal-torus comultiplication `torusComulHom` on `MvPowerSeries (Fin g × Fin g) W`, nilpotent matrix evaluation `evalTorusSeries`, and injective parametrization `nilpotentMatrixPairing`.
4. **Symmetry, upper-triangular rank, and pullback compatibility**: transpose characterization `IsSymmetricPairing`, upper-triangular coordinate equivalence `symmPairingUpperEquiv`, exact symmetric rank `finrank_symmPairing_eq` (`g * (g + 1) / 2`), bilinear pullback compatibility `pullbackRight q₁ β = pullbackLeft q₂ α`, and `n`-torsion evaluation criteria.

**Public declarations** (extracted from source; the module docstring lists none)

`principalUnits`, `principalUnits_def`, `mem_principalUnits_res_iff`, `mem_principalUnits_iff`, `principalUnits_field_eq_bot`, `principalUnitsMap`, `coe_principalUnitsMap`, `principalUnitsMap_id`, `principalUnitsMap_comp`, `principalUnitsAddMap`, `toMul_principalUnitsAddMap`, `nilpotentOneUnit`, `coe_nilpotentOneUnit`, `nilpotentOneUnit_zero`, `nilpotentOneUnit_mul_sqZero`, `principalUnitsMap_nilpotent`, `tsze_one_add_inr_mul`, `mem_maxIdeal_tsze_iff`, `mem_principalUnits_tsze_iff`, `sqZeroExpEquiv`, `coe_sqZeroExpEquiv`, `sqZeroExpEquiv_symm_apply`, `sqZeroLogEquiv`, `sqZeroLogEquiv_apply`, `mulPairingEval`, `mulPairingEval_add_left`, `mulPairingEval_add_right`, `mulPairingEval_nsmul`, `mulPairingEval_zsmul`, `baseChangePairing`, `mulEval_baseChangePairing`, `pairingMatrixEquiv`, `pairingMatrixEquiv_apply`, `pairingMatrixEquiv_symm_apply`, `finrank_coord_pairing_sq`, `torusComulSeries`, `torusComul_mul_sub_one`, `torusComulHom`, `torusComulHom_var`, `torusComulHom_one_add` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for principal one-units, square-zero exponential/logarithm, bilinear coordinate matrix rank, formal-torus power series, symmetric sublattice rank, and pullback compatibility. (50 declarations; Moonen 2004; Katz 1978)

**Sources**: [Faltings & Chai 1990](https://doi.org/10.1007/978-3-662-02632-8), *Degeneration of Abelian Varieties*; [Moonen 2004](https://doi.org/10.1016/j.ansens.2003.04.004), *Serre–Tate theory for moduli spaces of PEL type*; [Katz 1978](https://doi.org/10.1007/bf01390187), *p-Adic L-functions for CM fields*


### Katz–Serre–Tate Formal-Torus Coordinates for Ordinary Unitary PEL Abelian Varieties

`PaperLib.AlgebraicGeometry.AbelianVarieties.UnitarySignatureTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianVarieties/UnitarySignatureTorus.lean) · 64 public theorems · 50 definitions · 1,391 lines

This module formalizes the linear-algebraic and formal-power-series deformation theory of ordinary polarized abelian varieties equipped with an action of the ring of integers of an imaginary quadratic or CM field at an odd split prime, following H. Hida, *p-Adic Automorphic Forms on Shimura Varieties* (Springer Monographs in Mathematics, 2004), Sections 6.3 and 8.1.2, together with N. M. Katz, *Serre-Tate local moduli* (Springer Lecture Notes in Mathematics 868, 1981).

**Public declarations** (extracted from source; the module docstring lists none)

`UnitarySignature`, `IsCanonicalSig`, `abelianDim`, `ambientTorusRank`, `splitEndoRank`, `pelTorusRank`, `pelCodim`, `swapSig`, `pelTorusRank_le_ambient`, `ambient_sub_pelTorusRank`, `canonical_dim_bounds`, `canonical_pel_bounds`, `canonical_sub_bounds`, `canonical_odd_prime`, `swapSig_involutive`, `swapSig_canonical`, `swapSig_invariants`, `splitConj`, `ePlus`, `eMinus`, `splitConj_props`, `split_idempotent_laws`, `splitConj_idempotents_decomp`, `splitConj_norm_trace_fixed`, `tateEndoAlg`, `tateDualAlg`, `projPlus`, `projMinus`, `tateEndo_and_dual_apply`, `tateDualAlg_intertwine`, `projPlus_projMinus_laws`, `IsEndoAdjoint`, `IsSplitEndoLift`, `isEndoAdjoint_iff_splitLift`, `splitEndoSubmodule`, `mem_splitEndoSubmodule_iff`, `offDiagEmbed`, `offDiagEmbed_mem_splitEndo`, `splitEndoEquiv`, `splitEndoEquiv_apply_symm` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Katz–Serre–Tate Formal-Torus Coordinates for Ordinary Unitary PEL Abelian Varieties. (64 declarations; Moonen 2004; Katz 1978)

**Sources**: [Faltings & Chai 1990](https://doi.org/10.1007/978-3-662-02632-8), *Degeneration of Abelian Varieties*; [Moonen 2004](https://doi.org/10.1016/j.ansens.2003.04.004), *Serre–Tate theory for moduli spaces of PEL type*; [Katz 1978](https://doi.org/10.1007/bf01390187), *p-Adic L-functions for CM fields*


