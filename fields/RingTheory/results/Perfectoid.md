# Perfectoid

Area `PaperLib.RingTheory.Perfectoid` of DeepMind's PaperLib: 21 modules, 453 public theorems, 155 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CyclotomicTower` | 43 | Ring Ultraproducts, the `p`-Cyclotomic Tower, and `ℤ_p^{cyc}` |
| `DeRhamPeriod` | 40 | Principal-Maximal Adic Completions and Fontaine's de Rham Period Rings |
| `FontaineTilt/AlgClosedTilt` | 4 | Tilting Equivalence of Algebraic Closure on Perfectoid Fields |
| `FontaineTilt/DefectlessSubext` | 1 | Unramified and Coprime-Radical Subextension Extraction in Defectless Extensions |
| `FontaineTilt/TameCompletion` | 18 | Directed Tame Unions, Tame Completions, and Dense Tilted Tower Subfields |
| `FontaineTilt/TameStep` | 4 | Tame Unramified and Coprime-Radical Perfectoid Extension Steps |
| `FontaineTilt/TameTower` | 19 | Tame Perfectoid Towers in a Spectral Algebraic Closure |
| `FontaineTilt/TiltAlgebra` | 27 | Functorial Isometric Tilt Homomorphisms and Ultrametric Contraction Spanning |
| `FontaineTilt/TowerTransfer` | 4 | Valuation Properties of Tilted Tame Unions and Bidirectional Defectlessness Transfer |
| `FontaineTilt/WittUntilt` | 4 | Characteristic-Zero Untilts of Perfectoid Fields via Distinguished Witt Quotients |
| `HahnSeriesField` | 39 | Rank-One Hahn Series Fields as Perfectoid Fields |
| `IntegralPermanence/Permanence` | 11 | Integral Perfectoid Kernel Regularity, Permanence, and the Plus-Ring Bridge |
| `IntegralPermanence/PreTilt` | 12 | Pretilt Completeness and Distinguished Regularity |
| `PadicCyclotomic` | 19 | The Completed `p`-Adic Cyclotomic Perfectoid Field |
| `PadicCyclotomicTower` | 5 | Finite Cyclotomic Towers over `ℚ_[p]` inside `PadicAlgCl p` |
| `PerfectPrism` | 57 | Perfect `δ`-Rings, Witt Reconstruction, and the Perfect Prism Correspondence |
| `TiltDefectless` | 12 | Tilting Transfer of Defectlessness and Existence of Characteristic-Zero Untilts |
| `TiltField` | 39 | Perfectoid Fields and Tilting Correspondences |
| `TiltFunctor` | 39 | Topological Equivalences, Product Decompositions, and Spectral Gauges on Analytic Tilts |
| `Untilt` | 36 | Distinguished Witt Quotients, Integral Untilts, and Canonical Tilt Recovery |
| `WittTiltAdjunction` | 20 | Discrete Witt–Tilt Adjunction and Algebraic Idempotence of Perfect `𝔽_p`-Algebras |

### Ring Ultraproducts, the `p`-Cyclotomic Tower, and `ℤ_p^{cyc}`

`PaperLib.RingTheory.Perfectoid.CyclotomicTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/CyclotomicTower.lean) · 43 public theorems · 26 definitions · 1,447 lines

Fix a prime `p`. This module develops ring ultraproducts and constructs the cyclotomic integral perfectoid ring `ℤ_p^{cyc}` as the `(p)`-adic completion of the `p`-cyclotomic tower:

1. **Ring Ultraproducts**: defines `RingUltraproduct R 𝒰` as `(∀ i, R i) ⧸ ultraproductIdeal R 𝒰` with Łoś-style zero, nontriviality, and polynomial-evaluation criteria.
2. **The `p`-Cyclotomic Tower and `ℤ[ζ_{p^∞}]`**: constructs `CyclotomicTowerRing p k = ℤ[X] ⧸ (Φ_{p^k}(X))`, its directed colimit `CyclotomicInfRing p` (`ℤ[ζ_{p^∞}]`) with universal property, and the canonical homomorphism `cyclotomicInfRingToUltraproductHom` into any nonprincipal ultraproduct of rings carrying roots of `Φ_{p^k}`.
3. **`p`-Adic Completion `ℤ_p^{cyc}` and Integral Perfectoidness**: defines `CyclotomicPadicRing p := AdicCompletion (Ideal.span {(p : CyclotomicInfRing p)}) (CyclotomicInfRing p)` with its universal extension property to `(p)`-adically complete rings, proves nontriviality, `p`-torsion-freeness, and `TauCeti.Perfectoid.IsIntegralPerfectoid p (CyclotomicPadicRing p)`.

**Main declarations**

- `ultraproductIdeal`, `RingUltraproduct`, `RingUltraproduct.mk`, `RingUltraproduct.mk_eq_zero_iff`, `RingUltraproduct.mk_eq_mk_iff`, `RingUltraproduct.nontrivial_iff`, `RingUltraproduct.nontrivial_of_eventually_nontrivial`, `RingUltraproduct.aeval_mk`, `RingUltraproduct.aeval_mk_eq_zero_iff`
- `TauCeti.Perfectoid.CyclotomicTowerRing`, `TauCeti.Perfectoid.CyclotomicTowerRing.zeta`, `TauCeti.Perfectoid.cyclotomicTowerMap`, `TauCeti.Perfectoid.CyclotomicInfRing`, `TauCeti.Perfectoid.CyclotomicInfRing.zeta`, `TauCeti.Perfectoid.CyclotomicInfRing.homEquiv`, `TauCeti.Perfectoid.cyclotomicInfRingToUltraproductHom`, `TauCeti.Perfectoid.CyclotomicPadicRing`, `TauCeti.Perfectoid.CyclotomicPadicRing.extend`, `TauCeti.Perfectoid.CyclotomicPadicRing.homEquiv`, `TauCeti.Perfectoid.instNontrivialCyclotomicPadicRing`, `TauCeti.Perfectoid.not_isUnit_natCast_cyclotomicPadicRing`, `TauCeti.Perfectoid.isSMulRegular_natCast_cyclotomicPadicRing`, `TauCeti.Perfectoid.instIsIntegralPerfectoidCyclotomicPadicRing`

**Literature-linked results**

- *theorem, exact match* — Proves nontriviality and Łoś polynomial vanishing for ring ultraproducts, verifies the cyclotomic polynomial relation and compatibility ζ_{n+1}^p = ζ_n in the tower colimit, and proves p is a non-unit non-zero-divisor in the p-adic completion. (6 declarations; Scholze & Weinstein 2020)

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Bhatt, Morrow & Scholze 2018](https://doi.org/10.1007/s10240-019-00102-z), *Integral p-adic Hodge theory*


### Principal-Maximal Adic Completions and Fontaine's de Rham Period Rings

`PaperLib.RingTheory.Perfectoid.DeRhamPeriod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/DeRhamPeriod.lean) · 40 public theorems · 12 definitions · 767 lines

1. **Principal-maximal completions**: for `π ∈ D⁰` with `(π)` maximal in a commutative ring `D`, every nonzero `x ∈ AdicCompletion (span {π}) D` factors uniquely as `u * π̂ ^ k`, making the completion a `(π̂)`-adically complete DVR with uniformizer `π̂` and residue field `≃+* D ⧸ (π)`.

**Main declarations**

- `AdicCompletion.isAdicComplete_span_algebraMap`, `AdicCompletion.quotientSpanAlgebraMapEquiv`, `AdicCompletion.isLocalRing_of_isMaximal`, `AdicCompletion.maximalIdeal_of_isMaximal`, `AdicCompletion.residueFieldEquivOfIsMaximal`, `AdicCompletion.unit_eq_of_mul_pow_eq`, `AdicCompletion.existsUnique_unit_mul_pow_of_mem_nonZeroDivisors_of_isMaximal`, `AdicCompletion.isDomain_of_mem_nonZeroDivisors_of_isMaximal`, `AdicCompletion.irreducible_algebraMap_of_mem_nonZeroDivisors_of_isMaximal`, `AdicCompletion.isDiscreteValuationRing_of_mem_nonZeroDivisors_of_isMaximal`
- `fontaineThetaInvertP_algebraMap`, `ker_fontaineThetaInvertP_eq_span`, `isPrincipal_ker_fontaineThetaInvertP`, `surjective_fontaineThetaInvertP`, `fontaineThetaDeRham`, `fontaineThetaDeRham_of`, `surjective_fontaineThetaDeRham`, `ker_fontaineThetaDeRham_eq_span`
- In `TauCeti.Perfectoid.IsPerfectoidField`: `not_isUnit_natCast_powerBoundedSubring`, `instFactNotIsUnitNatCastPowerBoundedSubring`, `isLocalizationAway_powerBoundedSubring`, `powerBoundedSubringInvertPEquiv`, `instIsDomainBDeRhamPlusPowerBoundedSubring`, `instIsDiscreteValuationRingBDeRhamPlusPowerBoundedSubring`, `fontaineThetaDeRhamField`, `surjective_fontaineThetaDeRhamField`, `ker_fontaineThetaDeRhamField_eq_maximalIdeal`, `bDeRhamPlusQuotientKerEquiv`, `bDeRhamPlusResidueFieldEquiv`, `instIsFractionRingBDeRhamPowerBoundedSubring`, `isField_bDeRham_powerBoundedSubring`, `bDeRhamEquivFractionRing`, `subsingleton_bDeRhamPlus_powerBoundedSubring_of_charP`, `subsingleton_bDeRham_powerBoundedSubring_of_charP`
- `TauCeti.Perfectoid.bDeRham_structure_padicComplex`

