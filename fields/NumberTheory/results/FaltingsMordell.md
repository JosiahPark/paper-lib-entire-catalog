# Faltings Mordell

Area `PaperLib.NumberTheory.FaltingsMordell` of DeepMind's PaperLib: 9 modules, 385 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianSubvarietyDescent` | 19 | Galois Descent of Abelian Subvarieties and Closed Subschemes |
| `CallSilverman` | 79 | Call–Silverman Dynamical Canonical Heights and Abelian Néron–Tate Averaging |
| `CurveFiniteness` | 47 | Faltings's Theorem on Algebraic Curves, Riemann--Hurwitz Escalation, and the Genus Trichotomy |
| `DiagonalFermat` | 39 | Generalized Diagonal Fermat Curves and Primitive Integer Solutions |
| `FermatCurve` | 70 | Smooth Projective Plane Curves, the Fermat Curve, and Filaseta's Multiples Theorem |
| `GaloisIsogeny` | 32 | Galois Characterization of Isogeny Classes and `ℓ`-Independence via Faltings's Theorem |
| `HyperellipticCurve` | 22 | Hyperelliptic Curves and Faltings's Affine Finiteness Theorem |
| `MumfordGap` | 44 | Mumford's Gap Principle and Logarithmic Counting in Euclidean Space |
| `SingularCurve` | 33 | Normalization of Singular Curves and Faltings Finiteness |

### Galois Descent of Abelian Subvarieties and Closed Subschemes

`PaperLib.NumberTheory.FaltingsMordell.AbelianSubvarietyDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FaltingsMordell/AbelianSubvarietyDescent.lean) · 19 public theorems · 6 definitions · 1,028 lines

Under standard Lean axioms, this module develops faithful-flatness and Galois-descent machinery for closed subschemes and abelian subvarieties along a Galois field extension `L / K` (in particular `AlgebraicClosure K / K` in characteristic `0`):

1. **Faithful flatness of field base change on ideal sheaves**: for any field extension `L / K` and any `K`-scheme `f : X ⟶ Spec K`, pullback along `pullback.fst f (Spec L → Spec K)` reflects ideal-sheaf order (`comap_pullback_fst_le_iff`) and hence is injective on `IdealSheafData`.
2. **Galois descent of closed subschemes**: for any Galois extension `L / K` and any closed subscheme `J` of `X ×_{Spec K} Spec L` invariant under `baseChangeFieldAut f σ` for all `σ : L ≃ₐ[K] L`, the pushforward `I := J.map (pullback.fst f _)` satisfies `I.comap (pullback.fst f _) = J` (`comap_map_pullback_fst_of_galois_invariant`).
3. **Galois action on abelian varieties**: transport of `baseChangeFieldAut` to `abelianBaseChangeAut A L σ : (A.baseChange L).toScheme ≅ (A.baseChange L).toScheme`, its compatibility with `baseChangeProj`, `baseChangeRationalPointsMap`, and `translateSubscheme`.
4. **Galois descent of abelian subvarieties**: if `K` has characteristic `0` and `B'` is a `Gal(Ω/K)`-invariant abelian subvariety of `A.baseChange Ω` (for `Ω = AlgebraicClosure K`), then `B := B'.map (baseChangeProj Ω A)` is an abelian subvariety of `A` over `K` with `baseChangeSubscheme Ω A B = B'` (`isAbelianSubvariety_map_of_galois_invariant`).

**Main declarations**

