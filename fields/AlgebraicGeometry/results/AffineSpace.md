# Affine Space

Area `PaperLib.AlgebraicGeometry.AffineSpace` of DeepMind's PaperLib: 19 modules, 598 public theorems, 144 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineBezout` | 25 | Affine Bézout's Theorem, Total-Degree Start Systems, and Linear Homotopy |
| `Basic` | 76 | Global Regular Functions, Units, Flatness, Permanence, and Krull Dimension of Affine Spaces |
| `CumulativeDegree` | 38 | Cumulative Affine Degree, Hypersurface Degree, and Coprime Complete Intersections |
| `DominantFibers` | 31 | Total Quotient Decomposition, Morphism Degree, and Dominant Fibers |
| `FiberBounds` | 5 | Quantitative Projection Fiber Bounds and Separating Equations |
| `GenericFiberCount` | 11 | Characteristic-Zero Generic Fiber Cardinality for Componentwise-Dominant Morphisms |
| `GeometricDegree` | 17 | Heintz Affine Geometric Degree |
| `HomotopyInvariance/CechPullback` | 7 | Scheme-Morphic Pullback of Multiplicative Čech `1`-Cocycles and Glued Line Bundles |
| `HomotopyInvariance/Cuspidal` | 21 | Cuspidal Failure of $\mathbb{A}^1$-Homotopy Invariance over $\mathbb{Q}[t^2, t^3]$ |
| `HomotopyInvariance/Global` | 8 | Global $\mathbb{A}^I$-Homotopy Invariance of Picard Groups and $\mathbb{Z}[\sqrt{-5}]$ Witnesses |
| `InverseDegree` | 7 | Degree Bound for Inverse Polynomial Maps |
| `PolynomialPicard/ClassGroup` | 14 | Algebraic `𝔸^I`-Homotopy Invariance of Ideal Class Groups |
| `PolynomialPicard/Content` | 28 | Coefficient Submodules, Fractional Content Ideals, Dedekind–Mertens, and Gauss–Prague |
| `PolynomialPicard/Picard` | 20 | Ring and Affine Scheme `𝔸^I`-Homotopy Invariance of Picard Groups and `ℤ[√-5]` Witnesses |
| `ProjectionFibers` | 19 | Translation Invariance, Linear Noether Normalization, and Dominant Linear Pullbacks |
| `Punctured` | 89 | Punctured Affine Spaces, Principal Open Covers, and Algebraic Hartogs Rigidity |
| `Relative/Charts` | 57 | Coordinate Charts, Iterated Sums, and Fiber Products of Relative Affine Spaces |
| `Relative/GraphIdeal` | 51 | Polynomial Section Straightening, Graph Ideals, and Quotient Presentations |
| `Relative/Straightening` | 74 | Scheme Sections, Translations, and Geometric Section Straightening |

### Affine Bézout's Theorem, Total-Degree Start Systems, and Linear Homotopy

`PaperLib.AlgebraicGeometry.AffineSpace.AffineBezout` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/AffineBezout.lean) · 25 public theorems · 11 definitions · 1,130 lines

This module develops reusable commutative-algebraic infrastructure for affine Bézout's theorem, total-degree start systems, and linear polynomial homotopy in `MvPolynomial (Fin n) K`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Isolated affine zeros**: `PaperLib.AlgebraicGeometry.AffineSpace.IsIsolatedZero` characterizes an isolated solution of `F : Fin n → MvPolynomial (Fin n) K` via `vanishingIdeal K {p} ∈ (Ideal.span (Set.range F)).minimalPrimes`, and `PaperLib.AlgebraicGeometry.AffineSpace.isIsolatedZero_of_finite_zeroLocus` deduces isolation from finiteness over algebraically closed fields.
2. **Affine Bézout's theorem**: `PaperLib.AlgebraicGeometry.AffineSpace.card_le_prod_totalDegree_of_isIsolatedZero` proves `S.card ≤ ∏ i, d i` over any field `K` for every finite set `S` of isolated zeros when `(F i).totalDegree ≤ d i`, with algebraically closed corollary `PaperLib.AlgebraicGeometry.AffineSpace.ncard_zeroLocus_le_prod_of_finite`.
3. **Total-degree start systems and linear homotopy**: `PaperLib.AlgebraicGeometry.AffineSpace.totalDegreeStartSystem`, `PaperLib.AlgebraicGeometry.AffineSpace.finite_zeroLocus_totalDegreeStartSystem`, `PaperLib.AlgebraicGeometry.AffineSpace.ncard_zeroLocus_totalDegreeStartSystem`, `PaperLib.AlgebraicGeometry.AffineSpace.ncard_zeroLocus_totalDegreeStartSystem_of_charZero`, and `PaperLib.AlgebraicGeometry.AffineSpace.linearHomotopy` with endpoint and degree lemmas.
4. **Witnesses**: `PaperLib.AlgebraicGeometry.AffineSpace.exists_bezout_sharpness_witness_complex` and `PaperLib.AlgebraicGeometry.AffineSpace.exists_infinite_zeroLocus_of_nonisolated`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.AffineSpace.IsIsolatedZero`: isolated affine zero predicate for a square polynomial system `F : Fin n → MvPolynomial (Fin n) K` at `p : Fin n → K`.
- `PaperLib.AlgebraicGeometry.AffineSpace.totalDegreeStartSystem`: the total-degree start system `i ↦ X i ^ d i - C (a i)`.
- `PaperLib.AlgebraicGeometry.AffineSpace.linearHomotopy`: the linear polynomial homotopy `i ↦ C (1 - t) * F i + C (γ * t) * G i`.

**Main results**

- `PaperLib.AlgebraicGeometry.AffineSpace.isIsolatedZero_def`, `PaperLib.AlgebraicGeometry.AffineSpace.isIsolatedZero_iff`, `PaperLib.AlgebraicGeometry.AffineSpace.IsIsolatedZero.eval_eq_zero`, `PaperLib.AlgebraicGeometry.AffineSpace.IsIsolatedZero.vanishingIdeal_mem_minimalPrimes`, `PaperLib.AlgebraicGeometry.AffineSpace.isIsolatedZero_of_finite_zeroLocus`.
- `PaperLib.AlgebraicGeometry.AffineSpace.card_le_prod_totalDegree_of_isIsolatedZero`, `PaperLib.AlgebraicGeometry.AffineSpace.ncard_zeroLocus_le_prod_of_finite`.
- `PaperLib.AlgebraicGeometry.AffineSpace.totalDegreeStartSystem_def`, `PaperLib.AlgebraicGeometry.AffineSpace.totalDegreeStartSystem_apply`, `PaperLib.AlgebraicGeometry.AffineSpace.eval_totalDegreeStartSystem`, `PaperLib.AlgebraicGeometry.AffineSpace.mem_zeroLocus_totalDegreeStartSystem_iff`, `PaperLib.AlgebraicGeometry.AffineSpace.totalDegree_totalDegreeStartSystem_le`, `PaperLib.AlgebraicGeometry.AffineSpace.finite_zeroLocus_totalDegreeStartSystem`, `PaperLib.AlgebraicGeometry.AffineSpace.ncard_zeroLocus_totalDegreeStartSystem`, `PaperLib.AlgebraicGeometry.AffineSpace.ncard_zeroLocus_totalDegreeStartSystem_of_charZero`.
- `PaperLib.AlgebraicGeometry.AffineSpace.linearHomotopy_def`, `PaperLib.AlgebraicGeometry.AffineSpace.linearHomotopy_apply`, `PaperLib.AlgebraicGeometry.AffineSpace.eval_linearHomotopy`, `PaperLib.AlgebraicGeometry.AffineSpace.eval_linearHomotopy_zero`, `PaperLib.AlgebraicGeometry.AffineSpace.eval_linearHomotopy_one`, `PaperLib.AlgebraicGeometry.AffineSpace.mem_zeroLocus_linearHomotopy_zero_iff`, `PaperLib.AlgebraicGeometry.AffineSpace.mem_zeroLocus_linearHomotopy_one_iff`, `PaperLib.AlgebraicGeometry.AffineSpace.totalDegree_linearHomotopy_le`.
- `PaperLib.AlgebraicGeometry.AffineSpace.exists_bezout_sharpness_witness_complex`, `PaperLib.AlgebraicGeometry.AffineSpace.exists_infinite_zeroLocus_of_nonisolated`.

**Literature-linked results**

- *theorem, exact match* — Affine Bézout bound |S| &lt;= prod_i d_i on isolated zeros over arbitrary fields, finite-zero-locus corollary over algebraically closed fields, and sharpness witnesses. (25 declarations; Fulton 1998; Heintz 1983; Schmid 1995)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Schmid 1995](https://doi.org/10.1007/bf02567819), *On the affine Bezout inequality*; [Heintz 1983](https://doi.org/10.1016/0304-3975(83)90002-6), *Definability and fast quantifier elimination in algebraically closed fields*


### Global Regular Functions, Units, Flatness, Permanence, and Krull Dimension of Affine Spaces

`PaperLib.AlgebraicGeometry.AffineSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/Basic.lean) · 76 public theorems · 10 definitions · 1,010 lines

