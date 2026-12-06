# Scaled Relative Graph

Area `PaperLib.Optimization.ScaledRelativeGraph` of DeepMind's PaperLib: 9 modules, 665 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Arc` | 68 | Complex Arcs and SRG Arc Properties |
| `Basic` | 114 | Scaled Relative Graphs of Set-Valued Operators |
| `Classes` | 138 | Operator Classes, SRG-Fullness, and Canonical Geometries |
| `Composition` | 42 | Minkowski Sums, Relational Compositions, and the Cardioid of Firmly Nonexpansive Operators |
| `DavisYinSplitting` | 14 | Scaled Relative Graphs for Davis–Yin Three-Operator Splitting |
| `Minkowski` | 159 | SRG Minkowski Arithmetic, Completions, and Restricted-Domain Calculus |
| `Representations` | 43 | Pre-Scalar Multiplication, Complex Realizations, and Homogeneous SRG Representations |
| `Subdifferential` | 64 | Scaled Relative Graphs of Convex Subdifferential Classes |
| `SubdifferentialClass` | 23 | Scaled Relative Graphs of Convex Subdifferential Classes |

### Complex Arcs and SRG Arc Properties

`PaperLib.Optimization.ScaledRelativeGraph.Arc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ScaledRelativeGraph/Arc.lean) · 68 public theorems · 5 definitions · 588 lines

Right-hand and left-hand complex arcs between a complex number and its conjugate, together with the right-arc, left-arc, and general arc properties of SRG-full operator classes:

- Right-hand arc `Complex.rightArc` and left-hand arc `Complex.leftArc` between `z` and `conj z`, symmetric angle-interval characterization `Complex.mem_rightArc_iff_abs_arg`, endpoint and conjugate-symmetry identities, modulus invariance, real-part monotonicity, positive real scaling, and inversion `Complex.inv_image_rightArc`.
- Class-level arc predicates `MonotoneOperator.HasRightArcProperty`, `MonotoneOperator.HasLeftArcProperty`, and `MonotoneOperator.HasArcProperty` on bundled Hilbert-space operator classes.
- Permanence of arc properties under arbitrary intersections, positive real scaling, relational inversion (`HasRightArcProperty.classInv`), and negation duality (`hasLeftArcProperty_iff_hasRightArcProperty_neg`).
- Arc closure of closed half-planes and real-centered closed disks, right-arc and left-arc properties of canonical operator classes (`monotoneClass`, `stronglyMonotoneClass`, `cocoerciveClass`, `lipschitzClass`, `averagedClass`, and their negations), and explicit separation witnesses.

**Main declarations**

- `Complex.rightArc`, `Complex.leftArc`, `Complex.mem_rightArc_iff_abs_arg`, `Complex.re_le_of_mem_rightArc`, `Complex.re_le_of_mem_leftArc`, `Complex.inv_image_rightArc`
- `MonotoneOperator.HasRightArcProperty`, `MonotoneOperator.HasLeftArcProperty`, `MonotoneOperator.HasArcProperty`
- `MonotoneOperator.HasRightArcProperty.iInter`, `MonotoneOperator.HasRightArcProperty.inter`, `MonotoneOperator.HasRightArcProperty.classSmul_pos`, `MonotoneOperator.HasRightArcProperty.classInv`, `MonotoneOperator.hasLeftArcProperty_iff_hasRightArcProperty_neg`
- `MonotoneOperator.rightArc_subset_re_ge`, `MonotoneOperator.rightArc_subset_closedBall`, `MonotoneOperator.leftArc_subset_re_le`, `MonotoneOperator.leftArc_subset_closedBall`
- `MonotoneOperator.hasRightArcProperty_monotoneClass`, `MonotoneOperator.hasRightArcProperty_stronglyMonotoneClass`, `MonotoneOperator.hasRightArcProperty_cocoerciveClass`, `MonotoneOperator.hasRightArcProperty_lipschitzClass`, `MonotoneOperator.hasRightArcProperty_averagedClass`, `MonotoneOperator.hasLeftArcProperty_neg_monotoneClass`, `MonotoneOperator.hasLeftArcProperty_neg_cocoerciveClass`
- `MonotoneOperator.not_hasLeftArcProperty_monotoneClass`, `MonotoneOperator.not_hasLeftArcProperty_averagedClass`, `MonotoneOperator.not_hasRightArcProperty_neg_monotoneClass`, `MonotoneOperator.exists_isSRGFull_not_hasArcProperty`

**Literature-linked results**

- *theorem, close match* — Arc-property verification for negated cocoercive and averaged operator classes and sharpness counterexamples. (5 declarations; Ryu, Hannah & Yin 2021)

**Sources**: [Ryu, Hannah & Yin 2021](https://doi.org/10.1007/s10107-021-01639-w), *Scaled relative graphs: nonexpansive operators via 2D Euclidean geometry*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Scaled Relative Graphs of Set-Valued Operators

`PaperLib.Optimization.ScaledRelativeGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ScaledRelativeGraph/Basic.lean) · 114 public theorems · 15 definitions · 986 lines

