# Quaternionic Projective Space

Area `PaperLib.Topology.QuaternionicProjectiveSpace` of DeepMind's PaperLib: 7 modules, 250 public theorems, 55 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CWComplex` | 27 | The CW Structure on Quaternionic Projective Space |
| `Projectivization` | 50 | Right-Line Projectivization, Flag Embeddings, and Hopf Essentiality on $\mathbb{HP}^n$ |
| `ProjectorMetric/Projector` | 45 | Quaternionic Hermitian Inner Product and Rank-One Projectors |
| `TautologicalBundle/Basic` | 41 | Tautological Quaternionic Line Bundle: Core Definitions and Actions |
| `TautologicalBundle/ThomSpace` | 21 | Atiyah–James Thom Space Homeomorphism for the Tautological Bundle |
| `TautologicalBundle/Trivialization` | 33 | Local Trivializations, Sphere Subbundle, and Origin Blow-Up of the Tautological Bundle |
| `TwistorFibration/Basic` | 33 | Penrose–Calabi Twistor Coordinates, Projection, Involution, and Fibers |

### The CW Structure on Quaternionic Projective Space

`PaperLib.Topology.QuaternionicProjectiveSpace.CWComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/QuaternionicProjectiveSpace/CWComplex.lean) · 27 public theorems · 11 definitions · 595 lines

Flags: 2 formalization caveats

Quaternionic projective space `HPⁿ` (`TauCeti.QuaternionicProjectiveSpace`), defined as the quotient of the unit sphere `S⁴ⁿ⁺³ ⊆ ℍⁿ⁺¹` (`PiLp 2 (fun _ : Fin (n + 1) ↦ ℍ)`) by the right multiplication action of the unit quaternions `S³ ⊆ ℍ`, carries a classical finite CW structure with exactly one cell in each dimension `0, 4, 8, …, 4n` and no cells in other dimensions (`TauCeti.QuaternionicProjectiveSpace.cwComplex`).

**Main declarations**

- `TauCeti.quaternionPiLpRealCoords`: continuous `ℝ`-linear equivalence `(PiLp 2 fun _ : Fin i ↦ ℍ) ≃L[ℝ] (Fin m → ℝ)` for `4 * i = m`, with `_def`, `quaternionPiLpRealCoords_apply`, and `quaternionPiLpRealCoords_symm_apply`.
- `TauCeti.QuaternionicProjectiveSpace.hemispherePoint`: hemisphere lift from `ℍᵏ` to `ℍⁿ⁺¹`, with `hemispherePoint_def`, `hemispherePoint_apply_of_lt`, `hemispherePoint_apply_of_eq`, `hemispherePoint_apply_of_gt`, `continuous_hemispherePoint`, and `norm_hemispherePoint`.
- `TauCeti.QuaternionicProjectiveSpace.openCell`: the open `4i`-cell `HPⁱ \ HPⁱ⁻¹`, with `openCell_def`, `mk_mem_openCell_iff`, `disjoint_openCell`, `exists_lt_mk_mem_openCell`, `iUnion_openCell`, `openCell_zero`, and `nonempty_openCell`.
- `TauCeti.QuaternionicProjectiveSpace.cellMap`: the characteristic partial equivalence of the `4i`-cell, with `cellMap_source`, `cellMap_target`, `cellMap_apply`, `cellMap_symm_mk`, `image_cellMap_ball`, `continuousOn_cellMap`, `continuousOn_cellMap_symm`, and `exists_lt_cellMap_mem_openCell`.
- `TauCeti.QuaternionicProjectiveSpace.cwComplex`: the classical CW structure on `(Set.univ : Set (QuaternionicProjectiveSpace n))`, together with `map_cwComplex`, `finite_cwComplex`, `nat_card_cell_cwComplex`, and `finiteCWType`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Right-Line Projectivization, Flag Embeddings, and Hopf Essentiality on $\mathbb{HP}^n$

`PaperLib.Topology.QuaternionicProjectiveSpace.Projectivization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/QuaternionicProjectiveSpace/Projectivization.lean) · 50 public theorems · 7 definitions · 894 lines

