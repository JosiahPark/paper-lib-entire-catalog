# Bridgeland Stability

Area `PaperLib.AlgebraicGeometry.BridgelandStability` of DeepMind's PaperLib: 10 modules, 389 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdmissibleHeart` | 15 | Admissible Hearts and Induced Bounded `t`-Structures |
| `BoundedHeart` | 28 | Bounded `t`-Structures, Abelian Harder–Narasimhan Chains, and Heart `K₀` Isomorphism |
| `CoveringGroup` | 84 | The Universal Cover of `GL⁺(2, ℝ)` and Symmetry Action on Bridgeland Stability Conditions |
| `FiniteLengthStability` | 7 | Finite-Length Harder–Narasimhan Existence and Induced Bridgeland Stability Conditions |
| `IkedaMassGrowth` | 36 | Ikeda's Mass Growth, Connected-Component Invariance, and Shifting Numbers via Stability |
| `Induced` | 44 | Induced Bridgeland Stability Conditions, Generalized Metric, and Invariant Loci |
| `MassGrowth` | 24 | Weighted Bridgeland Mass, Semistable Charge Floors, and Ikeda's Mass–Complexity Bound |
| `RotationQuasimorphism` | 52 | Poincaré Translation Quasimorphism on the Universal Cover of `GL⁺(2, ℝ)` |
| `SupportWallCrossing` | 36 | Harder–Narasimhan Uniqueness, Bridgeland Mass, Quadratic Support, and Marginal Walls |
| `Tilting` | 63 | Torsion Decompositions, Happel–Reiten–Smalø Tilting, and Polishchuk's Involution |

### Admissible Hearts and Induced Bounded `t`-Structures

`PaperLib.AlgebraicGeometry.BridgelandStability.AdmissibleHeart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/AdmissibleHeart.lean) · 15 public theorems · 13 definitions · 995 lines

This module develops the theory of triangulated extension closure, abelian subobject and quotient closure under full exact functors, `F`-admissible hearts, nested bounded `t`-structure rigidity, and induced bounded `t`-structures. Finite-length Harder–Narasimhan existence and induced Bridgeland pre-stability conditions are developed in `PaperLib.AlgebraicGeometry.BridgelandStability.FiniteLengthStability`.

**Main declarations**

- `CategoryTheory.ObjectProperty.ExtClosureMem`, `CategoryTheory.ObjectProperty.extClosure`, `CategoryTheory.ObjectProperty.extClosure_def`, `CategoryTheory.ObjectProperty.le_extClosure`, `CategoryTheory.ObjectProperty.extClosure_le_iff`: inductive triangulated extension closure `⟨P⟩` and its universal property.
- `CategoryTheory.Functor.essImage_isClosedUnderSubobjects_of_hasFiniteFiltration`, `CategoryTheory.Functor.essImage_isClosedUnderQuotients_of_hasFiniteFiltration`: abelian subobject and quotient closure of the essential image of a full exact functor whose essential image generates the target by finite extensions.
- `CategoryTheory.Triangulated.TStructure.IsFunctorAdmissible`, `CategoryTheory.Triangulated.TStructure.isFunctorAdmissible_def`, `CategoryTheory.Triangulated.TStructure.isFunctorAdmissible_iff`, `CategoryTheory.Triangulated.TStructure.eq_of_isBounded_of_heart_le`, `CategoryTheory.Triangulated.TStructure.exists_induced_of_isFunctorAdmissible`: `F`-admissible hearts, Macrì's nested bounded heart equality, and existence of the induced bounded `t`-structure with heart `⟨F(t.heart)⟩`.
- `CategoryTheory.Triangulated.isFunctorAdmissible_id_boundedDerivedRat`, `CategoryTheory.Triangulated.not_isFunctorAdmissible_id_derivedCategoryRat`, `CategoryTheory.Triangulated.not_isFunctorAdmissible_addShift_boundedDerivedRat`: concrete positive and negative witnesses on `DerivedCategory.Bounded (FGModuleCat.{0} ℚ)` and `DerivedCategory (ModuleCat.{0} ℚ)`.

**Literature-linked results**

- *theorem, close match* — Subobject and quotient closure of essential images under finite filtrations, rigidity of nested bounded t-structures, and existence of induced bounded t-structures on F-admissible hearts. (10 declarations; Polishchuk 2007)

**Sources**: [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Polishchuk 2007](https://doi.org/10.17323/1609-4514-2007-7-1-109-134), *Constant Families of t-Structures on Derived Categories of Coherent Sheaves*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Bounded `t`-Structures, Abelian Harder–Narasimhan Chains, and Heart `K₀` Isomorphism

`PaperLib.AlgebraicGeometry.BridgelandStability.BoundedHeart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/BoundedHeart.lean) · 28 public theorems · 13 definitions · 652 lines