Foundational extended-complex, spherical-angle, operator-level, and product-embedding calculus of Scaled Relative Graphs (SRGs) for set-valued operators `A : H → Set H` on real inner product spaces:

- Extended complex plane `OnePoint ℂ` operations (`OnePoint.extInv`, `OnePoint.extSmulReal`, `OnePoint.extAddComplex`, `OnePoint.invSet`, `OnePoint.smulRealSet`, `OnePoint.addComplexSet`, `OnePoint.finitePart`) and complex modulus/conjugate set operations (`Complex.normSet`, `Complex.conjSet`).
- Zeroed vector angle `MonotoneOperator.zeroedAngle`, unconditional cosine and sine norm formulas, spherical triangle inequalities for nonzero vectors, and explicit zero-vector sharpness counterexamples.
- Relational operator composition `MonotoneOperator.opComp`, SRG points `MonotoneOperator.srgPoint`, operator SRGs `MonotoneOperator.srg` and finite SRGs `MonotoneOperator.finiteSRG`, transformation laws under value shifts, nonzero real scaling, identity shifts, relational inversion, and set-valued resolvents.
- First-factor $L^2$ product-space embedding `MonotoneOperator.embedFstOp`, algebraic homomorphism identities, and SRG invariance `MonotoneOperator.srg_embedFstOp`, together with nontrivial operator SRG witnesses.

**Main declarations**

- `OnePoint.extInv`, `OnePoint.extSmulReal`, `OnePoint.extAddComplex`, `OnePoint.invSet`, `OnePoint.smulRealSet`, `OnePoint.addComplexSet`, `OnePoint.finitePart`, `Complex.normSet`, `Complex.conjSet`
- `MonotoneOperator.zeroedAngle`, `MonotoneOperator.norm_mul_norm_mul_cos_zeroedAngle`, `MonotoneOperator.sq_sin_zeroedAngle`, `MonotoneOperator.zeroedAngle_le_add`, `MonotoneOperator.abs_zeroedAngle_sub_le`, `MonotoneOperator.exists_zeroedAngle_gt_add`, `MonotoneOperator.exists_abs_zeroedAngle_sub_gt`
- `MonotoneOperator.opComp`, `MonotoneOperator.srgPoint`, `MonotoneOperator.srg`, `MonotoneOperator.finiteSRG`, `MonotoneOperator.infty_mem_srg_iff`, `MonotoneOperator.coe_mem_srg_iff`, `MonotoneOperator.srg_eq_empty_iff`
- `MonotoneOperator.srg_shiftValOp`, `MonotoneOperator.srg_opSmul`, `MonotoneOperator.srg_id_opAdd`, `MonotoneOperator.srg_opAdd_smul_id`, `MonotoneOperator.srg_opInv`, `MonotoneOperator.srg_setResolvent`
- `MonotoneOperator.embedFstOp`, `MonotoneOperator.setResolvent_embedFstOp`, `MonotoneOperator.srg_embedFstOp`, `MonotoneOperator.srg_ofFun_id`, `MonotoneOperator.srg_ofFun_zero`, `MonotoneOperator.srg_opInv_ofFun_zero`

**Literature-linked results**

- *theorem, close match* — Extended inversion involution, product-embedding compatibility with inverses and resolvents, and invariance of SRGs under Hilbert product embeddings. (5 declarations; Ryu, Hannah & Yin 2021)

