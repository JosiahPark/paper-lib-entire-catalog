# Affine Isoperimetric

Area `PaperLib.Geometry.AffineIsoperimetric` of DeepMind's PaperLib: 3 modules, 62 public theorems, 9 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlaschkeSantalo` | 23 | The Blaschke–Santaló Inequality and Its Ellipsoid Equality Case |
| `PettyProjection` | 34 | Petty's Projection Inequality |
| `SantaloEquality` | 5 | The Blaschke–Santaló Ellipsoid Equality Case and Concrete Witnesses |

### The Blaschke–Santaló Inequality and Its Ellipsoid Equality Case

`PaperLib.Geometry.AffineIsoperimetric.BlaschkeSantalo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/AffineIsoperimetric/BlaschkeSantalo.lean) · 23 public theorems · 5 definitions · 980 lines

This module proves the Blaschke–Santaló inequality and its complete ellipsoid equality characterization for origin-symmetric convex bodies under standard Lean axioms, building on closed convex Steiner symmetrization, single-body dense Steiner rounding, one-sided polarity, the Kneser–Süss equality theorem for multiplicative Brunn–Minkowski, and the Meyer–Pajor $\ell_2$-suspension method:

- **Meyer–Pajor polar hyperplane slice inclusion and Steiner monotonicity**: for any convex body $K$ containing $0$ in its interior and any unit vector $u$, the hyperplane slices $H_t = \{y \in u^\perp \mid y + t u \in K^\circ\}$ and $\widetilde{H}_t$ of $(S_u K)^\circ$ satisfy $\frac{1}{2} H_t + \frac{1}{2} H_{-t} \subseteq \widetilde{H}_t$. When $K$ is origin-symmetric, $H_{-t} = -H_t$ and multiplicative Brunn–Minkowski integrated over $t \in \mathbb{R}$ yield $\mathrm{vol}(K^\circ) \le \mathrm{vol}((S_u K)^\circ)$, whereas a concrete one-dimensional interval witness shows that origin symmetry cannot be dropped.
- **Linear invariance and the Blaschke–Santaló inequality**: for any continuous linear equivalence $T$, $(T K)^\circ = (T^\dagger)^{-1}(K^\circ)$ preserves the Mahler volume product $\mathrm{vol}(K)\,\mathrm{vol}(K^\circ)$; rescaling to unit-ball volume and applying dense Steiner rounding proves $\mathrm{vol}(K)\,\mathrm{vol}(K^\circ) \le \mathrm{vol}(B_1)^2$ for every origin-symmetric convex body $K$ with $0 \in \mathrm{int}(K)$.
- **$\ell_2$-suspension and the ellipsoid equality characterization**: the $\ell_2$-suspension $\widetilde{K} = \{p \in \mathbb{R}^{n+1} \mid \|p_{\mathrm{init}}\|_K^2 + p_n^2 \le 1\}$ commutes with polarity ($\widetilde{K}^\circ = \widetilde{K^\circ}$) and scales Lebesgue volume by $C_n = \int_{-1}^1 (1 - z^2)^{n/2}\,dz > 0$. Combining diagonal Steiner symmetrization on $\widetilde{K}$ with Kneser–Süss equality and inductive descent proves that for $n \ge 1$ and origin-symmetric $K \subseteq \mathbb{R}^n$ with $0 \in \mathrm{int}(K)$, $\mathrm{vol}(K)\,\mathrm{vol}(K^\circ) = \mathrm{vol}(B_1)^2$ holds if and only if $K$ is an ellipsoid.
- **Concrete witnesses**: equality on Euclidean unit balls and strict inequality $\mathrm{vol}(Q)\,\mathrm{vol}(Q^\circ) = 8 < \mathrm{vol}(B_1)^2$ on the planar square $Q = [-1, 1]^2$.

**Main declarations**

- `ConvexBody.IsOriginSymmetric.steinerSymmetral`, `ConvexBody.IsOriginSymmetric.iteratedSteinerSymmetral`, `ConvexBody.IsOriginSymmetric.polarBody`, `ConvexBody.zero_mem_interior_steinerSymmetral`, `ConvexBody.zero_mem_interior_iteratedSteinerSymmetral`: preservation of origin symmetry and origin-interior membership under Steiner symmetrization and polarity.
- `ConvexBody.polarHyperplaneSlice`, `ConvexBody.meyer_pajor_polarHyperplaneSlice_subset`: polar hyperplane slices orthogonal to $u$ and the Meyer–Pajor Minkowski-average inclusion.
- `ConvexBody.volume_polarBody_le_steinerSymmetral`, `ConvexBody.volume_polarBody_le_iteratedSteinerSymmetral`, `ConvexBody.exists_volume_polarBody_steinerSymmetral_lt`: Steiner monotonicity of polar volume for origin-symmetric convex bodies and sharpness of the origin-symmetry hypothesis.
- `ConvexBody.zero_mem_interior_mapCLM_equiv`, `ConvexBody.polarBody_mapCLM_equiv`, `ConvexBody.volume_mul_volume_polarBody_mapCLM_equiv`, `ConvexBody.volume_mul_volume_polarBody_le`: linear invariance of the Mahler volume product and the Blaschke–Santaló inequality.
- `ConvexBody.l2Suspension`, `ConvexBody.zero_mem_interior_l2Suspension`, `ConvexBody.IsOriginSymmetric.l2Suspension`, `ConvexBody.l2Suspension_closedBall_one`, `ConvexBody.polarBody_l2Suspension`, `ConvexBody.volume_l2Suspension`: the $\ell_2$-suspension, its polar body, and its exact volume scaling law.
- `ConvexBody.volume_mul_volume_polarBody_eq_iff_isEllipsoid`: complete characterization of equality in the Blaschke–Santaló inequality by ellipsoids in $\mathbb{R}^n$ ($n \ge 1$).
- `ConvexBody.volume_mul_volume_polarBody_closedBall_one`, `ConvexBody.zero_mem_interior_unitSquareEuclideanFinTwo`, `ConvexBody.volume_mul_volume_polarBody_unitSquareEuclideanFinTwo`, `ConvexBody.volume_mul_volume_polarBody_unitSquareEuclideanFinTwo_lt`: concrete equality and strict-inequality witnesses.

**Literature-linked results**

- *theorem, exact match* — Meyer-Pajor polar slice inclusion, monotonicity of polar volume under Steiner symmetrization of origin-symmetric convex bodies, GL-invariance of the Mahler product, and the Blaschke-Santaló inequality. (5 declarations; Schneider 2014; Gardner 2006; Artstein-Avidan, Giannopoulos & Milman 2015; Böröczky 2010)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Böröczky 2010](https://doi.org/10.1016/j.aim.2010.04.014), *Stability of the Blaschke-Santaló and the affine isoperimetric inequality*


### Petty's Projection Inequality

`PaperLib.Geometry.AffineIsoperimetric.PettyProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/AffineIsoperimetric/PettyProjection.lean) · 34 public theorems · 0 definitions · 1,345 lines