Bounded `t`-structures (`TStructure.IsBounded`), quotient criteria and phase Hom-orthogonality for abelian stability functions (`AbelianStabilityFunction`), abelian Harder–Narasimhan chains (`AbelianHarderNarasimhanChain`), and the homological Euler-characteristic Grothendieck group isomorphism `K₀(t.heart) ≃+ K₀(D)` (`TStructure.heartK0Equiv`).

**Main declarations**

- `CategoryTheory.instObjectPropertyEssentiallySmallOfEssentiallySmall`, `CategoryTheory.Triangulated.TStructure.IsBounded`, `CategoryTheory.Triangulated.TStructure.isBounded_iff_forall`, `CategoryTheory.Triangulated.TStructure.not_isBounded_derivedCategory_rat`, `CategoryTheory.Triangulated.Slicing.instIsBoundedTStructure`.
- `CategoryTheory.isZSemistable_iff_epi`, `CategoryTheory.isZStable_iff_epi`, `CategoryTheory.IsZSemistable.hom_eq_zero`, `CategoryTheory.IsZStable.isIso_of_ne_zero`, `CategoryTheory.AbelianHarderNarasimhanChain`, `CategoryTheory.AbelianStabilityFunction.HasHarderNarasimhan`, `CategoryTheory.AbelianStabilityFunction.topPhase`, `CategoryTheory.AbelianStabilityFunction.botPhase`.
- `CategoryTheory.Triangulated.TStructure.of_heart_shortExact`, `CategoryTheory.Triangulated.TStructure.heartToTriangulatedK0`, `CategoryTheory.Triangulated.TStructure.sum_negOnePow_of_heartCohomology_of_distTriang`, `CategoryTheory.Triangulated.TStructure.triangulatedToHeartK0`, `CategoryTheory.Triangulated.TStructure.heartK0Equiv`, `CategoryTheory.Triangulated.TStructure.of_eq_sum_heartCohomology`.

**Literature-linked results**

- *theorem, close match* — Non-degeneracy of bounded t-structures, quotient characterizations and Schur/Hom-orthogonality lemmas for semistable and stable objects, and alternating-sum heart cohomology decomposition in K_0. (7 declarations; Bridgeland 2007)