For `n : Type u` and `S : Scheme.{u}`, we establish: (1) `globalPolyRingHom n S` is natural in base change and reindexing, retracted by `coordSection` (splitting `(𝔸(n; S) ↘ S).appTop`), injective on all schemes, and bijective on affine bases (`globalPolyRingEquivOfIsAffine`), affine open preimages (`preimageSectionsRingEquiv`), and QCQS schemes (`globalPolyRingEquiv`); (2) over `[IsReduced S]`, unit pullback gives `globalUnitsMulEquiv` and `preimageUnitsMulEquiv`, failing over `ZMod 4`; and (3) `𝔸(n; S) ↘ S` is flat for all `n`, Noetherian/normal/Cohen–Macaulay/regular properties ascend and descend, and `topologicalKrullDim 𝔸(n; S) = topologicalKrullDim S + Nat.card n` on nonempty locally Noetherian bases for finite `n` (`⊥` when `IsEmpty S`, `⊤` when `Infinite n`).

**Main declarations**

- `AlgebraicGeometry.AffineSpace.preimageIso`, `globalPolyRingHom`, `globalPolyRingEquivOfIsAffine`, `preimageSectionsRingEquiv`, `globalPolyRingEquiv`
- `AlgebraicGeometry.AffineSpace.bijective_unitsMap_over_appTop`, `globalUnitsMulEquiv`, `preimageUnitsMulEquiv`, `not_surjective_unitsMap_over_appTop_Spec_zmod_four`
- `AlgebraicGeometry.AffineSpace.flat_over`, `isLocallyNoetherian_iff`, `isNoetherian_iff_of_finite`, `isNormalScheme_iff_of_isLocallyNoetherian`, `isNormalScheme_iff_of_isIntegral`, `isCohenMacaulay_iff`, `isRegular_iff`, `topologicalKrullDim_eq`, `topologicalKrullDim_of_isEmpty`, `topologicalKrullDim_of_infinite`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Cumulative Affine Degree, Hypersurface Degree, and Coprime Complete Intersections

`PaperLib.AlgebraicGeometry.AffineSpace.CumulativeDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/CumulativeDegree.lean) · 38 public theorems · 6 definitions · 1,496 lines

Flags: 1 formalization caveat

This module extends Heintz's pure-dimensional `affineGeometricDegree` to arbitrary affine ideals and subsets of `K^n` (`affineCumulativeDegree`, `affineSetDegree`), and over an algebraically closed field of characteristic zero establishes the projection-hypersurface degree bound, exact hypersurface degree formulas, pure codimension-one squarefree defining equations, and the codimension-two coprime Bézout bound, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.AffineSpace.primeComponentDim`, `affineCumulativeDegree`, `affineSetDegree`, `affineSetDim`.

**Main results**

