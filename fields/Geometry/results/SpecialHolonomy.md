# Special Holonomy

Area `PaperLib.Geometry.SpecialHolonomy` of DeepMind's PaperLib: 8 modules, 670 public theorems, 186 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `G2Algebra` | 89 | Standard $G_2$ Exterior Algebra on $\mathbb{R}^7$ |
| `G2Decomp` | 94 | Higher-Degree $G_2$ Form Decompositions and $L : \Lambda^5_7 \xrightarrow{\sim} \Lambda^4_7$ |
| `GibbonsHawking` | 135 | The Gibbons–Hawking Ansatz and Reverse Hopf Fibration |
| `ManifoldForm` | 65 | Smooth $G_2$ $3$-Forms, Metric and Orientation Recovery, and Torsion Classes |
| `SU3Reduction` | 69 | Algebraic Reductions of $G_2$, $\mathrm{Spin}(7)$, and $\mathrm{SU}(4)$ to $\mathrm{SU}(3)$ |
| `SU3Structure` | 103 | Algebraic $\mathrm{SU}(3)$-Structures and Standard Coordinate Exterior Algebra |
| `Spin7Algebra` | 86 | Linear Algebra of Standard `Spin(7)`-Structures on `ℝ⁸` |
| `Spin7ManifoldForm` | 29 | Smooth $\mathrm{Spin}(7)$ $4$-Forms and Boundary Extension to $G_2$ $3$-Forms |

### Standard $G_2$ Exterior Algebra on $\mathbb{R}^7$