This module bridges the unit-sphere quotient model of quaternionic projective space `TauCeti.QuaternionicProjectiveSpace n` ($S^{4n+3} / S^3$) with the division-ring projectivizations of both the Euclidean coordinate space `PiLp 2 (fun _ : Fin (n + 1) ↦ ℍ)` and the product coordinate space `Fin (n + 1) → ℍ` over the opposite division ring `ℍᵐᵒᵖ`, deduces compactness, Hausdorff separation, second-countability, Urysohn metrizability, and the sharp cardinality dichotomy between $n = 0$ and $n \ge 1$, develops the nested coordinate flag embeddings $\mathbb{HP}^m \hookrightarrow \mathbb{HP}^n$ ($m \le n$) and the affine-complement hyperplane decomposition $\mathbb{HP}^{n+1} = \iota_n(\mathbb{HP}^n) \sqcup U_{n+1}$, and establishes the section obstruction and essentiality yet homological invisibility of the quaternionic Hopf projections $p_n : S^{4n+3} \to \mathbb{HP}^n$.

**Main declarations**

- `TauCeti.QuaternionicProjectiveSpace.mk_normalize_op_smul` and `TauCeti.QuaternionicProjectiveSpace.continuous_mk_normalize`: right-$\mathbb{H}^\times$-invariance and continuity of radial projection to the unit sphere followed by `mk n` on punctured $\ell^2(\{0,\dots,n\}, \mathbb{H})$.
- `TauCeti.QuaternionicProjectiveSpace.homeomorphProjectivizationPiLp`, `TauCeti.QuaternionicProjectiveSpace.projectivizationPiLpHomeomorphPi`, and `TauCeti.QuaternionicProjectiveSpace.homeomorphProjectivizationPi`: explicit homeomorphisms identifying $\mathbb{HP}^n$ with $\mathbb{P}_{\mathbb{H}^{\mathrm{op}}}(\ell^2(\{0,\dots,n\}, \mathbb{H}))$ and $\mathbb{P}_{\mathbb{H}^{\mathrm{op}}}(\mathbb{H}^{n+1})$.
- `TauCeti.QuaternionicProjectiveSpace.instSecondCountableTopology`, `TauCeti.QuaternionicProjectiveSpace.instMetrizableSpace`, `TauCeti.instCompactSpaceProjectivizationPiLpQuaternion`, `TauCeti.instT2SpaceProjectivizationPiLpQuaternion`, `TauCeti.instMetrizableSpaceProjectivizationPiLpQuaternion`, `TauCeti.instCompactSpaceProjectivizationPiQuaternion`, `TauCeti.instT2SpaceProjectivizationPiQuaternion`, and `TauCeti.instMetrizableSpaceProjectivizationPiQuaternion`: compactness, Hausdorff separation, second-countability, and metrizability across the sphere-quotient and projectivization models.
- `TauCeti.QuaternionicProjectiveSpace.instUniqueZero`, `TauCeti.QuaternionicProjectiveSpace.subsingleton_iff`, `TauCeti.QuaternionicProjectiveSpace.nontrivial_iff`, `TauCeti.QuaternionicProjectiveSpace.instNontrivial`, `TauCeti.QuaternionicProjectiveSpace.infinite_iff`, `TauCeti.QuaternionicProjectiveSpace.finite_iff`, and `TauCeti.QuaternionicProjectiveSpace.instInfinite`: sharp cardinality dichotomy for $\mathbb{HP}^n$.
- `TauCeti.QuaternionicProjectiveSpace.flagLinearIsometry`, `TauCeti.QuaternionicProjectiveSpace.flagMap`, and `TauCeti.QuaternionicProjectiveSpace.hyperplaneInclusion`: zero-extension $\mathbb{H}^{\mathrm{op}}$-linear isometries $E_{m, n}$ ($m \le n$), coordinate flag closed embeddings $\iota_{m, n} : \mathbb{HP}^m \hookrightarrow \mathbb{HP}^n$, and the hyperplane decomposition `range_hyperplaneInclusion`.
- `TauCeti.QuaternionicProjectiveSpace.exists_section_mk_tfae`, `TauCeti.QuaternionicProjectiveSpace.exists_section_mk_iff`, `TauCeti.QuaternionicProjectiveSpace.exists_homotopic_mk_comp_id_iff`, `TauCeti.QuaternionicProjectiveSpace.nullhomotopic_mk_iff`, `TauCeti.QuaternionicProjectiveSpace.not_nullhomotopic_mk`, `TauCeti.not_nullhomotopic_quaternionicHopfMap`, `TauCeti.reducedSingularHomologyFunctor_map_quaternionicHopfMap`, `TauCeti.singularHomologyMap_quaternionicHopfMap`, and `TauCeti.quaternionicHopfMap_not_nullhomotopic_and_singularHomologyMap_eq_zero`: section obstruction, essentiality of all positive-dimensional quaternionic Hopf projections, and homological invisibility of $\eta_{\mathbb{H}} : S^7 \to S^4$.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*


