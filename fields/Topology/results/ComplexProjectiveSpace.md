# Complex Projective Space

Area `PaperLib.Topology.ComplexProjectiveSpace` of DeepMind's PaperLib: 8 modules, 367 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FubiniStudy/Basic` | 65 | Hermitian Overlap, Projective Orthogonality, and Fubini–Study / Chordal Distances |
| `FubiniStudy/HilbertProjectivization` | 39 | Fubini–Study Metric Space on Complex Hilbert Projectivizations |
| `FubiniStudy/Metric` | 29 | Fubini–Study and Chordal Metric Spaces, Unitary Isometries, and Operator Norm |
| `HopfMap` | 57 | Classical Hopf Map `S³ → S²`, Homeomorphism `CP¹ ≃ₜ S²`, and Stereographic Charts |
| `Projectivization` | 84 | Projectivization, Rank-One Grassmannian, and Tautological Bundles on $\mathbb{CP}^n$ |
| `Subspace/Basic` | 45 | Isometric Projective Embeddings and Coordinate Hyperplanes of `CPⁿ` |
| `Subspace/Conjugation` | 25 | Complex Conjugation, Real Locus `RPⁿ`, and Unitary Symmetries of `CPⁿ` |
| `Subspace/PuncturedRetraction` | 23 | Strong Deformation Retraction of Punctured `CPⁿ⁺¹` onto `CPⁿ` |

### Hermitian Overlap, Projective Orthogonality, and Fubini–Study / Chordal Distances

`PaperLib.Topology.ComplexProjectiveSpace.FubiniStudy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplexProjectiveSpace/FubiniStudy/Basic.lean) · 65 public theorems · 4 definitions · 745 lines

This module constructs the Hermitian overlap modulus, projective orthogonality, chordal distance, and intrinsic Fubini–Study distance on `TauCeti.ComplexProjectiveSpace n` directly from the standard Hermitian inner product on the unit sphere of `EuclideanSpace ℂ (Fin (n + 1))`:

1. **Hermitian overlap (`innerNorm`) and projective orthogonality (`IsOrthogonal`)**: descending `(v, w) ↦ ‖⟪v, w⟫_ℂ‖` defines a symmetric, jointly continuous, `U(n + 1)`-invariant overlap in `[0, 1]` satisfying `innerNorm p q = 1 ↔ p = q` and `innerNorm_affineParam`; vanishing defines `IsOrthogonal p q`, admitting partners iff `0 < n`.
2. **Minimum Hopf-fibre distance and three-vector Hermitian inequality**: `dist v (u • w)` over `u : sphere (0 : ℂ) 1` has exact minimum `√(2 * (1 - innerNorm (mk n v) (mk n w)))`, dominating `chordalDist`, and orthogonal decomposition gives `norm_inner_mul_sub_sqrt_le_norm_inner`.
3. **Chordal (`chordalDist`) and Fubini–Study (`fubiniStudyDist`) metrics and Jordan bounds**: metric laws, diameter characterizations via `IsOrthogonal`, `cos`/`sin` identities, and sharp bounds `2 / π * fubiniStudyDist p q ≤ chordalDist p q ≤ fubiniStudyDist p q`.

**Main declarations**

- `TauCeti.ComplexProjectiveSpace.innerNorm`, `innerNorm_mk`, `innerNorm_eq_one_iff`, `innerNorm_affineParam`: Hermitian overlap modulus `κ(p, q)` and affine chart formula.
- `TauCeti.ComplexProjectiveSpace.IsOrthogonal`, `isOrthogonal_mk_iff`, `exists_isOrthogonal_iff`, `instNontrivialSucc`: projective orthogonality and nontriviality of `ComplexProjectiveSpace (n + 1)`.
- `TauCeti.ComplexProjectiveSpace.sqrt_two_mul_one_sub_innerNorm_le_dist_smul`, `exists_dist_smul_eq_sqrt_two_mul_one_sub_innerNorm`, `chordalDist_mk_le_dist`, `norm_inner_mul_sub_sqrt_le_norm_inner`, `innerNorm_mul_sub_chordalDist_mul_le_innerNorm`: minimum orbit distance and three-vector Hermitian addition inequality.
- `TauCeti.ComplexProjectiveSpace.chordalDist`, `fubiniStudyDist`, `chordalDist_triangle`, `fubiniStudyDist_triangle`, `chordalDist_le_fubiniStudyDist`, `two_div_pi_mul_fubiniStudyDist_le_chordalDist`, `chordalDist_eq_fubiniStudyDist_iff`, `two_div_pi_mul_fubiniStudyDist_eq_chordalDist_iff`: chordal and Fubini–Study metrics and sharp bi-Lipschitz bounds.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Kimura 1986](https://doi.org/10.1090/s0002-9947-1986-0837803-2), *Real Hypersurfaces and Complex Submanifolds in Complex Projective Space*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*


### Fubini–Study Metric Space on Complex Hilbert Projectivizations

`PaperLib.Topology.ComplexProjectiveSpace.FubiniStudy.HilbertProjectivization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplexProjectiveSpace/FubiniStudy/HilbertProjectivization.lean) · 39 public theorems · 4 definitions · 654 lines

