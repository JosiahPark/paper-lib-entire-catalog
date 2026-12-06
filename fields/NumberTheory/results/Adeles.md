# Adeles

Area `PaperLib.NumberTheory.Adeles` of DeepMind's PaperLib: 6 modules, 234 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveFundamentalDomain` | 60 | Fundamental domain of the additive translation action on the adele ring |
| `AdelicTheta/CharacterThetaEstimates` | 28 | Character-Homogeneous Adelic Theta Estimates, Radial Schwartz Profiles, and Hardy–Sobolev Images |
| `AdelicTheta/LocalSchwartzBruhat` | 33 | Local Schwartz--Bruhat Functions on Nonarchimedean Local Fields and Restricted Products |
| `IdelicZeta/VerticalStrips` | 62 | Vertical Strips, Contragredient Involution, and Number-Field Specialization |
| `ProfinitePresentation` | 25 | Profinite Completion Presentation of the Adele Class Group |
| `RestrictedProduct` | 26 | The adele ring of a number field and restricted products of LCA groups |

### Fundamental domain of the additive translation action on the adele ring

`PaperLib.NumberTheory.Adeles.AdditiveFundamentalDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adeles/AdditiveFundamentalDomain.lean) · 60 public theorems · 4 definitions · 880 lines

Let $K$ be a number field with ring of integers $\mathcal{O}_K$ and adele ring $\mathbb{A}_K = K_\infty \times \mathbb{A}_K^f$. Since the diagonal image of $K$ is discrete and cocompact in $\mathbb{A}_K$, the quotient $\mathbb{A}_K / K$ is a compact Hausdorff abelian group.

**Main declarations**

- `NumberField.AdeleRing.fundamentalDomainOfBasis`, `NumberField.AdeleRing.fundamentalDomain`: the adelic fundamental domain $D_K(b) = D_{K,\infty}(b) \times \widehat{\mathcal{O}}_K$ and its canonical specialization.
- `NumberField.AdeleRing.closure_fundamentalDomainOfBasis`, `NumberField.AdeleRing.isCompact_closure_fundamentalDomainOfBasis`, `NumberField.AdeleRing.interior_fundamentalDomainOfBasis`, `NumberField.AdeleRing.nonempty_interior_fundamentalDomainOfBasis`, `NumberField.AdeleRing.measurableSet_fundamentalDomainOfBasis`: closure, relative compactness, interior, and measurability of $D_K(b)$.
- `NumberField.AdeleRing.existsUnique_sub_algebraMap_mem_fundamentalDomainOfBasis`, `NumberField.AdeleRing.existsUnique_decomp_fundamentalDomainOfBasis`, `NumberField.AdeleRing.principalSubgroup_add_fundamentalDomainOfBasis`, `NumberField.AdeleRing.iUnion_translate_fundamentalDomainOfBasis`, `NumberField.AdeleRing.disjoint_translate_fundamentalDomainOfBasis_of_ne_zero`, `NumberField.AdeleRing.translate_inter_fundamentalDomainOfBasis_eq_empty`, `NumberField.AdeleRing.pairwise_disjoint_translate_fundamentalDomainOfBasis`, `NumberField.AdeleRing.quotientEquivFundamentalDomainOfBasis`, `NumberField.AdeleRing.surjOn_quotientMk_closure_fundamentalDomainOfBasis`: exact tiling $\mathbb{A}_K = K + D_K(b)$, disjointness for $\xi \neq 0$, and quotient identifications.
- `NumberField.AdeleRing.finite_translate_closure_fundamentalDomainOfBasis_inter_nonempty`, `NumberField.AdeleRing.finite_vadd_closure_fundamentalDomainOfBasis_inter_nonempty`, `NumberField.AdeleRing.exists_countable_precompact_disjoint_cover_of_basis`: local finiteness of $\overline{D_K(b)}$-translates against compact sets and countable disjoint pre-compact covers.
- `NumberField.AdeleRing.isAddFundamentalDomain_fundamentalDomainOfBasis`, `NumberField.AdeleRing.measure_fundamentalDomainOfBasis_pos`, `NumberField.AdeleRing.measure_fundamentalDomainOfBasis_lt_top`, `NumberField.AdeleRing.measure_frontier_fundamentalDomainOfBasis`, `NumberField.AdeleRing.fundamentalDomainOfBasis_ae_eq_closure`, `NumberField.AdeleRing.isAddFundamentalDomain_closure_fundamentalDomainOfBasis`, `NumberField.AdeleRing.measure_fundamentalDomainOfBasis_eq`: Haar-measure and `IsAddFundamentalDomain` API.
- `NumberField.AdeleRing.ratIntegralBasis`, `NumberField.AdeleRing.fundamentalDomainOfBasis_ratIntegralBasis`, `NumberField.AdeleRing.ratFundamentalDomain_eq_prod`, `NumberField.AdeleRing.principalSubgroup_add_ratFundamentalDomain`, `NumberField.AdeleRing.iUnion_translate_ratFundamentalDomain`, `NumberField.AdeleRing.pairwise_disjoint_translate_ratFundamentalDomain`, `NumberField.AdeleRing.isCompact_closure_ratFundamentalDomain`, `NumberField.AdeleRing.finite_translate_closure_ratFundamentalDomain_inter_nonempty`, `NumberField.AdeleRing.exists_countable_precompact_disjoint_cover_rat`, `NumberField.AdeleRing.isAddFundamentalDomain_ratFundamentalDomain`: explicit specialization to $K = \mathbb{Q}$ and bridge to `TauCeti.GlobalNumberFields.ratFundamentalDomain`.

**Literature-linked results**

- *theorem, close match* — Relative compactness, interior and closure formulas, disjoint K-translate tiling of the adele ring, and local finiteness of compact intersections. (60 declarations; Weil 1967; Lang 1994; Tate 1967)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*


### Character-Homogeneous Adelic Theta Estimates, Radial Schwartz Profiles, and Hardy–Sobolev Images

`PaperLib.NumberTheory.Adeles.AdelicTheta.CharacterThetaEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adeles/AdelicTheta/CharacterThetaEstimates.lean) · 28 public theorems · 2 definitions · 1,035 lines

