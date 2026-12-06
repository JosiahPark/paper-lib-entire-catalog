# Spectral

Area `PaperLib.Topology.Spectral` of DeepMind's PaperLib: 10 modules, 891 public theorems, 218 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CylindricDuality` | 52 | Choice-Free Cylindric Proper-Filter Spectrum and Cylindric Stone Duality |
| `CylindricSpace` | 135 | Cylindric Upper Vietoris Spaces, Off-Diagonal Disjointness, and `CylindricUVSpaceCat` |
| `Esakia` | 65 | Esakia Characterization of the Priestley Dual of a Spectral Space |
| `MonadicDuality` | 34 | Choice-Free Monadic Proper-Filter Spectrum and Monadic Stone Duality |
| `MonadicSpace` | 108 | Monadic Upper Vietoris Spaces, Monadic Maps, and the Category of Monadic Spaces |
| `PossibilityFrame` | 105 | Upper-Set Regular Opens, Possibility Frames, and Specialization Duals |
| `ProperFilterSpectrum` | 76 | Proper-Filter Spectrum of a Boolean Algebra and Choice-Free Stone Duality |
| `QuantifierAlgebra` | 125 | Relational Quantifier Calculus, Filter Extensions, and Monadic and Cylindric Boolean Algebras |
| `Thomason` | 88 | Poset Non-Generization Sets, the Frame of Thomason Subsets, and Prime Spectra |
| `UpperVietoris` | 103 | Upper Vietoris Spaces, Compact Regular Opens, and Upper Vietoris Maps |

### Choice-Free Cylindric Proper-Filter Spectrum and Cylindric Stone Duality

`PaperLib.Topology.Spectral.CylindricDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/CylindricDuality.lean) · 52 public theorems · 19 definitions · 962 lines

This module constructs McDonald's $I$-dimensional spectral equivalence relations `BoolProperFilter.cylFilterRel` ($E_i$) and diagonal subsets `BoolProperFilter.cylDiag` ($\Delta_{i,k} = \widehat{\delta_{i,k}}$) on `BoolProperFilter B` ($\mathrm{Spec}_{\mathrm{UV}}(B)$) of a Henkin–Monk–Tarski cylindric Boolean algebra $B$, proves coordinate cylinder saturation $E_i[\widehat{a}] = \widehat{\exists_i a}$ via `BoolProperFilter.cylWitnessFilter`, proves pairwise commutation $E_i \circ E_k = E_k \circ E_i$ constructively without Zorn's lemma via the explicit commutation witness filter `BoolProperFilter.cylCommWitnessFilter`, equips `BoolProperFilter B` with `DiagFreeCylindricUVSpace` and `CylindricUVSpace` instances sharing `instUVSpace` definitionally, upgrades `basicOpenOrderIso` to `basicOpenCylindricEquiv`, upgrades `pointSpectrumHomeomorph` to `pointSpectrumIndexedRelHomeomorph` and `pointSpectrumCylindricRelHomeomorph`, proves contravariant spectral functoriality, assembles McDonald's choice-free categorical cylindric Stone duality $(\mathbf{CBA}_I)^{\mathrm{op}} \simeq \mathbf{CUV}_I$ (`cylindricBoolAlgOpEquivCylindricUVSpace`), and establishes four concrete non-discrete two-dimensional witnesses and axiom-independence models.

**Main declarations**

- `BoolProperFilter.cylFilterRel`, `instIsEquivCylFilterRel`, `cylFilterRel_eq_monadicFilterRel`, `cylFilterRel_iff_forall_cylOp`, `cylWitnessFilter`, `self_mem_cylWitnessFilter`, `cylFilterRel_cylWitnessFilter`, `image_cylFilterRel_basicOpen`, `isMonadicUVRel_cylFilterRel`.
- `BoolProperFilter.cylCommWitnessFilter`, `cylFilterRel_left_cylCommWitnessFilter`, `cylFilterRel_cylCommWitnessFilter_right`, `cylFilterRel_comm`, `instDiagFreeCylindricUVSpace`.
- `BoolProperFilter.cylDiag`, `instCylindricUVSpace`, `basicOpenCylindricEquiv`, `pointSpectrumMap_cylRel_iff`, `pointSpectrumIndexedRelHomeomorph`, `pointSpectrumMap_mem_cylDiag_iff`, `pointSpectrumCylindricRelHomeomorph`.
- `BoolProperFilter.isCylindricUVMap_comap`, `spectrumCylindricUVMap`, `spectrumCylindricUVMap_id`, `spectrumCylindricUVMap_comp`, `cylindricBoolAlgOpToCylindricUVSpace`, `cylindricUVSpaceToCylindricBoolAlgOp`, `basicOpenCylindricBoolAlgIso`, `cylindricUVDualityUnitIso`, `cylindricUVDualityCounitIso`, `cylindricBoolAlgOpEquivCylindricUVSpace`.
- `SetRel.isMonadicQuantifier_image`, `negAllCylindricHom`, `negZeroLatticeHom`, `swapCoordLatticeHom`, `BoolProperFilter.nontrivial_nonDiscrete_cylindricUVSpace_fin2Bool`, `BoolProperFilter.exists_noncommuting_isMonadicUVRel_fin3`, `BoolProperFilter.univDiag_satisfies_trans_fails_offDiagDisjoint_fin2Bool`, `BoolProperFilter.isCylindricUVMap_comap_negAll_ne_id`, `BoolProperFilter.comap_negZero_comm_rel_not_preimage_diag`, `BoolProperFilter.comap_swapCoord_preimage_diag_not_comm_rel`.

**Sources**: [Henkin, Monk & Tarski 1985](https://doi.org/10.1016/s0049-237x(08)x7001-6), *Cylindric Algebras Part II*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Bezhanishvili & Holliday 2019](https://doi.org/10.1017/jsl.2019.11), *Choice-free Stone duality*


### Cylindric Upper Vietoris Spaces, Off-Diagonal Disjointness, and `CylindricUVSpaceCat`

`PaperLib.Topology.Spectral.CylindricSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/CylindricSpace.lean) · 135 public theorems · 34 definitions · 1,058 lines

