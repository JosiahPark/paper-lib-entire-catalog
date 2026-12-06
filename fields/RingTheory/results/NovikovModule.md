# Novikov Module

Area `PaperLib.RingTheory.NovikovModule` of DeepMind's PaperLib: 8 modules, 360 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FilteredHomology/IsomorphismLifting` | 21 | Filtered Isomorphism Lifting and Successive-Approximation Acyclicity |
| `FilteredHomology/QuasiIsomorphism` | 43 | Coproducts, Mapping Cones, and Filtered Quasi-Isomorphism Lifting |
| `FilteredHomology/SliceOperators` | 46 | Window Quotients, Associated Graded Symbol Maps, and Perturbation Invariance |
| `Functoriality` | 64 | Functoriality, Torsor Pushforward, and Finite-Index Descent for Novikov Modules |
| `Perturbation/Contraction` | 26 | Filtered Homological Perturbation on Completed Novikov Modules |
| `Perturbation/NeumannSeries` | 22 | Two-Sided Neumann Invertibility and Geometric Series on Novikov Modules |
| `Perturbation/StepFiltration` | 48 | Discrete Potential Step Filtrations and Potential-Shift Operators |
| `PotentialOrder` | 90 | Supremal Potential Levels, Leading Parts, Graded Fibres, and Uniform Completion |

### Filtered Isomorphism Lifting and Successive-Approximation Acyclicity

`PaperLib.RingTheory.NovikovModule.FilteredHomology.IsomorphismLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovModule/FilteredHomology/IsomorphismLifting.lean) · 21 public theorems · 2 definitions · 387 lines

On a completed Novikov module $\widehat{M}_R(F)$ (`TauCeti.NovikovModule R F`), completeness and separatedness of the discrete potential step filtration $V_n(F; C_0, \eta) = U_{C_0 - n\eta}^R(F)$ for any window width $\eta > 0$ allow injectivity, surjectivity, bijectivity, topological homeomorphism, and differential acyclicity to be lifted from finite-window slices $\overline{f}_{C, \eta}$ (`windowMap`) to stage restrictions $f^{\le C_0}$ (`restrictPotentialSubmodule`) and global maps on $\widehat{M}_R(F)$.

**Main declarations**

- `NovikovModule.mem_potentialSubmodule_sub_mul_iff_of_injective_windowMap`, `NovikovModule.injective_restrictPotentialSubmodule_of_injective_windowMap`, `NovikovModule.injective_of_forall_injective_windowMap`, `NovikovModule.surjective_restrictPotentialSubmodule_of_surjective_windowMap`, `NovikovModule.map_potentialSubmodule_eq_of_surjective_windowMap`, `NovikovModule.surjective_of_forall_surjective_windowMap`, `NovikovModule.bijective_of_forall_bijective_windowMap`, `NovikovModule.image_potentialSubmodule_eq_of_forall_surjective_windowMap`, `NovikovModule.mem_potentialSubmodule_iff_of_forall_bijective_windowMap`, `NovikovModule.linearEquivOfBijectiveWindowMap`, `NovikovModule.hasPotentialShift_linearEquivOfBijectiveWindowMap_symm`, `NovikovModule.continuousLinearEquivOfBijectiveWindowMap`, `NovikovModule.image_potentialSubmodule_eq_of_forall_bijective_windowMap`: filtered injectivity, surjectivity, filtration reflection, and topological isomorphism lifting from window slices.
- `NovikovModule.subsingleton_homology_iff_ker_le_range`, `NovikovModule.ker_le_range_restrictPotentialSubmodule_of_acyclic_windowMap`, `NovikovModule.ker_eq_range_restrictPotentialSubmodule_of_acyclic_windowMap`, `NovikovModule.subsingleton_homology_restrictPotentialSubmodule`, `NovikovModule.ker_le_range_of_forall_acyclic_windowMap`, `NovikovModule.ker_eq_range_of_forall_acyclic_windowMap`, `NovikovModule.subsingleton_homology_of_forall_acyclic_windowMap`: stage and global acyclicity and homology vanishing via successive approximation along descending windows.

**Literature-linked results**

- *theorem, close match* — Successive-approximation lifting of injectivity, surjectivity, filtration preservation, continuous linear homeomorphisms, and differential acyclicity from finite-window quotients `U_C / U_{C - η}` to completed Novikov modules. (21 declarations; Fukaya, Oh, Ohta & Ono 2010; Usher 2008; Usher 2010; Weibel 1994)

**Sources**: [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Usher 2008](https://doi.org/10.1112/s0010437x08003564), *Spectral numbers in Floer theories*; [Usher 2010](https://doi.org/10.1142/s1793525310000331), *Duality in filtered Floer–Novikov complexes*


### Coproducts, Mapping Cones, and Filtered Quasi-Isomorphism Lifting

`PaperLib.RingTheory.NovikovModule.FilteredHomology.QuasiIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovModule/FilteredHomology/QuasiIsomorphism.lean) · 43 public theorems · 10 definitions · 645 lines