- `PaperLib.AlgebraicGeometry.AffineSpace.affineCumulativeDegree_eq_sum_minimalPrimes`, `affineSetDegree_union_le`, `totalDegree_le_affineGeometricDegree_of_comap_eq_span`, `affineGeometricDegree_span_singleton_irreducible`, `affineSetDegree_zeroLocus_span_singleton_le`, `affineSetDegree_zeroLocus_span_singleton_eq_of_squarefree`, `exists_squarefree_zeroLocus_of_pure_codim_one`, `affineSetDegree_zeroLocus_pair_le_mul`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Heintz 1983](https://doi.org/10.1016/0304-3975(83)90002-6), *Definability and fast quantifier elimination in algebraically closed fields*


### Total Quotient Decomposition, Morphism Degree, and Dominant Fibers

`PaperLib.AlgebraicGeometry.AffineSpace.DominantFibers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/DominantFibers.lean) · 31 public theorems · 16 definitions · 1,375 lines

Flags: 2 formalization caveats

This module develops the total-quotient-ring decomposition of reduced Noetherian rings, the degree of componentwise-dominant morphisms from pure-dimensional affine varieties to affine space, and Heintz's arbitrary-characteristic upper bound on the number of isolated fiber points of a componentwise-dominant morphism. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.AlgebraicGeometry.AffineSpace.totalQuotientRingEquivPi`: canonical ring isomorphism `Localization (nonZeroDivisors A) ≃+* ∀ P : minimalPrimes A, FractionRing (A ⧸ P.1)` for a reduced Noetherian ring `A`.
- `PaperLib.AlgebraicGeometry.AffineSpace.totalQuotientAlgEquivPi`: `K`-algebra version of the total quotient ring decomposition.
- `PaperLib.AlgebraicGeometry.AffineSpace.IsComponentwiseDominant`: dominance of a morphism on every irreducible component.
- `PaperLib.AlgebraicGeometry.AffineSpace.morphismDegree`: degree of a componentwise-dominant morphism `φ : MvPolynomial (Fin r) K →ₐ[K] A` from a pure `r`-dimensional reduced affine algebra.
- `PaperLib.AlgebraicGeometry.AffineSpace.finiteDimensional_totalQuotient`, `PaperLib.AlgebraicGeometry.AffineSpace.morphismDegree_eq_sum_minimalPrimes`: finite-dimensionality of `Localization A⁰` over `K(Y)` and additivity of `morphismDegree` over minimal primes.
- `PaperLib.AlgebraicGeometry.AffineSpace.fiberSet`, `PaperLib.AlgebraicGeometry.AffineSpace.isolatedFiberPoints`: point fibers and isolated fiber points.
- `PaperLib.AlgebraicGeometry.AffineSpace.isolatedFiberPoints_finite`, `PaperLib.AlgebraicGeometry.AffineSpace.isolatedFiberPoints_ncard_le_morphismDegree`, `PaperLib.AlgebraicGeometry.AffineSpace.fiberSet_ncard_le_morphismDegree`: finiteness of isolated fiber points and the arbitrary-characteristic bound `#_isolated φ⁻¹(y) ≤ deg φ`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Heintz 1983](https://doi.org/10.1016/0304-3975(83)90002-6), *Definability and fast quantifier elimination in algebraically closed fields*


### Quantitative Projection Fiber Bounds and Separating Equations

`PaperLib.AlgebraicGeometry.AffineSpace.FiberBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/FiberBounds.lean) · 5 public theorems · 1 definitions · 875 lines

This module establishes two classical quantitative degree bounds of Heintz in affine algebraic geometry over an algebraically closed field of characteristic zero. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Quantitative generic projection fiber bounds**: for any linear map `L : K^n → K^r` and variety `X ⊆ K^n` of dimension at most `r`, there exists a nonzero polynomial `W ∈ K[Y₁, ..., Y_r]` of degree at most `(n + 1) * affineSetDegree K X` outside whose zero locus every fiber `X ∩ {x | L x = y}` is finite of cardinality at most `affineSetDegree K X` (and similarly a nonconstant `W` of degree at most `(n + 1) * affineSetDegree K X + 1` when `1 ≤ r`).
2. **Heintz's degree bound for separating equations**: for any Zariski-closed set `X ⊆ K^n` and point `z₀ ∉ X`, there exists `f ∈ vanishingIdeal K X` with `f(z₀) ≠ 0` and `f.totalDegree ≤ affineSetDegree K X`.

**Main results**

- `PaperLib.AlgebraicGeometry.AffineSpace.exists_poly_finite_ncard_linear_fiber_le_of_isPrime`: generic linear projection fiber bound for prime ideals.
- `PaperLib.AlgebraicGeometry.AffineSpace.exists_poly_finite_ncard_linear_fiber_le`: generic linear projection fiber bound for arbitrary subsets of `K^n`.
- `PaperLib.AlgebraicGeometry.AffineSpace.exists_nonconst_poly_finite_ncard_linear_fiber_le`: nonconstant auxiliary hypersurface bound when `1 ≤ r`.
- `PaperLib.AlgebraicGeometry.AffineSpace.exists_mem_prime_totalDegree_le_eval_ne_zero`: Heintz separating equation for prime ideals.
- `PaperLib.AlgebraicGeometry.AffineSpace.exists_mem_vanishingIdeal_totalDegree_le_eval_ne_zero`: Heintz separating equation for arbitrary Zariski-closed sets.

**Sources**: [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Heintz 1983](https://doi.org/10.1016/0304-3975(83)90002-6), *Definability and fast quantifier elimination in algebraically closed fields*


### Characteristic-Zero Generic Fiber Cardinality for Componentwise-Dominant Morphisms

`PaperLib.AlgebraicGeometry.AffineSpace.GenericFiberCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/GenericFiberCount.lean) · 11 public theorems · 4 definitions · 1,306 lines

This module establishes the characteristic-zero generic fiber exact count for componentwise-dominant morphisms (`exists_ne_zero_fiberSet_ncard_eq_morphismDegree`, Heintz 1983 Proposition 1(ii)) along with the parabola degree-2 witness (`parabolaIdeal_morphismDegree`, `parabolaIdeal_fiberSet_ncard`) and the characteristic-2 Frobenius sharpness counterexample (`parabolaIdeal_charTwo_fiberSet_ncard_lt_morphismDegree`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.AlgebraicGeometry.AffineSpace.doubleQuotComapEquiv`: canonical `K`-algebra isomorphism `(K[X] ⧸ I) ⧸ P ≃ₐ[K] K[X] ⧸ P.comap (mk I)`.
- `PaperLib.AlgebraicGeometry.AffineSpace.exists_ne_zero_fiberSet_ncard_eq_morphismDegree`: over an algebraically closed field of characteristic zero, every componentwise-dominant morphism `φ : K[Y₁, ..., Y_r] →ₐ[K] K[X₁, ..., X_n] ⧸ I` from a pure `r`-dimensional reduced affine algebra has exact fiber cardinality `morphismDegree hφ` on a nonempty principal Zariski open subset `D(h) ⊆ 𝔸^r`.
- `PaperLib.AlgebraicGeometry.AffineSpace.parabolaIdeal`, `PaperLib.AlgebraicGeometry.AffineSpace.parabolaProj`, `PaperLib.AlgebraicGeometry.AffineSpace.parabolaIdeal_isPrime`, `PaperLib.AlgebraicGeometry.AffineSpace.parabolaIdeal_isPureDimensional`, `PaperLib.AlgebraicGeometry.AffineSpace.isComponentwiseDominant_parabolaProj`, `PaperLib.AlgebraicGeometry.AffineSpace.parabolaIdeal_morphismDegree`, `PaperLib.AlgebraicGeometry.AffineSpace.parabolaIdeal_fiberSet_ncard`: positive parabola witness over any field and exact fiber cardinalities in characteristic zero (`2` generically, `1` at `0`).
- `PaperLib.AlgebraicGeometry.AffineSpace.parabolaIdeal_charTwo_fiberSet_ncard_lt_morphismDegree`: characteristic-2 sharpness counterexample over `AlgebraicClosure (ZMod 2)` where `morphismDegree` is `2` yet every fiber has cardinality `1 < 2`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Heintz 1983](https://doi.org/10.1016/0304-3975(83)90002-6), *Definability and fast quantifier elimination in algebraically closed fields*


### Heintz Affine Geometric Degree

`PaperLib.AlgebraicGeometry.AffineSpace.GeometricDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/GeometricDegree.lean) · 17 public theorems · 10 definitions · 1,423 lines

Flags: 1 formalization caveat

