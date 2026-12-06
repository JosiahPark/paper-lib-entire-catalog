# Hilbert Scheme

Area `PaperLib.AlgebraicGeometry.HilbertScheme` of DeepMind's PaperLib: 14 modules, 437 public theorems, 148 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineScheme` | 66 | The Affine Hilbert Scheme of Points, Universal Family, and Extreme Ranks |
| `GeneralizedLieHilbert/Basic` | 30 | Generalized Lie Hilbert Schemes, Idealic Maps, and Sign-Invariant Plane Ideals |
| `GeneralizedLieHilbert/ClassicalNormalForm` | 43 | Classical Principal Nilpotents, Slices, and `sl_3` Non-Cyclic Witness |
| `GeneralizedLieHilbert/SoEvenNilpotent` | 16 | Type `D_n` Principal Nilpotent and Extra Centralizer Generator |
| `GenericInitial` | 13 | Ascending DegRevLex Generic Initial Ideals, Hyperplane Quotients, and Adjugate Specialization |
| `GreenRestriction` | 40 | Green's Hyperplane Restriction Theorem and Dual-Lower Bounds |
| `MacaulayBound/Basic` | 6 | Macaulay's Hilbert Function Bound for Homogeneous Ideals |
| `MacaulayBound/Compression` | 1 | Bruns--Herzog Coordinate Compression for Macaulay's Combinatorial Bound |
| `MacaulayBound/LexSegment` | 19 | Lexicographic Exponent Segments and Downward-Shadow Extensions |
| `MacaulayCascade` | 51 | Macaulay Cascades, Kruskal--Katona Shadows, and Gotzmann Polynomials |
| `MacaulayLower` | 26 | Lower Green and Dual-Lower Macaulay Operators and Strongly Stable Sets |
| `PunctualPlane` | 51 | Punctual Hilbert Scheme of the Affine Plane |
| `SubmoduleIdeal` | 36 | Ideal-Multiplication Content Loci and Quotient Algebras on Grassmannians |
| `TangentSpace` | 39 | Infinitesimal Square-Zero Deformations and Zariski Tangent Spaces of Hilbert Functors |

### The Affine Hilbert Scheme of Points, Universal Family, and Extreme Ranks

`PaperLib.AlgebraicGeometry.HilbertScheme.AffineScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/AffineScheme.lean) · 66 public theorems · 27 definitions · 1,025 lines

For a commutative `R`-algebra `S` in the same universe and `k : ℕ`, gluing `Module.Grassmannian.hilbIdealLocus` across affine opens of `Module.Grassmannian.scheme R S k` cuts out the **affine Hilbert scheme of `k` points** `Module.Grassmannian.hilbScheme R S k`.

**Main declarations**

- `Module.Grassmannian.schemeHilbIdealLocus`, `Module.Grassmannian.hilbScheme`, `Module.Grassmannian.hilbToGrassmannian`, `Module.Grassmannian.hilbToSpec`, `Module.Grassmannian.schemeHilbIdealLocusHomEquiv`, `Module.Grassmannian.hilbSchemeIdealEquiv`
- `Module.Grassmannian.isSeparated_hilbToSpec`, `Module.Grassmannian.isProper_hilbToSpec`
- `Module.Grassmannian.hilbFamily`, `Module.Grassmannian.hilbFamilyHom`, `Module.Grassmannian.hilbFamilyι`, `Module.Grassmannian.hilbFamilyToAmbient`, `Module.Grassmannian.toHilbFamily`, `Module.Grassmannian.isPullback_hilbFamilyHom`, `Module.Grassmannian.finrank_hilbFamilyHom`
- `Module.Grassmannian.schemeHilbIdealLocus_zero`, `Module.Grassmannian.hilbZeroIsoGrassmannian`, `Module.Grassmannian.hilbZeroIsoSpec`
- `Module.Grassmannian.augPoint`, `Module.Grassmannian.bijective_algebraMap_quotient_hilbIdeal`, `Module.Grassmannian.quotHilbIdealOneAlgEquiv`, `Module.Grassmannian.rankOneHilbPointEquiv`, `Module.Grassmannian.specToHilbOne`, `Module.Grassmannian.hilbOneToSpec`, `Module.Grassmannian.hilbOneIsoSpec`, `Module.Grassmannian.hilbOneOverIsoSpec`
- `Module.Grassmannian.intPolyCoeffOnePoint`, `Module.Grassmannian.schemeHilbIdealLocus_int_polynomial_one_ne_bot`, `Module.Grassmannian.not_isIso_hilbToGrassmannian_int_polynomial_one`, `Module.Grassmannian.isIso_hilbToGrassmannian_int_one`

**Sources**: [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Nakajima 1999](https://doi.org/10.1090/ulect/018), *Lectures on Hilbert Schemes of Points on Surfaces*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Fogarty 1968](https://doi.org/10.2307/2373541), *Algebraic Families on an Algebraic Surface*


### Generalized Lie Hilbert Schemes, Idealic Maps, and Sign-Invariant Plane Ideals

`PaperLib.AlgebraicGeometry.HilbertScheme.GeneralizedLieHilbert.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/GeneralizedLieHilbert/Basic.lean) · 30 public theorems · 12 definitions · 581 lines