For a number field `K`, a Haar measure `μ₁` on `C_K¹ = IdeleClassGroup.normOne K`, a continuous unitary character `ω : NormOneChar K`, and `f : AdelicSchwartz K`, this module establishes the analytic estimates, radial Schwartz regularity, Hardy–Sobolev membership, and non-vacuity of the character-homogeneous global adelic theta function `adelicThetaChar μ₁ ω f` on `C_K = IdeleClassGroup (𝓞 K) K` under standard Lean axioms:

1. **Continuity, rapid decay, and asymptotics**: `continuous_adelicThetaChar`, `exists_uniform_norm_adelicThetaChar_le_of_one_le`, `exists_uniform_norm_adelicThetaChar_sub_asymptotic_le_of_le_one`, and uniform exponential decay `exists_uniform_norm_adelicThetaChar_le_exp_neg` when `ω ≠ 1` or `f ∈ AdelicSchwartz.vanishingSubmodule K`.
2. **One-parameter differentiation and uniform derivative estimates**: `hasDerivAt_adelicThetaChar_oneParamSubgroup`, `iteratedDeriv_adelicThetaChar_oneParamSubgroup`, `contDiff_adelicThetaChar_oneParamSubgroup`, uniform derivative bounds (`exists_uniform_norm_adelicThetaChar_oneParamDeriv_pow_le_of_one_le`, `exists_uniform_norm_adelicThetaChar_oneParamDeriv_pow_sub_asymptotic_le_of_le_one`, `exists_uniform_norm_adelicThetaChar_oneParamDeriv_pow_le_exp_neg`, `exists_uniform_norm_adelicThetaChar_oneParamDeriv_pow_le_exp_neg_of_one_le`), and threshold packaging `exists_uniform_adelicThetaChar_estimates_threshold`.
3. **Modulated splitting, radial Schwartz profile, and Hardy–Sobolev membership**: `adelicThetaCharRadial`, `adelicThetaChar_normOne_mul_radial`, `adelicThetaChar_eq_inv_mul_adelicThetaCharRadial`, `adelicThetaCharRadialSchwartz`, `memLp_hardySobolev_adelicTheta`, `memLp_hardySobolev_adelicThetaChar`, and `memLp_hardySobolevSmooth_adelicThetaChar`.
4. **Non-vacuity witnesses**: explicit nonzero functions `adelicThetaChar μ₁ 1 (adelicGaussian K)` and `adelicThetaChar μ₁ 1 (adelicVanishingGaussian K)`, together with nonzero Hardy–Sobolev classes `exists_nonzero_memLp_hardySobolev_adelicThetaChar` over every number field `K`.

