# Disk

Area `PaperLib.AlgebraicTopology.Disk` of DeepMind's PaperLib: 4 modules, 227 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cofibration` | 32 | Cofibration and Homotopy Extension Properties of Euclidean Disks |
| `Interior` | 79 | Interior Balls, Radial Charts, and Punctured Euclidean Disks |
| `Product` | 41 | Products of Euclidean Disks, Open Balls, and Boundary Pairs |
| `Symmetry` | 75 | Orthogonal Symmetries, Antipodal Maps, and Alexander Isotopies of Euclidean Disks |

### Cofibration and Homotopy Extension Properties of Euclidean Disks

`PaperLib.AlgebraicTopology.Disk.Cofibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Disk/Cofibration.lean) · 32 public theorems · 2 definitions · 643 lines

This module equips the boundary sphere `Set.range (TopCat.diskBoundaryInclusion n)` of the `n`-dimensional Euclidean disk `TopCat.disk n` with explicit, choice-free neighbourhood deformation retract (`TauCeti.NDRPair`) data for all `n : ℕ` (including `n = 0`), and deduces its homotopy extension and relative pair-compression consequences under standard Lean axioms.

**Main declarations**

- `TopCat.coe_reattachmentTime`, `TopCat.reattachmentTime_eq_zero_iff`, `TopCat.reattachmentTime_eq_one_iff`, `TopCat.reattachmentTime_lt_one_iff`: global real formula and sharp zero-set and radial sublevel characterizations of `TauCeti.TopCat.reattachmentTime`.
- `TopCat.reattachmentTime_diskCenter`, `TopCat.reattachmentTime_diskBoundaryInclusion_lt_one`, `TopCat.reattachmentTime_disk_one_witness`: centre evaluation, boundary sublevel bound, and non-tautology witness on `TopCat.disk 1`.
- `TopCat.diskRadialPush_diskCenter`, `TopCat.coe_diskRadialPush_half_apply_down`, `TopCat.coe_diskRadialPush_half_of_ne_diskCenter`: centre fixed-point identity and global singularity-free and piecewise nonzero formulas for `TauCeti.TopCat.diskRadialPush n` at radius `1 / 2`.
- `TopCat.diskBoundaryNDRPair`, `TopCat.diskBoundaryNDRPair_def`, `TopCat.diskBoundaryNDRPair_control_apply`, `TopCat.coe_diskBoundaryNDRPair_control_apply`, `TopCat.diskBoundaryNDRPair_deformation_apply`, `TopCat.coe_diskBoundaryNDRPair_deformation_apply_down`, `TopCat.coe_diskBoundaryNDRPair_deformation_of_ne_diskCenter`, `TopCat.diskBoundaryNDRPair_deformation_diskCenter`: explicit `TauCeti.NDRPair` structure for `Set.range (TopCat.diskBoundaryInclusion n)` in `TopCat.disk n` and explicit real/vector evaluation formulas for its control map and deformation.
- `TopCat.hasHomotopyExtensionProperty_range_diskBoundaryInclusion`, `TopCat.diskBoundaryNDRPair_one_collar_witness`: the boundary sphere has the homotopy extension property in `TopCat.disk n`, together with an interior collar-deformation witness on `TopCat.disk 1`.
- `TopCat.diskProdBoundaryNDRPair`, `TopCat.hasHomotopyExtensionProperty_diskProdBoundary`, `TopCat.diskProdBoundaryNDRPair_one_witness`: product NDR data, homotopy extension property for `(∂𝔻 m × 𝔻 n) ∪ (𝔻 m × ∂𝔻 n)` in `TopCat.disk m × TopCat.disk n`, and a nontrivial witness on `TopCat.disk 1 × TopCat.disk 1`.
- `TopCat.exists_homotopy_extension_diskBoundary`: extending homotopies from `TopCat.diskBoundary n` to `TopCat.disk n` into arbitrary topological spaces.
- `TopCat.Hom.exists_homotopy_of_diskBoundaryInclusion_comp_eq`, `TopCat.Hom.exists_diskBoundaryInclusion_comp_eq_iff_of_homotopic`, `TopCat.Hom.exists_diskBoundaryInclusion_comp_eq_const_two`, `TopCat.Hom.not_exists_diskBoundaryInclusion_comp_eq_id_two`: bundled `TopCat` homotopy lifting, homotopy invariance of disk extensions, and positive/negative witnesses on `TopCat.diskBoundary 2 ⟶ TopCat.diskBoundary 2`.
- `TopCat.exists_homotopicRel_range_diskBoundaryInclusion`, `TopCat.exists_homotopicRel_range_diskBoundaryInclusion_two_witness`, `TopCat.not_exists_homotopicRel_id_range_diskBoundaryInclusion_two`: compressing maps `TopCat.disk n → Y` into `B ⊆ Y` relative to `Set.range (TopCat.diskBoundaryInclusion n)` and positive/negative witnesses on `TopCat.disk 2`.

**Literature-linked results**

- *theorem, exact match* — Homotopy extension property for S^{n-1} ↪ D^n and ∂(D^m × D^n) ↪ D^m × D^n, homotopy invariance of extendability from S^{n-1} to D^n, and nullhomotopy characterization. (5 declarations; Strøm 1966; Strøm 1968; Strøm 1972; Whitehead 1978)

**Sources**: [May 1999](https://openalex.org/W2129539457), *A Concise Course in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Strøm 1966](https://doi.org/10.7146/math.scand.a-10791), *Note on Cofibrations*; [Strøm 1968](https://doi.org/10.7146/math.scand.a-10877), *Note on Cofibrations II*; [Strøm 1972](https://doi.org/10.1007/bf01304912), *The homotopy category is a homotopy category*


### Interior Balls, Radial Charts, and Punctured Euclidean Disks

`PaperLib.AlgebraicTopology.Disk.Interior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Disk/Interior.lean) · 79 public theorems · 11 definitions · 1,059 lines