`PaperLib.Geometry.SpecialHolonomy.G2Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpecialHolonomy/G2Algebra.lean) · 89 public theorems · 27 definitions · 1,255 lines

Pointwise exterior algebra of the standard $G_2$ $3$-form $\varphi_0$ on `EuclideanSpace ℝ (Fin 7)` (`0`-indexed `0..6` matching `1..7` in the source), built directly on `TauCeti`'s canonical alternating-form, wedge-product, interior-product, and Hodge-star APIs (`ContinuousAlternatingMap.wedge`, `ContinuousAlternatingMap.curryLeft`, `TauCeti.alternatingFormEquiv`, `TauCeti.alternatingFormInner`, `Orientation.formHodgeStar`).

**Main declarations**

- `SpecialHolonomy.stdBasis7`, `SpecialHolonomy.stdOrientation7`, `SpecialHolonomy.stdVol7`, `SpecialHolonomy.stdBasisForm`, `SpecialHolonomy.formHodgeStar_invol`: standard frame, orientation, volume $7$-form, elementary coordinate forms, and Hodge star involution.
- `SpecialHolonomy.kDelta`, `SpecialHolonomy.det2Int`, `SpecialHolonomy.det3Int`, `SpecialHolonomy.det4Int`: computable exposed integer determinant evaluators for degrees $2, 3, 4$ and coordinate evaluation lemmas (`stdBasisForm_apply_two`, `stdBasisForm_apply_three`, `stdBasisForm_apply_four`).
- `SpecialHolonomy.g2TripleSign`, `SpecialHolonomy.stdG2Form`: standard $G_2$ $3$-form $\varphi_0 = dx_{012} + dx_{034} + dx_{056} + dx_{135} - dx_{146} - dx_{236} - dx_{245}$.
- `SpecialHolonomy.g2QuadSign`, `SpecialHolonomy.stdG2DualForm`: Hodge dual $4$-form $\star\varphi_0 = dx_{3456} + dx_{1256} + dx_{1234} + dx_{0246} - dx_{0235} - dx_{0145}
- dx_{0136}$, with norms $7$, $\varphi_0 \wedge \star\varphi_0 = 7\,\mathrm{vol}_7$, and $\varphi_0 \wedge \varphi_0 = 0$.
- `SpecialHolonomy.g2WedgeStarTwo`, `SpecialHolonomy.g2OneToTwoMap`, `SpecialHolonomy.g2TwoToOneMap`, `SpecialHolonomy.g2LambdaTwo7`, `SpecialHolonomy.g2LambdaTwo14`, `SpecialHolonomy.projG2Two7`, `SpecialHolonomy.projG2Two14`, `SpecialHolonomy.isCompl_g2LambdaTwo7_g2LambdaTwo14`, `SpecialHolonomy.g2OneToTwo7`: self-adjoint operator $T(\beta) = \star(\beta \wedge \varphi_0)$ with minimal polynomial $T^2 = T + 2\,\mathrm{id}$, orthogonal splitting $\Lambda^2 = \Lambda^2_7 \oplus \Lambda^2_{14}$ of dimensions $7, 14$, projectors, and explicit linear equivalence $\Lambda^1 \simeq \Lambda^2_7$.
- `SpecialHolonomy.IsG2InstantonForm`: $\beta \wedge \star\varphi_0 = 0 \iff \beta \in \Lambda^2_{14}$.
- `SpecialHolonomy.stdG2Form_metric_recovery`: $\frac{1}{6}(\iota_X\varphi_0 \wedge \iota_Y\varphi_0 \wedge \varphi_0) = \langle X, Y \rangle\,\mathrm{vol}_7$.
- `SpecialHolonomy.two_smul_formHodgeStar_wedge_dual_eq_three_smul_wedge`, `SpecialHolonomy.formHodgeStar_one_eq_third_wedge_stdG2DualForm`, `SpecialHolonomy.formHodgeStar_one_eq_neg_quarter_wedge_stdG2Form`, `SpecialHolonomy.g2OneToThree7Map`, `SpecialHolonomy.g2ThreeToOneMap`: algebraic $G_2$ identities relating $\star$, $\varphi_0$, and $\star\varphi_0$ on $\Lambda^1$ and $\Lambda^2_7$.
- Concrete `[Nontrivial]` positive & negative witnesses: `SpecialHolonomy.stdG2Two7Witness`, `SpecialHolonomy.stdG2Two14Witness`, `SpecialHolonomy.exists_isG2InstantonForm_and_not`, `SpecialHolonomy.nontrivial_g2LambdaTwo`.

**Sources**: [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Bryant 1987](https://doi.org/10.2307/1971360), *Metrics with Exceptional Holonomy*; [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*; [Fernández & Gray 1982](https://doi.org/10.1007/bf01760975), *Riemannian manifolds with structure group G2*; [Karigiannis 2008](https://doi.org/10.1093/qmath/han020), *Flows of G2-structures, I*


### Higher-Degree $G_2$ Form Decompositions and $L : \Lambda^5_7 \xrightarrow{\sim} \Lambda^4_7$

`PaperLib.Geometry.SpecialHolonomy.G2Decomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpecialHolonomy/G2Decomp.lean) · 94 public theorems · 18 definitions · 1,016 lines

Companion to `PaperLib.Geometry.SpecialHolonomy.G2Algebra`, establishing the pointwise irreducible $G_2$-module splittings in degrees $3, 4$, and $5$ on `EuclideanSpace ℝ (Fin 7)` together with the $G_2$-equivariant bundle isomorphism $L : \Lambda^5_7 \xrightarrow{\sim} \Lambda^4_7$, its explicit inverse, its exact scaling relation on $Spin(7)$-reduction torsion forms, and concrete `[Nontrivial]` separation witnesses.

**Main declarations**

