# Abelian Variety

Area `PaperLib.NumberTheory.AbelianVariety` of DeepMind's PaperLib: 1 modules, 58 public theorems, 0 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MontgomeryMordellWeilInterop/MontgomeryModelTwoTorsionNeronTateBridge` | 58 | Montgomery Model Two-Torsion and Néron–Tate Bridge |

### Montgomery Model Two-Torsion and Néron–Tate Bridge

`PaperLib.NumberTheory.AbelianVariety.MontgomeryMordellWeilInterop.MontgomeryModelTwoTorsionNeronTateBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AbelianVariety/MontgomeryMordellWeilInterop/MontgomeryModelTwoTorsionNeronTateBridge.lean) · 58 public theorems · 0 definitions · 799 lines

This module bridges the monic Montgomery Weierstrass model `TauCeti.Montgomery.model A B` (`y² = x³ + A B x² + B² x`) with Tau Ceti's Mordell–Weil quotient `PointModTorsion`, canonical Néron–Tate height `Point.canonicalHeight`, Néron–Tate bilinear pairing `neronTatePairing`, and isogeny morphisms `TauCeti.Isogeny.Hom`.

**Main results**

- In `namespace PaperLib.NumberTheory.MordellWeilMontgomeryInterop`:
- ### Weierstrass invariants and normal-form specialization
- `montgomeryModel_weierstrassInvariants_simp`: bundled Weierstrass invariants `a₁` through `Δ`.
- `montgomeryModel_eval_twoTorsionPolynomial`, `montgomeryModel_twoTorsionPolynomial_discr`, `montgomeryModel_j_eq`, `montgomeryModel_j_eq_negParam`, `montgomeryModel_isCharNeTwoNF`: two-torsion polynomial, `j`-invariant, and characteristic-not-two normal form of `model A B`.
- `montgomeryModel_equation_iff`, `montgomeryModel_nonsingular_iff`, `montgomeryModel_negY`, `montgomeryModel_twoTorsion_neg_eq_self_iff`, `montgomeryModel_twoTorsion_neg_eq_self_iff_cubic`, `montgomeryModel_twoTorsion_add_self_eq_zero_iff`, `montgomeryModel_twoTorsion_point_dichotomy`, `montgomeryModel_scaled_twoTorsion_neg_eq_self_iff`: affine coordinates and `2`-torsion characterizations.
- ### Canonical 2-torsion kernel vanishing
- `twoTorsionPoint_isOfFinAddOrder`, `twoTorsionPoint_nsmul_eq_zero_iff`, `montgomeryModel_double_ne_twoTorsionPoint_of_xCoord_sq_ne`, `twoTorsionPoint_mem_torsion`, `twoTorsionPoint_mem_ker_neronTatePairing`, `quotient_mk_twoTorsionPoint_eq_zero`: `(0, 0)` on `model A B` (`B ≠ 0`) order, doubling obstruction, and torsion-kernel vanishing.
- `canonicalHeight_twoTorsionPoint`, `canonicalHeight_add_twoTorsionPoint`, `canonicalHeight_sub_twoTorsionPoint`, `montgomeryModel_torsionPairing_vanish_left`, `montgomeryModel_torsionPairing_vanish_right`: canonical height vanishing, translation invariance, and `neronTatePairingModTorsion` vanishing.
- `halfTwoTorsionPoint_four_nsmul_eq_zero`, `halfTwoTorsionPoint_addOrderOf_eq_four`, `halfTwoTorsionPoint_canonicalHeight_eq_zero`, `halfTwoTorsionPoint_quotient_mk_eq_zero`: points `.some x y h` with `x ^ 2 = B ^ 2` have exact order `4`, height `0`, and zero class in `PointModTorsion`.
- ### Isogeny, parameter-symmetry, and characteristic-2 non-ellipticity
- `isogeny_pointMap_twoTorsionPoint_isOfFinAddOrder`, `isogeny_pointModTorsionMap_twoTorsionPoint_eq_zero`, `isogeny_neronTatePairingModTorsion_montgomery`, `isogeny_canonicalHeight_add_twoTorsionPoint`, `isogeny_to_montgomery_twoTorsionPoint_height_zero`, `isogeny_to_montgomery_halfTwoTorsionPoint_height_zero`.
- `montgomeryModel_negParam_eq`, `montgomeryModel_negParam_twoTorsionPoint_eq`, `montgomeryModel_baseChange_exists_twoTorsion`, `montgomeryModel_not_isElliptic_of_char_two`, `exists_montgomeryModel_degenerate_charTwo_not_elliptic`, `exists_montgomeryModel_degenerate_B_zero_not_elliptic`, `exists_montgomeryModel_degenerate_A_two_not_elliptic`.

**Literature-linked results**

- *theorem, close match* — Weierstrass invariants, j-invariant formula, two-torsion point order, Mordell-Weil quotient vanishing, and Neron-Tate canonical height and pairing properties on the Montgomery elliptic curve model. (58 declarations; Montgomery 1987; Néron 1965)

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Montgomery 1987](https://doi.org/10.1090/s0025-5718-1987-0866113-7), *Speeding the Pollard and Elliptic Curve Methods of Factorization*; [Néron 1965](https://doi.org/10.2307/1970644), *Quasi-fonctions et Hauteurs sur les Varietes Abeliennes*