This module constructs Heintz's affine geometric degree (`affineGeometricDegree`) for pure `r`-dimensional radical ideals `I ⊆ K[X₁, ..., X_n]` via the universal linear projection `universalLinearProj`, establishes its characterizations (uniform arbitrary-characteristic isolated/finite linear-section upper bounds, characteristic-zero generic linear-section exact count and `sSup` characterization, additivity over irreducible components, comparison and generic equality with fixed linear projections, and `GL_n(K)`-invariance), and verifies `affineGeometricDegree = 2` for the parabola `V(X₁ - X₀²) ⊆ 𝔸²`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.AlgebraicGeometry.AffineSpace.linearProj`, `isolatedLinearSection`, `universalLinearIdeal`, `universalLinearProj`, `isComponentwiseDominant_universalLinearProj`: fixed and universal linear projections from `V(I) ⊆ 𝔸^n` to `𝔸^r`.
- `PaperLib.AlgebraicGeometry.AffineSpace.affineGeometricDegree`, `affineGeometricDegree_def`, `affineGeometricDegree_top`: Heintz's affine geometric degree.
- `PaperLib.AlgebraicGeometry.AffineSpace.isolatedLinearSection_ncard_le_affineGeometricDegree`, `linearSection_ncard_le_affineGeometricDegree`: arbitrary-characteristic uniform upper bound on isolated and finite linear-section points.
- `PaperLib.AlgebraicGeometry.AffineSpace.affineGeometricDegree_eq_sSup`, `PaperLib.AlgebraicGeometry.AffineSpace.exists_ne_zero_linearSection_ncard_eq_affineGeometricDegree` (generic exact linear-section count and `sSup` characterization).
- `PaperLib.AlgebraicGeometry.AffineSpace.affineGeometricDegree_eq_sum_minimalPrimes`: additivity over irreducible components.
- `PaperLib.AlgebraicGeometry.AffineSpace.morphismDegree_linearProj_le_affineGeometricDegree`, `exists_ne_zero_morphismDegree_linearProj_eq_affineGeometricDegree`: comparison and generic equality with fixed linear projections.
- `PaperLib.AlgebraicGeometry.AffineSpace.linearCoordEquiv`, `affineGeometricDegree_linearChange`: invariance under `GL_n(K)`.
- `PaperLib.AlgebraicGeometry.AffineSpace.parabolaIdeal_affineGeometricDegree`: degree-2 parabola witness.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Heintz 1983](https://doi.org/10.1016/0304-3975(83)90002-6), *Definability and fast quantifier elimination in algebraically closed fields*


### Scheme-Morphic Pullback of Multiplicative Čech `1`-Cocycles and Glued Line Bundles

`PaperLib.AlgebraicGeometry.AffineSpace.HomotopyInvariance.CechPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/HomotopyInvariance/CechPullback.lean) · 7 public theorems · 4 definitions · 300 lines

For a scheme morphism `f : Y ⟶ X` and an indexed open family `U : ι → X.Opens`, we construct contravariant pullback homomorphisms on multiplicative Čech `1`-cocycles (`UnitOneCocycle.preimageHom f U`) and Čech cohomology classes (`CoverUnitCechH1.preimageHom f U`). When `U` is an open cover of `X` indexed by `ι : Type u`, we identify the pullback of a glued invertible sheaf with the glued invertible sheaf of the pulled-back cocycle (`gluedInvertibleSheafPreimageIso`), and prove that `LineBundleClass.pullback f` is compatible with `coverUnitCechH1ToPic` and `CoverUnitCechH1.preimageHom f U` (`pullback_coverUnitCechH1ToPic`).

**Main declarations**

- `TopologicalSpace.IsOpenCover.preimage`: pullback of an open cover along a scheme morphism.
- `AlgebraicGeometry.UnitOneCocycle.preimageHom`, `AlgebraicGeometry.range_unitCoboundaryHom_le_comap_preimageHom`: pullback of `1`-cocycles and preservation of coboundaries.
- `AlgebraicGeometry.CoverUnitCechH1.preimageHom`: induced pullback on Čech `H¹`.
- `AlgebraicGeometry.gluedInvertibleSheafPreimageIso`: canonical isomorphism between `f^* 𝓛_g` and `𝓛_{f^* g}`.
- `AlgebraicGeometry.pullback_coverUnitCechH1ToPic`: compatibility of `coverUnitCechH1ToPic` with `LineBundleClass.pullback`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Cuspidal Failure of $\mathbb{A}^1$-Homotopy Invariance over $\mathbb{Q}[t^2, t^3]$

`PaperLib.AlgebraicGeometry.AffineSpace.HomotopyInvariance.Cuspidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/HomotopyInvariance/Cuspidal.lean) · 21 public theorems · 13 definitions · 674 lines

We construct a non-principal invertible fractional ideal `Polynomial.cuspidalPlusIdeal` ($J_+ = A[X] \cdot (1 + X t) + A[X] \cdot t^2$) on $A[X] = \mathbb{Q}[t^2, t^3][X]$ trivialized along $X \mapsto 0$ (`Polynomial.mapRingHom_evalRingHom_zero_cuspidalPicClass`), proving failure of $\mathbb{A}^I$-homotopy invariance of both ring and scheme Picard groups over the non-normal Noetherian integral cuspidal cubic curve $\mathrm{Spec}\,\mathbb{Q}[t^2, t^3]$.

**Main declarations**

- `Polynomial.cuspidalPolyToFrac`, `Polynomial.injective_cuspidalPolyToFrac`
- `Polynomial.cuspidalPlusIdeal`, `Polynomial.cuspidalMinusIdeal`, `Polynomial.cuspidalPlusIdeal_mul_cuspidalMinusIdeal`, `Polynomial.cuspidalIdealUnit`, `Polynomial.cuspidalPicClass`, `Polynomial.ne_spanSingleton_cuspidalPlusIdeal`, `Polynomial.cuspidalPicClass_ne_one`, `Polynomial.mapRingHom_evalRingHom_zero_cuspidalPicClass`
- `CommRing.Pic.not_surjective_mapAlgebra_polynomial_cuspidalSubalgebra`, `CommRing.Pic.not_surjective_mapAlgebra_mvPolynomial_cuspidalSubalgebra`, `CommRing.Pic.not_surjective_mapAlgebra_mvPolynomial_pUnit_cuspidalSubalgebra`
- `AlgebraicGeometry.AffineSpace.not_surjective_pullbackHom_over_Spec_cuspidalSubalgebra`, `AlgebraicGeometry.AffineSpace.not_surjective_pullbackHom_over_pUnit_Spec_cuspidalSubalgebra`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bass & Murthy 1967](https://doi.org/10.2307/1970360), *Grothendieck Groups and Picard Groups of Abelian Group Rings*; [Swan 1980](https://doi.org/10.1016/0021-8693(80)90318-x), *On seminormality*


### Global $\mathbb{A}^I$-Homotopy Invariance of Picard Groups and $\mathbb{Z}[\sqrt{-5}]$ Witnesses

`PaperLib.AlgebraicGeometry.AffineSpace.HomotopyInvariance.Global` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/HomotopyInvariance/Global.lean) · 8 public theorems · 3 definitions · 377 lines

Using connected-component decompositions of affine opens together with reduced unit rigidity (`preimageUnitsMulEquiv`), Čech `1`-cocycle pullback (`pullback_coverUnitCechH1ToPic`), and algebraic Dedekind–Mertens polynomial Picard invariance (`bijective_pullbackHom_over_spec`), we prove global $\mathbb{A}^I$-homotopy invariance of Picard groups (`bijective_pullbackHom_over`, `picardMulEquiv`) over any locally Noetherian normal scheme `S` and arbitrary (finite or infinite) index type `n`, deduce relative and rigidified Picard vanishing on locally Noetherian normal `S`-schemes, and verify scheme-level non-vacuity over connected and disconnected $\mathbb{Z}[\sqrt{-5}]$ bases.

**Main declarations**

