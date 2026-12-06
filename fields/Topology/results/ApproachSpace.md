# Approach Space

Area `PaperLib.Topology.ApproachSpace` of DeepMind's PaperLib: 13 modules, 587 public theorems, 115 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adherence` | 47 | Adherence, Thickenings, and Characterizations of Approach Spaces |
| `Basic` | 47 | Lowen's Approach Spaces via Local Systems |
| `Category` | 22 | The Category of Approach Spaces |
| `ConvergenceApproach` | 46 | Convergence Approach Spaces, Pre-Approach Spaces, and Approach Spaces |
| `ConvergenceMetric` | 15 | Metric Approach Spaces and Hierarchy Separation Witnesses |
| `Defs` | 50 | Approach Spaces, Contractions, Lowen's Space `ℙ`, and Topological Embedding `ω` |
| `Metric` | 51 | Metric Completeness of Regular Functions, Metric Approach Spaces, and Compactness Index |
| `Pointfree` | 29 | Pointfree Convergence-Frame Representation of Convergence Approach Spaces |
| `Preconvergence` | 62 | Preconvergence, Convergence, Pre-Approach, and Approach Spaces |
| `Quantale` | 52 | The Unit-Interval Quantale, Filter Asymptotics, and Indicator Functions |
| `RegularFunctions` | 125 | Regular Functions, Saturation, and Specialization Metric on Approach Spaces |
| `Sobriety` | 34 | Sobriety of Approach Spaces |
| `UnitInterval` | 7 | The Canonical Approach Structure on the Unit Interval |

### Adherence, Thickenings, and Characterizations of Approach Spaces

`PaperLib.Topology.ApproachSpace.Adherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/Adherence.lean) · 47 public theorems · 6 definitions · 817 lines

This module develops quantitative adherence (`PreconvergenceApproachSpace.adherence`), principal adherence (`PreconvergenceApproachSpace.principalAdherence`), extended-real indicator functions (`PreconvergenceApproachSpace.indicator`), quantitative thickenings (`PreconvergenceApproachSpace.thickening`), adherence-diagonality (`PreconvergenceApproachSpace.IsAdherenceDiagonal`), and approach towers (`PreconvergenceApproachSpace.tower`), establishing the classical characterizations of precentered, centered, pre-approach, and approach spaces together with their bridges to the $\mathbf{Conv}$-reflection and $\mathbf{Conv}$-coreflection.

**Main declarations**

- `PreconvergenceApproachSpace.adherence`, `PreconvergenceApproachSpace.principalAdherence`: quantitative adherence $\alpha(\mathcal{F})(x)$ of a set family and principal adherence $a(A)(x)$ of a subset.
- `PreconvergenceApproachSpace.indicator`, `PreconvergenceApproachSpace.thickening`: $[0, \infty]$-valued indicator function $\chi_A$ and quantitative thickening $A^{(\varepsilon)}$.
- `PreconvergenceApproachSpace.isCentered_iff_principalAdherence_le_indicator`, `PreconvergenceApproachSpace.isCentered_iff_forall_subset_thickening`, `PreconvergenceApproachSpace.isCentered_iff_forall_subset_thickening_zero`, `PreconvergenceApproachSpace.isPrecentered_iff_subset_iUnion_thickening`: principal-adherence and thickening characterizations of centered and precentered spaces.
- `PreconvergenceApproachSpace.approach_eq_iSup_principalAdherence`, `PreconvergenceApproachSpace.adherence_filter_eq_iSup_principalAdherence`: principal-adherence representations of filter convergence distance and filter adherence in pre-approach spaces.
- `PreconvergenceApproachSpace.IsAdherenceDiagonal`, `PreconvergenceApproachSpace.IsApproach.isAdherenceDiagonal`, `PreconvergenceApproachSpace.isApproach_iff_isAdherenceDiagonal`: adherence-diagonal axiom and equivalence with approach spaces.
- `PreconvergenceApproachSpace.isContraction_indicator_iff`, `PreconvergenceApproachSpace.principalAdherence_eq_indicator_of_isClosed_reflection`: contraction characterization of indicator functions into $[0, \infty]$.
- `PreconvergenceApproachSpace.exists_ultrafilter_approach_eq_adherence`, `PreconvergenceApproachSpace.adherence_filter_le_iff_exists_ultrafilter`, `PreconvergenceApproachSpace.tower`, `PreconvergenceApproachSpace.adherence_tower_eq`: ultrafilter attainment of filter adherence and tower adherence duality in pre-approach spaces.
- `PreconvergenceApproachSpace.adherence_reflection_eq`, `PreconvergenceApproachSpace.adherence_reflection_filter_subset`, `PreconvergenceApproachSpace.adherence_coreflection_subset`, `PreconvergenceApproachSpace.adherence_coreflection_eq`, `PreconvergenceApproachSpace.adherence_coreflection_filter_eq`, `PreconvergenceApproachSpace.adherence_reflection_principal`, `PreconvergenceApproachSpace.adherence_coreflection_principal`, `PreconvergenceApproachSpace.isClosed_reflection_iff_forall_thickening_eq`, `PreconvergenceApproachSpace.isClosed_coreflection_iff_thickening_zero_eq`, `PreconvergenceApproachSpace.isClosed_coreflection_of_isClosed_reflection`: adherence and closedness in the $\mathbf{Conv}$-reflection and $\mathbf{Conv}$-coreflection.
- `PreconvergenceApproachSpace.thickening_adherence_lt_subset`, `PreconvergenceApproachSpace.thickening_adherence_le_subset`: thickening inclusions for strict and non-strict adherence sublevel sets in approach spaces.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; [Dolecki & Mynard 2016](https://doi.org/10.1142/9012), *Convergence Foundations of Topology*; [Mynard 2025](https://doi.org/10.25071/8frw9816), *On (pre)-approach spaces within convergence approach spaces*; [Brock & Kent 1997](https://doi.org/10.1023/a:1008633124960), *Approach Spaces, Limit Tower Spaces, and Probabilistic Convergence Spaces*


### Lowen's Approach Spaces via Local Systems

`PaperLib.Topology.ApproachSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/Basic.lean) · 47 public theorems · 11 definitions · 662 lines

