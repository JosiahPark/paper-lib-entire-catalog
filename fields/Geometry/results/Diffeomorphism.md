# Diffeomorphism

Area `PaperLib.Geometry.Diffeomorphism` of DeepMind's PaperLib: 14 modules, 489 public theorems, 101 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 68 | Regularity Lowering, Open Gluing, Interior Restriction, and Koopman Algebras |
| `Boundary` | 42 | Boundary Restriction and the Exact Sequence of a Manifold with Boundary |
| `CompactSupport` | 49 | Compactly Supported Diffeomorphisms, Open Extensions, and Separation on `ℝ` |
| `Conjugacy` | 72 | Smooth Dynamical Conjugacy, Tangential Isotropy, and Multiplier Rigidity |
| `CubeReflection` | 3 | Goldstein–Hajłasz Cube Reflection Theorem and Dimension-One Sharpness |
| `CubeReflection/BoxSwap` | 28 | Box-Swapping Volume-Preserving Diffeomorphisms and Path-Connected Complements |
| `CubeReflection/Cantor` | 14 | Cantor Reflection Homeomorphisms on Coordinate Boxes |
| `CubeReflection/Flatten` | 4 | Local Flattening of Volume-Preserving Diffeomorphisms on Disjoint Subcubes |
| `EuclideanGluing` | 12 | Euclidean Diffeomorphism Gluing: Linearization, `GL(n)^+` Connection, and Point Rearrangement |
| `EuclideanWhitney` | 19 | Euclidean Whitney Smooth Embedding and Approximation Theorems |
| `Isotopy` | 61 | Smooth Isotopy Subgroups and the Smooth Mapping Class Group |
| `Orientation` | 68 | Orientation-Preserving Diffeomorphisms and the Orientation Sign Character |
| `PalaisExtension` | 5 | Range-Controlled Reparametrizations and Palais's Extension Theorem |
| `WeakWhitneyExtension` | 44 | Weak Whitney Continuity of Regularity Lowering and Chart Extensions |

### Regularity Lowering, Open Gluing, Interior Restriction, and Koopman Algebras

`PaperLib.Geometry.Diffeomorphism.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/Basic.lean) · 68 public theorems · 10 definitions · 674 lines

Regularity lowering between diffeomorphism groups, open-submanifold restriction and unique gluing of compatible open-cover families, intrinsic manifold interior open submanifolds with density and injectivity of interior restriction, and contravariant/covariant Koopman algebra representations on spaces of `C^n` functions.

**Main declarations**

- `Diffeomorph.ofLe`, `Diffeomorph.ofLeHom`, `Diffeomorph.ofLeHom_injective`, `Diffeomorph.toHomeomorphHom_comp_ofLeHom`, `Diffeomorph.toPerm_comp_ofLeHom`, `Diffeomorph.ofLeHom_comp_ofLeHom`, `Diffeomorph.ofLeHom_rfl`: regularity lowering `M ≃ₘ^n⟮I, J⟯ N → M ≃ₘ^m⟮I, J⟯ N` (`m ≤ n`) and forgetful homomorphism.
- `Diffeomorph.restrictOpens`, `Diffeomorph.IsCompatibleOpenCoverFamily`, `Diffeomorph.glueOpenDiffeomorph`, `Diffeomorph.IsCompatibleOpenCoverFamily.existsUnique_diffeomorph`: open-submanifold restriction and unique global gluing of compatible open-cover families.
- `ModelWithCorners.interiorOpens`, `ModelWithCorners.dense_interior`, `ModelWithCorners.dense_interior_euclideanHalfSpace`, `Diffeomorph.restrictInterior`, `Diffeomorph.restrictInteriorHom`, `Diffeomorph.restrictInterior_injective_of_dense`, `Diffeomorph.restrictInteriorHom_injective_of_dense`, `Diffeomorph.restrictInteriorHom_injective`, `Diffeomorph.restrictInteriorHom_injective_euclideanHalfSpace`: intrinsic interior open submanifold, density of the interior, and injective interior restriction.
- `ContMDiffRing.instNormedAlgebraContMDiffRing`, `Diffeomorph.compRightAlgEquiv_refl`, `Diffeomorph.compRightAlgEquiv_trans`, `Diffeomorph.compRightAlgEquiv_symm`, `Diffeomorph.koopmanAlgEquiv`, `Diffeomorph.koopmanAlgAutHom`, `Diffeomorph.koopmanAlgAutHom_injective`: `C^n` ring structure on normed algebras, pullback functoriality, covariant Koopman pushforward representation, and smooth faithfulness.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Banyaga 1997](https://doi.org/10.1007/978-1-4757-6800-8), *The Structure of Classical Diffeomorphism Groups*


### Boundary Restriction and the Exact Sequence of a Manifold with Boundary

`PaperLib.Geometry.Diffeomorphism.Boundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/Boundary.lean) · 42 public theorems · 8 definitions · 967 lines

Intrinsic restriction of $C^k$ ($k \ne 0$) diffeomorphisms between manifolds with boundary modelled on the Euclidean half-space $\mathcal{R}\partial(d + 1)$ to their boundaryless intrinsic boundaries modelled on $\mathbb{R}^d$, the boundary restriction group homomorphism $\mathrm{res}_{\partial M} \colon \mathrm{Diff}^k(M) \to \mathrm{Diff}^k(\partial M)$ and exact identification of its kernel with the pointwise boundary-fixing subgroup $\mathrm{Fix}_{\mathrm{Diff}^k(M)}(\partial M)$ (specializing on the closed unit ball to `TauCeti.DiscDiff`), compactness of the boundary and continuity in the weak Whitney $C^k$ topology, equivariance of outward-pointing tangent vectors and induced outward-first boundary orientations, and explicit separation witnesses on $[0, 1]$, proved under standard Lean axioms.

