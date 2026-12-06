# Marked Group

Area `PaperLib.GroupTheory.MarkedGroup` of DeepMind's PaperLib: 11 modules, 803 public theorems, 198 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 143 | Marked Groups, Normal Quotient Lattices, Presentations, and Quasivarieties |
| `DysonGroup` | 83 | Modular Wreath Quotients, Residual Finiteness of `A ≀ ℤ`, and Dyson's Lamplighter Doubles |
| `GeneralMarking` | 50 | Spaces of Groups Marked by an Arbitrary Group |
| `Operations` | 70 | Marked Group Operations Across Arities and Non-Finitely-Presented Marked Groups |
| `Orderable` | 92 | Orderable, Indicable, and LEF Groups |
| `ProfiniteInt` | 75 | Profinite Topology on the Integers and Inverse-System Compatibility |
| `Quasivariety` | 76 | Cantor Cylinder Basis, Ultralimit Cones, Orderable Quasivarieties, and Arity Separation |
| `ResidualFiniteness` | 31 | Functoriality of Finite Residuals, Automorphism Groups, and Extension Criteria |
| `StrongCover` | 37 | Factorization Property, Shortenable Limit Groups, and Strong Covers |
| `Variety` | 75 | Varieties of Marked Groups, Quasi-Identity Classes, and Monolithic Exclusion |
| `Word` | 71 | Group Words, Verbal Subgroups, Variety Identities, and Quasi-Identities |

### Marked Groups, Normal Quotient Lattices, Presentations, and Quasivarieties

`PaperLib.GroupTheory.MarkedGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/Basic.lean) · 143 public theorems · 27 definitions · 1,133 lines

Generating families (`Group.IsGeneratingFamily`), marked morphisms (`Group.IsMarkedHom`, `Group.MarkedHom`), and marked equivalences (`Group.MarkedEquiv`) characterize marked quotients and isomorphisms via `FreeGroup.lift` kernels (`Group.IsGeneratingFamily.quotientKerEquiv`), alongside permanence of `Group.IsCommTransitive` and failure on `FreeGroup (Fin 2) × FreeGroup (Fin 2)`.

**Main declarations**

- `Group.IsGeneratingFamily`, `Group.IsMarkedHom`, `Group.MarkedHom`, `Group.MarkedEquiv`, `Group.IsGeneratingFamily.quotientKerEquiv`, `Group.IsGeneratingFamily.existsUnique_isMarkedHom_iff_ker_le`, `Group.IsGeneratingFamily.nonempty_markedEquiv_iff_ker_eq`, `Group.IsCommTransitive.of_injective`, `MulEquiv.isCommTransitive_iff`, `Group.IsCommTransitive.of_commGroup`, `Group.not_isCommTransitive_prod_freeGroup`.
- `MarkedGroup.instCompleteLattice`, `MarkedGroup.orderIsoNormalSublatticeDual`, `MarkedGroup.Carrier`, `MarkedGroup.gen`, `MarkedGroup.equivOfGeneratingFamily`, `MarkedGroup.quotientHom`, `MarkedGroup.supToProdHom`, `MarkedGroup.ofRelators`, `MarkedGroup.IsFinitelyPresented`, `MarkedGroup.resMarkedGroup`, `MarkedGroup.resClass`, `MarkedGroup.ImpliesRelTo`, `MarkedGroup.ImpliesRelToFin`, `MarkedGroup.IsQuasivariety`, `MarkedGroup.qvarMarkedGroups`, `MarkedGroup.resClass_eq_qvarMarkedGroups_iff`, `MarkedGroup.exists_mem_of_mem_qvarMarkedGroups_finset`, `MarkedGroup.commTransitiveMarkings`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Grigorchuk 1985](https://doi.org/10.1070/im1985v025n02abeh001281), *Degrees of growth of finitely generated groups, and the theory of invariant means*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*


### Modular Wreath Quotients, Residual Finiteness of `A ≀ ℤ`, and Dyson's Lamplighter Doubles

`PaperLib.GroupTheory.MarkedGroup.DysonGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/DysonGroup.lean) · 83 public theorems · 35 definitions · 992 lines

For a commutative group `A`, this module constructs the modular fiber-product projections `RestrictedBase.modIntHom` and `StandardRestrictedWreathProduct.modIntQuotientHom` from `StandardRestrictedWreathProduct A (Multiplicative ℤ)` onto the modular wreath products `StandardRestrictedWreathProduct A (Multiplicative (ZMod k))`, proves quantitative separation above `StandardRestrictedWreathProduct.sepBound`, deduces `Group.ResiduallyFinite` and `Group.IsLEF` when `A` is finite (including the classical lamplighter group `(ℤ/2ℤ) ≀ ℤ`), and develops V. H. Dyson's continuum family of `4`-generated lamplighter doubles `DysonGroup A` (`A ⊆ ℤ`).

**Main declarations**