This module develops Lowen's approach spaces via local systems of ideals in $[0, \infty]^X$ (`X → ℝ≥0∞`), including the saturation operator (`ApproachSpace.saturate`), the `ApproachSpace` typeclass axioms (A1)–(A3), local bases (`ApproachSpace.IsLocalBasis`), construction of an approach space from a local basis (`ApproachSpace.ofLocalBasis`), characterization of generating local bases (`ApproachSpace.HasLocalBasis`), contractions (`ApproachSpace.IsContraction`) and bundled contraction maps (`ApproachSpace.Contraction`), the approach space induced by a `PseudoEMetricSpace` (`ApproachSpace.ofPseudoEMetricSpace`), and concrete positive and negative witnesses on $\mathbb{R}$.

**Main declarations**

- `ApproachSpace.saturate`, `ApproachSpace.mem_saturate_iff`, `ApproachSpace.subset_saturate`, `ApproachSpace.saturate_mono`, `ApproachSpace.saturate_saturate`: saturation of a subset of $X \to [0, \infty]$.
- `ApproachSpace`, `ApproachSpace.ext`, `ApproachSpace.mem_localIdeal_iff`, `ApproachSpace.saturate_localIdeal`, `ApproachSpace.zero_mem_localIdeal`, `ApproachSpace.sup_mem_localIdeal`, `ApproachSpace.mem_of_le_localIdeal`: axiomatic approach spaces via local systems of ideals in `Order.Ideal (X → ℝ≥0∞)`.
- `ApproachSpace.IsLocalBasis`, `ApproachSpace.isLocalBasis_iff`, `ApproachSpace.ofLocalBasis`, `ApproachSpace.mem_ofLocalBasis_iff`, `ApproachSpace.subset_ofLocalBasis`, `ApproachSpace.saturate_ofLocalBasis`, `ApproachSpace.HasLocalBasis`, `ApproachSpace.hasLocalBasis_ofLocalBasis`, `ApproachSpace.eq_ofLocalBasis_of_hasLocalBasis`: local bases, generated approach spaces, and uniqueness of generated local systems.
- `ApproachSpace.IsContraction`, `ApproachSpace.isContraction_iff`, `ApproachSpace.IsContraction.id`, `ApproachSpace.IsContraction.comp`, `ApproachSpace.isContraction_const`, `ApproachSpace.isContraction_iff_localBasis`, `ApproachSpace.Contraction`: contractions between approach spaces and their bundled maps.
- `ApproachSpace.isLocalBasis_edist`, `ApproachSpace.ofPseudoEMetricSpace`, `ApproachSpace.mem_ofPseudoEMetricSpace_iff`, `ApproachSpace.isContraction_ofPseudoEMetricSpace_iff`, `ApproachSpace.ofPseudoEMetricSpaceReal`, `ApproachSpace.isContraction_add_one_real`, `ApproachSpace.not_isContraction_two_mul_real`, `ApproachSpace.not_isLocalBasis_const_one_real`: pseudo-extended metric approach spaces and non-degenerate witnesses on $\mathbb{R}$.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; Engelking 1989, *General Topology*; [Lowen 1989](https://doi.org/10.1002/mana.19891410120), *Approach Spaces: A Common Supercategory of TOP and MET*


### The Category of Approach Spaces

`PaperLib.Topology.ApproachSpace.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/Category.lean) · 22 public theorems · 8 definitions · 244 lines

This module defines the bundled category `CategoryTheory.AppCat` of Lowen's approach spaces (`ApproachSpace`) and contractions (`ApproachSpace.Contraction`), establishes its `Category` and `ConcreteCategory` instances over `Type u`, provides `TopCat`-style morphism and forgetful-functor API, and exhibits the Euclidean real line `CategoryTheory.AppCat.real` (`AppCat.of ℝ`) together with its unit translation morphism.

**Main declarations**

- `CategoryTheory.AppCat`, `CategoryTheory.AppCat.of`, `CategoryTheory.AppCat.coe_of`, `CategoryTheory.AppCat.of_carrier`: bundled approach spaces and coercion to carrier types.
- `CategoryTheory.AppCat.Hom`, `CategoryTheory.AppCat.category`, `CategoryTheory.AppCat.concreteCategory`, `CategoryTheory.AppCat.Hom.hom`, `CategoryTheory.AppCat.ofHom`, `CategoryTheory.AppCat.hom_ext`, `CategoryTheory.AppCat.ext`: morphisms in `CategoryTheory.AppCat` and concrete category structure.
- `CategoryTheory.AppCat.coe_id`, `CategoryTheory.AppCat.coe_comp`, `CategoryTheory.AppCat.forget_obj`, `CategoryTheory.AppCat.forget_map`: identity, composition, and forgetful-functor evaluation lemmas.
- `CategoryTheory.AppCat.real`, `CategoryTheory.AppCat.realAddOne`, `CategoryTheory.AppCat.forget_map_realAddOne`: Euclidean real-line object and unit-translation morphism in `CategoryTheory.AppCat`.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; Riehl 2017, *Category Theory in Context*; [Lowen 1989](https://doi.org/10.1002/mana.19891410120), *Approach Spaces: A Common Supercategory of TOP and MET*


### Convergence Approach Spaces, Pre-Approach Spaces, and Approach Spaces

`PaperLib.Topology.ApproachSpace.ConvergenceApproach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/ConvergenceApproach.lean) · 46 public theorems · 19 definitions · 628 lines