**Main declarations**

- `Diffeomorph.restrictBoundary`, `Diffeomorph.restrictBoundaryHom`: intrinsic $C^k$ ($k \ne 0$) boundary restriction $\partial f \in \mathrm{Diff}^k(\partial M, \partial N)$ and the boundary restriction homomorphism $\mathrm{res}_{\partial M} \colon \mathrm{Diff}^k(M) \to \mathrm{Diff}^k(\partial M)$, with `Diffeomorph.ker_restrictBoundaryHom` and `Diffeomorphism.discDiffEquivKerRestrictBoundaryHom`.
- `ModelWithCorners.isCompact_boundary`, `ModelWithCorners.compactSpace_boundary`, `Diffeomorph.continuous_restrictBoundary`, `Diffeomorph.continuous_restrictBoundaryHom`: compactness of $\partial M$ for compact $M$ and weak Whitney $C^k$ continuity of boundary restriction.
- `Diffeomorph.isOutwardPointing_mfderiv_iff`, `Diffeomorph.isOrientationPreservingAt_restrictBoundary_iff`, `Diffeomorph.IsOrientationPreserving.restrictBoundary`, `Diffeomorph.IsOrientationReversing.restrictBoundary`, `Diffeomorph.map_orientationPreservingSubgroup_restrictBoundaryHom_le`: outward-vector invariance and equivariance of `TauCeti.boundaryOrientation`.
- `Diffeomorph.unitIntervalFlip`, `Diffeomorph.unitIntervalSinPerturb`, `Diffeomorph.nontrivial_ker_restrictBoundaryHom_unitInterval`, `Diffeomorph.ker_restrictBoundaryHom_unitInterval_ne_bot`, `Diffeomorph.ker_restrictBoundaryHom_unitInterval_ne_top`: reflection $t \mapsto 1 - t$ and interior perturbation $t \mapsto t + \frac{1}{16\pi}\sin(2\pi t)$ on $[0, 1]$ witnessing $\{1\} \subsetneq \ker(\mathrm{res}_{\partial[0, 1]}) \subsetneq \mathrm{Diff}^\infty([0, 1])$.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Cerf 1968](https://doi.org/10.1007/bfb0060395), *Sur les difféomorphismes de la sphère de dimension trois (Γ4 = O)*


### Compactly Supported Diffeomorphisms, Open Extensions, and Separation on `ℝ`

`PaperLib.Geometry.Diffeomorphism.CompactSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/CompactSupport.lean) · 49 public theorems · 9 definitions · 622 lines

Support conjugation under diffeomorphisms, the normal subgroup `Diff_c^n(M)` of compactly supported self-diffeomorphisms with compact collapse and Hausdorff directed union over compact rigid stabilizers, open-submanifold extension isomorphism for rigid stabilizers and injective homomorphism for compactly supported diffeomorphisms, and explicit smooth separation witnesses on `ℝ` establishing `{1} ⊊ Diff_c^∞(ℝ) ⊊ Diff^∞(ℝ)`.

**Main declarations**

- `Diffeomorph.movedPoints_diffCongr`, `Diffeomorph.closedActionSupport_diffCongr`, `Diffeomorph.HasCompactActionSupport`, `Diffeomorph.compactSupportSubgroup`, `Diffeomorph.instNormalCompactSupportSubgroup`, `Diffeomorph.compactSupportCongr`, `Diffeomorph.compactSupportSubgroup_eq_top`, `Diffeomorph.mem_compactSupportSubgroup_iff_exists_isCompact_mem_rigidStabilizer`, `Diffeomorph.compactSupportSubgroup_eq_iSup_rigidStabilizer`, `Diffeomorph.coe_compactSupportSubgroup_eq_biUnion_rigidStabilizer`: support conjugation, normality of compactly supported diffeomorphisms, compact collapse, and Hausdorff union over compact rigid stabilizers.
- `Diffeomorph.extendOpenRigidDiffeomorph`, `Diffeomorph.rigidStabilizerOpenExtendMulEquiv`, `Diffeomorph.extendOpenCompactSupportDiffeomorph`, `Diffeomorph.extendOpenCompactSupportHom`, `Diffeomorph.extendOpenCompactSupportHom_injective`, `Diffeomorph.mem_range_extendOpenCompactSupportHom_iff`: open-submanifold rigid-stabilizer isomorphism and compact-support identity extension.
- `Diffeomorph.realAddRightOne`, `Diffeomorph.realCompactBump`, `Diffeomorph.instNontrivialCompactSupportSubgroupReal`, `Diffeomorph.compactSupportSubgroup_real_ne_bot`, `Diffeomorph.compactSupportSubgroup_real_ne_top`: unit translation and smooth bump diffeomorphism on `ℝ`, witnessing nontriviality and properness of `compactSupportSubgroup 𝓘(ℝ) ℝ ∞`.

**Sources**: [Banyaga 1997](https://doi.org/10.1007/978-1-4757-6800-8), *The Structure of Classical Diffeomorphism Groups*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Smooth Dynamical Conjugacy, Tangential Isotropy, and Multiplier Rigidity

`PaperLib.Geometry.Diffeomorphism.Conjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/Conjugacy.lean) · 72 public theorems · 8 definitions · 843 lines