**Sources**: [Ryu, Hannah & Yin 2021](https://doi.org/10.1007/s10107-021-01639-w), *Scaled relative graphs: nonexpansive operators via 2D Euclidean geometry*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Operator Classes, SRG-Fullness, and Canonical Geometries

`PaperLib.Optimization.ScaledRelativeGraph.Classes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ScaledRelativeGraph/Classes.lean) · 138 public theorems · 27 definitions · 1,359 lines

Set-valued operator regularity predicates, universe-polymorphic bundled Hilbert-space operators and operator classes, canonical Scaled Relative Graph (SRG) geometries, SRG-fullness, class-level transformation laws, two-point interpolation, and non-SRG-fullness witnesses:

- Set-valued Lipschitz continuity (`MonotoneOperator.IsSetLipschitz`), cocoercivity (`MonotoneOperator.IsSetCocoercive`), and $\theta$-averagedness (`MonotoneOperator.IsSetAveraged`), with bridges to single-valued predicates (`LipschitzWith`, `IsCocoercive`, `IsAveraged`).
- Bundled Hilbert-space operators (`MonotoneOperator.HilbertOperator`), class SRGs (`MonotoneOperator.classSRG`, `MonotoneOperator.finiteClassSRG`, `MonotoneOperator.srgSet`), fiber extraction (`MonotoneOperator.onSpace`), class operations (`MonotoneOperator.classSmul`, `MonotoneOperator.classShiftId`, `MonotoneOperator.classInv`, `MonotoneOperator.classResolvent`, `MonotoneOperator.classAdd`, `MonotoneOperator.classComp`, `MonotoneOperator.classOpComp`), SRG-fullness (`MonotoneOperator.IsSRGFull`), and canonical operator classes (`monotoneClass`, `stronglyMonotoneClass`, `cocoerciveClass`, `lipschitzClass`, `averagedClass`).
- Exact SRGs of canonical classes, SRG-fullness of canonical classes and arbitrary intersections, transformation laws and preservation of SRG-fullness, two-point interpolation (`MonotoneOperator.twoPointOp`), single-point operator membership, and non-SRG-fullness of maximal monotonicity.

**Main declarations**

- `MonotoneOperator.IsSetCocoercive`, `MonotoneOperator.IsSetLipschitz`, `MonotoneOperator.IsSetAveraged`, `MonotoneOperator.isSetAveraged_iff_norm_sub_le`
- `MonotoneOperator.HilbertOperator`, `MonotoneOperator.classSRG`, `MonotoneOperator.finiteClassSRG`, `MonotoneOperator.srgSet`, `MonotoneOperator.onSpace`, `MonotoneOperator.classOpComp`, `MonotoneOperator.classSmul`, `MonotoneOperator.classShiftId`, `MonotoneOperator.classInv`, `MonotoneOperator.classResolvent`, `MonotoneOperator.classAdd`, `MonotoneOperator.classComp`, `MonotoneOperator.IsSRGFull`
- `MonotoneOperator.monotoneClass`, `MonotoneOperator.stronglyMonotoneClass`, `MonotoneOperator.cocoerciveClass`, `MonotoneOperator.lipschitzClass`, `MonotoneOperator.averagedClass`
- `MonotoneOperator.classSRG_lipschitzClass`, `MonotoneOperator.classSRG_averagedClass`, `MonotoneOperator.classSRG_monotoneClass`, `MonotoneOperator.classSRG_stronglyMonotoneClass`, `MonotoneOperator.classSRG_cocoerciveClass`
- `MonotoneOperator.isSRGFull_monotoneClass`, `MonotoneOperator.isSRGFull_stronglyMonotoneClass`, `MonotoneOperator.isSRGFull_cocoerciveClass`, `MonotoneOperator.isSRGFull_lipschitzClass`, `MonotoneOperator.isSRGFull_averagedClass`, `MonotoneOperator.classSRG_iInter_of_isSRGFull`, `MonotoneOperator.isSRGFull_iInter`
- `MonotoneOperator.classSRG_classSmul`, `MonotoneOperator.classSRG_classShiftId`, `MonotoneOperator.classSRG_classInv`, `MonotoneOperator.classSRG_classResolvent`, `MonotoneOperator.IsSRGFull.classSmul`, `MonotoneOperator.IsSRGFull.classShiftId`, `MonotoneOperator.IsSRGFull.classInv`, `MonotoneOperator.IsSRGFull.classResolvent`, `MonotoneOperator.classResolvent_monotoneClass`, `MonotoneOperator.classSRG_classResolvent_monotoneClass`
- `MonotoneOperator.twoPointOp`, `MonotoneOperator.srg_twoPointOp`, `MonotoneOperator.IsSRGFull.twoPointOp_mem`, `MonotoneOperator.IsSRGFull.mem_of_subsingleton_effectiveDomain`, `MonotoneOperator.not_isSRGFull_maximalMonotoneClass`

**Literature-linked results**

- *theorem, close match* — Resolvent transformations of monotone and strongly monotone classes, exact SRG of monotone resolvents, and non-SRG-fullness of maximal monotone operators. (6 declarations; Ryu, Hannah & Yin 2021)

**Sources**: [Ryu, Hannah & Yin 2021](https://doi.org/10.1007/s10107-021-01639-w), *Scaled relative graphs: nonexpansive operators via 2D Euclidean geometry*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Minkowski Sums, Relational Compositions, and the Cardioid of Firmly Nonexpansive Operators

`PaperLib.Optimization.ScaledRelativeGraph.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ScaledRelativeGraph/Composition.lean) · 42 public theorems · 5 definitions · 992 lines