**Sources**: [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Macrì & Schmidt 2017](https://doi.org/10.1007/978-3-319-59486-6_5), *Lectures on Bridgeland Stability*


### The Universal Cover of `GL⁺(2, ℝ)` and Symmetry Action on Bridgeland Stability Conditions

`PaperLib.AlgebraicGeometry.BridgelandStability.CoveringGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/CoveringGroup.lean) · 84 public theorems · 12 definitions · 1,038 lines

Because central charges take values in `ℂ ≅ ℝ²` while semistable phases are lifted from `S¹` to `ℝ`, orientation-preserving `ℝ`-linear automorphisms of `ℂ` act on Bridgeland slicings and pre-stability conditions through the universal covering group `Complex.UniversalCoverGL2Pos`.

**Main declarations**

- `Complex.realDet`, `Complex.UniversalCoverGL2Pos`: real orientation determinant of an `ℝ`-linear endomorphism of `ℂ` (`LinearMap.det T = realDet T`), universal cover pairs `(linEquiv, phaseMap)` with unit shift periodicity and positive ray compatibility, automatic orientation positivity, continuity, order-isomorphism (`phaseOrderIso`), homeomorphism (`phaseHomeomorph`), and `Group` structure.
- `Complex.UniversalCoverGL2Pos.scaledRotate`, `Complex.UniversalCoverGL2Pos.rotate`, `Complex.UniversalCoverGL2Pos.deck`, `Complex.UniversalCoverGL2Pos.ofUpperHalfPlanePreserving`, `Complex.UniversalCoverGL2Pos.shear`: scaled rotations, pure rotations, central deck transformations, upper-half-plane lifts, B-field upper-triangular shears, and the central short exact sequence `0 → ℤ → UniversalCoverGL2Pos → GL⁺(2, ℝ) → 1`.
- `CategoryTheory.Triangulated.Slicing.instMulActionUniversalCoverGL2Pos`, `CategoryTheory.Triangulated.BridgelandPreStability.instMulActionUniversalCoverGL2Pos`, `CategoryTheory.Triangulated.BridgelandPreStability.actRight`: group actions on slicings and pre-stability conditions, phase equivariance, metric displacement and rotation isometry bounds, compatibility with `Slicing.translate` and `BridgelandPreStability.shiftScale`, invariance of `BridgelandPreStability.HasSupportProperty`, and concrete non-commutativity, B-field shear, and deck separation witnesses on `DerivedCategory.Bounded (FGModuleCat.{0} ℚ)`.

**Literature-linked results**

- *theorem, close match* — Orientation determinant positivity, right-action laws on Bridgeland pre-stability conditions, compatibility of integer rotations with shifts, and invariance of the support property under GL~^+(2, R). (8 declarations; Bridgeland 2007)

**Sources**: [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Macrì 2007](https://doi.org/10.4310/mrl.2007.v14.n4.a10), *Stability conditions on curves*


### Finite-Length Harder–Narasimhan Existence and Induced Bridgeland Stability Conditions

`PaperLib.AlgebraicGeometry.BridgelandStability.FiniteLengthStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/FiniteLengthStability.lean) · 7 public theorems · 1 definitions · 857 lines

This module proves Bridgeland's finite-length Harder–Narasimhan theorem for abelian stability functions and the induced pre-stability theorem for `F`-admissible hearts, building on the induced bounded `t`-structure construction in `PaperLib.AlgebraicGeometry.BridgelandStability.AdmissibleHeart` and the exact-functor pullback theory in `PaperLib.AlgebraicGeometry.BridgelandStability.Induced`.

**Main declarations**

- `CategoryTheory.AbelianStabilityFunction.hasHarderNarasimhan_of_isFiniteLength`: Bridgeland's Harder–Narasimhan theorem for every stability function on a finite-length abelian category.
- `CategoryTheory.Triangulated.BridgelandPreStability.bijective_triangulatedK0_map_of_admissible`, `CategoryTheory.Triangulated.BridgelandPreStability.exists_induced_of_isFunctorAdmissible`: bijectivity of `TriangulatedK0.map F` via Quillen dévissage and existence of the induced Bridgeland pre-stability condition `σ'` satisfying `F⁻¹ σ' = σ`.
- `CategoryTheory.isFiniteLengthObject_fgRat`, `CategoryTheory.hasHarderNarasimhan_of_fgRat`, `CategoryTheory.isFiniteLengthObject_boolGradedRat`, `CategoryTheory.Triangulated.exists_induced_id_boolGradedDerivedRat`: concrete nontrivial witnesses on `FGModuleCat.{0} ℚ`, `GradedObject Bool (FGModuleCat.{0} ℚ)`, and `DerivedCategory.Bounded (GradedObject Bool (FGModuleCat.{0} ℚ))`.

**Literature-linked results**

- *theorem, close match* — Bridgeland's finite-length Harder-Narasimhan existence theorem, K_0 bijection and induced pre-stability theorem for functor-admissible hearts, and finite-dimensional rational vector space witnesses. (7 declarations; Bridgeland 2007)