This module develops smooth dynamical conjugacies by $C^n$ diffeomorphisms, the tangential isotropy representation of point stabilizers $\mathrm{Stab}_{\mathrm{Diff}^n(M)}(x_0)$ on the tangent space $T_{x_0} M$, linear similarity of periodic-point return differentials together with their determinant, spectral, and trace invariants, and the explicit separation between topological conjugacy and $C^1$ conjugacy for hyperbolic linear dilations on $\mathbb{R}$.

**Main declarations**

- `Diffeomorph.IsSmoothConjugacy`, `Dynamics.IsSmoothlyConjugate`, `Dynamics.equivalence_isSmoothlyConjugate`: $C^n$ smooth dynamical conjugacies and smooth conjugacy equivalence of discrete-time self-maps on charted manifolds.
- `Diffeomorph.IsSmoothConjugacy.isTopologicalConjugacy`, `Dynamics.IsSmoothlyConjugate.isTopologicallyConjugate`, `Diffeomorph.isSmoothConjugacy_iff_diffCongr_eq`, `Diffeomorph.IsSmoothConjugacy.zpow`: bridge to `Homeomorph.IsTopologicalConjugacy` (inheriting period, fixed-point, periodic-point, and $\omega$-limit invariants), group-conjugation characterization via `Diffeomorph.diffCongr`, and integer-iterate permanence.
- `Diffeomorph.tangentReturnEquiv`, `Diffeomorph.isotropyTangentHom`: the period-return tangent automorphism $(df)_{x_0} \in \mathrm{Aut}_{\mathbb{K}}^{\mathrm{cont}}(T_{x_0} M)$ at a fixed point $f(x_0) = x_0$ ($n \ne 0$) and the bundled tangential isotropy homomorphism on `MulAction.stabilizer (M ≃ₘ^n⟮I, I⟯ M) x₀`.
- `Diffeomorph.IsSmoothConjugacy.tangentReturnEquiv_comp_mfderiv`, `Diffeomorph.IsSmoothConjugacy.tangentReturnEquiv_pow_eq`: periodic-point return differential intertwining and linear similarity under $C^n$ ($n \ne 0$) conjugacy.
- `Diffeomorph.IsSmoothConjugacy.det_tangentReturnEquiv_eq_of_isSmoothConjugacy`, `Diffeomorph.IsSmoothConjugacy.spectrum_tangentReturnEquiv_eq_of_isSmoothConjugacy`, `Diffeomorph.IsSmoothConjugacy.spectrum_clm_tangentReturnEquiv_eq_of_isSmoothConjugacy`, `Diffeomorph.IsSmoothConjugacy.trace_tangentReturnEquiv_eq_of_isSmoothConjugacy`, `Diffeomorph.IsSmoothConjugacy.deriv_pow_eq_real`: determinant, linear and continuous-operator spectrum, finite-dimensional trace, and one-dimensional multiplier invariants of smooth conjugacy.
- `Diffeomorph.realDilationTwo`, `Diffeomorph.realDilationThree`, `Homeomorph.oddRpowHomeomorph`, `Dynamics.isTopologicallyConjugate_realDilationTwo_three`, `Dynamics.not_isSmoothlyConjugate_realDilationTwo_three`: smooth linear dilations $x \mapsto 2x$ and $x \mapsto 3x$ on $\mathbb{R}$, the explicit odd power homeomorphism $\psi_\alpha$, and the separation between topological conjugacy and $C^n$ ($n \ne 0$) smooth conjugacy.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Goldstein–Hajłasz Cube Reflection Theorem and Dimension-One Sharpness

`PaperLib.Geometry.Diffeomorphism.CubeReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/CubeReflection.lean) · 3 public theorems · 14 definitions · 1,311 lines

This module proves the Goldstein–Hajłasz cube reflection theorem (`EuclideanSpace.exists_cubeReflection_homeomorph`): for `2 ≤ n`, `CubeReflection.unitCube n` (`= [0, 1]^n`) admits a homeomorphism `Φ` of `EuclideanSpace ℝ (Fin n)` fixing `(interior (CubeReflection.unitCube n))ᶜ` (preserving `CubeReflection.unitCube n` and fixing `frontier (CubeReflection.unitCube n)`) that is the uniform limit (with its inverse, and in `Homeomorph.unifDist` on `CubeReflection.unitCube n`) of `C^∞` volume-preserving diffeomorphisms `Φ_seq k` fixing compact subsets of `interior (CubeReflection.unitCube n)` and is approximately differentiable a.e. on `CubeReflection.unitCube n` with approximate derivative `lastCoordReflection n`.

**Main declarations**

- `EuclideanSpace.exists_cubeReflection_homeomorph`: Goldstein–Hajłasz cube reflection theorem.
- `EuclideanSpace.not_exists_cubeReflection_dim_one`: sharpness counterexample in dimension `1`.
- `EuclideanSpace.not_ae_hasApproxDiffAtOn_cubeReflection_dim_one`: a.e. non-existence in `n = 1`.

**Sources**: [Goldstein & Hajłasz 2015](https://arxiv.org/abs/1510.05575), *A measure and orientation preserving homeomorphism of a cube with Jacobian equal -1 almost everywhere*; [Dacorogna & Moser 1990](https://doi.org/10.1016/s0294-1449(16)30307-9), *On a partial differential equation involving the Jacobian determinant*; [Hencl & Koskela 2014](https://doi.org/10.1007/978-3-319-03173-6), *Lectures on Mappings of Finite Distortion*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*


### Box-Swapping Volume-Preserving Diffeomorphisms and Path-Connected Complements

`PaperLib.Geometry.Diffeomorphism.CubeReflection.BoxSwap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/CubeReflection/BoxSwap.lean) · 28 public theorems · 6 definitions · 1,421 lines