This module develops the metric and topological theory of the Fubini–Study geodesic distance `Projectivization.fubiniStudyDist` and chordal distance `Projectivization.fubiniStudyChordalDist` on the projectivization `ℙ ℂ E` of an arbitrary complex inner product space `E`, and bridges it isometrically to `TauCeti.ComplexProjectiveSpace.WithFubiniStudy n` under standard Lean axioms:

1. **Homogeneous Gram ratios and orthonormal coordinates**: unnormalized inner-product ratio formulas and finite orthonormal-basis coordinate expansions (`fubiniStudyDist_mk_orthonormalBasis`).
2. **Unitary and linear-isometry invariance**: invariance under `E →ₗᵢ[ℂ] F` and `E ≃ₗᵢ[ℂ] F`.
3. **Triangle inequalities and Jordan bounds**: three-line Hermitian inequality `fubiniStudyCos_mul_sub_fubiniStudyChordalDist_mul_le`, `fubiniStudyDist_triangle`, `fubiniStudyChordalDist_triangle`, and sharp bi-Lipschitz comparison bounds.
4. **Quotient-topology compatibility and metric carriers**: joint continuity, phase-aligned unit lifts (`exists_norm_eq_one_norm_smul_unitRep_sub_sq`), `WithFubiniStudy E`, `withFubiniStudyHomeomorph E`, `isOpen_iff_fubiniStudyDist`, and `fubiniStudyMetricSpace E`.
5. **Isometric bridge and benchmarks**: `fubiniStudyDist_projectivizationEuclideanHomeomorph`, `withFubiniStudyProjectivizationIsometryEquiv`, and `ℙ ℂ (EuclideanSpace ℂ (Fin 2))` witnesses.

**Main declarations**

- `Projectivization.fubiniStudyDist_mk_eq_arccos_sqrt_div`, `Projectivization.fubiniStudyDist_mk_orthonormalBasis`.
- `Projectivization.fubiniStudyCos_map_linearIsometryEquiv`, `Projectivization.fubiniStudyChordalDist_map_linearIsometryEquiv`, `Projectivization.fubiniStudyDist_map_linearIsometryEquiv`.
- `Projectivization.fubiniStudyCos_mul_sub_fubiniStudyChordalDist_mul_le`, `Projectivization.fubiniStudyDist_triangle`, `Projectivization.fubiniStudyChordalDist_triangle`, `Projectivization.fubiniStudyChordalDist_le_fubiniStudyDist`, `Projectivization.two_div_pi_mul_fubiniStudyDist_le_fubiniStudyChordalDist`.
- `Projectivization.continuous_fubiniStudyCos`, `Projectivization.continuous_fubiniStudyDist`, `Projectivization.continuous_fubiniStudyChordalDist`, `Projectivization.WithFubiniStudy`, `Projectivization.withFubiniStudyHomeomorph`, `Projectivization.isOpen_iff_fubiniStudyDist`, `Projectivization.fubiniStudyMetricSpace`, `Projectivization.topologicalSpace_fubiniStudyMetricSpace_eq`.
- `TauCeti.ComplexProjectiveSpace.fubiniStudyDist_projectivizationEuclideanHomeomorph`, `TauCeti.ComplexProjectiveSpace.withFubiniStudyProjectivizationIsometryEquiv`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; Rudin 1991, *Functional Analysis*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Fubini–Study and Chordal Metric Spaces, Unitary Isometries, and Operator Norm