This module develops the foundational definitions for generalized punctual Hilbert schemes `Hilb(g)` attached to a Lie algebra `L` of rank `r` with a group action `G`, their zero-fibers, regular parts, cyclic loci, conjugation-invariant idealic maps, and sign-invariant colength-`n` ideals in `K[x, y]`, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.LieHilbertQuotient`, `PaperLib.AlgebraicGeometry.lieHilbertQuotientMk`, `PaperLib.AlgebraicGeometry.GeneralizedLieHilbertScheme`, `PaperLib.AlgebraicGeometry.GeneralizedLieHilbertZeroFiber`, `PaperLib.AlgebraicGeometry.GeneralizedLieHilbertRegularPart`: the orbit quotient `(L × L) / G` and the subsets corresponding to regular commuting pairs, the zero-fiber, and pairs with a regular coordinate.
- `PaperLib.AlgebraicGeometry.IsCyclicLiePair`, `PaperLib.AlgebraicGeometry.GeneralizedLieHilbertCyclicPart`: commuting Lie algebra pairs admitting a cyclic vector under a matrix representation `ρ`.
- `PaperLib.AlgebraicGeometry.idealicMap`, `PaperLib.AlgebraicGeometry.negPlaneInvolution`, `PaperLib.AlgebraicGeometry.IsSignInvariantPlaneIdeal`: the annihilator ideal map on commuting matrix pairs, its invariance under `GL_m` conjugation, the sign involution `(x, y) ↦ (-x, -y)`, and colength-`n` ideals in `K[x, y]` stable under it.

**Sources**: [Slodowy 1980](https://doi.org/10.1007/bfb0090294), *Simple Singularities and Simple Algebraic Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Nakajima 1999](https://doi.org/10.1090/ulect/018), *Lectures on Hilbert Schemes of Points on Surfaces*; [Kostant 1959](https://doi.org/10.2307/2372999), *The Principal Three-Dimensional Subgroup and the Betti Numbers of a Complex Simple Lie Group*; [Kostant 1963](https://doi.org/10.2307/2373130), *Lie Group Representations on Polynomial Rings*


### Classical Principal Nilpotents, Slices, and `sl_3` Non-Cyclic Witness

`PaperLib.AlgebraicGeometry.HilbertScheme.GeneralizedLieHilbert.ClassicalNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/GeneralizedLieHilbert/ClassicalNormalForm.lean) · 43 public theorems · 13 definitions · 1,080 lines

This module constructs the explicit principal nilpotent elements and Kostant slices in classical Lie algebras of types `A_{n-1}` (`sl_n`), `B_n` (`so_{2n+1}`), and `C_n` (`sp_{2n}`), establishes their bilinear skew-symmetry, tracelessness, nilpotency indices, and cyclic vectors for `(f, 0)` in types `B_n` and `C_n`, and provides an explicit regular zero-fiber commuting pair in `sl_3` admitting no cyclic vector, all proved under standard Lean axioms.

**Main definitions**

- `AlgebraicGeometry.slPrincipalNilpotent`, `AlgebraicGeometry.slPrincipalSlice`: type `A_{n-1}` principal nilpotent and traceless companion slice.
- `AlgebraicGeometry.antiDiagForm`, `AlgebraicGeometry.soOddPrincipalNilpotent`: anti-diagonal symmetric bilinear form and type `B_n` principal nilpotent in `so_{2n+1}`.
- `AlgebraicGeometry.stdSymplecticFormMatrix`, `AlgebraicGeometry.spPrincipalNilpotent`: standard `2n × 2n` skew-symmetric symplectic matrix over an arbitrary ring `R` (with compatibility alias `AlgebraicGeometry.stdSymplecticForm` and real comparison lemma `AlgebraicGeometry.dotProduct_stdSymplecticFormMatrix_mulVec_eq_siegel` linking it with `SiegelGeometry.stdSymplecticForm`) and type `C_n` principal nilpotent in `sp_{2n}`.
- `AlgebraicGeometry.sl3NonCyclicWitnessA`, `AlgebraicGeometry.sl3NonCyclicWitnessB`: matrix units `(E_{0, 1}, E_{0, 2})` forming a non-cyclic regular zero-fiber pair in `sl_3`.

**Sources**: [Slodowy 1980](https://doi.org/10.1007/bfb0090294), *Simple Singularities and Simple Algebraic Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Kostant 1959](https://doi.org/10.2307/2372999), *The Principal Three-Dimensional Subgroup and the Betti Numbers of a Complex Simple Lie Group*; [Kostant 1963](https://doi.org/10.2307/2373130), *Lie Group Representations on Polynomial Rings*


### Type `D_n` Principal Nilpotent and Extra Centralizer Generator

`PaperLib.AlgebraicGeometry.HilbertScheme.GeneralizedLieHilbert.SoEvenNilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/GeneralizedLieHilbert/SoEvenNilpotent.lean) · 16 public theorems · 2 definitions · 776 lines

This module constructs the type `D_n` (`so_{2n}`) principal nilpotent element `f` and its extra centralizer generator `S` with respect to the anti-diagonal symmetric bilinear form `J_{2n}`, proves that both lie in `so_{2n}` and are traceless, establishes `f * S = 0`, `S * f = 0`, `f ^ (2 * n - 1) = 0`, and `S ^ 2 = (-1 : R) ^ (n - 1) • f ^ (2 * n - 2)` for all `n ≥ 2`, deduces that `(f, 0)` admits no cyclic vector in `K^{2n}` over any field `K`, and provides explicit `D_2` (`so_4`) and `D_3` (`so_6`) witnesses, all proved under standard Lean axioms.

**Main definitions**

- `AlgebraicGeometry.soEvenPrincipalNilpotent`: the type `D_n` principal nilpotent `f ∈ so_{2n}(R)`.
- `AlgebraicGeometry.soEvenExtraCentralizer`: the extra centralizer generator `S ∈ so_{2n}(R)`.

**Main results**

- `AlgebraicGeometry.soEvenPrincipalNilpotent_skew`, `AlgebraicGeometry.soEvenExtraCentralizer_skew`: `J_{2n}`-skew-symmetry of `f` and `S`.
- `AlgebraicGeometry.commute_soEvenPrincipalNilpotent_soEvenExtraCentralizer`: `f` and `S` commute via `f * S = S * f = 0`.
- `AlgebraicGeometry.soEvenPrincipalNilpotent_pow_eq_zero`: `f ^ (2 * n - 1) = 0` for `n ≥ 2`.
- `AlgebraicGeometry.soEvenExtraCentralizer_sq`: `S ^ 2 = (-1 : R) ^ (n - 1) • f ^ (2 * n - 2)` for `n ≥ 2`.
- `AlgebraicGeometry.not_hasCyclicVector_soEvenPrincipalNilpotent_zero`: `(f, 0)` admits no cyclic vector over any field `K` for `n ≥ 2`.
- `AlgebraicGeometry.soEven_two_witness`, `AlgebraicGeometry.soEven_three_witness`: explicit type `D_2` and `D_3` verification witnesses.

**Sources**: [Slodowy 1980](https://doi.org/10.1007/bfb0090294), *Simple Singularities and Simple Algebraic Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Kostant 1959](https://doi.org/10.2307/2372999), *The Principal Three-Dimensional Subgroup and the Betti Numbers of a Complex Simple Lie Group*; [Kostant 1963](https://doi.org/10.2307/2373130), *Lie Group Representations on Polynomial Rings*


### Ascending DegRevLex Generic Initial Ideals, Hyperplane Quotients, and Adjugate Specialization

`PaperLib.AlgebraicGeometry.HilbertScheme.GenericInitial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/GenericInitial.lean) · 13 public theorems · 1 definitions · 702 lines