- `AlgebraicGeometry.AffineSpace.bijective_pullbackHom_over`, `AlgebraicGeometry.AffineSpace.picardMulEquiv`, `AlgebraicGeometry.AffineSpace.pullbackHom_coordSection_eq_symm`, `AlgebraicGeometry.AffineSpace.pullback_coordSection_apply`
- `AlgebraicGeometry.AffineSpace.surjective_pullbackHom_pullback_fst`, `AlgebraicGeometry.AffineSpace.subsingleton_relativePicardQuotient`, `AlgebraicGeometry.AffineSpace.subsingleton_relativePicardPresheaf_obj`, `AlgebraicGeometry.AffineSpace.subsingleton_rigidifiedLineBundleClass_baseChangeSection`, `AlgebraicGeometry.AffineSpace.subsingleton_rigidifiedLineBundleClass_zeroSection`, `AlgebraicGeometry.AffineSpace.subsingleton_rigidifiedPicardFunctor_obj`
- `AlgebraicGeometry.AffineSpace.instIsNoetherianSpecQuadNegFive`, `AlgebraicGeometry.AffineSpace.instIsNormalSchemeSpecQuadNegFive`, `AlgebraicGeometry.AffineSpace.instIsNoetherianSpecQuadNegFiveProd`, `AlgebraicGeometry.AffineSpace.instIsNormalSchemeSpecQuadNegFiveProd`, `AlgebraicGeometry.AffineSpace.not_connectedSpace_Spec_quadraticAlgebra_neg_five_prod`, `AlgebraicGeometry.AffineSpace.instNontrivialPicSpecQuadNegFiveProd`, `AlgebraicGeometry.AffineSpace.instNontrivialPicAffineSpaceQuadNegFiveProd`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bass & Murthy 1967](https://doi.org/10.2307/1970360), *Grothendieck Groups and Picard Groups of Abelian Group Rings*; [Swan 1980](https://doi.org/10.1016/0021-8693(80)90318-x), *On seminormality*


### Degree Bound for Inverse Polynomial Maps

`PaperLib.AlgebraicGeometry.AffineSpace.InverseDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/InverseDegree.lean) · 7 public theorems · 4 definitions · 1,408 lines

This module proves the Gabber / Bass–Connell–Wright total-degree bound for inverse polynomial maps over an arbitrary field `K`: if `P, Q : Fin n → MvPolynomial (Fin n) K` are mutually inverse polynomial maps (`MvPolynomial.IsPolyInverse P Q`) with `∀ i, (P i).totalDegree ≤ d`, then every coordinate of the inverse satisfies `(Q j).totalDegree ≤ d ^ (n - 1)`. Every declaration in this module uses only standard Lean axioms.

**Main results**

- `PaperLib.AlgebraicGeometry.AffineSpace.finiteDimensional_fractionRing_over_adjoin`, `PaperLib.AlgebraicGeometry.AffineSpace.finrank_fractionRing_over_adjoin_le_pow`: finite-dimensionality and `d ^ r` extension-degree bound for `FractionRing (MvPolynomial (Fin r) F)` over the subfield generated by an algebraically independent polynomial family `f : Fin r → MvPolynomial (Fin r) F`.
- `PaperLib.AlgebraicGeometry.AffineSpace.totalDegree_symm_fin_one_eq_one`, `PaperLib.AlgebraicGeometry.AffineSpace.totalDegree_symm_fin_one_le_one`: exact total degree `1` (and `≤ 1` bound) for inverse polynomial maps in one variable over any integral domain.
- `PaperLib.AlgebraicGeometry.AffineSpace.totalDegree_symm_le_pow`, `PaperLib.AlgebraicGeometry.AffineSpace.totalDegree_symm_le_pow_card`: the `d ^ (n - 1)` (and `d ^ (Fintype.card σ - 1)`) inverse total-degree bound over an arbitrary field `K`.
- `PaperLib.AlgebraicGeometry.AffineSpace.not_totalDegree_symm_le_pow_without_inverse`: non-inverse witness in `Fin 2` over `ℚ` showing necessity of `MvPolynomial.IsPolyInverse`.

**Literature-linked results**

- *theorem, exact match* — Arbitrary-characteristic Gabber / Bass–Connell–Wright total-degree bound deg(Q_j) &lt;= d^{n - 1} for inverse polynomial maps on A^n. (7 declarations; Bass, Connell & Wright 1982; van den Essen, Kuroda & Crachiola 2021)

**Sources**: [van den Essen, Kuroda & Crachiola 2021](https://doi.org/10.1007/978-3-030-60535-3), *Polynomial Automorphisms and the Jacobian Conjecture*; [Bass, Connell & Wright 1982](https://doi.org/10.1090/s0273-0979-1982-15032-7), *The Jacobian conjecture: Reduction of degree and formal expansion of the inverse*


### Algebraic `𝔸^I`-Homotopy Invariance of Ideal Class Groups

`PaperLib.AlgebraicGeometry.AffineSpace.PolynomialPicard.ClassGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/PolynomialPicard/ClassGroup.lean) · 14 public theorems · 2 definitions · 535 lines

Using fractional-content Dedekind–Mertens stabilization and Gauss–Prague pairwise coefficient integrality (`PaperLib.AlgebraicGeometry.AffineSpace.PolynomialPicard.Content`), we prove algebraic `𝔸^I`-homotopy invariance of `ClassGroup` over any integrally closed integral domain `R` for both univariate polynomial rings `R[X]` and multivariate polynomial rings `MvPolynomial I R` with arbitrary (finite or infinite) index type `I`.

**Main declarations**

- `ClassGroup.extendedHom_polynomial_injective`, `ClassGroup.extendedHom_polynomial_surjective`, `ClassGroup.extendedHom_polynomial_bijective`, `ClassGroup.polynomialMulEquiv`
- `ClassGroup.extendedHom_mvPolynomial_injective`, `ClassGroup.extendedHom_mvPolynomial_surjective`, `ClassGroup.extendedHom_mvPolynomial_bijective`, `ClassGroup.mvPolynomialMulEquiv`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Heinzer & Huneke 1998](https://doi.org/10.1090/s0002-9939-98-04165-3), *The Dedekind-Mertens Lemma and the contents of polynomials*


### Coefficient Submodules, Fractional Content Ideals, Dedekind–Mertens, and Gauss–Prague

`PaperLib.AlgebraicGeometry.AffineSpace.PolynomialPicard.Content` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/PolynomialPicard/Content.lean) · 28 public theorems · 2 definitions · 534 lines

For a commutative `A`-algebra `S`, a polynomial `f : S[X]` spans its finitely generated `A`-coefficient submodule `f.coeffSubmodule A : Submodule A S` (recovering `f.contentIdeal` for `S = A`, and forming `f.fractionalContent R : FractionalIdeal R⁰ K` over a fraction field `K` of an integral domain `R`). Building on these invariants, we prove submodule and fractional-content Dedekind–Mertens stabilization, Gauss–Prague pairwise coefficient integrality over arbitrary commutative rings, and exact multiplicativity and factor invertibility of `Polynomial.fractionalContent` over integrally closed domains.

**Main declarations**