This module constructs smooth compactly supported volume-preserving diffeomorphisms on `EuclideanSpace ℝ (Fin n)` (`n ≥ 2`) that swap two symmetric interior sub-boxes by exact vertical translation, together with the reusable convex-contraction, Dacorogna–Moser determinant-correction, and path-connectedness infrastructure used in the Goldstein–Hajłasz cube reflection theorem.

**Main declarations**

- `EuclideanSpace.CubeReflection.unitCube`, `EuclideanSpace.box`, `EuclideanSpace.lastIdx`: canonical closed unit cube, general closed coordinate boxes, and last-coordinate index on `EuclideanSpace ℝ (Fin n)`.
- `EuclideanSpace.exists_diffeomorph_contract_compact_convex`: smooth compactly supported radial contraction flow scaling a compact convex set around an interior point inside an open domain.
- `EuclideanSpace.measurePreserving_of_contDiff_det_eq_one`, `EuclideanSpace.exists_diffeomorph_det_eq_one_of_volume_image_eq`: Lebesgue volume preservation from unit Jacobian determinant and Dacorogna–Moser unit-determinant correction on bounded connected open sets.
- `EuclideanSpace.isPathConnected_sdiff_of_compact_shell`, `EuclideanSpace.isPathConnected_sdiff_finset_closedBox`, `EuclideanSpace.isPathConnected_ball_sdiff_closedBall`: path-connectedness of open domains after removing finitely many disjoint closed boxes or a closed ball when `n ≥ 2`.
- `EuclideanSpace.exists_measurePreserving_diffeomorph_swap_boxes`, `EuclideanSpace.exists_measurePreserving_diffeomorph_swap_box_halves`: `C^∞` volume-preserving diffeomorphisms fixing the complement of a compact interior subset and swapping two symmetric vertical sub-boxes by pure translation.

**Sources**: [Goldstein & Hajłasz 2015](https://arxiv.org/abs/1510.05575), *A measure and orientation preserving homeomorphism of a cube with Jacobian equal -1 almost everywhere*; [Dacorogna & Moser 1990](https://doi.org/10.1016/s0294-1449(16)30307-9), *On a partial differential equation involving the Jacobian determinant*; [Hencl & Koskela 2014](https://doi.org/10.1007/978-3-319-03173-6), *Lectures on Mappings of Finite Distortion*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Cantor Reflection Homeomorphisms on Coordinate Boxes

`PaperLib.Geometry.Diffeomorphism.CubeReflection.Cantor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/CubeReflection/Cantor.lean) · 14 public theorems · 7 definitions · 1,434 lines

This module constructs the thick-Cantor reflection homeomorphism on an arbitrary coordinate box `box a b ⊆ EuclideanSpace ℝ (Fin n)` (`n ≥ 2`), obtained as a uniform limit of `C^∞` volume-preserving diffeomorphisms fixing a neighborhood of the complement by iterating the box-swapping diffeomorphisms of `CubeReflection.BoxSwap` across dyadic Cantor scales.

**Main declarations**

- `EuclideanSpace.lastCoordReflection`: the continuous linear involution negating the last coordinate `lastIdx n hn` (`det = -1`).
- `EuclideanSpace.reflectBoxLast`: the affine box reflection fixing all coordinates except `lastIdx n hn`, which is reflected across the midpoint `(a idx + b idx) / 2`.
- `EuclideanSpace.exists_cantor_reflection_on_box`: for `2 ≤ n`, a box `box a b`, and `ε ∈ (0, 1)`, constructs a compact subset `C ⊆ interior (box a b)` with `volume (box a b \ C) < ENNReal.ofReal ε * volume (box a b)`, a homeomorphism `Φ` fixing `(interior (box a b))ᶜ` that agrees with `reflectBoxLast` on `C` and is `C^∞` with `det DΦ ≡ 1` on `interior (box a b) \ C`, and a uniformly convergent sequence of `C^∞` volume-preserving diffeomorphisms `Φ_k` fixing compact subsets of `interior (box a b)`.

**Sources**: [Goldstein & Hajłasz 2015](https://arxiv.org/abs/1510.05575), *A measure and orientation preserving homeomorphism of a cube with Jacobian equal -1 almost everywhere*; [Hencl & Koskela 2014](https://doi.org/10.1007/978-3-319-03173-6), *Lectures on Mappings of Finite Distortion*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*


### Local Flattening of Volume-Preserving Diffeomorphisms on Disjoint Subcubes

`PaperLib.Geometry.Diffeomorphism.CubeReflection.Flatten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/CubeReflection/Flatten.lean) · 4 public theorems · 2 definitions · 1,408 lines

This module proves the local flattening lemma (`EuclideanSpace.exists_diffeomorph_flatten_on_subcubes`) needed in the Besicovitch iteration of the Goldstein–Hajłasz cube reflection theorem: near any point `p` in an open set `U ⊆ EuclideanSpace ℝ (Fin n)` (`n ≥ 2`), any `C^∞` volume-preserving diffeomorphism `F` (`det DF ≡ 1`) can be modified inside a small ball `ball p r ⊆ U` to a `C^∞` volume-preserving diffeomorphism `G` (`det DG ≡ 1`) that acts as a pure translation on finitely many pairwise disjoint closed coordinate cubes `Q_j ⊆ ball p r` occupying more than half the volume of `closedBall p r`.