- Degree-$3$ orthogonal splitting $\Lambda^3 = \Lambda^3_1 \oplus \Lambda^3_7 \oplus \Lambda^3_{27}$ (`finrank = 1, 7, 27`, sum `35`):
- `SpecialHolonomy.g2LambdaThree1`, `SpecialHolonomy.g2LambdaThree7`, `SpecialHolonomy.g2LambdaThree27`, and membership characterizations.
- `SpecialHolonomy.g2OneToThree7`: explicit linear equivalence $\Lambda^1 \simeq \Lambda^3_7$ with inverse $\gamma \mapsto -\frac{1}{4}\star(\gamma \wedge \varphi_0)$.
- `SpecialHolonomy.projG2Three1`, `SpecialHolonomy.projG2Three7`, `SpecialHolonomy.projG2Three27`: mutually orthogonal, self-adjoint idempotent projectors summing to the identity.
- `SpecialHolonomy.disjoint_g2LambdaThree1_g2LambdaThree7`, `SpecialHolonomy.isCompl_sup_g2LambdaThree1_g2LambdaThree7_g2LambdaThree27`.
- Hodge-dual decompositions in degrees $4$ and $5$:
- `SpecialHolonomy.g2LambdaFour1`, `SpecialHolonomy.g2LambdaFour7`, `SpecialHolonomy.g2LambdaFour27` (`finrank = 1, 7, 27`), `SpecialHolonomy.g2LambdaFive7`, `SpecialHolonomy.g2LambdaFive14` (`finrank = 7, 14`), with pairwise orthogonality, direct-sum splittings, explicit wedge characterizations, and the Hodge-star equivalence `SpecialHolonomy.g2LambdaThree27EquivFour27`.
- The isomorphism $L : \Lambda^5_7 \xrightarrow{\sim} \Lambda^4_7$:
- `SpecialHolonomy.g2MapL`, `SpecialHolonomy.g2MapLInv`, `SpecialHolonomy.g2MapLEquiv`: $L(\eta) = \star((\star\eta) \wedge \star\varphi_0) \wedge \varphi_0$, with explicit inverse $L^{-1}(\xi) = -\frac{1}{12} \star((\star\xi) \wedge \varphi_0) \wedge \star\varphi_0$.
- `SpecialHolonomy.g2MapL_wedge_stdG2DualForm`: $L(\gamma \wedge \star\varphi_0) = 3(\gamma \wedge \varphi_0)$.
- `SpecialHolonomy.g2MapL_wedge_stdG2Form_of_mem_g2LambdaTwo7`: $L(\beta \wedge \varphi_0) = 2\star(\beta \wedge \star\varphi_0) \wedge \varphi_0$ for $\beta \in \Lambda^2_7$.
- `SpecialHolonomy.g2MapL_torsion_relation` and `SpecialHolonomy.g2MapL_torsion_unscaled_coeff_ne`: exact pointwise torsion scaling identity $L(T^5_7) = 4 c\, T^4_7$ ($c = s^{4/3}$) and sharpness counterexample refuting the unscaled coefficient `4` on $L(7 T^5_7)$.
- Concrete `[Nontrivial]` separation witnesses: `SpecialHolonomy.stdG2Three7Witness`, `SpecialHolonomy.stdG2Three27Witness`, `SpecialHolonomy.nontrivial_g2LambdaDecompSubmodules`, and `Nontrivial` instances for all eight submodules in degrees $3, 4$, and $5$.