### Quaternionic Hermitian Inner Product and Rank-One Projectors

`PaperLib.Topology.QuaternionicProjectiveSpace.ProjectorMetric.Projector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/QuaternionicProjectiveSpace/ProjectorMetric/Projector.lean) · 45 public theorems · 4 definitions · 619 lines

This module develops the quaternionic Hermitian inner product on $\mathbb{H}^\iota = \mathrm{PiLp}\;2\;(\iota \to \mathbb{H})$, the Hilbert–Schmidt projector identity and sharp quaternionic Cauchy–Schwarz inequality, and the $\mathrm{Sp}(n+1)$-equivariant rank-one Hermitian projector closed embedding of quaternionic projective space $\mathbb{HP}^n$ onto the compact trace-one star-projection locus $\mathcal{L}_n \subseteq M_{n+1}(\mathbb{H})$.

**Main declarations**

- `TauCeti.quatInner`: the quaternionic Hermitian inner product $\langle x, y \rangle_{\mathbb{H}} = \sum_i \overline{x_i} y_i$ on `PiLp 2 (fun _ : ι ↦ ℍ)`, with sesquilinearity, joint continuity, `Sp(ι)`-invariance, Hilbert–Schmidt identity (`TauCeti.sum_norm_sq_mul_star_sub_of_norm_eq_one`), and sharp Cauchy–Schwarz inequality (`TauCeti.norm_quatInner_le`, `TauCeti.QuaternionicProjectiveSpace.norm_quatInner_eq_one_iff`).
- `TauCeti.quaternionicProjectorLocus`: the closed, compact locus of trace-one star projections in `Matrix (Fin (n + 1)) (Fin (n + 1)) ℍ` (`TauCeti.isClosed_quaternionicProjectorLocus`, `TauCeti.isCompact_quaternionicProjectorLocus`).
- `TauCeti.QuaternionicProjectiveSpace.hermitianProjector`: the rank-one Hermitian projector $[v] \mapsto v v^*$ sending $\mathbb{HP}^n$ into $M_{n+1}(\mathbb{H})$, proved to be an $\mathrm{Sp}(n+1)$-equivariant closed topological embedding onto `quaternionicProjectorLocus n` (`isClosedEmbedding_hermitianProjector`, `range_hermitianProjector`).
- `TauCeti.QuaternionicProjectiveSpace.projectorHomeomorphLocus`: the explicit homeomorphism `QuaternionicProjectiveSpace n ≃ₜ quaternionicProjectorLocus n`.

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Salamon 1982](https://doi.org/10.1007/bf01393378), *Quaternionic Kähler manifolds*; [James 1959](https://doi.org/10.1112/plms/s3-9.1.115), *Spaces Associated with Stiefel Manifolds*


### Tautological Quaternionic Line Bundle: Core Definitions and Actions

`PaperLib.Topology.QuaternionicProjectiveSpace.TautologicalBundle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/QuaternionicProjectiveSpace/TautologicalBundle/Basic.lean) · 41 public theorems · 6 definitions · 425 lines

Using the rank-one Hermitian projector `TauCeti.QuaternionicProjectiveSpace.hermitianProjector`, every projective point $p = [v] \in \mathbb{HP}^n$ canonically cuts out its one-dimensional right $\mathbb{H}$-subspace $v \cdot \mathbb{H} = \{w \in \ell^2(\{0,\dots,n\}, \mathbb{H}) \mid \mathcal{P}(p) w = w\}$ without choosing a unit-sphere representative. This module defines the incidence total space $E(\gamma_{\mathbb{H}}^n)$, its bundle projection $\pi_\gamma$, closed-embedding zero section $\sigma_0$, fiberwise right $\mathbb{H}$-action, unit sphere subbundle $S(\gamma_{\mathbb{H}}^n)$ with fiberwise right $S^3$-action, and quaternionic origin blow-down map $\beta_n$.

