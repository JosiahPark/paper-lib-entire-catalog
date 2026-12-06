# Planar Distance

Area `PaperLib.Combinatorics.PlanarDistance` of DeepMind's PaperLib: 6 modules, 223 public theorems, 21 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BisectorEnergy` | 37 | Planar Perpendicular Bisectors, Bisector Energy, and Non-Isotropic Isosceles Triples |
| `Circle` | 75 | Finite-Field Planar Circles, Distance Counts, and Two-Circle Intersections |
| `Fourier` | 39 | Planar Discrete Fourier Analysis, Circle Gauss–Kloosterman Identities, and Distance Incidences |
| `IsoscelesEnergy` | 17 | Planar Non-Isotropic Isosceles Triple Bounds over Prime and Arbitrary Fields |
| `Orthogonal` | 47 | Planar Orthogonal Groups, Rotations, Reflections, and Isotropic Fibers |
| `Restriction` | 8 | Zygmund Circle Extension and Spherical Average Restriction |

### Planar Perpendicular Bisectors, Bisector Energy, and Non-Isotropic Isosceles Triples

`PaperLib.Combinatorics.PlanarDistance.BisectorEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarDistance/BisectorEnergy.lean) · 37 public theorems · 7 definitions · 1,433 lines

Flags: 1 formalization caveat

This module develops the incidence and discrete Fourier geometry of perpendicular bisectors in the affine plane `F × F` over fields of characteristic different from `2`, proves the weighted Vinh point–line incidence inequality, establishes the Hanson–Lund–Roche-Newton planar bisector energy bound, and deduces upper bounds for non-isotropic isosceles triples.

**Main declarations**

- **Perpendicular bisectors, line multiplicities, and bisector energy**:
- `PlanarDistance.perpendicularBisector`: the perpendicular bisector affine line of `a, b : F × F` in `FiniteFieldIncidence.AffineLine F`, with `perpendicularBisector_comm`, the division-free equality criterion `perpendicularBisector_eq_iff`, and the equidistance characterization `mem_perpendicularBisector_iff` (`(2 : F) ≠ 0`, `a ≠ b`).
- `PlanarDistance.bisectorMult`, `PlanarDistance.bisectorEnergy`: multiplicity of an affine line as the perpendicular bisector of non-isotropic pairs in `E ×ˢ E` and the quadruple bisector energy, together with `bisectorMult_le_card`, `sum_bisectorMult_le_sq`, and `bisectorEnergy_eq_sum_bisectorMult_sq`.
- **Weighted Vinh point–line incidence bound**:
- `PlanarDistance.abs_weightedPointLineIncidences_sub_le_vinh`, `PlanarDistance.weightedPointLineIncidences_le_vinh`: Cauchy–Schwarz discrepancy estimate for real-weighted point–line incidences over finite fields.
- **Hanson–Lund–Roche-Newton bisector energy bound**:
- `PlanarDistance.bisectorEnergy_le`, `PlanarDistance.bisectorEnergy_le_four_ten`: over any finite field `F` with `ringChar F ≠ 2`, every finite point set `E : Finset (F × F)` satisfies `bisectorEnergy E ≤ |E| ^ 4 / |F| ^ 2 + 5 * |F| * |E| ^ 2`.
- **Non-isotropic isosceles triples and concrete finite-field witnesses**:
- `PlanarDistance.isoscelesTriples`: count of ordered triples `(a, b₁, b₂) ∈ A × B × B` with `planarNormSq (a - b₁) = planarNormSq (a - b₂)` and `planarNormSq (b₁ - b₂) ≠ 0`, linked to bisector-weighted incidences via `isoscelesTriples_eq_weighted_bisector_incidences` and bounded in `isoscelesTriples_le_of_bisectorEnergy` and `isoscelesTriples_le_four_ten`.
- Concrete evaluations and sharpness witnesses over `ZMod 2`, `ZMod 3`, and `ZMod 5`.

**Literature-linked results**

- *theorem, close match* — Proves equidistance characterizations of perpendicular bisectors, weighted Vinh point–line incidence bounds, and bisector-energy and isosceles-triple inequalities. (37 declarations; Murphy, Petridis, Pham et al. 2022; Vinh 2011; Iosevich & Rudnev 2007)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Murphy, Petridis, Pham et al. 2022](https://doi.org/10.1112/jlms.12524), *On the pinned distances problem in positive characteristic*; [Vinh 2011](https://doi.org/10.1016/j.ejc.2011.06.008), *The Szemerédi–Trotter type theorem and the sum-product estimate in finite fields*; [Iosevich & Rudnev 2007](https://doi.org/10.1090/s0002-9947-07-04265-1), *Erdős distance problem in vector spaces over finite fields*


### Finite-Field Planar Circles, Distance Counts, and Two-Circle Intersections

`PaperLib.Combinatorics.PlanarDistance.Circle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarDistance/Circle.lean) · 75 public theorems · 7 definitions · 721 lines