This module develops McDonald's $I$-dimensional diagonal-free and full cylindric upper Vietoris spaces (`DiagFreeCylindricUVSpace`, `CylindricUVSpace`), the four-way off-diagonal disjointness equivalence (`DiagFreeCylindricUVSpace.offDiagDisjoint_tfae`), their dual Henkin–Monk–Tarski cylindric Boolean algebras on `TopologicalSpace.CoReg`, indexed and cylindric relational homeomorphisms (`IndexedRelHomeomorph`, `CylindricRelHomeomorph`), cylindric upper Vietoris maps (`IsCylindricUVMap`, `CylindricUVMap`), and the concrete category `CylindricUVSpaceCat`.

**Main declarations**

- `DiagFreeCylindricUVSpace`, `monadicUVSpace`, `ext`, `ext_rel`, `instIsEquivRel`, `image_comm`, `offDiagDisjoint_tfae`.
- `CylindricUVSpace`, `CylindricUVSpace.ext`, `diagCoReg`, `eq_of_rel_of_mem_diag`, `image_diag_inter_disjoint_specCompl_set`, `image_diag_inter_disjoint_compl`.
- `TopologicalSpace.CoReg.instDiagFreeCylindricBooleanAlgebra`, `coe_cylOp`, `mem_cylOp_iff`, `coe_univCylOp`, `instCylindricBooleanAlgebra`, `coe_diag`, `mem_diag_iff`.
- `IndexedRelHomeomorph`, `CylindricRelHomeomorph`, `IsCylindricUVMap`, `CylindricUVMap`, `CylindricUVMap.coRegCylindricHom`, `CylindricRelHomeomorph.coRegCylindricEquiv`.
- `CylindricUVSpaceCat`, `isoOfCylindricRelHomeomorph`, `cylindricRelHomeomorphOfIso`, `isIso_iff_exists_cylindricRelHomeomorph`, `forgetToUVSpaceCat`, `forgetToMonadicUVSpaceCat`, `forgetToMonadicUVSpaceCat_comp_forgetToUVSpaceCat`.
- `exists_nontrivial_nonDiscrete_cylindricUVSpace_empty`, `exists_nontrivial_nonDiscrete_diagFreeCylindricUVSpace`, `exists_nontrivial_nonDiscrete_cylindricUVSpace`, `exists_nontrivial_offDiagDisjoint_and_not`, `exists_nontrivial_isCylindricUVMap`, `exists_nontrivial_isUVMap_not_isCylindricUVMap`.