`PaperLib.Topology.ComplexProjectiveSpace.FubiniStudy.Metric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplexProjectiveSpace/FubiniStudy/Metric.lean) · 29 public theorems · 5 definitions · 479 lines

This module equips `TauCeti.ComplexProjectiveSpace n` with its compact Fubini–Study and chordal metric-space carriers, proves compatibility with the sphere-quotient topology and isometric action of `U(n + 1)`, and establishes the trace, Frobenius, and operator-norm interpretations of the chordal metric via rank-one orthogonal projections `lineProjection`:

1. **Metric carrier (`WithFubiniStudy`), topology, and unitary isometries**: compact `MetricSpace` homeomorphic to `ComplexProjectiveSpace n` (`withFubiniStudyHomeomorph`), open-set equivalences (`isOpen_iff_fubiniStudyDist`, `isOpen_iff_chordalDist`), and `U(n + 1)` isometries (`unitaryToFubiniStudyIsometryEquiv`).
2. **Operator-norm and trace interpretation (`WithChordal`, `norm_lineProjection_sub`)**: rank-one projection trace formulas `tr(P_p P_q) = κ(p, q)²` and `tr((P_p - P_q)²) = 2 d_ch(p, q)²`, Frobenius identity `frobenius_lineProjection_sub_sq`, operator-norm identity `‖lineProjection p - lineProjection q‖ = chordalDist p q`, and the isometric embedding `isometry_lineProjection_withChordal` of the compact chordal metric carrier `WithChordal n` into `EuclideanSpace ℂ (Fin (n + 1)) →L[ℂ] EuclideanSpace ℂ (Fin (n + 1))`.

**Main declarations**

- `TauCeti.ComplexProjectiveSpace.WithFubiniStudy`, `withFubiniStudyHomeomorph`, `isOpen_iff_fubiniStudyDist`, `isOpen_iff_chordalDist`, `unitaryToFubiniStudyIsometryEquiv`: compact metric carrier, topological compatibility, and isometric `U(n + 1)` action.
- `TauCeti.ComplexProjectiveSpace.trace_lineProjection_mul`, `trace_lineProjection_sub_sq`, `frobenius_lineProjection_sub_sq`, `norm_lineProjection_sub`, `dist_lineProjection`, `WithChordal`, `withChordalHomeomorph`, `isometry_lineProjection_withChordal`: trace, Frobenius, and operator-norm identities for `lineProjection` and isometric chordal embedding.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*


### Classical Hopf Map `S³ → S²`, Homeomorphism `CP¹ ≃ₜ S²`, and Stereographic Charts

`PaperLib.Topology.ComplexProjectiveSpace.HopfMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplexProjectiveSpace/HopfMap.lean) · 57 public theorems · 6 definitions · 728 lines

This module constructs the classical Hopf map `S³ → S² ⊆ ℝ³`, descends it to the canonical homeomorphism `cpOneHomeomorphSphere : ComplexProjectiveSpace 1 ≃ₜ S²`, and establishes exact compatibility with `TauCeti.ComplexProjectiveSpace.affineChart` and Mathlib's `stereographic` projection centred at `northPole3 = (0, 0, 1)` and `southPole3 = (0, 0, -1)`.

**Main declarations**