For every dimension `n : ℕ` (including `n = 0`), this module develops the point-set and homotopy properties of the open Euclidean unit ball `TopCat.ball n`, its canonical inclusion `TopCat.ballInclusion n : 𝔹 n ⟶ 𝔻 n` into the closed unit disk `TopCat.disk n`, its coordinate reindexing homeomorphisms onto Euclidean unit balls and spheres over arbitrary finite index types `I` via bijections `Fin n ≃ I`, its radial homeomorphism onto `EuclideanSpace ℝ (ULift (Fin n))` together with explicit forward and inverse formulas, the interior-boundary partition of `TopCat.disk n`, and the strong deformation retraction of the punctured closed disk `({TauCeti.diskCenter n}ᶜ : Set (TopCat.disk n))` onto its boundary sphere `TopCat.diskBoundary n`.

**Main declarations**

- `TauCeti.ballCenter`, `TauCeti.ballCenter_def`, `TauCeti.coe_ballCenter_down`, `TauCeti.ballInclusion_ballCenter`, `TauCeti.nonempty_ball`, `TauCeti.nonempty_disk`, `TauCeti.nontrivial_disk_succ`, `TauCeti.nontrivial_ball_succ`: canonical center `0` of `𝔹 n`, compatibility with `TauCeti.diskCenter`, nonemptiness in all dimensions, and nontriviality in positive dimensions.
- `TauCeti.TopCat.contractibleSpace_ball`, `TauCeti.TopCat.pathConnectedSpace_ball`, `TauCeti.TopCat.t3Space_ball`, `TauCeti.TopCat.locallyCompactSpace_ball`, `TauCeti.TopCat.pathConnectedSpace_disk`, `TauCeti.TopCat.locallyCompactSpace_disk`: topological contractibility, path-connectedness, regularity (`T₃`), and local compactness of `𝔹 n` and `𝔻 n`.
- `TauCeti.diskReindexHomeomorph`, `TauCeti.ballReindexHomeomorph`, `TauCeti.diskBoundaryReindexHomeomorph`, `TauCeti.diskHomeomorph`, `TauCeti.ballHomeomorph`, `TauCeti.ballHomeomorphEuclideanSpace`, `TauCeti.ballHomeomorphEuclideanSpace_apply`, `TauCeti.ballHomeomorph_ballHomeomorphEuclideanSpace_symm_apply`, `TauCeti.ballHomeomorphEuclideanSpace_symm_apply_down`, `TauCeti.coe_ballHomeomorphEuclideanSpace_symm_apply_down`, `TauCeti.isOpenEmbedding_ballInclusion_comp_ballHomeomorphEuclideanSpace_symm`, `TauCeti.range_ballInclusion_comp_ballHomeomorphEuclideanSpace_symm`: coordinate-reindexing homeomorphisms onto Euclidean closed balls, open balls, and unit spheres over any finite index type `I` via `σ : Fin n ≃ I` (specializing to `ULift (Fin n)`), the radial homeomorphism `𝔹 n ≃ₜ EuclideanSpace ℝ (ULift (Fin n))` with forward formula `(√(1 - ‖x‖ ^ 2))⁻¹ • x` and inverse formula `(√(1 + ‖v‖ ^ 2))⁻¹ • v`, and the open radial chart embedding into `𝔻 n`.
- `TauCeti.TopCat.coe_ballInclusion_apply_down`, `TauCeti.TopCat.norm_ballInclusion_lt_one`, `TauCeti.mem_range_ballInclusion_iff`, `TauCeti.diskCenter_mem_range_ballInclusion`, `TauCeti.range_ballInclusion_eq_compl_range_diskBoundaryInclusion`, `TauCeti.range_diskBoundaryInclusion_eq_compl_range_ballInclusion`, `TauCeti.disjoint_range_ballInclusion_range_diskBoundaryInclusion`, `TauCeti.range_ballInclusion_union_range_diskBoundaryInclusion`, `TauCeti.TopCat.isOpen_range_ballInclusion`, `TauCeti.TopCat.isOpenEmbedding_ballInclusion`, `TauCeti.TopCat.denseRange_ballInclusion`, `TauCeti.closure_range_ballInclusion`, `TauCeti.interior_range_diskBoundaryInclusion`, `TauCeti.frontier_range_ballInclusion`, `TauCeti.exists_mem_range_ballInclusion_one`, `TauCeti.exists_notMem_range_ballInclusion_one`: open-embedding structure of `TopCat.ballInclusion n`, disjoint union decomposition `𝔻 n = Set.range (TopCat.ballInclusion n) ∪ Set.range (TopCat.diskBoundaryInclusion n)`, density, empty interior of `∂𝔻 n`, frontier identity, and nontrivial positive/negative witnesses on `𝔻 1`.
- `TauCeti.puncturedDiskRetraction`, `TauCeti.puncturedDiskInclusion`, `TauCeti.puncturedDiskDeformationHomotopyRel`, `TauCeti.puncturedDiskHomotopyEquiv`, `TauCeti.puncturedDiskRetraction_disk_one_witness`: radial projection `w ↦ ‖w‖⁻¹ • w` from `({TauCeti.diskCenter n}ᶜ : Set (TopCat.disk n))` onto `∂𝔻 n`, boundary inclusion into the punctured disk, straight-line strong deformation retraction fixing the boundary sphere pointwise, the resulting homotopy equivalence, and a nontrivial witness on `𝔻 1`.