- `AlgebraicGeometry.Scheme.IdealSheafData.comap_pullback_fst_le_iff`
- `AlgebraicGeometry.Scheme.IdealSheafData.comap_map_pullback_fst_of_galois_invariant`
- `TauCeti.AlgebraicGeometry.AbelianVariety.abelianBaseChangeAut`
- `PaperLib.AlgebraicGeometry.AbelianVariety.baseChangeSubscheme_le_iff`
- `PaperLib.AlgebraicGeometry.AbelianVariety.baseChangeSubscheme_map_of_galois_invariant`
- `TauCeti.AlgebraicGeometry.AbelianVariety.isAbelianSubvariety_map_of_galois_invariant`

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Faltings 1991](https://doi.org/10.2307/2944319), *Diophantine Approximation on Abelian Varieties*; [Raynaud 1983](https://doi.org/10.1007/bf01393342), *Courbes sur une variété abélienne et points de torsion*; [McQuillan 1995](https://doi.org/10.1007/bf01241125), *Division points on semi-abelian varieties*; [Faltings 1994](https://doi.org/10.1016/b978-0-12-197270-7.50012-7), *The General Case of S. Lang's Conjecture*; [Vojta 1996](https://doi.org/10.1007/s002220050092), *Integral points on subvarieties of semiabelian varieties, I*; [Rémond 2000](https://doi.org/10.1007/s002220000095), *Décompte dans une conjecture de Lang*; [Caporaso, Harris & Mazur 1997](https://doi.org/10.1090/s0894-0347-97-00195-1), *Uniformity of rational points*


### Call–Silverman Dynamical Canonical Heights and Abelian Néron–Tate Averaging

`PaperLib.NumberTheory.FaltingsMordell.CallSilverman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FaltingsMordell/CallSilverman.lean) · 79 public theorems · 9 definitions · 932 lines

Flags: 1 formalization caveat

This file develops the Call–Silverman telescoping construction of dynamical canonical heights for arbitrary self-maps `φ : X → X` with real scaling factor `d > 1`, proves uniform convergence, eigenfunction uniqueness, Northcott invariance, and preperiodic vanishing, and specializes the theory to approximate-parallelogram heights on commutative groups `G`, producing the abelian Néron–Tate quadratic height, bilinear pairing, torsion kernel characterization, Cauchy–Schwarz inequality, and positive-definite Gram matrices modulo torsion.

**Main declarations**

- `Height.IsQuasiScalingHeight`, `Height.dynamicalHeight`: `(φ, d)`-quasi-scaling heights and the telescoping Call–Silverman dynamical canonical height.
- `Height.summable_dynamicalHeight_term`, `Height.dynamicalHeight_partialSum_eq`, `Height.abs_div_pow_sub_dynamicalHeight_le`, `Height.tendstoUniformly_dynamicalHeight`: summability, partial-sum telescoping, explicit geometric error bound, and uniform convergence.
- `Height.dynamicalHeight_apply_map`, `Height.dynamicalHeight_iterate`, `Height.eq_dynamicalHeight_iff`, `Height.northcott_dynamicalHeight_iff`, `Height.dynamicalHeight_eq_zero_iff_exists_iterate_eq`: exact scaling, uniqueness, Northcott invariance, and preperiodic vanishing.
- `Height.IsApproxParallelogramHeight`, `Height.abelianCanonicalHeight`, `Height.abelianNeronTatePairing`, `Height.abelianCanonicalHeightQuadratic`, `Height.abelianNeronTateBilin`, `Height.abelianNeronTateModTorsion`: abelian Néron–Tate canonical height, `ℤ`-quadratic form, `ℤ`-bilinear pairing, and quotient pairing modulo torsion.
- `Height.abelianCanonicalHeight_naiveHeight_eq_canonicalHeight`: agreement with `WeierstrassCurve.Affine.Point.canonicalHeight` on elliptic curves.
- `Height.abelianNeronTatePairing_sq_le_of_bddBelow`, `Height.abelianNeronTatePairing_sq_le_of_northcott`, `Height.abelianCanonicalHeight_neg_sq_int_one_lt_zero`: Cauchy–Schwarz inequality and sharpness counterexample `h(x) = -x^2` on `ℤ`.
- `Height.abelianCanonicalHeight_eq_zero_iff_mem_torsion`, `Height.finite_torsion_of_northcott`, `Height.finite_quotient_torsion`, `Height.free_quotient_torsion`, `Height.abelianNeronTateGramMatrix`, `Height.posDef_abelianNeronTateGramMatrix`, `Height.det_abelianNeronTateGramMatrix_pos`: torsion kernel, finiteness of torsion, freeness of `G ⧸ Submodule.torsion ℤ G`, and positive-definite Gram matrix.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.CallSilverman (Call–Silverman Dynamical Canonical Heights and Abelian Néron–Tate Averaging). (15 declarations; Néron 1965; Kawaguchi & Silverman 2015; Hindry & Silverman 2000)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.CallSilverman (Call–Silverman Dynamical Canonical Heights and Abelian Néron–Tate Averaging). (15 declarations; Néron 1965; Kawaguchi & Silverman 2015; Hindry & Silverman 2000)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.CallSilverman (Call–Silverman Dynamical Canonical Heights and Abelian Néron–Tate Averaging). (15 declarations; Néron 1965; Kawaguchi & Silverman 2015; Hindry & Silverman 2000)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.CallSilverman (Call–Silverman Dynamical Canonical Heights and Abelian Néron–Tate Averaging). (15 declarations; Néron 1965; Kawaguchi & Silverman 2015; Hindry & Silverman 2000)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.CallSilverman (Call–Silverman Dynamical Canonical Heights and Abelian Néron–Tate Averaging). (15 declarations; Néron 1965; Kawaguchi & Silverman 2015; Hindry & Silverman 2000)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.CallSilverman (Call–Silverman Dynamical Canonical Heights and Abelian Néron–Tate Averaging). (4 declarations; Néron 1965; Kawaguchi & Silverman 2015; Hindry & Silverman 2000)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Néron 1965](https://doi.org/10.2307/1970644), *Quasi-fonctions et Hauteurs sur les Varietes Abeliennes*; [Kawaguchi & Silverman 2015](https://doi.org/10.1090/tran/6596), *Dynamical canonical heights for Jordan blocks, arithmetic degrees of orbits, and nef canonical heights on abelian varieties*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*


### Faltings's Theorem on Algebraic Curves, Riemann--Hurwitz Escalation, and the Genus Trichotomy

`PaperLib.NumberTheory.FaltingsMordell.CurveFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FaltingsMordell/CurveFiniteness.lean) · 47 public theorems · 4 definitions · 1,464 lines

Flags: 6 results depend on megatheorems

This module formulates the scheme-theoretic Faltings--Mordell property over an arbitrary field `K` (`HasFaltingsMordell K`), deduces Faltings's theorem over algebraic number fields (`hasFaltingsMordell_of_numberField`) as a `@[megatheorem_corollary]` from Albanese existence for pointed smooth proper curves (`exists_albanese_of_smoothProperCurve`) and Faltings's subvariety / Mordell--Lang theorem (`faltings_abelianSubvariety_corollaries`), together with its further `@[megatheorem_corollary]` consequences, and establishes unconditionally (under standard Lean axioms):