This module develops the foundational theory of convergence approach spaces (`Topology.ConvergenceApproachSpace`), pseudo-approach spaces (`PsAp`), pre-approach spaces (`PrAp`), and approach spaces (`Ap`) valued in the unit-interval quantale $([0, 1], \cdot)$, together with contractions, the concrete category `CategoryTheory.CapCat`, initial structures `induced`, adherence operators `adhFilter` and `adhSet`, and the coreflective and reflective convergence operators $c(\lambda)$ and $r(\lambda)$.

**Main declarations**

- `Topology.ConvergenceApproachSpace`, `Topology.ConvergenceApproachSpace.ext`, `Topology.ConvergenceApproachSpace.limit`, `Topology.ConvergenceApproachSpace.limit_pure_self`, `Topology.ConvergenceApproachSpace.limit_bot`, `Topology.ConvergenceApproachSpace.limit_anti`: convergence approach spaces.
- `Topology.ConvergenceApproachSpace.IsContraction`, `Topology.ConvergenceApproachSpace.Contraction`, `CategoryTheory.CapCat`: contractions and the concrete category of convergence approach spaces.
- `Topology.ConvergenceApproachSpace.induced`, `Topology.ConvergenceApproachSpace.induced_limit`, `Topology.ConvergenceApproachSpace.isContraction_induced_apply`, `Topology.ConvergenceApproachSpace.isContraction_induced_iff`: initial structures and universal property.
- `Topology.ConvergenceApproachSpace.adhFilter`, `Topology.ConvergenceApproachSpace.adhSet`, `Topology.ConvergenceApproachSpace.adhFilter_eq_iSup_neBot`, `Topology.ConvergenceApproachSpace.adhFilter_eq_iSup_le`, `Topology.ConvergenceApproachSpace.adhSet_eq_iSup_grill`, `Topology.ConvergenceApproachSpace.adhSet_eq_iSup_ultrafilter`, `Topology.ConvergenceApproachSpace.adhFilter_ultrafilter`: filter and subset adherence functions.
- `Topology.ConvergenceApproachSpace.IsFiniteDepth`, `Topology.ConvergenceApproachSpace.IsPseudoApproachSpace`, `Topology.ConvergenceApproachSpace.IsPreApproachSpace`, `Topology.ConvergenceApproachSpace.adhLevel`, `Topology.ConvergenceApproachSpace.IsApproachSpace`, `Topology.ConvergenceApproachSpace.instIsPseudoApproachSpaceOfIsPreApproachSpace`, `Topology.ConvergenceApproachSpace.instIsFiniteDepthOfIsPseudoApproachSpace`: hierarchy of approach properties.
- `Topology.ConvergenceApproachSpace.coreflectLimit`, `Topology.ConvergenceApproachSpace.reflectLimit`, `Topology.ConvergenceApproachSpace.isKentSpace_coreflectLimit`, `Topology.ConvergenceApproachSpace.isKentSpace_reflectLimit`, `Topology.ConvergenceApproachSpace.coreflectConv`, `Topology.ConvergenceApproachSpace.reflectConv`, `Topology.ConvergenceApproachSpace.isPretopological_coreflectConv`, `Topology.ConvergenceApproachSpace.isChoquet_coreflectConv`: coreflective and reflective convergence spaces $c(\lambda)$ and $r(\lambda)$.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; [Dolecki & Mynard 2016](https://doi.org/10.1142/9012), *Convergence Foundations of Topology*; [Brock & Kent 1998](https://doi.org/10.1023/a:1008612905619), *On Convergence Approach Spaces*; [Brock & Kent 1997](https://doi.org/10.1023/a:1008633124960), *Approach Spaces, Limit Tower Spaces, and Probabilistic Convergence Spaces*; [Zhang 2007](https://doi.org/10.1016/j.fss.2006.10.001), *An enriched category approach to many valued topology*; [Mynard 2025](https://doi.org/10.25071/8frw9816), *On (pre)-approach spaces within convergence approach spaces*


### Metric Approach Spaces and Hierarchy Separation Witnesses

`PaperLib.Topology.ApproachSpace.ConvergenceMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/ConvergenceMetric.lean) · 15 public theorems · 6 definitions · 665 lines

This module constructs the canonical exponential weight `expNegEDist : ENNReal → unitInterval` ($d \mapsto e^{-d}$), proves its order-reversing and quantale-homomorphism properties, defines the approach space structure `Topology.ConvergenceApproachSpace.ofPseudoEMetricSpace` on any extended pseudometric space, computes its subset adherence via `Metric.infEDist`, proves `IsApproachSpace`, and exhibits explicit separation witnesses separating `ConvergenceApproachSpace`, `IsPseudoApproachSpace`, `IsPreApproachSpace`, and `IsApproachSpace`.

**Main declarations**

- `Topology.ConvergenceApproachSpace.expNegEDist`, `Topology.ConvergenceApproachSpace.expNegEDist_def`, `Topology.ConvergenceApproachSpace.expNegEDist_zero`, `Topology.ConvergenceApproachSpace.expNegEDist_top`, `Topology.ConvergenceApproachSpace.expNegEDist_anti`, `Topology.ConvergenceApproachSpace.expNegEDist_add`, `Topology.ConvergenceApproachSpace.expNegEDist_sInf`, `Topology.ConvergenceApproachSpace.expNegEDist_sSup`, `Topology.ConvergenceApproachSpace.expNegEDist_eq_one_iff`: exponential quantale map from `ENNReal` to `unitInterval`.
- `Topology.ConvergenceApproachSpace.ofPseudoEMetricSpace`, `Topology.ConvergenceApproachSpace.ofPseudoEMetricSpace_limit`, `Topology.ConvergenceApproachSpace.isPreApproachSpace_ofPseudoEMetricSpace`, `Topology.ConvergenceApproachSpace.adhSet_ofPseudoEMetricSpace`, `Topology.ConvergenceApproachSpace.isApproachSpace_ofPseudoEMetricSpace`: canonical approach space associated to any `PseudoEMetricSpace X`.
- `Topology.ConvergenceApproachSpace.twoRayCapInt`, `Topology.ConvergenceApproachSpace.exists_not_isPseudoApproachSpace`, `Topology.ConvergenceApproachSpace.finiteZeroCapNat`, `Topology.ConvergenceApproachSpace.exists_isPseudoApproachSpace_not_isPreApproachSpace`, `Topology.ConvergenceApproachSpace.halfStepVal`, `Topology.ConvergenceApproachSpace.halfStepPreApFin3`, `Topology.ConvergenceApproachSpace.exists_isPreApproachSpace_not_isApproachSpace`: separation witnesses on `ℤ`, `ℕ`, and `Fin 3`.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; [Dolecki & Mynard 2016](https://doi.org/10.1142/9012), *Convergence Foundations of Topology*; [Brock & Kent 1998](https://doi.org/10.1023/a:1008612905619), *On Convergence Approach Spaces*; [Zhang 2007](https://doi.org/10.1016/j.fss.2006.10.001), *An enriched category approach to many valued topology*; [Mynard 2025](https://doi.org/10.25071/8frw9816), *On (pre)-approach spaces within convergence approach spaces*


### Approach Spaces, Contractions, Lowen's Space `ℙ`, and Topological Embedding `ω`

`PaperLib.Topology.ApproachSpace.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/Defs.lean) · 50 public theorems · 5 definitions · 619 lines