On binary coproducts of potential-weighted generator sets `Sum.elim F₁ F₀`, the completed Novikov module splits canonically as a continuous $R$-linear homeomorphism $\widehat{M}_R(F_1 \sqcup F_0) \simeq_{L, R} \widehat{M}_R(F_1) \times \widehat{M}_R(F_0)$ (`sumPotentialsContinuousLinearEquiv`), preserving every potential stage $U_C^R$ and every finite-window quotient $U_C^R / U_{C - \eta}^R$ (`sumWindowQuotientLinearEquiv`). Transporting `LinearMap.mappingCone d₁ d₀ φ` across this splitting yields the filtered mapping cone `sumMappingCone d₁ d₀ φ`, reducing filtered quasi-isomorphism lifting (`bijective_homologyMap_of_forall_bijective_windowMap`, `homologyEquivOfBijectiveWindowMap`) to global acyclicity of `sumMappingCone`.

**Main declarations**

- `NovikovModule.sumPotentialsLinearEquiv`, `NovikovModule.mem_potentialFiltration_sum_iff`, `NovikovModule.mem_potentialSubmodule_sum_iff`, `NovikovModule.map_sumPotentialsLinearEquiv_potentialSubmodule`, `NovikovModule.continuous_sumPotentialsLinearEquiv`, `NovikovModule.continuous_sumPotentialsLinearEquiv_symm`, `NovikovModule.sumPotentialsContinuousLinearEquiv`, `NovikovModule.sumPotentialSubmoduleLinearEquiv`, `NovikovModule.sumWindowQuotientLinearEquiv`, `NovikovModule.sumMappingCone`, `NovikovModule.sumMappingCone_comp_self`, `NovikovModule.hasPotentialShift_sumMappingCone`, `NovikovModule.ker_le_range_sumMappingCone_iff`, `NovikovModule.windowMap_sumMappingCone`, `NovikovModule.bijective_homologyMap_of_forall_bijective_windowMap`, `NovikovModule.homologyEquivOfBijectiveWindowMap`, `NovikovModule.homologyEquivOfBijectiveWindowMap_mk`: binary coproduct splittings, filtered mapping cone, and filtered quasi-isomorphism lifting from window slices.
- `NovikovModule.pairNatPotential`, `NovikovModule.pairLevelwiseDiff`, `NovikovModule.pairLevelwiseHomotopy`, `NovikovModule.pairContractingPerturb`, `NovikovModule.ker_eq_range_pairDeformedDiff`, `NovikovModule.subsingleton_homology_pairDeformedDiff`, `NovikovModule.instNontrivialZeroHomologyNegNatPotential`, `NovikovModule.bijective_homologyMap_id_add_negDownwardShift`: active `[Nontrivial]` acyclicity and quasi-isomorphism witnesses.

**Literature-linked results**

- *theorem, close match* — Filtration and window compatibility of binary Novikov coproducts, mapping-cone acyclicity criterion, and filtered quasi-isomorphism lifting from window slices `U_C / U_{C - η}` to global homology. (43 declarations; Fukaya, Oh, Ohta & Ono 2010; Weibel 1994; Usher 2010)