This module bridges the general generic-initial-ideal infrastructure in `PaperLib.RingTheory.Groebner.GenericInitial.{Basic,UpperUnitriangular,Borel}`, the ascending graded reverse-lexicographic order `MonomialOrder.ascDegRevLex` in `PaperLib.RingTheory.Groebner.PommaretBasis.Basic`, and `MvPolynomial.linearSubst` from `TauCeti.RingTheory.MvPolynomial.LinearSubst` to the hyperplane-restriction setting of Green's theorem:

1. **Ascending degrevlex properties, linear-form pullback, and coordinate-reversal stability**: `MonomialOrder.isAscending_ascDegRevLex`, `MonomialOrder.hasDegreeWeight_ascDegRevLex`, `MvPolynomial.linearSubst_linearForm`, `MvPolynomial.isStronglyStable_genericInitialIdeal_ascDegRevLex`, and `MvPolynomial.isStronglyStableExpFinset_rev_leadingExponentsOfDeg` (identifying the `Fin.revPerm`-reversed degree-`d` leading exponents of a strongly stable monomial ideal with a strongly stable exponent finset `MvPolynomial.IsStronglyStableExpFinset`).
2. **Homogeneous ideals generated by degree-`d` subspaces**: `MvPolynomial.idealOfHomogeneousSubmodule`, homogeneity preservation, exact degree-`d` homogeneous piece recovery (`MvPolynomial.homogeneousPiece_idealOfHomogeneousSubmodule`, `MvPolynomial.finrank_homogeneousPiece_idealOfHomogeneousSubmodule`), and equivariance under invertible `MvPolynomial.linearSubst` (`MvPolynomial.homogeneousPiece_linearSubstMap_idealOfHomogeneousSubmodule`).
3. **Coordinate hyperplane `X 0 = 0` dimension identity**: `MonomialOrder.finrank_homogeneousPiece_quot_span_X_zero_eq`, showing via `MonomialOrder.X_zero_dvd_of_ascDegRevLex_degree_pos` and rank-nullity that the `K`-dimension of `(I.homogeneousPiece d)` modulo `(X 0)` equals the count of degree-`d` leading exponents of `I` under `ascDegRevLex (n + 1)` with `0`-th coordinate equal to `0`.
4. **Adjugate Zariski-open specialization of generic initial ideals**: `MonomialOrder.exists_poly_adjugate_initialIdeal_eq_genericInitialIdeal`, specializing `MonomialOrder.exists_poly_initialIdeal_linearSubstMap_eq_genericInitialIdeal` along the dominant adjugate map `G ↦ G.adjugate` to obtain a nonzero polynomial `P` in the first row `a` of `G`.

**Main declarations**

