# Group Cohomology

Area `PaperLib.GroupTheory.GroupCohomology` of DeepMind's PaperLib: 12 modules, 687 public theorems, 244 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianH2Splitting` | 51 | Commutator Splitting of $H^2(A, B)$, Symmetric Subgroup, and Cup-Product Realizations |
| `BaerSum` | 104 | Pullback, Pushout, and Baer Sum of Group Extensions |
| `CentralExtensionLifting` | 23 | Exponent-$p$ Central Extension Splitting, Lifting Criteria, and Alternating Extensions |
| `CentralIntExtension` | 42 | Central Integer Extensions, Kronecker Pairing, and Non-Torsion Pairing |
| `ComplementConjugacy` | 62 | Abelian $H^1$ Classification of Splittings, Complement Conjugacy, and Gaschütz's Theorem |
| `DerivationComplement` | 71 | Derivation–Complement Correspondence for Split Extensions and Semidirect Products |
| `DirectProductSchur` | 75 | Schur Multiplier Decomposition of Direct Products and Bilinear Inflation |
| `FiveTerm` | 62 | The Algebraic Transgression Morphism and Five-Term Exact Sequence in Group Cohomology |
| `Harrison` | 59 | Harrison Cohomology of Additive Commutative Groups |
| `InnerConjugation` | 80 | Conjugation Functoriality and Triviality of Inner Automorphisms in Group Cohomology |
| `StemCentralTransgression` | 8 | Stem-Central Transgression and Inflation Exactness |
| `WeightedSpectralSequence` | 50 | Weight-Graded Spectral Sequences and Cohomology Surjectivity |

### Commutator Splitting of $H^2(A, B)$, Symmetric Subgroup, and Cup-Product Realizations

`PaperLib.GroupTheory.GroupCohomology.AbelianH2Splitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/AbelianH2Splitting.lean) · 51 public theorems · 15 definitions · 914 lines

For abelian groups $A$ and $B$ with trivial $A$-action on $B$, we develop the commutator exact sequence $0 \to \mathrm{Ext}_{\mathrm{ab}}(A, B) \to H^2(A, B) \xrightarrow{\omega_B} \mathrm{Alt}^2_{\mathbb{Z}}(A, B) \to 0$, its canonical splitting when squaring is bijective on $B$, and its exact cup-product realization and $\mathbb{F}_p$-spanning.

**Main declarations**

- `TauCeti.FactorSet.IsSymmetric`, `TauCeti.FactorSet.commutatorAlt`, `groupCohomology.commutatorMap`, `groupCohomology.symmetricH2`, `groupCohomology.ker_commutatorMap`, `TauCeti.GroupExtension.inl_commutatorMap_factorSet`, `TauCeti.GroupExtension.forall_mul_comm_iff_mem_symmetricH2`, `TauCeti.FactorSet.exists_ne_one_isSymmetric_and_not_isSymmetric`.
- `groupCohomology.isUnit_two_zmod`, `groupCohomology.odd_natCard_of_pow_prime_eq_one`, `groupCohomology.bijective_mul_self_of_odd_natCard`, `groupCohomology.bijective_mul_self_of_isUnit_two`, `groupCohomology.halfMulEquiv`, `groupCohomology.halfFactorSet`, `groupCohomology.canonicalSplittingH2`, `groupCohomology.commutatorMap_canonicalSplittingH2`, `groupCohomology.symmetricPartH2`, `groupCohomology.h2EquivSymmetricProdAlt`.
- `TauCeti.FactorSet.cupFactorSet`, `groupCohomology.wedgeAlt`, `groupCohomology.cupH2`, `groupCohomology.cupH2_eq_canonicalSplittingH2_wedgeAlt`, `groupCohomology.cupExtension`, `groupCohomology.range_canonicalSplittingH2_eq_closure_cupH2`, `groupCohomology.exists_cupH2_eq_canonicalSplittingH2_and_ne_two_nsmul`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Miller 1952](https://doi.org/10.1090/s0002-9939-1952-0049191-5), *The Second Homology Group of a Group; Relations among Commutators*


### Pullback, Pushout, and Baer Sum of Group Extensions

`PaperLib.GroupTheory.GroupCohomology.BaerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/BaerSum.lean) · 104 public theorems · 41 definitions · 1,114 lines

Contravariant pullback, covariant pushout along equivariant coefficient homomorphisms, and the geometric Baer sum of abelian-kernel group extensions, culminating in the canonical additive group isomorphism $\mathrm{Ext}_{\mathrm{grp}}(G, M) \simeq_+ H^2(G, M)$.