**Sources**: [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Macrì & Schmidt 2017](https://doi.org/10.1007/978-3-319-59486-6_5), *Lectures on Bridgeland Stability*


### Ikeda's Mass Growth, Connected-Component Invariance, and Shifting Numbers via Stability

`PaperLib.AlgebraicGeometry.BridgelandStability.IkedaMassGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/IkedaMassGrowth.lean) · 36 public theorems · 4 definitions · 1,486 lines

Flags: 1 formalization caveat

This module defines Ikeda's mass growth function $h_{\sigma, t}(F)$ for an endofunctor $F$ of a triangulated category equipped with a Bridgeland pre-stability condition $\sigma$, proves Ikeda's mass–entropy theorem (generator attainment on split generators, the upper bound $h_{\sigma, t}(F) \le h_t(F) < \infty$, and local constancy / connected-component invariance on `BridgelandStabilitySpace`), and proves the Fan–Filip theorem computing upper and lower shifting numbers from Harder–Narasimhan extremal phases and asymptotic slopes of mass growth.

**Main declarations**

- `CategoryTheory.Triangulated.BridgelandPreStability.massGrowthObj`, `massGrowthObj_def`, `massGrowthSup`, `massGrowthSup_def`, `massGrowth`, `massGrowth_def`, `massGrowthObj_zero_obj`, `massGrowthObj_congr`, `massGrowthObj_shift`, `massGrowthObj_le_massGrowthSup`: object-wise and global mass growth and basic invariance API.
- `CategoryTheory.Triangulated.BridgelandPreStability.massGrowthSup_eq_massGrowthObj`, `massGrowthSup_lt_top`, `massGrowthSup_ne_bot`, `massGrowth_coe_eq_massGrowthSup`, `massGrowth_zero_nonneg`, `massGrowthSup_le_categoricalEntropy`, `massGrowth_le_categoricalEntropy`: Ikeda's generator-attainment theorem, finiteness under a semistable charge floor, and Ikeda's mass–entropy bound $h_{\sigma, t}(F) \le h_t(F)$.
- `CategoryTheory.Triangulated.BridgelandStabilitySpace.weightedMass_le_of_slicing_edist_le`, `isLocallyConstant_massGrowthObj`, `isLocallyConstant_massGrowthSup`, `massGrowthObj_eq_of_mem_connectedComponent`, `massGrowthSup_eq_of_mem_connectedComponent`, `massGrowth_eq_of_mem_connectedComponent`: uniform mass comparison on slicing-metric balls and connected-component invariance of mass growth on `BridgelandStabilitySpace`.
- `CategoryTheory.Triangulated.BridgelandPreStability.extTopShift_le_topPhase_sub_botPhase`, `botPhase_sub_topPhase_serre_le_extBotShift`, `tendsto_topPhase_div_upperShiftingNumber`, `tendsto_topPhase_sub_div_upperShiftingNumber`, `tendsto_massGrowth_div_atTop_upperShiftingNumber`, `mul_upperShiftingNumber_le_massGrowth`, `massGrowth_le_zero_add_mul_upperShiftingNumber`, `tendsto_botPhase_div_lowerShiftingNumber`, `tendsto_botPhase_sub_div_lowerShiftingNumber`, `tendsto_massGrowth_div_atBot_lowerShiftingNumber`, `mul_lowerShiftingNumber_le_massGrowth`, `massGrowth_le_zero_add_mul_lowerShiftingNumber`: Fan–Filip shifting numbers via stability conditions and linear mass-growth envelopes.
- `massGrowthSup_shiftFunctor`, `massGrowth_shiftFunctor`, `massGrowthSup_shiftFunctor_boundedDerivedRat`, `massGrowth_shiftFunctor_boundedDerivedRat`: exact evaluation on shift functors and concrete `[Nontrivial]` witnesses on `DerivedCategory.Bounded (FGModuleCat.{0} ℚ)`.

**Literature-linked results**

- *theorem, close match* — Split-generator attainment of mass growth, asymptotic shifting-number formulas from extremal phases and t -> -∞ limits, and exact computation on shift functors. (10 declarations; Dimitrov, Haiden, Katzarkov & Kontsevich 2014)

**Sources**: [Dimitrov, Haiden, Katzarkov & Kontsevich 2014](https://doi.org/10.1090/conm/621/12421), *Dynamical Systems and Categories*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Macrì & Schmidt 2017](https://doi.org/10.1007/978-3-319-59486-6_5), *Lectures on Bridgeland Stability*


### Induced Bridgeland Stability Conditions, Generalized Metric, and Invariant Loci

`PaperLib.AlgebraicGeometry.BridgelandStability.Induced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/Induced.lean) · 44 public theorems · 13 definitions · 1,097 lines

This module develops the theory of pullback Bridgeland pre-stability conditions along exact functors together with Bridgeland's generalized metric on `BridgelandPreStability D`, Polishchuk's pullback criterion, and exact autoequivalence invariant loci.

**Main declarations**