- `MonomialOrder.isAscending_ascDegRevLex`, `MonomialOrder.hasDegreeWeight_ascDegRevLex`
- `MvPolynomial.linearSubst_linearForm`
- `MvPolynomial.isStronglyStable_genericInitialIdeal_ascDegRevLex`, `MvPolynomial.isStronglyStableExpFinset_rev_leadingExponentsOfDeg`
- `MvPolynomial.idealOfHomogeneousSubmodule`, `MvPolynomial.idealOfHomogeneousSubmodule_def`, `MvPolynomial.isHomogeneous_idealOfHomogeneousSubmodule`, `MvPolynomial.homogeneousPiece_idealOfHomogeneousSubmodule`, `MvPolynomial.finrank_homogeneousPiece_idealOfHomogeneousSubmodule`, `MvPolynomial.homogeneousPiece_linearSubstMap_idealOfHomogeneousSubmodule`
- `MonomialOrder.leadingExponentsOfDeg_top`, `MonomialOrder.finrank_homogeneousPiece_quot_span_X_zero_eq`
- `MonomialOrder.exists_poly_adjugate_initialIdeal_eq_genericInitialIdeal`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Green 1998](https://doi.org/10.1007/978-3-0346-0329-4_2), *Generic Initial Ideals*; [Bayer & Stillman 1987](https://doi.org/10.1215/s0012-7094-87-05517-7), *A theorem on refining division orders by the reverse lexicographic order*


### Green's Hyperplane Restriction Theorem and Dual-Lower Bounds

`PaperLib.AlgebraicGeometry.HilbertScheme.GreenRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/GreenRestriction.lean) · 40 public theorems · 8 definitions · 1,022 lines

This module proves Green's hyperplane restriction theorem (1989) under standard Lean axioms and derives its dual-lower and topological density consequences:

1. **Hyperplane restriction of homogeneous subspaces (`MvPolynomial`)**: the quotient ring $K[X_0, \dots, X_n] / (\sum_i a_i X_i)$ (`MvPolynomial.hyperplaneRestrictQuot`), ambient degree-$d$ homogeneous space (`MvPolynomial.hyperplaneAmbientHomogeneous`), subspace restriction image (`MvPolynomial.hyperplaneRestrictImage`), hyperplane codimension (`MvPolynomial.hyperplaneRestrictCodim`), and explicit coordinate-elimination isomorphism `MvPolynomial.hyperplaneSubst` identifying `hyperplaneAmbientHomogeneous K a d` with `homogeneousSubmodule (Fin n) K d` whenever $a_j \neq 0$.
2. **Green's Hyperplane Restriction Theorem and corollaries**: the theorem under standard Lean axioms `MvPolynomial.green_hyperplane_restriction` (Green 1989) in characteristic zero—proved via `MonomialOrder.exists_poly_adjugate_initialIdeal_eq_genericInitialIdeal`, `MonomialOrder.finrank_homogeneousPiece_quot_span_X_zero_eq`, `MvPolynomial.isStronglyStableExpFinset_rev_leadingExponentsOfDeg`, and `MvPolynomial.card_sdiff_last_zero_le_macaulayLowerGreen`—together with its dual-lower Zariski open bound (`MvPolynomial.exists_eval_ne_zero_hyperplaneRestrict_finrank_ge`) and dense open consequences (`MvPolynomial.dense_setOf_hyperplaneRestrict_finrank_ge`, `MvPolynomial.exists_dense_hyperplaneRestrict_finrank_ge`) over perfect $T_1$ topological fields.
3. **Base cases and sharpness counterexamples**: unconditional proofs for `W = ⊤` and $\mathbb{P}^1$ (`n = 1`, arbitrary fields), and sharpness counterexamples showing failure when the genericity condition `eval a P ≠ 0` or the positive-degree hypothesis `1 ≤ d` is dropped.

**Main declarations**

- `MvPolynomial.hyperplaneRestrictQuot`, `MvPolynomial.hyperplaneAmbientHomogeneous`, `MvPolynomial.hyperplaneRestrictImage`, `MvPolynomial.hyperplaneRestrictCodim`, `MvPolynomial.hyperplaneSubst`, `MvPolynomial.hyperplaneAmbientHomogeneousEquiv`, `MvPolynomial.finrank_hyperplaneAmbientHomogeneous`
- `MvPolynomial.green_hyperplane_restriction`, `MvPolynomial.exists_eval_ne_zero_hyperplaneRestrict_finrank_ge`, `MvPolynomial.dense_setOf_hyperplaneRestrict_finrank_ge`, `MvPolynomial.exists_dense_hyperplaneRestrict_finrank_ge`
- `MvPolynomial.hyperplaneRestrictCodim_top_le_macaulayLowerGreen`, `MvPolynomial.green_hyperplane_restriction_fin_two`, `MvPolynomial.exists_hyperplaneRestrictCodim_gt_macaulayLowerGreen_of_eval_eq_zero`, `MvPolynomial.exists_hyperplaneRestrictCodim_gt_macaulayLowerGreen_degree_zero`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Green 1989](https://doi.org/10.1007/bfb0085925), *Restrictions of linear series to hyperplanes, and some results of Macaulay and Gotzmann*; [Green 1998](https://doi.org/10.1007/978-3-0346-0329-4_2), *Generic Initial Ideals*; [MacAulay 1927](https://doi.org/10.1112/plms/s2-26.1.531), *Some Properties of Enumeration in the Theory of Modular Systems*


### Macaulay's Hilbert Function Bound for Homogeneous Ideals

`PaperLib.AlgebraicGeometry.HilbertScheme.MacaulayBound.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/MacaulayBound/Basic.lean) · 6 public theorems · 3 definitions · 444 lines

On projective space $\mathbb{P}^n_K = \mathrm{Proj}\,K[X_0, \dots, X_n]$ over a field $K$, this module establishes Macaulay's bound on the Hilbert function of a homogeneous ideal $I \subseteq K[X_0, \dots, X_n]$ together with its lex-segment sharpness and strict-inequality witnesses:

1. **Hilbert function and homogeneous quotient pieces**: `MvPolynomial.hilbertFun K n I m` as the $K$-dimension of the degree-$m$ homogeneous quotient $K[X_0, \dots, X_n]_m / I_m$, and the canonical $K$-linear equivalence `MvPolynomial.homogeneousQuotientLinearEquiv` onto the descended graded piece `TauCeti.GradedAlgebra.quotientPiece` inside $K[X_0, \dots, X_n] / I$.
2. **Initial-exponent reduction and Macaulay's theorem**: equality of `hilbertFun K n I m` with the cardinality of degree-$m$ exponents outside the lexicographic leading exponents of $I_m$, Macaulay's inequality $H(K[X_0, \dots, X_n] / I, d + 1) \le H(K[X_0, \dots, X_n] / I, d)^{\langle d \rangle}$ (`MvPolynomial.hilbertFun_add_one_le_macaulayUpper`), sharpness on lex-segment monomial ideals (`MvPolynomial.exists_monomial_ideal_hilbertFun_eq_macaulayUpper`), and strict-inequality witnesses (`MvPolynomial.exists_homogeneous_ideal_hilbertFun_lt_macaulayUpper`).