**Main declarations**

- `Rep.resOfMulDistribMulActionHom`, `Rep.ofMulDistribMulActionHom`, `TauCeti.FactorSet.instCommGroup`, `TauCeti.FactorSet.comap`, `TauCeti.FactorSet.cohomologyClassAddHom`, `TauCeti.FactorSet.cohomologyClassAddEquiv`.
- `GroupExtension.PullbackGroup`, `GroupExtension.pullback`, `GroupExtension.PushoutGroup`, `GroupExtension.pushout`, `GroupExtension.prodExt`, `GroupExtension.baerSkewHom`, `GroupExtension.baerSum`, `GroupExtension.baerSumViaPushoutEquiv`.
- `SemidirectProduct.inducesAction_toGroupExtension`, `GroupExtension.ExtClass`, `GroupExtension.extClassAddEquivH2`, `GroupExtension.exists_nontrivial_two_torsion_extClass`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Baer 1934](https://doi.org/10.1007/bf01170643), *Erweiterung von Gruppen und ihren Isomorphismen*; [Eilenberg & Mac Lane 1947](https://doi.org/10.2307/1969215), *Cohomology Theory in Abstract Groups. I*


### Exponent-$p$ Central Extension Splitting, Lifting Criteria, and Alternating Extensions

`PaperLib.GroupTheory.GroupCohomology.CentralExtensionLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/CentralExtensionLifting.lean) · 23 public theorems · 6 definitions · 737 lines

Building on `PaperLib.GroupTheory.GroupCohomology.AbelianH2Splitting`, we establish the exponent-$p$ central extension splitting theorem, abstract and continuous/profinite central extension lifting criteria, and the explicit exponent-$p$ class-$\le 2$ nilpotent central extension associated to any alternating map over $\mathbb{Z}/p\mathbb{Z}$, illustrated by the discrete Heisenberg group of order $3^3 = 27$.

**Main declarations**

- `TauCeti.GroupExtension.cohomologyClass_factorSet_mem_range_canonicalSplittingH2`.
- `TauCeti.FactorSet.continuous_comap`, `TauCeti.GroupExtension.exists_lift_iff_cohomologyClass_comap_eq_zero`, `TauCeti.GroupExtension.exists_continuous_lift_iff_exists_continuous_coboundary`, `TauCeti.GroupExtension.exists_continuous_lift_iff_contCohomologyClass_comap_eq_zero`.
- `groupCohomology.altHalfFactorSet`, `groupCohomology.centralExtensionOfAlt`, `groupCohomology.centralExtensionOfAlt_inl_range_le_center`, `groupCohomology.centralExtensionOfAlt_pow_eq_one`, `groupCohomology.centralExtensionOfAlt_isNilpotent`, `groupCohomology.centralExtensionOfAlt_nilpotencyClass_le_two`, `groupCohomology.altZModToInt`, `groupCohomology.centralExtensionOfAlt_commutator`, `groupCohomology.centralExtensionOfAlt_cohomologyClass`, `groupCohomology.heisenbergAlt3`, `groupCohomology.heisenbergExtension3`, `groupCohomology.natCard_heisenbergExtension3`, `groupCohomology.heisenbergExtension3_noncomm_and_cohomologyClass_ne_zero`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*


### Central Integer Extensions, Kronecker Pairing, and Non-Torsion Pairing

`PaperLib.GroupTheory.GroupCohomology.CentralIntExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/CentralIntExtension.lean) · 42 public theorems · 14 definitions · 1,406 lines

Building on `PaperLib.GroupTheory.GroupCohomology.FiveTerm`, `PaperLib.GroupTheory.GroupCohomology.BaerSum`, `PaperLib.GroupTheory.GroupExtension.SchurMultiplier`, and `PaperLib.RepresentationTheory.Homological.UniversalCoefficient`, this module develops the cohomological theory of central extensions by $\mathbb{Z}$ and the bar $2$-cycle Kronecker pairing:

