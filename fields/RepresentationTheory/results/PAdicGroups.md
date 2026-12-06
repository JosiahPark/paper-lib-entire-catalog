# P Adic Groups

Area `PaperLib.RepresentationTheory.PAdicGroups` of DeepMind's PaperLib: 3 modules, 204 public theorems, 108 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CauchySchurEuler` | 53 | Concrete Cauchy–Littlewood Identities and Unramified Local Rankin–Selberg Euler Factors |
| `SphericalVectorUnique` | 84 | Unramified Spherical Vector Uniqueness, Satake Polynomials, and Casselman C-Functions |
| `UnitaryMotiveFactor` | 67 | Gross–Harris Local and Global Unitary Motive Factors |

### Concrete Cauchy–Littlewood Identities and Unramified Local Rankin–Selberg Euler Factors

`PaperLib.RepresentationTheory.PAdicGroups.CauchySchurEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PAdicGroups/CauchySchurEuler.lean) · 53 public theorems · 46 definitions · 1,495 lines

Flags: 1 formalization caveat

Algebraic and real-analytic theory of unramified local Rankin–Selberg Euler factors, Schur polynomials, Cauchy–Littlewood symmetric-function series, and spherical Whittaker zeta integrals:

1. **Satake tensor Euler factors**: `eulerInvFactor`, `eulerFactor`, `centralCharProd`, `centralInvFactor`, and `mirabolicEulerFactor`, with Weyl invariance, twists, contragredients, isobaric multiplicativity, and decomposition into `ζ_{F,v}(s) L_v(s, π, Ad)`.
2. **Schur polynomials and `HasSum` / `Summable` Cauchy–Littlewood series**: `completeHomog`, `schurRankOne`, `schurRankTwo`, `schurRankThree`, Jacobi–Trudi formulas, strip convergence, and `HasSum` evaluations for `GL_n × GL_1`, `GL_3 × GL_1`, `GL_2 × GL_2`, `GL_3 × GL_2`, and shifts.
3. **Whittaker evaluation, ground realizations, and sharpness**: Borel Haar cancellation, `Z_v^♮(s) = 1`, realizations at `q = 2, 3, 5`, divergence, central defect, and positivity.

**Public declarations** (extracted from source; the module docstring lists none)

`pairTuple`, `tripleTuple`, `pairTuple_eval`, `tripleTuple_eval`, `eulerInvFactor`, `eulerFactor`, `centralCharProd`, `centralInvFactor`, `mirabolicEulerFactor`, `contragredientTuple`, `twistTuple`, `isobaricSumTuple`, `localZetaInvFactor`, `localZetaFactor`, `adjointInvFactor`, `adjointEulerFactor`, `eulerInvFactor_zero`, `eulerFactor_zero`, `centralInvFactor_zero`, `eulerFactor_mul_inv_eq_one`, `eulerFactor_comm`, `eulerFactor_perm`, `mirabolicEulerFactor_perm`, `eulerFactor_twist_bilateral`, `contragredientTuple_properties`, `eulerFactor_isobaric_left`, `eulerFactor_isobaric_right`, `eulerFactor_contragredient_decomp`, `homogPrefix`, `completeHomog`, `schurRankOne`, `homogRankTwo`, `schurRankTwo`, `jtTwoRow`, `schurRankThree`, `completeHomog_zero`, `schurRankOne_recurrence`, `homogRankTwo_recurrence`, `completeHomog_fin_two_eq`, `homogRankTwo_weyl_and_swap` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Concrete Cauchy–Littlewood Identities and Unramified Local Rankin–Selberg Euler Factors. (53 declarations; Satake 1963; Zelevinsky 1980)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Zelevinsky 1980](https://doi.org/10.24033/asens.1379), *Induced representations of reductive p-adic groups. II. On irreducible representations of GL(n)*


### Unramified Spherical Vector Uniqueness, Satake Polynomials, and Casselman C-Functions

`PaperLib.RepresentationTheory.PAdicGroups.SphericalVectorUnique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PAdicGroups/SphericalVectorUnique.lean) · 84 public theorems · 44 definitions · 1,349 lines

Flags: 1 formalization caveat