**Main declarations**

- `EuclideanSpace.composeDiffeo`: sequential composition of a finite family of `C^∞` diffeomorphisms, acting pointwise on pairwise disjoint supports.
- `EuclideanSpace.exists_diffeomorph_flatten_on_subcubes`: local linearization, `GL(n)^+` frame connection, point rearrangement, and Dacorogna–Moser correction flattening `F` on disjoint subcubes covering `> (1 / 2) * volume (closedBall p r)`.

**Sources**: [Goldstein & Hajłasz 2015](https://arxiv.org/abs/1510.05575), *A measure and orientation preserving homeomorphism of a cube with Jacobian equal -1 almost everywhere*; [Dacorogna & Moser 1990](https://doi.org/10.1016/s0294-1449(16)30307-9), *On a partial differential equation involving the Jacobian determinant*; [Hencl & Koskela 2014](https://doi.org/10.1007/978-3-319-03173-6), *Lectures on Mappings of Finite Distortion*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Euclidean Diffeomorphism Gluing: Linearization, `GL(n)^+` Connection, and Point Rearrangement

`PaperLib.Geometry.Diffeomorphism.EuclideanGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/EuclideanGluing.lean) · 12 public theorems · 4 definitions · 1,445 lines

This module develops three gluing and isotopy constructions on `EuclideanSpace ℝ (Fin n)`:

1. **Linearization and Inverse-Linearization of `C^k` Diffeomorphisms**: Using Neumann-series derivative stability (`PaperLib.Analysis.Matrix.LinearPerturbation`) and Munkres' ball/sphere criterion (`PaperLib.Topology.Covering.ProperHomeomorph`), any `C^k` (`1 ≤ k`) diffeomorphism `Φ` on open `U ⊆ ℝⁿ` glues on small balls `ball x₀ r ⋐ U` to its affine approximation (`EuclideanSpace.exists_linearization_and_inverse_linearization`).
2. **Connecting `GL(n)^+` Linear Automorphisms by `C^∞` Diffeomorphisms**: Factoring `A ∈ GL(n)^+` into small perturbations of `id` and composing with radial scaling flows yields `C^∞` diffeomorphisms matching `A` near `0` and `id` outside `ball 0 r`, and matching `A₁` on `ball 0 (θ * r)` and `A₂` outside `ball 0 r` when `closure (A₁ '' ball 0 (θ * r)) ⊆ A₂ '' ball 0 r`.
3. **Rearranging Finite Point Sets by Compactly Supported Translations**: For `n ≥ 2`, removing a finite set from open connected `Ω` preserves path-connectedness (`IsOpen.isPathConnected_sdiff_of_finite`); integrating compactly supported smooth vector fields along PL paths translates small balls around `p i` onto balls around `q i`, whereas swapping `-e₀` and `e₀` fails for `n = 1`.

**Main declarations**

- `EuclideanSpace.isOpen_image_of_contDiffOn`, `EuclideanSpace.diffeomorphOfContDiffOn`: open image and bundled `C^k` open-submanifold diffeomorphism `U ≃ₘ^k (f '' U)`.
- `EuclideanSpace.exists_linearization_and_inverse_linearization`: `C^k` linearization (`H₁`) and inverse-linearization (`H₂`) gluing on `U`.
- `EuclideanSpace.exists_diffeomorph_eq_cle_ball_eq_id_of_det_pos`: `C^∞` diffeomorphism matching `A ∈ GL(n)^+` on `ball 0 ρ` and `id` outside `ball 0 r`.
- `EuclideanSpace.exists_diffeomorph_radial_smul`: smooth radial rescaling diffeomorphism.
- `EuclideanSpace.closure_image_ball_subset_image_ball_iff_opNorm_lt`, `EuclideanSpace.exists_diffeomorph_eq_cle_ball_eq_cle_of_det_pos`, `EuclideanSpace.exists_diffeomorph_eq_cle_ball_eq_cle_of_opNorm_lt`: `GL(n)^+` pair gluing.
- `IsOpen.isPathConnected_sdiff_of_finite`, `EuclideanSpace.exists_diffeomorph_translate_ball_of_isConnected`, `EuclideanSpace.exists_diffeomorph_rearrange_points`, `EuclideanSpace.not_exists_diffeomorph_rearrange_points_fin_one`: finite-set rearrangement and `n = 1` counterexample.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Palais 1960](https://doi.org/10.1007/bf02565942), *Local triviality of the restriction map for embeddings*; [Banyaga 1997](https://doi.org/10.1007/978-1-4757-6800-8), *The Structure of Classical Diffeomorphism Groups*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Euclidean Whitney Smooth Embedding and Approximation Theorems

`PaperLib.Geometry.Diffeomorphism.EuclideanWhitney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/EuclideanWhitney.lean) · 19 public theorems · 5 definitions · 820 lines

This module develops Euclidean zero-padding and prefix-projection continuous linear maps, Whitney's smooth embedding approximation theorem on compact subsets of Euclidean space (`EuclideanSpace.exists_smoothEmbedding_approx_compact` and its coordinatewise sup-norm and prefix-projection corollaries), and concrete positive and negative dimension witnesses.

**Main declarations**