Chordal closure and Minkowski sum SRG theorems, cocoercive operator sums, relational composition SRG theorems under arc properties, sharpness witnesses without chord or arc properties, and the cardioid SRG of composed firmly nonexpansive operators.

**Main declarations**

- `MonotoneOperator.HasChordProperty`, `MonotoneOperator.hasChordProperty_of_convex`, `MonotoneOperator.infty_notMem_classSRG_classAdd`, `MonotoneOperator.finiteClassSRG_add_subset_classAdd`, `MonotoneOperator.finiteClassSRG_classAdd_eq`, `MonotoneOperator.classSRG_classAdd_eq`, `MonotoneOperator.classAdd_cocoerciveClass`
- `MonotoneOperator.imagUnitClass`, `MonotoneOperator.not_hasChordProperty_imagUnitClass`, `MonotoneOperator.finiteClassSRG_classAdd_imagUnitClass`, `MonotoneOperator.finiteClassSRG_add_ssubset_classAdd_imagUnitClass`
- `MonotoneOperator.infty_notMem_classSRG_classComp`, `MonotoneOperator.finiteClassSRG_mul_subset_classComp`, `MonotoneOperator.finiteClassSRG_classComp_eq`, `MonotoneOperator.classSRG_classComp_eq`, `MonotoneOperator.classSRG_classComp_comm`, `MonotoneOperator.not_hasArcProperty_imagUnitClass`, `MonotoneOperator.finiteClassSRG_classComp_imagUnitClass`
- `MonotoneOperator.cardioidSet`, `MonotoneOperator.cardioidSet_eq_polar_univ`, `MonotoneOperator.mem_cardioidSet_iff_norm_sq`, `MonotoneOperator.finiteClassSRG_classComp_averagedClass_half`, `MonotoneOperator.classSRG_classComp_averagedClass_half`, `MonotoneOperator.classComp_averagedClass_half_ssubset_two_thirds`

**Literature-linked results**

- *theorem, close match* — Chord property implications, sharpness without arc property, and exact cardioid SRG strictly refining the 2/3-averaged bound for composed firmly nonexpansive operators. (6 declarations; Ryu, Hannah & Yin 2021)