**Sources**: [Henkin, Monk & Tarski 1985](https://doi.org/10.1016/s0049-237x(08)x7001-6), *Cylindric Algebras Part II*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Bezhanishvili & Holliday 2019](https://doi.org/10.1017/jsl.2019.11), *Choice-free Stone duality*


### Esakia Characterization of the Priestley Dual of a Spectral Space

`PaperLib.Topology.Spectral.Esakia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/Esakia.lean) · 65 public theorems · 14 definitions · 991 lines

This module develops the Priestley–Esakia bridge on spectral topological spaces:

1. **`TopologicalSpace.PriestleyDual`**: equips `Specialization X` with the constructible topology induced along `Specialization.ofEquiv`, with canonical equivalences `toPriestleyDual` and `ofPriestleyDual`, reverse-specialization order (`le_iff_specializes`), homeomorphism `withConstructibleTopologyHomeomorph`, and `CompactSpace`, `T2Space`, `PriestleySpace` instances on spectral spaces.
2. **Clopen upper sets and constructible calculus**: provides `DistribLattice (CompactOpens X)`, `TopologicalSpace.PriestleyDual.clopenUpperSetOrderIsoCompactOpens`, `TopologicalSpace.isClopen_priestleyDual_iff_isConstructible`, the `lowerClosure`–`specializationClosure` bridge, and finite-union decomposition of constructible sets into differences of compact opens.
3. **Esakia characterization**: proves for any spectral space $X$ that `EsakiaSpace (PriestleyDual X)` holds iff `IsHeytingLattice (CompactOpens X)` (`SpectralSpace.esakiaSpace_priestleyDual_iff_isHeytingLattice_compactOpens`), iff `specializationClosure` preserves constructibility (`SpectralSpace.esakiaSpace_priestleyDual_iff_forall_isConstructible_specializationClosure`), and deduces sufficiency for Noetherian and finite spectral spaces.
4. **Positive and negative witnesses**: proves `EsakiaSpace (PriestleyDual _)` for `PrimeSpectrum (ZMod 2)`, `Prop`, and `PrimeSpectrum ℤ`, and constructs `TopologicalSpace.OptionNatFiniteOrUniv` on `Option ℕ` whose compact opens are order-isomorphic to `Order.FiniteOrUniv ℕ`, failing both `IsHeytingLattice` and `EsakiaSpace`.

**Main declarations**

- `TopologicalSpace.CompactOpens.instDistribLattice`, `TopologicalSpace.CompactOpens.orderIsoOpens`: distributive lattice and Noetherian `Opens` iso.
- `TopologicalSpace.PriestleyDual`, `TopologicalSpace.PriestleyDual.toPriestleyDual`, `TopologicalSpace.PriestleyDual.ofPriestleyDual`, `TopologicalSpace.PriestleyDual.le_iff_specializes`, `TopologicalSpace.PriestleyDual.withConstructibleTopologyHomeomorph`, `TopologicalSpace.PriestleyDual.instCompactSpace`, `TopologicalSpace.PriestleyDual.instT2Space`, `TopologicalSpace.PriestleyDual.instPriestleySpace`: Priestley dual of a topological space.
- `TopologicalSpace.PriestleyDual.clopenUpperSetOrderIsoCompactOpens`, `TopologicalSpace.isClopen_priestleyDual_iff_isConstructible`, `TopologicalSpace.PriestleyDual.image_ofPriestleyDual_lowerClosure`, `TopologicalSpace.isConstructible_iff_exists_finset_sdiff`: clopen upper sets and constructible calculus.
- `SpectralSpace.esakiaSpace_priestleyDual_iff_isHeytingLattice_compactOpens`, `SpectralSpace.esakiaSpace_priestleyDual_iff_forall_isConstructible_specializationClosure`, `SpectralSpace.esakiaSpace_priestleyDual_of_noetherianSpace`, `SpectralSpace.esakiaSpace_priestleyDual_of_finite`: Esakia characterization and sufficiency.
- `PrimeSpectrum.nonempty_zmod_two`, `PrimeSpectrum.finite_zmod_two`, `PrimeSpectrum.nontrivial_compactOpens_zmod_two`, `PrimeSpectrum.isHeytingLattice_compactOpens_zmod_two`, `PrimeSpectrum.esakiaSpace_priestleyDual_zmod_two`, `SpectralSpace.nontrivial_not_discreteTopology_prop_esakia`, `PrimeSpectrum.esakiaSpace_priestleyDual_of_isNoetherianRing`, `PrimeSpectrum.esakiaSpace_priestleyDual_int`: positive witnesses.
- `TopologicalSpace.optionNatFiniteOrUnivTopology`, `TopologicalSpace.OptionNatFiniteOrUniv`, `TopologicalSpace.OptionNatFiniteOrUniv.instSpectralSpace`, `TopologicalSpace.OptionNatFiniteOrUniv.compactOpensOrderIsoFiniteOrUniv`, `TopologicalSpace.OptionNatFiniteOrUniv.not_isHeytingLattice_compactOpens`, `TopologicalSpace.OptionNatFiniteOrUniv.not_esakiaSpace_priestleyDual`, `SpectralSpace.exists_nontrivial_spectralSpace_not_esakiaSpace_priestleyDual`: negative witness.

**Sources**: [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Priestley 1970](https://doi.org/10.1112/blms/2.2.186), *Representation of Distributive Lattices by means of ordered Stone Spaces*


### Choice-Free Monadic Proper-Filter Spectrum and Monadic Stone Duality

`PaperLib.Topology.Spectral.MonadicDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/MonadicDuality.lean) · 34 public theorems · 13 definitions · 747 lines

This module constructs McDonald's spectral equivalence relation `BoolProperFilter.monadicFilterRel` ($E_B$) on the proper-filter spectrum `BoolProperFilter B` ($\mathrm{Spec}_{\mathrm{UV}}(B)$) of a Halmos monadic Boolean algebra $B$, proves the cylinder saturation identity $E_B[\widehat{a}] = \widehat{\exists a}$ (`BoolProperFilter.image_monadicFilterRel_basicOpen`) constructively without Zorn's lemma or ultrafilters via the explicit witness filter `BoolProperFilter.monadicWitnessFilter`, equips `BoolProperFilter B` with its canonical `MonadicUVSpace` structure (`BoolProperFilter.instMonadicUVSpace`) sharing `BoolProperFilter.instUVSpace` definitionally, upgrades `BoolProperFilter.basicOpenOrderIso` to the monadic Boolean algebra isomorphism `BoolProperFilter.basicOpenMonadicEquiv`, upgrades `pointSpectrumHomeomorph` to the monadic relational homeomorphism `pointSpectrumMonadicRelHomeomorph`, proves contravariant spectral functoriality (`BoolProperFilter.isMonadicUVMap_comap`, `BoolProperFilter.spectrumMonadicUVMap`), assembles McDonald's choice-free categorical monadic Stone duality $\mathbf{MBA}^{\mathrm{op}} \simeq \mathbf{MUV}$ (`monadicBoolAlgOpEquivMonadicUVSpace`), and establishes concrete nontrivial positive and negative models on Halmos functional algebras $2^{2^2}$, $2^2$, and $\mathcal{P}(\{0, 1\})$.

