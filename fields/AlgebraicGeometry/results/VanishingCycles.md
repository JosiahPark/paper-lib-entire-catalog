# Vanishing Cycles

Area `PaperLib.AlgebraicGeometry.VanishingCycles` of DeepMind's PaperLib: 7 modules, 362 public theorems, 136 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianComposition` | 63 | Abelian Composition Exact Sequences and Finite-Length Endomorphisms |
| `ComplexAnalytic` | 49 | Complex Analytic Subspaces, Dimension, Singular Locus, and Reduced Germs |
| `IgusaLubinTate/LocalCompatibility` | 13 | Classification and Local L-Factors of Weight-Monodromy Pure Weil–Deligne Representations |
| `IgusaLubinTate/WeightMonodromyPurity` | 37 | Weight-Monodromy Purity, Caraiani's Rank Formula, and Centered Special Representations |
| `IgusaLubinTate/WeilDeligneMonodromy` | 65 | Grothendieck Monodromy, Frobenius-Semisimplification, and Special Representations |
| `MilnorTjurinaQuasihomog/MilnorTjurinaSaito` | 61 | Milnor and Tjurina Algebras, Saito Quasihomogeneity, and ADE Singularities |
| `PicardLefschetz/MilnorLatticeMonodromy` | 74 | Milnor Lattices, Picard–Lefschetz Monodromy Reflections, ADE Coxeter Spectra, and Thom–Sebastiani |

### Abelian Composition Exact Sequences and Finite-Length Endomorphisms