**Sources**: [Ryu, Hannah & Yin 2021](https://doi.org/10.1007/s10107-021-01639-w), *Scaled relative graphs: nonexpansive operators via 2D Euclidean geometry*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Scaled Relative Graphs for Davis–Yin Three-Operator Splitting

`PaperLib.Optimization.ScaledRelativeGraph.DavisYinSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ScaledRelativeGraph/DavisYinSplitting.lean) · 14 public theorems · 7 definitions · 1,015 lines

Formalizes the relaxed and set-valued Davis–Yin splitting (DYS) operators `MonotoneOperator.relaxedDavisYinOp` and `MonotoneOperator.setDavisYinOp`, the DYS SRG polynomial symbol `MonotoneOperator.dysSymbol` and symbol set `MonotoneOperator.dysSymbolSet`, and the sharp three-disk DYS Lipschitz bound `MonotoneOperator.srg_davisYinClass_lipschitz_eq_sup_norm` (requiring both `classResolvent α 𝒜` and `𝒞` to have closed-disk finite SRGs, while allowing `ℬ` to be any SRG-full monotone class).

**Main declarations**

- `MonotoneOperator.relaxedDavisYinOp`, `MonotoneOperator.relaxedDavisYinOp_one`
- `MonotoneOperator.setDavisYinOp`, `MonotoneOperator.setDavisYinOp_eq_singleton_relaxedDavisYinOp`
- `MonotoneOperator.isAtMostSingleValued_setDavisYinOp`
- `MonotoneOperator.dysSymbol`, `MonotoneOperator.dysSymbolSet`
- `MonotoneOperator.srg_davisYinClass_lipschitz_le_sup_norm`
- `MonotoneOperator.srg_davisYinClass_lipschitz_eq_sup_norm`

**Literature-linked results**

- *theorem, close match* — Single-valuedness of set-valued Davis-Yin splitting and exact equality between the sharp Lipschitz constant and supremum modulus over the SRG symbol set. (4 declarations; Ryu, Hannah & Yin 2021)

**Sources**: [Davis & Yin 2017](https://doi.org/10.1007/s11228-017-0421-z), *A Three-Operator Splitting Scheme and its Optimization Applications*; [Ryu, Hannah & Yin 2021](https://doi.org/10.1007/s10107-021-01639-w), *Scaled relative graphs: nonexpansive operators via 2D Euclidean geometry*


### SRG Minkowski Arithmetic, Completions, and Restricted-Domain Calculus

`PaperLib.Optimization.ScaledRelativeGraph.Minkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ScaledRelativeGraph/Minkowski.lean) · 159 public theorems · 36 definitions · 1,475 lines

Extended-complex Minkowski arithmetic (`OnePoint.extAdd`, `OnePoint.extMul`, `OnePoint.addSet`, `OnePoint.mulSet`), extended metric and SRG radius (`OnePoint.extDist`, `OnePoint.setDist`, `OnePoint.srgRadius`), complex chords and arc/chord completions (`Complex.chordSeg`, `Complex.chordCompletion`, `Complex.rightArcCompletion`, `Complex.leftArcCompletion`, `Complex.improvedSum`, `Complex.improvedProd`, `OnePoint.chordCompletionSet`, `OnePoint.rightArcCompletionSet`, `OnePoint.leftArcCompletionSet`, `OnePoint.improvedSumSet`, `OnePoint.improvedProdSet`), restricted-domain operator calculus (`MonotoneOperator.srgOn`, `MonotoneOperator.sgOn`) including the Ryu–Hannah–Yin sum and composition rules, incremental and non-incremental gain-radius identities, and sharpness witnesses on `EuclideanSpace`.

**Public declarations** (extracted from source; the module docstring lists none)

`extAdd`, `extAdd_def`, `extAdd_coe`, `extAdd_infty_left`, `extAdd_infty_right`, `extAdd_comm`, `extAdd_assoc`, `extAdd_eq_infty_iff`, `extMul`, `extMul_def`, `extMul_coe`, `extMul_infty_left`, `extMul_infty_right`, `extMul_comm`, `extMul_assoc`, `extMul_eq_infty_iff`, `extInv_extMul`, `extInv_extMul_zero_infty_ne`, `addSet`, `addSet_def`, `mem_addSet_iff`, `addSet_empty_right`, `infty_mem_addSet_iff`, `coe_mem_addSet_iff`, `mulSet`, `mulSet_def`, `mem_mulSet_iff`, `infty_mem_mulSet_iff`, `coe_mem_mulSet_iff`, `extDist`, `extDist_def`, `extDist_infty_infty`, `extDist_infty_coe`, `extDist_coe_infty`, `extDist_coe_coe`, `extDist_comm`, `extDist_triangle`, `setDist`, `setDist_def`, `le_setDist_iff` …

**Literature-linked results**

- *theorem, close match* — Exact identification of SRG radius with incremental/non-incremental L_2 gain and 3D sharpness counterexamples without chord or arc properties. (6 declarations; Ryu, Hannah & Yin 2021)