- `HopfMap.hopfVec`, `hopfVec_def`, `hopfVec_apply_zero`, `hopfVec_apply_one`, `hopfVec_apply_two`, `hopfVec_smul`, `norm_hopfVec_sq`, `norm_hopfVec`.
- `HopfMap.hopfSphereMap`, `hopfSphereMap_smul`, `continuous_hopfSphereMap`, `surjective_hopfSphereMap`, `TauCeti.ComplexProjectiveSpace.hopfSphereMap_eq_iff`.
- `HopfMap.northPole3`, `HopfMap.southPole3`, `TauCeti.ComplexProjectiveSpace.cpOneToSphere`, `bijective_cpOneToSphere`, `continuous_cpOneToSphere`, `cpOneHomeomorphSphere`, `cpOneHomeomorphSphere_mk`, `cpOneHomeomorphSphere_basePoint`, `cpOneHomeomorphSphere_mk_single_one`, `cpOneHomeomorphSphere_eq_northPole_iff`, `cpOneHomeomorphSphere_eq_southPole_iff`.
- `TauCeti.ComplexProjectiveSpace.mem_affineOpen_zero_iff_ne_northPole`, `mem_affineOpen_one_iff_ne_southPole`, `hopfVec_stereo_north_complex`, `hopfVec_div_one_sub_two_re`, `hopfVec_div_one_sub_two_im`, `hopfVec_stereo_south_complex`, `stereographic_northPole3_hopfSphereMap_apply_zero`, `stereographic_northPole3_hopfSphereMap_apply_one`, `stereographic_southPole3_hopfSphereMap_apply_zero`, `stereographic_southPole3_hopfSphereMap_apply_one`.
- `TauCeti.ComplexProjectiveSpace.nontrivial_cpOne`, `basePoint_hopf_witness`, `single_one_hopf_witness`, `equatorial_hopfSphereMap_witness`.

**Sources**: [Hopf 1931](https://doi.org/10.1007/bf01457962), *Über die Abbildungen der dreidimensionalen Sphäre auf die Kugelfläche*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*


### Projectivization, Rank-One Grassmannian, and Tautological Bundles on $\mathbb{CP}^n$

`PaperLib.Topology.ComplexProjectiveSpace.Projectivization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplexProjectiveSpace/Projectivization.lean) · 84 public theorems · 15 definitions · 1,132 lines

Building on the unit-sphere circle-quotient model `TauCeti.ComplexProjectiveSpace n` of complex projective $n$-space $\mathbb{CP}^n = S^{2n+1} / S^1$, its homogeneous-coordinate atlas, its transitive $U(n + 1)$-action, and the exact homotopy sequence of the Hopf fibration, this module establishes the radial quotient projection from $\mathbb{C}^{n+1} \setminus \{0\}$, the equivariant and chart-preserving homeomorphisms with algebraic projectivizations and the rank-one Grassmannian, the calculus of rank-one Hermitian orthogonal projections, and the geometry and topological non-triviality of the tautological line bundle $\gamma_n^1$.

**Main declarations**

- `TauCeti.ComplexProjectiveSpace.ofNeZero` and `TauCeti.ComplexProjectiveSpace.ofNeZeroSubtype`: radial quotient projection $\varpi_n : \mathbb{C}^{n+1} \setminus \{0\} \to \mathbb{CP}^n$, a $\mathbb{C}^\times$-invariant open quotient map computing homogeneous coordinate ratios directly (`TauCeti.ComplexProjectiveSpace.isOpenQuotientMap_ofNeZeroSubtype`, `TauCeti.ComplexProjectiveSpace.ratio_ofNeZero`).
- `TauCeti.ComplexProjectiveSpace.projectivizationEuclideanHomeomorph`, `TauCeti.ComplexProjectiveSpace.projectivizationPiHomeomorph`, and `TauCeti.ComplexProjectiveSpace.grassmannianHomeomorph`: explicit homeomorphisms $\mathbb{CP}^n \simeq_t \mathbb{P}_{\mathbb{C}}(\mathbb{C}^{n+1}) \simeq_t \mathbb{P}_{\mathbb{C}}(\mathbb{C}^{\{0,\dots,n\}}) \simeq_t \mathrm{Gr}_1(\mathbb{C}^{n+1})$ equivariant under $U(n + 1)$ and compatible with standard affine opens and coordinate charts.
- `TauCeti.ComplexProjectiveSpace.lineSubmodule` and `TauCeti.ComplexProjectiveSpace.lineProjection`: injective $U(n + 1)$-covariant assignment of one-dimensional Euclidean subspaces $L_p \subseteq \mathbb{C}^{n+1}$ and continuous norm-one self-adjoint idempotent rank-one projections $P_p : \mathbb{C}^{n+1} \toL[\mathbb{C}] \mathbb{C}^{n+1}$.
- `TauCeti.ComplexProjectiveSpace.TautologicalLine`, `TauCeti.ComplexProjectiveSpace.TautologicalOrthogonal`, and `TauCeti.ComplexProjectiveSpace.tautologicalProdOrthogonalHomeomorph`: tautological line bundle $\gamma_n^1$ (model fibre $\mathbb{C}$), orthogonal complement bundle $\gamma_n^{1,\perp}$ (model fibre $\mathbb{C}^n$), and Whitney direct-sum splitting $\gamma_n^1 \oplus \gamma_n^{1,\perp} \simeq_t \mathbb{CP}^n \times \mathbb{C}^{n+1}$.
- `TauCeti.ComplexProjectiveSpace.unitTautologicalHomeomorph` and `TauCeti.ComplexProjectiveSpace.puncturedTautologicalHomeomorph`: homeomorphisms identifying the unit-sphere subbundle $S(\gamma_n^1)$ with $S^{2n+1}$ over $\mathbb{CP}^n$ and the punctured bundle $\gamma_n^1 \setminus 0$ with $\mathbb{C}^{n+1} \setminus \{0\}$.
- `TauCeti.ComplexProjectiveSpace.exists_continuous_section_mk_iff` and `TauCeti.ComplexProjectiveSpace.exists_continuous_nowhereZero_section_tautologicalLine_iff`: global continuous sections of $S^{2n+1} \to \mathbb{CP}^n$ (or nowhere-vanishing sections of $\gamma_n^1$) exist if and only if $n = 0$.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Isometric Projective Embeddings and Coordinate Hyperplanes of `CPⁿ`

`PaperLib.Topology.ComplexProjectiveSpace.Subspace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplexProjectiveSpace/Subspace/Basic.lean) · 45 public theorems · 7 definitions · 397 lines

