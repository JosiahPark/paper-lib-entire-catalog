# Projective Foliation

Area `PaperLib.AlgebraicGeometry.ProjectiveFoliation` of DeepMind's PaperLib: 1 modules, 38 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TangentialJets` | 38 | Tangential 1-Jets and Polynomial Tangential 2-Jets Along Affine Plane Curves |

### Tangential 1-Jets and Polynomial Tangential 2-Jets Along Affine Plane Curves

`PaperLib.AlgebraicGeometry.ProjectiveFoliation.TangentialJets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveFoliation/TangentialJets.lean) · 38 public theorems · 4 definitions · 467 lines

In Lean with standard axioms, algebraic tangential `1`-jets and polynomial tangential `2`-jets for pairs of bivariate polynomials `F, G ∈ R[X, Y]` (`MvPolynomial (Fin 2) R` with coordinates `X = X 0` and `Y = X 1`) over any commutative ring `R`:

1. **Tangential `1`-jets and `2`-jets (`MvPolynomial`)**: polynomial lifts `tangentialOneJetPoly` and `tangentialTwoJetPoly`, point evaluations `tangentialOneJet` and `tangentialTwoJet`, explicit partial-derivative formulas, skew-symmetry and constant/zero annihilation rules, linearity in the second argument, and base-change compatibility along arbitrary ring homomorphisms `φ : R →+* S`.
2. **Closed-form formulas for `G = L * C ^ 2` (`MvPolynomial`)**:
- at zeroes `eval p C = 0`, vanishing of `pderiv i (L * C ^ 2)` and `tangentialOneJet`, together with the quadratic factorization `tangentialTwoJet F (L * C ^ 2) p = 2 * eval p (pderiv 1 F) * eval p L * tangentialOneJet F C p ^ 2`;
- along slope-`-1` tangent lines (`pderiv 0 L = pderiv 1 L`, `pderiv 0 (pderiv 0 L) - 2 * pderiv 1 (pderiv 0 L) + pderiv 1 (pderiv 1 L) = 0`, `eval p L = 0`, `eval p (pderiv 0 F) = eval p (pderiv 1 F)`), vanishing of `tangentialOneJet` and the closed-form formula for `tangentialTwoJet F (L * C ^ 2) p`, accompanied by partial- derivative identities for parallel slope-`-1` line pairs `(X 0 + X 1) * (X 0 + X 1 + C b)`.
3. **Benchmark witnesses over `ℤ` (`MvPolynomial`)**: simple tangency (`tangentialOneJet = 0`, `tangentialTwoJet = 2` for `X 1 - X 0 ^ 2` and `tangentialTwoJet = -2` for `X 0 ^ 2 - X 1`) versus inflectional contact (`tangentialOneJet = 0`, `tangentialTwoJet = 0` for `X 1 - X 0 ^ 3`) with `G = X 1` at the origin `0 : Fin 2 → ℤ`.

**Main declarations**

- `MvPolynomial.tangentialOneJetPoly`, `MvPolynomial.tangentialOneJetPoly_def`, `MvPolynomial.tangentialOneJet`, `MvPolynomial.tangentialOneJet_def`, `MvPolynomial.eval_tangentialOneJetPoly`, `MvPolynomial.tangentialOneJet_self`, `MvPolynomial.tangentialOneJet_swap`, `MvPolynomial.tangentialOneJet_C_right`, `MvPolynomial.tangentialOneJet_C_left`, `MvPolynomial.tangentialOneJet_zero_right`, `MvPolynomial.tangentialOneJet_zero_left`, `MvPolynomial.tangentialOneJet_add_right`, `MvPolynomial.tangentialOneJet_sub_right`, `MvPolynomial.tangentialOneJet_neg_right`, `MvPolynomial.tangentialOneJet_mul_right`, `MvPolynomial.tangentialOneJetPoly_map`, `MvPolynomial.tangentialOneJet_map`.
- `MvPolynomial.tangentialTwoJetPoly`, `MvPolynomial.tangentialTwoJetPoly_def`, `MvPolynomial.tangentialTwoJet`, `MvPolynomial.tangentialTwoJet_def`, `MvPolynomial.eval_tangentialTwoJetPoly`, `MvPolynomial.tangentialTwoJet_self`, `MvPolynomial.tangentialTwoJet_C_right`, `MvPolynomial.tangentialTwoJet_C_left`, `MvPolynomial.tangentialTwoJet_zero_right`, `MvPolynomial.tangentialTwoJet_zero_left`, `MvPolynomial.tangentialTwoJet_add_right`, `MvPolynomial.tangentialTwoJet_sub_right`, `MvPolynomial.tangentialTwoJet_neg_right`, `MvPolynomial.tangentialTwoJetPoly_map`, `MvPolynomial.tangentialTwoJet_map`.
- `MvPolynomial.eval_pderiv_mul_sq_of_eval_eq_zero`, `MvPolynomial.tangentialOneJet_mul_sq_of_eval_eq_zero`, `MvPolynomial.tangentialTwoJet_mul_sq_of_eval_eq_zero`, `MvPolynomial.tangentialOneJet_mul_sq_of_slopeNegOne`, `MvPolynomial.tangentialTwoJet_mul_sq_of_slopeNegOne`, `MvPolynomial.pderiv_zero_eq_pderiv_one_parallelSlopeNegOne`, `MvPolynomial.second_diff_parallelSlopeNegOne_eq_zero`.
- `MvPolynomial.tangentialJets_parabola_origin_int`, `MvPolynomial.tangentialJets_neg_parabola_origin_int`, `MvPolynomial.tangentialJets_cubic_origin_int`.

**Sources**: [Jouanolou 1979](https://doi.org/10.1007/bfb0063393), *Équations de Pfaff algébriques*; [Brunella 2015](https://doi.org/10.1007/978-3-319-14310-1), *Birational Geometry of Foliations*; [Sad 1999](https://doi.org/10.5802/afst.948), *Regular foliations along curves*; [Camacho & Sad 1982](https://doi.org/10.2307/2007013), *Invariant Varieties Through Singularities of Holomorphic Vector Fields*