**Literature-linked results**

- *theorem, close match* — Empty interior of S^{n-1} in D^n, identification of ∂D^n as the frontier of the open ball in D^n, and the homotopy equivalence D^n \ {0} ≃ S^{n-1}. (4 declarations; Hatcher 2002; Munkres 2000)

**Sources**: Hatcher 2002, *Algebraic topology*; Munkres 2000, *Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Products of Euclidean Disks, Open Balls, and Boundary Pairs

`PaperLib.AlgebraicTopology.Disk.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Disk/Product.lean) · 41 public theorems · 7 definitions · 730 lines

For arbitrary dimensions `m n : ℕ`, orthogonal block concatenation identifies `EuclideanSpace ℝ (Fin m) × EuclideanSpace ℝ (Fin n)` with `EuclideanSpace ℝ (Fin (m + n))` via `TopCat.euclideanProdConcat m n` while satisfying the Pythagorean identity `‖euclideanProdConcat m n p‖ ^ 2 = ‖p.1‖ ^ 2 + ‖p.2‖ ^ 2`. Rescaling each ray from the origin by the ratio of the product supremum norm `max ‖x‖ ‖y‖` to the Euclidean concatenated norm yields an explicit homeomorphism `TopCat.diskProdHomeomorph m n : TopCat.disk m × TopCat.disk n ≃ₜ TopCat.disk (m + n)` that maps `max ‖p.1‖ ‖p.2‖` to the target Euclidean norm, restricts on open unit balls to `TopCat.ballProdHomeomorph m n : TopCat.ball m × TopCat.ball n ≃ₜ TopCat.ball (m + n)`, and restricts on the product boundary `∂(Dᵐ × Dⁿ) = (∂Dᵐ × Dⁿ) ∪ (Dᵐ × ∂Dⁿ)` (`TopCat.diskProdBoundary m n`) to a homeomorphism `TopCat.diskProdBoundaryHomeomorph m n` onto `TopCat.diskBoundary (m + n)`. Together these induce an explicit isomorphism of topological pairs `TopCat.diskProdBoundaryPairIso m n` between `TopCat.diskProdBoundaryPair m n` and `TauCeti.diskBoundaryPair (m + n)` for all `m n : ℕ` (including `m = 0` and `n = 0`). All results are proved under standard Lean axioms.

**Main declarations**

- `TopCat.euclideanProdConcat`, `TopCat.euclideanProdConcat_def`, `TopCat.euclideanProdConcat_apply_castAdd`, `TopCat.euclideanProdConcat_apply_natAdd`, `TopCat.euclideanProdConcat_symm_fst_apply`, `TopCat.euclideanProdConcat_symm_snd_apply`, `TopCat.norm_euclideanProdConcat_sq`, `TopCat.norm_euclideanProdConcat`, `TopCat.norm_euclideanProdConcat_symm_sq`, `TopCat.euclideanProdConcat_eq_zero_iff`: orthogonal block concatenation `(EuclideanSpace ℝ (Fin m) × EuclideanSpace ℝ (Fin n)) ≃L[ℝ] EuclideanSpace ℝ (Fin (m + n))` and its Pythagorean norm-squared identities.
- `TopCat.diskProdHomeomorph`, `TopCat.diskProdHomeomorph_def`, `TopCat.coe_diskProdHomeomorph_apply`, `TopCat.coe_diskProdHomeomorph_apply_of_ne_diskCenter`, `TopCat.coe_diskProdHomeomorph_symm_apply`, `TopCat.norm_diskProdHomeomorph`, `TopCat.norm_diskProdHomeomorph_symm`, `TopCat.diskProdHomeomorph_diskCenter`, `TopCat.diskProdHomeomorph_symm_diskCenter`: explicit radial product homeomorphism `TopCat.disk m × TopCat.disk n ≃ₜ TopCat.disk (m + n)` and norm/center identities.
- `TopCat.diskProdHomeomorph_mem_range_ballInclusion_iff`, `TopCat.ballProdHomeomorph`, `TopCat.ballProdHomeomorph_def`, `TopCat.coe_ballProdHomeomorph_apply`, `TopCat.coe_ballProdHomeomorph_symm_apply`, `TopCat.ballInclusion_ballProdHomeomorph`, `TopCat.ballInclusion_ballProdHomeomorph_symm_fst`, `TopCat.ballInclusion_ballProdHomeomorph_symm_snd`, `TopCat.norm_ballProdHomeomorph`, `TopCat.norm_ballProdHomeomorph_symm`, `TopCat.ballProdHomeomorph_ballCenter`, `TopCat.ballProdHomeomorph_symm_ballCenter`: open-ball product homeomorphism `TopCat.ball m × TopCat.ball n ≃ₜ TopCat.ball (m + n)` compatible with `TopCat.ballInclusion` and `TauCeti.ballCenter`.
- `TopCat.diskProdBoundary`, `TopCat.diskProdBoundary_def`, `TopCat.mem_diskProdBoundary_iff`, `TopCat.notMem_diskProdBoundary_iff_mem_range_ballInclusion`, `TopCat.diskProdHomeomorph_mem_range_diskBoundaryInclusion_iff`, `TopCat.diskProdBoundaryHomeomorph`, `TopCat.diskBoundaryInclusion_diskProdBoundaryHomeomorph`, `TopCat.coe_diskProdBoundaryHomeomorph_symm`, `TopCat.diskProdBoundaryPair`, `TopCat.diskProdBoundaryPairIso`, `TopCat.diskProdBoundaryPairIso_hom_fst_apply`, `TopCat.diskProdBoundaryPairIso_hom_snd_apply`, `TopCat.diskProdBoundaryPairIso_inv_fst_apply`, `TopCat.diskProdBoundaryPairIso_inv_snd_apply`: product boundary decomposition `(∂Dᵐ × Dⁿ) ∪ (Dᵐ × ∂Dⁿ)`, boundary homeomorphism, and `TopPair` isomorphism `(Dᵐ × Dⁿ, ∂(Dᵐ × Dⁿ)) ≅ (Dᵐ⁺ⁿ, ∂Dᵐ⁺ⁿ)`.
- `TopCat.exists_mem_diskProdBoundary_one`, `TopCat.exists_notMem_diskProdBoundary_one`, `TopCat.diskProdHomeomorph_one_one_offAxis_witness`: positive, negative, and off-axis `[Nontrivial]` witnesses on `TopCat.disk 1 × TopCat.disk 1` and `TopCat.ball 1 × TopCat.ball 1`.

**Literature-linked results**

- *theorem, close match* — Exact correspondence of interior balls and product boundaries under the radial rescaling homeomorphism D^m × D^n ≅ D^{m+n}. (4 declarations; Bredon 1993; Whitehead 1978)

**Sources**: Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Orthogonal Symmetries, Antipodal Maps, and Alexander Isotopies of Euclidean Disks

`PaperLib.AlgebraicTopology.Disk.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Disk/Symmetry.lean) · 75 public theorems · 14 definitions · 1,022 lines