Linear isometric embeddings between complex projective spaces, standard coordinate zero-extension inclusions `CPᵐ ↪ CPⁿ` for `m ≤ n`, coordinate hyperplanes `H_k = (affineOpen k)ᶜ`, the canonical homeomorphism `CPⁿ ≃ₜ H_{n+1}`, and the affine complement chart `H_kᶜ ≃ₜ (Fin n → ℂ)`.

**Main declarations**

- `TauCeti.ComplexProjectiveSpace.mapLinearIsometry`, `TauCeti.ComplexProjectiveSpace.castLELinearIsometry`, `TauCeti.ComplexProjectiveSpace.castLEEmb`, `TauCeti.ComplexProjectiveSpace.castSuccEmb`: closed projective embeddings `CPᵐ ↪ CPⁿ` induced by `ℂ`-linear isometries `ℂᵐ⁺¹ →ₗᵢ[ℂ] ℂⁿ⁺¹` and standard coordinate zero-extensions (`m ≤ n`).
- `TauCeti.ComplexProjectiveSpace.hyperplane`, `TauCeti.ComplexProjectiveSpace.castSuccHomeomorphHyperplane`, `TauCeti.ComplexProjectiveSpace.complHyperplaneHomeomorph`: the `k`-th coordinate hyperplane `H_k = (affineOpen k)ᶜ`, `CPⁿ ≃ₜ H_{n+1}`, and `H_kᶜ ≃ₜ (Fin n → ℂ)`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*


### Complex Conjugation, Real Locus `RPⁿ`, and Unitary Symmetries of `CPⁿ`