**Sources**: [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Bryant 1987](https://doi.org/10.2307/1971360), *Metrics with Exceptional Holonomy*; [Fernández & Gray 1982](https://doi.org/10.1007/bf01760975), *Riemannian manifolds with structure group G2*; [Karigiannis 2008](https://doi.org/10.1093/qmath/han020), *Flows of G2-structures, I*


### The Gibbons–Hawking Ansatz and Reverse Hopf Fibration

`PaperLib.Geometry.SpecialHolonomy.GibbonsHawking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpecialHolonomy/GibbonsHawking.lean) · 135 public theorems · 27 definitions · 1,444 lines

Four-dimensional hyperKähler triple criterion (`IsHyperkahlerTriple` / `IsASDHyperkahlerTriple`), general Gibbons–Hawking ansatz on `ℝ × ℝ³` (`EuclideanSpace ℝ (Fin 4)`), equivalence between closedness of `ω_i` and the monopole equation `dη = π^* (*_{ℝ³} df)` (`curl A = grad f`), induced harmonicity `Δ f = 0`, and reverse Gibbons–Hawking reconstruction of flat `ℝ⁴ \ {0}` over `ℝ³ \ {0}` via the Hopf fibration, reusing `TauCeti.quaternionicHopfOne`.

**Main declarations**

- `SpecialHolonomy.coordOneForm`, `SpecialHolonomy.stdVol4`, `SpecialHolonomy.fourForm_eq_smul_stdVol4`, `SpecialHolonomy.IsHyperkahlerTriple`, `SpecialHolonomy.IsASDHyperkahlerTriple`: coordinate `1`-forms, standard `4`-form `dx₀ ∧ dx₁ ∧ dx₂ ∧ dx₃`, top-form scaling uniqueness, and hyperKähler triple criteria.
- `SpecialHolonomy.finrank_euclideanSpace_eq_four_iff`, `SpecialHolonomy.finrank_euclideanSpace_ne_four_of_one_lt`, `SpecialHolonomy.choose_four_eq_one_iff`, `SpecialHolonomy.one_lt_choose_four_of_one_lt`: four-dimensional top-form degree obstruction.
- `SpecialHolonomy.ghProj`, `SpecialHolonomy.ghLift`, `SpecialHolonomy.ghConnForm`, `SpecialHolonomy.ghConnOneForm`, `SpecialHolonomy.ghMetric`, `SpecialHolonomy.ghForm`, `SpecialHolonomy.ghComplexStruct`: general Gibbons–Hawking ansatz on `ℝ × ℝ³`, ASD triple identity, positive definiteness, and compatible quaternionic almost complex structures.
- `SpecialHolonomy.grad3`, `SpecialHolonomy.curl3`, `SpecialHolonomy.hodgeStarGrad3`, `SpecialHolonomy.laplacian3`: `ℝ³` vector calculus, monopole equivalence `extDeriv_ghForm_eq_zero_iff_monopole`, harmonicity `laplacian3_eq_zero_of_curl3_eq_grad3`, and flat cylinder special case `flatCylinder_gh_properties`.
- `SpecialHolonomy.hopfToQuat`, `SpecialHolonomy.hopfCircleAction`, `SpecialHolonomy.hopfKillingField`, `SpecialHolonomy.hopfMomentMap`, `SpecialHolonomy.hopfConnCLM`, `SpecialHolonomy.hopfConnForm`, `SpecialHolonomy.hopfGamma`, `SpecialHolonomy.hopfPotential`, `SpecialHolonomy.hopfDMu`: Hopf fibration and reverse Gibbons–Hawking reconstruction on `ℝ⁴ \ {0} → ℝ³ \ {0}`, bridged directly to `TauCeti.quaternionicHopfOne`.
- Witnesses: `exists_positive_flatCylinder_witness`, `exists_isASDHyperkahlerTriple_witness`, `exists_isHyperkahlerTriple_witness`, `laplacian3_norm_sq`, `extDeriv_ghForm_linear_ne_zero`, `not_isHyperkahlerTriple_zero`, `not_isHyperkahlerTriple_flatCylinder_asd`, `not_isASDHyperkahlerTriple_hopfGamma`.

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*; [Gibbons & Hawking 1978](https://doi.org/10.1016/0370-2693(78)90478-1), *Gravitational multi-instantons*; [Hitchin, Karlhede, Lindström & Roček 1987](https://doi.org/10.1007/bf01214418), *Hyperkähler metrics and supersymmetry*


### Smooth $G_2$ $3$-Forms, Metric and Orientation Recovery, and Torsion Classes

`PaperLib.Geometry.SpecialHolonomy.ManifoldForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpecialHolonomy/ManifoldForm.lean) · 65 public theorems · 17 definitions · 1,304 lines

Canonical smooth $G_2$ $3$-form and metric-compatibility predicates on smooth $7$-manifolds, metric and orientation recovery from `stdG2Form_metric_recovery`, induced smooth volume form, orientation, and Riemannian metric (`g2InducedVolumeForm`, `g2InducedOrientation`, `g2InducedMetric`), torsion classes (`IsClosedG2`, `IsCoclosedG2`, `IsTorsionFreeG2`), and concrete positive and negative witnesses on `EuclideanSpace ℝ (Fin 7)`.

