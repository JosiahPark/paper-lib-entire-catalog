# Ellipsoid Simplex

Area `PaperLib.Optimization.EllipsoidSimplex` of DeepMind's PaperLib: 1 modules, 53 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 53 | Linear Optimization over Ellipsoid--Simplex Intersections |

### Linear Optimization over Ellipsoid--Simplex Intersections

`PaperLib.Optimization.EllipsoidSimplex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/EllipsoidSimplex/Basic.lean) · 53 public theorems · 8 definitions · 808 lines

Flags: 3 formalization caveats

Closed-form linear maximization over ellipsoid--simplex intersections `{p' | IsProbDist p'} ∩ {p' | dotProduct (p' - p) (A *ᵥ (p' - p)) ≤ α}` on a finite index type `ι`, spectral simplex-to-hyperplane relaxation, and Fisher--Pearson sample-variance-penalization (SVP) duality and covariance identities.

**Main declarations**

- `ellipsoidSet`, `ellipsoidSimplexSet`, `fisherDiagMatrix`, `fisherChiSqSq`, `dotProduct_mulVec_fisherDiagMatrix`, `posSemidef_fisherDiagMatrix`, `posDef_fisherDiagMatrix`.
- `abs_sub_le_min_of_mem_ellipsoidSet`, `ellipsoidSimplexSet_eq_hyperplane_inter`, `ellipsoidSimplexSet_fisherDiagMatrix_eq_of_le`, `ellipsoidSimplexSet_fisherDiagMatrix_eq_of_le_mul`.
- `schurVal`, `ellipsoidOptDir`, `schurVal_nonneg`, `schurVal_eq_zero_iff`, `dotProduct_le_sqrt_mul_schurVal`, `isGreatest_ellipsoid_hyperplane`, `isGreatest_ellipsoidSimplexSet`, `sSup_ellipsoidSimplexSet`.
- `fisherDiagMatrix_inv`, `schurVal_fisherDiagMatrix`, `svpWorstDir`, `sum_svpWorstDir_eq_zero`, `fisherChiSqSq_svpWorstDir`, `dotProduct_svpWorstDir`, `ellipsoidOptDir_fisherDiagMatrix`, `isGreatest_ellipsoidSimplexSet_fisherDiagMatrix`, `sSup_ellipsoidSimplexSet_fisherDiagMatrix`.
- `ellipsoidSimplexSet_finTwo_eq_witness`, `sSup_ellipsoidSimplexSet_finTwo_witness`, `ellipsoidSimplexSet_finTwo_ne_hyperplane_witness`, `schurVal_finTwo_const_witness`, `exists_nontrivial_ellipsoidSimplex_strict`, `exists_nontrivial_ellipsoidSimplex_hyperplane_ne`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in EllipsoidSimplex.Basic (Linear Optimization over Ellipsoid--Simplex Intersections). (15 declarations; Duchi & Namkoong 2021; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Horn & Johnson 2012)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in EllipsoidSimplex.Basic (Linear Optimization over Ellipsoid--Simplex Intersections). (15 declarations; Duchi & Namkoong 2021; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Horn & Johnson 2012)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in EllipsoidSimplex.Basic (Linear Optimization over Ellipsoid--Simplex Intersections). (15 declarations; Duchi & Namkoong 2021; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Horn & Johnson 2012)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in EllipsoidSimplex.Basic (Linear Optimization over Ellipsoid--Simplex Intersections). (8 declarations; Duchi & Namkoong 2021; Ben-Tal, den Hertog, De Waegenaere et al. 2012; Horn & Johnson 2012)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Duchi & Namkoong 2021](https://doi.org/10.1214/20-aos2004), *Learning models with uniform performance via distributionally robust optimization*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