`PaperLib.AlgebraicGeometry.VanishingCycles.AbelianComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VanishingCycles/AbelianComposition.lean) · 63 public theorems · 17 definitions · 1,067 lines

For composable morphisms `u : A ⟶ B` and `v : B ⟶ D` with composite `u ≫ v : A ⟶ D` in an abelian category `C`, this module constructs the canonical comparison morphisms among kernels, cokernels, and images, establishes exactness of the six-term kernel–cokernel sequence `0 ⟶ ker u ⟶ ker (u ≫ v) ⟶ ker v ⟶ coker u ⟶ coker (u ≫ v) ⟶ coker v ⟶ 0`, proves the third isomorphism theorem identifying `im v / im (u ≫ v)` (`cokernel (imageCompι u v)`) with `ker (coker (u ≫ v) ⟶ coker v)` (`kernel (cokernelCompπ u v)`), and derives both the canonical and isomorphism-transported four-term subquotient exact sequences together with their short-exact image factorizations. It then proves endomorphism invertibility criteria on Artinian, Noetherian, and finite-length objects in `C`, specializes them to finite-dimensional vector spaces in `ModuleCat K`, and provides concrete non-vacuity and sharpness witnesses over `ModuleCat ℚ` and `ModuleCat ℤ`.

**Main definitions**

- `PaperLib.CategoryTheory.Abelian.kernelCompι`, `PaperLib.CategoryTheory.Abelian.kernelCompMap`, `PaperLib.CategoryTheory.Abelian.kernelToCokernel`, `PaperLib.CategoryTheory.Abelian.cokernelCompMap`, `PaperLib.CategoryTheory.Abelian.cokernelCompπ`, `PaperLib.CategoryTheory.Abelian.imageCompι`: canonical kernel, cokernel, and image comparison morphisms for a composable pair `(u, v)`, together with monomorphism and epimorphism instances.
- `PaperLib.CategoryTheory.Abelian.imageToKernelCokernelCompπ`, `PaperLib.CategoryTheory.Abelian.cokernelImageCompιIsoKernelCokernelCompπ`, `PaperLib.CategoryTheory.Abelian.quotientKernelToKernel`, `PaperLib.CategoryTheory.Abelian.cokernelToQuotientImage`: third-isomorphism identification `coker (imageCompι u v) ≅ ker (cokernelCompπ u v)` and canonical subquotient comparison maps.
- `PaperLib.CategoryTheory.Abelian.quotientKernelToIso`, `PaperLib.CategoryTheory.Abelian.isoToQuotientImage`: isomorphism-transported subquotient comparison morphisms.

**Main results**

- `PaperLib.CategoryTheory.Abelian.exact_kernelCompι_kernelCompMap`, `PaperLib.CategoryTheory.Abelian.exact_kernelCompMap_kernelToCokernel`, `PaperLib.CategoryTheory.Abelian.exact_kernelToCokernel_cokernelCompMap`, `PaperLib.CategoryTheory.Abelian.exact_cokernelCompMap_cokernelCompπ`: interior `ShortComplex.Exact` theorems for the six-term composition sequence.
- `PaperLib.CategoryTheory.Abelian.π_cokernelImageCompιIsoKernelCokernelCompπ_hom_ι`, `PaperLib.CategoryTheory.Abelian.exact_quotientKernelToKernel_kernelToCokernel`, `PaperLib.CategoryTheory.Abelian.exact_kernelToCokernel_cokernelToQuotientImage`: explicit third-isomorphism characterization and four-term subquotient exact sequence.
- `PaperLib.CategoryTheory.Abelian.exact_quotientKernelToIso_of_eq`, `PaperLib.CategoryTheory.Abelian.exact_isoToQuotientImage_of_eq`, `PaperLib.CategoryTheory.Abelian.shortExact_quotientKernelToIso_factorThruImage`, `PaperLib.CategoryTheory.Abelian.shortExact_image_ι_isoToQuotientImage`, `PaperLib.CategoryTheory.Abelian.isIso_iff_isZero_quotientKernel_and_quotientImage`: transported four-term subquotient exactness, short-exact image factorizations through `Limits.image ω`, and invertibility criterion.
- `PaperLib.CategoryTheory.Abelian.isNoetherianObject_iff_isArtinianObject_op`, `PaperLib.CategoryTheory.Abelian.isArtinianObject_iff_isNoetherianObject_op`, `PaperLib.CategoryTheory.Abelian.isIso_of_isArtinianObject_of_mono`, `PaperLib.CategoryTheory.Abelian.isIso_of_isArtinianObject_of_isZero_kernel`, `PaperLib.CategoryTheory.Abelian.isIso_of_isNoetherianObject_of_epi`, `PaperLib.CategoryTheory.Abelian.isIso_of_isNoetherianObject_of_isZero_cokernel`, `PaperLib.CategoryTheory.Abelian.isIso_iff_isZero_kernel_of_isArtinianObject`, `PaperLib.CategoryTheory.Abelian.isIso_iff_isZero_cokernel_of_isNoetherianObject`, `PaperLib.CategoryTheory.Abelian.isIso_iff_isZero_kernel_and_cokernel`, `PaperLib.CategoryTheory.Abelian.moduleCat_isIso_iff_isZero_kernel_and_cokernel`: opposite chain-condition duality and endomorphism invertibility criteria for Artinian, Noetherian, finite-length, and finite-dimensional objects.
- `PaperLib.CategoryTheory.Abelian.ratShearEndomorphism_isIso`, `PaperLib.CategoryTheory.Abelian.mulTwoIntEndomorphism_sharpness`: concrete endomorphism invertibility and hypothesis sharpness results in `ModuleCat ℚ` and `ModuleCat ℤ`.

**Literature-linked results**

- *theorem, close match* — Proves exactness of the six-term kernel-cokernel composition sequence, the third isomorphism theorem for images, and finite-length endomorphism index identities. (4 declarations; Weibel 1994; Grothendieck 1957)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*


### Complex Analytic Subspaces, Dimension, Singular Locus, and Reduced Germs

`PaperLib.AlgebraicGeometry.VanishingCycles.ComplexAnalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VanishingCycles/ComplexAnalytic.lean) · 49 public theorems · 12 definitions · 680 lines