- `CategoryTheory.Triangulated.BridgelandPreStability.edist`, `CategoryTheory.Triangulated.BridgelandPreStability.instEMetricSpace`, `CategoryTheory.Triangulated.BridgelandPreStability.edist_def`, `CategoryTheory.Triangulated.BridgelandPreStability.slicing_edist_le_edist`, `CategoryTheory.Triangulated.BridgelandPreStability.abs_log_mass_div_le_edist`, `CategoryTheory.Triangulated.BridgelandPreStability.eq_of_edist_eq_zero`: Bridgeland's generalized metric on `BridgelandPreStability D`.
- `CategoryTheory.Functor.SatisfiesInd`, `CategoryTheory.Triangulated.Slicing.pullbackSlice`, `CategoryTheory.Triangulated.BridgelandPreStability.InPullbackDomain`, `CategoryTheory.Triangulated.BridgelandPreStability.pullback`, `CategoryTheory.Triangulated.BridgelandPreStability.pullback_actRight`, `CategoryTheory.Triangulated.BridgelandPreStability.edist_pullback_le`, `CategoryTheory.Triangulated.BridgelandPreStability.continuous_pullback`, `CategoryTheory.Triangulated.BridgelandPreStability.inPullbackDomain_of_exists_cutoff_triangle`, `CategoryTheory.Triangulated.BridgelandPreStability.isClosed_inPullbackDomain`: condition `(Ind)`, exact-functor pullback `F⁻¹ σ'`, `GL̃⁺(2, ℝ)` equivariance, 1-Lipschitz continuity, Polishchuk's pullback criterion, and closedness of the pullback domain `Dom(F⁻¹)`.
- `CategoryTheory.Triangulated.Slicing.mapEquiv`, `CategoryTheory.Triangulated.BridgelandPreStability.mapEquiv`, `CategoryTheory.Triangulated.BridgelandPreStability.edist_mapEquiv`, `CategoryTheory.Triangulated.BridgelandPreStability.isometry_mapEquiv`, `CategoryTheory.Triangulated.BridgelandPreStability.invariantStabilitySet`, `CategoryTheory.Triangulated.BridgelandPreStability.isClosed_invariantStabilitySet`, `CategoryTheory.Triangulated.BridgelandPreStability.homeomorphInvariantOfLocalHomeomorph`: exact autoequivalence isometric action, closed invariant locus `Γ_G`, and local-homeomorphism restriction on `d < 1 / 2` balls.

**Literature-linked results**

- *theorem, close match* — Extended metric axioms and log-mass distortion inequality for Bridgeland's generalized metric, isometric action of exact autoequivalences, and closedness of invariant stability loci. (8 declarations; Bridgeland 2007)