This module introduces Lowen's axiomatic distance-based notion of an approach space (`Topology.ApproachSpace`), contraction maps between approach spaces (`ApproachSpace.IsContraction`), the canonical non-symmetric Sierpiński-type approach space `ℙ` on $[0, \infty]$ (`ApproachSpace.sierpinski`), the induced subspace approach structure (`ApproachSpace.subspace`), and the full and faithful embedding of topological spaces into approach spaces (`ApproachSpace.omega`).

**Main declarations**

- `Topology.ApproachSpace`: axiomatic approach space structure on a type $X$ via point-to-set distances $\delta : X \times \mathcal{P}(X) \to [0, \infty]$.
- `ApproachSpace.appDist_mono`, `ApproachSpace.appDist_eq_zero_of_mem`, `ApproachSpace.appDist_biUnion_finset`: monotonicity, membership vanishing, and finite-union calculus for `Topology.ApproachSpace.appDist`.
- `ApproachSpace.IsContraction`: contraction maps between approach spaces, closed under identity and composition, with `IsContraction[d₁, d₂]` notation.
- `ApproachSpace.sierpinski`: Lowen's approach space $\mathbb{P}$ on $\mathbb{R}_{\ge 0}^\infty$ defined by $\delta_{\mathbb{P}}(x, A) = x - \sup A$ for nonempty $A$ and $\infty$ for $A = \varnothing$.
- `ApproachSpace.subspace`, `ApproachSpace.isContraction_subtype_val`: subspace approach structure on $A \subseteq X$ and contraction property of `Subtype.val`.
- `ApproachSpace.omega`, `ApproachSpace.isContraction_omega_iff_continuous`: topologically generated approach space $\omega(X)$ and equivalence between contractions $\omega(X) \to \omega(Y)$ and continuous maps $X \to Y$.
- `ApproachSpace.sierpinski_appDist_two_singleton_one`, `ApproachSpace.omega_appDist_real_Ioi`, `ApproachSpace.not_isContraction_sierpinski_example`: concrete evaluation, topological closure, and non-contraction separation witnesses.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; Engelking 1989, *General Topology*; [Lowen 1989](https://doi.org/10.1002/mana.19891410120), *Approach Spaces: A Common Supercategory of TOP and MET*


### Metric Completeness of Regular Functions, Metric Approach Spaces, and Compactness Index

`PaperLib.Topology.ApproachSpace.Metric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/Metric.lean) · 51 public theorems · 6 definitions · 844 lines

This module develops four central bridges between approach spaces and Lawvere metric spaces:

1. Metric completeness and cocompleteness of the bundled lower regular functions `LowerRegular X` and upper regular functions `UpperRegular X`, together with explicit tensors, cotensors, meets, and joins under `lowerDist` and `upperDist`.
2. Metric approach spaces `ApproachSpace.ofLawvereMetric`, characterizing their lower and upper regular functions in terms of Lawvere weights and bounded coweights.
3. Topological characterizations of lower and upper regular functions on `omega X` via semicontinuity, and compatibility of `omega` with subspaces (`subspace (omega X) A = omega A`).
4. Lowen's index of compactness (`lowenCompactnessIndex`), its filter and ideal representations (including the inhabited lower-ideal formula), and the topological compactness equivalence `lowenCompactnessIndex (omega X) = 0 ↔ CompactSpace X`, together with concrete witnesses on `ℝ` and `[0, 1]`.

**Main declarations**

- `ApproachSpace.lowerDist`, `ApproachSpace.upperDist`, `ApproachSpace.isLawvereMetric_lowerDist`, `ApproachSpace.isSeparated_lowerDist`, `ApproachSpace.isComplete_lowerDist`, `ApproachSpace.isCocomplete_lowerDist`, `ApproachSpace.isLawvereMetric_upperDist`, `ApproachSpace.isSeparated_upperDist`, `ApproachSpace.isCocomplete_upperDist`, `ApproachSpace.isComplete_upperDist`: Lawvere metrics on `LowerRegular X` and `UpperRegular X` and their completeness.
- `ApproachSpace.isTensor_lowerDist`, `ApproachSpace.isCotensor_lowerDist`, `ApproachSpace.lowerDist_sSup_right`, `ApproachSpace.isGLB_specializationPreorder_lowerDist_sSup`, `ApproachSpace.isTensor_upperDist`, `ApproachSpace.isCotensor_upperDist`, `ApproachSpace.upperDist_sInf_left`, `ApproachSpace.isLUB_specializationPreorder_upperDist_sInf`, `ApproachSpace.isGLB_specializationPreorder_upperDist_sup`: explicit tensors, cotensors, meets, and joins in `LowerRegular X` and `UpperRegular X`.
- `ApproachSpace.ofLawvereMetric`, `ApproachSpace.ofLawvereMetric_appDist_def`, `ApproachSpace.ofLawvereMetric_appDist_of_nonempty`, `ApproachSpace.ofLawvereMetric_appDist_empty`, `ApproachSpace.ofLawvereMetric_appDist_singleton`, `ApproachSpace.specMetric_ofLawvereMetric`, `ApproachSpace.isLowerRegular_ofLawvereMetric_iff`, `ApproachSpace.isUpperRegular_ofLawvereMetric_iff`: approach spaces induced by Lawvere metrics and their regular functions.
- `ApproachSpace.isLowerRegular_omega_iff`, `ApproachSpace.isUpperRegular_omega_iff`, `ApproachSpace.subspace_omega_eq`: semicontinuity and subspace compatibility for `ApproachSpace.omega`.
- `ApproachSpace.lowenCompactnessIndex`, `ApproachSpace.lowenCompactnessIndex_eq_iSup_filter`, `ApproachSpace.IsInhabitedLowerIdeal`, `ApproachSpace.lowenCompactnessIndex_eq_iSup_ideal`, `ApproachSpace.lowenCompactnessIndex_omega_eq_zero_iff`, `ApproachSpace.lowenCompactnessIndex_omega_eq_top_iff`: Lowen's compactness index, ideal duality, and topological compactness characterization.
- `ApproachSpace.absRealDist`, `ApproachSpace.isLawvereMetric_absRealDist`, `ApproachSpace.isSymmetric_absRealDist`, `ApproachSpace.isSeparated_absRealDist`, `ApproachSpace.isLowerRegular_absRealDist_abs`, `ApproachSpace.not_isLowerRegular_two_mul_absRealDist_abs`, `ApproachSpace.isUpperRegular_absRealDist_one_sub_abs`, `ApproachSpace.not_isUpperRegular_absRealDist_abs`, `ApproachSpace.lowenCompactnessIndex_omega_unitInterval`, `ApproachSpace.lowenCompactnessIndex_omega_real`: concrete metric, regularity, and compactness-index witnesses on `ℝ` and `[0, 1]`.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Yu & Zhang 2023](https://doi.org/10.70930/tac/gnpjnttm), *A Hofmann-Mislove theorem for approach spaces*


### Pointfree Convergence-Frame Representation of Convergence Approach Spaces

`PaperLib.Topology.ApproachSpace.Pointfree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/Pointfree.lean) · 29 public theorems · 5 definitions · 551 lines