This module develops foundational definitions and basic properties for complex analytic geometry on open subsets $\mathcal{U} \subseteq \mathbb{C}^m$ (`EuclideanSpace ℂ (Fin m)`), using the integral-domain instance on scalar analytic germs from `PaperLib.Analysis.Analytic.GermRing`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ComplexAnalytic.IsClosedComplexAnalyticIn`: closed complex analytic subsets of an open set $\mathcal{U} \subseteq \mathbb{C}^m$.
- `PaperLib.ComplexAnalytic.zeroLocus`: the zero locus $V_{\mathcal{U}}(f)$ of $f : \mathbb{C}^m \to \mathbb{C}$ in $\mathcal{U}$.
- `PaperLib.ComplexAnalytic.IsAnalyticallyIrreducibleIn`, `PaperLib.ComplexAnalytic.IsAnalyticIrreducibleComponentOf`: analytic irreducibility and irreducible components in $\mathcal{U}$.
- `PaperLib.ComplexAnalytic.complexAnalyticDim`, `PaperLib.ComplexAnalytic.analyticSingularLocus`: complex analytic dimension in $\mathrm{WithBot}\,\mathbb{N}$ and geometric singular locus via `TauCeti.IsAnalyticSubmanifold`.
- `PaperLib.ComplexAnalytic.IsNowhereLocallyConstantOn`, `PaperLib.ComplexAnalytic.criticalZeroLocus`, `PaperLib.ComplexAnalytic.IsReducedAnalyticOn`: nowhere locally constant holomorphic functions, coordinate-free critical zero locus via `fderiv`, and radical principal germ ideals.
- `PaperLib.ComplexAnalytic.coordZero`, `PaperLib.ComplexAnalytic.coordZeroSq`: coordinate benchmarks $z \mapsto z_0$ and $z \mapsto z_0^2$ on $\mathbb{C}^{n+1}$.

**Main results**

- `PaperLib.ComplexAnalytic.IsClosedComplexAnalyticIn.inter`, `PaperLib.ComplexAnalytic.IsClosedComplexAnalyticIn.union`, `PaperLib.ComplexAnalytic.isClosedComplexAnalyticIn_zeroLocus`: closure under finite intersections, finite unions, and holomorphic zero loci.
- `PaperLib.ComplexAnalytic.complexAnalyticDim_le`, `PaperLib.ComplexAnalytic.complexAnalyticDim_of_isAnalyticSubmanifold`, `PaperLib.ComplexAnalytic.analyticSingularLocus_eq_empty_of_isAnalyticSubmanifold`: dimension bounds and submanifold computations.
- `PaperLib.ComplexAnalytic.isNowhereLocallyConstantOn_iff_analyticGerms`: germ characterization of nowhere locally constant functions.
- `PaperLib.ComplexAnalytic.isAnalyticallyIrreducibleIn_self`, `PaperLib.ComplexAnalytic.complexAnalyticDim_eq`: analytic identity irreducibility and dimension of nonempty preconnected open sets.
- `PaperLib.ComplexAnalytic.isReducedAnalyticOn_coordZero`, `PaperLib.ComplexAnalytic.not_isReducedAnalyticOn_coordZeroSq`, `PaperLib.ComplexAnalytic.complexAnalyticDim_zeroLocus_coordZero`: coordinate hyperplane and double-hyperplane benchmarks.

**Literature-linked results**

- *theorem, close match* — Establishes closure properties of complex analytic subsets, dimension bounds, analytic identity irreducibility, and reducedness benchmarks for coordinate projections. (11 declarations; Grauert & Remmert 1984; Milnor 1969)

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*


### Classification and Local L-Factors of Weight-Monodromy Pure Weil–Deligne Representations

`PaperLib.AlgebraicGeometry.VanishingCycles.IgusaLubinTate.LocalCompatibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VanishingCycles/IgusaLubinTate/LocalCompatibility.lean) · 13 public theorems · 5 definitions · 1,439 lines

This module constructs Frobenius-homogeneous Jordan-chain bases and classifies finite-dimensional Frobenius-semisimple Weil–Deligne representations $(\rho, N)$ of $\mathbb{Z}$ satisfying Frobenius weight-monodromy purity for a non-torsion scale parameter $q_{1/2} \in k^\times$, determining their Jordan partitions, monodromy power ranks, Weil–Deligne isomorphism classes, and inverse local $L$-factors, both in a single $\alpha q_{1/2}^{\mathbb{Z}}$-orbit and across finite multi-orbit direct-sum decompositions.