This module proves Petty's projection inequality for convex bodies with nonempty interior in any finite-dimensional real inner product space `E`, establishes full affine (`\mathrm{GL}(E)` and translation) invariance of Petty's projection product, evaluates the explicit maximizing bound in dimension three (`(4 / 3) ^ 3`), and exhibits two-dimensional positive and strict-inequality witnesses (Euclidean unit disk vs centered square `[-1, 1]^2`).

**Main declarations**

- `ConvexBody.volume_add_segment_eq_add_projArea`, `ConvexBody.volume_add_segment_eq_add_projArea_sub`: exact Minkowski segment-sum volume formulas in terms of `ConvexBody.projArea`.
- `ConvexBody.interior_steinerSymmetral_nonempty`, `ConvexBody.interior_iteratedSteinerSymmetral_nonempty`, `ConvexBody.projArea_steinerSymmetral_le_avg`, `ConvexBody.steinerSymmetral_polarProjectionBody_subset`, `ConvexBody.steinerSymmetral_polarProjectionBody_le`, `ConvexBody.volume_polarProjectionBody_le_steinerSymmetral`, `ConvexBody.volume_polarProjectionBody_le_iteratedSteinerSymmetral`: Steiner inclusion and volume monotonicity of polar projection bodies.
- `ConvexBody.interior_closedBall_nonempty`, `ConvexBody.interior_map_linearEquiv_nonempty`, `ConvexBody.polarProjectionBody_anti`, `ConvexBody.polarProjectionBody_vadd`, `ConvexBody.projArea_map_linearEquiv`, `ConvexBody.polarProjectionBody_map_linearEquiv`, `ConvexBody.volume_polarProjectionBody_mul_volume_pow_vadd`, `ConvexBody.volume_polarProjectionBody_mul_volume_pow_smul`, `ConvexBody.volume_polarProjectionBody_mul_volume_pow_map_linearEquiv`, `ConvexBody.volume_polarProjectionBody_mul_volume_pow_le`, `ConvexBody.polarProjectionBody_closedBall`, `ConvexBody.volume_polarProjectionBody_mul_volume_pow_unitBall`, `ConvexBody.volume_polarProjectionBody_mul_volume_pow_le_div_pow`: affine invariance and Petty's projection inequality in arbitrary dimension.
- `ConvexBody.projArea_unitBall_euclideanFinThree`, `ConvexBody.polarProjectionBody_unitBall_euclideanFinThree`, `ConvexBody.volume_polarProjectionBody_mul_volume_sq_unitBall_finThree`, `ConvexBody.volume_polarProjectionBody_mul_volume_sq_le_finThree`: explicit three-dimensional unit-ball evaluation `(4 / 3) ^ 3` and sharp Petty bound.
- `ConvexBody.volume_polarProjectionBody_mul_volume_unitBall_finTwo`, `ConvexBody.volume_polarProjectionBody_mul_volume_le_finTwo`, `ConvexBody.interior_unitSquareEuclideanFinTwo_nonempty`, `ConvexBody.projArea_unitSquareEuclideanFinTwo`, `ConvexBody.volume_unitSquareEuclideanFinTwo`, `ConvexBody.volume_polarProjectionBody_unitSquareEuclideanFinTwo`, `ConvexBody.volume_polarProjectionBody_mul_volume_unitSquareEuclideanFinTwo`, `ConvexBody.volume_polarProjectionBody_mul_volume_unitSquare_lt_unitBall_finTwo`: two-dimensional positive and strict-inequality witnesses (`π ^ 2 / 4` on the unit disk vs `2` on `[-1, 1]^2`).