**Main declarations**

- `NumberField.AdelicTheta.Global.continuous_adelicThetaChar`, `NumberField.AdelicTheta.Global.exists_uniform_norm_adelicThetaChar_le_of_one_le`, `NumberField.AdelicTheta.Global.exists_uniform_norm_adelicThetaChar_sub_asymptotic_le_of_le_one`, `NumberField.AdelicTheta.Global.exists_uniform_norm_adelicThetaChar_le_exp_neg`: continuity, uniform rapid decay, asymptotics near `0`, and uniform exponential decay.
- `NumberField.AdelicTheta.Global.hasDerivAt_adelicThetaChar_oneParamSubgroup`, `NumberField.AdelicTheta.Global.iteratedDeriv_adelicThetaChar_oneParamSubgroup`, `NumberField.AdelicTheta.Global.contDiff_adelicThetaChar_oneParamSubgroup`, `NumberField.AdelicTheta.Global.exists_uniform_adelicThetaChar_estimates_threshold`: one-parameter differentiation, `C^∞` smoothness, and uniform threshold estimates.
- `NumberField.AdelicTheta.Global.adelicThetaCharRadial`, `NumberField.AdelicTheta.Global.adelicThetaCharRadialSchwartz`, `NumberField.AdelicTheta.Global.normOneCharExtendToUnitary_mul_adelicThetaChar`, `NumberField.AdelicTheta.Global.memLp_hardySobolev_adelicTheta`, `NumberField.AdelicTheta.Global.memLp_hardySobolev_adelicThetaChar`, `NumberField.AdelicTheta.Global.memLp_hardySobolevSmooth_adelicThetaChar`: radial Schwartz profile and Hardy–Sobolev membership.
- `NumberField.AdelicTheta.Global.adelicThetaChar_one_adelicGaussian_ne_zero`, `NumberField.AdelicTheta.Global.adelicThetaChar_one_adelicVanishingGaussian_ne_zero`, `NumberField.AdelicTheta.Global.exists_nonzero_memLp_hardySobolev_adelicThetaChar`: non-vacuity witnesses over every number field `K`.

**Literature-linked results**