**Literature-linked results**

- *theorem, exact match* — Proves principal-ideal completion at a regular maximal generator yields a DVR, proves θ : B_dR⁺ → K is surjective with principal kernel generated by ξ, proves B_dR is a field, and instantiates the full B_dR⁺ / B_dR structure on ℂ_p. (6 declarations; Berger 2004)

**Sources**: [Berger 2004](https://doi.org/10.1515/9783110198133.1.255), *An introduction to the theory of p-adic representations*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Bhatt, Morrow & Scholze 2018](https://doi.org/10.1007/s10240-019-00102-z), *Integral p-adic Hodge theory*


### Tilting Equivalence of Algebraic Closure on Perfectoid Fields

`PaperLib.RingTheory.Perfectoid.FontaineTilt.AlgClosedTilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/FontaineTilt/AlgClosedTilt.lean) · 4 public theorems · 3 definitions · 1,263 lines

Fix a prime `p`. This module proves two foundational results on algebraic closure in ultrametric perfectoid fields (Scholze, *Perfectoid spaces*, Proposition 3.8):

1. **Algebraic closure from dense subfields in perfect fields** (`PerfectoidField.isAlgClosed_of_denseRange_of_perfectField`): if `E` is an algebraically closed dense subfield of a complete ultrametric nontrivially normed perfect field `L` (in any characteristic), then `L` is algebraically closed.
2. **Bidirectional tilting equivalence for algebraic closure** (`PerfectoidField.Tilt.isAlgClosed_of_isAlgClosed`, `PerfectoidField.Tilt.isAlgClosed_untilt_of_isAlgClosed`, `PerfectoidField.Tilt.isAlgClosed_iff`): a perfectoid field `K` at `p` is algebraically closed if and only if its tilt `Tilt p K` is algebraically closed.

**Main declarations**

- `PerfectoidField.isAlgClosed_of_denseRange_of_perfectField`: dense algebraically closed subfields force algebraic closure of any complete ultrametric nontrivially normed perfect field.
- `PerfectoidField.Tilt.isAlgClosed_of_isAlgClosed`: if `K` is algebraically closed, then `Tilt p K` is algebraically closed.
- `PerfectoidField.Tilt.isAlgClosed_untilt_of_isAlgClosed`: if `Tilt p K` is algebraically closed, then `K` is algebraically closed.
- `PerfectoidField.Tilt.isAlgClosed_iff`: `IsAlgClosed (Tilt p K) ↔ IsAlgClosed K`.

**Literature-linked results**

- *theorem, exact match* — Proves a complete valued field with a dense algebraically closed (perfect) subfield is algebraically closed (Krasner's lemma) and deduces both directions of IsAlgClosed K ↔ IsAlgClosed K♭. (4 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*


### Unramified and Coprime-Radical Subextension Extraction in Defectless Extensions

`PaperLib.RingTheory.Perfectoid.FontaineTilt.DefectlessSubext` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/FontaineTilt/DefectlessSubext.lean) · 1 public theorems · 0 definitions · 417 lines

Fix a prime `p`. Let `(F, A)` be a Henselian valued field whose residue field is perfect of characteristic `p` and whose value group is `p`-divisible. This module proves `PerfectoidField.exists_unramified_or_coprime_radical_subext`: every nontrivial finite extension `M / F` with Henselian defect `1` contains either a nontrivial unramified subextension `F⟮α⟯` or a nontrivial coprime-to-`p` radical subextension `F⟮π⟯`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_unramified_or_coprime_radical_subext`

**Literature-linked results**

- *theorem, exact match* — Proves that every nontrivial finite defectless extension of a perfectoid field whose residue field is perfect and value group is p-divisible contains either a nontrivial finite unramified subextension or a nontrivial radical subextension of degree coprime to p. (1 declaration; Bishnoi & Khanduja 2011)

**Sources**: [Bishnoi & Khanduja 2011](https://doi.org/10.4153/cmb-2011-148-0), *On Algebraically Maximal Valued Fields and Defectless Extensions*; Serre 1968, *Corps locaux*


### Directed Tame Unions, Tame Completions, and Dense Tilted Tower Subfields

`PaperLib.RingTheory.Perfectoid.FontaineTilt.TameCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/FontaineTilt/TameCompletion.lean) · 18 public theorems · 13 definitions · 683 lines

Fix a prime `p` and a perfectoid field `K` at `p`. Starting from `PerfectoidField.TameTower p K` inside `SpectralAlgClosure K`, this module constructs:

1. **The directed union `TameUnion p K` and its completion `TameCompletion p K`**, proving that `TameCompletion p K` is a characteristic-zero perfectoid field at `p` whenever `K` has characteristic zero (`isPerfectoidFieldTameCompletion`).
2. **The directed union `TameTiltUnion p K` of tilted tower subfields `Tilt p E` inside `Tilt p (TameCompletion p K)`**, proving perfection, algebraicity over `Tilt p K`, and norm density inside `Tilt p (TameCompletion p K)` (`denseRange_tameTiltUnion`).

**Public declarations** (extracted from source; the module docstring lists none)

`TameUnion`, `mem_tameUnion_iff`, `le_tameUnion`, `valuedTameUnion`, `TameCompletion`, `nontriviallyNormedFieldTameCompletion`, `completeSpaceTameCompletion`, `normedAlgebraUnionTameCompletion`, `normedAlgebraBaseTameCompletion`, `isScalarTowerTameCompletion`, `denseRange_tameUnion`, `isUltrametricDistTameCompletion`, `charZeroTameCompletion`, `isPerfectoidFieldTameCompletion`, `normedAlgebraTiltTameCompletion`, `normedAlgebraTiltStage`, `normedAlgebraStageTameCompletion`, `tiltStageAlgHom`, `tiltStageAlgHom_comp_of_le`, `norm_tiltStageAlgHom`, `TameTiltUnion`, `mem_tameTiltUnion_iff`, `tiltStageToUnion`, `norm_tiltStageToUnion`, `isUltrametricDistTameTiltUnion`, `charPTameTiltUnion`, `perfectRingTameTiltUnion`, `perfectFieldTameTiltUnion`, `isAlgebraicTameTiltUnion`, `normedAlgebraTameTiltUnionCompletion`, `denseRange_tameTiltUnion`

**Literature-linked results**

- *theorem, exact match* — Proves density of TameUnion in TameCompletion, that TameCompletion is a perfectoid field, norm preservation of tiltStageAlgHom, and that TameTiltUnion is a perfect, algebraic, dense subfield of TameCompletion♭. (6 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Wintenberger 1983](https://doi.org/10.24033/asens.1440), *Le corps des normes de certaines extensions infinies de corps locaux; applications*


### Tame Unramified and Coprime-Radical Perfectoid Extension Steps

`PaperLib.RingTheory.Perfectoid.FontaineTilt.TameStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/FontaineTilt/TameStep.lean) · 4 public theorems · 0 definitions · 1,305 lines

Fix a prime `p`. Building on `PaperLib.RingTheory.Perfectoid.FontaineTilt.TiltAlgebra`, this module proves the two core finite-extension step theorems used in the tame perfectoid tower equivalence:

1. **Unramified perfectoid step** (`PerfectoidField.henselianDefect_and_isPerfectoidField_of_unramified_step`, `PerfectoidField.Tilt.finiteDimensional_and_finrank_of_unramified_step`): adjoining an integral root of a monic polynomial with irreducible residue preserves `IsPerfectoidField`, has Henselian defect `1`, and preserves `[E' : E]` under tilting.
2. **Coprime-radical perfectoid step** (`PerfectoidField.henselianDefect_and_isPerfectoidField_of_radical_step`, `PerfectoidField.Tilt.finiteDimensional_and_finrank_of_radical_step`): adjoining a totally ramified `m`-th root with `Nat.Coprime m p` preserves `IsPerfectoidField`, has Henselian defect `1`, and preserves `[E' : E]` under tilting.

**Public declarations** (extracted from source; the module docstring lists none)

`henselianDefect_and_isPerfectoidField_of_unramified_step`, `Tilt.finiteDimensional_and_finrank_of_unramified_step`, `henselianDefect_and_isPerfectoidField_of_radical_step`, `Tilt.finiteDimensional_and_finrank_of_radical_step`

**Literature-linked results**

- *theorem, exact match* — Proves that both finite unramified steps and prime-to-p radical steps over a perfectoid field have Henselian defect 1, yield perfectoid fields, and induce finite-dimensional tilt extensions of identical degree. (4 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Wintenberger 1983](https://doi.org/10.24033/asens.1440), *Le corps des normes de certaines extensions infinies de corps locaux; applications*


### Tame Perfectoid Towers in a Spectral Algebraic Closure

`PaperLib.RingTheory.Perfectoid.FontaineTilt.TameTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/FontaineTilt/TameTower.lean) · 19 public theorems · 10 definitions · 1,435 lines

Fix a prime `p` and a perfectoid field `K` at `p`. Inside `SpectralAlgClosure K` (an algebraic closure of `K` endowed with the canonical spectral norm), this module defines the inductive family `PerfectoidField.TameTower p K` of finite extensions built from `⊥` by successive unramified and coprime-to-`p` radical steps, and establishes:

1. **Perfection, defectlessness, and tilt degree preservation** along every `E` in `TameTower p K` (`TameTower.finiteDimensional`, `TameTower.isPerfectoidField`, `TameTower.henselianDefect_eq_one`, `TameTower.tilt_finiteDimensional_and_finrank`).
2. **Directedness under composita** (`TameTower.sup`): if `E` and `F` belong to `TameTower p K`, then `E ⊔ F` belongs to `TameTower p K`.
3. **Exhaustiveness over defectless bases** (`TameTower.of_isDefectless`): if `valuationSubring K` is defectless, then *every* finite subextension `M / K` in `SpectralAlgClosure K` belongs to `TameTower p K`.

**Public declarations** (extracted from source; the module docstring lists none)

`SpectralAlgClosure`, `nontriviallyNormedFieldSpectralAlgClosure`, `normedAlgebraSpectralAlgClosure`, `isUltrametricDistSpectralAlgClosure`, `isAlgClosedSpectralAlgClosure`, `isAlgebraicSpectralAlgClosure`, `charZeroSpectralAlgClosure`, `isUltrametricDistIntermediateField`, `completeSpaceIntermediateField`, `charZeroIntermediateField`, `normedAlgebraSpectralAlgClosureOfIntermediateField`, `normedAlgebraOfLe`, `adjoinSubfield`, `le_adjoinSubfield`, `mem_adjoinSubfield_self`, `adjoinSubfield_le_iff`, `adjoinSubfield_sup_of_le`, `TameTower`, `TameTower.finiteDimensional`, `TameTower.henselianDefect_and_isPerfectoidField`, `TameTower.isPerfectoidField`, `TameTower.henselianDefect_eq_one`, `TameTower.tilt_finiteDimensional_and_finrank`, `TameTower.adjoin_of_pow_coprime`, `TameTower.sup`, `TameTower.of_isDefectless`

**Literature-linked results**

- *theorem, exact match* — Proves every TameTower stage is finite-dimensional, perfectoid, and defectless with [L♭ : K♭] = [L : K], proves closure under binary composita (directedness), and proves every finite defectless extension lies in TameTower. (6 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Wintenberger 1983](https://doi.org/10.24033/asens.1440), *Le corps des normes de certaines extensions infinies de corps locaux; applications*; [Bishnoi & Khanduja 2011](https://doi.org/10.4153/cmb-2011-148-0), *On Algebraically Maximal Valued Fields and Defectless Extensions*


### Functorial Isometric Tilt Homomorphisms and Ultrametric Contraction Spanning

`PaperLib.RingTheory.Perfectoid.FontaineTilt.TiltAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/FontaineTilt/TiltAlgebra.lean) · 27 public theorems · 2 definitions · 949 lines

Fix a prime `p`. This module develops the algebraic and metric infrastructure connecting finite normed extensions of perfectoid fields with their Fontaine tilts:

1. **Valuation subring compatibility and monic residue lifting** (`PerfectoidField.valuationSubring_comap_algebraMap`, `PerfectoidField.valuationSubring_eq_algebraicExtension`, `PerfectoidField.exists_monic_map_eq_residue_valuationSubring`, `PerfectoidField.irreducible_map_subtype_of_irreducible_residue`).
2. **Functorial isometric tilt homomorphisms and ramification/inertia invariance** (`PerfectoidField.Tilt.mapHom`, `PerfectoidField.Tilt.mapAlgebra`, `PerfectoidField.Tilt.extRamificationIndex_mapAlgebra_eq`, `PerfectoidField.Tilt.inertiaDegree_mapAlgebra_eq`, `PerfectoidField.Tilt.finrank_and_henselianDefect_of_finrank_le`).
3. **Ultrametric `p`-th power and `Tilt.sharp` approximation bounds together with contraction spanning** (`PerfectoidField.finiteDimensional_and_finrank_le_of_contraction`, `PerfectoidField.exists_norm_between_perfectoid`).

**Public declarations** (extracted from source; the module docstring lists none)

`valuationSubring_comap_algebraMap`, `valuationSubring_eq_algebraicExtension`, `exists_monic_map_eq_residue_valuationSubring`, `irreducible_map_subtype_of_irreducible_residue`, `factTopNilpotentNatCast`, `mapHom`, `coeff_mapHom`, `sharp_mapHom`, `mapHom_id`, `mapHom_comp`, `norm_mapHom_of_isometry`, `comap_valuationSubring_mapHom_of_isometry`, `mapAlgebra`, `mapAlgebra_def`, `sharp_mapAlgebra`, `norm_mapAlgebra`, `comap_valuationSubring_mapAlgebra`, `mapAlgebra_comp`, `extRamificationIndex_mapAlgebra_eq`, `inertiaDegree_mapAlgebra_eq`, `finrank_and_henselianDefect_of_finrank_le`, `exists_norm_sub_pow_le_natCast`, `exists_sum_pow_approx`, `exists_tilt_sharp_approx`, `norm_sharp_add_sub_le_natCast`, `norm_sharp_sum_sub_sum_sharp_le_natCast`, `norm_pow_sub_pow_le_of_norm_le_one`, `finiteDimensional_and_finrank_le_of_contraction`, `exists_norm_between_perfectoid`

**Literature-linked results**

- *theorem, exact match* — Proves monic polynomial lifting from the residue field, isometry of K♭ → L♭, equality of ramification indices and inertia degrees for L♭/K♭ and L/K, and Ostrowski finrank/defect inequalities under tilting and contraction. (6 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Kedlaya & Liu 2013](https://doi.org/10.48550/arxiv.1301.0792), *Relative p-adic Hodge theory: Foundations*


### Valuation Properties of Tilted Tame Unions and Bidirectional Defectlessness Transfer

`PaperLib.RingTheory.Perfectoid.FontaineTilt.TowerTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/FontaineTilt/TowerTransfer.lean) · 4 public theorems · 0 definitions · 1,141 lines

Fix a prime `p` and a characteristic-zero perfectoid field `K` at `p`. Combining the tame completion `PerfectoidField.TameCompletion p K` and dense tilted tower subfield `PerfectoidField.TameTiltUnion p K` (`TameCompletion`) with Scholze's tilting equivalence for algebraic closure (`AlgClosedTilt`), this module establishes:

1. **Value-group divisibility and residue-field algebraic closure for `TameTiltUnion p K`** (`PerfectoidField.isDivisibleValueGroup_tameTiltUnion`, `PerfectoidField.isAlgClosed_residueField_tameTiltUnion`).
2. **Bidirectional defectlessness transfer in characteristic zero** (`PerfectoidField.Tilt.isDefectless_of_isDefectless_of_charZero` and `PerfectoidField.Tilt.isDefectless_of_isDefectless_tilt_of_charZero`).

**Public declarations** (extracted from source; the module docstring lists none)

`isDivisibleValueGroup_tameTiltUnion`, `isAlgClosed_residueField_tameTiltUnion`, `isDefectless_of_isDefectless_of_charZero`, `isDefectless_of_isDefectless_tilt_of_charZero`

**Literature-linked results**

- *theorem, exact match* — Proves TameTiltUnion has divisible value group and algebraically closed residue field, and deduces both directions of defectlessness transfer between a characteristic-zero perfectoid field K and its tilt K♭. (4 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Wintenberger 1983](https://doi.org/10.24033/asens.1440), *Le corps des normes de certaines extensions infinies de corps locaux; applications*; [Bishnoi & Khanduja 2011](https://doi.org/10.4153/cmb-2011-148-0), *On Algebraically Maximal Valued Fields and Defectless Extensions*


### Characteristic-Zero Untilts of Perfectoid Fields via Distinguished Witt Quotients

`PaperLib.RingTheory.Perfectoid.FontaineTilt.WittUntilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/FontaineTilt/WittUntilt.lean) · 4 public theorems · 12 definitions · 1,178 lines

Fix a prime `p` and a perfectoid field `F` of characteristic `p`. This module constructs a characteristic-zero perfectoid field `K` at `p` together with an isometric ring isomorphism `Tilt p K ≃+* F` carrying `valuationSubring (Tilt p K)` onto `valuationSubring F`:

1. **Adic completeness and perfection of `O_F`**: for `S = valuationSubring F` and any nonzero topologically nilpotent element `ϖ ∈ S`, `S` is a perfect `𝔽_p`-valuation ring that is `(ϖ)`-adically complete and separated (`PerfectoidField.isAdicComplete_valuationSubring`).
2. **Unit-monomial factorization and domain structure of `W(O_F) ⧸ ([ϖ] + p)`**: for the distinguished Witt vector `ξ = teichmuller p ϖ + p`, every nonzero element of `A = WittVector p S ⧸ Ideal.span {ξ}` factors as `q_ξ([s]_p) * u` with `s ≠ 0` in `S` and `u ∈ Aˣ`, making `A` an integral domain with nonarchimedean multiplicative gauge `a ↦ ‖s‖_F`.
3. **Valued fraction field and isometric tilt recovery**: equipping `FractionRing A` with the quotient norm `‖a / b‖ = normA a / normA b` yields a complete ultrametric characteristic-zero perfectoid field `K` whose integral tilt recovers `S` isometrically, extending to a norm- and valuation-preserving isomorphism `Tilt p K ≃+* F` (`PerfectoidField.Tilt.exists_charZero_untilt_isometric`).

**Main declarations**

- `PerfectoidField.charP_valuationSubring`: `valuationSubring F` has characteristic `p` when `[CharP F p]`.
- `PerfectoidField.perfectRing_valuationSubring_of_charP`: `valuationSubring F` is a `PerfectRing` in characteristic `p`.
- `PerfectoidField.isAdicComplete_valuationSubring`: `valuationSubring F` is `(ϖ)`-adically complete and separated for every `ϖ` with `0 < ‖(ϖ : F)‖ < 1`.
- `PerfectoidField.Tilt.exists_charZero_untilt_isometric`: every characteristic-`p` perfectoid field admits a characteristic-zero perfectoid untilt `K` with an isometric ring isomorphism `e : Tilt p K ≃+* F` satisfying `∀ x, ‖e x‖ = ‖x‖` and `(valuationSubring F).comap e.toRingHom = valuationSubring (Tilt p K)`.

**Literature-linked results**

- *theorem, exact match* — Proves that the valuation subring O_K of a characteristic-p perfectoid field is a perfect, ϖ-adically complete valuation ring of characteristic p, and constructs a characteristic-zero perfectoid untilt whose tilt is isometrically isomorphic to K. (4 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Bhatt, Morrow & Scholze 2018](https://doi.org/10.1007/s10240-019-00102-z), *Integral p-adic Hodge theory*


### Rank-One Hahn Series Fields as Perfectoid Fields

`PaperLib.RingTheory.Perfectoid.HahnSeriesField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/HahnSeriesField.lean) · 39 public theorems · 7 definitions · 1,141 lines

This module equips Hahn series fields `k⟦Γ⟧` over a rank-one ordered abelian group `(Γ, ι : Γ ↪+ ℝ)` with their canonical complete ultrametric normed field structure `PaperLib.PerfectoidField.RankOneHahn Γ k`, proves that `k⟦Γ⟧` is perfect in characteristic `p > 0` whenever `k` is perfect and `Γ` is `p`-divisible, and deduces `TauCeti.Perfectoid.IsPerfectoidField p (RankOneHahn Γ k)` under standard Lean axioms.

**Main definitions**

- `PaperLib.PerfectoidField.RankOneAdditiveGroup`: class equipping a nontrivial ordered abelian group `Γ` with a strictly monotone additive embedding into `ℝ`.
- `PaperLib.PerfectoidField.RankOneHahn`: wrapper around `k⟦Γ⟧` carrying `Field`, `NontriviallyNormedField`, `IsUltrametricDist`, `CompleteSpace`, and (when `[CharP k p] [PerfectField k]` and `Γ` is `p`-divisible) `TauCeti.Perfectoid.IsPerfectoidField p`.
- `PaperLib.PerfectoidField.ZInvP`: the subring `ℤ[1/p] ⊆ ℚ`.

**Main results**

- `PaperLib.HahnSeries.pow_char_eq_embDomain_map`: Frobenius formula on `k⟦Γ⟧` in characteristic `p`.
- `PaperLib.HahnSeries.perfectRing_of_divisible`, `PaperLib.HahnSeries.perfectField_of_divisible`: `k⟦Γ⟧` is a `PerfectRing` / `PerfectField` at `p` when `k` is a characteristic-`p` `PerfectRing` / `PerfectField` and `Γ` is `p`-divisible.
- `PaperLib.PerfectoidField.RankOneHahn.isPerfectoidField`: `RankOneHahn Γ k` is a perfectoid field at `p` when `[CharP k p] [PerfectField k]` and `Γ` is `p`-divisible.
- `PaperLib.PerfectoidField.RankOneHahn.valuationSubringEquiv`, `PaperLib.PerfectoidField.RankOneHahn.residueFieldEquiv`: canonical identifications of the valuation subring and residue field `ResidueField (valuationSubring (RankOneHahn Γ k)) ≃+* k`.
- `PaperLib.PerfectoidField.RankOneHahn.exists_pow_eq_valueGroup_iff`: `m`-divisibility of the multiplicative value group is equivalent to `m`-divisibility of `Γ`.
- `PaperLib.PerfectoidField.exists_prime_ne_not_nsmul_zInvP`: every nonzero element of `ℤ[1/p]` fails to be divisible by some prime `q ≠ p`.
- `PaperLib.PerfectoidField.not_isPerfectoidField_of_not_divisible`, `PaperLib.PerfectoidField.not_isPerfectoidField_rankOneHahn_int`: `RankOneHahn Γ k` is not perfectoid when `Γ` is not `p`-divisible (in particular for `RankOneHahn ℤ (ZMod p)`).

**Literature-linked results**

- *theorem, exact match* — Proves HahnSeries Γ k is a perfect ring / field in characteristic p whenever k is perfect and Γ is p-divisible. (2 declarations; Poonen 1993)
- *theorem, exact match* — Constructs rank-one normed Hahn series fields, their valuation rings and residue fields, proves perfectoidness for p-divisible value groups including ℚ and ℤ[1/p], and establishes p-divisibility of ZInvP. (10 declarations; Scholze 2012)

**Sources**: [Poonen 1993](https://doi.org/10.5169/seals-60414), *Maximally complete fields*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*


### Integral Perfectoid Kernel Regularity, Permanence, and the Plus-Ring Bridge

`PaperLib.RingTheory.Perfectoid.IntegralPermanence.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/IntegralPermanence/Permanence.lean) · 11 public theorems · 6 definitions · 785 lines

Fix a prime `p`. Building on `PaperLib.RingTheory.Perfectoid.IntegralPermanence.PreTilt`, this module establishes Fontaine kernel regularity, isomorphism and product permanence, and the plus-ring bridge for integral perfectoid rings:

1. **Fontaine kernel generators, isomorphism invariance, and product permanence**: in an integral perfectoid ring `A` with `¬IsUnit (p : A)`, `θ_A` is surjective (`surjective_fontaineTheta`), every generator `ξ` of `ker θ_A` is distinguished, regular, and unique up to a unique unit factor (`isDistinguished_of_ker_fontaineTheta_eq_span`, `mem_nonZeroDivisors_of_ker_fontaineTheta_eq_span`, `ker_fontaineTheta_eq_span_iff_existsUnique_unit_mul`), and `IsIntegralPerfectoid p` is invariant under ring isomorphisms and binary products (`of_ringEquiv`, `isIntegralPerfectoid_congr`, `instProd`, `of_prod_left`, `of_prod_right`, `isIntegralPerfectoid_prod_iff`).
2. **Plus rings of perfectoid Tate rings and nontrivial witnesses**: every ring of integral elements `R⁺ ⊆ R°` of a perfectoid Tate ring `R` is integral perfectoid (`TauCeti.Huber.IsRingOfIntegralElements.isIntegralPerfectoid`, `TauCeti.Perfectoid.IsPerfectoidTateRing.instIsIntegralPerfectoidPowerBoundedSubring`), and `TauCeti.Perfectoid.exists_nontrivial_isIntegralPerfectoid_and_not` exhibits nontrivial positive and negative witnesses (`𝒪_{ℂ_p} × 𝔽_p`, `ℤ_p`, and `𝔽_p[X]`).

**Main declarations**

- `TauCeti.Perfectoid.isIntegralPerfectoid_iff`, `TauCeti.Perfectoid.IsIntegralPerfectoid.surjective_fontaineTheta`, `TauCeti.Perfectoid.IsIntegralPerfectoid.isDistinguished_of_ker_fontaineTheta_eq_span`, `TauCeti.Perfectoid.IsIntegralPerfectoid.mem_nonZeroDivisors_of_ker_fontaineTheta_eq_span`, `TauCeti.Perfectoid.IsIntegralPerfectoid.ker_fontaineTheta_eq_span_iff_existsUnique_unit_mul`, `TauCeti.Perfectoid.IsIntegralPerfectoid.of_ringEquiv`, `TauCeti.Perfectoid.IsIntegralPerfectoid.isIntegralPerfectoid_congr`, `TauCeti.Perfectoid.IsIntegralPerfectoid.instProd`, `TauCeti.Perfectoid.IsIntegralPerfectoid.of_prod_left`, `TauCeti.Perfectoid.IsIntegralPerfectoid.of_prod_right`, `TauCeti.Perfectoid.IsIntegralPerfectoid.isIntegralPerfectoid_prod_iff`
- `TauCeti.Huber.IsRingOfIntegralElements.isIntegralPerfectoid`, `TauCeti.Perfectoid.IsPerfectoidTateRing.instIsIntegralPerfectoidPowerBoundedSubring`, `TauCeti.Perfectoid.exists_nontrivial_isIntegralPerfectoid_and_not`

**Literature-linked results**

- *theorem, exact match* — Proves the intrinsic characterization of integral perfectoid rings, proves any principal generator of ker θ is automatically distinguished, regular, and unique up to a unique unit, proves binary product permanence, and proves rings of integral elements A⁺ of perfectoid rings are integral perfectoid. (6 declarations; Bhatt, Morrow & Scholze 2018)

**Sources**: [Bhatt, Morrow & Scholze 2018](https://doi.org/10.1007/s10240-019-00102-z), *Integral p-adic Hodge theory*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*


### Pretilt Completeness and Distinguished Regularity

`PaperLib.RingTheory.Perfectoid.IntegralPermanence.PreTilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/IntegralPermanence/PreTilt.lean) · 12 public theorems · 3 definitions · 297 lines

Fix a prime `p`. This module develops the pretilt functoriality, completeness, and distinguished Witt regularity foundations for integral perfectoid rings:

1. **Mod-`p` and perfection maps**: induced ring homomorphisms `ModP.map` on `A ⧸ (p)` and coordinatewise ring equivalences `Perfection.mapEquiv` on perfections in characteristic `p`.
2. **Unit detection, Jacobson membership, and automatic completeness on pretilts**: for any commutative ring `O` with `¬IsUnit (p : O)`, units of `PreTilt O p` are detected on the zeroth coordinate (`PreTilt.isUnit_iff_coeff_zero`), lifts of Jacobson-radical elements lie in `Ideal.jacobson ⊥` (`PreTilt.mem_jacobson_of_coeff_zero_mem`, `PreTilt.mem_jacobson_of_coeff_zero_eq_zero`), and `PreTilt O p` is `(w)`-adically complete whenever `(PreTilt.coeff 0 w) ^ m = 0` for `m ≠ 0` (`PreTilt.isAdicComplete_of_coeff_zero_eq_zero`, `PreTilt.isAdicComplete_of_coeff_zero_pow_eq_zero`), with no completeness hypothesis on `O`.
3. **Unconditional nonzerodivisor regularity of distinguished Witt vectors**: over any perfect `𝔽_p`-algebra `S` (with no topological, domain, or adic Hausdorffness assumptions on `S`), every distinguished Witt vector `ξ ∈ WittVector p S` belongs to `(WittVector p S)⁰` (`WittVector.IsDistinguished.mem_nonZeroDivisors_of_perfectRing`).

**Main declarations**

- `ModP.map`, `ModP.map_def`, `ModP.map_mk`
- `Perfection.mapEquiv`, `Perfection.mapEquiv_toRingHom`, `Perfection.coeff_mapEquiv`, `Perfection.coeff_mapEquiv_symm`
- `PreTilt.ext`, `PreTilt.isUnit_iff_coeff_zero`, `PreTilt.mem_jacobson_of_coeff_zero_mem`, `PreTilt.mem_jacobson_of_coeff_zero_eq_zero`, `PreTilt.coeff_zero_surjective`, `PreTilt.isAdicComplete_of_coeff_zero_eq_zero`, `PreTilt.isAdicComplete_of_coeff_zero_pow_eq_zero`
- `WittVector.IsDistinguished.mem_nonZeroDivisors_of_perfectRing`

**Literature-linked results**

- *theorem, exact match* — Proves an element of S♭ is a unit iff its zeroth coordinate is a unit, lifts Jacobson radical membership from coeff 0, proves surjectivity of coeff 0 under surjective Frobenius, proves adic completeness of S♭ along elements with vanishing zeroth coordinate, and proves every distinguished element of W(R) is a non-zero-divisor. (5 declarations; Bhatt, Morrow & Scholze 2018)

**Sources**: [Bhatt, Morrow & Scholze 2018](https://doi.org/10.1007/s10240-019-00102-z), *Integral p-adic Hodge theory*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### The Completed `p`-Adic Cyclotomic Perfectoid Field

`PaperLib.RingTheory.Perfectoid.PadicCyclotomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/PadicCyclotomic.lean) · 19 public theorems · 9 definitions · 919 lines

This module constructs the completed full cyclotomic `p`-adic field `PerfectoidField.PadicCyclotomic p` — the `p`-adic completion inside `ℂ_[p]` of the extension `ℚ_[p](μ_∞)` generated over `ℚ_[p]` by all roots of unity in `PadicAlgCl p` — and establishes its perfectoid structure, its algebraically closed residue field over `𝔽_p`, and the exact prime divisibility characterization of the value of `p` in its value group.

**Main definitions**

- `PerfectoidField.padicCyclotomicRawSubfield`: the image of `ℚ_[p](μ_∞)` inside `ℂ_[p]`.
- `PerfectoidField.padicCyclotomicSubfield`: the topological closure of `ℚ_[p](μ_∞)` inside `ℂ_[p]`.
- `PerfectoidField.PadicCyclotomic`: the completed cyclotomic field `ℚ_[p](μ_∞)^∧`, equipped with canonical `NontriviallyNormedField`, `IsUltrametricDist`, `CompleteSpace`, `CharZero`, and `TauCeti.Perfectoid.IsPerfectoidField` instances.
- `PerfectoidField.PadicCyclotomic.toComplex`: canonical inclusion `PadicCyclotomic p → ℂ_[p]`.
- `PerfectoidField.PadicCyclotomic.ofAlg` and `PerfectoidField.PadicCyclotomic.ofAlgRingHom`: isometric embedding `PadicCyclotomicAlg p →+* PadicCyclotomic p`.
- `PerfectoidField.PadicCyclotomic.valNatP`: the canonical value `v_p(p)` in `(valuationSubring (PadicCyclotomic p)).ValueGroupˣ`.

**Main results**

- `PerfectoidField.PadicCyclotomic.norm_p_eq` and `PerfectoidField.PadicCyclotomic.exists_ofAlg_norm_sub_lt`: `‖p‖ = p⁻¹` and density of `ℚ_[p](μ_∞)` inside `PadicCyclotomic p`.
- `PerfectoidField.PadicCyclotomic.instIsPerfectoidField`: `PadicCyclotomic p` is a perfectoid field at `p`.
- `PerfectoidField.PadicCyclotomic.isAlgebraic_residueField` and `PerfectoidField.PadicCyclotomic.isAlgClosed_residueField`: the residue field of `valuationSubring (PadicCyclotomic p)` is an algebraic closure of `𝔽_p`.
- `PerfectoidField.PadicCyclotomic.exists_pow_eq_valNatP_of_dvd_pred`: whenever `q ≠ 0` divides `p - 1`, `v_p(p)` is a `q`-th power in `(valuationSubring (PadicCyclotomic p)).ValueGroupˣ`.
- `PerfectoidField.PadicCyclotomic.exists_sq_eq_valNatP_three`: explicit `p = 3, q = 2` example showing that `v_3(3)` is a square in `(valuationSubring (PadicCyclotomic 3)).ValueGroupˣ`.
- `PerfectoidField.PadicCyclotomic.not_exists_pow_eq_valNatP` and `PerfectoidField.PadicCyclotomic.not_isDivisibleValueGroup`: for every prime `q` with `q ≠ p` and `¬ (q ∣ p - 1)`, `v_p(p)` is not a `q`-th power in the value group of `PadicCyclotomic p`, and hence the value group is not divisible.

**Literature-linked results**

- *theorem, exact match* — Proves ‖p‖ = p⁻¹ and density of ℚ_p(ζ_{p^∞}) in ℚ_p(ζ_{p^∞})^∧, proves val(p) admits d-th roots for d ∣ (p − 1) but not for arbitrary integers coprime to p(p − 1), and concludes the value group of ℚ_p(ζ_{p^∞})^∧ is not divisible. (5 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Serre 1968, *Corps locaux*


### Finite Cyclotomic Towers over `ℚ_[p]` inside `PadicAlgCl p`

`PaperLib.RingTheory.Perfectoid.PadicCyclotomicTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/PadicCyclotomicTower.lean) · 5 public theorems · 1 definitions · 877 lines

This module analyzes the algebraic cyclotomic extension `PadicCyclotomicAlg p = ℚ_[p](μ_∞)` inside `PadicAlgCl p` via two-step finite towers `ℚ_[p] ⊆ ℚ_[p](ζ_m) ⊆ ℚ_[p](ζ_m, ζ_{p^(k+1)})` with `1 ≤ m` and `¬ (p ∣ m)`. It establishes:

1. Exact supremum norms on unramified prime-to-`p` cyclotomic extensions `ℚ_[p](ζ_m)`, showing that norms of nonzero elements remain in `p^ℤ` and integral elements lie within `p⁻¹` of `ℤ[ζ_m]`;
2. Exact ultrametric power-basis norms on `ℚ_[p](ζ_m, ζ_{p^(k+1)})` with uniformizer `π = ζ_{p^(k+1)} - 1` of norm `p^(-1 / (p^k (p - 1)))`, pinning down both the value group and modulo-`p` integral approximations in `ℤ[ζ_m, ζ_{p^(k+1)}]`;
3. Exhaustion of `PadicCyclotomicAlg p` by such two-generator towers.

**Main Definitions and Theorems**

- `PerfectoidField.exists_isPrimitiveRoot_padicAlgCl`: existence of primitive `n`-th roots of unity in `PadicAlgCl p` for all `0 < n`.
- `PerfectoidField.unramified_cyclotomic_step`: value group and `mod p` approximation on `ℚ_[p](ζ_m)` (`¬ p ∣ m`).
- `PerfectoidField.norm_sub_one_pow_eq_inv_prime`: uniformizer norm `‖ζ_{p^(k+1)} - 1‖ ^ (p ^ k * (p - 1)) = (p : ℝ)⁻¹`.
- `PerfectoidField.full_cyclotomic_tower_step`: value group and `mod p` / `mod m_K` approximations on `ℚ_[p](ζ_m, ζ_{p^(k+1)})`.
- `PerfectoidField.PadicCyclotomicAlg`: the subfield `ℚ_[p](μ_∞)` of `PadicAlgCl p`.
- `PerfectoidField.exists_tower_of_mem_padicCyclotomicAlg`: every element of `PadicCyclotomicAlg p` belongs to `ℚ_[p](ζ_m, ζ_{p^(k+1)})` for some `1 ≤ m` (`¬ p ∣ m`) and `k : ℕ`.

**Literature-linked results**

- *theorem, exact match* — Proves existence of primitive n-th roots of unity in ℚ̄_p, constructs unramified prime-to-p and full cyclotomic tower steps, and proves every element of ℚ_p(μ_∞) lies in a finite cyclotomic tower stage. (4 declarations; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Serre 1968, *Corps locaux*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*


### Perfect `δ`-Rings, Witt Reconstruction, and the Perfect Prism Correspondence

`PaperLib.RingTheory.Perfectoid.PerfectPrism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/PerfectPrism.lean) · 57 public theorems · 10 definitions · 1,063 lines

Fix a prime `p`. This module connects integral perfectoid rings to the prismatic theory of Bhatt and Scholze under standard Lean axioms, introducing perfect `δ`-rings (`PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect`), perfect prisms (`PaperLib.RingTheory.Perfectoid.IsPerfectPrism`), and orientable perfect prisms (`PaperLib.RingTheory.Perfectoid.IsOrientablePerfectPrism`), proving `p`-torsion-freeness, reduced derived completeness, and Joyal's Witt reconstruction (`D ≃δ[p] WittVector p (ModP D p)`), and establishing the bidirectional Bhatt–Scholze correspondence between integral perfectoid rings and orientable perfect prisms together with canonical tilt recovery `PreTilt (D ⧸ I) p ≃+* ModP D p` and `[Nontrivial]` positive and negative witnesses.

**Main definitions**

- `PaperLib.RingTheory.Perfectoid.DeltaRingEquiv.ofBijective`: upgrades a bijective `δ`-ring homomorphism to a `δ`-ring equivalence.
- `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect`: perfection of a `δ`-ring (`frobeniusLift` is bijective), with `PaperLib.RingTheory.Perfectoid.DeltaRing.frobeniusLiftEquiv`.
- `PaperLib.RingTheory.Perfectoid.IsPerfectPrism`, `PaperLib.RingTheory.Perfectoid.IsOrientablePerfectPrism`: perfect prisms and orientable perfect prisms.
- `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect.wittModPEquiv`, `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect.wittModPEquivOfDerivedComplete`: Joyal's Witt reconstruction isomorphism `D ≃δ[p] WittVector p (ModP D p)`.
- `PaperLib.RingTheory.Perfectoid.ModP.quotientMap`: canonical reduction `ModP D p →+* ModP (D ⧸ I) p`.
- `PaperLib.RingTheory.Perfectoid.IsOrientablePerfectPrism.preTiltQuotientEquiv`: canonical tilt recovery `PreTilt (D ⧸ I) p ≃+* ModP D p`.

**Main results**

- `PaperLib.RingTheory.Perfectoid.DeltaRing.frobeniusLift_sub_delta_natCast_mul`, `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect.isSMulRegular_natCast_p`, `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect.natCast_p_mem_nonZeroDivisors`, `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect.instIsReducedModP`, `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect.instPerfectRingModP`, `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect.charP_and_perfectRing_modP`: `p`-torsion-freeness and reduced perfect `𝔽_p`-algebra structure on `ModP D p`.
- `PaperLib.RingTheory.Perfectoid.IsDerivedComplete.isAdicComplete_span_singleton_of_isReduced`, `PaperLib.RingTheory.Perfectoid.IsDerivedComplete.isAdicComplete_span_singleton_of_isSMulRegular`, `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect.isAdicComplete_span_p_of_isDerivedComplete`, `PaperLib.RingTheory.Perfectoid.IsPerfectPrism.isAdicComplete_span_p`: passage from derived completeness to classical adic completeness and separatedness.
- `PaperLib.RingTheory.Perfectoid.WittVector.instIsPerfectDeltaRing`, `PaperLib.RingTheory.Perfectoid.WittVector.instIsOrientablePerfectPrismSpanP`, `PaperLib.RingTheory.Perfectoid.DeltaRing.IsPerfect.bijective_deltaLift_modP`: crystalline perfect prisms on `WittVector p S` and bijectivity of Joyal's `δ`-lift.
- `PaperLib.RingTheory.Perfectoid.IsIntegralPerfectoid.instIsOrientablePerfectPrismKerFontaineTheta` and `PaperLib.RingTheory.Perfectoid.IsIntegralPerfectoid.orientablePerfectPrism_ker_fontaineTheta`: integral perfectoid rings yield orientable perfect prisms `(W(A♭), ker θ_A)`.
- `PaperLib.RingTheory.Perfectoid.IsPrism.not_isUnit_natCast_p`, `PaperLib.RingTheory.Perfectoid.IsPrism.ne_top`, `PaperLib.RingTheory.Perfectoid.IsPrism.nontrivial_quotient`, `PaperLib.RingTheory.Perfectoid.IsOrientablePerfectPrism.instIsIntegralPerfectoidQuotient`: Hodge–Tate quotients `D ⧸ I` of orientable perfect prisms are integral perfectoid.
- `PaperLib.RingTheory.Perfectoid.FreeDeltaRing.not_isPerfect`, `PaperLib.RingTheory.Perfectoid.exists_nontrivial_orientablePerfectPrism_and_not`: nontrivial positive and negative witnesses.

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; Bhatt & Scholze 2015, *The pro-étale topology for schemes*; [Hazewinkel 2009](https://doi.org/10.1016/s1570-7954(08)00207-6), *Witt vectors. Part 1*; [Commelin & Lewis 2021](https://doi.org/10.1145/3437992.3439919), *Formalizing the Ring of Witt Vectors*


### Tilting Transfer of Defectlessness and Existence of Characteristic-Zero Untilts

`PaperLib.RingTheory.Perfectoid.TiltDefectless` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/TiltDefectless.lean) · 12 public theorems · 0 definitions · 270 lines

This module proves unconditionally under standard Lean axioms (`[propext, Classical.choice, Quot.sound]`) the two foundational pillars of Scholze–Wintenberger tilting theory on perfectoid fields, together with structural tameness characterizations and hypothesis-sharpness witnesses:

1. **Defectlessness transfer under tilting** (`PerfectoidField.Tilt.isDefectless_of_isDefectless`, `PerfectoidField.Tilt.isDefectless_of_isDefectless_tilt`, `PerfectoidField.Tilt.isDefectless_iff`, and `PerfectoidField.Tilt.isTame_iff`): J.-P. Wintenberger (1983), *Ann. Sci. Éc. Norm. Supér.* (4) **16**(1), 59–89, Corollaire 3.3.4; P. Scholze (2012), *Publ. Math. Inst. Hautes Études Sci.* **116**(1), 245–313, Theorem 3.7; F. Jahnke and K. Kartas (2025), *J. Amer. Math. Soc.* **38**(4), 997–1047, Remark 6.2.5.
2. **Existence of characteristic-zero untilts** (`PerfectoidField.Tilt.exists_charZero_untilt`): P. Scholze (2012), *Publ. Math. Inst. Hautes Études Sci.* **116**(1), 245–313, Corollary 3.8 and Proposition 3.17, proved via Fontaine's Witt-vector untilting construction `W(O_F) / ([ϖ♭] - p)` (`FontaineTilt.WittUntilt`).

**Main declarations**

- **Structural lemmas, base cases & sharpness under standard Lean axioms**:
- `PerfectoidField.isPDivisibleValueGroup_valuationSubring`: the valuation subring of any perfectoid field at `p` has a `p`-divisible value group.
- `PerfectoidField.isTame_valuationSubring_iff_isDefectless`: the valuation subring of a perfectoid field is tame if and only if it is defectless.
- `PerfectoidField.Tilt.isDefectless_tilt_iff_of_charP`: characteristic-`p` case of `Tilt.isDefectless_iff` via `Tilt.ringEquivOfCharP`.
- `PerfectoidField.isDefectless_valuationSubring_padicComplex`: `(valuationSubring ℂ_[p])` is defectless.
- `PerfectoidField.not_exists_ringEquiv_tilt_of_charZero`: in characteristic zero, `Tilt p K` and `K` are never ring-isomorphic (sharpness of characteristic `p` for `exists_charZero_untilt` and non-triviality of mixed-characteristic defectlessness transfer).
- `PerfectoidField.not_isPerfectoidField_padic`: `ℚ_[p]` is not a perfectoid field (sharpness of the non-discreteness condition in `IsPerfectoidField`).
- **Scholze–Wintenberger tilting pillars & equivalences (`theorem`, `0` custom axioms)**:
- `PerfectoidField.Tilt.isDefectless_of_isDefectless`
- `PerfectoidField.Tilt.isDefectless_of_isDefectless_tilt`
- `PerfectoidField.Tilt.exists_charZero_untilt`
- `PerfectoidField.Tilt.isDefectless_iff`
- `PerfectoidField.Tilt.isTame_iff`

**Literature-linked results**

- *theorem, exact match* — Proves the value group of any perfectoid field is p-divisible so tameness equals defectlessness, verifies ℂ_p is defectless and ℚ_p is not perfectoid, supplies characteristic-zero untilts for char-p perfectoid fields, and proves IsDefectless K ↔ IsDefectless K♭ and IsTame K ↔ IsTame K♭ in arbitrary characteristic. (9 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Wintenberger 1983](https://doi.org/10.24033/asens.1440), *Le corps des normes de certaines extensions infinies de corps locaux; applications*; [Bishnoi & Khanduja 2011](https://doi.org/10.4153/cmb-2011-148-0), *On Algebraically Maximal Valued Fields and Defectless Extensions*


### Perfectoid Fields and Tilting Correspondences

`PaperLib.RingTheory.Perfectoid.TiltField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/TiltField.lean) · 39 public theorems · 17 definitions · 1,188 lines

This module develops the valuation-theoretic structure of nonarchimedean normed fields and perfectoid fields, equips the tilt of a perfectoid field with its canonical complete nonarchimedean normed field structure, and establishes the tilting correspondences for value groups, residue fields, and quotients by pseudouniformizers.

**Main Definitions**

- `PerfectoidField.valuationSubring`: the valuation subring `{x : K | ‖x‖ ≤ 1}` of an ultrametric nontrivially normed field `K`.
- `PerfectoidField.valuationSubringEquivPowerBounded`: the ring isomorphism between `valuationSubring K` and `TauCeti.Huber.powerBoundedSubring K`.
- `PerfectoidField.Tilt`: a wrapper structure around `TauCeti.Perfectoid.uniformTilt p K` carrying the canonical `NontriviallyNormedField`, `IsUltrametricDist`, `CompleteSpace`, `CharP`, `PerfectField`, and `TauCeti.Perfectoid.IsPerfectoidField` instances.
- `PerfectoidField.Tilt.sharp`: the multiplicative sharp map `Tilt p K →*₀ K`.
- `PerfectoidField.Tilt.ringEquivOfCharP`: the ring isomorphism `Tilt p K ≃+* K` in characteristic `p`.
- `PerfectoidField.Tilt.valueGroupOrderIso`: the order-preserving isomorphism of value groups `(valuationSubring (Tilt p K)).ValueGroupˣ ≃*o (valuationSubring K).ValueGroupˣ`.
- `PerfectoidField.Tilt.residueFieldEquiv`: the ring isomorphism of residue fields between `valuationSubring (Tilt p K)` and `valuationSubring K`.

**Main Theorems**

- `PerfectoidField.henselianLocalRing_valuationSubring`: the valuation subring of a complete ultrametric nontrivially normed field is Henselian.
- `PerfectoidField.rankOne_valuationSubring`: the canonical valuation of `valuationSubring K` has rank one.
- `PerfectoidField.charP_residueField`, `PerfectoidField.perfectField_residueField`, `PerfectoidField.exists_one_lt_valueGroup_lt`, `PerfectoidField.surjective_frobenius_modP`: residue-field and value-group properties of perfectoid fields.
- `PerfectoidField.Tilt.exists_pseudouniformizer_quotientEquiv`, `PerfectoidField.Tilt.exists_pseudouniformizer_sharp_quotientEquiv`, `PerfectoidField.Tilt.exists_quotientEquiv_modP`: quotient ring isomorphisms comparing `valuationSubring K` and `valuationSubring (Tilt p K)`.

**Literature-linked results**

- *theorem, exact match* — Proves O_K is a rank-one Henselian local ring with perfect residue field, verifies ‖x‖ = ‖x♯‖ on K♭, and constructs the canonical ring isomorphisms O_{K♭}/(ϖ♭) ≃+* O_K/(ϖ) and O_{K♭}/(p♭) ≃+* O_K/(p). (6 declarations; Scholze 2012)

**Sources**: [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Kedlaya & Liu 2013](https://doi.org/10.48550/arxiv.1301.0792), *Relative p-adic Hodge theory: Foundations*


### Topological Equivalences, Product Decompositions, and Spectral Gauges on Analytic Tilts

`PaperLib.RingTheory.Perfectoid.TiltFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/TiltFunctor.lean) · 39 public theorems · 9 definitions · 695 lines

Building on `TauCeti.RingTheory.Perfectoid.Basic`, `TauCeti.RingTheory.Perfectoid.UniformTilt.Equiv`, `TauCeti.RingTheory.Perfectoid.UniformTilt.Plus`, `TauCeti.RingTheory.Perfectoid.PseudoUniformizerRoots.Gauge`, and `PaperLib.RingTheory.Huber.Prod`, this module develops topological and product properties of analytic tilts and compatible pseudouniformizer root systems under standard Lean axioms:

1. **Product topological nilpotence of `p`**: `(p : B × C)` is topologically nilpotent whenever `(p : B)` and `(p : C)` are (`PaperLib.Perfectoid.isTopologicallyNilpotent_natCast_prod`).
2. **Homeomorphisms and integral-tilt equivalences**: upgrading `RingEquiv.uniformTilt` from `TauCeti.RingTheory.Perfectoid.UniformTilt.Equiv` to a homeomorphism `PaperLib.Perfectoid.uniformTilt.congrHomeomorph` and restricting it to integral tilts `PaperLib.Perfectoid.uniformTilt.plusSubringCongrEquiv` whenever `e` carries `B⁺` onto `C⁺`.
3. **Binary product decompositions of `uniformTilt` and `plusSubring`**: for complete Hausdorff uniform Tate rings `B` and `C` in which `p` is topologically nilpotent, the canonical projections identify `uniformTilt p (B × C)` with `uniformTilt p B × uniformTilt p C` as a ring (`PaperLib.Perfectoid.uniformTilt.prodRingEquiv`) and as a topological space (`PaperLib.Perfectoid.uniformTilt.prodHomeomorph`), restricting to `PaperLib.Perfectoid.uniformTilt.plusSubringProdEquiv` on product rings of integral elements.
4. **Transport, product construction, and spectral gauge invariance on `PseudoUniformizerRoots`**: compatible `p`-power root systems of pseudouniformizers transport bijectively along topological ring isomorphisms (`PaperLib.Perfectoid.PseudoUniformizerRoots.mapEquiv`), preserve spectral gauges on uniform Huber rings (`PaperLib.Perfectoid.PseudoUniformizerRoots.gauge_mapEquiv`), and pair coordinatewise on binary products (`PaperLib.Perfectoid.PseudoUniformizerRoots.prod`), witnessed nontrivially on `ℂ_[p]` and `ℂ_[p] × ℂ_[p]`.

**Main definitions**

- `PaperLib.Perfectoid.uniformTilt.congrHomeomorph`: homeomorphism on analytic tilts induced by a topological ring isomorphism.
- `PaperLib.Perfectoid.uniformTilt.plusSubringCongrEquiv`: induced ring isomorphism on integral tilts.
- `PaperLib.Perfectoid.uniformTilt.prodSymmRingHom`, `PaperLib.Perfectoid.uniformTilt.prodRingEquiv`, `PaperLib.Perfectoid.uniformTilt.prodHomeomorph`, `PaperLib.Perfectoid.uniformTilt.plusSubringProdEquiv`: binary product ring isomorphism and homeomorphism for analytic tilts and integral tilts.
- `PaperLib.Perfectoid.PseudoUniformizerRoots.mapOfRingEquiv`, `PaperLib.Perfectoid.PseudoUniformizerRoots.mapEquiv`, `PaperLib.Perfectoid.PseudoUniformizerRoots.prod`: transport bijection and binary product construction for compatible pseudouniformizer root systems.

**Main results**

- `PaperLib.Perfectoid.isTopologicallyNilpotent_natCast_prod`: factorwise topological nilpotence of `(p : B × C)` in binary product rings.
- `PaperLib.Perfectoid.uniformTilt.congrHomeomorph_refl`, `PaperLib.Perfectoid.uniformTilt.congrHomeomorph_trans`, `PaperLib.Perfectoid.uniformTilt.congrHomeomorph_symm`: functoriality of `congrHomeomorph`.
- `PaperLib.Perfectoid.uniformTilt.continuous_prodRingEquiv`, `PaperLib.Perfectoid.uniformTilt.continuous_prodRingEquiv_symm`: continuity of the product tilt equivalence and its inverse.
- `PaperLib.Perfectoid.PseudoUniformizerRoots.gauge_mapEquiv`: invariance of the spectral gauge under topological ring isomorphisms of uniform Huber rings.
- `PaperLib.Perfectoid.nontrivial_uniformTilt_prod_and_gauge_padicComplex`: `[Nontrivial]` non-vacuity witness on `ℂ_[p]` and `ℂ_[p] × ℂ_[p]`.

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*


### Distinguished Witt Quotients, Integral Untilts, and Canonical Tilt Recovery

`PaperLib.RingTheory.Perfectoid.Untilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/Untilt.lean) · 36 public theorems · 7 definitions · 664 lines

Fix a prime `p`. For a `(ϖ)`-adically complete perfect `𝔽_p`-algebra `S` and a distinguished Witt vector `ξ ∈ WittVector p S` with `ξ.coeff 0 ∈ (Ideal.span {ϖ}).radical`, set `A := WittVector p S ⧸ Ideal.span {ξ}`. This module formalizes the bidirectional untilt and tilt-recovery equivalence:

1. **Radical principal completeness & `Perfection` quotient ring isomorphism**: `(ϖ)`-adic completeness passes to any `a ∈ (Ideal.span {ϖ}).radical` (`IsAdicComplete.span_singleton_of_mem_radical`), and `Perfection.quotientMulEquiv p I` upgrades in characteristic `p` to `Perfection.modIdealRingEquiv p I`.
2. **Mod-`p` reduction & integral perfectoidness of `W(S) ⧸ (ξ)`**: zeroth Witt coordinates induce `ModP A p ≃+* S ⧸ Ideal.span {ξ.coeff 0}` (`WittVector.IsDistinguished.modPQuotientEquiv`), `(p : A)` is a unit iff `ϖ` is a unit, and `A` is unconditionally integral perfectoid at `p` (`isIntegralPerfectoid_quotient`).
3. **Canonical tilt recovery & Fontaine `θ_A` intertwining**: under `[Fact ¬IsUnit (p : A)]`, `WittVector.IsDistinguished.preTiltQuotientEquiv` gives `S ≃+* PreTilt A p` with `(τ_ξ s).untilt = q_ξ ([s]_p)`, lifting to `wittPreTiltQuotientEquiv` with `θ_A ∘ W(τ_ξ) = q_ξ`, `ker θ_A = (W(τ_ξ) ξ)`, and `W(PreTilt A p) ⧸ ker θ_A ≃+* A`.
4. **Converse reconstruction & nontrivial witness**: for integral perfectoid `B` with `¬IsUnit (p : B)` and `ker θ_B = (η)`, `PreTilt B p` is `(η.coeff 0)`-adically complete, `η` is distinguished, and `W(PreTilt B p) ⧸ (η) ≃+* B`, witnessed nontrivially in mixed characteristic on `PreTilt (powerBoundedSubring ℂ_[p]) p`.

**Main declarations**

- `IsAdicComplete.span_singleton_of_mem_radical`, `Perfection.modIdealRingEquiv`
- `WittVector.IsDistinguished.span_pair_p_eq`, `WittVector.IsDistinguished.map_span_p_teichmuller_coeff_zero`, `WittVector.IsDistinguished.modPQuotientEquiv`, `WittVector.IsDistinguished.isUnit_natCast_quotient_iff`, `WittVector.IsDistinguished.not_isUnit_natCast_quotient_iff`, `WittVector.IsDistinguished.not_isUnit_natCast_quotient`, `WittVector.IsDistinguished.fact_not_isUnit_natCast_quotient`
- `WittVector.IsDistinguished.charP_quotient_coeff_zero`, `WittVector.IsDistinguished.preTiltQuotientEquiv`, `WittVector.IsDistinguished.untilt_preTiltQuotientEquiv`, `WittVector.IsDistinguished.wittPreTiltQuotientEquiv`, `WittVector.IsDistinguished.fontaineTheta_wittPreTiltQuotientEquiv`, `WittVector.IsDistinguished.fontaineTheta_comp_wittPreTiltQuotientEquiv`, `WittVector.IsDistinguished.ker_fontaineTheta_quotient`, `WittVector.IsDistinguished.isIntegralPerfectoid_quotient`, `WittVector.IsDistinguished.quotientKerFontaineThetaQuotientEquiv`
- `TauCeti.Perfectoid.IsIntegralPerfectoid.quotientKerFontaineThetaEquiv`, `TauCeti.Perfectoid.IsIntegralPerfectoid.isAdicComplete_preTilt_of_ker_fontaineTheta_eq_span`, `TauCeti.Perfectoid.IsIntegralPerfectoid.quotientSpanFontaineThetaEquiv`, `TauCeti.Perfectoid.IsIntegralPerfectoid.untilt_converse_of_ker_fontaineTheta_eq_span`, `TauCeti.Perfectoid.exists_nontrivial_untilt_and_preTilt_recovery`

**Literature-linked results**

- *theorem, exact match* — Proves adic completeness along elements in the radical of a principal ideal, proves W(R)/(ξ) is integral perfectoid with ker θ = (ξ) for every distinguished ξ in W(R), proves the converse recovery of S♭-completeness and S ≃ W(S♭)/(ξ), and provides a nontrivial untilt witness. (6 declarations; Bhatt, Morrow & Scholze 2018)

**Sources**: [Bhatt, Morrow & Scholze 2018](https://doi.org/10.1007/s10240-019-00102-z), *Integral p-adic Hodge theory*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*


### Discrete Witt–Tilt Adjunction and Algebraic Idempotence of Perfect `𝔽_p`-Algebras

`PaperLib.RingTheory.Perfectoid.WittTiltAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Perfectoid/WittTiltAdjunction.lean) · 20 public theorems · 8 definitions · 533 lines