**Sources**: [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Usher 2010](https://doi.org/10.1142/s1793525310000331), *Duality in filtered Floer–Novikov complexes*


### Window Quotients, Associated Graded Symbol Maps, and Perturbation Invariance

`PaperLib.RingTheory.NovikovModule.FilteredHomology.SliceOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovModule/FilteredHomology/SliceOperators.lean) · 46 public theorems · 6 definitions · 557 lines

An $R$-linear map $f : \widehat{M}_R(F_1) \to \widehat{M}_R(F_0)$ of potential shift at most $0$ (`TauCeti.NovikovModule.HasPotentialShift f 0`) preserves `potentialSubmodule` and `strictPotentialSubmodule` at every cutoff $C \in \mathbb{R}$, restricting to stage maps $U_C^R(F_1) \to U_C^R(F_0)$ (`restrictPotentialSubmodule`) and descending both to finite-window quotients $U_C^R(F) / U_{C - \eta}^R(F)$ (`WindowQuotient`, `windowMap`) and associated graded modules $\mathrm{gr}_C\,\widehat{M}_R(F)$ (`associatedGradedMap`, `associatedGradedFiberMap`).

**Main declarations**

- `NovikovModule.WindowQuotient`, `NovikovModule.HasPotentialShift.mem_potentialSubmodule_of_nonpos`, `NovikovModule.HasPotentialShift.mem_potentialSubmodule_zero`, `NovikovModule.HasPotentialShift.mem_strictPotentialSubmodule`, `NovikovModule.HasPotentialShift.mem_strictPotentialSubmodule_zero`, `NovikovModule.restrictPotentialSubmodule`, `NovikovModule.windowMap`, `NovikovModule.associatedGradedMap`, `NovikovModule.associatedGradedFiberMap`, `NovikovModule.associatedGradedFiberMap_apply_eq_sum`, `NovikovModule.instSubsingletonWindowQuotientZero`, `NovikovModule.restrictPotentialSubmodule_comp_self`, `NovikovModule.windowMap_comp_self`, `NovikovModule.associatedGradedMap_comp_self`, `NovikovModule.restrictPotentialSubmodule_comp_eq_of_comp_eq`, `NovikovModule.windowMap_comp_eq_of_comp_eq`: window quotients, stage restrictions, associated graded symbol maps, fibre kernel formulas, and differential/chain-map compatibility.
- `NovikovModule.associatedGradedMapOfMapsTo`, `NovikovModule.associatedGradedMap_add_of_mapsTo_strictPotentialSubmodule`, `NovikovModule.hasPotentialShift_add_zero_of_neg`, `NovikovModule.associatedGradedMap_add_of_hasPotentialShift_neg`, `NovikovModule.windowMap_add_of_hasPotentialShift_neg`: levelwise and uniform negative-shift perturbation invariance of associated graded and finite-window slices.

**Literature-linked results**

- *theorem, close match* — Functoriality and differential compatibility of stage, window, and associated graded slice operators, explicit matrix-kernel formulas on potential fibres, and invariance of graded/window slices under strictly potential-lowering perturbations. (46 declarations; Fukaya, Oh, Ohta & Ono 2010; Usher 2008; Usher 2010)

**Sources**: [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Usher 2008](https://doi.org/10.1112/s0010437x08003564), *Spectral numbers in Floer theories*; [Usher 2010](https://doi.org/10.1142/s1793525310000331), *Duality in filtered Floer–Novikov complexes*


### Functoriality, Torsor Pushforward, and Finite-Index Descent for Novikov Modules

`PaperLib.RingTheory.NovikovModule.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovModule/Functoriality.lean) · 64 public theorems · 9 definitions · 1,175 lines

This module develops covariant and contravariant functoriality of completed Novikov modules `TauCeti.NovikovModule` along generator maps, equivariant torsor pushforwards over rescaled period homomorphisms, and restriction of scalars along finite-index subgroups of the period group.

**Main declarations**

- `NovikovModule.CutoffProper`, `NovikovModule.cutoffProper_def`, `NovikovModule.cutoffProper_iff`, `NovikovModule.mapDomain`, `NovikovModule.finite_support_inter_preimage_singleton`, `NovikovModule.finsum_mapDomain_mem`, `NovikovModule.mapDomain_mem_potentialFiltration`, `NovikovModule.continuous_mapDomain`, `NovikovModule.mapDomain_eq_kernelMap`.
- `NovikovModule.comapDomain`, `NovikovModule.precomp_mem`, `NovikovModule.comapDomain_mapDomain_of_injective`, `NovikovModule.comapDomain_mem_potentialFiltration`, `NovikovModule.continuous_comapDomain`.
- `NovikovModule.torsorMap`, `NovikovModule.exists_potential_affine_torsorMap`, `NovikovModule.coordinates_mapDomain_torsorMap`, `NovikovModule.mapDomain_torsorMap_smul`, `NovikovModule.novikovMapDomain`, `NovikovModule.novikovMapDomain_basis`.
- `NovikovModule.moduleAddSubgroup`, `NovikovModule.cosetCoordinatesLinearEquiv`, `NovikovModule.cosetBasis`, `NovikovModule.cosetBasis_apply`, `NovikovModule.coeff_cosetBasis_repr`, `NovikovModule.finrank_novikovSeries_addSubgroup`.