**Main declarations**

- `BoolProperFilter.monadicFilterRel`, `BoolProperFilter.instIsEquivMonadicFilterRel`, `BoolProperFilter.monadicFilterRel_iff_forall_existsOp`, `BoolProperFilter.monadicWitnessFilter`, `BoolProperFilter.self_mem_monadicWitnessFilter`, `BoolProperFilter.monadicFilterRel_monadicWitnessFilter`, `BoolProperFilter.image_monadicFilterRel_basicOpen`: spectral equivalence relation $E_B$, constructive witness filter $\alpha_{a,\beta}$, and Zorn-free cylinder saturation $E_B[\widehat{a}] = \widehat{\exists a}$.
- `BoolProperFilter.isMonadicUVRel_monadicFilterRel`, `BoolProperFilter.instMonadicUVSpace`, `BoolProperFilter.basicOpenMonadicEquiv`, `BoolProperFilter.isMonadicUVMap_comap`, `BoolProperFilter.spectrumMonadicUVMap`: monadic upper Vietoris structure on `BoolProperFilter B`, representation isomorphism $B \simeq \mathcal{COREG}(\mathrm{Spec}_{\mathrm{MUV}}(B))$, and contravariant action of `MonadicBooleanHom` on proper-filter spectra.
- `pointSpectrumMap_rel_iff`, `pointSpectrumMonadicRelHomeomorph`: spatial evaluation relational homeomorphism $(X, S) \simeq \mathrm{Spec}_{\mathrm{MUV}}(\mathcal{COREG}(X))$.
- `monadicBoolAlgOpToMonadicUVSpace`, `monadicUVSpaceToMonadicBoolAlgOp`, `basicOpenMonadicBoolAlgIso`, `monadicUVDualityUnitIso`, `monadicUVDualityCounitIso`, `monadicBoolAlgOpEquivMonadicUVSpace`: McDonald's choice-free categorical monadic Stone duality $\mathbf{MBA}^{\mathrm{op}} \simeq \mathbf{MUV}$.
- `constPostcompMonadicHom`, `evalTrueBoundedLatticeHom`, `BoolProperFilter.exists_nontrivial_functional_monadicUVSpace`, `BoolProperFilter.exists_nontrivial_not_isMonadicUVRel_fin2`, `BoolProperFilter.exists_nontrivial_isEmpty_equiv_isMonadicUVMap`, `BoolProperFilter.exists_nontrivial_isUVMap_comap_not_isMonadicUVMap`: concrete nontrivial spectrum models and non-examples.