1. **Kernel of pullback to a central $\mathbb{Z}$-extension**: for any central extension $1 \to \mathbb{Z} \to E \xrightarrow{p} G \to 1$, the pullback map $p^* : H^2(G, \mathbb{Z}) \to H^2(E, \mathbb{Z})$ has kernel generated by the extension class $[E] \in H^2(G, \mathbb{Z})$ (via `groupCohomology.range_transgression_eq_ker_HInfRes_two_f`).
2. **Scalar multiplication morphism of central $\mathbb{Z}$-extensions**: for any factor set $\sigma : G \times G \to \mathbb{Z}$ and $k \in \mathbb{Z}$, the explicit group homomorphism $E_\sigma \to E_{\sigma^k}$ inducing $(\cdot)^k$ on $\mathbb{Z}$ and $\mathrm{id}_G$ on $G$, identifying $E_{\sigma^k}$ with the pushout along $(\cdot)^k$.
3. **Bar $2$-cycle Kronecker pairing and UCT non-torsion criterion**: the explicit pairing $\langle \sigma, z \rangle = \sum_{(g, h)} z(g, h)\,\sigma(g, h)$ between $2$-cocycles and bar $2$-cycles in $\ker(\partial_2)$, its compatibility with `groupCohomology.trivialKronecker` and `Group.schurMultiplierAddEquivH2`, finiteness of torsion in $\mathrm{Ext}^1_{\mathbb{Z}}(A, \mathbb{Z})$ for finitely generated $\mathbb{Z}$-modules $A$, and the theorem that every non-torsion class in $H^2(G, \mathbb{Z})$ for finitely generated $G$ pairs nontrivially with some bar $2$-cycle $z \in \ker(\partial_2)$.
4. **Concrete `[Nontrivial]` witnesses**: the discrete Heisenberg integer cocycle and explicit bar $2$-cycle on $\mathbb{Z}^2$ pairing to $1$.

**Main declarations**

- `groupCohomology.additiveMultIntLinearEquiv`, `groupCohomology.ofMulDistribMulActionMultIntIsoTrivial`, `groupCohomology.ofMulDistribMulActionMultIntH2Iso`, `TauCeti.FactorSet.toIntCocycles₂`: coefficient bridges between `Multiplicative ℤ` and `ℤ`.
- `groupCohomology.ker_pullback_centralIntExtension_trivial`, `groupCohomology.pullback_eq_zero_iff_of_centralIntExtension`, `groupCohomology.ker_pullback_centralIntExtension`, `TauCeti.FactorSet.isCentral_groupExtension`, `TauCeti.FactorSet.ker_pullback_groupExtension_trivial`, `TauCeti.FactorSet.ker_pullback_groupExtension`: kernel of pullback to a central $\mathbb{Z}$-extension via the five-term sequence.
- `TauCeti.FactorSet.zpowMulDistribMulActionHom`, `TauCeti.FactorSet.zpowExtensionHom`, `TauCeti.FactorSet.pushoutEquivZpow`, `TauCeti.FactorSet.cohomologyClass_zpow_eq_pushout`, `TauCeti.FactorSet.pullback_zpowExtensionHom`: scalar multiplication morphisms and pushout compatibility.
- `groupCohomology.barCocycles₂Pairing`, `groupCohomology.barCycleMap`, `groupCohomology.barCocycles₂Pairing_eq_trivialKronecker`, `groupCohomology.isTorsion_ext_int_of_fg`, `groupCohomology.exists_barCocycles₂Pairing_ne_zero_of_fg_of_not_torsion`, `TauCeti.FactorSet.barPairing`, `TauCeti.FactorSet.barPairing_eq_trivialKronecker`, `TauCeti.FactorSet.exists_barPairing_ne_zero_of_fg_of_not_torsion`: bar $2$-cycle Kronecker pairing and non-torsion pairing theorem for finitely generated groups.
- `groupCohomology.heisenbergIntCocycle`, `groupCohomology.heisenbergBarCycle`, `groupCohomology.heisenbergIntCocycle_barPairing_heisenbergBarCycle`, `groupCohomology.heisenbergIntCocycle_not_torsion`: concrete non-torsion witness on $\mathbb{Z}^2$.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*


### Abelian $H^1$ Classification of Splittings, Complement Conjugacy, and Gaschütz's Theorem