**Literature-linked results**

- *theorem, close match* — Finiteness of cutoff-proper support fibres, continuity and filtration-shift laws of `mapDomain` and `comapDomain`, semilinearity of torsor pushforwards over rescaled Novikov rings, and free basis rank `|ι| · [H : K]` under finite-index subgroup restriction. (64 declarations; Hofer & Salamon 1995; Fukaya, Oh, Ohta & Ono 2010; Usher 2008; Ranicki 1995)

**Sources**: [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*; [Usher 2008](https://doi.org/10.1112/s0010437x08003564), *Spectral numbers in Floer theories*; [Ranicki 1995](https://doi.org/10.1016/0040-9383(94)00036-k), *Finite domination and Novikov rings*


### Filtered Homological Perturbation on Completed Novikov Modules

`PaperLib.RingTheory.NovikovModule.Perturbation.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovModule/Perturbation/Contraction.lean) · 26 public theorems · 5 definitions · 433 lines

Given a linear contraction `c : TauCeti.LinearContraction dM dN` of a square-zero differential module `(M, dM)` onto `(N, dN)`, the projection and inclusion induce an `R`-linear homology isomorphism `c.homologyEquiv`. When `M = NovikovModule R F` is a completed Novikov module, `c` is a special contraction (`TauCeti.LinearSpecialContraction`) whose homotopy `h` has potential shift at most `Ch`, and a differential perturbation `δ` (`(dM + δ)² = dM²`) has potential shift at most `Cδ` with `Cδ + Ch < 0`, the composite `δ * h` is strictly potential-contracting. Neumann invertibility of `1 + δ * h` then yields the filtered homological perturbation contraction `c.perturbNovikov`, convergent `HasSum`/`tsum` expansions and truncation error bounds for `c.perturbationSeries δ`, preservation of the shift bound `Ch` by the perturbed homotopy, and the perturbed homology isomorphism `c.perturbedHomologyEquiv`.

**Main declarations**

- `TauCeti.LinearContraction.homologyEquiv`, `TauCeti.LinearContraction.homologyEquiv_apply_mk`, `TauCeti.LinearContraction.homologyEquiv_symm_apply_mk`: homology equivalence induced by any linear contraction of a square-zero differential module.
- `TauCeti.LinearSpecialContraction.hasPotentialShift_mul_homotopy`, `TauCeti.LinearSpecialContraction.isUnit_one_add_mul_homotopy_of_hasPotentialShift`, `TauCeti.LinearSpecialContraction.hasPotentialShift_perturbationSeries`, `TauCeti.LinearSpecialContraction.summable_perturbationSeries_terms`, `TauCeti.LinearSpecialContraction.hasSum_perturbationSeries_apply`, `TauCeti.LinearSpecialContraction.perturbationSeries_apply_eq_tsum`, `TauCeti.LinearSpecialContraction.perturbationSeries_apply_sub_sum_mem_potentialFiltration`, `TauCeti.LinearSpecialContraction.perturbNovikov`, `TauCeti.LinearSpecialContraction.hasPotentialShift_perturbNovikov_homotopy`, `TauCeti.LinearSpecialContraction.perturbedHomologyEquiv`: filtered homological perturbation of special contractions on completed Novikov modules whenever $C_\delta + C_h < 0$, together with the induced homology isomorphism when $d_M^2 = 0$.
- `TauCeti.NovikovModule.downwardShift`, `TauCeti.NovikovModule.negDownwardShift`, `TauCeti.NovikovModule.hasPotentialShift_downwardShift`, `TauCeti.NovikovModule.isStrictlyContracting_negDownwardShift`, `TauCeti.NovikovModule.ringInverse_one_add_negDownwardShift_single_val`, `TauCeti.NovikovModule.hasPotentialShift_neg_id`, `TauCeti.NovikovModule.not_isStrictlyContracting_neg_id`, `TauCeti.NovikovModule.not_isUnit_one_add_neg_id`: nontrivial positive and negative witnesses on $\widehat{M}_{\mathbb{Z}}(n \mapsto -n)$ separating strict potential contraction from shift-$0$ maps.

**Literature-linked results**

- *theorem, exact match* — Convergence of the homological perturbation series `∑ (-δ h)^k`, preservation of homotopy potential-shift bounds when `C_δ + C_h < 0`, and induced homology isomorphism under filtered differential perturbations on completed Novikov modules. (26 declarations; Crainic 2004; Kassel 1990; Fukaya, Oh, Ohta & Ono 2010)

**Sources**: [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Crainic 2004](https://doi.org/10.48550/arxiv.math/0403266), *On the perturbation lemma, and deformations*; [Kassel 1990](https://doi.org/10.1515/crll.1990.408.159), *Homologie cyclique, caractère de Chern et lemme de perturbation.*


### Two-Sided Neumann Invertibility and Geometric Series on Novikov Modules

`PaperLib.RingTheory.NovikovModule.Perturbation.NeumannSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovModule/Perturbation/NeumannSeries.lean) · 22 public theorems · 3 definitions · 408 lines

On a completed Novikov module $\widehat{M}_R(F)$ (`TauCeti.NovikovModule R F`), any endomorphism $T \in \mathrm{End}_R(\widehat{M}_R(F))$ with strictly negative potential shift $-\eta < 0$ (`HasPotentialShift T (-η)` or `IsStrictlyContracting T`) is topologically nilpotent: its powers $T^k(a)$ drop into $U_{D - k\eta}(F)$ and tend to $0$ in the potential-cutoff topology. Because the potential-cutoff topology is complete and nonarchimedean, the alternating geometric series $\sum_{k=0}^\infty (-T)^k(a)$ converges unconditionally for every $a \in \widehat{M}_R(F)$ and provides a two-sided inverse to $1 + T$ in $\mathrm{End}_R(\widehat{M}_R(F))$.

**Main declarations**

- `TauCeti.NovikovModule.pow_mem_potentialFiltration_of_hasPotentialShift`, `TauCeti.NovikovModule.neg_pow_mem_potentialFiltration_of_hasPotentialShift`, `TauCeti.NovikovModule.tendsto_neg_pow_apply_zero`, `TauCeti.NovikovModule.tendsto_pow_apply_zero`, `TauCeti.NovikovModule.summable_neg_pow_apply`: filtration drop, convergence to $0$, and summability of iterated negative-shift endomorphisms.
- `TauCeti.NovikovModule.isUnit_one_add_of_hasPotentialShift_neg`, `TauCeti.NovikovModule.IsStrictlyContracting.isUnit_one_add`, `TauCeti.NovikovModule.IsStrictlyContracting.isUnit_one_sub`, `TauCeti.NovikovModule.ringInverse_one_add_apply_eq_tsum`, `TauCeti.NovikovModule.hasSum_ringInverse_one_add_apply`, `TauCeti.NovikovModule.ringInverse_one_add_apply_sub_sum_mem`, `TauCeti.NovikovModule.hasPotentialShift_ringInverse_one_add`, `TauCeti.NovikovModule.IsStrictlyContracting.hasPotentialShift_ringInverse_one_add`, `TauCeti.NovikovModule.exists_kernelMap_ringInverse_one_add`, `TauCeti.NovikovModule.oneAddLinearEquiv`, `TauCeti.NovikovModule.oneAddContinuousLinearEquiv`: two-sided Neumann invertibility of $1 + T$ in $\mathrm{End}_R(\widehat{M}_R(F))$, potential-shift-$0$ homeomorphism structure, convergent geometric series $\sum_{k=0}^\infty (-T)^k(a)$, and partial-sum error bounds in $U_{D - n\eta}(F)$.
- `TauCeti.NovikovModule.ringInverse_one_add_smul_of_hasPotentialShift`, `TauCeti.NovikovModule.IsStrictlyContracting.ringInverse_one_add_smul`, `TauCeti.NovikovModule.oneAddNovikovLinearEquiv`: preservation of $\mathrm{Nov}(R, H, N)$-scalar linearity by $(1 + T)^{-1}$ on torsor Novikov modules.

**Literature-linked results**

- *theorem, close match* — Iterated filtration drop, unconditional convergence of `∑ (-T)^k(a)`, two-sided Neumann invertibility of `1 ± T`, quantitative truncation bounds in `U_{D - nη}`, kernel representability, and `NovikovSeries`-linearity of `(1 + T)⁻¹`. (22 declarations; Fukaya, Oh, Ohta & Ono 2010; Hofer & Salamon 1995; Kassel 1990)

**Sources**: [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*; [Kassel 1990](https://doi.org/10.1515/crll.1990.408.159), *Homologie cyclique, caractère de Chern et lemme de perturbation.*


### Discrete Potential Step Filtrations and Potential-Shift Operators

`PaperLib.RingTheory.NovikovModule.Perturbation.StepFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovModule/Perturbation/StepFiltration.lean) · 48 public theorems · 4 definitions · 525 lines

Sampling the potential-cutoff filtration $U_C^R(F)$ on a completed Novikov module $\widehat{M}_R(F)$ (`TauCeti.NovikovModule R F`) along descending arithmetic progressions of step $\eta > 0$ yields discrete submodule filtrations $V_n(F; C_0, \eta) = U_{C_0 - n\eta}^R(F)$ (`stepFiltration`) and their bounded restrictions $V_n^{\le C_0}(F; \eta)$ (`boundedStepFiltration`). Every positive step $\eta > 0$ makes both filtrations complete and separated (`TauCeti.IsCompleteFiltration`) with unique filtration limits.

**Main declarations**

- `TauCeti.NovikovModule.stepFiltration`, `TauCeti.NovikovModule.boundedStepFiltration`, `TauCeti.NovikovModule.isCompleteFiltration_stepFiltration`, `TauCeti.NovikovModule.stepFiltration_limit_unique`, `TauCeti.NovikovModule.isCompleteFiltration_boundedStepFiltration`, `TauCeti.NovikovModule.boundedStepFiltration_limit_unique`: discrete potential step filtrations $V_n(F; C_0, \eta)$ and their restrictions $V_n^{\le C_0}(F; \eta)$, proved complete and separated for every $\eta > 0$ with unique limits.
- `TauCeti.NovikovModule.HasPotentialShift`, `TauCeti.NovikovModule.IsStrictlyContracting`, `TauCeti.NovikovModule.HasPotentialShift.continuous`, `TauCeti.NovikovModule.HasPotentialShift.map_stepFiltration_le_of_nonpos`, `TauCeti.NovikovModule.HasPotentialShift.map_stepFiltration_le_succ`, `TauCeti.NovikovModule.hasPotentialShift_iff_exists_kernelMap`, `TauCeti.NovikovModule.isStrictlyContracting_kernelMap`, `TauCeti.NovikovModule.HasPotentialShift.smul`: uniform potential-shift bounds $f(U_D(F_1)) \subseteq U_{D + C}(F_0)$ and strictly potential-contracting endomorphisms, with algebraic closure properties, continuity, and equivalence with supported kernel representations.
- `TauCeti.NovikovModule.hasPotentialShift_id_negNatPotential`, `TauCeti.NovikovModule.not_hasPotentialShift_id_negNatPotential`: positive and negative `[Nontrivial]` witnesses for `HasPotentialShift`.

**Literature-linked results**

- *theorem, close match* — Completeness and separatedness of `stepFiltration` and `boundedStepFiltration` for every step `η > 0`, algebraic closure and continuity of `HasPotentialShift` and `IsStrictlyContracting`, and equivalence with supported matrix kernels. (48 declarations; Fukaya, Oh, Ohta & Ono 2010; Usher 2008; Usher 2010)

**Sources**: [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Usher 2008](https://doi.org/10.1112/s0010437x08003564), *Spectral numbers in Floer theories*; [Usher 2010](https://doi.org/10.1142/s1793525310000331), *Duality in filtered Floer–Novikov complexes*


### Supremal Potential Levels, Leading Parts, Graded Fibres, and Uniform Completion

`PaperLib.RingTheory.NovikovModule.PotentialOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NovikovModule/PotentialOrder.lean) · 90 public theorems · 17 definitions · 1,284 lines

Flags: 1 formalization caveat

This module develops supremal potential levels $\Phi_F(a)$, finitely supported top-stratum leading parts $\mathrm{lead}_F(a)$, $R$-submodule potential filtrations $U_C^R(F)$ and $U_C^{R,<}(F)$, ultrametric sum and remainder laws, torsor coordinate duality with `TauCeti.NovikovSeries.order`, top-stratum symbol formulas for `TauCeti.NovikovModule.kernelMap`, shift bounds for `TauCeti.NovikovModule.kernelProduct`, the associated graded fibre isomorphism $\mathrm{gr}_C\,\widehat{M}_R(F) \simeq_R R^{(S_C)}$, the universal abstract uniform and $R$-linear completion properties of `ofFinsupp F : (S →₀ R) → NovikovModule R F`, and the three-way `List.TFAE` criterion for absence of infinite tails, proved under standard Lean axioms.

**Main declarations**

- `PaperLib.NovikovModule.support`, `PaperLib.NovikovModule.supPotential`, `PaperLib.NovikovModule.leadingPart`: generator support, supremal potential level $\Phi_F(a)$, and finitely supported top-stratum leading part $\mathrm{lead}_F(a)$.
- `PaperLib.NovikovModule.potentialSubmodule`, `PaperLib.NovikovModule.strictPotentialSubmodule`, `PaperLib.NovikovModule.AssociatedGraded`, `PaperLib.NovikovModule.associatedGradedLinearEquiv`: $R$-submodule filtrations and the level-$C$ associated graded fibre isomorphism.
- `PaperLib.NovikovModule.supPotential_add_le_max`, `PaperLib.NovikovModule.supPotential_add_eq_left`, `PaperLib.NovikovModule.leadingPart_add_eq_left`, `PaperLib.NovikovModule.supPotential_const_smul_le`, `PaperLib.NovikovModule.supPotential_const_smul_eq_of_isUnit`, `PaperLib.NovikovModule.sub_ofFinsupp_leadingPart_mem_strictPotentialSubmodule`: ultrametric sum, scalar action, strict domination, and leading-part remainder laws.
- `PaperLib.NovikovModule.supPotential_eq_sub_order_coordinates`, `PaperLib.NovikovModule.supPotential_eq_sSup_sub_order_coordinates`, `PaperLib.NovikovModule.supPotential_smul_le`, `PaperLib.NovikovModule.smul_ne_zero_of_noZeroDivisors`, `PaperLib.NovikovModule.supPotential_smul_eq`, `PaperLib.NovikovModule.kernelMap_apply_val_eq_leadingPart_of_potential_eq`, `PaperLib.NovikovModule.supPotential_kernelMap_eq_of_leadingPart_sum_ne_zero`, `PaperLib.NovikovModule.supPotential_kernelProduct_le`: torsor coordinate duality, scalar valuation laws, and top-stratum kernel and product symbol bounds.
- `PaperLib.NovikovModule.finitePotentialUniformSpace`, `PaperLib.NovikovModule.completionPkg`, `PaperLib.NovikovModule.existsUnique_uniformContinuous_comp_ofFinsupp`, `PaperLib.NovikovModule.extendLinearMap`, `PaperLib.NovikovModule.existsUnique_continuous_linearMap_comp_ofFinsupp`, `PaperLib.NovikovModule.ofFinsupp_surjective_tfae`: abstract uniform completion and three-way finiteness criterion (with witnesses `posNatPotential`, `negNatPotential`, `natTailCombination`).

**Literature-linked results**

- *theorem, exact match* — Attainment, scalar, and ultrametric laws of `supPotential`, torsor coordinate duality and exact Novikov scalar valuation law with `NovikovSeries.order`, bilinear kernel product shift bound, associated graded fibre isomorphism `gr_C M̂_R(F) ≃_R R^{(S_C)}`, universal uniform completion property of `ofFinsupp`, and three-way criterion for absence of infinite tails. (90 declarations; Usher 2008; Usher 2010; Hofer & Salamon 1995; Fukaya, Oh, Ohta & Ono 2010)

**Sources**: [Fukaya, Oh, Ohta & Ono 2010](https://doi.org/10.1090/amsip/046.1), *Lagrangian Intersection Floer Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Usher 2008](https://doi.org/10.1112/s0010437x08003564), *Spectral numbers in Floer theories*; [Usher 2010](https://doi.org/10.1142/s1793525310000331), *Duality in filtered Floer–Novikov complexes*; [Hofer & Salamon 1995](https://doi.org/10.1007/978-3-0348-9217-9_20), *Floer homology and Novikov rings*


