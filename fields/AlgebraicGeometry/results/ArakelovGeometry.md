# Arakelov Geometry

Area `PaperLib.AlgebraicGeometry.ArakelovGeometry` of DeepMind's PaperLib: 4 modules, 255 public theorems, 134 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GrossKeatingTrip` | 66 | Explicit Gross–Keating Invariants and Formal-Module Intersection Lengths |
| `HermitianDensPol` | 59 | Polynomial Interpolation of Unramified Hermitian Representation Densities |
| `KottwitzPolyUnit` | 65 | Kottwitz Signature Polynomials and Pappas Exterior-Power Wedge Equations |
| `McgrawWeilBasis1` | 65 | Finite-Quadratic Weil Operators and Cyclotomic Rationality of Modular Form Bases |

### Explicit Gross–Keating Invariants and Formal-Module Intersection Lengths

`PaperLib.AlgebraicGeometry.ArakelovGeometry.GrossKeatingTrip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArakelovGeometry/GrossKeatingTrip.lean) · 66 public theorems · 25 definitions · 1,215 lines

This module develops the local arithmetic combinatorics and linear algebra of the Gross–Keating intersection multiplicity formula (Gross and Keating, *Invent. Math.* 112, 1993, Proposition 5.4) together with the horizontal induction and Artin deformation-ring length realization of Kudla and Rapoport (*Invent. Math.* 184, 2011, Section 5).

**Main declarations**

- `ValuationTriple`, `IsSortedTriple`, `detValuation`, `IsIncoherentTriple`, `sortThree`, `sortPermVec`: sorted ternary valuation exponents `(a₁, a₂, a₃)`, determinant valuation `a₁ + a₂ + a₃`, incoherent odd-parity condition, and `S₃`-symmetric sorting invariance.
- `diagBinaryGram`, `diagTernaryGram`, `EndomorphismGram`, `IsModIsotropic`, `IsEpsilonSign`, `binaryEpsilon`: concrete `2 × 2` and `3 × 3` integral Gram matrices, modular isotropy vs anisotropy of binary subforms, square criterion over `ZMod p`, and realization of both local signs `ε = -1` and `ε = 1`.
- `gkLowerSum`, `gkMiddleSum`, `gkEvenTopTerm`, `grossKeatingAt`, `grossKeatingPoly`: explicit Gross–Keating Proposition 5.4 piecewise-polynomial sums over `ℤ` and `Polynomial ℤ`, evaluation bridge, odd-parity independence from `ε`, Gross (1986) unramified specialization `a₁ = 0`, rational geometric-series evaluation over `ℚ`, and minimal anisotropic vs split isotropic boundary values.
- `gkHorizontalStep`, `grossKeatingAt_add_two_third_odd`, `grossKeatingAt_add_two_third_even`, `grossKeatingAt_horizontal_iter`: Kudla–Rapoport Section 5 two-step horizontal difference formula in `a₃` and multi-step iteration.
- `two_mul_grossKeatingAt_ge_third_add_one`, `one_le_grossKeatingAt_of_incoherent`, `natCard_quotient_span_prime_pow`, `length_quotient_span_prime_pow`, `exists_artin_quotient_for_incoherent`: strict positivity and linear growth in `a₃` for incoherent anisotropic triples, Artin quotient length and cardinality on `ℤ ⧸ Ideal.span {(p : ℤ) ^ n}`, and sharpness counterexamples when hypotheses are omitted.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Explicit Gross–Keating Invariants and Formal-Module Intersection Lengths. (66 declarations; Kudla & Rapoport 2010; Kudla & Rapoport 2013)

**Sources**: [Lang 1988](https://doi.org/10.1007/978-1-4612-1031-3), *Introduction to Arakelov Theory*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Kudla & Rapoport 2010](https://doi.org/10.1007/s00222-010-0298-z), *Special cycles on unitary Shimura varieties I. Unramified local theory*; [Kudla & Rapoport 2013](https://doi.org/10.1515/crelle-2012-0121), *Special cycles on unitary Shimura varieties II: Global theory*


### Polynomial Interpolation of Unramified Hermitian Representation Densities

`PaperLib.AlgebraicGeometry.ArakelovGeometry.HermitianDensPol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArakelovGeometry/HermitianDensPol.lean) · 59 public theorems · 24 definitions · 1,145 lines