- `RestrictedBase.modIntHom`, `RestrictedBase.modIntHom_single`, `RestrictedBase.modIntHom_apply_coe`, `RestrictedBase.modIntHom_shiftHom`, `RestrictedBase.modIntHom_surjective`: modular fiber-product homomorphisms on restricted bases.
- `StandardRestrictedWreathProduct.modIntQuotientHom`, `StandardRestrictedWreathProduct.modIntQuotientHom_surjective`, `StandardRestrictedWreathProduct.sepBound`, `StandardRestrictedWreathProduct.modIntQuotientHom_ne_one_of_sepBound_le`, `StandardRestrictedWreathProduct.instResiduallyFiniteInt`, `StandardRestrictedWreathProduct.isLEF_int`: modular wreath quotients, quantitative separation, residual finiteness, and LEF for `A ≀ ℤ`.
- `StandardRestrictedWreathProduct.lampGen`, `StandardRestrictedWreathProduct.shiftGen`, `StandardRestrictedWreathProduct.lampAt`, `StandardRestrictedWreathProduct.shiftGen_zpow_conj_lampGen`, `StandardRestrictedWreathProduct.lampGen_sq`, `StandardRestrictedWreathProduct.lampAt_sq`, `StandardRestrictedWreathProduct.commute_lampAt`, `StandardRestrictedWreathProduct.residuallyFinite_lamplighter`, `StandardRestrictedWreathProduct.isLEF_lamplighter`: classical lamplighter group `(ℤ/2ℤ) ≀ ℤ`.
- `DysonGen`, `DysonGen.equivFinFour`, `dysonRels`, `dysonNormalSubgroup`, `DysonGroup`, `DysonGroup.lift`, `DysonGroup.hom_ext`, `DysonGroup.mapOfSubset`, `DysonGroup.mapOfSubset_surjective`, `DysonGroup.genFamily`, `dysonMarkedGroup`: Dyson's lamplighter doubles and `4`-marked groups.
- `DysonGroup.sepHomZMod`, `DysonGroup.u_eq_uHat_iff`, `dysonNormalSubgroup_le_iff_subset`, `dysonNormalSubgroup_injective`, `dysonMarkedGroup_ker_le_iff_subset`, `dysonMarkedGroup_injective`, `dysonMarkedGroup_le_iff_subset`, `dysonMarkedGroupOrderEmbedding`, `DysonGroup.u_mul_uHat_inv_mem_finiteResidual_iff`, `DysonGroup.liftProfiniteClosure`, `DysonGroup.liftProfiniteClosure_comp_mapOfSubset`, `DysonGroup.existsUnique_factor_profiniteClosure`, `DysonGroup.not_residuallyFinite_of_not_isProfiniteClosed`, `DysonGroup.not_residuallyFinite_univ_diff_singleton`, `DysonGroup.instNontrivial`: lamp separation, marked-group embedding, profinite factorization, and non-residual-finiteness.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Dyson 1974](https://doi.org/10.1017/s144678870001805x), *A family of groups with nice word problems*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*; [Meskin 1974](https://doi.org/10.1090/s0002-9939-1974-0335645-5), *A finitely generated residually finite group with an unsolvable word problem*; [Baumslag 1963](https://doi.org/10.1090/s0002-9947-1963-0144949-8), *On the residual finiteness of generalised free products of nilpotent groups*


### Spaces of Groups Marked by an Arbitrary Group

`PaperLib.GroupTheory.MarkedGroup.GeneralMarking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/GeneralMarking.lean) · 50 public theorems · 10 definitions · 561 lines

For any group $G$, the space $\mathfrak{G}(G)$ of *groups marked by $G$* parametrizes quotients of $G$ by its normal subgroups, topologized via the indicator embedding into the Cantor space $G \to \mathrm{Bool}$. This generalizes the classical Champetier–Guirardel space of $n$-marked groups (the special case $G = F_n$) to arbitrary marking groups $G$.

**Main declarations**

- `Group.MarkedBy`: the space of normal subgroups of a group $G$, with quotient abbreviation `Group.MarkedBy.Quotient` and constructor `Group.MarkedBy.ofHom` from a group homomorphism.
- `Group.MarkedBy.kerIndicator`: indicator map into $G \to \mathrm{Bool}$, proved to be a closed embedding (`Group.MarkedBy.isClosedEmbedding_kerIndicator`), equipping `Group.MarkedBy G` with compact, Hausdorff, totally disconnected topology (`instCompactSpace`, `instT2Space`, `instTotallyDisconnectedSpace`) and pointwise convergence characterization `Group.MarkedBy.tendsto_nhds_iff`.
- `Group.MarkedBy.Covers`: the covering partial order $M_1.\mathrm{ker} \le M_2.\mathrm{ker}$, proved closed in the product topology (`Group.MarkedBy.isClosed_covers`).
- `Group.MarkedBy.basicNbhd`: clopen cylinder neighborhoods $\mathfrak{V}_U(M)$ indexed by finite subsets $U \subseteq G$, forming a neighborhood basis (`Group.MarkedBy.isBasis_basicNbhd`).
- `Group.MarkedBy.pullbackMarking`: marker-change pullback along $\pi : G \to G'$, proved continuous (`Group.MarkedBy.continuous_pullbackMarking`), a closed embedding for surjective $\pi$ (`Group.MarkedBy.isClosedEmbedding_pullbackMarking_of_surjective`), and having open range when $\ker \pi$ is the normal closure of a finite set (`Group.MarkedBy.isOpen_range_pullbackMarking_of_finite_normalClosure`).
- `Group.MarkedBy.stableKernel`: the eventual normal subgroup of a sequence of normal subgroups, matching the kernel of a convergent sequence (`Group.MarkedBy.ker_eq_stableKernel_of_tendsto`).
- `Group.MarkedBy.IsFiltration`, `Group.LimitGroupsOver`: antitone filtrations of marked groups and their closed limit-group loci (`Group.isClosed_limitGroupsOver`, `Group.mem_limitGroupsOver_of_tendsto`).

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*; [Grigorchuk 1985](https://doi.org/10.1070/im1985v025n02abeh001281), *Degrees of growth of finitely generated groups, and the theory of invariant means*


### Marked Group Operations Across Arities and Non-Finitely-Presented Marked Groups

`PaperLib.GroupTheory.MarkedGroup.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/Operations.lean) · 70 public theorems · 21 definitions · 869 lines