1. **Cohomological genus finiteness instances**: automatic `FiniteDimensional` instances on `H¹(X, 𝒪_X)` for smooth proper connected curves, smooth proper geometrically integral curves, and regular proper integral curves, allowing `X.genus K` to elaborate without manual finiteness plumbing.
2. **Functoriality and finite-field validity**: finite-fiber and preimmersion pullback of rational point finiteness, stability of curve hypotheses and cohomological genus under arbitrary field extensions (`K ↪ L`) together with base-change descent of `HasFaltingsMordell`, unconditional finiteness of `K`-rational points on quasi-compact locally-of-finite-type schemes over finite fields (`instHasFaltingsMordellOfFinite`, `hasFaltingsMordell_zmod`), and failure of `HasFaltingsMordell` over algebraically closed fields of characteristic different from `2` and `5`.
3. **Riemann--Hurwitz genus escalation**: hyperbolic Euler-characteristic supermultiplicativity `[F' : F] * (g(F) - 1) ≤ g(F') - 1`, monotonicity `g(F) ≤ g(F')`, strict higher-genus growth `[F' : F] + 1 ≤ g(F')` and `g(F) < g(F')` when `g(F) ≥ 2` and `[F' : F] ≥ 2`, and entry of ramified elliptic covers (`g(F) = 1`, `Diff(F'/F) ≠ 0`) into the Faltings regime `g(F') ≥ 2`.
4. **Sharpness across the genus trichotomy**:
- In genus `g(X) = 0` over any infinite field `K`, a regular proper curve `X` has infinitely many `K`-rational points if and only if `X(K)` is nonempty, in which case `X(K) ≃ OnePoint K` (witnessed by `ℙ¹_K` of genus `0`).
- In genus `g = 1` over any field `K`, the projective Weierstrass model `W.projModel` of an elliptic curve `W` is proper, smooth of relative dimension `1`, and geometrically integral of genus `1` with `W.projModel(K) ≃ W.toAffine.Point`; specialized to Cremona curve `37a1` (`y² + y = x³ - x`) over `ℚ`, the point `P₀ = (0, 0)` has infinite additive order, strictly positive canonical Néron--Tate height, and generates infinitely many `ℚ`-rational points on the projective scheme.

**Main definitions**

- `AlgebraicGeometry.HasFaltingsMordell`: the Faltings--Mordell property for a field `K` (with `AlgebraicGeometry.hasFaltingsMordell_iff` and `AlgebraicGeometry.HasFaltingsMordell.finite_rationalPoint_of_two_le_genus`).
- `AlgebraicGeometry.rationalPointBaseChangeEmbed`, `AlgebraicGeometry.rationalPointPullbackEmbed`: injective scalar-extension embeddings of `K`-rational points into base-change pullbacks over field extensions `K ↪ L`.
- `AlgebraicGeometry.rationalPointProjModelEquiv`: canonical equivalence between the `K`-rational points of the projective Weierstrass scheme `W.projModel` and `W.toAffine.Point`.

**Main results**

- Cohomological genus finiteness instances: `AlgebraicGeometry.instFiniteDimensionalCohomologyOneTrivialOfSmooth`, `AlgebraicGeometry.instFiniteDimensionalCohomologyOneTrivialOfGeometricallyIntegral`, `AlgebraicGeometry.instFiniteDimensionalCohomologyOneTrivialOfIsCurveOver`.
- Faltings's theorem (`megatheorem`) and `@[megatheorem_corollary]` consequences: `AlgebraicGeometry.hasFaltingsMordell_of_numberField`, `AlgebraicGeometry.hasFaltingsMordell_rat`, `AlgebraicGeometry.finite_rationalPoint_of_numberField`, `AlgebraicGeometry.finite_rationalPoint_of_finite_fibers_of_numberField`, `AlgebraicGeometry.finite_rationalPoint_of_isPreimmersion_of_numberField`, `AlgebraicGeometry.hasFaltingsMordell_of_ringHom_numberField`.
- Functoriality, base-change descent, finite-field validity, and algebraically closed field separation (under standard Lean axioms): `AlgebraicGeometry.finite_rationalPoint_of_finite_fibers`, `AlgebraicGeometry.finite_rationalPoint_of_isPreimmersion`, `AlgebraicGeometry.isProper_of_isPullback_specMap`, `AlgebraicGeometry.smoothOfRelativeDimension_one_of_isPullback_specMap`, `AlgebraicGeometry.geometricallyIntegral_of_isPullback_specMap`, `AlgebraicGeometry.genus_eq_of_isPullback_specMap`, `AlgebraicGeometry.instIsProperPullbackOver`, `AlgebraicGeometry.instSmoothOfRelativeDimensionPullbackOver`, `AlgebraicGeometry.instGeometricallyIntegralPullbackOver`, `AlgebraicGeometry.isPullback_pullback_specMap`, `AlgebraicGeometry.genus_pullback_specMap_eq`, `AlgebraicGeometry.rationalPointBaseChangeEmbed_injective`, `AlgebraicGeometry.rationalPointPullbackEmbed_injective`, `AlgebraicGeometry.HasFaltingsMordell.of_fieldExtension`, `AlgebraicGeometry.HasFaltingsMordell.of_ringHom`, `AlgebraicGeometry.hasFaltingsMordell_congr`, `AlgebraicGeometry.finite_rationalPoint_of_finite`, `AlgebraicGeometry.instHasFaltingsMordellOfFinite`, `AlgebraicGeometry.hasFaltingsMordell_zmod`, `AlgebraicGeometry.not_hasFaltingsMordell_of_isAlgClosed`, `AlgebraicGeometry.not_hasFaltingsMordell_algebraicClosure_rat`.
- Riemann--Hurwitz genus escalation (under standard Lean axioms): `TauCeti.finrank_mul_genus_sub_one_le`, `TauCeti.genus_le_genus_of_same_constants`, `TauCeti.finrank_add_one_le_genus`, `TauCeti.three_le_genus_of_two_le_genus`, `TauCeti.genus_lt_genus_of_two_le_genus`, `TauCeti.two_le_genus_of_genus_eq_one_of_different_ne_zero`.
- Sharpness across genus `0` and genus `1` (under standard Lean axioms): `AlgebraicGeometry.nonempty_rationalPoint_equiv_onePoint_of_genus_eq_zero`, `AlgebraicGeometry.rationalPoint_nonempty_iff_infinite_of_genus_eq_zero`, `AlgebraicGeometry.genus_projectiveLine_eq_zero`, `AlgebraicGeometry.infinite_rationalPoint_projectiveLine`, `AlgebraicGeometry.isProper_projModel_over`, `AlgebraicGeometry.smoothOfRelativeDimension_one_projModel_over`, `AlgebraicGeometry.geometricallyIntegral_projModel_over`, `AlgebraicGeometry.genus_projModel_eq_one`, `AlgebraicGeometry.genus_projModel_curve37a1_rat`, `AlgebraicGeometry.canonicalHeight_curve37a1Point_pos`, `AlgebraicGeometry.infinite_rationalPoint_curve37a1`.