This module develops foundational planar quadratic-form geometry and finite-field circle combinatorics on `F × F`, providing reusable primitives for finite-field distance problems, Fourier-analytic distance counts, and incidence geometry.

**Main declarations**

- **Planar dot product and quadratic norm** (`CommSemiring` / `CommRing`):
- `PlanarDistance.planarDot`, `PlanarDistance.planarNormSq`: the standard symmetric bilinear form `x.1 * y.1 + x.2 * y.2` and quadratic norm `x.1 ^ 2 + x.2 ^ 2` on `F × F`, with full bilinearity, polarization (`planarNormSq_add`, `planarNormSq_sub`), Lagrange's two-square identity (`planarDot_sq_add_cross_sq`), and radical-axis identity (`two_mul_planarDot_eq_of_planarNormSq_sub_eq`).
- **Circles, circle indicators, and distance-pair counts**:
- `PlanarDistance.planarCircle`, `PlanarDistance.planarCircleAt`, `PlanarDistance.planarCircleIndicator`, `PlanarDistance.planarDistPairs`, `PlanarDistance.planarDistCount`: origin-centered and shifted circles, complex-valued circle indicators, and bipartite distance-pair sets/counts with membership, translation, symmetry, monotonicity, and total-sum identities (`sum_planarDistCount_eq_mul`, `sum_planarCircleIndicator_sub_eq_planarDistCount`).
- **Exact circle cardinality over finite fields of odd characteristic**:
- `PlanarDistance.card_planarCircle_eq`, `PlanarDistance.card_planarCircle_eq_sub_quadraticChar`, `PlanarDistance.card_planarCircle_eq_of_ne_zero`, `PlanarDistance.sub_one_le_card_planarCircle_of_ne_zero`, `PlanarDistance.card_planarCircle_le_card_add_one`, `PlanarDistance.card_planarCircle_pos_of_ne_zero`, `PlanarDistance.planarCircle_zero_eq_singleton_of_not_isSquare_neg_one`, `PlanarDistance.card_planarCircle_zero_of_not_isSquare_neg_one`, `PlanarDistance.card_planarCircle_zero_of_isSquare_neg_one`: exact counts of solutions to `x.1 ^ 2 + x.2 ^ 2 = t` for nonzero and zero radii via `quadraticChar F (-1)`.
- **Two-circle intersection bounds and rhombus intersections**:
- `PlanarDistance.planarNormSq_sub_ne_zero_of_common_circle`, `PlanarDistance.eq_or_eq_or_eq_of_mem_planarCircleAt`, `PlanarDistance.planarCircleAt_inter_eq_empty_of_planarNormSq_sub_eq_zero`, `PlanarDistance.card_inter_planarCircleAt_le_two`, `PlanarDistance.planarCircleAt_inter_eq_pair_of_rhombus`, `PlanarDistance.card_inter_planarCircleAt_eq_two_of_rhombus`: any two distinct circles of the same nonzero radius over a field of characteristic `≠ 2` intersect in at most two points (and are disjoint when their centers differ by an isotropic vector), with exact two-point characterization for rhombi.
- **Concrete witnesses on `ZMod 3` and `ZMod 5`**:
- `PlanarDistance.card_planarCircle_one_zmod_five`, `PlanarDistance.card_planarCircle_zero_zmod_five`, `PlanarDistance.card_planarCircle_one_zmod_three`, `PlanarDistance.card_planarCircle_zero_zmod_three`, `PlanarDistance.card_inter_planarCircleAt_zmod_five`, `PlanarDistance.inter_planarCircleAt_isotropic_zmod_five`, `PlanarDistance.card_inter_planarCircleAt_zero_radius_zmod_five`: concrete circle counts, two-point and empty intersections, and a zero-radius sharpness witness.