- *theorem, close match* — Continuity, asymptotic expansion near zero, exponential rapid decay at infinity, iterated one-parameter derivatives, and radial Schwartz / Hardy-Sobolev regularity of character-twisted adelic theta series. (28 declarations; Tate 1967; Weil 1967; Weil 1964)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511973628), *Automorphic Representations and L-Functions for the General Linear Group*; [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Local Schwartz--Bruhat Functions on Nonarchimedean Local Fields and Restricted Products

`PaperLib.NumberTheory.Adeles.AdelicTheta.LocalSchwartzBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adeles/AdelicTheta/LocalSchwartzBruhat.lean) · 33 public theorems · 1 definitions · 929 lines

This module assembles the locally convex topological vector space theory and smooth compact-group representation theory of local Schwartz--Bruhat spaces on nonarchimedean local fields $F_v$ and away-from-$S$ restricted adelic products $\mathbb{A}_{F, f}^S = \prod'_{v \notin S} (F_v, \mathcal{O}_{F_v})$ under standard Lean axioms:

1. **Step-space Euclidean topology and Bruhat equivalence**:
- Identification of `TauCeti.finestLocallyConvexTopology` on each compact-open step space `localSchwartzStep K₁ K₂` with the Euclidean product topology on $K_2 / (K_1 \cap K_2) \to \mathbb{C}$ (`localSchwartzStep_finest_eq_induced_quotientFun`).
- Equivalence of Bruhat test functions $\mathcal{D}(G)$ with `TauCeti.localSchwartz G` on locally profinite additive groups, nonarchimedean local fields $K$, local unit groups $K^\times$, and restricted products `adelesAway F S` (`isBruhatSmooth_multiplicative_iff_mem_localSchwartz`, `isBruhatSmooth_multiplicative_localField_iff`, `isBruhatSmooth_localField_units_iff`, `isBruhatSmooth_multiplicative_adelesAway_iff`), together with strict containment $\mathcal{D}(K^\times) = C_c^\infty(K^\times) < \mathcal{S}(K^\times)$ (`exists_unitsSchwartz_not_isBruhatSmooth`).
2. **Nonarchimedean local fields $S(K)$**:
- Countable ascending exhaustion `localFieldSchwartzStep K n` of `TauCeti.localSchwartz K` by finite-dimensional step submodules (`localFieldSchwartzStep_mono`, `finiteDimensional_localFieldSchwartzStep`, `iSup_localFieldSchwartzStep_eq_top`).
- Equality of both the countable and full compact-open locally convex inductive-limit topologies with `TauCeti.finestLocallyConvexTopology` (`finalLocallyConvexTopology_localFieldSchwartzStep_eq_finest`, `finalLocallyConvexTopology_localField_allSteps_eq_finest`).
- Hausdorff, locally convex, polynormable, bornological, barrelled, and completeness properties of `TauCeti.localSchwartz K` and every quotient `TauCeti.localSchwartz K ⧸ M` (`localSchwartz_finest_properties`, `localSchwartz_quotient_finest_properties`, `localSchwartz_localField_finest_properties`), plus single-step localization of bounded sets and convergent sequences (`localSchwartz_localField_isVonNBounded_imp_exists_step`, `localSchwartz_localField_tendsto_imp_exists_step`).
- Joint, uniform, and sequential uniform continuity of `unitMulRep K` on `TauCeti.localSchwartz K` and on every invariant quotient `TauCeti.localSchwartz K ⧸ M` (`unitMulRep_finest_isUniformlyContinuous`, `unitMulRep_finest_isSeqUniformlyContinuous`, `unitMulRep_finest_continuous_uncurry`, `localSchwartz_localField_quotient_unitAction_properties`).
3. **Restricted products away from $S$ over a number field $F$**:
- Countable finite-dimensional inductive limit inducing `TauCeti.finestLocallyConvexTopology` (`finalLocallyConvexTopology_adelesAway_countable_eq_finest`).
- Hausdorff, locally convex, polynormable, bornological, barrelled, and completeness properties of `TauCeti.localSchwartz (adelesAway F S)` and every quotient (`localSchwartz_adelesAway_finest_properties`, `localSchwartz_adelesAway_quotient_finest_properties`), plus single-box localization of bounded sets and convergent sequences (`localSchwartz_adelesAway_isVonNBounded_imp_exists_box`, `localSchwartz_adelesAway_tendsto_imp_exists_box`).
- Joint, uniform, and sequential uniform continuity of `profiniteUnitsAwayRep F S` on `TauCeti.localSchwartz (adelesAway F S)` and on every invariant quotient (`profiniteUnitsAwayRep_finest_isUniformlyContinuous`, `profiniteUnitsAwayRep_finest_isSeqUniformlyContinuous`, `profiniteUnitsAwayRep_finest_continuous_uncurry`, `localSchwartz_adelesAway_quotient_profiniteUnitAction_properties`).
4. **Concrete intended-domain witnesses**: nontrivial witnesses on $\mathbb{Q}_2$ (`localSchwartz_padic_two_unitAction_witness`) and on `adelesAway ℚ ∅` (`localSchwartz_adelesAway_rat_witness`), verifying nontriviality of both the Schwartz--Bruhat spaces and the unit-group actions together with the full locally convex and sequential-uniform-continuity properties.

**Main declarations**

- `AdelicTheta.localSchwartzStep_finest_eq_induced_quotientFun`, `AdelicTheta.localSchwartz_finest_properties`, `AdelicTheta.localSchwartz_quotient_finest_properties`
- `AdelicTheta.isBruhatSmooth_multiplicative_iff_mem_localSchwartz`, `AdelicTheta.isBruhatSmooth_multiplicative_localField_iff`, `AdelicTheta.isBruhatSmooth_localField_units_iff`, `AdelicTheta.exists_unitsSchwartz_not_isBruhatSmooth`
- `AdelicTheta.localFieldSchwartzStep`, `AdelicTheta.localFieldSchwartzStep_mono`, `AdelicTheta.finiteDimensional_localFieldSchwartzStep`, `AdelicTheta.iSup_localFieldSchwartzStep_eq_top`, `AdelicTheta.finalLocallyConvexTopology_localFieldSchwartzStep_eq_finest`, `AdelicTheta.finalLocallyConvexTopology_localField_allSteps_eq_finest`, `AdelicTheta.localSchwartz_localField_finest_properties`, `AdelicTheta.localSchwartz_localField_isVonNBounded_imp_exists_step`, `AdelicTheta.localSchwartz_localField_tendsto_imp_exists_step`, `AdelicTheta.unitMulRep_finest_isUniformlyContinuous`, `AdelicTheta.unitMulRep_finest_isSeqUniformlyContinuous`, `AdelicTheta.unitMulRep_finest_continuous_uncurry`, `AdelicTheta.localSchwartz_localField_quotient_unitAction_properties`
- `AdelicTheta.isBruhatSmooth_multiplicative_adelesAway_iff`, `AdelicTheta.finalLocallyConvexTopology_adelesAway_countable_eq_finest`, `AdelicTheta.localSchwartz_adelesAway_finest_properties`, `AdelicTheta.localSchwartz_adelesAway_quotient_finest_properties`, `AdelicTheta.localSchwartz_adelesAway_isVonNBounded_imp_exists_box`, `AdelicTheta.localSchwartz_adelesAway_tendsto_imp_exists_box`, `AdelicTheta.profiniteUnitsAwayRep_finest_isUniformlyContinuous`, `AdelicTheta.profiniteUnitsAwayRep_finest_isSeqUniformlyContinuous`, `AdelicTheta.profiniteUnitsAwayRep_finest_continuous_uncurry`, `AdelicTheta.localSchwartz_adelesAway_quotient_profiniteUnitAction_properties`
- `AdelicTheta.localSchwartz_padic_two_unitAction_witness`, `AdelicTheta.localSchwartz_adelesAway_rat_witness`

**Literature-linked results**

- *theorem, close match* — Locally convex inductive-limit topology on compact-open step spaces, equivalence of Bruhat test functions with local Schwartz spaces on locally profinite groups and restricted products, and strict inclusion on local unit groups. (33 declarations; Bruhat 1961; Weil 1964; Tate 1967)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*


### Vertical Strips, Contragredient Involution, and Number-Field Specialization

`PaperLib.NumberTheory.Adeles.IdelicZeta.VerticalStrips` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adeles/IdelicZeta/VerticalStrips.lean) · 62 public theorems · 9 definitions · 868 lines

This module completes the foundational toolkit for the Riemann surface `IdelicZeta.QuasiCharacter G` of continuous quasi-characters on a modulated topological group `(G, m)`. All declarations in this module are proved under standard Lean axioms:

- **Abscissas of unitary twists**: `IdelicZeta.abscissa_toQuasiCharacter_mul_normChar`.
- **Relative vertical strips**: `IdelicZeta.strip`, `IdelicZeta.rightHalfPlane`, `IdelicZeta.componentStrip`, together with openness, closedness, nonemptiness, convexity-induced path-connectedness, and compactness of bounded vertical strips in the discretely modulated case.
- **Contragredient involution**: `IdelicZeta.contragredient` (`c ↦ |·|_G c⁻¹`), realized as an involutive homeomorphism and `C^ω` biholomorphic automorphism exchanging `strip hm I` with `strip hm ((fun x ↦ 1 - x) '' I)` and `component hm ω` with `component hm ω⁻¹`.
- **Number-field specialization**: identification of `TauCeti.GlobalNumberFields.ideleClassNorm` as an `ℝ>0`-modulated homomorphism on `IdeleClassGroup (𝓞 K) K` with kernel `normOne K`, linking `normChar`, `abscissa`, and `unitaryPart` to `HeckeCharacter.normPow`, `HeckeCharacter.shift`, and `HeckeCharacter.unitaryPart`, equipping `HeckeCharacter K` with a `C^ω` Riemann surface structure, and providing pre-specialized surjectivity, unitary-lift, and connected-component corollaries on `IdeleClassGroup (𝓞 K) K`.
- **Concrete non-vacuity witnesses**: `ℝ≥0ˣ` (`IsRealModulated`), `Subgroup.zpowers (2 : ℝ≥0ˣ)` (`IsDiscreteModulated`), `IdeleClassGroup (𝓞 ℚ) ℚ` (`IsRealModulated`), and `ℝ≥0ˣ × (ℝ → Circle)` (`IsRealModulated` with uncountably many connected components).

**Main declarations**

- `IdelicZeta.abscissa_toQuasiCharacter_mul_normChar`
- `IdelicZeta.strip`, `IdelicZeta.rightHalfPlane`, `IdelicZeta.componentStrip`, `IdelicZeta.isPathConnected_componentStrip`, `IdelicZeta.isConnected_componentStrip`, `IdelicZeta.isCompact_componentStrip_of_isDiscreteModulated`
- `IdelicZeta.contragredient`, `IdelicZeta.contragredientHomeomorph`, `IdelicZeta.contragredientDiffeomorph`, `IdelicZeta.abscissa_contragredient`, `IdelicZeta.image_contragredient_strip`, `IdelicZeta.image_contragredient_component`, `IdelicZeta.image_contragredient_componentStrip`
- `IdelicZeta.ideleClassNormHom`, `IdelicZeta.isModuleHom_ideleClassNorm`, `IdelicZeta.isRealModulated_ideleClassNorm`, `IdelicZeta.abscissa_ideleClassNorm_eq_shift`, `IdelicZeta.isManifold_heckeCharacter`, `IdelicZeta.restrictToKernelDual_ideleClassNorm_surjective`, `IdelicZeta.exists_unitary_heckeCharacter_restrictToKernelDual_eq`, `IdelicZeta.connectedComponentsHeckeCharacterEquiv`
- `IdelicZeta.isRealModulated_id_nnrealUnits`, `IdelicZeta.isDiscreteModulated_zpowers_two`, `IdelicZeta.isRealModulated_ideleClassNorm_rat`, `IdelicZeta.uncountable_connectedComponents_prod_realFunCircle`

**Literature-linked results**

- *theorem, close match* — Topological and real/complex-analytic properties of quasi-character vertical strips, biholomorphic contragredient symmetry s &lt;-> 1 - s, and specialization to number-field Hecke characters. (62 declarations; Weil 1967; Tate 1967; Gelbart & Shahidi 2000)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*; [Gelbart & Shahidi 2000](https://doi.org/10.1090/s0894-0347-00-00351-9), *Boundedness of automorphic L-functions in vertical strips*


### Profinite Completion Presentation of the Adele Class Group

`PaperLib.NumberTheory.Adeles.ProfinitePresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adeles/ProfinitePresentation.lean) · 25 public theorems · 10 definitions · 430 lines