**Sources**: [Ryu, Hannah & Yin 2021](https://doi.org/10.1007/s10107-021-01639-w), *Scaled relative graphs: nonexpansive operators via 2D Euclidean geometry*


### Pre-Scalar Multiplication, Complex Realizations, and Homogeneous SRG Representations

`PaperLib.Optimization.ScaledRelativeGraph.Representations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ScaledRelativeGraph/Representations.lean) · 43 public theorems · 11 definitions · 602 lines

Pre-scalar multiplication on operator classes, 2D complex-multiplication and origin-supported infinity realizations, and the nonnegative-homogeneous representation criterion for SRG-fullness.

**Main declarations**

- `MonotoneOperator.srg_compSmulOp`, `MonotoneOperator.finiteSRG_compSmulOp`, `MonotoneOperator.classCompSmul`, `MonotoneOperator.classSRG_classCompSmul`, `MonotoneOperator.IsSRGFull.classCompSmul`, `MonotoneOperator.hasLeftArcProperty_iff_hasRightArcProperty_classCompSmul_neg`
- `MonotoneOperator.complexMulOp`, `MonotoneOperator.inftyOriginOp`, `MonotoneOperator.srg_complexMulOp`, `MonotoneOperator.finiteSRG_complexMulOp`, `MonotoneOperator.srg_inftyOriginOp`, `MonotoneOperator.opAdd_complexMulOp`, `MonotoneOperator.opComp_complexMulOp`, `MonotoneOperator.complexMulOpULift`
- `MonotoneOperator.IsNonnegHomogeneous3`, `MonotoneOperator.RepresentsClass`, `MonotoneOperator.isSRGFull_of_representsClass`, `MonotoneOperator.RepresentsClass.inter_max`, `MonotoneOperator.not_isSRGFull_monotoneClass_union_neg`, `MonotoneOperator.not_representsClass_min_monotoneClass_union_neg`

**Literature-linked results**

- *theorem, close match* — SRG-fullness criterion via nonnegative-homogeneous inequality representations verified for monotone, strongly monotone, cocoercive, Lipschitz, and averaged classes. (7 declarations; Ryu, Hannah & Yin 2021)

**Sources**: [Ryu, Hannah & Yin 2021](https://doi.org/10.1007/s10107-021-01639-w), *Scaled relative graphs: nonexpansive operators via 2D Euclidean geometry*


### Scaled Relative Graphs of Convex Subdifferential Classes

`PaperLib.Optimization.ScaledRelativeGraph.Subdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ScaledRelativeGraph/Subdifferential.lean) · 64 public theorems · 9 definitions · 1,436 lines

Scaled Relative Graph (SRG) theory for subdifferentials of proper, convex, lower-semicontinuous functionals (`VariationalAnalysis.InGamma0`) across real Hilbert spaces (`HilbertOperator.{u}`):

1. **Subdifferential operator classes**: `convexSubdiffClass` ($\partial \mathcal{F}_{0, \infty}$), `stronglyConvexSubdiffClass` ($\partial \mathcal{F}_{\mu, \infty}$), `smoothConvexSubdiffClass` ($\partial \mathcal{F}_{0, L}$), and `stronglyConvexSmoothSubdiffClass` ($\partial \mathcal{F}_{\mu, L}$), with inclusions into maximal monotone, monotone, strongly monotone, cocoercive, and Lipschitz operator classes.
2. **Algebraic class identities and Baillon–Haddad duality**: Fenchel–Moreau inversion, identity-shift decompositions, Moreau's proximal resolvent identity, Rockafellar–Brezis intersection decomposition, and the two-way Baillon–Haddad cocoercivity equivalence.
3. **Exact Scaled Relative Graphs**: exact extended-complex and finite SRG formulas for all four subdifferential classes via $f(x_1, x_2) = |x_1|$ on $\mathbb{R}^2$ and class transformations.
4. **Symmetry of linear subdifferentials and non-SRG-fullness**: self-adjointness of continuous linear subdifferentials, skew-symmetric planar rotation witnesses, and refutation of `IsSRGFull` for all four subdifferential classes.
5. **Strict SRG containment and class hierarchy**: strict containment $\mathcal{G}(\partial \mathcal{F}_{\mu, \infty} \cap \partial \mathcal{F}_{0, L}) \subsetneq \mathcal{G}(\partial \mathcal{F}_{\mu, \infty}) \cap \mathcal{G}(\partial \mathcal{F}_{0, L})$ for $0 < \mu < L$, equality at $\mu = 0$, strict class inclusions, and sharp quadratic moduli.

**Main declarations**

