# Tolerated Tverberg

Area `PaperLib.Geometry.ToleratedTverberg` of DeepMind's PaperLib: 4 modules, 108 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 21 | Classical Tverberg Exactness and Exact One-Dimensional Tolerance |
| `Defs` | 79 | Tolerant Tverberg Partitions, Set Tolerance, and Extremal Tolerances |
| `MulzerStein` | 2 | Mulzer–Stein Projection-Halving Bounds and Sharpness Counterexamples |
| `SoberonStrausz` | 6 | The Soberón–Strausz Prime-Power Tolerated Tverberg Theorem and Consequences |

### Classical Tverberg Exactness and Exact One-Dimensional Tolerance

`PaperLib.Geometry.ToleratedTverberg.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ToleratedTverberg/Basic.lean) · 21 public theorems · 2 definitions · 829 lines

This module develops the standard Lean axioms quantitative theory of classical and iterated Tverberg bounds, general-position tightness at zero tolerance, and exact single-part and one-dimensional formulas for `Convex.toleratedTverbergNumber` (`N(d, t, r)`) on `EuclideanSpace ℝ (Fin d)`:

1. **Classical Tverberg, iterated Tverberg, and general-position `t = 0` exactness**: `Convex.hasTolerantPartition_zero_of_card_ge`, `Convex.hasTolerantPartition_of_succ_mul_tverberg_le`, `Convex.exists_forall_hasTolerantPartition`, `Convex.toleratedTverbergNumber_le_iff`, `Convex.toleratedTverbergNumber_le_succ_mul_tverberg`, `Convex.div_tverberg_sub_one_le_setTolerance`, `Convex.div_tverberg_sub_one_le_minTolerance`, `Convex.exists_isInGeneralPositionSet_not_hasTolerantPartition_zero` (via geometric Hahn–Banach openness of empty convex-hull intersection and perturbation into general position), and exact evaluation `Convex.toleratedTverbergNumber_zero`.
2. **Exact single-part (`r = 1`) and dimension-one (`d = 1`) formulas**: `Convex.toleratedTverbergNumber_one_right`, `Convex.hasIndexedTolerantPartition_dim_one` (for arbitrary point multisets via `Tuple.sort`), `Convex.hasTolerantPartition_dim_one_of_card_ge`, `Convex.not_hasTolerantPartition_dim_one_pred`, `Convex.toleratedTverbergNumber_one_left`, `Convex.minTolerance_one_eq`, and the unconditional dimension-one Soberón–Strausz bound `Convex.toleratedTverbergNumber_one_le_soberonStrausz`.

**Main declarations**

- `Convex.hasTolerantPartition_zero_of_card_ge`, `Convex.hasTolerantPartition_of_succ_mul_tverberg_le`, `Convex.exists_forall_hasTolerantPartition`, `Convex.hasTolerantPartition_of_toleratedTverbergNumber_le`, `Convex.toleratedTverbergNumber_le_iff`, `Convex.toleratedTverbergNumber_mono_middle`, `Convex.toleratedTverbergNumber_mono_right`, `Convex.toleratedTverbergNumber_le_succ_mul_tverberg`, `Convex.div_tverberg_sub_one_le_setTolerance`, `Convex.div_tverberg_sub_one_le_minTolerance`
- `Convex.exists_isInGeneralPositionSet_not_hasTolerantPartition_zero`, `Convex.toleratedTverbergNumber_zero`
- `Convex.toleratedTverbergNumber_one_right`, `Convex.hasIndexedTolerantPartition_dim_one`, `Convex.hasTolerantPartition_dim_one_of_card_ge`, `Convex.not_hasTolerantPartition_dim_one_pred`, `Convex.toleratedTverbergNumber_one_left`, `Convex.minTolerance_one_eq`, `Convex.toleratedTverbergNumber_one_le_soberonStrausz`

**Literature-linked results**

- *theorem, exact match* — Proves exact zero-tolerance Tverberg numbers N(d, 0, r) = (r - 1)(d + 1) + 1 via general-position tightness, iterated-Tverberg upper bounds, and exact 1D tolerated Tverberg formulas. (21 declarations; Tverberg 1966; Larman 1972; Soberón & Strausz 2012; Bárány & Soberón 2018)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Tverberg 1966](https://doi.org/10.1112/jlms/s1-41.1.123), *A Generalization of Radon's Theorem*; [Larman 1972](https://doi.org/10.1112/blms/4.1.6), *On Sets Projectively Equivalent to the Vertices of a Convex Polytope*; [Soberón & Strausz 2012](https://doi.org/10.1007/s00454-011-9379-z), *A Generalisation of Tverberg’s Theorem*; [Bárány & Soberón 2018](https://doi.org/10.1090/bull/1634), *Tverberg's theorem is 50 years old: A survey*


### Tolerant Tverberg Partitions, Set Tolerance, and Extremal Tolerances

`PaperLib.Geometry.ToleratedTverberg.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ToleratedTverberg/Defs.lean) · 79 public theorems · 8 definitions · 972 lines