`PaperLib.GroupTheory.GroupCohomology.ComplementConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/ComplementConjugacy.lean) · 62 public theorems · 21 definitions · 1,008 lines

First-cohomological classification of splittings of group extensions with abelian kernel, classification of conjugacy classes of subgroup complements of abelian normal subgroups, and the cohomological Gaschütz and Schur–Zassenhaus complement conjugacy theorems.

**Main declarations**

- `groupCohomology.instCommGroupSubtypeIsMulCocycle₁`, `groupCohomology.mulCoboundary₁Subgroup`, `groupCohomology.quotientMulCoboundary₁AddEquivH1`, `TauCeti.GroupExtension.sectionDiff_div_sectionDiff`, `GroupExtension.Splitting.toMulCocycle₁`, `GroupExtension.Splitting.ofMulCocycle₁`, `GroupExtension.Splitting.toMulCocycle₁_div_toMulCocycle₁`, `GroupExtension.Splitting.mulCocycle₁Equiv`, `GroupExtension.Splitting.torsorMulCocycle₁`, `GroupExtension.conj_splitting_iff_sectionDiff_eq`, `GroupExtension.isConj_iff_isMulCoboundary₁_div`, `GroupExtension.Splitting.conjClassesEquivH1`, `GroupExtension.addActionH1ConjClasses`, `GroupExtension.addTorsorH1ConjClasses`, `SemidirectProduct.conjClassesEquivH1`.
- `Subgroup.IsComplement'.exists_conjAct_smul_eq_iff`, `Subgroup.ComplementConjClasses`, `Subgroup.quotientExtension_isConj_iff_exists_mem_conjAct_smul_eq`, `Subgroup.IsComplement'.conjAct_smul_eq_iff_div_crossedProjection_eq`, `Subgroup.IsComplement'.exists_mem_conjAct_smul_iff_isMulCoboundary₁_div_crossedProjection`, `Subgroup.IsComplement'.complementConjClassesEquivH1`.
- `Subgroup.IsComplement'.exists_mem_conjAct_smul_eq_of_coprime_index`, `Subgroup.exists_isComplement'_and_conj_of_coprime`, `Subgroup.subsingleton_groupCohomology_quotient_of_coprime`, `Subgroup.kleinFour_non_conjugate_complements`, `Subgroup.permFinThree_conjugate_complements`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Aschbacher & Guralnick 1984](https://doi.org/10.1016/0021-8693(84)90183-2), *Some applications of the first cohomology group*


### Derivation–Complement Correspondence for Split Extensions and Semidirect Products

`PaperLib.GroupTheory.GroupCohomology.DerivationComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/DerivationComplement.lean) · 71 public theorems · 15 definitions · 1,017 lines

Establishes the correspondence between homomorphic splittings, subgroup complements of the normal kernel, and multiplicative $1$-cocycles (derivations) for split group extensions and semidirect products:

1. **Splittings and Kernel Complements (`GroupExtension`)**: without kernel commutativity, `GroupExtension.splittingEquivIsComplement'` identifies `S.Splitting` with `{K : Subgroup E // S.inl.range.IsComplement' K}` and induces `GroupExtension.complementConjClassesEquivConjClasses` onto `S.ConjClasses`.
2. **Derivations and Complements (`GroupExtension.Splitting`)**: for abelian-kernel split extensions inducing the `G`-action (`InducesAction S`), `derivationComplement` and `derivationComplementEquiv` classify complements via `{d : G → M // IsMulCocycle₁ d}`, bridge to `crossedProjection`, characterize conjugacy via `IsMulCoboundary₁ (d₂ / d₁)`, and yield `complementConjClassesEquivH1` onto $H^1(G, M)$.
3. **Semidirect Product Specializations (`SemidirectProduct`)**: specializes to `SemidirectProduct.twistedGraph` for arbitrary `φ : G →* MulAut N` and to `SemidirectProduct.derivationComplement` for `M ⋊[MulDistribMulAction.toMulAut G M] G`.
4. **Non-Vacuity and Sharpness**: exhibits `D₄ = ℤ/4ℤ ⋊ ℤ/2ℤ` with coboundary and non-coboundary derivation complements, and shows via `TauCeti.zmodFourExtension` that derivations exist while `inl.range` has no complement.

**Main declarations**