- `MonotoneOperator.convexSubdiffClass`, `MonotoneOperator.stronglyConvexSubdiffClass`, `MonotoneOperator.smoothConvexSubdiffClass`, `MonotoneOperator.stronglyConvexSmoothSubdiffClass`
- `MonotoneOperator.isStronglySmoothWith_iff_isSetCocoercive_subdifferential`, `MonotoneOperator.classInv_convexSubdiffClass`, `MonotoneOperator.stronglyConvexSubdiffClass_eq_classShiftId`, `MonotoneOperator.smoothConvexSubdiffClass_eq_classInv`, `MonotoneOperator.stronglyConvexSmoothSubdiffClass_eq_classShiftId`, `MonotoneOperator.stronglyConvexSmoothSubdiffClass_eq_inter`, `MonotoneOperator.classResolvent_convexSubdiffClass`
- `MonotoneOperator.classSRG_convexSubdiffClass`, `MonotoneOperator.classSRG_stronglyConvexSubdiffClass`, `MonotoneOperator.classSRG_smoothConvexSubdiffClass`, `MonotoneOperator.classSRG_stronglyConvexSmoothSubdiffClass`
- `MonotoneOperator.inner_apply_eq_of_ofFun_eq_subdifferential`, `MonotoneOperator.exists_linear_srg_subset_notMem_convexSubdiffClass`, `MonotoneOperator.exists_linear_srg_subset_notMem_stronglyConvexSmoothSubdiffClass`, `MonotoneOperator.not_isSRGFull_convexSubdiffClass`, `MonotoneOperator.not_isSRGFull_stronglyConvexSubdiffClass`, `MonotoneOperator.not_isSRGFull_smoothConvexSubdiffClass`, `MonotoneOperator.not_isSRGFull_stronglyConvexSmoothSubdiffClass`
- `MonotoneOperator.classSRG_stronglyConvexSmoothSubdiffClass_ssubset_inter`, `MonotoneOperator.classSRG_inter_subdiffClass_ssubset_inter_classSRG`, `MonotoneOperator.exists_mem_stronglyConvexSmoothSubdiffClass_sharp_moduli`

**Literature-linked results**

- *theorem, close match* — Strict inclusions separating convex subdifferential classes from general monotone, strongly monotone, and cocoercive operator classes. (5 declarations; Ryu, Hannah & Yin 2021)

**Sources**: [Ryu, Hannah & Yin 2021](https://doi.org/10.1007/s10107-021-01639-w), *Scaled relative graphs: nonexpansive operators via 2D Euclidean geometry*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Scaled Relative Graphs of Convex Subdifferential Classes

`PaperLib.Optimization.ScaledRelativeGraph.SubdifferentialClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ScaledRelativeGraph/SubdifferentialClass.lean) · 23 public theorems · 5 definitions · 862 lines

Characterizations of the subdifferential operator classes `∂ℱ_{μ, L}` (`subdiffClass μ L`), their SRG-full hulls `srgHull (subdiffClass μ L)`, their exact scaled relative graphs and resolvent SRGs, the right-arc property of the SRG-full hulls, and the non-SRG-fullness of `subdiffClass μ L`.

**Main declarations**

- `MonotoneOperator.subdiffClass`: class of subdifferentials `∂f` (`IsSmoothStronglyConvex μ L`).
- `MonotoneOperator.srgHull`: smallest SRG-full class containing a given operator class `𝒜`.
- `MonotoneOperator.classSRG_subdiffClass_top` / `finiteClassSRG_subdiffClass_top`: exact SRG of `∂ℱ_{μ, ∞}`.
- `MonotoneOperator.classSRG_subdiffClass_coe` / `finiteClassSRG_subdiffClass_coe`: exact SRG of `∂ℱ_{μ, L₀}`.
- `MonotoneOperator.classSRG_classResolvent_subdiffClass_top` / `_coe`: resolvent SRG formulas.
- `MonotoneOperator.hasRightArcProperty_srgHull_subdiffClass`: right-arc property of the SRG hull.
- `MonotoneOperator.not_isSRGFull_subdiffClass`: `∂ℱ_{μ, L}` is not SRG-full for `0 ≤ μ < L`.

**Literature-linked results**

- *theorem, close match* — Exact class and resolvent SRGs of (mu, L)-convex subdifferentials, right-arc property of their SRG-full hulls, and non-SRG-fullness of the subdifferential class itself. (6 declarations; Ryu, Hannah & Yin 2021)

**Sources**: [Ryu, Hannah & Yin 2021](https://doi.org/10.1007/s10107-021-01639-w), *Scaled relative graphs: nonexpansive operators via 2D Euclidean geometry*