**Literature-linked results**

- *theorem, exact match* — Faltings's finiteness theorem (Mordell's conjecture, Faltings 1983, Invent. Math. 73, no. 3, 349-366, Satz 7; English translation in Arithmetic Geometry, 1986, Theorem 7): proved as a @[megatheorem_corollary] from Albanese existence for pointed smooth proper curves and Faltings's subvariety / Mordell-Lang theorem. (1 declaration; Faltings 1983; Faltings 1986; Faltings & Wüstholz 1984)
- *theorem, close match* — Direct corollaries of Faltings's finiteness theorem over number fields, subfields of number fields, finite-fiber morphisms, and preimmersions. (6 declarations; Faltings 1983; Faltings 1986; Faltings & Wüstholz 1984)
- *theorem, close match* — Finite-fiber pullback and base-change stability of properness, smoothness, geometric integrality, cohomological genus, and rational-point embeddings. (14 declarations; Liu & Erné 2002; Hartshorne 1977; Hindry & Silverman 2000)
- *theorem, close match* — Field-extension descent of HasFaltingsMordell, unconditional validity over finite fields, and failure over algebraically closed fields of characteristic different from 2 and 5. (7 declarations; Liu & Erné 2002; Hindry & Silverman 2000)
- *theorem, close match* — Riemann-Hurwitz genus escalation bounds for finite separable covers of one-variable algebraic function fields preserving the exact constant field. (6 declarations; Hartshorne 1977; Liu & Erné 2002)
- *theorem, close match* — Sharpness of the genus-two threshold in genus zero (P^1_K) and genus one (projective Weierstrass elliptic curves and Cremona curve 37a1 over Q). (13 declarations; Silverman 2009; Hindry & Silverman 2000; Liu & Erné 2002)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Liu & Erné 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Faltings 1983](https://doi.org/10.1007/bf01388432), *Endlichkeitssatze fur abelsche Varietaten uber Zahlkorpern*; [Faltings 1986](https://doi.org/10.1007/978-1-4613-8655-1_2), *Finiteness Theorems for Abelian Varieties over Number Fields*; [Faltings & Wüstholz 1984](https://doi.org/10.1007/978-3-322-83918-3), *Rational Points*


### Generalized Diagonal Fermat Curves and Primitive Integer Solutions

`PaperLib.NumberTheory.FaltingsMordell.DiagonalFermat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FaltingsMordell/DiagonalFermat.lean) · 39 public theorems · 4 definitions · 629 lines

Flags: 2 results depend on megatheorems

This module extends the smooth projective plane curve and Fermat curve infrastructure of `PaperLib.NumberTheory.FaltingsMordell.FermatCurve` to generalized diagonal Fermat curves `a X₀ⁿ + b X₁ⁿ + c X₂ⁿ = 0` over commutative rings, fields, algebraic number fields, and `ℤ`:

1. **Diagonal Fermat polynomials and nonsingularity**: defines `diagonalFermatPoly R a b c n`, establishes homogeneity, evaluation, base-change map, dehomogenizations, partial derivatives, universal nonsingularity and irreducibility when `a, b, c, n ≠ 0` in `K`, and sharpness counterexamples showing that vanishing of any coefficient destroys universal nonsingularity for all `n ≥ 2`.
2. **Diagonal Fermat projective curves and `HasFaltingsMordell` finiteness**: defines `diagonalFermatCurve R a b c n`, establishes properness, smoothness of relative dimension `1`, geometric integrality, the cohomological genus formula `(n - 1) * (n - 2) / 2`, and (Lean with standard axioms) finiteness of projective `K`-rational points and affine solutions under `HasFaltingsMordell K` for `n ≥ 4`.
3. **Primitive integer solutions, number-field corollaries, and sharpness**: defines the projective and nonzero-coordinate primitive integer solution sets `projPrimitiveDiagonalFermatSolutions` and `primitiveDiagonalFermatSolutions`, characterizes triple coprimality via the unit ideal `Ideal.span {x, y, z} = ⊤`, transfers finiteness from `HasFaltingsMordell ℚ` across all three affine charts via `2`-to-`1` primitive fibers, deduces unconditional `@[megatheorem_corollary]` finiteness over number fields and `ℤ`, and proves sharpness under standard Lean axioms witnesses at `n = 1`, `n = 2` (Pythagorean triples), and `c = 0` (`n = 4`).

**Main declarations**

- `TauCeti`: `diagonalFermatPoly`, `diagonalFermatPoly_def`, `isHomogeneous_diagonalFermatPoly`, `aeval_diagonalFermatPoly`, `eval_diagonalFermatPoly`, `map_diagonalFermatPoly`, `diagonalFermatPoly_one_one_neg_one`, `dehomogenize_zero_diagonalFermatPoly`, `dehomogenize_one_diagonalFermatPoly`, `dehomogenize_two_diagonalFermatPoly`, `aeval_pderiv_zero_diagonalFermatPoly`, `aeval_pderiv_one_diagonalFermatPoly`, `aeval_pderiv_two_diagonalFermatPoly`, `exists_aeval_pderiv_diagonalFermatPoly_ne_zero`, `isUniversallyNonsingular_diagonalFermatPoly`, `instIsUniversallyNonsingularDiagonalFermatPoly`, `irreducible_diagonalFermatPoly`, `not_isUniversallyNonsingular_diagonalFermatPoly_of_eq_zero_left`, `not_isUniversallyNonsingular_diagonalFermatPoly_of_eq_zero_mid`, `not_isUniversallyNonsingular_diagonalFermatPoly_of_eq_zero_right`
- `TauCeti.AlgebraicGeometry` (under standard Lean axioms): `diagonalFermatCurve`, `diagonalFermatCurve_def`, `isProper_diagonalFermatCurve_over`, `smoothOfRelativeDimension_one_diagonalFermatCurve`, `geometricallyIntegral_diagonalFermatCurve`, `genus_diagonalFermatCurve_of_neZero`, `genus_diagonalFermatCurve`, `finite_rationalPoint_diagonalFermatCurve`, `finite_diagonalFermat_affine_solutions`, `projPrimitiveDiagonalFermatSolutions`, `projPrimitiveDiagonalFermatSolutions_def`, `mem_projPrimitiveDiagonalFermatSolutions_iff`, `primitiveDiagonalFermatSolutions`, `primitiveDiagonalFermatSolutions_def`, `mem_primitiveDiagonalFermatSolutions_iff`, `primitiveDiagonalFermatSolutions_subset_proj`, `gcd_triple_eq_one_iff_ideal_span_eq_top`, `finite_projPrimitiveDiagonalFermatSolutions_of_hasFaltingsMordell`, `finite_primitiveDiagonalFermatSolutions_of_hasFaltingsMordell`, `infinite_projPrimitiveDiagonalFermatSolutions_one`, `infinite_primitiveDiagonalFermatSolutions_two`, `infinite_projPrimitiveDiagonalFermatSolutions_zero_coeff`
- `TauCeti.AlgebraicGeometry` (`@[megatheorem_corollary]`): `finite_diagonalFermat_of_numberField`, `finite_diagonalFermat_primitive_solutions`

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.DiagonalFermat (Generalized Diagonal Fermat Curves and Primitive Integer Solutions). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.DiagonalFermat (Generalized Diagonal Fermat Curves and Primitive Integer Solutions). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.DiagonalFermat (Generalized Diagonal Fermat Curves and Primitive Integer Solutions). (9 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Liu & Erné 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Faltings 1986](https://doi.org/10.1007/978-1-4613-8655-1_2), *Finiteness Theorems for Abelian Varieties over Number Fields*; [Faltings & Wüstholz 1984](https://doi.org/10.1007/978-3-322-83918-3), *Rational Points*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mumford 1965](https://doi.org/10.2307/2373258), *A Remark on Mordell's Conjecture*; [Caporaso, Harris & Mazur 1997](https://doi.org/10.1090/s0894-0347-97-00195-1), *Uniformity of rational points*


### Smooth Projective Plane Curves, the Fermat Curve, and Filaseta's Multiples Theorem

`PaperLib.NumberTheory.FaltingsMordell.FermatCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FaltingsMordell/FermatCurve.lean) · 70 public theorems · 9 definitions · 971 lines