Fix a prime `p`. Under standard Lean axioms, this module develops two algebraic pillars on Witt vectors and perfect characteristic-`p` rings:

1. **Discrete Witt–Tilt Adjunction and Full Faithfulness**: for any perfect `𝔽_p`-algebra `A` and any `(p)`-adically complete commutative ring `R` with `¬IsUnit (p : R)`, Fontaine's homomorphism `θ_R` induces a natural bijection `PaperLib.RingTheory.Perfectoid.WittVector.perfRingHomEquiv` (`(WittVector p A →+* R) ≃ (A →+* PreTilt R p)`), and the Witt-vector functor on perfect `𝔽_p`-algebras is fully faithful (`PaperLib.RingTheory.Perfectoid.WittVector.perfWittRingHomEquiv`, `(WittVector p A →+* WittVector p B) ≃ (A →+* B)`).
2. **Algebraic Idempotence of Perfect `𝔽_p`-Algebras**: any ring homomorphism `π : A →+* B` from a perfect `𝔽_p`-algebra to a reduced ring has idempotent kernel `(RingHom.ker π) ^ 2 = RingHom.ker π`; any surjective `A`-algebra `B` is algebraically idempotent (`B ⊗[A] B ≃ₐ[A] B`); and for any perfect `𝔽_p`-algebra `A`, `A ⊗[ZMod p] A` is again a perfect `𝔽_p`-algebra with `A ⊗[A ⊗[ZMod p] A] A ≃+* A`.