**Main results**

- `exists_homogeneous_jordanChainBasis`: existence of a Jordan-chain basis for $N$ whose chain heads are Frobenius eigenvectors in a single $\alpha q_{1/2}^{\mathbb{Z}}$-orbit.
- `weilDeligne_classification_of_isWeightMonodromyPure`: classification and inverse local $L$-factor determination for weight-monodromy pure representations in a single $\alpha q_{1/2}^{\mathbb{Z}}$-orbit against a centered segment family.
- `weilDeligne_multiOrbit_classification`: extension to finite direct-sum decompositions over pairwise disjoint $\alpha_c q_{1/2}^{\mathbb{Z}}$-orbits.
- `localCompatibility_steinberg_unconditional`: automatic weight-monodromy purity, $\mathrm{Sp}^{\circ}_{q_{1/2}, \alpha}(n)$ isomorphism, and inverse local $L$-factor for $n$-dimensional Steinberg representations with $N^{n - 1} \neq 0$.
- `localCompatibility_unramified_unconditional`: monodromy vanishing ($N = 0$), trivial-monodromy decomposition, and inverse local $L$-factor $(1 - \alpha X)^n$ when $\rho(\Phi) = \alpha \cdot 1$ and $q_{1/2}^2 \neq 1$.

**Literature-linked results**