This module develops the orthogonal action on Euclidean disk-boundary pairs `(D^n, ∂D^n)`, the antipodal involution on `D^n` and `∂D^n` with its fixed-point dichotomy, the complete determinant classification of homotopies between orthogonal maps on boundary spheres and disk-boundary pairs, the parity criterion for homotopy of the antipodal map to the identity, and Alexander's boundary-fixing ambient isotopy on `TopCat.disk n`.

**Main declarations**

- `LinearIsometryEquiv.diskBoundaryPairMap`, `LinearIsometryEquiv.diskBoundaryPairIso`: functorial self-map and self-isomorphism of `TauCeti.diskBoundaryPair n` induced by a linear isometry equivalence of `EuclideanSpace ℝ (Fin n)`.
- `TauCeti.diskNeg`, `TauCeti.diskBoundaryPairNeg`, `TauCeti.diskBoundaryPairNegIso`: the antipodal involution `x ↦ -x` on `TopCat.disk n` and on `TauCeti.diskBoundaryPair n`.
- `TauCeti.isFixedPt_diskNeg_iff`, `TauCeti.not_isFixedPt_diskBoundaryNeg`, `TauCeti.diskNeg_disk_one_witness`: the antipodal map on `TopCat.disk n` fixes exclusively `TauCeti.diskCenter n`, `TauCeti.diskBoundaryNeg n` is fixed-point-free, and concrete witnesses exhibit both behaviours on the nontrivial 1-disk `TopCat.disk 1` and its boundary.
- `TauCeti.TopCat.diskBoundaryPairMapHomotopyId`: explicit `TopPair.Homotopy` from `g.diskBoundaryPairMap` to `𝟙 (TauCeti.diskBoundaryPair n)` when `det g = 1`.
- `TauCeti.TopCat.homotopic_diskBoundaryMap_id_iff`, `TauCeti.TopCat.topPairHomotopic_diskBoundaryPairMap_id_iff`, `TauCeti.TopCat.homotopic_diskBoundaryMap_iff`, `TauCeti.TopCat.topPairHomotopic_diskBoundaryPairMap_iff`: full `iff` determinant classification of homotopies between orthogonal maps on `TopCat.diskBoundary n` and `TauCeti.diskBoundaryPair n`, with negative reflection witness `TauCeti.swapEuclideanFinTwo` on `EuclideanSpace ℝ (Fin 2)`.
- `TauCeti.det_neg_euclideanSpace_fin`, `TauCeti.TopCat.homotopic_diskBoundaryNeg_id_iff`, `TauCeti.TopCat.topPairHomotopic_diskBoundaryPairNeg_id_iff`: determinant `(-1) ^ n` of negation on `EuclideanSpace ℝ (Fin n)` and even-dimension `iff` characterization of antipodal homotopy to the identity, accompanied by positive and negative witnesses (`n = 2` versus `n = 1` and `n = 3`).
- `TauCeti.TopCat.diskClosedBallHomeomorph`, `TauCeti.TopCat.diskExtendHomeomorph`, `TauCeti.TopCat.diskAlexanderIsotopy`, `TauCeti.TopCat.homotopicRel_id_of_fix_diskBoundary`, `TauCeti.TopCat.diskAlexanderIsotopy_disk_one_witness`: closed-ball conjugation, global identity extension on `EuclideanSpace ℝ (Fin n)`, Alexander dilation ambient isotopy `t • f̂(t⁻¹ • x)`, boundary-relative homotopy to the identity for any homeomorphism of `TopCat.disk n` fixing `TopCat.diskBoundaryInclusion n` pointwise, and an active non-identity witness on `TopCat.disk 1`.

**Literature-linked results**

- *theorem, exact match* — Alexander's trick: every self-homeomorphism (or continuous self-map) of D^n fixing ∂D^n = S^{n-1} pointwise is isotopic/homotopic rel ∂D^n to the identity. (4 declarations; Alexander 1923; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Alexander 1923](https://doi.org/10.1073/pnas.9.12.406), *On the Deformation of an n-Cell*