**Main definitions**

- `PaperLib.RingTheory.Perfectoid.WittVector.perfRingHomEquiv`: discrete Witt–tilt adjunction `(WittVector p A →+* R) ≃ (A →+* PreTilt R p)`.
- `PaperLib.RingTheory.Perfectoid.WittVector.preTiltWittEquiv`: canonical pretilt recovery `PreTilt (WittVector p B) p ≃+* B`.
- `PaperLib.RingTheory.Perfectoid.WittVector.perfWittRingHomEquiv`: full faithfulness of `WittVector p` on perfect `𝔽_p`-algebras, `(WittVector p A →+* WittVector p B) ≃ (A →+* B)`.
- `PaperLib.RingTheory.Perfectoid.Algebra.TensorProduct.lmulEquivOfSurjective`, `PaperLib.RingTheory.Perfectoid.Algebra.TensorProduct.lmulRingEquivOfSurjective`: algebraic idempotence `B ⊗[A] B ≃ₐ[A] B` and `B ⊗[A] B ≃+* B` for surjective `A`-algebras.
- `PaperLib.RingTheory.Perfectoid.PerfectRing.selfTensorIdempotentEquiv`: canonical ring isomorphism `B ⊗[B ⊗[ZMod p] B] B ≃+* B` for commutative `ZMod p`-algebras.