**Main declarations**

- `MvPolynomial.hilbertFun`, `MvPolynomial.hilbertFun_bot`, `MvPolynomial.hilbertFun_top`
- `MvPolynomial.homogeneousQuotientLinearEquiv`, `MvPolynomial.homogeneousQuotientLinearEquiv_mk`
- `MvPolynomial.hilbertFun_add_one_le_macaulayUpper`
- `MvPolynomial.exists_monomial_ideal_hilbertFun_eq_macaulayUpper`
- `MvPolynomial.exists_homogeneous_ideal_hilbertFun_lt_macaulayUpper`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [MacAulay 1927](https://doi.org/10.1112/plms/s2-26.1.531), *Some Properties of Enumeration in the Theory of Modular Systems*


### Bruns--Herzog Coordinate Compression for Macaulay's Combinatorial Bound

`PaperLib.AlgebraicGeometry.HilbertScheme.MacaulayBound.Compression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/MacaulayBound/Compression.lean) · 1 public theorems · 6 definitions · 653 lines

This module proves the combinatorial core of Macaulay's theorem via Bruns--Herzog two-hyperplane coordinate compression on finite sets of fixed-degree exponent tuples:

1. **Hyperplane slice compression**: partitioning a set $U$ of degree-$d$ exponent tuples in $n + 1$ variables along either the first or last coordinate and replacing each slice by the lexicographic initial segment of the same cardinality preserves $|U|$, weakly increases the downward-shadow extension $|\mathrm{expDownExt}(U)|$, and strictly decreases the lexicographic rank sum unless $U$ is already compressed along that coordinate.
2. **Boundary swap and strong induction**: when a non-lex-segment set $U$ is simultaneously compressed along both the first and last coordinates (for $n \ge 2$), swapping its lexicographically largest element with the smallest missing degree-$d$ exponent preserves $|U|$, strictly decreases the lexicographic rank sum, and weakly increases $|\mathrm{expDownExt}(U)|$.
3. **Combinatorial Macaulay bound**: strong induction on $(n, \text{lexRankSum})$ reduces every set $U$ of degree-$d$ exponents to `MvPolynomial.lexSeg`, yielding `MvPolynomial.card_expDownExt_le_macaulayUpper`.

**Main declarations**

- `MvPolynomial.card_expDownExt_le_macaulayUpper`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [MacAulay 1927](https://doi.org/10.1112/plms/s2-26.1.531), *Some Properties of Enumeration in the Theory of Modular Systems*


### Lexicographic Exponent Segments and Downward-Shadow Extensions

`PaperLib.AlgebraicGeometry.HilbertScheme.MacaulayBound.LexSegment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/MacaulayBound/LexSegment.lean) · 19 public theorems · 5 definitions · 590 lines

This module develops the exponent-tuple and lexicographic-segment infrastructure underlying Macaulay's bound on Hilbert functions of homogeneous ideals in $K[X_0, \dots, X_n]$:

1. **Exponent-tuple manipulation**: appending and dropping the last coordinate of an exponent vector (`MvPolynomial.finsuppSnoc`, `MvPolynomial.finsuppInit`) together with degree and lexicographic-order compatibilities.
2. **Fixed-degree monomial exponent sets and downward-shadow extensions**: `MvPolynomial.monomialExpFinset n m` (all exponent tuples of total degree $m$ in $n + 1$ variables, of cardinality $\binom{n + m}{m}$) and `MvPolynomial.expDownExt n d U` (degree $d + 1$ exponent tuples whose coordinate decrements all lie in $U$).
3. **Lexicographic initial segments and Macaulay growth**: recursive construction `MvPolynomial.lexSeg n d c` of the initial lexicographic segment of size $c$ in degree $d$, its downward-closure and intersection properties, and the exact Macaulay growth identity `MvPolynomial.expDownExt_lexSeg`.

**Main declarations**