**Sources**: [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Halmos 1956](https://openalex.org/W233773926), *Algebraic logic, I. Monadic Boolean algebras*; [Bezhanishvili & Holliday 2019](https://doi.org/10.1017/jsl.2019.11), *Choice-free Stone duality*


### Monadic Upper Vietoris Spaces, Monadic Maps, and the Category of Monadic Spaces

`PaperLib.Topology.Spectral.MonadicSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/MonadicSpace.lean) · 108 public theorems · 26 definitions · 1,081 lines

This module develops McDonald's monadic upper Vietoris spaces (`MonadicUVSpace`), their dual Halmos monadic Boolean algebras on compact specialization-regular opens (`TopologicalSpace.CoReg`), the four-way point-filter separation equivalence (`MonadicUVSpace.tfae_rel`), monadic relational homeomorphisms (`MonadicRelHomeomorph`), monadic upper Vietoris maps (`IsMonadicUVMap`, `MonadicUVMap`), and the concrete category `MonadicUVSpaceCat` directly on `Mathlib`'s canonical binary relation carrier `SetRel X X`.

**Main declarations**

- `TopologicalSpace.relImageCoRegFilter`, `IsMonadicUVRel`, `isMonadicUVRel_id`, `isMonadicUVRel_univ`, `MonadicUVSpace`, `MonadicUVSpace.instIsEquivRel`, `IsMonadicUVRel.monadicUVSpace`, `MonadicUVSpace.ext`: relational point-filter images, monadic upper Vietoris equivalence relations on `SetRel`, and monadic upper Vietoris spaces.
- `TopologicalSpace.CoReg.monadicQuantifier`, `TopologicalSpace.CoReg.isMonadicQuantifier_monadicQuantifier`, `TopologicalSpace.CoReg.instMonadicBooleanAlgebra`, `TopologicalSpace.relImageCoReg`, `MonadicUVSpace.tfae_rel`: dual `MonadicBooleanAlgebra` structure on `CoReg X` extending `CoReg.instBooleanAlgebra` definitionally and four-way point-separation `TFAE`.
- `MonadicRelHomeomorph`, `IsMonadicUVMap`, `IsMonadicUVMap.map_rel`, `MonadicUVMap`, `MonadicUVMap.coRegMonadicHom`, `MonadicRelHomeomorph.coRegMonadicEquiv`: monadic relational homeomorphisms, monadic upper Vietoris maps, relation preservation, and contravariant monadic Boolean algebra functoriality.
- `MonadicUVSpaceCat`, `MonadicUVSpaceCat.isoOfMonadicRelHomeomorph`, `MonadicUVSpaceCat.monadicRelHomeomorphOfIso`, `MonadicUVSpaceCat.isIso_iff_exists_monadicRelHomeomorph`, `MonadicUVSpaceCat.forgetToUVSpaceCat`: concrete category of monadic upper Vietoris spaces, characterization of categorical isomorphisms, and faithful forgetful functor to `UVSpaceCat`.
- `not_isMonadicUVRel_focalFinTwo`, `exists_nontrivial_nonDiscrete_isMonadicUVRel`, `exists_nontrivial_nonDiscrete_not_isMonadicUVRel`, `exists_nontrivial_nonDiscrete_monadicUVSpace`, `exists_nontrivial_isMonadicUVMap`, `exists_nontrivial_isUVMap_not_isMonadicUVMap`: nontrivial positive and negative witnesses.

**Sources**: [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Halmos 1956](https://openalex.org/W233773926), *Algebraic logic, I. Monadic Boolean algebras*; [Bezhanishvili & Holliday 2019](https://doi.org/10.1017/jsl.2019.11), *Choice-free Stone duality*


### Upper-Set Regular Opens, Possibility Frames, and Specialization Duals

`PaperLib.Topology.Spectral.PossibilityFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/PossibilityFrame.lean) · 105 public theorems · 11 definitions · 936 lines

This module develops the order-theoretic calculus of upper-set regular opens and possibility frames on preordered sets together with their topological bridge to specialization posets and upper Vietoris spaces (`UVSpace`):

1. **Upper-set interior, closure, pseudocomplement, and regular opens on preorders**: for any preorder $(X, \le)$ and $U \subseteq X$, `Order.upsetInt U`, `Order.upsetCl U`, and `Order.upsetPseudocompl U` model $\mathrm{Int}_\le(U)$, $\mathrm{Cl}_\le(U)$, and $U^*$, and `Order.IsUpsetRegularOpen U` expresses $U^{**} = U$. We establish De Morgan duality, double pseudocomplement formulas, finite-intersection and pseudocomplement stability, and bridges to `Topology.IsUpperSet` and `Topology.WithUpperSet`.
2. **Possibility frames and admissible-proposition Boolean algebras**: `IsPossibilityFrame` and the bundled `SetLike` structure `PossibilityFrame X` axiomatize families of upper-set regular open subsets containing `Set.univ` and closed under `∩` and `Order.upsetPseudocompl`, ordered by inclusion with top element `PossibilityFrame.full X`. Every `F : PossibilityFrame X` carries a canonical `BooleanAlgebra F` structure (`PossibilityFrame.instBooleanAlgebra`) with meet `∩`, join `Order.upsetInt (Order.upsetCl (U ∪ V))`, and complement `Order.upsetPseudocompl`.
3. **Specialization poset bridges and upper Vietoris possibility frames**: transporting subsets between a topological space $X$ and its specialization preorder `Specialization X` intertwines `TopologicalSpace.specInt`, `TopologicalSpace.specCl`, `TopologicalSpace.specCompl`, and `TopologicalSpace.IsSpecRegularOpen` with `Order.upsetInt`, `Order.upsetCl`, `Order.upsetPseudocompl`, and `Order.IsUpsetRegularOpen`. Every upper Vietoris space $X$ induces a canonical possibility frame `UVSpace.toPossibilityFrame X` on `Specialization X` together with an order isomorphism `UVSpace.coRegOrderIsoPossibilityFrame X` from `TopologicalSpace.CoReg X`.

**Main declarations**