Flags: 1 formalization caveat

This module develops the pointfree convergence-frame representation of convergence approach spaces valued in the unit-interval frame `unitInterval`, establishing the proper-filter Galois bridge `thetaPreimage` / `thetaImage` between `Order.ProperPFilter (X → unitInterval)` and `Filter X`, the contravariant embedding `pointfreeLimit`, reconstruction `approachOfPointfree`, the characterization `isDoubleStarRegular_and_isCentered_iff_exists_approach` of convergence frames arising from convergence approach spaces, and the classification `isClosed_pointfreeLimit_iff` of closed elements of `pointfreeLimit X` as indicator functions of `reflectLimit X`-closed subsets.

**Main declarations**

- `Topology.ConvergenceApproachSpace.thetaPreimage`, `Topology.ConvergenceApproachSpace.instNeBotThetaPreimage`, `Topology.ConvergenceApproachSpace.thetaImage`, `Topology.ConvergenceApproachSpace.thetaPreimage_doubleStar`, `Topology.ConvergenceApproachSpace.thetaImage_thetaPreimage`, `Topology.ConvergenceApproachSpace.thetaPreimage_thetaImage`, `Topology.ConvergenceApproachSpace.thetaImage_pure`, `Topology.ConvergenceApproachSpace.thetaPreimage_sInfOfNonempty`, `Topology.ConvergenceApproachSpace.thetaImage_sSup`: proper-filter bridge between `X → unitInterval` and `Filter X`.
- `Topology.ConvergenceApproachSpace.pointfreeLimit`, `Topology.ConvergenceApproachSpace.pointfreeLimit_lim`, `Topology.ConvergenceApproachSpace.isDoubleStarRegular_pointfreeLimit`, `Topology.ConvergenceApproachSpace.adhElem_pointfreeLimit`, `Topology.ConvergenceApproachSpace.isCentered_pointfreeLimit`, `Topology.ConvergenceApproachSpace.compFrameHom`, `Topology.ConvergenceApproachSpace.isContraction_iff_isContinuous_compFrameHom`, `Topology.ConvergenceApproachSpace.pointfreeLimit_injective`: the contravariant pointfree embedding of convergence approach spaces into convergence frames.
- `Topology.ConvergenceApproachSpace.approachOfPointfree`, `Topology.ConvergenceApproachSpace.pointfreeLimit_approachOfPointfree`, `Topology.ConvergenceApproachSpace.isDoubleStarRegular_and_isCentered_iff_exists_approach`, `Topology.ConvergenceApproachSpace.isClosed_pointfreeLimit_iff`: reconstruction, characterization of the image of `pointfreeLimit`, and classification of closed elements.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; [Dolecki & Mynard 2016](https://doi.org/10.1142/9012), *Convergence Foundations of Topology*; [Brock & Kent 1998](https://doi.org/10.1023/a:1008612905619), *On Convergence Approach Spaces*; [Zhang 2007](https://doi.org/10.1016/j.fss.2006.10.001), *An enriched category approach to many valued topology*


### Preconvergence, Convergence, Pre-Approach, and Approach Spaces

`PaperLib.Topology.ApproachSpace.Preconvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/Preconvergence.lean) · 62 public theorems · 21 definitions · 918 lines

This module develops the foundational theory of preconvergence approach spaces, convergence approach spaces, pseudo-approach spaces, pre-approach spaces, approach spaces, and non-Archimedean approach spaces (`PreconvergenceApproachSpace` and its `Prop` mixins), together with contractions (`PreconvergenceApproachSpace.IsContraction`, `PreconvergenceApproachSpace.Contraction`), initial structures (`PreconvergenceApproachSpace.induced`), the canonical extended-real approach space `instPreconvergenceApproachSpaceENNReal`, the $\mathbf{Conv}$-coreflection (`PreconvergenceApproachSpace.coreflection`) and $\mathbf{Conv}$-reflection (`PreconvergenceApproachSpace.reflection`), and the concrete embedding of filter convergence spaces (`PreconvergenceApproachSpace.ofLimitOp`).

**Main declarations**

- `Set.grill`, `Set.Meshes`, `Set.reduction`: set-family grill, meshing relation, and hyperspace reduction operator, with bridges to `Filter.grill`.
- `PreconvergenceApproachSpace`, `PreconvergenceApproachSpace.IsPrecentered`, `PreconvergenceApproachSpace.IsCentered`, `PreconvergenceApproachSpace.IsFiniteDepth`, `PreconvergenceApproachSpace.IsPseudoApproach`, `PreconvergenceApproachSpace.IsPreApproach`, `PreconvergenceApproachSpace.IsApproach`, `PreconvergenceApproachSpace.IsNonArchimedean`: axiomatic approach-theoretic hierarchy valued in `ℝ≥0∞`.
- `PreconvergenceApproachSpace.IsContraction`, `PreconvergenceApproachSpace.Contraction`, `PreconvergenceApproachSpace.induced`: contractions, bundled contraction maps, and initial approach structures.
- `PreconvergenceApproachSpace.coreflection`, `PreconvergenceApproachSpace.reflection`, `PreconvergenceApproachSpace.ofLimitOp`: coreflector and reflector into filter convergence operators and full embedding of Kent convergence spaces.
- `PreconvergenceApproachSpace.instPreconvergenceApproachSpaceENNReal`, `PreconvergenceApproachSpace.instIsApproachENNReal`: canonical approach structure on `[0, ∞]`.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; [Dolecki & Mynard 2016](https://doi.org/10.1142/9012), *Convergence Foundations of Topology*; [Brock & Kent 1997](https://doi.org/10.1023/a:1008633124960), *Approach Spaces, Limit Tower Spaces, and Probabilistic Convergence Spaces*; [Mynard 2025](https://doi.org/10.25071/8frw9816), *On (pre)-approach spaces within convergence approach spaces*


### The Unit-Interval Quantale, Filter Asymptotics, and Indicator Functions

`PaperLib.Topology.ApproachSpace.Quantale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/Quantale.lean) · 52 public theorems · 4 definitions · 676 lines