**Literature-linked results**

- *theorem, close match* — Proves polarization, Lagrange's two-square identity, radical-axis collinearity, two-circle intersection bounds, and exact finite-field circle cardinalities. (75 declarations; Iosevich & Rudnev 2007; Chapman, Erdoğan, Hart et al. 2011)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Iosevich & Rudnev 2007](https://doi.org/10.1090/s0002-9947-07-04265-1), *Erdős distance problem in vector spaces over finite fields*; [Chapman, Erdoğan, Hart et al. 2011](https://doi.org/10.1007/s00209-011-0852-4), *Pinned distance sets, k-simplices, Wolff’s exponent in finite fields and sum-product estimates*


### Planar Discrete Fourier Analysis, Circle Gauss–Kloosterman Identities, and Distance Incidences

`PaperLib.Combinatorics.PlanarDistance.Fourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarDistance/Fourier.lean) · 39 public theorems · 2 definitions · 861 lines

This module develops normalized planar discrete Fourier analysis on `F × F`, establishes the exact Gauss–Kloosterman evaluation and Weil oscillation bound for the Fourier transform of finite-field circles, and derives the Iosevich–Rudnev / Shparlinski bipartite planar distance incidence bound.

**Main declarations**

- **Set indicators and normalized planar discrete Fourier transform** (`CommRing` with `Fintype`):
- `PlanarDistance.setIndicator`, `PlanarDistance.planarFourier`: complex-valued indicator functions of finite planar subsets and the normalized discrete Fourier transform `(q ^ 2)⁻¹ * ∑ x, f x * e (-planarDot x m)`, with linearity, zero-frequency evaluations, translation, conjugation, and `setIndicator_planarCircle`.
- `PlanarDistance.sum_addChar_planarDot_eq_ite`, `PlanarDistance.planarFourier_inversion`, `PlanarDistance.sum_planarFourier_mul_conj`, `PlanarDistance.sum_norm_planarFourier_sq`, `PlanarDistance.sum_norm_planarFourier_setIndicator_sq`: planar character orthogonality, Fourier inversion, and Plancherel / Parseval identities for primitive additive characters.
- **Quadratic Gauss sums and circle Fourier transform** (finite fields of odd characteristic):
- `PlanarDistance.sum_addChar_mul_sq_eq_gaussSum`, `PlanarDistance.sum_addChar_mul_sq_add_mul_eq_gaussSum`: exact evaluation of quadratic exponential sums with and without linear phase via the quadratic Gauss sum.
- `PlanarDistance.planarFourier_planarCircleIndicator_eq_gaussSum_sum`, `PlanarDistance.planarFourier_planarCircleIndicator_eq_kloostermanSum`: Hart–Iosevich–Koh–Rudnev / Koh–Sun exact circle Fourier formula expressing the non-principal part via a squared quadratic Gauss sum and a Kloosterman sum.
- `PlanarDistance.norm_planarFourier_planarCircleIndicator_sub_main_le_div`, `PlanarDistance.norm_planarFourier_planarCircleIndicator_sub_main_le`, `PlanarDistance.norm_planarFourier_planarCircleIndicator_le`, `PlanarDistance.norm_planarFourier_planarCircleIndicator_le_rpow`: uniform `2 * q ^ (-3/2)` oscillation bounds for nonzero quadratic radius across all frequencies (including `m = 0`), derived from Weil's Kloosterman bound (`AddChar.norm_kloostermanSum_le_two_mul_sqrt_card`) and `TauCeti.norm_gaussSum`.
- **Planar distance incidence bound and witnesses**:
- `PlanarDistance.planarDistCount_eq_fourier_sum`, `PlanarDistance.planarDistCount_sub_eq_fourier_sum`, `PlanarDistance.abs_planarDistCount_sub_le`: Fourier representation of bipartite distance counts and the Iosevich–Rudnev / Shparlinski discrepancy estimate `|planarDistCount t U V - |U||V|/q| ≤ 2 √q √(|U||V|)` for `t ≠ 0`.
- `PlanarDistance.planarFourier_planarCircleIndicator_zero_zmod_three`, `PlanarDistance.planarDistCount_univ_zmod_three`, `PlanarDistance.lt_norm_planarFourier_planarCircleIndicator_zero_zmod_thirteen`: concrete `ZMod 3` evaluations and a `ZMod 13` sharpness witness showing `j ≠ 0` cannot be omitted from the circle Fourier oscillation bound.

**Literature-linked results**

- *theorem, close match* — Proves Fourier inversion, Plancherel's identity, Gauss–Kloosterman evaluations and Weil oscillation bounds for planar circles, and Fourier-analytic planar distance incidence bounds. (39 declarations; Iosevich & Rudnev 2007; Chapman, Erdoğan, Hart et al. 2011)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Iosevich & Rudnev 2007](https://doi.org/10.1090/s0002-9947-07-04265-1), *Erdős distance problem in vector spaces over finite fields*; [Chapman, Erdoğan, Hart et al. 2011](https://doi.org/10.1007/s00209-011-0852-4), *Pinned distance sets, k-simplices, Wolff’s exponent in finite fields and sum-product estimates*


### Planar Non-Isotropic Isosceles Triple Bounds over Prime and Arbitrary Fields

`PaperLib.Combinatorics.PlanarDistance.IsoscelesEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarDistance/IsoscelesEnergy.lean) · 17 public theorems · 1 definitions · 759 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module records unconditional combinatorial base cases, a bridge from planar non-isotropic isosceles triples (`PlanarDistance.isoscelesTriples`) to nonzero-distance isosceles triples (`FiniteFieldIncidence.nonzeroIsoscelesTriples`), the canonical Murphy–Petridis–Pham–Rudnev–Stevens asymptotic prime-field bound derived as a `@[megatheorem_corollary]` from `FiniteFieldIncidence.exists_const_card_nonzeroIsoscelesTriples_zmod_le`, the arbitrary-field `K * |E| ^ (7 / 3)` `megatheorem` pillar subject to the positive-characteristic cutoff `|E| ≤ (ringChar F) ^ (4 / 3)`, and medium-regime inhabitation and sharpness counterexamples.