- *theorem, close match* — Proves the single-orbit and multi-orbit classification theorems, Steinberg and unramified characterizations, and product representation and orbit-restriction lemmas in `PaperLib.AlgebraicGeometry.VanishingCycles.IgusaLubinTate.LocalCompatibility`. (13 declarations; Caraiani 2012; Harris & Taylor 2002)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Caraiani 2012](https://doi.org/10.1215/00127094-1723706), *Local-global compatibility and the action of monodromy on nearby cycles*


### Weight-Monodromy Purity, Caraiani's Rank Formula, and Centered Special Representations

`PaperLib.AlgebraicGeometry.VanishingCycles.IgusaLubinTate.WeightMonodromyPurity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VanishingCycles/IgusaLubinTate/WeightMonodromyPurity.lean) · 37 public theorems · 11 definitions · 841 lines

This module develops the weight-monodromy combinatorics and Frobenius weight purity underlying Harris–Taylor and Caraiani's local-global compatibility:

1. Monodromy weight-graded dimensions `monodromyGradedDim`, Hard Lefschetz symmetry, unique partition recovery $m_L = d_{L-1} - d_{L+1}$, Caraiani's exact power-rank formula $\dim_k \mathrm{im}(N^r) = d_r + 2 \sum_{j > r} d_j$, and weight-monodromy rigidity.
2. Centered special representations $\mathrm{Sp}^{\circ}_{q_{1/2}, \alpha}(n)$ and direct-sum segment families, explicit Jordan-chain bases, exact local Weil–Deligne inverse $L$-factors, and Frobenius weight-monodromy purity `IsWeightMonodromyPure`.

**Public declarations** (extracted from source; the module docstring lists none)

`monodromyGradedDim`, `monodromyGradedDim_def`, `jordanWeightMult`, `jordanWeightMult_def`, `jordanBlockCount`, `jordanBlockCount_def`, `monodromyGradedDim_eq_jordanWeightMult`, `monodromyGradedDim_indep_center`, `jordanWeightMult_neg`, `monodromyGradedDim_neg`, `jordanBlockCount_add_weightMult_succ`, `jordanBlockCount_eq_weightMult_sub`, `finrank_range_pow_eq_segmentMonodromyRank`, `caraiani_rank_pow_eq_weightSum`, `caraiani_rank_pow_eq_monodromyGradedDim`, `jordanBlockCount_eq_of_weightMult_eq`, `weightEigenvalue`, `weightEigenvalue_def`, `weightEigenvalue_injective`, `centeredSp`, `centeredSp_apply`, `centeredSp_apply_one`, `isMonodromy_centeredSp`, `isWeilDeligne_centeredSp`, `segmentWeightMult`, `segmentWeightMult_def`, `centeredSegmentFamilyRep`, `centeredSegmentFamilyRep_apply`, `isMonodromy_centeredSegmentFamilyRep`, `isWeilDeligne_centeredSegmentFamilyRep`, `mapsTo_weightEigenspace_of_isMonodromy`, `mapsTo_weightEigenspace_pow_of_isMonodromy`, `segmentBasisVec`, `segmentBasisVec_apply`, `segmentFamilyMonodromy_pow_head`, `segmentFamilyJordanChainBasis`, `segmentFamilyJordanChainBasis_len`, `segmentFamilyJordanChainBasis_head`, `monodromyGradedDim_segmentFamilyMonodromy`, `weilDeligneInvLFactor_centeredSegmentFamilyRep` …

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.VanishingCycles.IgusaLubinTate.WeightMonodromyPurity` covering weight-monodromy graded dimensions, Hard Lefschetz partition recovery, Caraiani's rank formula, and centered Zelevinsky special representations. (37 declarations; Caraiani 2012; Harris & Taylor 2002; Deligne 2009)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Caraiani 2012](https://doi.org/10.1215/00127094-1723706), *Local-global compatibility and the action of monodromy on nearby cycles*; [Deligne 2009](https://doi.org/10.1007/978-3-540-37855-6_7), *Les Constantes des Equations Fonctionnelles des Fonctions L*


### Grothendieck Monodromy, Frobenius-Semisimplification, and Special Representations

`PaperLib.AlgebraicGeometry.VanishingCycles.IgusaLubinTate.WeilDeligneMonodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VanishingCycles/IgusaLubinTate/WeilDeligneMonodromy.lean) · 65 public theorems · 19 definitions · 1,497 lines

Algebraic theory of Weil–Deligne representations over an arbitrary field $k$ (and char-$0$ fields for truncated matrix logarithms and exponentials): Grothendieck $\ell$-adic quasi-unipotency for tame inertia ($\sigma \tau \sigma^{-1} = \tau^q$, $q \ge 2$), truncated `nilpotentLog` / `nilpotentExp` and smooth Weil–Deligne construction, Frobenius-semisimplification via generalized-eigenspace shifting and Jordan–Chevalley decomposition, special representations $\mathrm{Sp}(n)$ with explicit monodromy weight filtrations and local inverse $L$-factors $1 - q^{-(n-1)} X$, Zelevinsky segment partition matching, Steinberg $\mathrm{Sp}(n)$ uniqueness, and concrete rational witnesses for $n = 3, q = 2$.

**Public declarations** (extracted from source; the module docstring lists none)

`isTameWeilPair_inv_iff_conj_eq_pow`, `hasEigenvector_pow_of_tameComm`, `hasEigenvalue_pow_of_tameComm`, `hasEigenvalue_pow_pow_of_tameComm`, `tameOrderBound`, `tameOrderBound_def`, `tameOrderBound_pos`, `sub_pow_dvd_tameOrderBound`, `eigenvalue_pow_tameOrderBound_eq_one`, `exists_pow_eq_one_of_tameComm`, `pow_tameOrderBound_sub_one_pow_finrank_eq_zero_of_splits`, `pow_tameOrderBound_sub_one_pow_finrank_eq_zero`, `grothendieck_quasi_unipotent`, `nilpotentLog`, `nilpotentLog_def`, `nilpotentExp`, `nilpotentExp_def`, `nilpotentLog_one`, `nilpotentExp_zero`, `isNilpotent_nilpotentLog`, `conj_nilpotentLog`, `conj_nilpotentExp`, `nilpotentLog_pow_eq_zero`, `nilpotentExp_nilpotentLog`, `nilpotentLog_nilpotentExp`, `nilpotentExp_add_of_commute`, `nilpotentLog_mul_of_commute`, `nilpotentLog_pow`, `monodromy_conj_of_tame_generator`, `weilDeligneRep`, `weilDeligneRep_apply`, `isMonodromy_weilDeligneRep`, `isWeilDeligne_weilDeligneRep`, `isSmoothWeilDeligne_weilDeligneRep`, `HasJordanDecomposition`, `hasJordanDecomposition_of_isAlgClosed`, `pow_sub_smul_comp_of_monodromy`, `mapsTo_ker_pow_of_monodromy`, `frobenius_jordan_monodromy`, `frobeniusSemisimplify` …

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.VanishingCycles.IgusaLubinTate.WeilDeligneMonodromy` covering Grothendieck l-adic quasi-unipotency on tame inertia, truncated nilpotent logarithms, Frobenius-semisimplification, and special Weil-Deligne representations. (65 declarations; Deligne 2009; Harris & Taylor 2002; Bushnell & Henniart 2006)

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Deligne 2009](https://doi.org/10.1007/978-3-540-37855-6_7), *Les Constantes des Equations Fonctionnelles des Fonctions L*


### Milnor and Tjurina Algebras, Saito Quasihomogeneity, and ADE Singularities

`PaperLib.AlgebraicGeometry.VanishingCycles.MilnorTjurinaQuasihomog.MilnorTjurinaSaito` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VanishingCycles/MilnorTjurinaQuasihomog/MilnorTjurinaSaito.lean) · 61 public theorems · 33 definitions · 1,454 lines