**Main declarations**

- `SpecialHolonomy.stdG2Form_inner_mul_det_eq`, `SpecialHolonomy.det_pos_of_comp_stdG2Form`, `SpecialHolonomy.det_sq_eq_det_pow_neg_seven_of_comp_stdG2Form`, `SpecialHolonomy.det_eq_one_of_comp_stdG2Form`, `SpecialHolonomy.inner_eq_of_comp_stdG2Form`, `SpecialHolonomy.orientation_map_eq_of_comp_stdG2Form`: Euclidean metric and orientation recovery from `stdG2Form_metric_recovery` for any linear automorphism fixing `stdG2Form`.
- `SpecialHolonomy.IsG2ThreeForm`, `SpecialHolonomy.IsG2MetricCompatible`, `SpecialHolonomy.g2InducedInner`, `SpecialHolonomy.g2InducedOrientationAt`, `SpecialHolonomy.g2InducedVolumeFormAt`, `SpecialHolonomy.isG2ThreeForm_metric_recovery`, `SpecialHolonomy.g2InducedVolumeForm`, `SpecialHolonomy.g2InducedOrientation`, `SpecialHolonomy.g2InducedMetric`, `SpecialHolonomy.isG2MetricCompatible_iff_g2Induced`: $G_2$ $3$-form predicates and canonical metric, orientation, and volume recovery.
- `SpecialHolonomy.IsClosedG2`, `SpecialHolonomy.IsCoclosedG2`, `SpecialHolonomy.IsTorsionFreeG2`: closed, coclosed, and torsion-free $G_2$ torsion classes.
- Positive and negative witnesses: `SpecialHolonomy.constG2Form`, `SpecialHolonomy.stdManifoldOrientation7`, `SpecialHolonomy.isTorsionFreeG2_constG2Form`, `SpecialHolonomy.not_isG2ThreeForm_zero`, `SpecialHolonomy.nonClosedG2Form`, `SpecialHolonomy.not_isTorsionFreeG2_nonClosedG2Form`.