- `GroupExtension.bijective_rightHom_comp_of_isComplement'`, `GroupExtension.rightHomEquivOfIsComplement'`, `GroupExtension.splittingOfIsComplement'`, `GroupExtension.splittingEquivIsComplement'`, `GroupExtension.exists_isComplement'_iff_nonempty_splitting`, `GroupExtension.isConj_iff_exists_mem_conjAct_smul_eq`, `GroupExtension.isConj_iff_exists_conjAct_smul_eq`, `GroupExtension.complementConjClassesEquivConjClasses`.
- `GroupExtension.Splitting.derivationComplement`, `GroupExtension.Splitting.derivationComplementEquiv`, `GroupExtension.Splitting.isComplement'_iff_exists_derivationComplement`, `GroupExtension.Splitting.existsUnique_isMulCocycle₁_derivationComplement_eq`, `GroupExtension.Splitting.coe_crossedProjection_derivationComplement_splitting`, `GroupExtension.Splitting.conjAct_inl_smul_derivationComplement_eq_iff`, `GroupExtension.Splitting.exists_conjAct_inl_smul_derivationComplement_eq_iff`, `GroupExtension.Splitting.exists_conjAct_smul_derivationComplement_eq_iff`, `GroupExtension.Splitting.complementConjClassesEquivH1`, `GroupExtension.Splitting.subsingleton_complementConjClasses_iff`.
- `SemidirectProduct.twistedGraph`, `SemidirectProduct.isComplement'_inl_range_twistedGraph`, `SemidirectProduct.twistedGraphEquivIsComplement'`, `SemidirectProduct.isComplement'_inl_range_iff_exists_twistedGraph`, `SemidirectProduct.existsUnique_twistedGraph_eq`, `SemidirectProduct.conjAct_inl_smul_twistedGraph_eq_iff`, `SemidirectProduct.conjAct_inl_smul_twistedGraph_eq_iff_comm`, `SemidirectProduct.exists_conjAct_smul_twistedGraph_eq_iff`.
- `SemidirectProduct.derivationComplement`, `SemidirectProduct.derivationComplementEquiv`, `SemidirectProduct.isComplement'_inl_range_iff_exists_derivationComplement`, `SemidirectProduct.existsUnique_isMulCocycle₁_derivationComplement_eq`, `SemidirectProduct.conjAct_inl_smul_derivationComplement_eq_iff`, `SemidirectProduct.exists_conjAct_inl_smul_derivationComplement_eq_iff`, `SemidirectProduct.exists_conjAct_smul_derivationComplement_eq_iff`, `SemidirectProduct.complementConjClassesEquivH1`, `SemidirectProduct.subsingleton_complementConjClasses_iff`.
- `SemidirectProduct.exists_nonabelian_derivationComplements`, `GroupExtension.isEmpty_complement_zmodFourExtension`, `GroupExtension.zmodFourExtension_has_derivation_no_complement`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Aschbacher & Guralnick 1984](https://doi.org/10.1016/0021-8693(84)90183-2), *Some applications of the first cohomology group*


### Schur Multiplier Decomposition of Direct Products and Bilinear Inflation

`PaperLib.GroupTheory.GroupCohomology.DirectProductSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/DirectProductSchur.lean) · 75 public theorems · 28 definitions · 1,085 lines

Flags: 1 formalization caveat

Direct-product decomposition of second group cohomology and Schur multipliers with trivial coefficients, bilinear factor sets, and quotient/abelianization inflation:

1. **Bilinear Pairings & Tensor Products**: `MonoidHom.compBilinear`, `groupCohomology.bilinearAbelianizationEquiv`, `groupCohomology.bilinearTensorLinearEquiv`, `groupCohomology.bilinearTensorAddEquiv`, `groupCohomology.descendBilinearPairing`.
2. **Bilinear Factor Sets & Decomposition**: `TauCeti.FactorSet.bilinearFactorSet`, `TauCeti.FactorSet.bilinearPairing`, `TauCeti.FactorSet.isMulCoboundary₂_div_prod_decomp`.
3. **Schur–Künneth Decomposition**: `groupCohomology.h2ProdAddEquiv`, `groupCohomology.h2ProdTensorAddEquiv`, `groupCohomology.schurMultiplierProdAddEquiv`, `groupCohomology.bilinearH2`, `groupCohomology.mem_bilinearH2_iff_res_eq_zero`, and naturality.
4. **Abelianization & Finite-Order Bilinear Inflation**: `groupCohomology.bilinearH2AbelianizationEquiv`, `groupCohomology.exists_bilinear_map_quotient`.
5. **Witness**: `D₃ × D₃` non-trivial bilinear cohomology class inflated from its abelianization.

**Public declarations** (extracted from source; the module docstring lists none)

`compBilinear`, `compBilinear_def`, `compBilinear_apply`, `compBilinear_id_id`, `compBilinear_one`, `compBilinear_mul`, `compBilinear_inv`, `compBilinear_comp`, `bilinearAbelianizationEquiv`, `bilinearAbelianizationEquiv_apply_of_of`, `bilinearAbelianizationEquiv_symm_apply`, `bilinearTensorLinearEquiv`, `bilinearTensorLinearEquiv_apply_tmul`, `bilinearTensorLinearEquiv_symm_apply`, `bilinearTensorAddEquiv`, `bilinearTensorAddEquiv_apply_tmul`, `bilinearTensorAddEquiv_symm_apply`, `descendBilinearPairing`, `descendBilinearPairing_apply`, `compBilinear_descendBilinearPairing`, `descendBilinearPairing_unique`, `bilinearQuotientEquivOfLeCommutator`, `bilinearQuotientEquivOfLeCommutator_apply`, `bilinearQuotientEquivOfLeCommutator_symm_apply`, `bilinearFactorSet`, `bilinearFactorSet_def`, `bilinearFactorSet_apply`, `bilinearFactorSet_one`, `bilinearFactorSet_mul`, `bilinearFactorSet_inv`, `bilinearFactorSet_zpow`, `bilinearFactorSet_comap`, `bilinearFactorSet_comap_inl`, `bilinearFactorSet_comap_inr`, `bilinearFactorSet_map`, `commutatorElement_bilinearFactorSet_canonicalSection`, `bilinearPairing`, `bilinearPairing_def`, `bilinearPairing_apply`, `bilinearPairing_one` …

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Miller 1952](https://doi.org/10.1090/s0002-9939-1952-0049191-5), *The Second Homology Group of a Group; Relations among Commutators*


### The Algebraic Transgression Morphism and Five-Term Exact Sequence in Group Cohomology

`PaperLib.GroupTheory.GroupCohomology.FiveTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/FiveTerm.lean) · 62 public theorems · 16 definitions · 990 lines