This module constructs the canonical presentation of the additive adele class group `𝔸[F] / F` of a number field `F` via the ideal completion `𝒪̂_F := RingOfIntegers.profiniteCompletion F` of its ring of integers `𝓞 F`, together with the functoriality of this presentation along extensions and homomorphisms of number fields.

**Main declarations**

- `NumberField.AdeleRing.ArchimedeanProfiniteProduct`: the locally compact Hausdorff abelian group `F∞ × 𝒪̂_F`.
- `NumberField.AdeleRing.archimedeanProfiniteEquivIntegral`: the canonical topological group isomorphism `F∞ × 𝒪̂_F ≃ₜ+ F∞ × ∏_{v ∤ ∞} 𝒪_v`.
- `NumberField.AdeleRing.archimedeanProfiniteToAdele`: the canonical open embedding `F∞ × 𝒪̂_F →+ 𝔸[F]`.
- `NumberField.AdeleRing.profiniteIntegerDiagonalSubgroup`: the diagonal image of `𝓞 F` inside `F∞ × 𝒪̂_F`.
- `NumberField.AdeleRing.archimedeanProfiniteQuotientEquiv`: the canonical topological group isomorphism `(F∞ × 𝒪̂_F) / 𝓞 F ≃ₜ+ 𝔸[F] / F`.
- `NumberField.AdeleRing.archimedeanProfiniteExtension` and `NumberField.AdeleRing.archimedeanProfiniteQuotientExtension`: functoriality along a field extension `F' / F`, with naturality `NumberField.AdeleRing.quotientExtension_archimedeanProfiniteQuotientEquiv`.
- `NumberField.AdeleRing.archimedeanProfiniteQuotientMap`: functoriality along an arbitrary field homomorphism `f : F →+* F'`, with naturality `NumberField.AdeleRing.quotientMap_archimedeanProfiniteQuotientEquiv`.