**Sources**: [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Polishchuk 2007](https://doi.org/10.17323/1609-4514-2007-7-1-109-134), *Constant Families of t-Structures on Derived Categories of Coherent Sheaves*; [Macrì 2007](https://doi.org/10.4310/mrl.2007.v14.n4.a10), *Stability conditions on curves*


### Weighted Bridgeland Mass, Semistable Charge Floors, and Ikeda's Mass–Complexity Bound

`PaperLib.AlgebraicGeometry.BridgelandStability.MassGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/MassGrowth.lean) · 24 public theorems · 8 definitions · 1,365 lines

This module develops the $t$-weighted Bridgeland mass $m_{\sigma, t}(E)$ on pretriangulated and triangulated categories, semistable charge floors (including their automatic derivation from the support property over a discrete charge lattice), distinguished-triangle subadditivity (Ikeda's triangle inequality via the integral representation of the heart profile), biproduct additivity, and Ikeda's mass–complexity comparison inequality.

**Main declarations**

- `CategoryTheory.Triangulated.BridgelandPreStability.weightedMass`, `weightedMass_def`, `weightedMass_zero_param`, `weightedMass_nonneg`, `weightedMass_eq_zero_iff`, `weightedMass_pos_iff`, `weightedMass_eq_sum_tower`, `weightedMass_congr`, `weightedMass_shift`, `weightedMass_of_slice`: $t$-weighted Bridgeland mass and its basic API.
- `CategoryTheory.Triangulated.BridgelandPreStability.HasSemistableChargeFloor`, `hasSemistableChargeFloor_def`, `hasSemistableChargeFloor_iff`, `HasSupportProperty.hasSemistableChargeFloor_of_norm_lowerBound`, `HasSupportProperty.hasSemistableChargeFloor_of_discreteSubgroup`, `BridgelandStabilitySpace.hasSemistableChargeFloor_of_discreteSubgroup`: uniform lower bounds on semistable central charge magnitudes and their derivation from the support property.
- `weightedMass_le_mass_mul_exp_topPhase`, `weightedMass_le_mass_mul_exp_botPhase`, `mul_exp_topPhase_le_weightedMass`, `mul_exp_botPhase_le_weightedMass`: extremal-phase mass envelopes.
- `weightedMass_triangle_le`, `weightedMass_biprod`, `weightedMass_le_biprod_left`, `weightedMass_le_complexity_mul`: distinguished-triangle subadditivity, biproduct additivity, and Ikeda's mass–complexity inequality.
- `hasSemistableChargeFloor_boundedDerivedRatPreStability`, `weightedMass_boundedDerivedRatLineObj_shift`: concrete `[Nontrivial]` witnesses on `DerivedCategory.Bounded (FGModuleCat.{0} ℚ)`.

**Literature-linked results**

- *theorem, close match* — Derivation of semistable charge floors from the support property on discrete charge lattices, Ikeda's distinguished-triangle subadditivity, biproduct additivity, and the mass-complexity comparison bound. (8 declarations; Ikeda 2020)

**Sources**: [Ikeda 2020](https://doi.org/10.1017/nmj.2020.9), *Mass growth of objects and categorical entropy*; [Dimitrov, Haiden, Katzarkov & Kontsevich 2014](https://doi.org/10.1090/conm/621/12421), *Dynamical Systems and Categories*


### Poincaré Translation Quasimorphism on the Universal Cover of `GL⁺(2, ℝ)`

`PaperLib.AlgebraicGeometry.BridgelandStability.RotationQuasimorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/RotationQuasimorphism.lean) · 52 public theorems · 4 definitions · 547 lines

The canonical homomorphism from the universal covering group `Complex.UniversalCoverGL2Pos` of $\mathrm{GL}^+(2, \mathbb{R})$ into the group `Units CircleDeg1Lift` of orientation-preserving degree-one lifts on $\mathbb{R}$, its compatibility with central extensions, the induced homogeneous translation quasimorphism `Complex.UniversalCoverGL2Pos.translationNumber`, and asymptotic phase growth along `Complex.UniversalCoverGL2Pos`-orbits of Bridgeland slicings.

**Main declarations**

- `Complex.UniversalCoverGL2Pos.toCircleDeg1Lift`, `Complex.UniversalCoverGL2Pos.toUnitsCircleDeg1Lift`, `Complex.UniversalCoverGL2Pos.toUnitsCircleDeg1Lift_eq_one_iff`: canonical group homomorphism $\widetilde{\mathrm{GL}}^+(2, \mathbb{R}) \to \mathrm{Homeo}^+_{\mathbb{Z}}(\mathbb{R})$ whose kernel consists precisely of positive scalar dilations `scaledRotate 0 c hc`.
- `Complex.UniversalCoverGL2Pos.deckHom`, `Complex.UniversalCoverGL2Pos.toUnitsCircleDeg1Lift_deck`, `Complex.UniversalCoverGL2Pos.toUnitAddCircleHomeo_toUnitsCircleDeg1Lift_eq_of_linEquiv_eq`, `Complex.UniversalCoverGL2Pos.toUnitAddCircleHomeo_toUnitsCircleDeg1Lift_eq_one_iff`: morphism of central extensions relating the short exact sequences `0 → ℤ → UniversalCoverGL2Pos → GL⁺(2, ℝ) → 1` and `0 → ℤ → Units CircleDeg1Lift → Homeo⁺(S¹) → 1`.
- `Complex.UniversalCoverGL2Pos.translationNumber`, `Complex.UniversalCoverGL2Pos.isHomogeneousQuasimorphism_translationNumber`, `Complex.UniversalCoverGL2Pos.abs_translationNumber_mul_sub_le_one`, `Complex.UniversalCoverGL2Pos.translationNumber_scaledRotate`, `Complex.UniversalCoverGL2Pos.translationNumber_rotate`, `Complex.UniversalCoverGL2Pos.translationNumber_deck`, `Complex.UniversalCoverGL2Pos.translationNumber_shear`, `Complex.UniversalCoverGL2Pos.translationNumber_eq_of_phaseMap_eq_add_int`, `Complex.UniversalCoverGL2Pos.tendsto_phaseMap_pow_div_translationNumber`, `Complex.UniversalCoverGL2Pos.exists_translationNumber_mul_ne_add`, `Complex.UniversalCoverGL2Pos.quasimorphismDefect_translationNumber_pos`: the induced homogeneous quasimorphism, exact evaluations, asymptotic phase growth, and a concrete non-homomorphism witness built from B-field shears and a quarter-turn rotation.
- `CategoryTheory.Triangulated.Slicing.tendsto_topPhase_pow_smul_div`, `CategoryTheory.Triangulated.Slicing.tendsto_botPhase_pow_smul_div`, `CategoryTheory.Triangulated.BridgelandPreStability.tendsto_topPhase_actRight_pow_div`, `CategoryTheory.Triangulated.BridgelandPreStability.tendsto_botPhase_actRight_pow_div`: asymptotic phase growth of Bridgeland slicings and pre-stability conditions under powers of `g : Complex.UniversalCoverGL2Pos`.