`PaperLib.Topology.ComplexProjectiveSpace.Subspace.Conjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplexProjectiveSpace/Subspace/Conjugation.lean) · 25 public theorems · 4 definitions · 452 lines

The anti-holomorphic complex conjugation involution on `CPⁿ`, the closed topological embedding of real projective space `RPⁿ` onto its fixed-point locus (`Fix(τ_n) = univ ↔ n = 0`), transitivity of the continuous special unitary group action `SU(n + 1)` on `CPⁿ`, and the scalar characterization of the ineffectivity kernel of `U(n + 1)` acting on `CPⁿ`.

**Main declarations**

- `TauCeti.ComplexProjectiveSpace.conjHomeomorph`, `TauCeti.ComplexProjectiveSpace.ofRealProjectiveSpace`, `TauCeti.ComplexProjectiveSpace.realProjectiveHomeomorphFixedPoints`, `TauCeti.ComplexProjectiveSpace.fixedPoints_conjHomeomorph_eq_univ_iff`: involutive complex conjugation homeomorphism on `CPⁿ`, closed embedding of `RPⁿ` onto its fixed-point locus, and `Fix(τ_n) = univ ↔ n = 0`.
- `TauCeti.ComplexProjectiveSpace.instMulActionSpecialUnitaryGroup`, `TauCeti.ComplexProjectiveSpace.instContinuousSMulSpecialUnitaryGroup`, `TauCeti.ComplexProjectiveSpace.instIsPretransitiveSpecialUnitaryGroup`, `TauCeti.ComplexProjectiveSpace.forall_smul_eq_self_iff_exists_smul_one`, `TauCeti.ComplexProjectiveSpace.mem_ker_toPermHom_unitaryGroup_iff`: continuous transitive `SU(n + 1)`-action on `CPⁿ` and scalar characterization of the `U(n + 1)` action kernel.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Strong Deformation Retraction of Punctured `CPⁿ⁺¹` onto `CPⁿ`

`PaperLib.Topology.ComplexProjectiveSpace.Subspace.PuncturedRetraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplexProjectiveSpace/Subspace/PuncturedRetraction.lean) · 23 public theorems · 12 definitions · 458 lines

The coordinate point at infinity `p_∞ = [0 : … : 0 : 1]` in `CPⁿ⁺¹`, the explicit linear interpolation homotopy `(w_0, …, w_n, (1 - t) w_{n+1})` descending to a strong deformation retraction of `CPⁿ⁺¹ \ {p_∞}` onto the coordinate hyperplane `CPⁿ`, and the resulting homotopy equivalences `CPⁿ⁺¹ \ {p_∞} ≃ₕ CPⁿ` and `CPⁿ⁺¹ \ {p} ≃ₕ CPⁿ` for any `p ∈ CPⁿ⁺¹`.

**Main declarations**

- `TauCeti.ComplexProjectiveSpace.infinityPoint`: the coordinate point `[0 : … : 0 : 1]` in `CPⁿ⁺¹`.
- `TauCeti.ComplexProjectiveSpace.puncturedInterp`: linear interpolation homotopy `(w_0, …, w_n, (1 - t) w_{n+1})` on `ℂⁿ⁺²`.
- `TauCeti.ComplexProjectiveSpace.puncturedCastSuccMap`: continuous inclusion `CPⁿ → CPⁿ⁺¹ \ {p_∞}`.
- `TauCeti.ComplexProjectiveSpace.puncturedRetraction`: continuous retraction `CPⁿ⁺¹ \ {p_∞} → CPⁿ`.
- `TauCeti.ComplexProjectiveSpace.puncturedDeformationHomotopy`: strong deformation retraction homotopy from `id` to `puncturedCastSuccMap n ∘ puncturedRetraction n`.
- `TauCeti.ComplexProjectiveSpace.puncturedHomotopyEquiv`: canonical homotopy equivalence `CPⁿ⁺¹ \ {p_∞} ≃ₕ CPⁿ`.
- `TauCeti.ComplexProjectiveSpace.nonempty_homeomorph_compl_singleton_infinityPoint`, `TauCeti.ComplexProjectiveSpace.nonempty_homotopyEquiv_compl_singleton`: homeomorphism `CPⁿ⁺¹ \ {p} ≃ₜ CPⁿ⁺¹ \ {p_∞}` and homotopy equivalence `CPⁿ⁺¹ \ {p} ≃ₕ CPⁿ` for any `p`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