Flags: 1 formalization caveat

Explicit polynomial interpolation of local representation densities for unramified Hermitian lattices across all ranks and the closed central density derivative formula following Y. Hironaka (1998, 1999) and S. S. Kudla and M. Rapoport (2011).

**Public declarations** (extracted from source; the module docstring lists none)

`IsJordanSorted`, `valWeight`, `localSign`, `IsCoherent`, `IsIncoherent`, `IsQuasiCanonical`, `jordanGram`, `isJordanSorted_const`, `isJordanSorted_castSucc`, `isJordanSorted_zero_cons`, `valWeight_succ`, `valWeight_zero_cons`, `valWeight_pair`, `valWeight_triple`, `isIncoherent_zero_cons`, `isCoherent_zero_vec`, `isQuasiCanonical_of_le_two`, `localSign_sq_and_dichotomy`, `localSign_of_isCoherent`, `localSign_of_isIncoherent`, `coherent_incoherent_partition`, `jordanGram_apply_diag`, `jordanGram_transpose_and_det`, `det_jordanGram_pos`, `unimodFactor`, `unimodPol`, `unimodFactor_succ`, `unimodFactor_pos_and_ne_zero`, `unimodPol_eval_one`, `unimodPol_eval_hyperbolic`, `altGeomPol`, `modPol`, `hermitianDensPol`, `hyperbolicEval`, `altGeomPol_succ`, `one_add_X_mul_altGeomPol`, `one_add_X_mul_altGeomPol_sub`, `coeff_altGeomPol`, `coeff_modPol_eq_zero_of_lt`, `one_add_X_mul_modPol_succ` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Polynomial Interpolation of Unramified Hermitian Representation Densities. (59 declarations; Kudla & Rapoport 2010; Kudla & Rapoport 2013)

**Sources**: [Lang 1988](https://doi.org/10.1007/978-1-4612-1031-3), *Introduction to Arakelov Theory*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Kudla & Rapoport 2010](https://doi.org/10.1007/s00222-010-0298-z), *Special cycles on unitary Shimura varieties I. Unramified local theory*; [Kudla & Rapoport 2013](https://doi.org/10.1515/crelle-2012-0121), *Special cycles on unitary Shimura varieties II: Global theory*


### Kottwitz Signature Polynomials and Pappas Exterior-Power Wedge Equations

`PaperLib.AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArakelovGeometry/KottwitzPolyUnit.lean) · 65 public theorems · 44 definitions · 1,439 lines

Flags: 2 formalization caveats

In the integral theory of unitary Shimura varieties of signature `(n - 1, 1)` associated with an imaginary quadratic extension (Kottwitz 1992, Pappas 2000 Theorem 4.5, and Bruinier-Howard-Kudla-Rapoport-Yang 2020 Sections 2.1-2.2), Kottwitz's characteristic-polynomial condition alone fails to cut out a flat local model over ramified primes when `n ≥ 3`. Pappas proved that adjoining the exterior-square wedge equation `⋀²(J - α I_n) = 0` yields the flat integral Lie condition, with smooth unramified fibers and isolated superspecial points `J = α I_n` on ramified fibers.

**Main declarations**

- `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.KottwitzPair`, `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.KottwitzUnitPair`, `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.kottwitzSignaturePoly`, `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.pappasTwoMinor_mul_cauchyBinet`.
- `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.PappasSignatureEndo`, `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.pappasSignatureEndo_quad_zero`, `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.KottwitzHodgeSplitting`, `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.kottwitzSplit_finranks`, `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.pappasRamified_sq_eq_zero`, `AlgebraicGeometry.ArakelovGeometry.KottwitzPolyUnit.pappasJordanNilpotent_sharp_rat`.

**Sources**: [Rapoport & Zink 1996](https://doi.org/10.1515/9781400882601), *Period Spaces for p-divisible Groups*; [Kudla, Rapoport & Yang 2006](https://doi.org/10.1515/9781400837168), *Modular Forms and Special Cycles on Shimura Curves*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Pappas & Rapoport 2005](https://doi.org/10.1007/s00209-005-0774-0), *Topological flatness of local models in the ramified case*; [Bruinier, Howard, Kudla et al. 2020](https://doi.org/10.24033/ast.1126), *Modularity of generating series of divisors on unitary Shimura varieties*


### Finite-Quadratic Weil Operators and Cyclotomic Rationality of Modular Form Bases

`PaperLib.AlgebraicGeometry.ArakelovGeometry.McgrawWeilBasis1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArakelovGeometry/McgrawWeilBasis1.lean) · 65 public theorems · 41 definitions · 1,397 lines