**Literature-linked results**

- *theorem, close match* — Non-additivity and positive defect of the Poincaré translation quasimorphism on GL~^+(2, R), and asymptotic linear phase growth along GL~^+(2, R)-orbits of Bridgeland slicings. (8 declarations; Barge & Ghys 1992)

**Sources**: [Ghys 2001](https://doi.org/10.5169/seals-65441), *Groups acting on the circle*; [Barge & Ghys 1992](https://doi.org/10.1007/bf01934324), *Cocycles d'Euler et de Maslov*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*


### Harder–Narasimhan Uniqueness, Bridgeland Mass, Quadratic Support, and Marginal Walls

`PaperLib.AlgebraicGeometry.BridgelandStability.SupportWallCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/SupportWallCrossing.lean) · 36 public theorems · 13 definitions · 904 lines

Full triangulated uniqueness of Harder–Narasimhan towers for a Bridgeland slicing, Bridgeland's mass functional and heart collinearity semistability criterion, the Kontsevich–Soibelman quadratic form equivalence for the norm support property, closedness and nowhere-denseness of determinant and marginal stability walls, bounded-mass finiteness of active discrete lattice classes, and the extended metric space `BridgelandStabilitySpace`.

**Main declarations**

- `CategoryTheory.Triangulated.Slicing.tower_length_eq`, `CategoryTheory.Triangulated.Slicing.tower_phase_eq`, `CategoryTheory.Triangulated.Slicing.tower_grade_nonempty_iso`, `CategoryTheory.Triangulated.Slicing.tower_obj_nonempty_iso`: full triangulated uniqueness of Harder–Narasimhan tower lengths, phases, graded semistable pieces, and filtration vertices.
- `CategoryTheory.Triangulated.BridgelandPreStability.mass`, `CategoryTheory.Triangulated.BridgelandPreStability.mass_eq_sum_tower`, `CategoryTheory.Triangulated.BridgelandPreStability.norm_charge_le_mass`, `CategoryTheory.Triangulated.BridgelandPreStability.mass_eq_norm_charge_iff_slice`: Bridgeland mass functional, triangle inequality, shift invariance, and heart collinearity semistability equivalence.
- `CategoryTheory.Triangulated.BridgelandPreStability.IsKSQuadraticSupport`, `CategoryTheory.Triangulated.BridgelandPreStability.hasSupportProperty_iff_exists_ksQuadratic`, `CategoryTheory.Triangulated.determinantWall`, `CategoryTheory.Triangulated.marginalWall`, `CategoryTheory.Triangulated.mem_marginalWall_iff_bridgelandPhase_eq`, `CategoryTheory.Triangulated.isClosed_determinantWall`, `CategoryTheory.Triangulated.interior_determinantWall_eq_empty`, `CategoryTheory.Triangulated.isNowhereDense_determinantWall`, `CategoryTheory.Triangulated.isNowhereDense_marginalWall`, `CategoryTheory.Triangulated.finite_active_bounded_mass`, `CategoryTheory.Triangulated.BridgelandStabilitySpace`: Kontsevich–Soibelman quadratic support equivalence, nowhere-dense walls of marginal stability, bounded-mass discrete lattice finiteness, and the extended metric space structure on `BridgelandStabilitySpace`.

**Literature-linked results**

- *theorem, close match* — Uniqueness of Harder-Narasimhan towers in a Bridgeland slicing, nonnegativity and strict triangle inequality for mass, nowhere-denseness of marginal stability walls, and quadratic-support witnesses. (10 declarations; Bridgeland 2008)

**Sources**: [Kontsevich & Soibelman 2008](https://doi.org/10.48550/arxiv.0811.2435), *Stability structures, motivic Donaldson-Thomas invariants and cluster transformations*; [Bridgeland 2008](https://doi.org/10.1215/s0012-7094-08-14122-5), *Stability conditions on K3 surfaces*; [Bayer, Macrì & Toda 2013](https://doi.org/10.1090/s1056-3911-2013-00617-7), *Bridgeland stability conditions on threefolds I: Bogomolov-Gieseker type inequalities*


### Torsion Decompositions, Happel–Reiten–Smalø Tilting, and Polishchuk's Involution

`PaperLib.AlgebraicGeometry.BridgelandStability.Tilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BridgelandStability/Tilting.lean) · 63 public theorems · 23 definitions · 1,122 lines