- `EuclideanSpace.nonempty_unitCube`: nonemptiness of `EuclideanSpace.unitCube n` (reusing `EuclideanSpace.unitCube` from `PaperLib.Probability.StochasticGeometry.EuclideanTour.Basic`).
- `EuclideanSpace.padZeros`: the canonical isometric linear embedding `EuclideanSpace ℝ (Fin n) →L[ℝ] EuclideanSpace ℝ (Fin m)` for `n ≤ m`, with `EuclideanSpace.padZeros_def`, `EuclideanSpace.padZeros_apply_castLE`, `EuclideanSpace.padZeros_apply_of_le`, `EuclideanSpace.isometry_padZeros`, `EuclideanSpace.isSmoothEmbedding_padZeros`, and `EuclideanSpace.padZerosSmoothEmbedding`.
- `EuclideanSpace.projPrefix`: the orthogonal prefix projection `EuclideanSpace ℝ (Fin d) →L[ℝ] EuclideanSpace ℝ (Fin m)` for `m ≤ d`, with `EuclideanSpace.projPrefix_def`, `EuclideanSpace.projPrefix_apply`, `EuclideanSpace.projPrefix_padZeros`, and `EuclideanSpace.norm_projPrefix_le`.
- `EuclideanSpace.exists_smoothEmbedding_approx_compact`: every continuous map on a compact subset `K ⊆ EuclideanSpace ℝ (Fin n)` into `EuclideanSpace ℝ (Fin m)` with `2 * n < m` is uniformly approximated on `K` by a global $C^\infty$ smooth embedding.
- `EuclideanSpace.exists_smoothEmbedding_approx_compact_sup`: coordinatewise $\ell^\infty$ approximation on `K` for `2 * n < m`.
- `EuclideanSpace.exists_smoothEmbedding_projPrefix_approx_compact`: for arbitrary `n m : ℕ`, every continuous map on a compact subset `K ⊆ EuclideanSpace ℝ (Fin n)` into `EuclideanSpace ℝ (Fin m)` is approximated on `K` by `projPrefix d m _` composed with a global $C^\infty$ smooth embedding into `EuclideanSpace ℝ (Fin d)` where `d = max (2 * n + 1) m`.
- `EuclideanSpace.whitney_real_to_finThree_witness` and `EuclideanSpace.not_embedding_closedBall_finTwo_to_real`: concrete $1 \to 3$ smooth approximation witness and $2 \to 1$ topological embedding obstruction.

**Sources**: [Whitney 1936](https://doi.org/10.2307/1968482), *Differentiable Manifolds*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Smooth Isotopy Subgroups and the Smooth Mapping Class Group

`PaperLib.Geometry.Diffeomorphism.Isotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/Isotopy.lean) · 61 public theorems · 12 definitions · 762 lines

Smooth isotopy (diffeotopy) equivalence on self-diffeomorphism groups $\mathrm{Diff}^n(M)$, the normal diffeotopic-to-identity subgroup $\mathrm{Diff}_0^n(M)$, the smooth mapping class group $\mathrm{MCG}^n(M) = \mathrm{Diff}^n(M) / \mathrm{Diff}_0^n(M)$, functorial conjugation across diffeomorphisms, descent of the global orientation character $\varepsilon_o \colon \mathrm{Diff}^n(M) \to \mathbb{Z}^\times$ and of the de Rham cohomology representation $H_{\mathrm{dR}}^k(M)$, comparison with the weak Whitney path-component subgroup $\mathrm{Diff}_{\mathrm{path}}^n(M)$ and $\pi_0(\mathrm{Diff}^n(M))$, and the exact circle calculation $\mathrm{MCG}^n(\mathbb{R}/T\mathbb{Z}) \simeq^* \mathbb{Z}^\times$ ($T > 0$, $n \ne 0$).

**Main declarations**

- `Diffeomorph.AreDiffeotopic`: smooth diffeotopy relation `∃ Φ, Φ.final * f = g` on `M ≃ₘ^n⟮J, J⟯ M`, proved to be an equivalence relation (`Diffeomorph.equivalence_areDiffeotopic`).
- `Diffeomorph.diffeotopicOneSubgroup`, `Diffeomorph.instNormalDiffeotopicOneSubgroup`: the normal subgroup $\mathrm{Diff}_0^n(M) \trianglelefteq \mathrm{Diff}^n(M)$ of final slices of $C^n$ diffeotopies.
- `Diffeomorph.MappingClassGroup`, `Diffeomorph.mappingClassMk`, `Diffeomorph.mappingClassGroupCongr`: the smooth mapping class group $\mathrm{MCG}^n(M) = \mathrm{Diff}^n(M) / \mathrm{Diff}_0^n(M)$, its quotient homomorphism, and conjugation functoriality across `e : M ≃ₘ^n⟮J, J⟯ N`.
- `Diffeomorph.diffeotopicOneSubgroup_le_orientationPreservingSubgroup`, `Diffeomorph.mappingClassOrientationSignHom`: descent of $\varepsilon_o$ to $\overline{\varepsilon}_o \colon \mathrm{MCG}^n(M) \to \mathbb{Z}^\times$.
- `Diffeomorph.equivOfDiffeomorph_eq_refl_of_mem_diffeotopicOneSubgroup`, `Diffeomorph.deRhamPushforwardHom`, `Diffeomorph.mappingClassDeRhamHom`: triviality of $\mathrm{Diff}_0^\infty(M)$ on $H_{\mathrm{dR}}^k(M)$ and descended covariant de Rham representation of $\mathrm{MCG}^\infty(M)$.
- `Diffeomorph.joinedOneSubgroup`, `Diffeomorph.joinedQuotientEquivZerothHomotopy`, `Diffeomorph.mappingClassToJoinedQuotientHom`: weak Whitney path-component normal subgroup $\mathrm{Diff}_{\mathrm{path}}^n(M)$, coset identification with `ZerothHomotopy`, and surjective comparison homomorphism from $\mathrm{MCG}^n(M)$.
- `Diffeomorph.diffeotopicOneSubgroup_addCircle_eq_orientationPreservingSubgroup`, `Diffeomorph.diffeotopicOneSubgroup_addCircle_eq_joinedOneSubgroup`, `Diffeomorph.mappingClassGroupAddCircleMulEquiv`, `Diffeomorph.card_mappingClassGroup_addCircle`: exact equality $\mathrm{Diff}_0^n(\mathbb{R}/T\mathbb{Z}) = \mathrm{Diff}_+^n(\mathbb{R}/T\mathbb{Z}, o_T) = \mathrm{Diff}_{\mathrm{path}}^n(\mathbb{R}/T\mathbb{Z})$ and group isomorphism $\mathrm{MCG}^n(\mathbb{R}/T\mathbb{Z}) \simeq^* \mathbb{Z}^\times$ of order $2$.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Banyaga 1997](https://doi.org/10.1007/978-1-4757-6800-8), *The Structure of Classical Diffeomorphism Groups*; [Cerf 1968](https://doi.org/10.1007/bfb0060395), *Sur les difféomorphismes de la sphère de dimension trois (Γ4 = O)*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Orientation-Preserving Diffeomorphisms and the Orientation Sign Character

`PaperLib.Geometry.Diffeomorphism.Orientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/Orientation.lean) · 68 public theorems · 6 definitions · 951 lines