- `Order.upsetInt`, `Order.upsetCl`, `Order.upsetPseudocompl`, `Order.IsUpsetRegularOpen`, `Order.upsetInt_eq_compl_upsetCl_compl`, `Order.upsetPseudocompl_eq_upsetInt_compl`, `Order.upsetPseudocompl_upsetPseudocompl_eq_upsetInt_upsetCl`, `Order.IsUpsetRegularOpen.inter`, `Order.isUpsetRegularOpen_iff_isUpperSet_and_upsetInt_upsetCl_eq`, `Topology.IsUpperSet.interior_eq_upsetInt`, `Topology.IsUpperSet.closure_eq_upsetCl`, `Order.upsetInt_eq_preimage_interior_withUpperSet`, `Order.upsetCl_eq_preimage_closure_withUpperSet`: upper-set interior, closure, pseudocomplement, regular open subsets, and Alexandrov upper-set topology bridges.
- `IsPossibilityFrame`, `isPossibilityFrame_setOf_isUpsetRegularOpen`, `PossibilityFrame`, `PossibilityFrame.full`, `PossibilityFrame.imp`, `PossibilityFrame.instBooleanAlgebra`: possibility frames on preorders, the top full frame, and the Boolean algebra of admissible propositions.
- `TopologicalSpace.ofEquiv_preimage_specInt`, `TopologicalSpace.ofEquiv_preimage_specCl`, `TopologicalSpace.ofEquiv_preimage_specCompl`, `TopologicalSpace.isUpsetRegularOpen_ofEquiv_preimage_iff`, `UVSpace.toPossibilityFrame`, `UVSpace.coRegOrderIsoPossibilityFrame`: specialization-order bridges and the canonical possibility frame of an upper Vietoris space.
- `exists_nontrivial_isUpsetRegularOpen`, `exists_nontrivial_not_isUpsetRegularOpen`, `exists_nontrivial_isPossibilityFrame`, `exists_nontrivial_not_isPossibilityFrame`: concrete nontrivial positive and negative witnesses.

**Sources**: [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Bezhanishvili & Holliday 2019](https://doi.org/10.1017/jsl.2019.11), *Choice-free Stone duality*


### Proper-Filter Spectrum of a Boolean Algebra and Choice-Free Stone Duality

`PaperLib.Topology.Spectral.ProperFilterSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/ProperFilterSpectrum.lean) · 76 public theorems · 18 definitions · 941 lines

This module constructs the proper-filter spectrum `BoolProperFilter B` ($\mathrm{Spec}_{\mathrm{UV}}(B)$) of a Boolean algebra $B$ equipped with the topology generated by basic cylinder opens $\widehat{b} = \{F \mid b \in F\}$ (`BoolProperFilter.basicOpen`), proves constructively (without ultrafilters or Zorn's lemma) that `BoolProperFilter B` is an upper Vietoris space (`BoolProperFilter.instUVSpace`) with canonical order isomorphism $B \simeq_o \mathcal{COREG}(\mathrm{Spec}_{\mathrm{UV}}(B))$ (`BoolProperFilter.basicOpenOrderIso`), establishes that every upper Vietoris space $X$ is canonically homeomorphic to $\mathrm{Spec}_{\mathrm{UV}}(\mathcal{COREG}(X))$ (`pointSpectrumHomeomorph`), proves contravariant functoriality of proper-filter preimages (`BoolProperFilter.comap`, `BoolProperFilter.spectrumUVMap`), assembles Bezhanishvili–Holliday choice-free categorical Stone duality $\mathbf{Bool}^{\mathrm{op}} \simeq \mathbf{UV}$ (`boolAlgOpEquivUVSpace`), and provides concrete finite-spectrum witnesses on $\mathcal{P}(\{0, 1\})$ and $\mathcal{P}(\{0, 1, 2\})$.

**Main declarations**

- `BoolProperFilter`, `BoolProperFilter.principal`, `BoolProperFilter.extendByElem`, `BoolProperFilter.basicOpen`, `BoolProperFilter.isTopologicalBasis_range_basicOpen`, `BoolProperFilter.specializes_iff_ge`, `BoolProperFilter.instT0Space`, `BoolProperFilter.isCompact_basicOpen`, `BoolProperFilter.specCompl_basicOpen`, `BoolProperFilter.specCompl_biUnion_basicOpen`, `BoolProperFilter.isCoReg_basicOpen`, `BoolProperFilter.setOf_isCoReg_eq_range_basicOpen`, `BoolProperFilter.basicOpenOrderIso`, `BoolProperFilter.instUVSpace`: proper-filter spectrum of a Boolean algebra, basic compact specialization-regular open cylinders, representation isomorphism, and `UVSpace` instance.
- `BoolProperFilter.comap`, `BoolProperFilter.preimage_comap_basicOpen`, `BoolProperFilter.forthFilter`, `BoolProperFilter.isUVMap_comap`, `BoolProperFilter.spectrumUVMap`: contravariant action of Boolean algebra homomorphisms on proper-filter spectra via upper Vietoris maps.
- `pointSpectrumMap`, `pointSpectrumMap_bijective`, `isOpenMap_pointSpectrumMap`, `pointSpectrumHomeomorph`: canonical spatial evaluation homeomorphism $X \simeq_t \mathrm{Spec}_{\mathrm{UV}}(\mathcal{COREG}(X))$.
- `boolAlgOpToUVSpace`, `uvSpaceToBoolAlgOp`, `basicOpenBoolAlgIso`, `uvDualityUnitIso`, `uvDualityCounitIso`, `boolAlgOpEquivUVSpace`: Bezhanishvili–Holliday choice-free categorical Stone duality $\mathbf{Bool}^{\mathrm{op}} \simeq \mathbf{UV}$.
- `BoolProperFilter.not_discreteTopology_of_ne_bot_ne_top`, `nontrivial_boolProperFilter_fin2`, `not_discreteTopology_boolProperFilter_fin2`, `exists_nontrivial_nonDiscrete_isCoReg`, `exists_nontrivial_isCompactOpen_not_isSpecRegularOpen`, `exists_nontrivial_not_isCoReg`, `exists_nontrivial_not_isCompactOpen`, `exists_nontrivial_nonDiscrete_isCoherentSpace`, `castSuccSetHom`, `exists_nontrivial_isUVMap`, `exists_nontrivial_continuous_not_isUVMap`: concrete finite-spectrum witnesses.

**Sources**: [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Bezhanishvili & Holliday 2019](https://doi.org/10.1017/jsl.2019.11), *Choice-free Stone duality*


### Relational Quantifier Calculus, Filter Extensions, and Monadic and Cylindric Boolean Algebras

`PaperLib.Topology.Spectral.QuantifierAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/QuantifierAlgebra.lean) · 125 public theorems · 48 definitions · 1,157 lines