**Literature-linked results**

- *theorem, close match* — Inductive-limit presentation of finite adeles over compact open product subgroups, isomorphism of the profinite integer completion with integral finite adeles, and topological properties of the adele class group. (26 declarations; Weil 1967; Ramakrishnan & Valenza 1999; Bourbaki 1995)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Ribes & Zalesskii 2000](https://doi.org/10.1007/978-3-662-04097-3), *Profinite Groups*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Bourbaki 1995](https://doi.org/10.1007/978-3-642-61701-0), *General Topology*


### The adele ring of a number field and restricted products of LCA groups

`PaperLib.NumberTheory.Adeles.RestrictedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Adeles/RestrictedProduct.lean) · 26 public theorems · 12 definitions · 1,041 lines

This module develops the topological-group theory of restricted products of locally compact Hausdorff abelian groups and connects it directly to the adele ring `𝔸[F] = F∞ × 𝔸ᶠ[F]` of a number field `F` (`NumberField.AdeleRing`, `NumberField.InfiniteAdeleRing`, `IsDedekindDomain.FiniteAdeleRing`). All results are proved under standard Lean axioms.

**Main declarations**

- ### Restricted products of topological groups
- `RestrictedProduct.hasBasis_nhds_one` / `RestrictedProduct.hasBasis_nhds_zero`: the basic neighbourhoods of the identity in a restricted product `Πʳ i, [G i, K i]` (with `K i` open at all but finitely many indices) are the boxes `∏ i, U i` where `U i ∈ 𝓝 1` for every `i` and `U i = K i` for all but finitely many `i`.
- `RestrictedProduct.isTopologicalGroup_of_eventually_isOpen` / `RestrictedProduct.isTopologicalAddGroup_of_eventually_isOpen`: a restricted product of topological groups whose reference subgroups are open at all but finitely many indices (e.g. `K i = ⊥` on a finite set `I₀` and `K i` compact open on `I₁`) is a topological group, and Hausdorff locally compact when each `G i` is Hausdorff locally compact and `K i` is compact open at all but finitely many indices (`RestrictedProduct.locallyCompactSpace_of_eventually_compact_open` / `RestrictedProduct.add_locallyCompactSpace_of_eventually_compact_open`).
- `RestrictedProduct.continuousMulEquivCongr` / `RestrictedProduct.continuousAddEquivCongr`: changing the reference family at finitely many indices yields a canonical topological group isomorphism `Πʳ i, [G i, K i] ≃ₜ* Πʳ i, [G i, K' i]`.
- `RestrictedProduct.isCompact_closure_iff` / `RestrictedProduct.add_isCompact_closure_iff`: a subset `H` of `Πʳ i, [G i, K i]` (for Hausdorff `G i` with `K i` compact and open for all but finitely many `i`) has compact closure if and only if `H` is contained in a product box `∏ i, B i` with each `B i ⊆ G i` compact and `B i = K i` for all but finitely many `i`.
- `RestrictedProduct.continuousMulEquivAwayDecomposition` / `RestrictedProduct.continuousAddEquivAwayDecomposition`: for any finite subset `J₁ ⊆ ι`, the canonical map `(∀ j : J₁, G j) × (Πʳ j : {j // j ∉ J₁}, [G j, K j]) ≃ₜ* Πʳ i, [G i, K i]` is an isomorphism of topological groups whenever `K i` is open for all but finitely many `i`.
- `RestrictedProduct.isOpen_box_of_finite` / `RestrictedProduct.add_isOpen_box_of_finite`: for any finite subset `J₁ ⊆ ι` and open sets `U j ⊆ G j` (`j ∈ J₁`), the box `{x | (∀ j ∈ J₁, x j ∈ U j) ∧ (∀ j ∉ J₁, x j ∈ K j)}` is open in `Πʳ i, [G i, K i]` whenever `K j` is open for all `j ∉ J₁`.
- ### The adele ring of a number field
- `NumberField.InfiniteAdeleRing.realTensorEquiv`: for a number field `F`, the canonical continuous `ℝ`-algebra isomorphism `ℝ ⊗[ℚ] F ≃A[ℝ] InfiniteAdeleRing F`, together with uniqueness of the Hausdorff `ℝ`-linear topology on `ℝ ⊗[ℚ] F` (`NumberField.InfiniteAdeleRing.unique_topology_realTensor`).
- `NumberField.AdeleRing.equivRestrictedProduct`: the canonical continuous `F`-algebra (hence topological ring and topological additive group) isomorphism identifying the adele ring `𝔸[F] = F∞ × 𝔸ᶠ[F]` with the restricted product over all places `TauCeti.GlobalNumberFields.Place F` of the local completions `v.Completion` relative to the valuation rings `𝒪_v` at finite places and `F_v` at Archimedean places.
- `NumberField.AdeleRing.diagonalEmbedding`: the diagonal ring embedding `F →+* 𝔸[F]` (bridging `algebraMap F 𝔸[F]`), together with its injectivity and componentwise evaluation on the all-places restricted product.

**Literature-linked results**

- *theorem, close match* — Neighborhood bases, Hausdorff local compactness of restricted products with compact open reference subgroups, away-from-finite-set splittings, and adele ring topological algebra properties. (26 declarations; Weil 1967; Cassels & Fröhlich 1967; Tate 1967)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Bourbaki 1995](https://doi.org/10.1007/978-3-642-61701-0), *General Topology*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; Cassels & Fröhlich 1967, *Algebraic Number Theory*; [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*