Global orientation preservation and reversal for $C^n$ ($n \ge 1$) diffeomorphisms between oriented finite-dimensional real manifolds (possibly with boundary or corners), the orientation-preserving subgroup $\mathrm{Diff}_+^n(M, o)$, local constancy and the connected dichotomy of the pointwise orientation sign, the global orientation sign character $\varepsilon_o \colon \mathrm{Diff}^n(M) \to \mathbb{Z}^\times$, weak Whitney clopenness and path invariance, diffeotopy preservation, circle witnesses on $\mathbb{R}/T\mathbb{Z}$, and Cerf's theorem via $\mathrm{Diff}_+^\infty(S^3)$.

**Main declarations**

- `Diffeomorph.IsOrientationPreserving`, `Diffeomorph.IsOrientationReversing`: global orientation preservation and reversal, with `Diffeomorph.IsOrientationPreserving.refl`, `.trans`, `.symm`, `Diffeomorph.IsOrientationReversing.symm`, and `.trans_isOrientationReversing`.
- `Diffeomorph.orientationPreservingSubgroup`, `Diffeomorph.orientationPreservingCongr`: the subgroup $\mathrm{Diff}_+^n(M, o) \le \mathrm{Diff}^n(M)$ ($n \ne 0$) and conjugation isomorphism.
- `Diffeomorph.isLocallyConstant_orientationSign`, `Diffeomorph.isOrientationPreserving_or_isOrientationReversing`, `Diffeomorph.orientationSignHom`: local constancy, preconnected dichotomy, and the character $\varepsilon_o \colon \mathrm{Diff}^n(M) \to \mathbb{Z}^\times$ with kernel $\mathrm{Diff}_+^n(M, o)$ and index $\le 2$ (equal to $2$ under an orientation-reversing element).
- `TauCeti.Diffeotopy.final_mem_orientationPreservingSubgroup`, `Diffeomorph.isClopen_orientationPreservingSubgroup`, `Diffeomorph.orientationSignHom_eq_of_joined`: diffeotopy invariance and weak Whitney clopenness / path-component constancy.
- `Diffeomorph.addCircleAddRight`, `Diffeomorph.addCircleNeg`, `Diffeomorph.index_orientationPreservingSubgroup_addCircle`: circle witnesses of index $2$.
- `TauCeti.cerfTheorem_iff_forall_mem_orientationPreservingSubgroup_joined_one`: equivalence of `TauCeti.CerfTheorem` with path-connectedness of $\mathrm{Diff}_+^\infty(S^3, o)$.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Cerf 1968](https://doi.org/10.1007/bfb0060395), *Sur les difféomorphismes de la sphère de dimension trois (Γ4 = O)*


### Range-Controlled Reparametrizations and Palais's Extension Theorem

`PaperLib.Geometry.Diffeomorphism.PalaisExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/PalaisExtension.lean) · 5 public theorems · 8 definitions · 1,443 lines

This module proves Palais's ambient diffeomorphism extension theorem for smooth embeddings into Euclidean space (`EuclideanSpace.exists_diffeomorph_comp_padZeros_eqOn_of_open`) along with its global, equal-dimensional closed-ball, and affine-plus-diffeotopy specializations.

**Main declarations**

- `Real.exists_contDiff_strictMono_range_Ioo_eqOn_Icc`: for any `δ > 0`, constructs a $C^\infty$ strictly increasing diffeomorphism `η : ℝ → ℝ` with `Set.range η = Set.Ioo (-δ) (1 + δ)`, `∀ t, 0 < deriv η t`, and `∀ t ∈ Set.Icc 0 1, η t = t`.
- `EuclideanSpace.exists_diffeomorph_comp_padZeros_eqOn_of_open`: Palais's theorem for `n ≤ m`: any $C^\infty$ smooth embedding `f` from an open neighborhood `U` of `EuclideanSpace.unitCube n` in `EuclideanSpace ℝ (Fin n)` into `EuclideanSpace ℝ (Fin m)` extends to a global $C^\infty$ diffeomorphism `F` of `EuclideanSpace ℝ (Fin m)` such that `F (EuclideanSpace.padZeros n m hnm x) = f ⟨x, hU hx⟩` for all `x ∈ EuclideanSpace.unitCube n`.
- `EuclideanSpace.exists_diffeomorph_comp_padZeros_eqOn`: global specialization for a $C^\infty$ smooth embedding `EuclideanSpace ℝ (Fin n) → EuclideanSpace ℝ (Fin m)` (`n ≤ m`).
- `EuclideanSpace.exists_affine_comp_diffeotopy_eqOn_closedBall_of_open`: equal-dimensional closed-ball decomposition expressing the extension as an invertible affine map followed by the final slice of a compactly supported $C^\infty$ diffeotopy.
- `EuclideanSpace.exists_diffeomorph_eqOn_closedBall_of_open`: equal-dimensional specialization extending a $C^\infty$ smooth embedding on an open neighborhood of `Metric.closedBall (0 : EuclideanSpace ℝ (Fin d)) R` (`R > 0`) to a global $C^\infty$ self-diffeomorphism of `EuclideanSpace ℝ (Fin d)`.

**Sources**: [Palais 1960](https://doi.org/10.1007/bf02565942), *Local triviality of the restriction map for embeddings*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Banyaga 1997](https://doi.org/10.1007/978-1-4757-6800-8), *The Structure of Classical Diffeomorphism Groups*


### Weak Whitney Continuity of Regularity Lowering and Chart Extensions

`PaperLib.Geometry.Diffeomorphism.WeakWhitneyExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeomorphism/WeakWhitneyExtension.lean) · 44 public theorems · 2 definitions · 958 lines