**Sources**: [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bryant 1987](https://doi.org/10.2307/1971360), *Metrics with Exceptional Holonomy*; [Fernández & Gray 1982](https://doi.org/10.1007/bf01760975), *Riemannian manifolds with structure group G2*; [Karigiannis 2008](https://doi.org/10.1093/qmath/han020), *Flows of G2-structures, I*; [Bryant & Salamon 1989](https://doi.org/10.1215/s0012-7094-89-05839-0), *On the construction of some complete metrics with exceptional holonomy*


### Algebraic Reductions of $G_2$, $\mathrm{Spin}(7)$, and $\mathrm{SU}(4)$ to $\mathrm{SU}(3)$

`PaperLib.Geometry.SpecialHolonomy.SU3Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpecialHolonomy/SU3Reduction.lean) · 69 public theorems · 30 definitions · 1,240 lines

Pointwise multilinear algebra for three geometric reductions to $\mathrm{SU}(3)$-structures:

1. Hypersurface induction and the Apostolov–Salamon weighted $G_2 \to \mathrm{SU}(3)$ ansatz on `EuclideanSpace ℝ (Fin 7)`, including weighted Hodge duality and volume scaling for all `H > 0`.
2. The $\mathbb{T}^2$-quotient of $\mathrm{Spin}(7)$ to $\mathrm{SU}(3)$ on `EuclideanSpace ℝ (Fin 8)`, including self-duality under the weighted Hodge star and the volume identity `(1 / 14) • (Φ ∧ Φ) = (s ^ (4 / 3) * H ^ 2) • vol₈` for all `s > 0, H > 0`.
3. The algebraic $\mathrm{SU}(4) \hookrightarrow \mathrm{Spin}(7)$ Calabi calibration identity `(1 / 2) • (ω̂ ∧ ω̂) + Re(Ω̂) = η ∧ φ + s ^ (4 / 3) • (⋆_φ φ)`, orthogonality/compatibility identities on general real seminormed spaces, and the Calabi metric on `EuclideanSpace ℝ (Fin 8)`.
4. Positive non-degeneracy witnesses and negative sharpness witnesses (`s = 0`, `H = 0`, distinct parameters).

**Main declarations**

- `SpecialHolonomy.asStdOrientation7`, `SpecialHolonomy.su3Proj7To6`, `SpecialHolonomy.su3Incl6To7`, `SpecialHolonomy.asXi7`: standard orientation, projection, inclusion, and connection `1`-form on `EuclideanSpace ℝ (Fin 7)`.
- `SpecialHolonomy.asG2Form`, `SpecialHolonomy.asG2DualForm`, `SpecialHolonomy.asG2Scale`, `SpecialHolonomy.asG2Metric`, `SpecialHolonomy.asHodgeStar`: Apostolov–Salamon weighted $G_2 \to \mathrm{SU}(3)$ forms, metric, Hodge star, `asHodgeStar_asG2Form`, `asG2Form_wedge_asG2DualForm`, and hypersurface contractions `curryLeft_asG2Form_zero`, `asG2Form_restrict`, `neg_curryLeft_asG2DualForm_zero`.
- `SpecialHolonomy.torusStdOrientation8`, `SpecialHolonomy.su3Proj8To7`, `SpecialHolonomy.su3Proj8To6`, `SpecialHolonomy.torusEta8`, `SpecialHolonomy.torusXi8`: orientation, projections, and connection `1`-forms on `EuclideanSpace ℝ (Fin 8)`.
- `SpecialHolonomy.spin7TorusForm`, `SpecialHolonomy.spin7TorusScale`, `SpecialHolonomy.spin7TorusMetric`, `SpecialHolonomy.spin7TorusHodgeStar`: $\mathbb{T}^2$-quotient $\mathrm{Spin}(7)$ `4`-form, metric, self-duality (`spin7TorusHodgeStar_self`), and volume identity (`spin7TorusForm_wedge_self`).
- `SpecialHolonomy.calabiSU4Omega`, `SpecialHolonomy.calabiSU4ReOmega`, `SpecialHolonomy.calabiSU4ImOmega`, `SpecialHolonomy.calabiG2Form`, `SpecialHolonomy.calabiG2DualForm`, `SpecialHolonomy.calabiSU4Metric`, `SpecialHolonomy.calabiSU4_calibration_eq_spin7`: Calabi $\mathrm{SU}(4) \hookrightarrow \mathrm{Spin}(7)$ forms, calibration identity, compatibility relations, and metric comparison.

**Sources**: [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Apostolov & Salamon 2004](https://doi.org/10.1007/s00220-003-1014-2), *Kähler Reduction of Metrics with Holonomy G2*; [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*; [Hitchin 2000](https://doi.org/10.4310/jdg/1090341263), *The Geometry of Three-Forms in Six Dimensions*


### Algebraic $\mathrm{SU}(3)$-Structures and Standard Coordinate Exterior Algebra

`PaperLib.Geometry.SpecialHolonomy.SU3Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpecialHolonomy/SU3Structure.lean) · 103 public theorems · 22 definitions · 1,299 lines

Pointwise multilinear algebra of $\mathrm{SU}(3)$-structures on real seminormed spaces, a reusable exterior-algebra and diagonal-scaling engine on `EuclideanSpace ℝ (Fin n)`, and the standard $\mathrm{SU}(3)$-structure on `EuclideanSpace ℝ (Fin 6)` with compatibility, Gram norms, type $(1, 1)$ and primitive $2$-form submodules, dimension counts, and non-vacuity witnesses.

**Main declarations**