Algebraic transgression and exactness, injectivity/surjectivity criteria, and counting identities for the inflation–restriction–transgression five-term exact sequence in `groupCohomology`: `0 ⟶ H¹(G ⧸ N, A^N) ⟶ H¹(G, A) ⟶ H¹(N, A)^{G ⧸ N} ⟶ H²(G ⧸ N, A^N) ⟶ H²(G, A)`.

**Main declarations**

- `groupCohomology.IsTransgressionLift`, `groupCohomology.IsTransgressionLift.descendCocycle`, `groupCohomology.IsTransgressionLift.coe_mapCocycles₂_descendCocycle`, `groupCohomology.exists_isTransgressionLift`.
- `groupCohomology.transgression`, `groupCohomology.transgression_eq_H2π`, `groupCohomology.transgression_unique`, `groupCohomology.transgression_naturality`.
- `groupCohomology.fiveTermH1ShortComplex`, `groupCohomology.fiveTermConjInvariantsShortComplex`, `groupCohomology.fiveTermH2QuotientShortComplex`.
- `groupCohomology.mono_HInfRes_two_iff_transgression_eq_zero`, `groupCohomology.mono_HInfRes_two_of_subsingleton_conjInvariants`, `groupCohomology.epi_transgression_iff`, `groupCohomology.transgressionIsoOfIsZero`, `groupCohomology.natCard_H1_mul_natCard_H2_quotient`, `groupCohomology.finrank_H1_add_finrank_H2_quotient`, `groupCohomology.CyclicFour`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Hochschild & Serre 1953](https://doi.org/10.1090/s0002-9947-1953-0052438-8), *Cohomology of Group Extensions*


### Harrison Cohomology of Additive Commutative Groups

`PaperLib.GroupTheory.GroupCohomology.Harrison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/Harrison.lean) · 59 public theorems · 19 definitions · 1,228 lines

First and second Harrison cohomology $\mathrm{Harr}^1(H, I)$ and $\mathrm{Harr}^2(H, I)$ of an additive commutative monoid/group $H$ with coefficients in an additive commutative group $I$: normalized Harrison $3$-cochains, the $2$-coboundary differential $\partial_{\mathrm{v}}^{03}$, additivity on binary and finite direct products, explicit cyclic generators and coboundary relations on $\mathbb{Z}/d\mathbb{Z}$, the explicit isomorphism $\mathrm{Harr}^2(\mathbb{Z}/d\mathbb{Z}, I) \simeq I / dI$, and the standard symmetric cocycle normal form on finite products $\prod_{i=1}^n \mathbb{Z}/d_i\mathbb{Z}$.

**Main declarations**

- `AddGroup.harrisonThreeCochains`, `AddGroup.harrisonCoboundary₂`, `AddGroup.harrisonCoboundary₂_comp_trivialCoboundary₁ToSymm`.
- `AddGroup.Harr1`, `AddGroup.harr1EquivAddMonoidHom`, `AddGroup.harr1ProdEquiv`.
- `AddGroup.harrisonTwoCocycles`, `AddGroup.harrisonTwoCoboundaries`, `AddGroup.Harr2`, `AddGroup.Harr2.mk`, `AddGroup.Harr2.mk_eq_zero_iff`, `AddGroup.Harr2.mk_eq_mk_iff`.
- `AddGroup.harrisonTwoCocyclesComap`, `AddGroup.harr2Comap`, `AddGroup.harr2ProdEquiv`, `AddGroup.harr2PiEquiv`.
- `AddGroup.mem_harrisonTwoCocycles_zmod_iff`, `AddGroup.harrisonTwoCocycles_zmod_ext`, `AddGroup.betaGen`, `AddGroup.betaGen_apply_one`, `AddGroup.harrisonTwoCocycles_zmod_eq_sum_betaGen`, `AddGroup.chiGen`, `AddGroup.trivialCoboundary₁ToSymm_chiGen_one`, `AddGroup.trivialCoboundary₁ToSymm_chiGen_of_one_lt`, `AddGroup.alphaCyclic`, `AddGroup.alphaCyclic_eq_betaGen`, `AddGroup.harr2ZModEquiv`.
- `AddGroup.stdSymmCocycle`, `AddGroup.stdSymmCocycle_apply_single_of_lt`, `AddGroup.stdSymmCocycle_apply_single_pred`, `AddGroup.stdSymmCocycle_apply_disjoint`, `AddGroup.harr2PiZModEquiv`, `AddGroup.surjective_harr2_mk_stdSymmCocycle`, `AddGroup.exists_stdSymmCocycle_add_coboundary`.
- `AddGroup.nontrivial_harr2_zmod_two_two`, `AddGroup.subsingleton_harr2_zmod_two_three`, `AddGroup.exists_pointedSymmTwoCochain_not_mem_harrisonTwoCocycles`, `AddGroup.exists_not_mem_harrisonThreeCochains`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Harrison 1962](https://doi.org/10.1090/s0002-9947-1962-0142607-6), *Commutative Algebras and Cohomology*


### Conjugation Functoriality and Triviality of Inner Automorphisms in Group Cohomology

`PaperLib.GroupTheory.GroupCohomology.InnerConjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/InnerConjugation.lean) · 80 public theorems · 30 definitions · 1,074 lines