Flags: 11 results depend on megatheorems

This module connects `HasFaltingsMordell K` and Faltings's theorem (`hasFaltingsMordell_of_numberField`, `hasFaltingsMordell_rat`) to smooth projective plane curves `C_G = Proj (K[X₀, X₁, X₂] ⧸ (G))` (`TauCeti.AlgebraicGeometry.projectivePlaneCurve hG`), specializes to the Fermat curve `X₀ⁿ + X₁ⁿ - X₂ⁿ = 0`, and deduces unconditional `@[megatheorem_corollary]` forms of Mordell's finiteness corollary and Filaseta's 1984 asymptotic multiples theorem alongside (under standard Lean axioms) base-case and sharpness witnesses:

1. **Universal nonsingularity and smooth plane curves**: defines `IsUniversallyNonsingular G`, proves base-change pullback and geometric integrality of `projectivePlaneCurve hG`, the genus formula `g(C_G) = (d - 1)(d - 2) / 2`, injective affine-chart point maps `affineChartPoint`, and finiteness of `C_G(K)` and each chart zero locus for `d ≥ 4` (both conditionally under `HasFaltingsMordell K` and unconditionally over arbitrary number fields).
2. **The Fermat curve, finite-field base case, and complex infinitude**: defines `fermatPoly R n` and `fermatCurve R n`, proves the domain nonsingularity criterion `(n : A) ≠ 0` (`n ≥ 2`), deduces smoothness, geometric integrality, `g(C_{F_n}) = (n - 1)(n - 2) / 2` when `(n : K) ≠ 0`, finiteness of `fermatCurve K n` over number fields (`n ≥ 4`), the (under standard Lean axioms) finite-field base case `fermatCurve (ZMod 5) 4` (genus `3` and finite `ZMod 5`-points), and complex infinitude of `fermatCurve ℂ 4` refuting `HasFaltingsMordell ℂ`.
3. **Mordell's corollary, Filaseta's multiples theorem, and `n = 2` sharpness**: proves conditional (`HasFaltingsMordell ℚ`) and unconditional (`@[megatheorem_corollary]`) finiteness of coprime integer solutions to `aⁿ + bⁿ = cⁿ` (`n ≥ 4`), `FermatLastTheoremFor (k * n)` for large `k`, `FermatLastTheoremFor (p ^ r)` for large `r`, and the (under standard Lean axioms) `n = 2` sharpness witness that primitive Pythagorean triples `(a, b, c) ∈ ℤ³` are infinite.

**Main declarations**