This module constructs the disjoint-union poset `LimitGroup.SigmaMarkedGroup` across all finite generating arities together with its arity-preserving residual closure operator `LimitGroup.SigmaMarkedGroup.resSigmaMarkedGroup`, develops block free-group projections and inclusions (`FreeGroup.projLeft`, `FreeGroup.projRight`, `FreeGroup.blockInl`, `FreeGroup.blockInr`) and the marked direct product (`LimitGroup.MarkedGroup.directProd`) and marked free product (`LimitGroup.MarkedGroup.freeProd`) with their carrier isomorphisms and factor-recovery pullbacks, and constructs the shifted transposition `2`-marked group `LimitGroup.MarkedGroup.shiftLimitMarkedGroup` witnessing a nontrivial non-finitely-presented marked group.

**Main declarations**

- `LimitGroup.SigmaMarkedGroup`, `LimitGroup.SigmaMarkedGroup.equivSigma`, `LimitGroup.SigmaMarkedGroup.QuotientLe`, `LimitGroup.SigmaMarkedGroup.instPartialOrder`, `LimitGroup.SigmaMarkedGroup.ofMarkedGroupOrderEmbedding`, `LimitGroup.SigmaMarkedGroup.resSigmaMarkedGroup`: disjoint-union poset of marked groups across finite arities, fiber order embeddings, and arity-indexed residual closure.
- `FreeGroup.projLeft`, `FreeGroup.projRight`, `FreeGroup.blockInl`, `FreeGroup.blockInr`: block projections and inclusions between `FreeGroup (Fin k)`, `FreeGroup (Fin m)`, and `FreeGroup (Fin (k + m))`.
- `LimitGroup.MarkedGroup.directProd`, `LimitGroup.MarkedGroup.directProdCarrierEquiv`, `LimitGroup.MarkedGroup.comap_blockInl_directProd`, `LimitGroup.MarkedGroup.comap_blockInr_directProd`, `LimitGroup.MarkedGroup.top_directProd_top_notMem_commTransitiveMarkings`: marked direct products, carrier isomorphism `(directProd G H).Carrier ≃* G.Carrier × H.Carrier`, factor recovery, and failure of commutative transitivity for `directProd (⊤ : MarkedGroup 2) ⊤`.
- `LimitGroup.MarkedGroup.freeProd`, `LimitGroup.MarkedGroup.freeProdCarrierEquiv`, `LimitGroup.MarkedGroup.comap_blockInl_freeProd`, `LimitGroup.MarkedGroup.comap_blockInr_freeProd`: marked free products, carrier isomorphism `(freeProd G H).Carrier ≃* Monoid.Coprod G.Carrier H.Carrier`, and factor recovery.
- `LimitGroup.MarkedGroup.shiftPermHom`, `LimitGroup.MarkedGroup.shiftTailSubgroup`, `LimitGroup.MarkedGroup.shiftLimitMarkedGroup`, `LimitGroup.MarkedGroup.nontrivial_carrier_shiftLimitMarkedGroup`, `LimitGroup.MarkedGroup.not_isFinitelyPresented_shiftLimitMarkedGroup`: shifted transposition representations in `Equiv.Perm ℤ` and a nontrivial non-finitely-presented `2`-marked group.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*; [Grigorchuk 1985](https://doi.org/10.1070/im1985v025n02abeh001281), *Degrees of growth of finitely generated groups, and the theory of invariant means*


### Orderable, Indicable, and LEF Groups

`PaperLib.GroupTheory.MarkedGroup.Orderable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/Orderable.lean) · 92 public theorems · 24 definitions · 1,027 lines

This module develops left-orderable and bi-orderable groups via invariant linear orders and positive cones, normal-quotient cone criteria, lexicographic bi-orderability and failure of commutation transitivity for Heisenberg groups, indicable and locally indicable groups, the finite residual and residually finite reflection, and groups locally embeddable into finite groups (LEF).

**Main declarations**

- `Group.IsLeftOrderable`, `Group.IsBiOrderable`, `Group.LeftPositiveCone`, `Group.BiPositiveCone`, `Group.LeftPositiveCone.ofLinearOrder_toLinearOrder`, `Group.BiPositiveCone.ofLinearOrder_toLinearOrder`, `Group.isLeftOrderable_iff_nonempty_leftPositiveCone`, `Group.isBiOrderable_iff_nonempty_biPositiveCone`, `Group.IsLeftOrderable.pow_eq_one`, `Group.IsLeftOrderable.isMulTorsionFree`, `Group.IsBiOrderable.hasUniqueRoots`.
- `QuotientGroup.leftPositiveConeOfPreimage`, `QuotientGroup.isLeftOrderable_of_cone`, `QuotientGroup.biPositiveConeOfPreimage`, `QuotientGroup.isBiOrderable_of_cone`.
- `TauCeti.HeisenbergGroup.toLexTriple`, `TauCeti.HeisenbergGroup.isBiOrderable`, `TauCeti.HeisenbergGroup.not_isCommTransitive`, `TauCeti.HeisenbergGroup.zpow_of_mul_xy_eq_zero`, `TauCeti.HeisenbergGroup.closure_range_genFamily_int`.
- `Group.IsIndicable`, `Group.IsLocallyIndicable`, `Group.isLocallyIndicable_iff_fg_nontrivial`, `Group.IsLocallyIndicable.of_injective`, `Group.IsLocallyIndicable.prod`, `Group.IsLocallyIndicable.pow_eq_one`, `Group.IsLocallyIndicable.isMulTorsionFree`.
- `Group.finiteResidual`, `Group.mem_finiteResidual_iff`, `Group.finiteResidual_eq_bot_iff`, `Group.ResFinQuotient`, `Group.liftFiniteResidual`, `Group.existsUnique_monoidHom_comp_mk'_finiteResidual`, `Group.residuallyFinite_iff_forall_ne_one`, `Group.IsPartialMulHom`, `Group.IsLEF`, `Group.isLEF_iff_exists_isPartialMulHom`, `Group.ResiduallyFinite.isLEF`, `Group.IsLEF.pi`, `Group.commute_of_mul_eq_sq_mul_of_finite`, `Group.not_isLEF_of_mul_eq_sq_mul`, `Group.not_isLEF_perm_int_prod`, `Group.not_residuallyFinite_perm_int_prod`.

**Sources**: [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rhemtulla & Rolfsen 2002](https://doi.org/10.1090/s0002-9939-02-06413-4), *Local indicability in ordered groups: Braids and elementary amenable groups*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*


### Profinite Topology on the Integers and Inverse-System Compatibility

`PaperLib.GroupTheory.MarkedGroup.ProfiniteInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/ProfiniteInt.lean) · 75 public theorems · 13 definitions · 772 lines

Flags: 1 formalization caveat

Arithmetic cosets, profinite topology, divisibility closure, and `ZMod` inverse-system compatibility on `ℤ`, together with bridges to `Group.profiniteTopology (Multiplicative ℤ)` and to the topological ring of profinite integers `Additive TauCeti.zHat`.

**Main declarations**

- `Int.profiniteBasicCoset`, `Int.profiniteBasicCoset_def`, `Int.mem_profiniteBasicCoset_iff`, `Int.self_mem_profiniteBasicCoset`, `Int.mem_profiniteBasicCoset_iff_dvd`: arithmetic cosets `z + kℤ`.
- `Int.IsProfiniteOpen`, `Int.isProfiniteOpen_def`, `Int.isProfiniteOpen_iff`, `Int.isProfiniteOpen_empty`, `Int.isProfiniteOpen_univ`, `Int.IsProfiniteOpen.inter`, `Int.isProfiniteOpen_sUnion`: open sets in the profinite topology on `ℤ`.
- `Int.profiniteTopology`, `Int.profiniteTopology_def`, `Int.isOpen_profiniteTopology_iff`, `Int.IsProfiniteClosed`, `Int.isProfiniteClosed_def`, `Int.isProfiniteClosed_iff`, `Int.isClosed_profiniteTopology_iff`, `Int.profiniteTopology_eq_induced_groupProfiniteTopology`: explicit profinite `TopologicalSpace ℤ` and identification with the topology induced from `Group.profiniteTopology (Multiplicative ℤ)`.
- `Int.isProfiniteOpen_profiniteBasicCoset`, `Int.isProfiniteClosed_profiniteBasicCoset`, `Int.profiniteClosure`, `Int.profiniteClosure_def`, `Int.mem_profiniteClosure_iff`, `Int.closure_profiniteTopology_eq_profiniteClosure`, `Int.subset_profiniteClosure`, `Int.profiniteClosure_mono`, `Int.profiniteClosure_idem`, `Int.profiniteClosure_eq_self_iff_isProfiniteClosed`: clopen cosets and divisibility closure.
- `Int.isProfiniteClosed_singleton`, `Int.IsProfiniteClosed.of_finite`, `Int.not_isProfiniteOpen_singleton`, `Int.profiniteClosure_univ_diff_singleton`, `Int.not_isProfiniteClosed_univ_diff_singleton`, `Int.exists_isProfiniteOpen_nontrivial`, `Int.exists_not_isProfiniteOpen`, `Int.exists_isProfiniteClosed_nontrivial`, `Int.exists_not_isProfiniteClosed`: finite closed sets, punctured-integer density, and `[Nontrivial]` witnesses.
- `Int.IsProfiniteCompatible`, `Int.isProfiniteCompatible_def`, `Int.isProfiniteCompatible_iff`, `Int.profiniteOfInt`, `Int.profiniteOfInt_def`, `Int.profiniteOfInt_apply`, `Int.profiniteOfIntRingHom`, `Int.isProfiniteCompatible_profiniteOfInt`, `Int.isProfiniteCompatible_zero`, `Int.isProfiniteCompatible_one`, `Int.IsProfiniteCompatible.add`, `Int.IsProfiniteCompatible.neg`, `Int.IsProfiniteCompatible.sub`, `Int.IsProfiniteCompatible.mul`, `Int.not_isProfiniteCompatible_ite`, `Int.exists_isProfiniteCompatible_nontrivial`, `Int.exists_not_isProfiniteCompatible`, `Int.IsProfiniteCompatible.exists_profiniteOfInt_eq_on_finset`, `Int.profiniteOfInt_injective`, `Int.mem_profiniteClosure_iff_exists_profiniteOfInt_eq`: positive-moduli `ZMod` compatibility, subring closure, simultaneous congruence approximation, and divisibility-closure detection.
- `Int.profiniteThreadSubring`, `Int.mem_profiniteThreadSubring_iff`, `Int.isProfiniteCompatible_iff_mem_profiniteThreadSubring`, `Int.profiniteOfZHat`, `Int.isProfiniteCompatible_profiniteOfZHat`, `Int.existsUnique_zHat_toZMod_eq`, `Int.isProfiniteCompatible_iff_exists_zHat_toZMod_eq`, `Int.zHat_toZMod_intCast`, `Int.zHatRingEquivProfiniteThread`, `Int.continuous_zHatRingEquivProfiniteThread`, `Int.continuous_zHatRingEquivProfiniteThread_symm`, `Int.zHatHomeomorphProfiniteThread`, `Int.profiniteThreadOfIntRingHom`, `Int.profiniteThreadOfIntRingHom_injective`, `Int.denseRange_profiniteThreadOfIntRingHom`: compatible positive-moduli subring, topological ring equivalence with `Additive TauCeti.zHat.{0}`, and injective dense integer diagonal ring homomorphism.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*


### Cantor Cylinder Basis, Ultralimit Cones, Orderable Quasivarieties, and Arity Separation

`PaperLib.GroupTheory.MarkedGroup.Quasivariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/Quasivariety.lean) · 76 public theorems · 12 definitions · 828 lines

Under quotient dominance, `MarkedGroup n` inherits modularity (`LimitGroup.MarkedGroup.instIsModularLattice`) from `Subgroup.normalSublattice (FreeGroup (Fin n))` across `MarkedGroup.orderIsoNormalSublatticeDual`. In the Cantor indicator topology on `MarkedGroup n`, finite-constraint cylinder sets `LimitGroup.MarkedGroup.cylinderSet R₀ D` are clopen and form a topological basis (`LimitGroup.MarkedGroup.isTopologicalBasis_cylinderSet`). Consequently, whenever a class `C : Set (MarkedGroup n)` contains `⊥` and is closed under binary joins `⊔`, its quasivariety closure `qvarMarkedGroups C` coincides with its topological closure `closure C` (`LimitGroup.MarkedGroup.qvarMarkedGroups_eq_closure`), and any quasivariety with those closure properties is closed in `MarkedGroup n`.

**Main declarations**

- `LimitGroup.MarkedGroup.instIsModularLattice`, `LimitGroup.MarkedGroup.cylinderSet`, `LimitGroup.MarkedGroup.isClopen_cylinderSet`, `LimitGroup.MarkedGroup.isTopologicalBasis_cylinderSet`, `LimitGroup.MarkedGroup.mem_qvarMarkedGroups_iff_forall_cylinderSet`, `LimitGroup.MarkedGroup.qvarMarkedGroups_eq_closure`, `LimitGroup.MarkedGroup.IsQuasivariety.isClosed_of_bot_mem_of_sup_mem`.
- `LimitGroup.MarkedGroup.QvarPairIdx`, `LimitGroup.MarkedGroup.ultralimitSet`, `LimitGroup.MarkedGroup.lefMarkings`, `LimitGroup.MarkedGroup.leftOrderableMarkings`, `LimitGroup.MarkedGroup.biOrderableMarkings`, `LimitGroup.MarkedGroup.locallyIndicableMarkings`, `LimitGroup.MarkedGroup.leftOrderableMarkings_subset_torsionFreeMarkings`, `LimitGroup.MarkedGroup.qvarMarkedGroups_lefMarkings`, `LimitGroup.MarkedGroup.isQuasivariety_lefMarkings`, `LimitGroup.MarkedGroup.isClosed_lefMarkings`, `LimitGroup.MarkedGroup.qvarMarkedGroups_leftOrderableMarkings`, `LimitGroup.MarkedGroup.isQuasivariety_leftOrderableMarkings`, `LimitGroup.MarkedGroup.isClosed_leftOrderableMarkings`, `LimitGroup.MarkedGroup.qvarMarkedGroups_biOrderableMarkings`, `LimitGroup.MarkedGroup.isQuasivariety_biOrderableMarkings`, `LimitGroup.MarkedGroup.isClosed_biOrderableMarkings`.
- `LimitGroup.MarkedGroup.heisenbergMarking`, `LimitGroup.MarkedGroup.intMarking`, `LimitGroup.MarkedGroup.zmodTwoMarking`, `LimitGroup.MarkedGroup.heisenbergMarkingCarrierMulEquiv`, `LimitGroup.MarkedGroup.abelianMarkings_eq_univ_of_lt_two`, `LimitGroup.MarkedGroup.abelianMarkings_eq_commTransitiveMarkings_of_lt_two`, `LimitGroup.MarkedGroup.biOrderableMarkings_subset_commTransitiveMarkings_iff`, `LimitGroup.MarkedGroup.not_commTransitiveMarkings_subset_biOrderableMarkings`.

**Sources**: [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*; [Rhemtulla & Rolfsen 2002](https://doi.org/10.1090/s0002-9939-02-06413-4), *Local indicability in ordered groups: Braids and elementary amenable groups*


### Functoriality of Finite Residuals, Automorphism Groups, and Extension Criteria

`PaperLib.GroupTheory.MarkedGroup.ResidualFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/ResidualFiniteness.lean) · 31 public theorems · 1 definitions · 495 lines

This module develops cross-universe functoriality of the finite residual `Group.finiteResidual` (extending `PaperLib.GroupTheory.MarkedGroup.Orderable` and reusing permanence lemmas from `PaperLib.GroupTheory.Quotient.Hopfian`), proves that the automorphism group of every finitely generated abelian group is residually finite via congruence reduction modulo `m`-th powers / multiples, and establishes exact finite-residual identification and non-residual-finiteness transfer criteria for group extensions together with `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- **Cross-universe functoriality and finite-target characterization**: `Group.finiteResidual_le_comap`, `Group.map_finiteResidual_le`, `Group.mem_finiteResidual_map`, `Group.instCharacteristicFiniteResidual`, `MulEquiv.map_finiteResidual`, `Group.finiteResidual_le_ker_of_residuallyFinite`, `Group.map_eq_one_of_mem_finiteResidual`, `Group.mem_finiteResidual_iff_forall_finite`, `Group.residuallyFinite_iff_forall_ne_one_univ`.
- **Automorphism groups of finitely generated abelian groups**: `Subgroup.characteristic_range_powMonoidHom`, `AddSubgroup.characteristic_range_nsmulAddMonoidHom`, `MulAut.modPowHom`, `AddAut.modNsmulHom`, `MulAut.modPowHom_mk`, `AddAut.modNsmulHom_mk`, `MulAut.mem_ker_modPowHom_iff`, `AddAut.mem_ker_modNsmulHom_iff`, `AddSubgroup.iInf_range_nsmulAddMonoidHom_eq_bot`, `Subgroup.iInf_range_powMonoidHom_eq_bot`, `MulAut.instResiduallyFinite`, `AddAut.instResiduallyFinite`, `AddAut.residuallyFinite_of_moduleFinite`, `Group.ResiduallyFinite.of_injective_mulAut`, `AddGroup.ResiduallyFinite.of_injective_addAut`, `Group.ResiduallyFinite.of_injective_addAut`, `Group.ResiduallyFinite.of_faithfulDistribMulAction`.
- **Extension finite-residual transfer and non-residual-finiteness criteria**: `Group.finiteResidual_eq_ker_of_ker_le`, `Group.finiteResidual_eq_ker_of_map_le`, `Group.not_residuallyFinite_iff_finiteResidual_ne_bot`, `Group.not_residuallyFinite_iff_exists_mem_finiteResidual_ne_one`, `Group.not_residuallyFinite_of_ker_ne_bot_of_le_finiteResidual`, `Group.not_residuallyFinite_of_map_finiteResidual`, `Group.not_residuallyFinite_of_ker_ne_bot_of_map_le`, `Group.finiteResidual_eq_top_of_radicable`.
- **`[Nontrivial]` witnesses**: `AddAut.nontrivial_int_prod_int`, `AddAut.residuallyFinite_int_prod_int`, `Group.residuallyFinite_multiplicative_addAut_int_prod_int`, `Group.finiteResidual_multiplicative_rat`, `Group.finiteResidual_multiplicative_rat_prod_int`, `Group.not_residuallyFinite_multiplicative_rat_prod_int`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Baumslag 1963](https://doi.org/10.1090/s0002-9947-1963-0144949-8), *On the residual finiteness of generalised free products of nilpotent groups*; [Grossman 1974](https://doi.org/10.1112/jlms/s2-9.1.160), *On the Residual Finiteness of Certain Mapping Class Groups*


### Factorization Property, Shortenable Limit Groups, and Strong Covers

`PaperLib.GroupTheory.MarkedGroup.StrongCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/StrongCover.lean) · 37 public theorems · 27 definitions · 1,490 lines

This module develops the marked-group and Bass–Serre covering predicates used in the study of limit groups over filtrations $\mathcal{F} = (\mathcal{F}_k)_{k \in \mathbb{N}}$ of groups:

1. **Factorization property** (`PaperLib.Group.MarkedBy.HasFactorizationProperty`): a marked group $M \in \mathfrak{G}(G)$ has the factorization property over a filtration $\mathcal{F}$ when some finite subset $W \subseteq M.\mathrm{ker}$ and threshold $K \in \mathbb{N}$ force every $N \in \mathcal{F}_k$ ($k \ge K$) containing $W$ in its kernel to be covered by $M$.
2. **Fully residually $\mathcal{F}$ groups** (`PaperLib.Group.IsFullyResidually`): every finite subset $W \subseteq L$ embeds under a homomorphism into a group in $\mathcal{F}_k$ for every $k$.
3. **Shortenable sequences and limit groups** (`PaperLib.Group.MarkedBy.IsShortenableSeq`, `PaperLib.Group.MarkedBy.IsShortenable`) relative to a subgroup $\mathrm{Mod} \le \mathrm{Aut}(G)$ of automorphisms preserving $M.\mathrm{ker}$, and **infinite descending sequences** (`PaperLib.Group.MarkedBy.IsInfiniteDescendingSeq`) of proper marked quotients.
4. **Strong covers of marked splittings** (`PaperLib.Group.StrongCover`) and **tail convergence of sequences of strong covers** (`PaperLib.Group.StrongCoverSeq.ConvergesTo`).

**Main declarations**

- `PaperLib.Group.MarkedBy.filtrationOfClass`, `PaperLib.Group.MarkedBy.pullbackMarking_mem_filtrationOfClass`: marked-group filtration induced by a family of groups and its pullback invariance.
- `PaperLib.Group.MarkedBy.HasFactorizationProperty`, `PaperLib.Group.MarkedBy.hasFactorizationProperty_of_finite_normalClosure`: factorization property and finite-relation criterion.
- `PaperLib.Group.IsFullyResidually`, `PaperLib.Group.isFullyResidually_of_mem`: fully residually $\mathcal{F}$ predicate.
- `PaperLib.Group.MarkedBy.autStabilizer`, `PaperLib.Group.MarkedBy.IsShortenableSeq`, `PaperLib.Group.MarkedBy.IsShortenable`, `PaperLib.Group.MarkedBy.HasFactorizationProperty.isShortenable`: automorphism stabilizers, shortenable sequences via marking precomposition, and shortenability from factorization.
- `PaperLib.Group.MarkedBy.IsInfiniteDescendingSeq`: infinite strictly descending quotient chains.
- `PaperLib.Group.StrongCover`, `PaperLib.Group.StrongCover.refl`, `PaperLib.Group.StrongCover.markedBy_covers`, `PaperLib.Group.StrongCover.mapV_surjective`, `PaperLib.Group.StrongCover.mapE_surjective`, `PaperLib.Group.StrongCoverSeq.ConvergesTo`, `PaperLib.Group.StrongCoverSeq.convergesTo_shift_iff`, `PaperLib.Group.StrongCoverSeq.convergesTo_const_refl`: strong covers of marked $H$-trees and their tail convergence.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Louder & Touikan 2017](https://doi.org/10.2140/gt.2017.21.1805), *Strong accessibility for finitely presented groups*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*


### Varieties of Marked Groups, Quasi-Identity Classes, and Monolithic Exclusion

`PaperLib.GroupTheory.MarkedGroup.Variety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/Variety.lean) · 75 public theorems · 14 definitions · 832 lines

This module develops word and quasi-identity evaluation on `TauCeti.LimitGroup.MarkedGroup`, Birkhoff varieties and quasi-identity classes of `n`-marked groups, concrete varieties (abelian, nilpotent, solvable, and bounded-exponent) and the torsion-free quasivariety, monolithic marked groups and their bridge to `Group.monolith`, and monolithic subgroup exclusion via universal Horn clauses.

**Main declarations**

- `LimitGroup.MarkedGroup.evalWord_gen_eq_mk`, `LimitGroup.MarkedGroup.evalWord_gen_eq_one_iff`, `LimitGroup.MarkedGroup.satisfiesIdentity_carrier_iff_forall_hom_mem_ker`, `LimitGroup.MarkedGroup.satisfies_quasiIdentity_carrier_iff_forall_hom_mem_ker`.
- `LimitGroup.MarkedGroup.IsInvariantUnderMarkingChange`, `LimitGroup.MarkedGroup.IsDefinedByIdentities`, `LimitGroup.MarkedGroup.IsVariety`, `LimitGroup.MarkedGroup.varMarkedGroups`, `LimitGroup.MarkedGroup.IsDefinedByQuasiIdentities`, `LimitGroup.MarkedGroup.isQuasivariety_setOf_satisfies`.
- `LimitGroup.MarkedGroup.abelianMarkings`, `LimitGroup.MarkedGroup.nilpotentMarkings`, `LimitGroup.MarkedGroup.solvableMarkings`, `LimitGroup.MarkedGroup.exponentMarkings`, `LimitGroup.MarkedGroup.torsionFreeMarkings`, `LimitGroup.MarkedGroup.not_isVariety_torsionFreeMarkings`.
- `LimitGroup.MarkedGroup.IsMonolithicWith`, `LimitGroup.MarkedGroup.IsMonolithic`, `LimitGroup.MarkedGroup.isMonolithicWith_iff_mem_monolith`, `LimitGroup.MarkedGroup.isMonolithic_iff_isMonolithic_carrier`, `LimitGroup.MarkedGroup.c2MarkedGroup`, `LimitGroup.MarkedGroup.avoidsMonolithicMarkings`, `LimitGroup.MarkedGroup.satisfies_avoidsMonolithicQuasiIdentity_iff_not_exists_injective`.

**Sources**: [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*


### Group Words, Verbal Subgroups, Variety Identities, and Quasi-Identities

`PaperLib.GroupTheory.MarkedGroup.Word` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/MarkedGroup/Word.lean) · 71 public theorems · 14 definitions · 842 lines

This module develops evaluation of free-group words on arbitrary groups, canonical words defining the abelian, nilpotent, solvable, and Burnside exponent varieties, verbal subgroups and their universal quotient property, characterization of lower central and derived series as verbal subgroups, and group quasi-identities over arbitrary variable alphabets together with homomorphism/product preservation properties and `[Nontrivial]` separating witnesses.

**Main declarations**

- `FreeGroup.evalWord`: evaluation of a word `w : FreeGroup α` on a valuation `g : α → G`.
- `FreeGroup.commutatorWord`, `FreeGroup.nilpotentWord`, `FreeGroup.solvableWord`, `FreeGroup.exponentWord`: canonical variety words for commutativity, nilpotency, solvability, and bounded exponent.
- `FreeGroup.evalWord_solvableWord_mem_derivedSeries`, `FreeGroup.evalWord_nilpotentWord_mem_lowerCentralSeries`: values of `solvableWord d` and `nilpotentWord c` lie in `Subgroup.derivedSeries G d` and `(⊤ : Subgroup G).lowerCentralSeries c`.
- `Group.SatisfiesIdentity`, `Group.SatisfiesIdentitySet`, `Group.verbalSubgroup`: group laws, verbal subgroups, functoriality (`Group.map_verbalSubgroup_le`, `Group.map_verbalSubgroup_of_surjective`), and universal verbal quotients (`Group.satisfiesIdentitySet_quotient_iff`, `Group.satisfiesIdentitySet_quotient_verbalSubgroup`).
- `Group.verbalSubgroup_singleton_nilpotentWord`, `Group.satisfiesIdentity_nilpotentWord_iff`, `Group.verbalSubgroup_singleton_solvableWord`, `Group.satisfiesIdentity_solvableWord_iff`: identification of lower central and derived series terms with verbal subgroups of `nilpotentWord c` and `solvableWord d`.
- `Group.QuasiIdentity`, `Group.QuasiIdentity.Satisfies`, `Group.identityQuasiIdentity`, `Group.powerQuasiIdentity`, `Group.avoidsMonolithicQuasiIdentity`: universal Horn clauses over arbitrary variable alphabets, characterization of `IsMulTorsionFree`, `HasUniqueRoots` satisfaction, failure under quotients (`Group.not_satisfies_powerQuasiIdentity_two_zmod_two`), and subgroup/product preservation.

**Sources**: [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