This module develops the commutative-algebraic theory of isolated hypersurface singularities: Milnor and Tjurina algebras, right- and contact-equivalence invariance, Saito's quasihomogeneous equality $\mu(f) = \tau(f)$, the Milnor--Orlik weighted-homogeneous product formula via graded Hilbert--Poincaré power series, Sebastiani--Thom quadratic suspension, and exact computations for the Arnold--Brieskorn simple ($A_k, D_k, E_6, E_7, E_8$) plane-curve and surface singularities.

**Public declarations** (extracted from source; the module docstring lists none)

`jacobianIdeal`, `jacobianIdeal_def`, `tjurinaIdeal`, `tjurinaIdeal_def`, `MilnorAlgebra`, `TjurinaAlgebra`, `formalJacobianIdeal`, `formalJacobianIdeal_def`, `formalTjurinaIdeal`, `formalTjurinaIdeal_def`, `jacobianIdeal_le_tjurinaIdeal`, `formalJacobianIdeal_le_formalTjurinaIdeal`, `milnorNumber`, `milnorNumber_def`, `tjurinaNumber`, `tjurinaNumber_def`, `HasFiniteMilnorNumber`, `hasFiniteMilnorNumber_def`, `formalMilnorNumber`, `formalMilnorNumber_def`, `formalTjurinaNumber`, `formalTjurinaNumber_def`, `tjurinaNumber_le_milnorNumber`, `formalTjurinaNumber_le_formalMilnorNumber`, `hasFiniteMilnorNumber_iff_finite`, `milnorNumber_eq_finrank_of_finite`, `pderiv_algHom_apply`, `pderiv_algEquiv_apply`, `jacobianIdeal_algEquiv`, `milnorAlgebraEquivOfAlgEquiv`, `milnorAlgebraEquivOfAlgEquiv_apply`, `milnorNumber_algEquiv`, `tjurinaIdeal_unit_mul`, `tjurinaIdeal_contactEquiv`, `tjurinaAlgebraEquivOfContactEquiv`, `tjurinaAlgebraEquivOfContactEquiv_apply`, `tjurinaNumber_contactEquiv`, `formalTjurinaIdeal_unit_mul`, `formalTjurinaAlgebraEquivOfUnitMul`, `formalTjurinaAlgebraEquivOfUnitMul_apply` …

**Literature-linked results**

- *theorem, close match* — Proves right- and contact-equivalence invariance of Milnor and Tjurina algebras, Saito's quasihomogeneous equality mu(f) = tau(f), the Milnor-Orlik weighted-homogeneous formula, and exact ADE Milnor/Tjurina numbers. (5 declarations; Saito 1971; Milnor & Orlik 1970; Arnold, Gusein-Zade & Varchenko 1985)