- `SpecialHolonomy.IsSU3Compatible`: algebraic compatibility of a triple `(ω, Ωp, Ωm)` (`ω ∧ Ωp = 0`, `ω ∧ Ωm = 0`, `(2 / 3) • ((ω ∧ ω) ∧ ω) = Ωp ∧ Ωm`), with pullback, scaling, and $\mathrm{U}(1)$ phase-rotation invariance.
- `SpecialHolonomy.IsTypeOneOne`, `SpecialHolonomy.IsPrimitiveTwoForm`, `SpecialHolonomy.typeOneOneSubmodule`, `SpecialHolonomy.primitiveTwoSubmodule`, `SpecialHolonomy.primitiveOneOneSubmodule`: type $(1, 1)$ and primitive $2$-forms $[\Lambda^{1,1}_0]$.
- `SpecialHolonomy.su3E`, `SpecialHolonomy.su3Vec`, `SpecialHolonomy.su3Form`, `SpecialHolonomy.diagCLM`, `SpecialHolonomy.diagCLE`, `SpecialHolonomy.scaledHodgeStar`: coordinate basis $k$-forms, Euclidean Hodge star evaluation, and diagonal metric-scaling operators on `EuclideanSpace ℝ (Fin n)`.
- `SpecialHolonomy.su3StdOrientation`, `SpecialHolonomy.stdSU3Omega`, `SpecialHolonomy.stdSU3PsiPlus`, `SpecialHolonomy.stdSU3PsiMinus`, `SpecialHolonomy.stdSU3ComplexJ`: the standard $\mathrm{SU}(3)$-structure on `EuclideanSpace ℝ (Fin 6)`, with compatibility, Gram norms (`3`, `4`, `4`), orthogonality, and submodule dimensions (`9`, `14`, `8`).
- `SpecialHolonomy.stdPrimitiveOneOneWitness`, `SpecialHolonomy.stdNonTypeOneOneWitness`: positive and negative witnesses on `EuclideanSpace ℝ (Fin 6)`.

**Sources**: [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Hitchin 2000](https://doi.org/10.4310/jdg/1090341263), *The Geometry of Three-Forms in Six Dimensions*; [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*


### Linear Algebra of Standard `Spin(7)`-Structures on `ℝ⁸`

`PaperLib.Geometry.SpecialHolonomy.Spin7Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpecialHolonomy/Spin7Algebra.lean) · 86 public theorems · 34 definitions · 1,494 lines

Pointwise algebraic identities of the standard Cayley `4`-form `Φ₀` on `EuclideanSpace ℝ (Fin 8)` from the standard `G₂` `3`-form `φ₀` on `EuclideanSpace ℝ (Fin 7)`, the weighted `S¹`-reduction ansatz for `s > 0` (all seven weighted Hodge star pullback identities), the degree-`2` decomposition `Λ² = Λ²₇ ⊕ Λ²₂₁`, the wedge isomorphism `Λ² ≃ Λ⁶`, and non-vacuity witnesses.

**Main declarations**

- `spin7Orientation`, `spin7Vol`, `spin7HodgeStar`, `spin7BaseOrientation`, `spin7BaseVol`, `spin7BaseHodgeStar`: canonical orientations, volume forms, and Hodge stars on `ℝ⁸` and `ℝ⁷`.
- `spin7Proj`, `spin7Covec`, `spin7Eta`, `cayleyG2Form`, `stdCayleyForm`: projection `ℝ⁸ → ℝ⁷`, basis covectors, `dx₀`, `φ₀`, and `Φ₀ = dx₀ ∧ π* φ₀ + π* (⋆₇ φ₀)`.
- `spin7ScalingEquiv`, `cayleyFormWeighted`, `spin7WeightedStar`: diagonal rescaling by `s > 0`, weighted Cayley `4`-form `Φ_s`, and weighted Hodge star `⋆_s`.
- `spin7WeightedStar_pullback_wedge_g2Form_two7`, `spin7WeightedStar_pullback_wedge_g2Form_two14`, `spin7WeightedStar_pullback_one`, `spin7WeightedStar_eta`, `spin7WeightedStar_eta_wedge_two7`, `spin7WeightedStar_eta_wedge_two14`, `spin7WeightedStar_eta_wedge_one`: the seven weighted Hodge star pullback identities.
- `spin7WedgeStarTwo`, `spin7LambdaTwo7`, `spin7LambdaTwo21`, `projSpin7Two7`, `projSpin7Two21`, `spin7WedgeTwoEquiv`: operator `β ↦ ⋆(β ∧ Φ₀)`, splitting `Λ² = Λ²₇ ⊕ Λ²₂₁`, projectors, and wedge isomorphism `Λ² ≃ Λ⁶`.

**Sources**: [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Bryant 1987](https://doi.org/10.2307/1971360), *Metrics with Exceptional Holonomy*; [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*; [Fernández 1986](https://doi.org/10.1007/bf01769211), *A classification of Riemannian manifolds with structure group Spin(7)*


### Smooth $\mathrm{Spin}(7)$ $4$-Forms and Boundary Extension to $G_2$ $3$-Forms

`PaperLib.Geometry.SpecialHolonomy.Spin7ManifoldForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpecialHolonomy/Spin7ManifoldForm.lean) · 29 public theorems · 11 definitions · 767 lines