**Main results**

- `PaperLib.RingTheory.Perfectoid.WittVector.perfRingHomEquiv_symm_def`, `PaperLib.RingTheory.Perfectoid.WittVector.perfRingHomEquiv_symm_apply`, `PaperLib.RingTheory.Perfectoid.WittVector.coeff_zero_perfRingHomEquiv`, `PaperLib.RingTheory.Perfectoid.WittVector.coeff_perfRingHomEquiv`, `PaperLib.RingTheory.Perfectoid.WittVector.untilt_perfRingHomEquiv`, `PaperLib.RingTheory.Perfectoid.WittVector.perfRingHomEquiv_comp_map`, `PaperLib.RingTheory.Perfectoid.WittVector.perfRingHomEquiv_comp_left`: explicit coordinate, untilt, and naturality characterizations of the discrete Witt–tilt adjunction.
- `PaperLib.RingTheory.Perfectoid.WittVector.preTiltWittEquiv_def`, `PaperLib.RingTheory.Perfectoid.WittVector.preTiltWittEquiv_apply`, `PaperLib.RingTheory.Perfectoid.WittVector.coeff_preTiltWittEquiv_symm`, `PaperLib.RingTheory.Perfectoid.WittVector.perfWittRingHomEquiv_symm_def`, `PaperLib.RingTheory.Perfectoid.WittVector.perfWittRingHomEquiv_symm_apply`, `PaperLib.RingTheory.Perfectoid.WittVector.perfWittRingHomEquiv_apply`: explicit evaluation formulas for pretilt recovery and full faithfulness of `WittVector p`.
- `PaperLib.RingTheory.Perfectoid.RingHom.ker_sq_eq_ker_of_perfectRing`: kernel idempotence `(RingHom.ker π) ^ 2 = RingHom.ker π` for ring homomorphisms from perfect `𝔽_p`-algebras to reduced rings.
- `PaperLib.RingTheory.Perfectoid.Algebra.TensorProduct.lmulEquivOfSurjective_def`, `PaperLib.RingTheory.Perfectoid.Algebra.TensorProduct.lmulEquivOfSurjective_tmul`, `PaperLib.RingTheory.Perfectoid.Algebra.TensorProduct.lmulEquivOfSurjective_symm_apply`: characterization lemmas for surjective tensor multiplication equivalences.
- `PaperLib.RingTheory.Perfectoid.PerfectRing.instCharPTensorZMod`, `PaperLib.RingTheory.Perfectoid.PerfectRing.instPerfectRingTensorZMod`, `PaperLib.RingTheory.Perfectoid.PerfectRing.ker_lmul'_sq_eq_ker`: perfection of `A ⊗[ZMod p] A` and idempotence of the diagonal multiplication kernel.

**Literature-linked results**

- *theorem, exact match* — Proves the explicit untilt recovery and naturality of the Witt–tilt adjunction Hom(W(R), S) ≃ Hom(R, S♭), and proves (ker f)² = ker f for ring homomorphisms out of a perfect ring (including the diagonal multiplication kernel). (4 declarations; Bhatt & Scholze 2016)

**Sources**: [Bhatt & Scholze 2016](https://doi.org/10.1007/s00222-016-0710-4), *Projectivity of the Witt vector affine Grassmannian*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Hazewinkel 2009](https://doi.org/10.1016/s1570-7954(08)00207-6), *Witt vectors. Part 1*