This module develops the residuum calculus on the unit-interval quantale $([0, 1], \cdot)$, pseudocomplements on `unitInterval`, upper and lower filter limits `Filter.unitLimsup` and `Filter.unitLiminf` with Choquet grill duality, and basic indicator functions `theta` valued in `unitInterval`.

**Main declarations**

- `unitInterval.res`, `unitInterval.mul_le_iff_le_res`, `unitInterval.res_eq_one_iff`, `unitInterval.le_res_res_res`, `unitInterval.res_sSup`, `unitInterval.sSup_res`, `unitInterval.sInf_res`, `unitInterval.sSup_mul`, `unitInterval.sInf_mul`: residuated quantale operations on `unitInterval`.
- `unitInterval.compl_eq_ite`, `unitInterval.compl_compl_eq_ite`: Heyting pseudocomplements on `unitInterval`.
- `Filter.unitLiminf`, `Filter.unitLimsup`, `Filter.iSup_grill_iInf_eq_unitLimsup`, `Filter.unitLimsup_mul`, `Filter.unitLiminf_mul`, `Filter.unitLimsup_res`, `Filter.unitLiminf_res`, `Filter.unitLimsup_sup`: filter asymptotics valued in `unitInterval` and complete-distributivity grill duality.
- `Topology.ConvergenceApproachSpace.theta`, `Topology.ConvergenceApproachSpace.compl_compl_fun_unitInterval`, `Topology.ConvergenceApproachSpace.theta_compl_compl`: indicator functions into `unitInterval` and their frame properties.

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Dolecki & Mynard 2016](https://doi.org/10.1142/9012), *Convergence Foundations of Topology*; [Zhang 2007](https://doi.org/10.1016/j.fss.2006.10.001), *An enriched category approach to many valued topology*; [Yu & Zhang 2022](https://doi.org/10.1016/j.fss.2021.11.009), *Continuous [0,1]-lattices and injective [0,1]-approach spaces*


### Regular Functions, Saturation, and Specialization Metric on Approach Spaces

`PaperLib.Topology.ApproachSpace.RegularFunctions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/RegularFunctions.lean) · 125 public theorems · 20 definitions · 1,322 lines

This module develops lower regular functions (`ApproachSpace.IsLowerRegular`), lower regular function frames (`ApproachSpace.IsLowerRegularFrame`), upper regular functions (`ApproachSpace.IsUpperRegular`), their bundled complete lattices (`ApproachSpace.LowerRegular` and `ApproachSpace.UpperRegular`), contractions via regular functions, subspace extension, the specialization Lawvere metric `ApproachSpace.specMetric`, and saturation (`ApproachSpace.IsSaturated`, `ApproachSpace.saturation`).

**Main declarations**

- `ApproachSpace.IsLowerRegular`, `ApproachSpace.isLowerRegular_iff`, `ApproachSpace.isLowerRegular_iff_le_add`, `ApproachSpace.IsLowerRegular.le_add_sSup`: lower regular functions as contractions into $\mathbb{P}$.
- `ApproachSpace.IsLowerRegularFrame`, `ApproachSpace.isLowerRegularFrame_lowerRegular`, `ApproachSpace.approachSpaceOfFrame`, `ApproachSpace.isLowerRegular_approachSpaceOfFrame_iff`, `ApproachSpace.approachSpaceOfFrame_lowerRegular_eq`: frames and approach space correspondence.
- `ApproachSpace.isLowerRegular_appDist_set`, `ApproachSpace.isLowerRegular_appDist_singleton`, `ApproachSpace.rhoDist_appDist_singleton`: distance regularity and Yoneda identity.
- `ApproachSpace.LowerRegular`, `ApproachSpace.LowerRegular.instCompleteLattice`: bundled lower regular complete lattice (`⊥ = 0`, `⊤ = ⊤`, `⊔ = max`, `⊓ = min`, `sSup = sSup`, `sInf S = sSup { ψ | ∀ φ ∈ S, ψ ≤ φ }`).
- `ApproachSpace.IsUpperRegular`, `ApproachSpace.isUpperRegular_iff_iSup_lt_top`, `ApproachSpace.IsUpperRegular.bddAbove_of_ne_top`, `ApproachSpace.isUpperRegular_iInf`, `ApproachSpace.IsUpperRegular.max`, `ApproachSpace.IsUpperRegular.add_const`, `ApproachSpace.IsUpperRegular.sub_const`, `ApproachSpace.IsLowerRegular.const_sub_isUpperRegular`, `ApproachSpace.lowerRegular_eq_generate`: upper regular functions, `(U1)–(U4)`, and generation.
- `ApproachSpace.UpperRegular`, `ApproachSpace.UpperRegular.instCompleteLattice`: bundled upper regular complete lattice (`⊤ = ⊤`, `⊥ = 0`, `⊓ = min`, `⊔ = max`, `sInf = sInf`, `sSup S = sInf { ν | ∀ μ ∈ S, μ ≤ ν }`).
- `ApproachSpace.isContraction_iff_forall_isLowerRegular`, `ApproachSpace.isContraction_iff_forall_isUpperRegular`, `ApproachSpace.isLowerRegular_subspace_iff`: contractions and subspace extension.
- `ApproachSpace.specMetric`, `ApproachSpace.isLawvereMetric_specMetric`, `ApproachSpace.IsLowerRegular.isWeight_specMetric`, `ApproachSpace.IsUpperRegular.isCoweight_specMetric`, `ApproachSpace.IsSaturated`, `ApproachSpace.saturation`, `ApproachSpace.isSaturated_saturation`, `ApproachSpace.isSaturated_iff_saturation_eq`, `ApproachSpace.rhoDist_saturation_eq`, `ApproachSpace.saturation_eq_iSup_sub_rhoDist`: specialization metric and saturation.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; [Lowen 1989](https://doi.org/10.1002/mana.19891410120), *Approach Spaces: A Common Supercategory of TOP and MET*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*


### Sobriety of Approach Spaces

`PaperLib.Topology.ApproachSpace.Sobriety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/Sobriety.lean) · 34 public theorems · 3 definitions · 1,119 lines