Flags: 1 formalization caveat

Given a finite abelian discriminant group `D` and level `N`, the finite Weil representation of Borcherds (1998, 1999) and McGraw (2003) acts on `D → K` via the diagonal quadratic translation operator `T` and the finite Fourier transform `S₀` associated to a `ZMod N`-valued quadratic refinement `(quadVal, bilinVal)`. When vector-valued modular or cusp forms `f : ℕ → D → E` satisfy a Sturm truncation bound and stability under a `K`-automorphism family with fixed field `K`, McGraw's rationality theorem (2003, Theorem 4.1) constructs a `K`-rational basis, reducing Serre-duality principal-part pairings over `E` to pairings against `K`-rational basis forms.

**Main declarations**

- `DiscriminantQuadModule`, `IsNondegenerateDisc`, `dualDiscMod`: finite discriminant quadratic modules over `ZMod N`, nondegeneracy of `bilinVal`, and contragredient dual modules.
- `DiscGroupAlg`, `deltaBasis`, `discPair`, `discPairEquiv`, `discReflectOp`: group-algebra carrier, delta basis, symmetric inner pairing, Riesz duality, and negation involution.
- `weilTransOp`, `weilTransEquiv`, `weilFourierOp`, `weilFourierEquiv`, `weilNormOp`, `weilScaledEquiv`, `galoisActVec`, `scaleDiscVec`: metaplectic `T`- and `S₀`-operators, Gauss-sum traces, character orthogonality, scaled order-`4` involution, and `(ZMod N)ˣ` cyclotomic Galois equivariance.
- `VecQSeries`, `qTruncMap`, `IsCuspSeries`, `HasSturmBound`, `extendQSeries`, `rationalPreimage`, `autActSeries`, `coeffPairMap`, `mcgraw_rational_span_eq`, `mcgraw_exists_rational_basis`, `coeffPairMap_zero_on_span_iff`: Sturm dimension bounds, Galois pivot descent, pairing equivalence, ground realizations, and sharpness counterexamples.
- Following W. J. McGraw, *Math. Ann.* **326** (2003), 105–122, Sections 2–4, and R. E. Borcherds, *Duke Math. J.* **97** (1999), 219–233, Section 3.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Finite-Quadratic Weil Operators and Cyclotomic Rationality of Modular Form Bases. (65 declarations; Borcherds 1999; Borcherds 1998)

**Sources**: [Lang 1988](https://doi.org/10.1007/978-1-4612-1031-3), *Introduction to Arakelov Theory*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Borcherds 1999](https://doi.org/10.1215/s0012-7094-99-09710-7), *The Gross-Kohnen-Zagier theorem in higher dimensions*; [Borcherds 1998](https://doi.org/10.1007/s002220050232), *Automorphic forms with singularities on Grassmannians*