- `Polynomial.coeffSubmodule`, `Polynomial.fractionalContent`
- `Polynomial.coeffSubmodule_pow_succ_mul_of_degree_le`, `Polynomial.coeffSubmodule_pow_succ_mul`
- `Polynomial.isIntegral_coeff_mul_of_isIntegral_coeff`
- `Polynomial.fractionalContent_pow_succ_mul_of_degree_le`, `Polynomial.fractionalContent_pow_succ_mul`, `Polynomial.fractionalContent_mul_of_isUnit_left`, `Polynomial.fractionalContent_mul_of_isUnit_right`, `Polynomial.isUnit_and_fractionalContent_mul_of_isUnit_mul`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Heinzer & Huneke 1998](https://doi.org/10.1090/s0002-9939-98-04165-3), *The Dedekind-Mertens Lemma and the contents of polynomials*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Ring and Affine Scheme `𝔸^I`-Homotopy Invariance of Picard Groups and `ℤ[√-5]` Witnesses

`PaperLib.AlgebraicGeometry.AffineSpace.PolynomialPicard.Picard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/PolynomialPicard/Picard.lean) · 20 public theorems · 3 definitions · 340 lines

Building on algebraic `𝔸^I`-homotopy invariance of ideal class groups (`PaperLib.AlgebraicGeometry.AffineSpace.PolynomialPicard.ClassGroup`), we establish multiplicative group isomorphisms `CommRing.Pic R ≃* CommRing.Pic R[X]`, `CommRing.Pic R ≃* CommRing.Pic (MvPolynomial I R)`, and `LineBundleClass (Spec (.of R)) ≃* LineBundleClass 𝔸(n; Spec (.of R))` over any integrally closed domain `R` and arbitrary index type, retracted by evaluation at any tuple `v` or coordinate section `coordSection v`, together with nontrivial order-`2` witnesses over `ℤ[√-5]`.

**Main declarations**

- `CommRing.Pic.bijective_mapAlgebra_polynomial`, `CommRing.Pic.polynomialMulEquiv`, `CommRing.Pic.mapRingHom_evalRingHom_eq_polynomialMulEquiv_symm`
- `CommRing.Pic.bijective_mapAlgebra_mvPolynomial`, `CommRing.Pic.mvPolynomialMulEquiv`, `CommRing.Pic.mapRingHom_eval_eq_mvPolynomialMulEquiv_symm`
- `AlgebraicGeometry.AffineSpace.bijective_pullbackHom_over_spec`, `AlgebraicGeometry.AffineSpace.specPicardMulEquiv`, `AlgebraicGeometry.AffineSpace.pullbackHom_coordSection_spec_eq_symm`
- `QuadraticAlgebra.instIsIntegrallyClosedNegFive`, `ClassGroup.natCard_mvPolynomial_quadraticAlgebra_neg_five`, `CommRing.Pic.natCard_mvPolynomial_quadraticAlgebra_neg_five`, `CommRing.Pic.instNontrivialMvPolynomialZsqrtdNegFive`, `AlgebraicGeometry.AffineSpace.natCard_lineBundleClass_spec_quadraticAlgebra_neg_five`, `AlgebraicGeometry.AffineSpace.instNontrivialLineBundleClassSpecQuadraticAlgebraNegFive`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bass & Murthy 1967](https://doi.org/10.2307/1970360), *Grothendieck Groups and Picard Groups of Abelian Group Rings*; [Swan 1980](https://doi.org/10.1016/0021-8693(80)90318-x), *On seminormality*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Translation Invariance, Linear Noether Normalization, and Dominant Linear Pullbacks

`PaperLib.AlgebraicGeometry.AffineSpace.ProjectionFibers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/ProjectionFibers.lean) · 19 public theorems · 7 definitions · 1,460 lines

This module develops three geometric tools for affine varieties `X ⊆ K^n`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Translation invariance of `affineGeometricDegree`, `affineCumulativeDegree`, `affineSetDegree`, and `affineSetDim` under affine translations `transCoordEquiv`.
2. Linear Noether normalization over an infinite field (`exists_gl_linearProj_isIntegral`): every prime ideal `P ⊆ K[X₁, ..., X_n]` admits a `GL_n(K)` change of coordinates making projection onto the first `primeComponentDim P` coordinates injective and integral.
3. Monotonicity of prime component dimension and affine geometric degree under pullbacks along arbitrary linear maps (`primeComponentDim_comap_linear_le`, `affineGeometricDegree_comap_linear_le`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.AffineSpace.transCoordEquiv`: translation `K`-algebra automorphism `X j ↦ X j + C (z₀ j)` of `K[X₁, ..., X_n]`.

**Main results**

- `PaperLib.AlgebraicGeometry.AffineSpace.affineGeometricDegree_map_transCoordEquiv`, `affineCumulativeDegree_map_transCoordEquiv`, `affineSetDegree_vadd`, and `affineSetDim_vadd`: translation invariance of geometric degree, cumulative degree, and dimension.
- `PaperLib.AlgebraicGeometry.AffineSpace.exists_gl_linearProj_isIntegral`: Linear Noether Normalization over an infinite field.
- `PaperLib.AlgebraicGeometry.AffineSpace.primeComponentDim_comap_linear_le`: monotonicity of prime component dimension under linear pullbacks.
- `PaperLib.AlgebraicGeometry.AffineSpace.affineGeometricDegree_comap_linear_le`: monotonicity of affine geometric degree under linear pullbacks.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Heintz 1983](https://doi.org/10.1016/0304-3975(83)90002-6), *Definability and fast quantifier elimination in algebraically closed fields*


### Punctured Affine Spaces, Principal Open Covers, and Algebraic Hartogs Rigidity

`PaperLib.AlgebraicGeometry.AffineSpace.Punctured` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/Punctured.lean) · 89 public theorems · 16 definitions · 1,222 lines

For a commutative ring `R` and an index type `ι`, the punctured affine space `TauCeti.puncturedAffineSpaceOpens R ι` inside `Spec R[Xᵢ | i ∈ ι]` is the open complement of the origin locus `V({Xᵢ | i ∈ ι})`, underlying the `Spec R`-scheme `TauCeti.puncturedAffineSpace R ι`. This module develops its principal coordinate charts, standard affine open cover, topological and algebro-geometric properties across all cardinalities of `ι`, algebraic Hartogs extension for quasi-coherent module sheaves and global regular functions, and the complete affineness and quasi-affineness dichotomies.

**Main definitions**

- `PaperLib.AlgebraicGeometry.AffineSpace.Punctured.coordBasicOpen`, `coordOpenImmersion`, `coordBasicOpenIsoSpecAway`, `coordAwayChart`, `affineOpenCover`: principal coordinate opens `D(Xᵢ)`, chart embeddings, and the standard affine open cover of `𝔸^ι_R \ {0}`.
- `PaperLib.AlgebraicGeometry.AffineSpace.Punctured.sectionsRingHom`, `instAlgebraSections`, `sectionsAlgHom`: global regular function comparison homomorphisms from `R[Xᵢ]`.
- `PaperLib.AlgebraicGeometry.AffineSpace.Punctured.isoSpecAwayOfUnique`, `awayUniqueAlgEquivLaurent`, `isoSpecLaurentOfUnique`, `puncturedAffineSpaceIsoLaurentOfUnique`: canonical torus identifications in dimension one.
- `PaperLib.AlgebraicGeometry.AffineSpace.Punctured.sectionsRingEquiv`, `sectionsAlgEquiv`: algebraic Hartogs global section isomorphisms for nontrivial index sets `ι`.

**Main results**

- `PaperLib.AlgebraicGeometry.AffineSpace.Punctured.puncturedAffineSpaceOpens_eq_iSup`, `instIsSeparated`, `compactSpace_iff`, `quasiCompact_inclusion_iff`, `isQuasiAffine_iff`: coordinate union decomposition, separatedness, and exact quasi-compactness / quasi-affineness criteria.
- `PaperLib.AlgebraicGeometry.AffineSpace.Punctured.nonempty_iff`, `puncturedAffineSpaceOpens_eq_bot_iff`, `irreducibleSpace_spec_mvPolynomial_iff`, `dense_puncturedAffineSpaceOpens`, `instIrreducibleSpace`, `isIntegral_iff`: nonemptiness, density, irreducibility, and integrality criteria.
- `PaperLib.AlgebraicGeometry.AffineSpace.Punctured.puncturedAffineSpaceOpens_eq_bot_of_isEmpty`, `puncturedAffineSpaceOpens_eq_coordBasicOpen_of_unique`, `injective_inclusion_appTop`, `not_surjective_inclusion_appTop_of_unique`, `not_isIso_inclusion_appTop_of_unique`: low-dimensional regimes.
- `PaperLib.AlgebraicGeometry.AffineSpace.Punctured.isWeaklyRegular_X_pair`, `bijective_toOpenLinear_of_isWeaklyRegular`, `bijective_tilde_toOpen_of_isWeaklyRegular`, `bijective_toOpenLinear_of_flat`, `bijective_tilde_toOpen_of_flat`, `isIso_inclusion_appTop`, `isIso_inclusion_appTop_iff`: algebraic Hartogs extension on modules and global regular functions.
- `PaperLib.AlgebraicGeometry.AffineSpace.Punctured.instIsOpenImmersionToSpecΓ`, `not_isAffine`, `isAffine_iff`, `isAffineOpen_iff`: open immersion `toSpecΓ` and affineness dichotomy.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Coordinate Charts, Iterated Sums, and Fiber Products of Relative Affine Spaces

`PaperLib.AlgebraicGeometry.AffineSpace.Relative.Charts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/Relative/Charts.lean) · 57 public theorems · 12 definitions · 682 lines