- `IsUniversallyNonsingular`, `isUniversallyNonsingular_def`, `isUniversallyNonsingular_iff`, `IsUniversallyNonsingular.map`, `IsUniversallyNonsingular.irreducible`, `isUniversallyNonsingular_iff_algebraicClosure`, `isUniversallyNonsingular_X`, `not_isUniversallyNonsingular_X_pow`, `exists_isUniversallyNonsingular_rat`, `exists_not_isUniversallyNonsingular_rat`
- `projectivePlaneCurve`: `baseChangeMap`, `isPullback_baseChangeMap`, `instSmoothOfRelativeDimensionOne`, `smoothOfRelativeDimension_one`, `geometricallyIntegral`, `instGeometricallyIntegral`, `genus_of_neZero`, `genus_of_isUniversallyNonsingular`, `affineChartAlgHom`, `affineChartPoint`, `eq_of_affineChartPoint_eq`, `affineChartPoint_injective`, `finite_rationalPoint`, `finite_dehomogenize_zeros`, `finite_rationalPoint_of_numberField`, `finite_dehomogenize_zeros_of_numberField`
- `fermatPoly`, `isHomogeneous_fermatPoly`, `exists_aeval_pderiv_fermatPoly_ne_zero`, `forall_exists_aeval_pderiv_fermatPoly_ne_zero_iff`, `isUniversallyNonsingular_fermatPoly`, `irreducible_fermatPoly`, `fermatCurve`, `isProper_fermatCurve_over`, `smoothOfRelativeDimension_one_fermatCurve`, `geometricallyIntegral_fermatCurve`, `genus_fermatCurve`, `finite_rationalPoint_fermatCurve_of_numberField`, `finite_rationalPoint_fermatCurve_four_zmod_five`, `infinite_rationalPoint_fermatCurve_of_isAlgClosed`, `genus_fermatCurve_four_complex`, `infinite_rationalPoint_fermatCurve_four_complex`, `not_hasFaltingsMordell_complex`
- `HasFaltingsMordell` ((under standard Lean axioms) bridge) & `AlgebraicGeometry` (`@[megatheorem_corollary]`): `finite_coprime_int_fermat_solutions`, `finite_isCoprime_int_fermat_solutions`, `finite_coprime_nat_fermat_solutions`, `finite_coprime_pos_nat_fermat_solutions`, `exists_fermatLastTheoremFor_mul`, `exists_forall_pos_pow_mul_add_ne`, `exists_fermatLastTheoremFor_prime_pow`, `exists_forall_pos_prime_pow_add_ne`, plus `infinite_coprime_int_fermat_solutions_two` (sharpness under standard Lean axioms witness)

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.FermatCurve (Smooth Projective Plane Curves, the Fermat Curve, and Filaseta's Multiples Theorem). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.FermatCurve (Smooth Projective Plane Curves, the Fermat Curve, and Filaseta's Multiples Theorem). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.FermatCurve (Smooth Projective Plane Curves, the Fermat Curve, and Filaseta's Multiples Theorem). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.FermatCurve (Smooth Projective Plane Curves, the Fermat Curve, and Filaseta's Multiples Theorem). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.FermatCurve (Smooth Projective Plane Curves, the Fermat Curve, and Filaseta's Multiples Theorem). (10 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Liu & Erné 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Faltings 1986](https://doi.org/10.1007/978-1-4613-8655-1_2), *Finiteness Theorems for Abelian Varieties over Number Fields*; [Faltings & Wüstholz 1984](https://doi.org/10.1007/978-3-322-83918-3), *Rational Points*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mumford 1965](https://doi.org/10.2307/2373258), *A Remark on Mordell's Conjecture*; [Caporaso, Harris & Mazur 1997](https://doi.org/10.1090/s0894-0347-97-00195-1), *Uniformity of rational points*


### Galois Characterization of Isogeny Classes and `ℓ`-Independence via Faltings's Theorem

`PaperLib.NumberTheory.FaltingsMordell.GaloisIsogeny` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FaltingsMordell/GaloisIsogeny.lean) · 32 public theorems · 3 definitions · 958 lines

Flags: 3 results depend on megatheorems

This module derives the rational Tate-isogeny theorem, general Galois characterization of `K`-isogeny classes, and `ℓ`-independence corollaries from `faltings_tate_hom_bijective` (a corollary of the registered megatheorem `faltings_tate`) on canonical `AbelianVariety`, `IsogenyCategory`, and `TauCeti.TateModule` carriers.

**Main declarations**

- standard Lean axioms Tate-module finiteness/freeness, rational Hom map, and Tate-bijection transfers: `TauCeti.TateModule.finite_level_of_finite_torsionBy`, `TauCeti.TateModule.finite_of_finite_torsionBy`, `TauCeti.TateModule.isTorsionFree`, `TauCeti.TateModule.free_of_finite_torsionBy`, `finite_torsionBy_pointGroup`, `finite_pointTateModule`, `free_pointTateModule`, `finiteDimensional_rationalTateModule`, `baseChangeIntertwiningMap`, `ratHomToRationalTateIntertwiningMap`, `bijective_ratHomToRationalTateIntertwiningMap_of_tateHom_bijective`, `ratHomRationalTateLinearEquivOfBijective`, `finiteDimensional_ratHom_of_tateHom_bijective`, `finrank_rationalTateIntertwiningMap_eq_finrank_ratHom_of_tateHom_bijective`, `areIsogenous_iff_nonempty_isogenyCategory_iso`, `AreIsogenous.symm_of_charZero`.
- `@[megatheorem_corollary]` Galois isogeny and `ℓ`-independence consequences: `faltings_ratHom_tate_consequences`, `areIsogenous_iff_nonempty_rationalGaloisTateEquiv`, `faltings_tate_ell_independence`.
- Witnesses (under standard Lean axioms): `exists_rat_elliptic_finite_free_tateModule`, `subsingleton_pointTateModule_trivial`, `finrank_rationalTateModule_trivial`, `ratHomToRationalTateIntertwiningMap_bijective_trivial_left`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.GaloisIsogeny (Galois Characterization of Isogeny Classes and ℓ-Independence via Faltings's Theorem). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.GaloisIsogeny (Galois Characterization of Isogeny Classes and ℓ-Independence via Faltings's Theorem). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.GaloisIsogeny (Galois Characterization of Isogeny Classes and ℓ-Independence via Faltings's Theorem). (2 declarations; Faltings 1986; Faltings & Wüstholz 1984; Neukirch 1999)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Faltings 1986](https://doi.org/10.1007/978-1-4613-8655-1_2), *Finiteness Theorems for Abelian Varieties over Number Fields*; [Faltings & Wüstholz 1984](https://doi.org/10.1007/978-3-322-83918-3), *Rational Points*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Hyperelliptic Curves and Faltings's Affine Finiteness Theorem

`PaperLib.NumberTheory.FaltingsMordell.HyperellipticCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FaltingsMordell/HyperellipticCurve.lean) · 22 public theorems · 11 definitions · 832 lines

Flags: 3 results depend on megatheorems

This module constructs the two-chart scheme model `hyperellipticCurve hf hd` of $y^2 = f(x)$ over an arbitrary field `K`, proves its properness, smoothness, geometric integrality, genus formula $g = \lfloor (\deg f - 1) / 2 \rfloor$, and injective affine rational-point map under standard Lean axioms, and deduces Faltings's finiteness theorem for $\{(x, y) \in K^2 \mid y^2 = f(x)\}$ when $\deg f \ge 5$ both conditionally under `HasFaltingsMordell K` (under standard Lean axioms) and over algebraic number fields (`@[megatheorem_corollary]`).

**Main declarations**

- `AlgebraicGeometry.affineHyperellipticPoints`, `AlgebraicGeometry.hyperellipticCurve`, `AlgebraicGeometry.genus_hyperellipticCurve`, `AlgebraicGeometry.smoothOfRelativeDimension_one_hyperellipticCurve`, `AlgebraicGeometry.geometricallyIntegral_hyperellipticCurve`, `AlgebraicGeometry.hyperellipticAffinePoint_injective`
- `AlgebraicGeometry.finite_rationalPoint_hyperellipticCurve`, `AlgebraicGeometry.finite_affineHyperellipticPoints_of_separable`, `AlgebraicGeometry.finite_affineHyperellipticPoints`, `AlgebraicGeometry.finite_isSquare_eval`, `AlgebraicGeometry.finite_affineHyperellipticPoints_of_numberField`, `AlgebraicGeometry.finite_isSquare_eval_of_numberField`
- `AlgebraicGeometry.genus_hyperellipticCurve_X_pow_six_add_one`, `AlgebraicGeometry.finite_affineHyperellipticPoints_X_pow_six_add_one_of_finite`, `AlgebraicGeometry.infinite_affineHyperellipticPoints_X_rat`, `AlgebraicGeometry.infinite_affineHyperellipticPoints_X_pow_six_rat`

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.HyperellipticCurve (Hyperelliptic Curves and Faltings's Affine Finiteness Theorem). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.HyperellipticCurve (Hyperelliptic Curves and Faltings's Affine Finiteness Theorem). (7 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Liu & Erné 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Faltings 1986](https://doi.org/10.1007/978-1-4613-8655-1_2), *Finiteness Theorems for Abelian Varieties over Number Fields*; [Faltings & Wüstholz 1984](https://doi.org/10.1007/978-3-322-83918-3), *Rational Points*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mumford 1965](https://doi.org/10.2307/2373258), *A Remark on Mordell's Conjecture*; [Caporaso, Harris & Mazur 1997](https://doi.org/10.1090/s0894-0347-97-00195-1), *Uniformity of rational points*


### Mumford's Gap Principle and Logarithmic Counting in Euclidean Space

`PaperLib.NumberTheory.FaltingsMordell.MumfordGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FaltingsMordell/MumfordGap.lean) · 44 public theorems · 3 definitions · 814 lines

Flags: 2 formalization caveats

This file develops Mumford's 1965 Euclidean spherical-cap and norm-gap method for subsets of a real inner product space `(E, ⟨·, ·⟩)` satisfying a bilinear curvature inequality `⟨x, y⟩ ≤ θ (‖x‖² + ‖y‖²) + c` on distinct pairs (`Height.IsMumfordSet`). When `0 ≤ θ` and `2 θ < α`, distinct `α`-aligned vectors above an explicit threshold `Height.mumfordGapThreshold` exhibit a uniform multiplicative norm gap `Height.mumfordGapFactor θ α > 1` (notably independent of `c`), forcing exponential norm growth inside narrow cones. Combining this exponential gap with a compactness cover of `E \ {0}` by finitely many narrow radial cones in finite dimension yields Mumford's `O(log B)` bound on squared-norm sublevel sets for `0 ≤ θ < 1 / 2`, together with geometric-progression sharpness at `θ = 1 / 4` and polynomial-growth breakdown at the critical elliptic threshold `θ = 1 / 2`.

**Main declarations**

- `Height.IsMumfordSet`, `Height.isMumfordSet_def`, `Height.isMumfordSet_iff`, `Height.IsMumfordSet.mono`, `Height.IsMumfordSet.mono_params`, `LinearIsometry.isMumfordSet_image_iff`: `(θ, c)`-Mumford subsets and permanence properties.
- `Height.mumfordGapFactor`, `Height.mumfordGapThreshold`, `Height.one_lt_mumfordGapFactor`, `Height.mumfordGapThreshold_pos`, `Height.IsMumfordSet.mul_div_norm_le`, `Height.IsMumfordSet.mumfordGapFactor_mul_norm_le`, `Height.IsMumfordSet.norm_ne_norm`, `Height.exists_norm_gap_of_lt`, `Height.IsMumfordSet.exists_norm_gap`: explicit gap factor `ρ > 1` (independent of `c`), threshold `R₀ > 0`, and narrow-cone norm-gap theorems.
- `Height.pow_card_sub_one_mul_le_of_norm_gap`, `Height.IsMumfordSet.mumfordGapFactor_pow_card_sub_one_mul_le`: exponential norm growth on finite narrow-cone subsets.
- `Height.exists_finite_cone_cover`: finite narrow-cone cover of `E \ {0}` in finite dimension.
- `Height.IsMumfordSet.exists_natCard_norm_sq_le_log`, `Height.IsMumfordSet.exists_card_toFinset_norm_sq_le_log`: Mumford's `O(log B)` counting theorem.
- `Height.mumford_counting_sharp_quarter`, `Height.mumford_counting_breakdown_half`, `Height.exists_isMumfordSet_euclideanSpace_fin_two`, `Height.exists_not_isMumfordSet_euclideanSpace_fin_two`: critical-exponent sharpness at `θ = 1 / 4`, breakdown at `θ = 1 / 2`, and `[Nontrivial]` witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.MumfordGap (Mumford's Gap Principle and Logarithmic Counting in Euclidean Space). (15 declarations; Mumford 1965; Néron 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.MumfordGap (Mumford's Gap Principle and Logarithmic Counting in Euclidean Space). (15 declarations; Mumford 1965; Néron 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.MumfordGap (Mumford's Gap Principle and Logarithmic Counting in Euclidean Space). (14 declarations; Mumford 1965; Néron 1965; Caporaso, Harris & Mazur 1997)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Mumford 1965](https://doi.org/10.2307/2373258), *A Remark on Mordell's Conjecture*; [Néron 1965](https://doi.org/10.2307/1970644), *Quasi-fonctions et Hauteurs sur les Varietes Abeliennes*; [Caporaso, Harris & Mazur 1997](https://doi.org/10.1090/s0894-0347-97-00195-1), *Uniformity of rational points*


### Normalization of Singular Curves and Faltings Finiteness

`PaperLib.NumberTheory.FaltingsMordell.SingularCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FaltingsMordell/SingularCurve.lean) · 33 public theorems · 2 definitions · 692 lines

Flags: 1 result depend on megatheorems

Develops the normalization geometry of potentially singular integral curves over a field `K`, proves `Finite (X(K)) ↔ Finite (X^ν(K))` under standard Lean axioms, and deduces Faltings's finiteness theorem for singular proper geometrically irreducible curves over number fields whose normalization has genus `≥ 2`:

1. **Canonical normalization**: `normalizationCurve X`, `normalizationCurveHom X`, and the inherited `Over S` structure (`instOverNormalizationCurve`).
2. **Under standard Lean axioms, normalization geometry**: finiteness (`isFinite_normalizationCurveHom` via `TauCeti.Ring.IsUniversallyJapanese.of_field`), modification & surjectivity, integrality, properness, dimension `1`, regularity, smoothness of relative dimension `1`, geometric integrality over perfect fields, and normal/smooth isomorphism + genus preservation.
3. **Under standard Lean axioms, rational-point transfer**: `finite_rationalPoint_of_finite_normalization`, `finite_rationalPoint_normalization_of_finite`, `finite_rationalPoint_iff_finite_normalization`, and conditional `HasFaltingsMordell` finiteness.
4. **Singular-curve Faltings finiteness (`@[megatheorem_corollary]`)**: number-field corollaries via `hasFaltingsMordell_of_numberField`.
5. **Witnesses (under standard Lean axioms)**: positive witness on `fermatCurve ℚ 4` (genus `3 ≥ 2`, `IsIso ν`), and genus-`0` sharpness witnesses with infinitely many `ℚ`-points (`fermatCurve ℚ 1`, `ℙ¹_ℚ`).

**Main declarations**

- **Geometry**: `normalizationCurve`, `normalizationCurveHom`, `isFinite_normalizationCurveHom`, `isIntegral_normalizationCurve`, `isProper_normalizationCurve`, `topologicalKrullDim_normalizationCurve`, `isCurveOver_normalizationCurve`, `isRegular_normalizationCurve`, `smoothOfRelativeDimension_one_normalizationCurve`, `geometricallyIrreducible_normalizationCurve`, `geometricallyIntegral_normalizationCurve`, `isIso_normalizationCurveHom_of_smooth`, `genus_normalizationCurve_eq_of_smooth`.
- **Transfer & Faltings**: `finite_rationalPoint_of_finite_normalization`, `finite_rationalPoint_normalization_of_finite`, `finite_rationalPoint_iff_finite_normalization`, `finite_rationalPoint_of_hasFaltingsMordell_of_two_le_genus_normalization`, `finite_rationalPoint_of_hasFaltingsMordell_of_isIntegral_normalization`, `finite_rationalPoint_of_hasFaltingsMordell_of_isReduced_normalization`, `finite_rationalPoint_of_two_le_genus_normalization_of_numberField`.
- **Witnesses**: `genus_normalizationCurve_fermatCurve_four_rat`, `genus_normalizationCurve_fermatCurve_one_rat`, `infinite_rationalPoint_fermatCurve_one_rat`, `genus_normalizationCurve_projectiveLine_rat`, `infinite_rationalPoint_normalizationCurve_projectiveLine_rat`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.SingularCurve (Normalization of Singular Curves and Faltings Finiteness). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.SingularCurve (Normalization of Singular Curves and Faltings Finiteness). (15 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in FaltingsMordell.SingularCurve (Normalization of Singular Curves and Faltings Finiteness). (3 declarations; Faltings 1986; Faltings & Wüstholz 1984; Mumford 1965; Caporaso, Harris & Mazur 1997)

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Liu & Erné 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Faltings 1986](https://doi.org/10.1007/978-1-4613-8655-1_2), *Finiteness Theorems for Abelian Varieties over Number Fields*; [Faltings & Wüstholz 1984](https://doi.org/10.1007/978-3-322-83918-3), *Rational Points*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mumford 1965](https://doi.org/10.2307/2373258), *A Remark on Mordell's Conjecture*; [Caporaso, Harris & Mazur 1997](https://doi.org/10.1090/s0894-0347-97-00195-1), *Uniformity of rational points*