Flags: 4 formalization caveats

This module develops the standard Lean axioms foundational definitions and structural API for tolerant Tverberg partitions of finite point sets and indexed point families in real vector spaces and in canonical Euclidean space `EuclideanSpace ℝ (Fin d)`:

1. **Tolerant partitions of finite sets and indexed families**: `Convex.IsTolerantPartition`, `Convex.HasTolerantPartition`, `Convex.IsIndexedTolerantPartition`, `Convex.HasIndexedTolerantPartition`, part-cardinality and quotient upper bounds, monotonicity in tolerance `t` and supersets, the injective-embedding bridge from `HasIndexedTolerantPartition` to `HasTolerantPartition`, and part-merging monotonicity in the part count `r`.
2. **Set tolerance, affine invariance, and disjoint-union superadditivity**: `Convex.setTolerance`, `Convex.setTolerance_le_div`, invariance under real affine equivalences (`Convex.hasTolerantPartition_map_affineEquiv_iff`, `Convex.setTolerance_map_affineEquiv`), and superadditivity on disjoint unions (`Convex.setTolerance_union_ge_add_one`, `Convex.setTolerance_union_ge`).
3. **Extremal tolerances and the tolerated Tverberg number on `EuclideanSpace ℝ (Fin d)`**: `Convex.minTolerance`, `Convex.maxTolerance`, and `Convex.toleratedTverbergNumber`, together with attainability, monotonicity in `n`, `t`, and `r`, and quotient upper bounds in positive dimension `1 ≤ d`.

**Main declarations**

- `Convex.IsTolerantPartition`, `Convex.HasTolerantPartition`
- `Convex.IsIndexedTolerantPartition`, `Convex.HasIndexedTolerantPartition`, `Convex.HasIndexedTolerantPartition.hasTolerantPartition_map`, `Convex.HasIndexedTolerantPartition.hasTolerantPartition_of_subset`
- `Convex.HasTolerantPartition.mono_part`, `Convex.HasIndexedTolerantPartition.mono_part`
- `Convex.setTolerance`, `Convex.setTolerance_le_div`, `Convex.setTolerance_anti_right`
- `Convex.hasTolerantPartition_map_affineEquiv_iff`, `Convex.setTolerance_map_affineEquiv`
- `Convex.setTolerance_union_ge_add_one`, `Convex.setTolerance_union_ge`
- `Convex.minTolerance`, `Convex.maxTolerance`, `Convex.toleratedTverbergNumber`, `Convex.minTolerance_le_setTolerance`, `Convex.setTolerance_le_maxTolerance`, `Convex.maxTolerance_le_div`

**Literature-linked results**