**Main declarations**

- `TauCeti.QuaternionicProjectiveSpace.tautologicalTotalSpace`: the incidence subspace $E(\gamma_{\mathbb{H}}^n) = \{(p, w) \mid \mathcal{P}(p) w = w\}$ in `QuaternionicProjectiveSpace n × (PiLp 2 fun _ : Fin (n + 1) ↦ ℍ)`, carrying a continuous fiberwise right $\mathbb{H}$-action (`SMul`, `MulAction`, `ContinuousSMul` for `ℍᵐᵒᵖ`).
- `TauCeti.QuaternionicProjectiveSpace.hermitianProjector_mk_mulVec`, `TauCeti.QuaternionicProjectiveSpace.mk_mem_tautologicalTotalSpace_iff_eq_smul_quatInner`, `TauCeti.QuaternionicProjectiveSpace.mk_mem_tautologicalTotalSpace_iff_exists_smul`, and `TauCeti.QuaternionicProjectiveSpace.tfae_mk_mem_tautologicalTotalSpace`: three-way fiber characterization identifying projector invariance, orthogonal projection onto `u.1`, and right $\mathbb{H}$-line membership.
- `TauCeti.QuaternionicProjectiveSpace.tautologicalProj` and `TauCeti.QuaternionicProjectiveSpace.tautologicalZeroSection`: the bundle projection $\pi_\gamma : E(\gamma_{\mathbb{H}}^n) \to \mathbb{HP}^n$ and closed-embedding zero section $\sigma_0 : \mathbb{HP}^n \to E(\gamma_{\mathbb{H}}^n)$.
- `TauCeti.QuaternionicProjectiveSpace.tautologicalSphereSubbundle` and `TauCeti.QuaternionicProjectiveSpace.tautologicalSphereProj`: the unit sphere subbundle $S(\gamma_{\mathbb{H}}^n)$ with its continuous fiberwise right $S^3$-action and bundle projection.
- `TauCeti.QuaternionicProjectiveSpace.tautologicalBlowDown`: the quaternionic origin blow-down map $\beta_n : E(\gamma_{\mathbb{H}}^n) \to \ell^2(\{0,\dots,n\}, \mathbb{H})$.

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Atiyah 1961](https://doi.org/10.1112/plms/s3-11.1.291), *Thom Complexes*


### Atiyah–James Thom Space Homeomorphism for the Tautological Bundle

`PaperLib.Topology.QuaternionicProjectiveSpace.TautologicalBundle.ThomSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/QuaternionicProjectiveSpace/TautologicalBundle/ThomSpace.lean) · 21 public theorems · 7 definitions · 579 lines

Building on `PaperLib.Topology.QuaternionicProjectiveSpace.TautologicalBundle.Basic`, this module constructs the Atiyah–James open topological embedding $\alpha_n : E(\gamma_{\mathbb{H}}^n) \hookrightarrow \mathbb{HP}^{n+1} \setminus \{[e_{n+1}]\}$ via the normalized sphere lift $(u, x) \mapsto (1 + \|x\|^2)^{-1/2}(u, \langle x, u \rangle_{\mathbb{H}})$ and its explicit truncation-projection inverse, and extends it to the canonical Thom space homeomorphism $\mathrm{Th}(\gamma_{\mathbb{H}}^n) = E(\gamma_{\mathbb{H}}^n)^+ \simeq_t \mathbb{HP}^{n+1}$.

**Main declarations**

- `TauCeti.QuaternionicProjectiveSpace.thomSphereLift`, `TauCeti.QuaternionicProjectiveSpace.norm_thomSphereLift_eq_one`, and `TauCeti.QuaternionicProjectiveSpace.thomSphereLift_op_smul`: the Atiyah–James sphere lift, its unit-norm property on tautological fibers, and right-$S^3$ equivariance.
- `TauCeti.QuaternionicProjectiveSpace.thomOpenMap`, `TauCeti.QuaternionicProjectiveSpace.thomOpenMap_tautologicalZeroSection`, `TauCeti.QuaternionicProjectiveSpace.continuous_thomOpenMap`, `TauCeti.QuaternionicProjectiveSpace.thomOpenHomeomorph`, `TauCeti.QuaternionicProjectiveSpace.isOpenEmbedding_thomOpenMap`, and `TauCeti.QuaternionicProjectiveSpace.range_thomOpenMap`: the Atiyah–James open topological embedding $E(\gamma_{\mathbb{H}}^n) \hookrightarrow \mathbb{HP}^{n+1} \setminus \{[e_{n+1}]\}$, agreeing with `hyperplaneInclusion n` along `tautologicalZeroSection n`.
- `TauCeti.QuaternionicProjectiveSpace.thomSpaceHomeomorph`, `TauCeti.QuaternionicProjectiveSpace.thomSpaceHomeomorph_coe`, and `TauCeti.QuaternionicProjectiveSpace.thomSpaceHomeomorph_infty`: the canonical homeomorphism `OnePoint (tautologicalTotalSpace n) ≃ₜ QuaternionicProjectiveSpace (n + 1)` extending `thomOpenMap n` by sending $\infty$ to $[e_{n+1}]$.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Atiyah 1961](https://doi.org/10.1112/plms/s3-11.1.291), *Thom Complexes*; [James 1959](https://doi.org/10.1112/plms/s3-9.1.115), *Spaces Associated with Stiefel Manifolds*


### Local Trivializations, Sphere Subbundle, and Origin Blow-Up of the Tautological Bundle

`PaperLib.Topology.QuaternionicProjectiveSpace.TautologicalBundle.Trivialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/QuaternionicProjectiveSpace/TautologicalBundle/Trivialization.lean) · 33 public theorems · 6 definitions · 503 lines