Conjugation functoriality, triviality of inner automorphisms in every degree, and quotient-group conjugation actions on normal-subgroup cohomology for `groupCohomology` (`Rep k G` over any commutative ring `k` and group `G`):

1. **Inner conjugation and explicit prism homotopy**: `innerConjResHom` and `conjResHom` form inner-conjugated compatible pairs. On `Rep.standardComplex`, `standardComplexRightMul` preserves augmentation and is `k[G]`-chain-homotopic to `𝟙` via `standardComplexPrism` (`standardComplexPrismHomotopy`), giving `innerConjStandardCochainHomotopyId`, `map_innerConj_eq_id`, `map_eq_of_conj`, and low-degree coboundary formulas.
2. **Normal-subgroup conjugation and quotient descent**: for normal `N : Subgroup G`, `conjActMap` and `conjActLinearEquiv` act trivially on `N` and descend to `quotientCohomologyRep` with fixed submodule `conjInvariants` and restricted restriction `resToConjInvariants`.
3. **Concrete `C₃ ⋊ C₂` witness**: `DihedralThree` proves `H¹(C₃, ZMod 3) ≃ₗ[ℤ] ZMod 3`, `γ_{s, 1}(z₀) = -z₀ ≠ z₀`, `conjInvariants = ⊥`, and `γ_{r, 1}(z₀) = z₀`.

**Main declarations**