- `MvPolynomial.finsuppSnoc`, `MvPolynomial.finsuppInit`, `MvPolynomial.finsuppSnoc_injective`, `MvPolynomial.degree_snoc`, `MvPolynomial.toLex_cons_lt_iff`, `MvPolynomial.toLex_snoc_lt_iff`
- `MvPolynomial.monomialExpFinset`, `MvPolynomial.mem_monomialExpFinset`, `MvPolynomial.card_monomialExpFinset`
- `MvPolynomial.expDownExt`, `MvPolynomial.expDownExt_def`, `MvPolynomial.mem_expDownExt`, `MvPolynomial.expDownExt_subset`
- `MvPolynomial.lexSeg`, `MvPolynomial.lexSeg_zero_right`, `MvPolynomial.lexSeg_props`, `MvPolynomial.lexSeg_eq_monomialExpFinset`, `MvPolynomial.lexSeg_inter_lexSeg`, `MvPolynomial.expDownExt_lexSeg`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [MacAulay 1927](https://doi.org/10.1112/plms/s2-26.1.531), *Some Properties of Enumeration in the Theory of Modular Systems*


### Macaulay Cascades, Kruskal--Katona Shadows, and Gotzmann Polynomials

`PaperLib.AlgebraicGeometry.HilbertScheme.MacaulayCascade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/MacaulayCascade.lean) · 51 public theorems · 11 definitions · 1,026 lines

This module develops the combinatorial foundation for Macaulay's Hilbert function bound and Gotzmann's persistence theorem on projective space:

1. **Macaulay $d$-cascades, binomial expansions, upper growth, and lower shadow**: unique colexicographic $d$-binomial expansion $c = \sum_{i = 1}^d \binom{a_i}{i}$, the order isomorphism from Macaulay $d$-cascades onto $\mathbb{N}$, the Macaulay upper growth operator $c^{\langle d \rangle}$, the Kruskal--Katona lower shadow operator $\partial_d(c)$, their monotonicity, and top-term Pascal decompositions.
2. **Numerical Kruskal--Katona shadow theorem**: sharp lower bound $|\partial \mathcal{A}| \ge \partial_d(|\mathcal{A}|)$ for $d$-uniform set families on $\mathrm{Fin}\,N$, attained on colexicographic initial segments.
3. **Gotzmann's binomial persistence formula and Hilbert polynomial**: the Gotzmann polynomial $G_b(t) = \sum_{j = 1}^r \binom{t + b_j - j}{b_j - 1}$, exact Macaulay growth persistence $G_b(m)^{\langle m \rangle} = G_b(m + 1)$ for $m \ge r$, and the converse Gotzmann parameterization attached to any $(d, c)$.

**Main declarations**

- `Nat.MacaulayCascade`, `Nat.macaulayBinomVal`, `Nat.macaulayCascade`, `Nat.existsUnique_macaulayCascade`, `Nat.macaulayCascadeOrderIso`, `Nat.macaulayUpper`, `Nat.macaulayShadow`, `Nat.macaulayUpper_choose`, `Nat.macaulayUpper_mono`, `Nat.macaulayShadow_mono`, `Nat.macaulayUpper_choose_add`, `Nat.macaulayShadow_choose_add`
- `Finset.macaulayShadow_card_le_card_shadow`, `Finset.exists_isInitSeg_card_shadow_eq_macaulayShadow`
- `Nat.gotzmannEval`, `Polynomial.gotzmannPoly`, `Polynomial.eval_gotzmannPoly_natCast`, `Nat.macaulayUpper_gotzmannEval`, `Nat.gotzmannParamLen`, `Nat.gotzmannParam`, `Nat.gotzmannEval_gotzmannParam_self`, `Nat.gotzmannEval_gotzmannParam_succ`, `Nat.macaulayUpper_gotzmannEval_gotzmannParam`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [MacAulay 1927](https://doi.org/10.1112/plms/s2-26.1.531), *Some Properties of Enumeration in the Theory of Modular Systems*; [Gotzmann 1978](https://doi.org/10.1007/bf01214566), *Eine Bedingung für die Flachheit und das Hilbertpolynom eines graduierten Ringes*; [Frankl 1984](https://doi.org/10.1016/0012-365x(84)90193-6), *A new short proof for the Kruskal-Katona theorem*; [Daykin 1974](https://doi.org/10.1016/0097-3165(74)90012-0), *A simple proof of the Kruskal-Katona theorem*


### Lower Green and Dual-Lower Macaulay Operators and Strongly Stable Sets

`PaperLib.AlgebraicGeometry.HilbertScheme.MacaulayLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/MacaulayLower.lean) · 26 public theorems · 3 definitions · 916 lines

This module develops the combinatorial lower Macaulay operators and the strongly stable monomial compression estimate underlying Green's hyperplane restriction theorem:

1. **Green's lower operator and dual-lower Macaulay operator (`Nat`)**: the lower Green operator $c_{\langle d \rangle} = \sum_{i = 1}^d \binom{a_i - 1}{i}$ (`Nat.macaulayLowerGreen`) and the dual-lower operator $A^{-\langle n \rangle} = \sum_{i = 2}^n \binom{b_i - 1}{i - 1}$ (`Nat.macaulayLowerDual`), with full `@[simp, grind =]`, `_def`, `_mono`, `_choose`, and `_choose_add` APIs, the Gao--Ng complementary binomial identity (`Nat.macaulayLowerDual_add_macaulayLowerGreen`), the Faran-type inverse identity (`Nat.macaulayLowerDual_macaulayUpper`), unit-step growth (`Nat.macaulayLowerGreen_succ_le`), the Green--Macaulay shift identities (`Nat.add_macaulayUpper_macaulayLowerGreen`), and the sliced sum inequality (`Nat.macaulaySumBound`).
2. **Strongly stable monomial sets and combinatorial Green bound (`MvPolynomial`)**: the strongly stable (characteristic-zero Borel-fixed) degree-`d` exponent-finset predicate `MvPolynomial.IsStronglyStableExpFinset`, positive and negative non-vacuity witnesses (`MvPolynomial.isStronglyStableExpFinset_monomialExpFinset`, `MvPolynomial.isStronglyStableExpFinset_singleton_zero`, `MvPolynomial.not_isStronglyStableExpFinset_singleton_last`), and the combinatorial Green bound `MvPolynomial.card_sdiff_last_zero_le_macaulayLowerGreen`.

**Main declarations**