- *theorem, close match* — Proves affine-equivalence invariance, monotonicity in cardinality, dimension, and tolerance, and Galois-type threshold equivalences between minTolerance and toleratedTverbergNumber. (79 declarations; Larman 1972; Soberón & Strausz 2012; Bárány & Soberón 2018; Soberón 2014)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Larman 1972](https://doi.org/10.1112/blms/4.1.6), *On Sets Projectively Equivalent to the Vertices of a Convex Polytope*; [Soberón & Strausz 2012](https://doi.org/10.1007/s00454-011-9379-z), *A Generalisation of Tverberg’s Theorem*; [Bárány & Soberón 2018](https://doi.org/10.1090/bull/1634), *Tverberg's theorem is 50 years old: A survey*; [Soberón 2014](https://doi.org/10.1007/s00493-014-2969-7), *Equal coefficients and tolerance in coloured Tverberg partitions*


### Mulzer–Stein Projection-Halving Bounds and Sharpness Counterexamples

`PaperLib.Geometry.ToleratedTverberg.MulzerStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ToleratedTverberg/MulzerStein.lean) · 2 public theorems · 0 definitions · 284 lines

This module establishes the all-dimension projection-halving upper bound of Mulzer and Stein (*Internat. J. Comput. Geom. Appl.* 24 (2014), 261–273) on tolerant Tverberg partitions and the tolerated Tverberg number `Convex.toleratedTverbergNumber`, together with hypothesis-sharpness counterexamples for the Soberón–Strausz bound:

1. **All-dimension Mulzer–Stein (2014) projection-halving theorem**: `Convex.hasIndexedTolerantPartition_mulzer_stein`, `Convex.hasTolerantPartition_mulzer_stein`, and `Convex.mulzer_stein_toleratedTverbergNumber_le`, proving by median-coordinate halving on point families that `N(d, t, r) ≤ 2 ^ (d - 1) * (r * (t + 2) - 1)` for all `1 ≤ d` and `1 ≤ r`.
2. **Hypothesis-sharpness counterexamples**: `Convex.not_toleratedTverbergNumber_le_soberonStrausz_r_eq_one` (refuting the Soberón–Strausz formula at `r = 1` for `1 ≤ d` and `1 ≤ t`), and `Convex.not_hasIndexedTolerantPartition_dim_zero_three` (refuting indexed tolerant partitions of `3` points at `d = 0, r = 2, t = 1`).

**Main declarations**

- `Convex.hasIndexedTolerantPartition_mulzer_stein`
- `Convex.hasTolerantPartition_mulzer_stein`
- `Convex.mulzer_stein_toleratedTverbergNumber_le`
- `Convex.not_toleratedTverbergNumber_le_soberonStrausz_r_eq_one`
- `Convex.not_hasIndexedTolerantPartition_dim_zero_three`

**Literature-linked results**

- *theorem, close match* — Proves the unconditional all-dimension projection-halving upper bound on tolerant r-partitions and tolerated Tverberg numbers together with degenerate r = 1 and d = 0 sharpness checks. (5 declarations; Mulzer & Werner 2013; Bárány & Soberón 2018; Soberón & Strausz 2012; Tverberg 1966)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Mulzer & Werner 2013](https://doi.org/10.1007/s00454-013-9528-7), *Approximating Tverberg Points in Linear Time for Any Fixed Dimension*; [Bárány & Soberón 2018](https://doi.org/10.1090/bull/1634), *Tverberg's theorem is 50 years old: A survey*; [Soberón & Strausz 2012](https://doi.org/10.1007/s00454-011-9379-z), *A Generalisation of Tverberg’s Theorem*; [Tverberg 1966](https://doi.org/10.1112/jlms/s1-41.1.123), *A Generalization of Radon's Theorem*


### The Soberón–Strausz Prime-Power Tolerated Tverberg Theorem and Consequences

`PaperLib.Geometry.ToleratedTverberg.SoberonStrausz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ToleratedTverberg/SoberonStrausz.lean) · 6 public theorems · 0 definitions · 162 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module declares the canonical missing-pillar megatheorem for the prime-power tolerated Tverberg bound of Soberón and Strausz (*Discrete & Computational Geometry* 47 (2012), no. 3, 455–460, Theorem 1) on `EuclideanSpace ℝ (Fin d)` (`Convex.soberon_strausz_toleratedTverbergNumber_le`), and derives its tagged `@[megatheorem_corollary]` consequences:

1. **Soberón–Strausz prime-power megatheorem**: for `1 ≤ d`, any prime power `r` (`IsPrimePow r`), and any `t : ℕ`, `toleratedTverbergNumber d t r ≤ (r - 1) * (t + 1) * (d + 1) + 1`.
2. **Finite-dimensional vector-space form**: `Convex.soberon_strausz_hasTolerantPartition`, transporting the Euclidean bound along a linear equivalence `E ≃ₗ[ℝ] EuclideanSpace ℝ (Fin (Module.finrank ℝ E))`.
3. **García-Colín (`r = 2`) and Larman (`r = 2, t = 1`) corollaries**: `Convex.garcia_colin_toleratedTverbergNumber_two_le` and `Convex.larman_toleratedTverbergNumber_one_two_le`.
4. **Unconditional composite-`r` bound via Bertrand's postulate**: `Convex.toleratedTverbergNumber_le_two_mul_sub_two`, proving `toleratedTverbergNumber d t r ≤ (2 * r - 2) * (t + 1) * (d + 1) + 1` for every `1 ≤ d` and every `2 ≤ r` (without assuming `r` is a prime power) by choosing a prime `r ≤ p ≤ 2 * (r - 1)` via `Nat.exists_prime_lt_and_le_two_mul` and merging `p` parts down to `r` parts.
5. **Integer-floor tolerance lower bounds**: `Convex.soberon_strausz_div_sub_one_le_setTolerance` and `Convex.soberon_strausz_div_sub_one_le_minTolerance`.

**Megatheorems (literature results taken as axioms)**

- `soberon_strausz_toleratedTverbergNumber_le` — Soberón–Strausz Prime-Power Tolerated Tverberg Theorem [Soberón & Strausz 2012]

**Main declarations**

- `Convex.soberon_strausz_toleratedTverbergNumber_le`
- `Convex.soberon_strausz_hasTolerantPartition`
- `Convex.garcia_colin_toleratedTverbergNumber_two_le`
- `Convex.larman_toleratedTverbergNumber_one_two_le`
- `Convex.toleratedTverbergNumber_le_two_mul_sub_two`
- `Convex.soberon_strausz_div_sub_one_le_setTolerance`
- `Convex.soberon_strausz_div_sub_one_le_minTolerance`

**Literature-linked results**

- *theorem, exact match* — States the Soberón-Strausz prime-power tolerated Tverberg theorem N(d, t, r) ≤ (r - 1)(t + 1)(d + 1) + 1 for every dimension d ≥ 1, prime power r, and tolerance t. (1 declaration; Soberón & Strausz 2012)
- *theorem, exact match* — Derives tolerant-partition existence, the r = 2 tolerated Radon bound (t + 1)(d + 1) + 1, Larman's t = 1, r = 2 bound 2d + 3, and linear lower bounds on setTolerance and minTolerance. (6 declarations; Soberón & Strausz 2012; Larman 1972; Soberón 2014; Bárány & Soberón 2018)

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Soberón & Strausz 2012](https://doi.org/10.1007/s00454-011-9379-z), *A Generalisation of Tverberg’s Theorem*; [Larman 1972](https://doi.org/10.1112/blms/4.1.6), *On Sets Projectively Equivalent to the Vertices of a Convex Polytope*; [Soberón 2014](https://doi.org/10.1007/s00493-014-2969-7), *Equal coefficients and tolerance in coloured Tverberg partitions*; [Bárány & Soberón 2018](https://doi.org/10.1090/bull/1634), *Tverberg's theorem is 50 years old: A survey*