**Megatheorems (literature results taken as axioms)**

- `murphy_isoscelesTriples_arbitrary_field` — Murphy–Petridis–Pham–Rudnev–Stevens arbitrary-field isosceles triple bound [Murphy, Petridis, Pham et al. 2022; Iosevich & Rudnev 2007]

**Main declarations**

- **Unconditional combinatorial bounds, characteristic-`2` vanishing, and small-set base cases**:
- `PlanarDistance.isoscelesTriples_le_union`: monotonicity reduction `isoscelesTriples A B ≤ isoscelesTriples (A ∪ B) (A ∪ B)`.
- `PlanarDistance.isoscelesTriples_eq_zero_of_two_eq_zero`, `PlanarDistance.isoscelesTriples_eq_zero_of_char_two`: complete vanishing of `isoscelesTriples A B` over every commutative ring `F` with `(2 : F) = 0` or `ringChar F = 2`.
- `PlanarDistance.isoscelesTriples_le_card_mul_pred_mul_sub_two`, `PlanarDistance.isoscelesTriples_eq_zero_of_card_le_two`, `PlanarDistance.isoscelesTriples_le_six_of_card_eq_three`, `PlanarDistance.isoscelesTriples_equilateral_zmod_thirteen`, `PlanarDistance.isoscelesTriples_le_four_mul_rpow_of_card_le_three`: pairwise-distinct triple bound `|E| * (|E| - 1) * (|E| - 2)`, vanishing for `|E| ≤ 2`, sharp upper bound `6` at `|E| = 3`, and unconditional proof of `isoscelesTriples E E ≤ 4 * |E| ^ (7 / 3)` for `|E| ≤ 3`.
- **Zero-leg isotropic bridge under standard Lean axioms**:
- `PlanarDistance.card_filter_planarNormSq_eq_zero_and_eq_zero_le_two`: over any field `F` with `(2 : F) ≠ 0`, each pair `(b, c)` with `planarNormSq (b - c) ≠ 0` admits at most two points `a ∈ E` satisfying `planarNormSq (a - b) = 0 ∧ planarNormSq (a - c) = 0`.
- `PlanarDistance.isoscelesTriples_le_card_nonzeroIsoscelesTriples_add_two_mul_sq`: `isoscelesTriples E E ≤ (FiniteFieldIncidence.nonzeroIsoscelesTriples E).card + 2 * E.card ^ 2` over every field `F`.
- **Murphy–Petridis–Pham–Rudnev–Stevens prime-field corollaries and arbitrary-field pillar**:
- `PlanarDistance.murphy_isoscelesTriples_prime_le` (`@[megatheorem_corollary]`): asymptotic prime-field bound `∃ C > 0, isoscelesTriples E E ≤ C * (|E|^3 / p + p^(2/3) * |E|^(5/3) + p^(1/4) * |E|^2)` derived directly from `FiniteFieldIncidence.exists_const_card_nonzeroIsoscelesTriples_zmod_le`.
- `PlanarDistance.murphy_isoscelesTriples_prime_le_cube_div` (`@[megatheorem_corollary]`): cubic main-term bound `isoscelesTriples E E ≤ K * (|E| ^ 3 / p)` above `C₀ * p ^ (5 / 4) ≤ |E|` for every `C₀ > 0`.
- `PlanarDistance.murphy_isoscelesTriples_arbitrary_field` (`megatheorem`), `PlanarDistance.murphy_isoscelesTriples_charZero` (`@[megatheorem_corollary]`): universe-polymorphic `K * |E| ^ (7 / 3)` bound (`4 ≤ K`) over arbitrary fields with `ringChar F ≠ 0 → |E| ≤ (ringChar F) ^ (4 / 3)`, and its unrestricted characteristic-zero specialization.
- **Intended-domain inhabitation and positive-characteristic hypothesis sharpness**:
- `PlanarDistance.exists_prime_finset_mem_murphy_regime`: for every `C₀ > 0`, existence of a prime `p` and `E : Finset (ZMod p × ZMod p)` jointly satisfying `E.Nonempty`, `C₀ * p ^ (5 / 4) ≤ |E|`, and `|E| ≤ p ^ (4 / 3)`.
- `PlanarDistance.card_pow_three_mul_sub_one_sq_le_isoscelesTriples_univ`, `PlanarDistance.exists_prime_univ_isoscelesTriples_gt`, `PlanarDistance.not_exists_isoscelesTriples_le_rpow_without_char_bound`: full-plane lower bound `|F| ^ 3 * (|F| - 1) ^ 2 ≤ isoscelesTriples Finset.univ Finset.univ` for odd-characteristic finite fields and sharpness counterexamples refuting any uniform `K * |E| ^ (7 / 3)` bound when the positive-characteristic cutoff `|E| ≤ (ringChar F) ^ (4 / 3)` is omitted.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. States the Murphy–Petridis–Pham–Rudnev–Stevens upper bound on ordered non-isotropic planar isosceles triples over arbitrary fields below the positive-characteristic cardinality threshold. (1 declaration; Murphy, Petridis, Pham et al. 2022; Iosevich & Rudnev 2007)
- *theorem, close match* — Proves combinatorial base cases, prime-field asymptotic corollaries, characteristic-zero specializations, and positive-characteristic cutoff sharpness witnesses for planar non-isotropic isosceles triples. (17 declarations; Murphy, Petridis, Pham et al. 2022; Iosevich & Rudnev 2007; Bourgain, Katz & Tao 2004)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Murphy, Petridis, Pham et al. 2022](https://doi.org/10.1112/jlms.12524), *On the pinned distances problem in positive characteristic*; [Iosevich & Rudnev 2007](https://doi.org/10.1090/s0002-9947-07-04265-1), *Erdős distance problem in vector spaces over finite fields*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*


### Planar Orthogonal Groups, Rotations, Reflections, and Isotropic Fibers

`PaperLib.Combinatorics.PlanarDistance.Orthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarDistance/Orthogonal.lean) · 47 public theorems · 4 definitions · 829 lines

This module develops explicit matrix theory and finite-field counting for the `2 × 2` orthogonal group `Matrix.orthogonalGroup (Fin 2) R` in connection with `PlanarDistance.planarNormSq` and `PlanarDistance.planarCircle`.

**Main declarations**

- **2×2 rotation and reflection matrices** (`CommRing` / `IsDomain`):
- `PlanarDistance.rotMatrix`, `PlanarDistance.reflMatrix`: explicit `2 × 2` rotation and reflection matrices over a commutative ring, with `_def`, entry `@[simp, grind =]` lemmas, determinants (`det_rotMatrix`, `det_reflMatrix`), orthogonal-group membership characterizations (`rotMatrix_mem_orthogonalGroup_iff`, `reflMatrix_mem_orthogonalGroup_iff`), and quadratic-form scaling (`mulVec_rotMatrix_dotProduct_self`, `mulVec_reflMatrix_dotProduct_self`).
- `PlanarDistance.dotProduct_self_eq_planarNormSq`, `PlanarDistance.planarNormSq_finTwoArrowEquiv`: bridges between `v ⬝ᵥ v` on `Fin 2 → R`, `finTwoArrowEquiv R`, and `PlanarDistance.planarNormSq`.
- `PlanarDistance.eq_rotMatrix_or_reflMatrix_of_mem_orthogonalGroup`, `PlanarDistance.rotMatrix_ne_reflMatrix_of_norm_eq_one`, `PlanarDistance.orthogonalGroupFinTwoEquiv`: complete classification of `2 × 2` orthogonal matrices over an integral domain and explicit bijection onto `Bool × {p : R × R // planarNormSq p = 1}` when `2 ≠ 0`.
- `PlanarDistance.instDecidablePredMemOrthogonalGroup`: decidable membership in `Matrix.orthogonalGroup n R` when `[DecidableEq R]`, enabling `Fintype` and `Finset.univ`.
- **Finite-field orthogonal group cardinality and mod-4 criterion**:
- `PlanarDistance.natCard_orthogonalGroup_fin_two_eq`, `PlanarDistance.card_orthogonalGroup_fin_two_eq`: exact formula `|O(2, F)| = 2 * (|F| - quadraticChar F (-1))` in odd characteristic.
- `PlanarDistance.ringChar_ne_two_of_not_isSquare_neg_one`, `PlanarDistance.natCard_orthogonalGroup_fin_two_of_not_isSquare_neg_one`, `PlanarDistance.card_orthogonalGroup_fin_two_of_not_isSquare_neg_one`: cardinality `2 * (|F| + 1)` whenever `-1` is not a square in `F`.
- `PlanarDistance.ringChar_ne_two_of_card_mod_four_eq_three`, `PlanarDistance.not_isSquare_neg_one_of_card_mod_four_eq_three`, `PlanarDistance.natCard_orthogonalGroup_fin_two_of_mod_four_eq_three`, `PlanarDistance.card_orthogonalGroup_fin_two_of_mod_four_eq_three`: order-4 unit proof that `|F| ≡ 3 (mod 4)` implies `-1` is a nonsquare and `|O(2, F)| = 2 * (|F| + 1)`.
- **Sums of two squares and non-isotropic two-element fibers**:
- `PlanarDistance.exists_sq_add_sq_eq`: every element of a finite field is a sum of two squares.
- `PlanarDistance.orthogonalGroup_mulVec_eq_iff`, `PlanarDistance.natCard_orthogonalGroup_mulVec_eq`, `PlanarDistance.card_filter_orthogonalGroup_mulVec_eq`: over a field of characteristic `≠ 2`, for non-isotropic vectors `v, w : Fin 2 → F` with `v ⬝ᵥ v = w ⬝ᵥ w ≠ 0`, the fiber `{θ ∈ O(2, F) | θ *ᵥ v = w}` consists of exactly two distinct matrices (one rotation and one reflection).
- **Concrete witnesses on `ZMod 3` and `ZMod 5`**:
- `PlanarDistance.card_orthogonalGroup_fin_two_zmod_three`, `PlanarDistance.card_orthogonalGroup_fin_two_zmod_five`, `PlanarDistance.natCard_orthogonalGroup_mulVec_zmod_three`, `PlanarDistance.not_exists_orthogonalGroup_mulVec_of_dotProduct_ne_zmod_three`.

**Literature-linked results**

- *theorem, close match* — Proves determinant, norm-preservation, group-order, transitive circle action, and isotropic-fiber identities for planar orthogonal transformations over finite fields. (47 declarations; Iosevich & Rudnev 2007; Vinh 2011)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Iosevich & Rudnev 2007](https://doi.org/10.1090/s0002-9947-07-04265-1), *Erdős distance problem in vector spaces over finite fields*; [Vinh 2011](https://doi.org/10.1016/j.ejc.2011.06.008), *The Szemerédi–Trotter type theorem and the sum-product estimate in finite fields*


### Zygmund Circle Extension and Spherical Average Restriction

`PaperLib.Combinatorics.PlanarDistance.Restriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarDistance/Restriction.lean) · 8 public theorems · 0 definitions · 504 lines

This module establishes the finite-field analogue of Zygmund's `L^2 → L^4` circle extension estimate over finite fields of odd characteristic and derives, by duality and Hölder's `(4/3, 4)` inequality, the Chapman–Erdoğan–Hart–Iosevich–Koh `L^{4/3} → L^2` circle restriction and spherical average bounds for planar functions and finite point sets.

**Main declarations**

- **Zygmund `L^4` circle extension bound**:
- `PlanarDistance.sum_norm_circleExtension_pow_four_le`: for `ringChar F ≠ 2`, primitive `e : AddChar F ℂ`, nonzero quadratic radius `t ≠ 0`, and any `h : F × F → ℂ`, `∑ x, ‖∑ η ∈ planarCircle t, h η * e (-planarDot x η)‖ ^ 4 ≤` `3 * |F| ^ 2 * (∑ η ∈ planarCircle t, ‖h η‖ ^ 2) ^ 2`.
- **Spherical average and `L^{4/3} → L^2` circle restriction**:
- `PlanarDistance.sum_norm_planarFourier_sq_planarCircle_le`: for `ringChar F ≠ 2`, primitive `e : AddChar F ℂ`, `f : F × F → ℂ`, and `t ≠ 0`, `∑ η ∈ planarCircle t, ‖planarFourier e f η‖ ^ 2 ≤` `√3 / |F| ^ 3 * (∑ x, ‖f x‖ ^ (4 / 3)) ^ (3 / 2)`.
- `PlanarDistance.sum_norm_planarFourier_setIndicator_sq_planarCircle_le`, `PlanarDistance.sup_sum_norm_planarFourier_setIndicator_sq_planarCircle_le`: specialization to characteristic functions `setIndicator E` giving `√3 * |E| ^ (3 / 2) / |F| ^ 3` at each `t ≠ 0` and uniformly across `Finset.univ.erase 0`.
- **Concrete evaluations and zero-radius sharpness on `ZMod 5`**:
- `PlanarDistance.sum_norm_planarFourier_horizontalLine_sq_planarCircle_one_zmod_five`, `PlanarDistance.exists_isPrimitive_planarFourier_planarCircle_one_zmod_five`: exact `2 / 25` unit-circle Fourier energy and joint non-vacuity witness for the horizontal line in `ZMod 5 × ZMod 5`.
- `PlanarDistance.sum_norm_planarFourier_isotropicLine_sq_planarCircle_zero_zmod_five`, `PlanarDistance.lt_sum_norm_planarFourier_isotropicLine_sq_planarCircle_zero_zmod_five`: exact `1 / 5` zero-circle Fourier energy for the isotropic line `{(0, 0), (1, 2), (2, 4), (3, 1), (4, 3)}` over `ZMod 5`, strictly exceeding `√3 * |E| ^ (3 / 2) / 5 ^ 3 = √15 / 25` and proving `t ≠ 0` cannot be omitted.

**Literature-linked results**

- *theorem, close match* — Proves the finite-field Zygmund L2-to-L4 circle extension inequality, dual spherical-average restriction bounds for planar point sets, and finite-field sharpness witnesses. (8 declarations; Chapman, Erdoğan, Hart et al. 2011; Zygmund 1974; Iosevich & Rudnev 2007)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Chapman, Erdoğan, Hart et al. 2011](https://doi.org/10.1007/s00209-011-0852-4), *Pinned distance sets, k-simplices, Wolff’s exponent in finite fields and sum-product estimates*; [Zygmund 1974](https://doi.org/10.4064/sm-50-2-189-201), *On Fourier coefficients and transforms of functions of two variables*; [Iosevich & Rudnev 2007](https://doi.org/10.1090/s0002-9947-07-04265-1), *Erdős distance problem in vector spaces over finite fields*