This module develops the relational quantifier calculus on `SetRel`, constructive Boolean filter extensions on `Order.PFilter`, Halmos's monadic Boolean algebras and `MonadicBoolAlgCat`, and Henkin–Monk–Tarski's diagonal-free and full cylindric Boolean algebras with `CylindricBoolAlgCat`.

**Main declarations**

- `SetRel.IsEquiv`, `SetRel.image_univ_of_isRefl`, `SetRel.image_idem`, `SetRel.image_inter_image`, `SetRel.image_compl_image`, `SetRel.comp_comm_iff_forall_image_comm`, `SetRel.comp_comm_iff_isSymm`: equivalence relations on `SetRel` and quantifier calculus.
- `Order.PFilter.isProper_principal_iff`, `Order.PFilter.extendBySdiff`, `Order.PFilter.isProper_extendBySdiff_iff`: constructive Boolean filter extension.
- `IsMonadicQuantifier`, `MonadicBooleanAlgebra`, `forallOp`, `MonadicBooleanHom`, `MonadicBooleanEquiv`, `MonadicBoolAlgCat`, `functionalExistsOp`, `functionalMonadicBooleanAlgebra`: monadic Boolean algebras, morphisms, and functional models.
- `DiagFreeCylindricBooleanAlgebra`, `univCylOp`, `CylindricBooleanAlgebra`, `cylSubst`, `CylindricBooleanHom`, `CylindricBooleanEquiv`, `CylindricBoolAlgCat`, `setCylOp`, `setDiag`, `setCylindricBooleanAlgebra`, `setCoordTrue`: cylindric Boolean algebras and set-theoretic models.

**Sources**: [Henkin, Monk & Tarski 1985](https://doi.org/10.1016/s0049-237x(08)x7001-6), *Cylindric Algebras Part II*; [Givant & Halmos 2009](https://doi.org/10.1007/978-0-387-68436-9), *Introduction to Boolean Algebras*; [Halmos 1956](https://openalex.org/W233773926), *Algebraic logic, I. Monadic Boolean algebras*


### Poset Non-Generization Sets, the Frame of Thomason Subsets, and Prime Spectra

`PaperLib.Topology.Spectral.Thomason` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/Thomason.lean) · 88 public theorems · 10 definitions · 924 lines

This module develops three foundational components connecting order-theoretic specialization, Thomason subsets of spectral and Noetherian spaces, and the Zariski prime spectrum:

1. **Poset non-generization upper sets and one-point support isolation**: on any type $(P, \le)$, `Order.nonGenerizationSet p` is $\{q \in P \mid \neg(q \le p)\}$. On a partial order, removing `Order.nonGenerizationSet p` from `Set.Ici p` isolates $\{p\}$ (`Set.Ici_sdiff_nonGenerizationSet`), supplying Benson–Iyengar–Krause one-point support isolation alongside covariant bridges to `PaperLib.TopologicalSpace.specializationClosure` and `PaperLib.TopologicalSpace.nonGenerizationLocus`.
2. **The complete frame of Thomason subsets**: for any topological space $X$, `TopologicalSpace.ThomasonSubset X` bundles subsets satisfying `PaperLib.TopologicalSpace.IsThomasonSubset` into an `Order.Frame` with contravariant functoriality along `SpectralMap`, complement duality with generalization-stable pro-constructible subsets on compact, quasi-sober, quasi-separated prespectral spaces, and order isomorphisms with specialization-stable and upper sets on Noetherian spaces.
3. **Prime spectra of commutative and Noetherian semirings**: on `PrimeSpectrum R`, stability under specialization coincides with `IsUpperSet` and Zariski-cone containment, removing `PaperLib.TopologicalSpace.nonGenerizationLocus p` from `PrimeSpectrum.zeroLocus p.asIdeal` isolates $\{p\}$, every Zariski-closed subset $V(I)$ over a Noetherian ring decomposes as a finite union over minimal primes of $I$, and Thomason subsets coincide with upper sets, witnessed concretely on $\mathrm{Spec}(\mathbb{Z})$ and $\mathrm{Fin}\,2$.

**Main declarations**