This module develops the algebraic theory of unramified spherical vectors in principal series representations, reciprocal Satake polynomials and their Weyl-orbit uniqueness, symmetric spherical Hecke eigenvalues, normalized Borel modulus twists, and the Casselman-Macdonald regular Weyl-orbit c-function identities following W. Casselman (1980, Compositio Mathematica 40, 387-406, Proposition 2.4 and Theorem 3.1), I. N. Bernstein and A. V. Zelevinsky (1977, Annales Scientifiques de l'Ecole Normale Superieure (4) 10, 441-472), I. Satake (1963), and I. G. Macdonald (1971).

**Public declarations** (extracted from source; the module docstring lists none)

`iwasawaInter`, `mem_iwasawaInter`, `iwasawaInter_le_left`, `iwasawaInter_le_right`, `IsIwasawaFactor`, `isIwasawaFactor_top_right`, `inv_mul_mem_iwasawaInter`, `iwasawa_reverse_factor`, `IsUnramifiedOn`, `isUnramifiedOn_one`, `iwasawa_char_unique`, `IsSphericalFunc`, `isSphericalFunc_zero`, `isSphericalFunc_add`, `isSphericalFunc_smul`, `sphericalFunc_apply_mul`, `sphericalFunc_ext_one`, `eval_one_eq_zero_ramified`, `sphericalFunc_eq_zero_ramified`, `sphericalSubmodule`, `mem_sphericalSubmodule`, `sphericalSubmodule_eq_bot`, `normalizedSpherical`, `normalizedSpherical_mul`, `normalizedSpherical_one`, `isSphericalFunc_normalized`, `mem_spherical_normalized`, `eq_smul_normalizedSpherical`, `sphericalEvalEquiv`, `sphericalEvalEquiv_apply`, `sphericalEvalEquiv_symm_one`, `unramified_iff_nontrivial`, `latticeTorusChar`, `latticeTorusChar_apply`, `isUnramifiedOn_latticeComp`, `WeylOrbitRel`, `weylOrbitRel_refl`, `weylOrbitRel_symm`, `weylOrbitRel_trans`, `satakePoly` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Unramified Spherical Vector Uniqueness, Satake Polynomials, and Casselman C-Functions. (84 declarations; Satake 1963; Zelevinsky 1980)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Zelevinsky 1980](https://doi.org/10.24033/asens.1379), *Induced representations of reductive p-adic groups. II. On irreducible representations of GL(n)*


### Gross–Harris Local and Global Unitary Motive Factors

`PaperLib.RepresentationTheory.PAdicGroups.UnitaryMotiveFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PAdicGroups/UnitaryMotiveFactor.lean) · 67 public theorems · 18 definitions · 1,409 lines

Flags: 5 formalization caveats

This module develops the arithmetic, combinatorial, and analytic theory of the Gross–Harris unitary motive factor of an unramified unitary group of rank `m`:

1. **Local Tate-Twisted Euler Factors and Gross's Unitary Motive Factor**: `IsUnramifiedSign`, `localTateFactor`, `unitaryMotiveFactor`, `shiftedLocalTateFactor`, and `shiftedUnitaryMotiveFactor` (`2 ≤ q`, `ε ∈ {-1, 1}`), with `[1/2, 3/2]` denominator bounds, strict positivity, rank recurrence, sandwich bounds, and split/inert monotonicity dichotomies.
2. **Even/Odd Weight Parity Dichotomy, Dedekind Factorization, and Base-Change Ratio**: `localZetaFactor`, `localQuadLFactor`, `evenZetaSubproduct`, and `oddQuadLSubproduct`, proving parity splitting, split and inert quadratic Dedekind factorizations, and base-change ratios.
3. **Canonical Bruhat–Tits Hyperspecial Tamagawa Volume and Finite Reductive Group Counts**: `reductiveResidueOrder` and `tamagawaHyperspecialVol` (`|G(𝔽_q)| / q^{m^2}`), proving the product formula, `(0, 1 + 1 / q] ⊂ (0, 2)` bounds, exact reciprocity with `unitaryMotiveFactor`, `Matrix.GeneralLinearGroup (Fin m) (ZMod p)` agreement, and concrete inert unitary group counts.
4. **Global Euler-Product Convergence Outside `S` and Gross's `j = 1` Divergence Dichotomy**: `higherTwistMotiveCore`, `globalShiftedPartialTateL`, `globalShiftedMotiveProduct`, `globalPartialTateL`, and `globalHigherTwistCore`, proving `Summable` log-series, `HasProd` convergence, finite-product commutation, prime-filtration limits, and split `j = 1` divergence.
5. **Closed Ground Evaluations and Sharpness Counterexamples**: Closed rational evaluations for `m = 1..4` and `q = 2, 3, 5`, plus `q = 1` and parity sharpness.

**Public declarations** (extracted from source; the module docstring lists none)

`IsUnramifiedSign`, `isUnramifiedSign_one`, `isUnramifiedSign_neg_one`, `not_isUnramifiedSign_zero`, `sign_sq_and_abs_pow`, `localTateFactor`, `unitaryMotiveFactor`, `shiftedLocalTateFactor`, `shiftedUnitaryMotiveFactor`, `unitaryMotiveFactor_zero`, `shiftedUnitaryMotiveFactor_zero_rank`, `unitaryMotiveFactor_one`, `shiftedLocalTateFactor_at_zero`, `shiftedUnitaryMotiveFactor_at_zero`, `euler_denom_bounds`, `localTateFactor_pos`, `unitaryMotiveFactor_pos`, `unitaryMotiveFactor_succ`, `localTateFactor_inert_split_bounds`, `unitaryMotiveFactor_sandwich`, `one_lt_localTateFactor_split`, `unitaryMotiveFactor_split_strictMono`, `one_lt_unitaryMotiveFactor_split`, `localTateFactor_split_strictAnti_q`, `unitaryMotiveFactor_split_anti_q`, `localTateFactor_inert_q_dichotomy`, `unitaryMotiveFactor_inert_oscillates`, `unitaryMotiveFactor_inert_lt_split`, `localZetaFactor`, `localQuadLFactor`, `evenZetaSubproduct`, `oddQuadLSubproduct`, `localTateFactor_even_eq_zeta`, `localTateFactor_even_inert_eq_split`, `localTateFactor_odd_eq_quadL`, `localTateFactor_odd_dichotomy`, `unitaryMotiveFactor_parity_split`, `dedekind_zeta_split`, `dedekind_zeta_inert`, `unitaryMotiveFactor_inert_mul_split` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Gross–Harris Local and Global Unitary Motive Factors. (67 declarations; Gan & Ichino 2016; Beuzart-Plessis 2015)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Gan & Ichino 2016](https://doi.org/10.1007/s00222-016-0662-8), *The Gross–Prasad conjecture and local theta correspondence*; [Beuzart-Plessis 2015](https://doi.org/10.1112/s0010437x14007891), *Endoscopie et conjecture locale raffinée de Gan–Gross–Prasad pour les groupes unitaires*