Building on the core tautological quaternionic line bundle definitions in `PaperLib.Topology.QuaternionicProjectiveSpace.TautologicalBundle.Basic`, this module constructs explicit fiberwise right $\mathbb{H}$-linear local trivializations of $\gamma_{\mathbb{H}}^n$ over the standard affine charts `affineOpen k`, deduces that the bundle projection `tautologicalProj n` is a Serre fibration, identifies the unit sphere subbundle $S(\gamma_{\mathbb{H}}^n)$ right-$S^3$-equivariantly with $S^{4n+3}$, and establishes the closedness, local compactness, properness, surjectivity, exceptional fiber, and punctured blow-up homeomorphisms for the quaternionic origin blow-down map $\beta_n$.

**Main declarations**

- `TauCeti.QuaternionicProjectiveSpace.tautologicalTrivialization` and `TauCeti.QuaternionicProjectiveSpace.tautologicalAffineOpenHomeomorph`: explicit fiberwise right $\mathbb{H}$-linear local trivializations over `affineOpen k`, proving that `tautologicalProj` is a Serre fibration (`tautologicalProj_mem_serreFibrations`).
- `TauCeti.QuaternionicProjectiveSpace.sphereHomeomorphTautologicalSphereSubbundle`: explicit right-$S^3$-equivariant homeomorphism $S^{4n+3} \simeq_t S(\gamma_{\mathbb{H}}^n)$ commuting with projection to $\mathbb{HP}^n$.
- `TauCeti.QuaternionicProjectiveSpace.isClosed_tautologicalTotalSpace`, `TauCeti.QuaternionicProjectiveSpace.instLocallyCompactSpaceTautologicalTotalSpace`, `TauCeti.QuaternionicProjectiveSpace.isProperMap_tautologicalBlowDown`, `TauCeti.QuaternionicProjectiveSpace.tautologicalBlowDown_surjective`, and `TauCeti.QuaternionicProjectiveSpace.preimage_tautologicalBlowDown_zero`: closedness, local compactness, properness, surjectivity, and exceptional fiber of the blow-down map.
- `TauCeti.QuaternionicProjectiveSpace.tautologicalBlowUpPuncturedHomeomorph` and `TauCeti.QuaternionicProjectiveSpace.tautologicalZeroSectionComplHomeomorph`: explicit blow-up homeomorphisms off the zero section and origin.

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Atiyah 1961](https://doi.org/10.1112/plms/s3-11.1.291), *Thom Complexes*


### Penrose–Calabi Twistor Coordinates, Projection, Involution, and Fibers

`PaperLib.Topology.QuaternionicProjectiveSpace.TwistorFibration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/QuaternionicProjectiveSpace/TwistorFibration/Basic.lean) · 33 public theorems · 14 definitions · 657 lines

Viewing Hamilton's division ring $\mathbb{H} = \mathbb{C} \oplus \mathbf{j}\mathbb{C}$ as a two-dimensional right $\mathbb{C}$-vector space splits the quaternionic Hopf quotient $S^{4n+3} \to \mathbb{HP}^n = S^{4n+3} / S^3$ into two stages: quotienting the complex unit sphere $S^{4n+3}_{\mathbb{C}} \subseteq \mathbb{C}^{2n+2}$ by the left circle action $S^1 \subseteq \mathbb{C}^\times$ yields $\mathbb{CP}^{2n+1}$, and quotienting further by right $S^3$-orbits yields the **twistor projection** $\pi_{\mathrm{tw}} : \mathbb{CP}^{2n+1} \to \mathbb{HP}^n$ with fiber $\mathbb{CP}^1 \simeq S^2$ and fixed-point-free quaternionic structure involution $J([z]_{S^1}) = [\Phi_n^{-1}(\Phi_n(z) \cdot \mathbf{j})]_{S^1}$.

**Main declarations**

- `TauCeti.complexEvenToQuaternionPiLp`: right-complex coordinate `ℝ`-linear isometric equivalence `EuclideanSpace ℂ (Fin (2 * n + 2)) ≃ₗᵢ[ℝ] (PiLp 2 fun _ : Fin (n + 1) ↦ ℍ)` sending `z` at `k` to `z_{2k} + j z_{2k+1}`, intertwining left complex scalar multiplication with right quaternionic multiplication (`TauCeti.complexEvenToQuaternionPiLp_smul`).
- `TauCeti.complexToQuaternionPiLp`: coordinatewise `ℝ`-linear isometry `EuclideanSpace ℂ (Fin (n + 1)) →ₗᵢ[ℝ] (PiLp 2 fun _ : Fin (n + 1) ↦ ℍ)` sending `z_k` to `(z_k : ℍ)`.
- `TauCeti.QuaternionicProjectiveSpace.unitQuatJ`: the imaginary unit quaternion $\mathbf{j} \in S^3 \subseteq \mathbb{H}$.
- `TauCeti.QuaternionicProjectiveSpace.twistorProj`: twistor projection `ComplexProjectiveSpace (2 * n + 1) → QuaternionicProjectiveSpace n`, proved to be a surjective open quotient map (`isOpenQuotientMap_twistorProj`).
- `TauCeti.QuaternionicProjectiveSpace.twistorInvolution` and `TauCeti.QuaternionicProjectiveSpace.twistorInvolutionHomeomorph`: fixed-point-free quaternionic structure involution on `ComplexProjectiveSpace (2 * n + 1)` preserving `twistorProj`.
- `TauCeti.QuaternionicProjectiveSpace.complexFin2EquivQuaternion` and `TauCeti.QuaternionicProjectiveSpace.complexFin2SphereHomeomorphUnitQuat`: right-complex identifications $\mathbb{C}^2 \simeq_{\ell i} \mathbb{H}$ and $S^3_{\mathbb{C}} \simeq_t S^3$.
- `TauCeti.QuaternionicProjectiveSpace.twistorFiberHomeomorph`: explicit homeomorphism `ComplexProjectiveSpace 1 ≃ₜ twistorProj n ⁻¹' {mk n v}` onto each twistor fiber.

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; [Atiyah, Hitchin & Singer 1978](https://doi.org/10.1098/rspa.1978.0143), *Self-duality in four-dimensional Riemannian geometry*; [Salamon 1982](https://doi.org/10.1007/bf01393378), *Quaternionic Kähler manifolds*; [Calabi 1979](https://doi.org/10.24033/asens.1367), *Métriques kählériennes et fibrés holomorphes*; [Penrose 1967](https://doi.org/10.1063/1.1705200), *Twistor Algebra*