Weak Whitney continuity of regularity lowering on bundled `C^n` map spaces and diffeomorphism groups, algebraic and regularity compatibility of `Diffeomorph.chartExtend`, the compact-support iterated-derivative convergence criterion for `ContMDiffMap.weakWhitneyTopology` on normed spaces, open-cover locality of weak Whitney convergence for manifold-valued maps and continuity of `Diffeomorph.chartExtend` in `Diffeomorph.weakWhitneyTopology`, global target identification for stereographic extended charts of unit spheres, and explicit positive and negative weak Whitney convergence witnesses on the unit circle in `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `ContMDiffMap.ofLe`, `Diffeomorph.toContMDiffMap_ofLe`, `ContMDiffMap.continuous_ofLe`, `ContMDiffMap.continuous_ofLe_manifoldWeakWhitney`, `Diffeomorph.tendsto_weakWhitney_iff`, `Diffeomorph.continuous_ofLe`, `Diffeomorph.continuous_ofLeHom`, `Diffeomorph.tendsto_ofLe`: regularity lowering `C^n⟮I, M; J, N⟯ → C^m⟮I, M; J, N⟯` (`m ≤ n`), compatibility with `Diffeomorph.ofLe`, and continuity / filter convergence in the weak Whitney topologies.
- `Diffeomorph.ofLe_chartExtend`, `Diffeomorph.chartExtend_refl`, `Diffeomorph.chartExtend_trans`, `Diffeomorph.chartExtend_mul`: compatibility of `Diffeomorph.chartExtend` with regularity lowering, identity, composition, and group multiplication.
- `ContMDiffMap.tendsto_weakWhitney_iff_forall_isCompact`, `ContMDiffMap.tendsto_weakWhitney_iff_forall_isCompact_of_eq_outside`, `ContMDiffMap.tendsto_manifoldWeakWhitney_iff_forall_isCompact_of_eq_outside`: norm-uniform compact convergence characterization of `ContMDiffMap.weakWhitneyTopology` and reduction to a single compact support `K` when `f a` agrees with `g` outside `K`.
- `ContMDiffMap.tendsto_manifoldWeakWhitney_of_forall_restrict`, `ContMDiffMap.continuous_iff_forall_continuous_restrict_manifoldWeakWhitney`, `Diffeomorph.tendsto_chartExtend`, `Diffeomorph.tendsto_chartExtend_manifoldWeakWhitney`, `Diffeomorph.tendsto_chartExtend_of_iteratedFDeriv`, `Diffeomorph.tendsto_chartExtend_refl`, `Diffeomorph.tendsto_chartExtend_refl_of_iteratedFDeriv`, `Diffeomorph.tendsto_chartExtend_trans_self`, `Diffeomorph.tendsto_chartExtend_trans_self_of_iteratedFDeriv`: open-cover locality for manifold-valued weak Whitney convergence and weak Whitney convergence of extensions through an extended chart.
- `Metric.extChartAt_sphere_source`, `Metric.extChartAt_sphere_target_eq_univ`, `Metric.interior_extChartAt_sphere_target_eq_univ`: source and global target of stereographic extended charts on unit spheres.
- `Diffeomorph.sphereChartPerturbSeq`, `Diffeomorph.sphereChartPerturbSeq_ne_refl`, `Diffeomorph.tendsto_sphereChartPerturbSeq_refl`, `Diffeomorph.not_tendsto_const_sphereChartPerturbSeq_zero_refl`, `Diffeomorph.exists_ne_refl_tendsto_weakWhitney_sphere`, `Diffeomorph.exists_ne_refl_not_tendsto_const_weakWhitney_sphere`, `Diffeomorph.instNontrivialDiffeomorphSphere`: nontrivial positive and negative weak Whitney convergence witnesses on `Metric.sphere (0 : EuclideanSpace ℝ (Fin 2)) 1`.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Banyaga 1997](https://doi.org/10.1007/978-1-4757-6800-8), *The Structure of Classical Diffeomorphism Groups*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