This module develops sobriety for approach spaces via irreducible lower regular functions, establishing four foundational results:

1. Irreducible lower regular functions (`Topology.ApproachSpace.IsIrreducibleLowerRegular`), closure under constant shifts, irreducibility of singleton approach distances `y ↦ δ.appDist y {x}`, the sobriety typeclass `Topology.ApproachSpace.IsSoberApproachSpace`, and separation of the specialization Lawvere metric `Topology.ApproachSpace.specMetric` on any sober approach space.
2. The shifted-point characterization `Topology.ApproachSpace.isSoberApproachSpace_iff_forall_ne_top` (and its non-vacuous weight counterpart `Topology.ApproachSpace.isSoberApproachSpace_iff_forall_not_isVacuousWeight`), identifying non-top irreducible lower regular functions on a sober approach space with unique pairs `(x, s) : X × ℝ≥0` via `y ↦ (s : ℝ≥0∞) + δ.appDist y {x}`.
3. The topological sobriety equivalence `Topology.ApproachSpace.isSoberApproachSpace_omega_iff`: for any topological space `X`, `Topology.ApproachSpace.omega X` is a sober approach space if and only if `X` is sober (`QuasiSober X ∧ T0Space X`).
4. The metric approach sobriety equivalence `Topology.ApproachSpace.isSoberApproachSpace_ofLawvereMetric_iff`: for any Lawvere metric space `(X, d)`, `Topology.ApproachSpace.ofLawvereMetric d hd` is a sober approach space if and only if `(X, d)` is Smyth complete (`LawvereMetric.IsSmythComplete d`).

**Main declarations**