**Literature-linked results**

- *theorem, exact match* — Segment-addition projection formula, Steiner inclusion for polar projection bodies, affine invariance of Petty's projection product, and Petty's projection inequality. (6 declarations; Schneider 2014; Gardner 2006; Lutwak 1986)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Lutwak 1986](https://doi.org/10.4310/jdg/1214439900), *On some affine isoperimetric inequalities*


### The Blaschke–Santaló Ellipsoid Equality Case and Concrete Witnesses

`PaperLib.Geometry.AffineIsoperimetric.SantaloEquality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/AffineIsoperimetric/SantaloEquality.lean) · 5 public theorems · 4 definitions · 1,223 lines

This module proves the complete ellipsoid characterization of equality in the Blaschke–Santaló inequality for origin-symmetric convex bodies in $\mathbb{R}^n$ ($n \ge 1$) in Lean with standard axioms, together with concrete equality and strict-inequality witnesses:

- **Ellipsoid equality characterization**: combining the Meyer–Pajor $\ell_2$-suspension (`PaperLib.Geometry.AffineIsoperimetric.BlaschkeSantalo`) with $45^\circ$ diagonal Steiner symmetrization, Kneser–Süss equality for multiplicative Brunn–Minkowski, and inductive descent shows that for $n \ge 1$ and an origin-symmetric convex body $K \subseteq \mathbb{R}^n$ with $0 \in \mathrm{int}(K)$, $\mathrm{vol}(K)\,\mathrm{vol}(K^\circ) = \mathrm{vol}(B_1)^2$ holds if and only if $K$ is an ellipsoid.
- **Concrete witnesses**: equality on Euclidean unit balls in arbitrary finite-dimensional real inner product spaces, exact Mahler volume product $\mathrm{vol}(Q)\,\mathrm{vol}(Q^\circ) = 8$ for the planar square $Q = [-1, 1]^2$, and strict Blaschke–Santaló inequality $\mathrm{vol}(Q)\,\mathrm{vol}(Q^\circ) < \mathrm{vol}(B_1)^2$.

**Main declarations**

- `ConvexBody.volume_mul_volume_polarBody_eq_iff_isEllipsoid`: complete characterization of equality in the Blaschke–Santaló inequality by ellipsoids in $\mathbb{R}^n$ ($n \ge 1$).
- `ConvexBody.volume_mul_volume_polarBody_closedBall_one`, `ConvexBody.zero_mem_interior_unitSquareEuclideanFinTwo`, `ConvexBody.volume_mul_volume_polarBody_unitSquareEuclideanFinTwo`, `ConvexBody.volume_mul_volume_polarBody_unitSquareEuclideanFinTwo_lt`: concrete equality and strict-inequality witnesses.

**Literature-linked results**

- *theorem, exact match* — Complete characterization of equality vol(K) vol(K°) = vol(B₁)² for origin-symmetric convex bodies in ℝⁿ by centered ellipsoids, together with ball and planar-square evaluations. (4 declarations; Schneider 2014; Gardner 2006; Böröczky 2010)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Böröczky 2010](https://doi.org/10.1016/j.aim.2010.04.014), *Stability of the Blaschke-Santaló and the affine isoperimetric inequality*