- `Order.nonGenerizationSet`, `Order.isUpperSet_nonGenerizationSet`, `Order.nonGenerizationSet_subset_iff`, `Order.nonGenerizationSet_inj`.
- `Set.Ici_sdiff_nonGenerizationSet`, `Set.sdiff_eq_singleton_iff`.
- `TopologicalSpace.stableUnderSpecialization_iff_isUpperSet_of_forall_specializes`, `TopologicalSpace.specializationClosure_eq_upperClosure_of_forall_specializes`, `TopologicalSpace.closure_singleton_eq_Ici_of_forall_specializes`, `TopologicalSpace.nonGenerizationLocus_eq_nonGenerizationSet_of_forall_specializes`.
- `TopologicalSpace.isThomasonSubset_iff_exists_isOpen_isCompact_biUnion_compl`, `TopologicalSpace.ThomasonSubset`, `TopologicalSpace.ThomasonSubset.comap`, `TopologicalSpace.ThomasonSubset.comapOrderIso`, `TopologicalSpace.ThomasonSubset.complProConstructibleOrderIso`, `TopologicalSpace.ThomasonSubset.orderIsoStableUnderSpecialization`, `TopologicalSpace.ThomasonSubset.orderIsoUpperSetDual`.
- `PrimeSpectrum.stableUnderSpecialization_iff_isUpperSet`, `PrimeSpectrum.stableUnderSpecialization_iff_zeroLocus_subset`, `PrimeSpectrum.isUpperSet_iff_zeroLocus_subset`, `PrimeSpectrum.zeroLocus_sdiff_nonGenerizationLocus`, `PrimeSpectrum.exists_finset_minimalPrimes_zeroLocus_eq_biUnion`, `PrimeSpectrum.isThomasonSubset_iff_isUpperSet`, `PrimeSpectrum.thomasonSubsetOrderIsoUpperSetDual`.

**Sources**: [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; Bourbaki 1989, *Commutative Algebra. Chapters 1–7*; [Thomason 1997](https://doi.org/10.1023/a:1017932514274), *The classification of triangulated subcategories*; [Benson, Iyengar & Krause 2008](https://doi.org/10.24033/asens.2076), *Local cohomology and support for triangulated categories*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*


### Upper Vietoris Spaces, Compact Regular Opens, and Upper Vietoris Maps

`PaperLib.Topology.Spectral.UpperVietoris` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Spectral/UpperVietoris.lean) · 103 public theorems · 25 definitions · 1,119 lines

This module develops specialization regular opens, compact specialization-regular opens (`TopologicalSpace.CoReg`), upper Vietoris spaces (`UVSpace`), coherent spaces (`IsCoherentSpace`), upper Vietoris maps (`IsUVMap`, `UVMap`), and the concrete category `UVSpaceCat` on canonical `Mathlib` and `TauCeti` carriers, using `y ⤳ x` directly for the specialization preorder $x \leqslant y$ (`Specialization.toEquiv_le_toEquiv`) and `GeneralizingMap` for the specialization forth condition.

**Main declarations**

- `TopologicalSpace.specInt`, `TopologicalSpace.specCl`, `TopologicalSpace.specCompl`, `TopologicalSpace.IsSpecRegularOpen`, `TopologicalSpace.IsCoReg`, `TopologicalSpace.CoReg`: specialization interior, closure, pseudocomplement, regular opens, and compact regular opens.
- `UVSpace`, `TopologicalSpace.CoReg.instBooleanAlgebra`, `TopologicalSpace.coRegFilterAt`, `IsCoherentSpace`, `isCoherentSpace_iff_prespectralSpace_and_quasiSeparatedSpace`, `UVSpace.instCompactSpace`, `UVSpace.instPrespectralSpace`, `UVSpace.instQuasiSeparatedSpace`, `UVSpace.isCoherentSpace`, `UVSpace.instQuasiSober`, `UVSpace.instSpectralSpace`, `TopologicalSpace.compactOpensFilterAt`, `UVSpace.existsUnique_compactOpensFilterAt_eq_of_isPrime`: upper Vietoris spaces, Boolean algebra structure on `CoReg`, coherence characterization, and choice-free unconditional spectrality.
- `IsUVMap`, `isUVMap_iff_isSpectralMap_and_generalizingMap`, `IsUVMap.isQuotientMap_of_surjective`, `UVMap`, `UVMap.coRegHom`, `UVSpaceCat`, `UVSpaceCat.isoOfHomeomorph`: upper Vietoris maps, spectral/generalizing and quotient-map bridges, contravariant `CoReg` functoriality, and the concrete category of upper Vietoris spaces.
- `TopologicalSpace.focalFinTwoTopology`, `exists_nontrivial_focalFinTwo_uvSpace`, `exists_nontrivial_nonDiscrete_not_uvSpace`, `TopologicalSpace.doubledNatTopology`, `exists_nontrivial_not_isCoherentSpace`: nontrivial positive and negative witnesses.

**Sources**: [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A compendium of continuous lattices*; [Bezhanishvili & Holliday 2019](https://doi.org/10.1017/jsl.2019.11), *Choice-free Stone duality*