Short-exact torsion decompositions in abelian categories, Happel–Reiten–Smalø tilting of `t`-structures on triangulated categories, Polishchuk's involutive double-tilt theorem, and Bridgeland slicing phase-cut tilting.

**Main declarations**

- `CategoryTheory.Abelian.TorsionDecomposition`, `CategoryTheory.Abelian.HasTorsionDecomposition`, `CategoryTheory.Abelian.torsionTheory_iff_hom_eq_zero`, `CategoryTheory.Abelian.TorsionDecomposition.torsionMap`, `CategoryTheory.Abelian.TorsionDecomposition.torsionFreeMap`, `CategoryTheory.Abelian.TorsionDecomposition.torsionIso`, `CategoryTheory.Abelian.TorsionDecomposition.torsionFreeIso`.
- `CategoryTheory.Triangulated.TStructure.hrsLE`, `CategoryTheory.Triangulated.TStructure.hrsGE`, `CategoryTheory.Triangulated.TStructure.hrsTilt`, `CategoryTheory.Triangulated.TStructure.hrsTilt_minus`, `CategoryTheory.Triangulated.TStructure.hrsTilt_plus`, `CategoryTheory.Triangulated.TStructure.hrsTilt_bounded`, `CategoryTheory.Triangulated.TStructure.mem_hrsTilt_heart_iff`, `CategoryTheory.Triangulated.TStructure.hrsTiltHeartExtShortExact`.
- `CategoryTheory.Triangulated.TStructure.ext_of_le`, `CategoryTheory.Triangulated.TStructure.shift`, `CategoryTheory.Triangulated.TStructure.isNonDegenerate_shift`, `CategoryTheory.Triangulated.TStructure.tExact_shift`, `CategoryTheory.Triangulated.TStructure.hrsDualTorsion`, `CategoryTheory.Triangulated.TStructure.hrsDualTorsionFree`, `CategoryTheory.Triangulated.TStructure.hrsTilt_hrsDual`.
- `CategoryTheory.Triangulated.Slicing.heartTorsion`, `CategoryTheory.Triangulated.Slicing.heartTorsionFree`, `CategoryTheory.Triangulated.Slicing.hrsTilt_tStructure_zero`.
- `CategoryTheory.Abelian.torsionTheory_gradedBool_witness`, `CategoryTheory.Triangulated.Slicing.boundedDerivedAddCommGrpSlicing_tilt_witness`.

**Literature-linked results**

- *theorem, close match* — Characterization and functorial uniqueness of torsion decompositions, phase-cut torsion theory on a slicing heart, compatibility of HRS tilting with shifted slicing t-structures, and concrete tilting witnesses. (8 declarations; Polishchuk 2007)

**Sources**: [Happel, Reiten & Smalø 1996](https://doi.org/10.1090/memo/0575), *Tilting in abelian categories and quasitilted algebras*; [Polishchuk 2007](https://doi.org/10.17323/1609-4514-2007-7-1-109-134), *Constant Families of t-Structures on Derived Categories of Coherent Sheaves*; [Bridgeland 2008](https://doi.org/10.1215/s0012-7094-08-14122-5), *Stability conditions on K3 surfaces*