- `groupCohomology.innerConjResHom`, `groupCohomology.conjResHom`, `groupCohomology.rightMulActionHom`, `groupCohomology.standardComplexRightMul`, `groupCohomology.standardPrismTuple`, `groupCohomology.standardComplexPrism`, `groupCohomology.standardComplexPrismHomotopy`, `groupCohomology.innerConjStandardCochainHomotopyId`.
- `groupCohomology.map_innerConj_eq_id`, `groupCohomology.map_eq_of_conj`, `groupCohomology.coe_mapCocycles₁_innerConj_sub`, `groupCohomology.coe_mapCocycles₂_innerConj_sub`.
- `groupCohomology.normalConjHom`, `groupCohomology.normalConjResHom`, `groupCohomology.conjActMap`, `groupCohomology.conjActLinearEquiv`, `groupCohomology.quotientCohomologyRep`, `groupCohomology.conjInvariants`, `groupCohomology.resToConjInvariants`, `groupCohomology.DihedralThree`, `groupCohomology.DihedralThree.dihedralThreeH1LinearEquiv`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hochschild & Serre 1953](https://doi.org/10.1090/s0002-9947-1953-0052438-8), *Cohomology of Group Extensions*


### Stem-Central Transgression and Inflation Exactness

`PaperLib.GroupTheory.GroupCohomology.StemCentralTransgression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/StemCentralTransgression.lean) · 8 public theorems · 13 definitions · 658 lines

Central transgression for central subgroups `N ≤ center G` and surjective central/stem extensions `p : E →* Q`:

1. **Quotient Section Factor Sets**: `groupCohomology.quotientSectionFactorSet` for `N ≤ center G`.
2. **Central Transgression & Section Formula**: `groupCohomology.centralTransgression`, `groupCohomology.centralTransgression_apply_section`, exactness `groupCohomology.range_centralTransgression_eq_ker_inf`, and stem injectivity `groupCohomology.centralTransgression_injective_of_le_commutator`.
3. **Extension Transgression**: `groupCohomology.extensionTransgression`, exactness `groupCohomology.range_extensionTransgression_eq_ker_map`, and stem injectivity `groupCohomology.extensionTransgression_injective_of_isStemExtension`.
4. **Witnesses**: `D₈ / Z(D₈)` nontrivial stem transgression and `C₂ × C₂` non-stem sharpness.

**Public declarations** (extracted from source; the module docstring lists none)

`centralSubgroupCommGroup`, `quotientSectionFactorSet`, `coe_quotientSectionFactorSet_apply`, `centralTransgression`, `centralTransgression_apply_section`, `range_centralTransgression_eq_ker_inf`, `centralTransgression_injective_of_le_commutator`, `extensionTransgression`, `range_extensionTransgression_eq_ker_map`, `extensionTransgression_injective_of_isStemExtension`, `dihedralFour_stem_transgression_witness`, `abelian_non_stem_transgression_zero_witness`

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Stallings 1965](https://doi.org/10.1016/0021-8693(65)90017-7), *Homology and central series of groups*


### Weight-Graded Spectral Sequences and Cohomology Surjectivity

`PaperLib.GroupTheory.GroupCohomology.WeightedSpectralSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupCohomology/WeightedSpectralSequence.lean) · 50 public theorems · 26 definitions · 1,466 lines

General theory of weight-graded homological complexes and spectral sequences in `ModuleCat R`, pure-weight and weight-interval degeneration criteria (both integral `ℤ`-weighted and modular `ZMod (p - 1)`-weighted), weighted spectral sequence comparison and surjectivity on later pages and compatibly filtered cohomology abutments, characteristic-`p` `(ZMod p)ˣ`-eigenspace decompositions, and `[Nontrivial]` positive and sharpness witnesses.

**Main declarations**

- `CategoryTheory.HasWeightsIn`, `CategoryTheory.IsPureWeight`, `CategoryTheory.linearMap_eq_zero_of_disjoint_weights`.
- `CategoryTheory.HomologicalComplex.IsWeightGraded`, `cyclesWeight`, `homologyWeight`, `isInternal_cyclesWeight`, `isInternal_homologyWeight`, `homologyWeightEquiv`.
- `CategoryTheory.SpectralSequence.IsWeightGraded`, `IsWeightPreserving`, `hasWeightsIn_page_of_le`, `isPureWeight_page_of_le`.
- `CategoryTheory.CohomologicalSpectralSequence.isCollapsedFrom_three_of_intWeight`, `isCollapsedFrom_three_of_zmodWeight`.
- `CategoryTheory.CohomologicalSpectralSequence.weightIntervalMod`, `lt_and_sub_lt_of_weightInterval`, `notMem_weightIntervalMod_of_le`, `d_eq_zero_on_topWeight`, `bijective_on_topWeight_of_le`, `epi_hom_f_of_weightComparison`, `epi_stabilized_of_weightComparison`, `ModuleCat.epi_of_graded_epi`, `epi_abutment_of_weightComparison`.
- `CategoryTheory.ModuleCat.unitWeightSubmodule`, `isInternal_unitWeightSubmodule`.
- `CategoryTheory.CohomologicalSpectralSequence.twoTermSpike`, `intWeightedWitness`, `modTwoSharpnessWitness`, `modThreeSharpnessWitness`, `weightComparisonWitness`.

**Sources**: [McCleary 2000](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