Canonical smooth $\mathrm{Spin}(7)$ $4$-form predicates (`IsSpin7FourForm`, `IsSpin7MetricCompatible`, `IsTorsionFreeSpin7`), self-duality (`⋆Ψ = Ψ`), boundary unit-normal contraction (`boundaryNormalContract`), boundary extension compatibility (`ExtendsG2Form`) relating $\mathrm{Spin}(7)$ $4$-forms on $8$-manifolds with boundary to coclosed $G_2$ $3$-forms on $7$-manifolds, and concrete positive and negative witnesses on `EuclideanSpace ℝ (Fin 8)` and `EuclideanHalfSpace 8`.

**Main declarations**

- `SpecialHolonomy.IsSpin7FourForm`, `SpecialHolonomy.IsSpin7MetricCompatible`, `SpecialHolonomy.IsSpin7MetricCompatible.hodgeStar_eq_self`, `SpecialHolonomy.IsTorsionFreeSpin7`: pointwise $\mathrm{Spin}(7)$ $4$-form, oriented metric compatibility, self-duality, and torsion-free predicates on smooth $8$-manifolds.
- `SpecialHolonomy.boundaryNormalContract`, `SpecialHolonomy.ExtendsG2Form`, `SpecialHolonomy.ExtendsG2Form.isCoclosedG2_of_isTorsionFreeSpin7`, `SpecialHolonomy.not_extendsG2Form_zero`: boundary normal contraction, boundary extension compatibility with a $G_2$ $3$-form, induced coclosedness under torsion-free $\mathrm{Spin}(7)$ extension, and zero-form impossibility on manifolds with nonempty boundary.
- Positive and negative witnesses: `SpecialHolonomy.constCayleyForm`, `SpecialHolonomy.stdManifoldOrientation8`, `SpecialHolonomy.isTorsionFreeSpin7_constCayleyForm`, `SpecialHolonomy.not_isSpin7FourForm_zero`, `SpecialHolonomy.halfSpaceEuclideanMetric`, `SpecialHolonomy.halfSpaceBoundaryDiffeomorph`, `SpecialHolonomy.halfSpaceCayleyForm`, `SpecialHolonomy.halfSpaceCayleyForm_extendsG2Form`, `SpecialHolonomy.not_halfSpaceCayleyForm_extendsG2Form_zero`.

**Sources**: [Joyce 2000](https://doi.org/10.1093/oso/9780198506010.001.0001), *Compact Manifolds with Special Holonomy*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bryant 1987](https://doi.org/10.2307/1971360), *Metrics with Exceptional Holonomy*; [Fernández 1986](https://doi.org/10.1007/bf01769211), *A classification of Riemannian manifolds with structure group Spin(7)*; [Bryant & Salamon 1989](https://doi.org/10.1215/s0012-7094-89-05839-0), *On the construction of some complete metrics with exceptional holonomy*