**Sources**: [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Greuel, Lossen & Shustin 2025](https://doi.org/10.1007/978-3-031-86043-0), *Introduction to Singularities and Deformations*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Saito 1971](https://doi.org/10.1007/bf01405360), *Quasihomogene isolierte Singularitäten von Hyperflächen*; [Milnor & Orlik 1970](https://doi.org/10.1016/0040-9383(70)90061-3), *Isolated singularities defined by weighted homogeneous polynomials*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*


### Milnor Lattices, Picard–Lefschetz Monodromy Reflections, ADE Coxeter Spectra, and Thom–Sebastiani

`PaperLib.AlgebraicGeometry.VanishingCycles.PicardLefschetz.MilnorLatticeMonodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VanishingCycles/PicardLefschetz/MilnorLatticeMonodromy.lean) · 74 public theorems · 39 definitions · 1,489 lines

Lattice-theoretic and algebraic foundations of Picard–Lefschetz monodromy for isolated hypersurface singularities over arbitrary commutative rings and $\mathbb{Z}$ under standard Lean axioms (in `PaperLib.AlgebraicGeometry.PicardLefschetz`):

1. `plSign`, `plParitySign`, and `VanishingCycleLattice R L` (even symmetric & odd alternating).
2. `picardLefschetzReflection Λ hδ`, `picardLefschetz_preserves_intersectionForm`, and `picardLefschetzIsometryEquiv`.
3. Orthogonal commutation, braid relation $s_{\delta_1} s_{\delta_2} s_{\delta_1} = s_{\delta_2} s_{\delta_1} s_{\delta_2}$, and conjugation naturality.
4. ADE Milnor lattices ($A_k$, $D_k$, $E_6$ via `Matrix.toBilin'` and `-CartanMatrix.{A,D}` bridges), Coxeter monodromy traces (`-1`), characteristic polynomials, and finite orders.
5. Brieskorn–Thom–Sebastiani tensor-product monodromy `thomSebastianiMonodromy` and $E_6 \simeq -(A_2 \otimes A_3)$.
6. Even-dimensional (`A_2`, `D_4`, `E_6`) and odd-dimensional symplectic (`Fin 2 → ℤ`) witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`plSign`, `plSign_def`, `plSign_sq`, `plSign_mul_self`, `plSign_even_eq`, `plSign_zero`, `plSign_one`, `plSign_two`, `plSign_three`, `plParitySign`, `plParitySign_def`, `plParitySign_even`, `plParitySign_odd`, `plParitySign_sq`, `VanishingCycleLattice`, `IsEvenSymmetric`, `isEvenSymmetric_def`, `IsSkewSymmetric`, `isSkewSymmetric_def`, `isEvenSymmetric_of_even`, `isSkewSymmetric_of_odd`, `form_symm_of_even`, `form_skew_of_odd`, `form_eq_zero_comm`, `self_intersection_even`, `self_intersection_odd`, `picardLefschetzReflection`, `picardLefschetzReflection_apply`, `picardLefschetzReflection_symm_apply`, `picardLefschetzReflection_self_even`, `picardLefschetzReflection_self_odd`, `picardLefschetzReflection_involutive_of_even`, `picardLefschetzReflection_sq_of_even`, `picardLefschetzReflection_pow_of_odd`, `picardLefschetzReflection_of_ortho`, `picardLefschetz_preserves_intersectionForm`, `picardLefschetzIsometryEquiv`, `picardLefschetzIsometryEquiv_apply`, `picardLefschetzReflection_comm_of_ortho`, `picardLefschetzReflection_braid` …

**Literature-linked results**

- *theorem, close match* — Establishes Picard-Lefschetz reflection isometry and braid relations, ADE Coxeter monodromy characteristic polynomials, and Thom-Sebastiani monodromy eigenvalue factorization. (6 declarations; Arnold, Gusein-Zade & Varchenko 1985; Sebastiani & Thom 1971)

**Sources**: [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Sebastiani & Thom 1971](https://doi.org/10.1007/bf01390095), *Un résultat sur la monodromie*