- `Nat.macaulayLowerGreen`, `Nat.macaulayLowerGreen_def`, `Nat.macaulayLowerGreen_choose_add`, `Nat.macaulayLowerGreen_choose`, `Nat.macaulayLowerGreen_mono`, `Nat.macaulayLowerGreen_eq_zero_of_le`, `Nat.macaulayLowerGreen_succ_le`, `Nat.add_macaulayUpper_macaulayLowerGreen`, `Nat.macaulaySumBound`
- `Nat.macaulayLowerDual`, `Nat.macaulayLowerDual_def`, `Nat.macaulayLowerDual_choose_add`, `Nat.macaulayLowerDual_choose`, `Nat.macaulayLowerDual_mono`, `Nat.macaulayLowerDual_add_macaulayLowerGreen`, `Nat.macaulayLowerDual_macaulayUpper`
- `MvPolynomial.IsStronglyStableExpFinset`, `MvPolynomial.isStronglyStableExpFinset_def`, `MvPolynomial.isStronglyStableExpFinset_empty`, `MvPolynomial.isStronglyStableExpFinset_monomialExpFinset`, `MvPolynomial.isStronglyStableExpFinset_singleton_zero`, `MvPolynomial.not_isStronglyStableExpFinset_singleton_last`, `MvPolynomial.card_sdiff_last_zero_le_macaulayLowerGreen`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Green 1989](https://doi.org/10.1007/bfb0085925), *Restrictions of linear series to hyperplanes, and some results of Macaulay and Gotzmann*; [Green 1998](https://doi.org/10.1007/978-3-0346-0329-4_2), *Generic Initial Ideals*; [MacAulay 1927](https://doi.org/10.1112/plms/s2-26.1.531), *Some Properties of Enumeration in the Theory of Modular Systems*


### Punctual Hilbert Scheme of the Affine Plane

`PaperLib.AlgebraicGeometry.HilbertScheme.PunctualPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/PunctualPlane.lean) · 51 public theorems · 26 definitions · 1,126 lines

This module develops the algebraic foundation for the punctual Hilbert scheme of the affine plane `Hilb^n(K^2)` and its zero-fiber `Hilb^n_0(K^2)` over an arbitrary field `K` (and over commutative rings `R` wherever possible), using only standard Lean axioms.

**Main definitions**

- `AlgebraicGeometry.PlanePoly`: the bivariate polynomial ring `R[x, y]`.
- `AlgebraicGeometry.planeX`, `AlgebraicGeometry.planeY`, `AlgebraicGeometry.maxIdealOrigin`: the coordinate generators `x`, `y` and the maximal ideal `(x, y)` of the origin.
- `AlgebraicGeometry.IsPunctualPlaneIdeal`, `AlgebraicGeometry.PunctualHilbertPlane`: colength-`n` ideals in `K[x, y]` and the set of `K`-points of `Hilb^n(K^2)`.
- `AlgebraicGeometry.IsSupportedAtOrigin`, `AlgebraicGeometry.PunctualHilbertPlaneZeroFiber`: ideals supported at the origin and the zero-fiber `Hilb^n_0(K^2)`.
- `AlgebraicGeometry.mulOpX`, `AlgebraicGeometry.mulOpY`: commuting multiplication operators by `x` and `y` on `K[x, y] / I`.
- `AlgebraicGeometry.evalPairHom`, `AlgebraicGeometry.annihilatorIdeal`, `AlgebraicGeometry.HasCyclicVector`: the commuting matrix-pair description of `Hilb^n(K^2)`.
- `AlgebraicGeometry.IsReducedCommutingPair`, `AlgebraicGeometry.genericPlaneIdeal`, `AlgebraicGeometry.genericZeroFiberIdeal`, `AlgebraicGeometry.genericCompanionMatrix`: traceless commuting pairs, generic companion ideals, and companion matrices.
- `AlgebraicGeometry.apolarPairing`: the Macaulay apolar differential pairing on `R[x, y]`.

**Sources**: [Nakajima 1999](https://doi.org/10.1090/ulect/018), *Lectures on Hilbert Schemes of Points on Surfaces*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Fogarty 1968](https://doi.org/10.2307/2373541), *Algebraic Families on an Algebraic Surface*; [Briançon 1977](https://doi.org/10.1007/bf01390164), *Description de Hilb n C{x, y}*


### Ideal-Multiplication Content Loci and Quotient Algebras on Grassmannians

`PaperLib.AlgebraicGeometry.HilbertScheme.SubmoduleIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/SubmoduleIdeal.lean) · 36 public theorems · 13 definitions · 732 lines

Let `R` be a commutative ring, let `S` be a commutative `R`-algebra (not assumed finitely generated, Noetherian, or flat over `R` unless explicitly stated), and let `k : ℕ`. Whereas Grothendieck's Grassmannian `G(k, A ⊗[R] S; A)` classifies `A`-submodules `N ≤ A ⊗[R] S` whose quotient `(A ⊗[R] S) ⧸ N` is finitely generated projective of constant stalk rank `k` over `A`, the affine Hilbert functor of `k` points isolates those submodules that are ideals of `A ⊗[R] S`, so that `(A ⊗[R] S) ⧸ N` inherits a commutative `A`-algebra structure.

**Main declarations**