For an index type $I$ in `Type u` and a base scheme $S$ in `Scheme.{u}`, Mathlib constructs the relative affine space $\mathbb{A}(I; S)$ together with its coordinate sections `coord S i : Γ(𝔸(I; S), ⊤)`, universal vector-morphism builder `homOfVector`, base-change map `map`, and contravariant coordinate reindexing morphism `reindex`. `TauCeti` equips `𝔸(I; S).asOver S` with its commutative ring-scheme structure in `Over S` via `homAsOverEquiv` and `homAsOverRingEquiv`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.AffineSpace.reindexIso`: coordinate reindexing isomorphism `𝔸(n; S) ≅ 𝔸(m; S)` attached to `e : n ≃ m`.
- `PaperLib.AlgebraicGeometry.AffineSpace.reindexAsOver`, `PaperLib.AlgebraicGeometry.AffineSpace.reindexAsOverIso`: slice-category reindexing morphisms and isomorphisms in `Over S`, with `homAsOverEquiv_comp_reindexAsOver` and `homAsOverRingEquiv_comp_reindexAsOver`.
- `PaperLib.AlgebraicGeometry.AffineSpace.homOverUniqueEquiv`, `PaperLib.AlgebraicGeometry.AffineSpace.homAsOverUniqueRingEquiv`: identifications of $S$-morphisms into a singleton-indexed relative affine line with global functions.
- `PaperLib.AlgebraicGeometry.AffineSpace.fromBaseOfIsEmpty`, `PaperLib.AlgebraicGeometry.AffineSpace.emptyIso`: canonical isomorphism `𝔸(n; S) ≅ S` for `[IsEmpty n]`.
- `PaperLib.AlgebraicGeometry.AffineSpace.sumIsoHom`, `PaperLib.AlgebraicGeometry.AffineSpace.sumIsoInv`, `PaperLib.AlgebraicGeometry.AffineSpace.sumIso`: iterated affine-space isomorphism `𝔸(m; 𝔸(n; S)) ≅ 𝔸(n ⊕ m; S)` and base-change naturality (`map_map_sumIsoHom`, `map_sumIsoInv`).
- `PaperLib.AlgebraicGeometry.AffineSpace.liftSum`, `PaperLib.AlgebraicGeometry.AffineSpace.isPullback_reindex_inl_inr`, `PaperLib.AlgebraicGeometry.AffineSpace.sumIsoPullback`: universal sum-lifting morphism and canonical pullback isomorphism `𝔸(n ⊕ m; S) ≅ pullback (𝔸(n; S) ↘ S) (𝔸(m; S) ↘ S)`.
- `PaperLib.AlgebraicGeometry.AffineSpace.reindexIso_swap_fin_two_spec_int_hom_ne_id`: concrete witness over `Spec (.of ℤ)` that the coordinate-swap automorphism of $\mathbb{A}^2_{\mathbb{Z}}$ is not the identity.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Kambayashi 1975](https://doi.org/10.1016/0021-8693(75)90058-7), *On the absence of nontrivial separable forms of the affine plane*


### Polynomial Section Straightening, Graph Ideals, and Quotient Presentations

`PaperLib.AlgebraicGeometry.AffineSpace.Relative.GraphIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/Relative/GraphIdeal.lean) · 51 public theorems · 5 definitions · 578 lines

