# Splitting Field

Area `PaperLib.FieldTheory.SplittingField` of DeepMind's PaperLib: 1 modules, 35 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CoprimeKummerSplittingInterop/CoprimeKummerSplitting` | 35 | Coprime-Degree Kummer Splitting, Odd-Degree Square-Class Stability, and Coprime Product Pairings |

### Coprime-Degree Kummer Splitting, Odd-Degree Square-Class Stability, and Coprime Product Pairings

`PaperLib.FieldTheory.SplittingField.CoprimeKummerSplittingInterop.CoprimeKummerSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/SplittingField/CoprimeKummerSplittingInterop/CoprimeKummerSplitting.lean) · 35 public theorems · 4 definitions · 1,143 lines

This module bridges coprime-degree linear disjointness and minimal-polynomial preservation (proved directly via Mathlib's `IntermediateField.LinearDisjoint`) and roots-of-unity coprime product decomposition (`PaperLib.rootsOfUnity.powProdMulEquivOfCoprime`, `PaperLib.HasEnoughRootsOfUnity.mul_of_coprime`) with Kummer splitting fields, quadratic `μ₂` Galois cohomology (`TauCeti.galoisRes`, `TauCeti.galoisKummerCharacter`, `RingHom.squareClassMap`), and the general Pontryagin Kummer pairing (`PaperLib.FieldTheory.KummerKrullRadical.kummerPairing`).

**Main definitions**

- `PaperLib.FieldTheory.SplittingField.coprimeKummerGalRestrictBaseChangeEquiv`: canonical restriction isomorphism `Gal((M ⊔ L)/M) ≃* Gal(L/F)` when `L / F` is finite Galois and `M` is linearly disjoint from `L`.
- `PaperLib.FieldTheory.SplittingField.galoisSupProdMulEquiv`: direct-product Galois isomorphism `Gal((M ⊔ N)/F) ≃* Gal(M/F) × Gal(N/F)` for linearly disjoint `M` and `N`.
- `PaperLib.FieldTheory.SplittingField.coprimeKummerGaloisProdMulEquiv`: direct-product Galois isomorphism for coprime-exponent Kummer fields `K(Δ₁^{1/m})` and `K(Δ₂^{1/n})`.
- `PaperLib.FieldTheory.SplittingField.coprimeKummerGaloisMulProdEquiv`: direct-product Galois isomorphism `Gal(K(Δ^{1/(m*n)})/F) ≃* Gal(K(Δ^{1/m})/F) × Gal(K(Δ^{1/n})/F)` for `Nat.Coprime m n`.

**Main results**

- `PaperLib.FieldTheory.SplittingField.coprimeKummer_minpoly_preservation`, `PaperLib.FieldTheory.SplittingField.coprimeKummer_minpoly_eq_map`, `PaperLib.FieldTheory.SplittingField.coprimeKummer_natDegree_minpoly_eq`, `PaperLib.FieldTheory.SplittingField.coprimeKummer_linearIndependent_pow`, `PaperLib.FieldTheory.SplittingField.coprimeKummer_irreducible_X_pow_sub_C_baseChange`: preservation of minimal polynomials, degrees, power-basis linear independence, and binomial irreducibility under extensions `M / F` of degree coprime to the Kummer exponent `n`.
- `PaperLib.FieldTheory.SplittingField.coprimeKummer_linearDisjoint_splitting`, `PaperLib.FieldTheory.SplittingField.coprimeKummer_linearDisjoint_of_coprime_exponents`, `PaperLib.FieldTheory.SplittingField.coprimeKummer_linearDisjoint_isSplittingField`, `PaperLib.FieldTheory.SplittingField.coprimeKummer_finrank_sup_kummerField`: linear disjointness of Kummer splitting extensions from coprime-degree extensions and from Kummer fields of coprime exponent, proved via Cauchy's theorem and the Galois exponent bound.
- `PaperLib.FieldTheory.SplittingField.isSquare_algebraMap_iff_of_odd_finrank`, `PaperLib.FieldTheory.SplittingField.isSquare_units_map_iff_of_odd_finrank`, `PaperLib.FieldTheory.SplittingField.squareClassMap_injective_of_odd_finrank`, `PaperLib.FieldTheory.SplittingField.multiplicativeSquareClassMap_injective_of_odd_finrank`, `PaperLib.FieldTheory.SplittingField.galoisRes_injective_of_odd_finrank`, `PaperLib.FieldTheory.SplittingField.galoisRes_one_injective_of_odd_finrank`, `PaperLib.FieldTheory.SplittingField.galoisKummerCharacter_odd_baseChange_eq_one_iff`, `PaperLib.FieldTheory.SplittingField.coprimeKummer_kummerPairing_baseChange_compat`, `PaperLib.FieldTheory.SplittingField.kummerPairing_odd_baseChange_compat`: stability of squares, square-class maps, `𝔽₂`-cohomology restriction, quadratic Kummer characters, and Kummer pairings under odd-degree and coprime-degree extensions.
- `PaperLib.FieldTheory.SplittingField.kummerField_mul_eq_sup_of_coprime`, `PaperLib.FieldTheory.SplittingField.kummerPairing_coprime_prod_compat`: compositum decomposition of coprime-exponent Kummer fields and direct-product decomposition of the Kummer pairing via `PaperLib.rootsOfUnity.powProdMulEquivOfCoprime`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; Serre 1968, *Corps locaux*