- `Module.Grassmannian.hilbIdealLocus`: the Ohm--Rush `1 × 1` minors ideal in `A` cutting out the closed locus where a Grassmannian point `N : G(k, A ⊗[R] S; A)` is an ideal of `A ⊗[R] S`.
- `Module.Grassmannian.hilbIdealLocus_le_ker_iff`, `Module.Grassmannian.hilbIdealLocus_le_ker_iff_forall_mul_mem`, `Module.Grassmannian.hilbIdealLocus_eq_bot_iff`, `Module.Grassmannian.hilbIdealLocus_eq_bot_tfae`: universal closed-condition characterizations.
- `Module.Grassmannian.hilbIdealLocus_map`, `Module.Grassmannian.hilbIdealLocus_map_eq_bot`: base-change commutation and stability of the ideal locus.
- `Module.Grassmannian.hilbIdealLocus_eq_iSup_of_adjoin_eq_top`, `Module.Grassmannian.hilbIdealLocus_fg_of_fg`, `Module.Grassmannian.hilbIdealLocus_fg`: reduction to algebra generators and finite generation of `hilbIdealLocus`.
- `Module.Grassmannian.hilbIdeal`, `Module.Grassmannian.quotHilbIdealLinearEquiv`, `Module.Grassmannian.hilbIdealLocusEquiv`: the ideal underlying an ideal-locus point, the `A`-linear quotient identification, and the bijection with ideals of finite projective rank-`k` quotient.
- `Module.Grassmannian.map_hilbIdeal`, `Module.Grassmannian.quotHilbIdealMapAlgEquiv`: extension ideal formula and canonical `B`-algebra base-change isomorphism for quotient algebras.
- `Module.Grassmannian.hilbIdealLocus_of_zero`: unconditional vanishing of `hilbIdealLocus` at rank `k = 0`.
- `Module.Grassmannian.intPolySqSubOnePoint`, `Module.Grassmannian.intPolyNonIdealPoint`, `Module.Grassmannian.hilbIdealLocus_intPolySqSubOnePoint`, `Module.Grassmannian.hilbIdealLocus_intPolyNonIdealPoint`, `Module.Grassmannian.exists_hilbIdealLocus_eq_bot_int`, `Module.Grassmannian.exists_hilbIdealLocus_ne_bot_int`: concrete positive and negative witnesses in `G(2, ℤ ⊗[ℤ] ℤ[X]; ℤ)`.

**Sources**: [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Nakajima 1999](https://doi.org/10.1090/ulect/018), *Lectures on Hilbert Schemes of Points on Surfaces*


### Infinitesimal Square-Zero Deformations and Zariski Tangent Spaces of Hilbert Functors

`PaperLib.AlgebraicGeometry.HilbertScheme.TangentSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/HilbertScheme/TangentSpace.lean) · 39 public theorems · 18 definitions · 974 lines

For a commutative ring `R`, commutative `R`-algebras `S` and `A`, an `A`-module `M`, and an ideal-locus point `(N, hN : N.hilbIdealLocus = ⊥)` in `G(k, A ⊗[R] S; A)`, this module characterizes which Grassmannian square-zero lifts over `TrivSqZeroExt A M` and `DualNumber A` remain on the Hilbert ideal locus:

1. **Module-linear deformations**: `instModuleTensorQuotientHilbIdeal` endows `M ⊗[A] ((A ⊗[R] S) ⧸ N.hilbIdeal hN)` with the right-factor `(A ⊗[R] S)`-action annihilated by `N.hilbIdeal hN` (`hilbIdeal_smul_tensorQuotient_eq_zero`), compatible with `A`.
2. **Square-zero criterion and fiber equivalence**: `(squareZeroLift N θ).hilbIdealLocus = ⊥` holds iff the transported map on `N.hilbIdeal hN` is `(A ⊗[R] S)`-linear, equivalently `(1 ⊗ₜ s)`- equivariant for all `s : S`, yielding `hilbSquareZeroFiberEquiv`.
3. **Zariski tangent space and naturality**: `hilbDualNumberFiberEquiv` identifies `N.hilbIdeal hN →ₗ[A ⊗[R] S] ((A ⊗[R] S) ⧸ N.hilbIdeal hN)` with the dual-number Hilbert fiber over `N`, naturally along `f : A →ₐ[R] B` (`hilbDualNumberFiberEquiv_naturality`).
4. **Principal non-zero-divisor ideals and `ℤ[X] ⧸ (X ^ k)` witnesses**: `principalIdealHomEquiv` and `hilbTangentPrincipalLinearEquiv` identify the Hilbert tangent module of a principal non-zero-divisor ideal with `(A ⊗[R] S) ⧸ N.hilbIdeal hN`. Over `ℤ[X]` at `I = (X ^ k)` (`intPolyPowPoint k`), the Hilbert tangent module is free of rank `k`, whereas for `1 ≤ k` the ambient Grassmannian tangent module is not finitely generated over `ℤ` (`not_finite_intPolyPowPoint_grassmannianTangent`), and at `k = 2` `intPolyPowSqBadDeformation` leaves the Hilbert locus.

**Main declarations**

- `Module.Grassmannian.instModuleTensorQuotientHilbIdeal`, `Module.Grassmannian.hilbIdeal_smul_tensorQuotient_eq_zero`, `Module.Grassmannian.hilbDeformationLinearEquiv`, `Module.Grassmannian.hilbDualDeformationLinearEquiv`
- `Module.Grassmannian.trivSqZeroExtTensorEquiv_one_tmul_mul`, `Module.Grassmannian.hilbIdealLocus_squareZeroLift_eq_bot_iff_forall_mul`, `Module.Grassmannian.hilbIdealLocus_squareZeroLift_eq_bot_iff`, `Module.Grassmannian.hilbSquareZeroFiberEquiv`
- `Module.Grassmannian.hilbDualNumberFiberEquiv`, `Module.Grassmannian.hilbDualNumberFiberEquiv_naturality`
- `Module.Grassmannian.principalIdealHomEquiv`, `Module.Grassmannian.hilbTangentPrincipalLinearEquiv`, `Module.Grassmannian.rankAtStalk_hilbTangent_of_principal`
- `Module.Grassmannian.intPolyPowPoint`, `Module.Grassmannian.intPolyPowHilbTangentEquiv`, `Module.Grassmannian.not_finite_intPolyPowPoint_grassmannianTangent`, `Module.Grassmannian.intPolyPowSqBadDeformation`, `Module.Grassmannian.hilbIdealLocus_dualNumber_intPolyPowSqBadDeformation_ne_bot`

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fogarty 1968](https://doi.org/10.2307/2373541), *Algebraic Families on an Algebraic Surface*