Given a commutative ring `A` and an arbitrary index type `ι`, any coordinate tuple `σ : ι → A` determines an `A`-algebra endomorphism `PaperLib.AlgebraicGeometry.sectionStraighteningAlgHom σ` of the multivariate polynomial algebra `MvPolynomial ι A` sending each coordinate indeterminate `X j` to `X j - C (σ j)`. Because composing straightening maps adds the underlying tuples, straightening promotes to an `A`-algebra automorphism `PaperLib.AlgebraicGeometry.sectionStraighteningAlgEquiv σ` with inverse `sectionStraighteningAlgEquiv (-σ)` and assembles into an injective group homomorphism `PaperLib.AlgebraicGeometry.sectionStraighteningAutHom` from `Multiplicative (ι → A)` into the algebra automorphism group `MvPolynomial ι A ≃ₐ[A] MvPolynomial ι A`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.sectionStraighteningAlgHom`: the `A`-algebra endomorphism of `MvPolynomial ι A` sending `X j` to `X j - C (σ j)`.
- `PaperLib.AlgebraicGeometry.sectionStraighteningAlgHom_injective`: unconditional injectivity of `sectionStraighteningAlgHom` over any commutative ring `A`.
- `PaperLib.AlgebraicGeometry.sectionStraighteningAlgEquiv`: the `A`-algebra automorphism of `MvPolynomial ι A` sending `X j` to `X j - C (σ j)` with inverse corresponding to `-σ`.
- `PaperLib.AlgebraicGeometry.sectionStraighteningAlgEquiv_injective`: unconditional injectivity of `sectionStraighteningAlgEquiv` over any commutative ring `A`.
- `PaperLib.AlgebraicGeometry.sectionStraighteningAutHom`: the group homomorphism `Multiplicative (ι → A) →* (MvPolynomial ι A ≃ₐ[A] MvPolynomial ι A)`.
- `PaperLib.AlgebraicGeometry.sectionStraighteningAutHom_injective`: unconditional injectivity of `sectionStraighteningAutHom` over any commutative ring `A`.
- `PaperLib.AlgebraicGeometry.sectionGraphIdeal`: the ideal of `MvPolynomial ι A` generated by the shifted indeterminates `X j - C (σ j)` for `j : ι`.
- `PaperLib.AlgebraicGeometry.map_sectionStraighteningAlgEquiv_sectionGraphIdeal`, `PaperLib.AlgebraicGeometry.map_sectionStraighteningAlgEquiv_span_X`, `PaperLib.AlgebraicGeometry.map_sectionStraighteningAlgEquiv_symm_sectionGraphIdeal`, and `PaperLib.AlgebraicGeometry.comap_sectionStraighteningAlgEquiv_sectionGraphIdeal`: equivariant image and preimage rectification formulas for `sectionGraphIdeal` under `sectionStraighteningAlgEquiv`.
- `PaperLib.AlgebraicGeometry.aeval_comp_sectionStraighteningAlgHom`, `PaperLib.AlgebraicGeometry.aeval_comp_sectionStraighteningAlgHom_self`: compatibility of `MvPolynomial.aeval` with `sectionStraighteningAlgHom`.
- `PaperLib.AlgebraicGeometry.ker_aeval_eq_sectionGraphIdeal`: identification of the evaluation kernel `RingHom.ker (MvPolynomial.aeval σ).toRingHom` with `sectionGraphIdeal σ` for arbitrary `ι`.
- `PaperLib.AlgebraicGeometry.sectionGraphQuotientAlgEquiv`: the canonical `A`-algebra isomorphism `(MvPolynomial ι A ⧸ sectionGraphIdeal σ) ≃ₐ[A] A`.
- `PaperLib.AlgebraicGeometry.sectionGraphIdeal_injective`: unconditional injectivity of `sectionGraphIdeal` over any commutative ring `A`.
- `PaperLib.AlgebraicGeometry.sectionGraphIdeal_ne_top_iff`, `PaperLib.AlgebraicGeometry.isPrime_sectionGraphIdeal_iff`, and `PaperLib.AlgebraicGeometry.isMaximal_sectionGraphIdeal_iff`: properness, primality, and maximality characterizations of `sectionGraphIdeal σ`.
- `PaperLib.AlgebraicGeometry.sectionStraighteningAlgEquiv_X_const_one_int`, `PaperLib.AlgebraicGeometry.sectionStraighteningAlgEquiv_X_const_one_int_ne`, `PaperLib.AlgebraicGeometry.isPrime_sectionGraphIdeal_const_one_int`, `PaperLib.AlgebraicGeometry.not_isMaximal_sectionGraphIdeal_const_one_int`, and `PaperLib.AlgebraicGeometry.isMaximal_sectionGraphIdeal_const_one_rat`: concrete witnesses over `ℤ` and `ℚ` on `Fin 2`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Bass, Connell & Wright 1982](https://doi.org/10.1090/s0273-0979-1982-15032-7), *The Jacobian conjecture: Reduction of degree and formal expansion of the inverse*; [Sathaye 1983](https://doi.org/10.1007/bf01388536), *Polynomial ring in two variables over a D.V.R.: A criterion*


### Scheme Sections, Translations, and Geometric Section Straightening

`PaperLib.AlgebraicGeometry.AffineSpace.Relative.Straightening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSpace/Relative/Straightening.lean) · 74 public theorems · 15 definitions · 964 lines

Given a base scheme $S$ and an index type $n$, any coordinate tuple $v \colon n \to \Gamma(S, \top)$ determines a *coordinate section* `coordSection v : S ⟶ 𝔸(n; S)` (with `zeroSection n S` at $v = 0$) and a *fiberwise translation* `translate v : 𝔸(n; S) ⟶ 𝔸(n; S)` over $S$. For two coordinate index types $n_1, n_2$ and $\sigma \colon n_2 \to \Gamma(\mathbb{A}(n_1; S), \top)$, we construct the *section graph morphism* `sectionGraph σ : 𝔸(n₁; S) ⟶ 𝔸(n₁ ⊕ n₂; S)` (with `relativeZeroSection n₁ n₂ S` at $\sigma = 0$) and the *scheme-theoretic section-straightening endomorphism* `sectionStraightening σ : 𝔸(n₁ ⊕ n₂; S) ⟶ 𝔸(n₁ ⊕ n₂; S)` fixing the $n_1$-coordinates and subtracting `(reindex Sum.inl S).appTop (σ j)` from each $n_2$-coordinate.

**Main declarations**

- `PaperLib.AlgebraicGeometry.AffineSpace.coordSection`, `PaperLib.AlgebraicGeometry.AffineSpace.zeroSection`, `PaperLib.AlgebraicGeometry.AffineSpace.translate`, `PaperLib.AlgebraicGeometry.AffineSpace.translateIso`, `PaperLib.AlgebraicGeometry.AffineSpace.translateAsOverIso`: coordinate sections and translations on `𝔸(n; S)` and `𝔸(n; S).asOver S`.
- `PaperLib.AlgebraicGeometry.AffineSpace.sectionGraph`, `PaperLib.AlgebraicGeometry.AffineSpace.relativeZeroSection`, `PaperLib.AlgebraicGeometry.AffineSpace.sectionStraightening`, `PaperLib.AlgebraicGeometry.AffineSpace.sectionStraighteningIso`, `PaperLib.AlgebraicGeometry.AffineSpace.sectionStraighteningAsOverIso`, `PaperLib.AlgebraicGeometry.AffineSpace.sectionStraighteningOverLeftIso`: relative section graphs and scheme-theoretic section straightening over $S$ and over `𝔸(n₁; S)`.
- `PaperLib.AlgebraicGeometry.AffineSpace.coordSectionEquiv`, `PaperLib.AlgebraicGeometry.AffineSpace.isPullback_coordSection_map`, `PaperLib.AlgebraicGeometry.AffineSpace.isClosedImmersion_coordSection`, `PaperLib.AlgebraicGeometry.AffineSpace.coordSection_spec_eq`, `PaperLib.AlgebraicGeometry.AffineSpace.ker_coordSection_eq_iff`, `PaperLib.AlgebraicGeometry.AffineSpace.ker_coordSection_appTop_eq_iff`: section bijection, base change, closed-immersion structure, affine `aeval` comparison, and kernel injectivity.
- `PaperLib.AlgebraicGeometry.AffineSpace.translate_neg_specIso_hom`, `PaperLib.AlgebraicGeometry.AffineSpace.sumIsoHom_sectionStraightening`, `PaperLib.AlgebraicGeometry.AffineSpace.coordSection_sumIsoHom`, `PaperLib.AlgebraicGeometry.AffineSpace.isClosedImmersion_sectionGraph`, `PaperLib.AlgebraicGeometry.AffineSpace.ker_sectionGraph_eq_iff`, `PaperLib.AlgebraicGeometry.AffineSpace.sectionGraph_sectionStraightening`, `PaperLib.AlgebraicGeometry.AffineSpace.sectionGraph_sectionStraightening_self`, `PaperLib.AlgebraicGeometry.AffineSpace.coordSection_one_ne_zeroSection_spec_int`, `PaperLib.AlgebraicGeometry.AffineSpace.ker_coordSection_one_ne_ker_zeroSection_spec_int`, `PaperLib.AlgebraicGeometry.AffineSpace.coordSection_one_translate_neg_one_spec_int`: affine polynomial intertwining, iterated-sum rectification of section graphs, and `Spec (.of ℤ)` witnesses.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Bass, Connell & Wright 1982](https://doi.org/10.1090/s0273-0979-1982-15032-7), *The Jacobian conjecture: Reduction of degree and formal expansion of the inverse*; [Kambayashi 1975](https://doi.org/10.1016/0021-8693(75)90058-7), *On the absence of nontrivial separable forms of the affine plane*