- `Topology.ApproachSpace.IsIrreducibleLowerRegular`, `Topology.ApproachSpace.isIrreducibleLowerRegular_iff`, `Topology.ApproachSpace.isIrreducibleLowerRegular_top`, `Topology.ApproachSpace.IsIrreducibleLowerRegular.add_const`, `Topology.ApproachSpace.IsIrreducibleLowerRegular.const_add`, `Topology.ApproachSpace.IsIrreducibleLowerRegular.sub_const`, `Topology.ApproachSpace.isIrreducibleLowerRegular_iff_rhoDist_min`, `Topology.ApproachSpace.isIrreducibleLowerRegular_iff_fork_max`, `Topology.ApproachSpace.isIrreducibleLowerRegular_tfae`, `Topology.ApproachSpace.isIrreducibleLowerRegular_appDist_singleton`, `Topology.ApproachSpace.isInhabitedWeight_appDist_singleton`: irreducible lower regular functions, metric/pairing characterizations, and point-distance irreducibility.
- `Topology.ApproachSpace.IsSoberApproachSpace`, `Topology.ApproachSpace.isSoberApproachSpace_iff`, `Topology.ApproachSpace.soberPoint`, `Topology.ApproachSpace.soberPoint_spec`, `Topology.ApproachSpace.eq_soberPoint_of_eq`, `Topology.ApproachSpace.isSeparated_specMetric_of_isSoberApproachSpace`, `Topology.ApproachSpace.eq_iff_appDist_singleton_eq_zero`, `Topology.ApproachSpace.isSoberApproachSpace_iff_isSeparated_and_exists`: sober approach spaces, canonical representing points, and specialization separation.
- `Topology.ApproachSpace.isSoberApproachSpace_iff_forall_ne_top`, `Topology.ApproachSpace.isSoberApproachSpace_iff_forall_not_isVacuousWeight`: shifted-point characterization of sober approach spaces over `X × ℝ≥0`.
- `Topology.ApproachSpace.isLowerRegular_omega_constAt_zero`, `Topology.ApproachSpace.isSoberApproachSpace_omega_iff`: equivalence between sobriety of `omega X` and `QuasiSober X ∧ T0Space X`.
- `Topology.ApproachSpace.isIrreducibleLowerRegular_ofLawvereMetric_iff`, `Topology.ApproachSpace.isSoberApproachSpace_ofLawvereMetric_iff`: equivalence between sobriety of `ofLawvereMetric d hd` and `LawvereMetric.IsSmythComplete d`.
- `Topology.ApproachSpace.isSoberApproachSpace_sierpinski`, `Topology.ApproachSpace.isSoberApproachSpace_omega_real`, `Topology.ApproachSpace.isSmythComplete_absRealDist`, `Topology.ApproachSpace.isSoberApproachSpace_ofLawvereMetric_absRealDist`, `Topology.ApproachSpace.not_isSoberApproachSpace_unitIntervalRat`, `Topology.ApproachSpace.not_isSmythComplete_lawvereRight`, `Topology.ApproachSpace.not_isSoberApproachSpace_ofLawvereMetric_lawvereRight`, `Topology.ApproachSpace.not_isSoberApproachSpace_omega_indiscrete_bool`, `Topology.ApproachSpace.not_isIrreducibleLowerRegular_absRealDist_sub_one`: concrete sobriety and non-sobriety witnesses across topological, metric, and non-symmetric approach spaces.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Yu & Zhang 2023](https://doi.org/10.70930/tac/gnpjnttm), *A Hofmann-Mislove theorem for approach spaces*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*


### The Canonical Approach Structure on the Unit Interval

`PaperLib.Topology.ApproachSpace.UnitInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ApproachSpace/UnitInterval.lean) · 7 public theorems · 1 definitions · 215 lines

This module equips `unitInterval` with its canonical convergence approach structure `Topology.ConvergenceApproachSpace.instConvergenceApproachSpaceUnitInterval` defined by `λ_V(F)(v) = v ⊘ unitLimsup F id`, proves the equivalent grill representation `⨅ A ∈ F.grill, v ⊘ sInf A`, establishes `IsPreApproachSpace` and `IsApproachSpace`, computes subset adherence `adhSet A v = v ⊘ sInf A` and enlargement levels `adhLevel A ε`, and characterizes contractions `f : X → unitInterval` via `Filter.unitLimsup`.

**Main declarations**

- `Topology.ConvergenceApproachSpace.instConvergenceApproachSpaceUnitInterval`, `Topology.ConvergenceApproachSpace.limit_unitInterval_def`, `Topology.ConvergenceApproachSpace.limit_unitInterval_eq_iInf_grill`: canonical convergence approach structure on `unitInterval` and its grill-infimum formula.
- `Topology.ConvergenceApproachSpace.isPreApproachSpace_unitInterval`, `Topology.ConvergenceApproachSpace.adhSet_unitInterval`, `Topology.ConvergenceApproachSpace.adhLevel_unitInterval_eq`, `Topology.ConvergenceApproachSpace.isApproachSpace_unitInterval`: pre-approach property, adherence and enlargement formulas on `unitInterval`, and proof of `IsApproachSpace`.
- `Topology.ConvergenceApproachSpace.isContraction_unitInterval_iff`: characterization of contractions into `unitInterval`.

**Sources**: [Lowen 1997](https://openalex.org/W1558267995), *Approach Spaces: The Missing Link in the Topology-Uniformity-Metric Triad*; [Dolecki & Mynard 2016](https://doi.org/10.1142/9012), *Convergence Foundations of Topology*; [Zhang 2007](https://doi.org/10.1016/j.fss.2006.10.001), *An enriched category approach to many valued topology*; [Yu & Zhang 2022](https://doi.org/10.1016/j.fss.2021.11.009), *Continuous [0,1]-lattices and injective [0,1]-approach spaces*; [Brock & Kent 1998](https://doi.org/10.1023/a:1008612905619), *On Convergence Approach Spaces*


