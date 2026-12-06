# Big Cohen Macaulay

Area `PaperLib.RingTheory.BigCohenMacaulay` of DeepMind's PaperLib: 35 modules, 717 public theorems, 183 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgNoetherian` | 1 | Noetherian Property of Algebraic Power Series |
| `AlgPowSer` | 35 | Algebraic Power Series over a Field |
| `AlgWeierstrass` | 7 | Weierstrass Preparation and Division for `AlgPowSer k d` |
| `AlgebraModification` | 31 | Hochster's Algebra Modification and Uniform Almost-Regularity Bounds |
| `Andre` | 103 | André's Direct Summand, Balanced Big Cohen–Macaulay, and Maximal-Depth Theorems |
| `AndreLemma` | 5 | André's Lemma via Bhatt–Scholze Prismatic `δ`-Rings |
| `ArtinApprox` | 7 | Artin Approximation for Algebraic Power Series |
| `ArtinDiv` | 18 | Division, Order-Valuation, and Jacobian Substitution Helpers for Artin Approximation |
| `ArtinJacobian` | 1 | Characteristic-0 Triangular Jacobian Reduction |
| `BartijnStrooker` | 12 | Bartijn–Strooker Balancing Theorem for Big Cohen–Macaulay Modules and Algebras |
| `Basic` | 64 | Depth of Big Cohen–Macaulay Modules, Cohen–Macaulay Local Rings, and Separation Witnesses |
| `CohenDomain` | 5 | Cohen Normalization for Complete Noetherian Local Domains |
| `Consequences` | 35 | Hochster's Monomial Theorem and Homological Direct Summand Consequences |
| `CoordAlg` | 29 | Coordinate Algebras and Polynomial Witness Bridges |
| `CyclicPurity` | 55 | Linearly Split, Universally Module-Injective, and Cyclically Pure Algebras |
| `Defs` | 77 | Big Cohen–Macaulay, Balanced Big Cohen–Macaulay, and Maximal-Depth Modules |
| `DeltaPrism` | 15 | Prismatic `δ`-Ring Equations on Polynomial Rings |
| `DirectSummand` | 37 | Direct Summand and Balanced Big Cohen–Macaulay Base Cases and Sharpness Witnesses |
| `EquicharZeroBcm` | 2 | Balanced Big Cohen–Macaulay Algebras in Equal Characteristic 0 |
| `EquicharZeroDescent` | 1 | Characteristic-0 Artin Descent to Finite Fields |
| `EquicharZeroEncode` | 12 | Polynomial Encoding and Reconstruction for Equal-Characteristic Zero Reduction |
| `FractionTower` | 7 | `p`-Power Fraction Tower and Perfectoid Comparison Map |
| `FrobeniusBcm` | 3 | Equal-Characteristic `p` Big Cohen–Macaulay Algebras |
| `LocalReduction` | 19 | Local, Complete, Monomial, and Equal-Characteristic Reductions for Direct Summand |
| `MixedBcm` | 3 | Balanced Big Cohen–Macaulay Algebras in Mixed Characteristic |
| `MixedConductor` | 8 | Regularity Transfer and Conductor Denominator Bounds in Mixed Characteristic |
| `MixedSplitting` | 3 | Mixed-Characteristic Direct Summand Theorem (André 2018) |
| `ModificationExtract` | 1 | Extracting Finite Modification Witnesses from the Colimit |
| `MonicSplitting` | 4 | Monic Polynomial Splitting and Integral-Closure Denominator Bounds over Perfectoid Rings |
| `Monomial` | 31 | Parameter Quotients, Monomial Colon Capture, and Linearly Split Homological Transfer |
| `PerfectoidTower` | 12 | Perfectoid Tower Construction over Complete Mixed-Characteristic Regular Local Rings |
| `PrismLimit` | 10 | Prismatic Inverse Limit, Perfection, Completion, and Flatness Lifting |
| `PrismStages` | 3 | Nilpotent Basis Lifting and Freeness of Prismatic Stages |
| `ResiduePerfection` | 13 | Residue Field Perfection for Complete Regular Local Rings |
| `SystemOfParameters` | 48 | Systems of Parameters of Local Rings |

### Noetherian Property of Algebraic Power Series

`PaperLib.RingTheory.BigCohenMacaulay.AlgNoetherian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/AlgNoetherian.lean) · 1 public theorems · 0 definitions · 163 lines

Using `AlgWeierstrass.weierstrassDiv_algPowSer`, we prove by induction on `d` that `AlgPowSer k d` is a Noetherian ring whenever `CharZero k`.

**Public declarations** (extracted from source; the module docstring lists none)

`isNoetherianRing_algPowSer`

**Literature-linked results**

- *theorem, exact match* — Proves by induction on d using Weierstrass division that the ring AlgPowSer k d of algebraic formal power series over a characteristic-zero field k is Noetherian. (1 declaration; Artin 1969)

**Sources**: [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*; [Hauser 2017](https://doi.org/10.1090/bull/1579), *The classical Artin approximation theorems*


### Algebraic Power Series over a Field

`PaperLib.RingTheory.BigCohenMacaulay.AlgPowSer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/AlgPowSer.lean) · 35 public theorems · 14 definitions · 1,348 lines

For a field `k` and `d : ℕ`, `AlgPowSer k d` is the `MvPolynomial (Fin d) k`-subalgebra of `MvPowerSeries (Fin d) k` consisting of formal power series that are algebraic over `MvPolynomial (Fin d) k`.

**Public declarations** (extracted from source; the module docstring lists none)

`algPowSer_mul_mem`, `algPowSer_add_mem`, `AlgPowSer`, `mem_algPowSer_iff`, `mem_algPowSer_of_isAlgebraic_root`, `inv_mem_algPowSer_unit`, `inv_mem_algPowSer`, `algConst`, `algConst_surjective`, `isUnit_algPowSer_iff`, `maximalIdeal_algPowSer_eq`, `algPowSer_mem_maximalIdeal_iff`, `algX`, `coe_algX`, `shiftPS`, `shiftPS_X`, `shiftPS_C`, `finSuccEquiv_shiftPS`, `shiftPS_mem_algPowSer`, `algShift`, `coe_algShift`, `algShift_algX`, `evZeroPS`, `evZeroPS_X_zero`, `evZeroPS_X_succ`, `evZeroPS_C`, `evZeroPS_shiftPS`, `evZeroPS_mem_algPowSer`, `algEvZero`, `coe_algEvZero`, `algEvZero_algShift`, `algEvZero_algX_zero`, `algEvZero_algX_succ`, `shearFamily`, `constantCoeff_shearFamily`, `hasSubst_shearFamily`, `shearPS`, `shearPS_apply`, `shearPS_symm_apply`, `shearPS_mem_algPowSer` …

**Literature-linked results**

- *theorem, exact match* — Proves AlgPowSer k d is closed under algebraic roots and unit inversion, identifies its maximal ideal with (X₀, …, X_{d-1}) and its m-adic filtration with the formal power series filtration, and proves existence of a coordinate shear making any nonzero series X₀-regular. (6 declarations; Artin 1969)

**Sources**: [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*; [Popescu 2000](https://doi.org/10.1016/s1570-7954(00)80031-5), *Artin approximation*


### Weierstrass Preparation and Division for `AlgPowSer k d`

`PaperLib.RingTheory.BigCohenMacaulay.AlgWeierstrass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/AlgWeierstrass.lean) · 7 public theorems · 5 definitions · 1,411 lines

This file proves monic-factor closure, the Weierstrass preparation theorem, and the Weierstrass division theorem (in characteristic `0`) for the ring `AlgPowSer k d` of algebraic formal power series over a field `k`.

**Main results**

- `BigCohenMacaulay.monic_dvd_mem_algPowSer`: monic divisors in `(MvPowerSeries (Fin d) k)[X]` of monic polynomials in `(AlgPowSer k d)[X]` have coefficients in `AlgPowSer k d`.
- `BigCohenMacaulay.weierstrassPrep_algPowSer`: Weierstrass preparation for `AlgPowSer k (d + 1)`.
- `BigCohenMacaulay.weierstrassDiv_algPowSer`: Weierstrass division for `AlgPowSer k (d + 1)` in characteristic `0`.

**Literature-linked results**

- *theorem, exact match* — Proves that monic divisors of algebraic power series remain algebraic and establishes the full Weierstrass preparation and Weierstrass division theorems inside AlgPowSer k d. (3 declarations; Artin 1969)

**Sources**: [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*; [Hauser 2017](https://doi.org/10.1090/bull/1579), *The classical Artin approximation theorems*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Hochster's Algebra Modification and Uniform Almost-Regularity Bounds

`PaperLib.RingTheory.BigCohenMacaulay.AlgebraModification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/AlgebraModification.lean) · 31 public theorems · 23 definitions · 1,252 lines

Given a commutative ring `R`, a list `x : List R`, and an `R`-algebra `B₀`, this file constructs Hochster's iterated algebra modification `ColimMod R x B₀` in the same universe as `B₀`, proves that `x` is weakly regular on `ColimMod R x B₀`, defines finite triangular modification witnesses (`ModWitness`), and establishes the uniform weighted-degree denominator bound (`ModWitness.pow_mem_of_almostRegular`).

**Main declarations**

- `BadRel`: a syzygy witness `x[idx] * elem = ∑ j < idx, x[j] * coeffs j` in an `R`-algebra `B`.
- `AllMod`, `IterModRing`, `ColimMod`: simultaneous one-step and colimit algebra modifications.
- `isWeaklyRegular_colimMod`: `x` is weakly regular on `ColimMod R x B₀`.
- `ModWitness`, `ModWitness.witnessWeight`: finite triangular modification witness and its combinatorial weight depending only on the witness polynomials.
- `ModWitness.pow_mem_of_almostRegular`: if `(B₀, δ)` is `x`-almost regular, then `δ ^ witnessWeight w ∈ (Ideal.ofList x • ⊤ : Submodule R B₀)`.
- `ModWitness.one_mem_of_isWeaklyRegular`: pushes a finite `ModWitness` into any weakly `x`-regular `B₀`-algebra `C`.

**Literature-linked results**

- *theorem, exact match* — Proves that the parameter list x is weakly regular on the colimit modification algebra ColimMod and proves the uniform weighted-degree bound showing c^{witnessWeight} ∈ (x) when a finite ModWitness exists over an almost-regular algebra. (4 declarations; André 2017)

**Sources**: [Hochster 1975](https://doi.org/10.1090/cbms/024), *Topics in the Homological Theory of Modules over Commutative Rings*; [Hochster & Huneke 1992](https://doi.org/10.2307/2946563), *Infinite Integral Extensions and big Cohen--Macaulay Algebras*; [André 2017](https://doi.org/10.1007/s10240-017-0097-9), *La conjecture du facteur direct*


### André's Direct Summand, Balanced Big Cohen–Macaulay, and Maximal-Depth Theorems

`PaperLib.RingTheory.BigCohenMacaulay.Andre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/Andre.lean) · 103 public theorems · 7 definitions · 1,207 lines

This module formulates and records the canonical mixed-characteristic ring- and module-theoretic theorems established by Yves André (2018) and Bhargav Bhatt (2018), develops their witness extraction, purity, splinter, ideal-contraction, and completion/quotient reduction APIs, and proves unconditional (under standard Lean axioms) satisfaction theorems over Cohen–Macaulay local rings, regular local rings, fields, Artinian local rings, discrete valuation rings, and concrete `[Nontrivial]` carriers:

1. **Direct Summand Theorem** (`IsRegularRing.isLinearlySplit_of_finite`, `AndreDirectSummandTheorem.{u}`): for every commutative regular ring `R` and every module-finite commutative `R`-algebra `S` with injective structure homomorphism `algebraMap R S`, `S` is `R`-linearly split (`Algebra.IsLinearlySplit R S`); in particular every commutative regular ring is a splinter (`IsRegularRing.isSplinter`).
2. **Balanced Big Cohen–Macaulay Algebra Existence Theorem** (`IsLocalRing.exists_balancedBigCohenMacaulay_algebra_of_isAdicComplete_of_isDomain`, `IsLocalRing.exists_balancedBigCohenMacaulay_algebra`, `AndreBalancedBigCohenMacaulayTheorem.{u}`): every complete Noetherian local integral domain `(R, 𝔪)` admits a commutative balanced big Cohen–Macaulay `R`-algebra `B` in the same universe; passing to the `𝔪`-adic completion `R̂` and quotienting by a prime `P ⊂ R̂` of maximal quotient dimension `dim (R̂ ⧸ P) = dim R̂ = dim R` extends existence unconditionally to every commutative Noetherian local ring `R`.
3. **Maximal-Depth Module Theorem** (`AndreMaximalDepthModuleTheorem.{u}`, `IsLocalRing.exists_hasMaximalDepth`): every commutative Noetherian local ring `R : Type u` admits an `R`-module `H : Type u` of maximal homological depth `depth_R(H) = ringKrullDim R` (`Module.HasMaximalDepth R H`).

**Main declarations**

- `AndreDirectSummandTheorem`, `andreDirectSummandTheorem_iff`, `andreDirectSummandTheorem_iff_exists_retraction`, `andreDirectSummandTheorem_iff_forall_algebraMap`, `andreDirectSummandTheorem_iff_exists_apply_one_eq_one`: universal Direct Summand Property and explicit retraction characterizations.
- `AndreBalancedBigCohenMacaulayTheorem`, `andreBalancedBigCohenMacaulayTheorem_iff`, `AndreMaximalDepthModuleTheorem`, `andreMaximalDepthModuleTheorem_iff`: universal Balanced Big Cohen–Macaulay and Maximal-Depth Module Properties over Noetherian local rings.
- `AndreDirectSummandTheorem.isLinearlySplit`, `AndreDirectSummandTheorem.retraction`, `AndreDirectSummandTheorem.isPure`, `AndreDirectSummandTheorem.tensorRetraction`, `AndreDirectSummandTheorem.tmul_one_injective`, `AndreDirectSummandTheorem.isCyclicallyPure_algebraMap`, `AndreDirectSummandTheorem.comap_map_algebraMap_eq`, `AndreDirectSummandTheorem.map_algebraMap_ne_top`, `AndreDirectSummandTheorem.algebraMap_mem_map_iff`, `AndreDirectSummandTheorem.algebraMap_notMem_map`: chosen `R`-linear retractions, split scalar-extension purity in arbitrary module universes, cyclic purity, and ideal contraction under `AndreDirectSummandTheorem`.
- `AndreBalancedBigCohenMacaulayTheorem.andreMaximalDepthModuleTheorem`, `AndreBalancedBigCohenMacaulayTheorem.bigCMModule`, `AndreBalancedBigCohenMacaulayTheorem.instAddCommGroupBigCMModule`, `AndreBalancedBigCohenMacaulayTheorem.instModuleBigCMModule`, `AndreBalancedBigCohenMacaulayTheorem.bigCMModule_spec`, `AndreBalancedBigCohenMacaulayTheorem.isBalancedBigCohenMacaulay_bigCMModule`, `AndreBalancedBigCohenMacaulayTheorem.hasMaximalDepth_bigCMModule`, `AndreBalancedBigCohenMacaulayTheorem.depth_bigCMModule_eq_ringKrullDim`, `AndreBalancedBigCohenMacaulayTheorem.depth_bigCMModule_lt_top`, `AndreBalancedBigCohenMacaulayTheorem.depth_bigCMModule_eq_of_ringKrullDim_eq_natCast`, `AndreBalancedBigCohenMacaulayTheorem.isRegular_bigCMModule_of_isListSystemOfParameters`, `AndreBalancedBigCohenMacaulayTheorem.isRegular_bigCMModule_of_isSystemOfParameters`: implication to `AndreMaximalDepthModuleTheorem`, chosen balanced big Cohen–Macaulay witness carrier, module instances, and homological/parameter-sequence elimination API.
- `AndreMaximalDepthModuleTheorem.maximalDepthModule`, `AndreMaximalDepthModuleTheorem.instAddCommGroupMaximalDepthModule`, `AndreMaximalDepthModuleTheorem.instModuleMaximalDepthModule`, `AndreMaximalDepthModuleTheorem.maximalDepthModule_spec`, `AndreMaximalDepthModuleTheorem.hasMaximalDepth_maximalDepthModule`, `AndreMaximalDepthModuleTheorem.nontrivial_maximalDepthModule`, `AndreMaximalDepthModuleTheorem.depth_maximalDepthModule_eq_ringKrullDim`, `AndreMaximalDepthModuleTheorem.depth_maximalDepthModule_lt_top`, `AndreMaximalDepthModuleTheorem.depth_maximalDepthModule_eq_of_ringKrullDim_eq_natCast`: chosen maximal-depth witness carrier, module instances, and homological elimination API.
- `Module.IsCohenMacaulay.exists_isBalancedBigCohenMacaulay_self`, `Module.IsCohenMacaulay.exists_hasMaximalDepth_self`, `TauCeti.Ring.IsCohenMacaulay.exists_isBalancedBigCohenMacaulay`, `TauCeti.Ring.IsCohenMacaulay.exists_hasMaximalDepth`, `IsRegularLocalRing.exists_isBalancedBigCohenMacaulay`, `IsRegularLocalRing.exists_hasMaximalDepth`, `Field.exists_isBalancedBigCohenMacaulay`, `Field.exists_hasMaximalDepth`, `IsArtinianRing.exists_isBalancedBigCohenMacaulay`, `IsArtinianRing.exists_hasMaximalDepth`, `IsDiscreteValuationRing.exists_isBalancedBigCohenMacaulay`, `IsDiscreteValuationRing.exists_hasMaximalDepth`, `ZMod.exists_isBalancedBigCohenMacaulay_four`, `ZMod.exists_hasMaximalDepth_four`, `Localization.AtPrime.exists_isBalancedBigCohenMacaulay_two_int`, `Localization.AtPrime.exists_hasMaximalDepth_two_int`, `Field.isPure_of_injective`, `Field.isCyclicallyPure_algebraMap_of_injective`, `IsLocalRing.isPure_of_free`, `IsLocalRing.isCyclicallyPure_algebraMap_of_free`, `IsLocalRing.isPure_of_free_of_finite`, `IsLocalRing.isCyclicallyPure_algebraMap_of_free_of_finite`, `IsRegularLocalRing.isPure_of_isCohenMacaulay`, `IsRegularLocalRing.isCyclicallyPure_algebraMap_of_isCohenMacaulay`, `Rat.isLinearlySplit_prod`, `ZMod.not_isLinearlySplit_int_two`: unconditional (Lean with standard axioms) satisfaction cases and concrete `[Nontrivial]` witnesses.
- `Module.IsBalancedBigCohenMacaulay.of_map_maximalIdeal_eq_of_ringKrullDim_eq`, `IsLocalRing.exists_prime_ringKrullDim_quotient_eq`, `IsLocalRing.isAdicComplete_quotient_of_isAdicComplete`: proved under standard Lean axioms, local-homomorphism restriction, maximal-dimension prime quotient, and quotient completeness reduction lemmas.
- `IsRegularRing.isLinearlySplit_of_finite`, `IsLocalRing.exists_balancedBigCohenMacaulay_algebra_of_isAdicComplete_of_isDomain`: canonical `megatheorem` declarations for André's Direct Summand Theorem and Balanced Big Cohen–Macaulay Algebra Existence Theorem for complete Noetherian local domains.
- `andreDirectSummandTheorem`, `IsRegularRing.isSplinter`, `IsRegularRing.exists_retraction_of_finite`, `IsRegularRing.isPure_of_finite`, `IsRegularRing.tmul_one_injective_of_finite`, `IsRegularRing.isCyclicallyPure_algebraMap_of_finite`, `IsRegularRing.comap_map_algebraMap_eq_of_finite`, `IsRegularRing.map_algebraMap_ne_top_of_finite`, `IsRegularRing.algebraMap_mem_map_iff_of_finite`, `IsRegularLocalRing.isLinearlySplit_of_finite`, `IsRegularLocalRing.isPure_of_finite`, `IsRegularLocalRing.isCyclicallyPure_algebraMap_of_finite`, `IsLocalRing.exists_balancedBigCohenMacaulay_algebra`, `andreBalancedBigCohenMacaulayTheorem`, `andreMaximalDepthModuleTheorem`, `IsLocalRing.exists_isBalancedBigCohenMacaulay`, `IsLocalRing.exists_hasMaximalDepth`, `IsLocalRing.exists_isBigCohenMacaulay_algebra`, `IsLocalRing.exists_isRegular_algebra_of_isSystemOfParameters`: proved `@[megatheorem_corollary]` consequences of André's theorems.

**Literature-linked results**

- *theorem, exact match* — Proves André's Direct Summand Theorem (every module-finite extension of a regular ring splits linearly, so regular rings are splinters and maps are pure / cyclically pure) and existence of balanced big Cohen–Macaulay algebras and maximal-depth modules over every Noetherian local ring. (11 declarations; André 2017)

**Sources**: [André 2017](https://doi.org/10.1007/s10240-017-0097-9), *La conjecture du facteur direct*; [Bhatt 2017](https://doi.org/10.1007/s00222-017-0768-7), *On the direct summand conjecture and its derived variant*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### André's Lemma via Bhatt–Scholze Prismatic `δ`-Rings

`PaperLib.RingTheory.BigCohenMacaulay.AndreLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/AndreLemma.lean) · 5 public theorems · 0 definitions · 848 lines

This module proves André's Lemma in the form needed for the Direct Summand Theorem: for every nontrivial `p`-torsion-free integral perfectoid ring `A` and every element `g ∈ A`, there exists a nontrivial `p`-torsion-free integral perfectoid `A`-algebra `A'` that is `p`-completely faithfully flat over `A` (`A' ⧸ (p ^ N)` faithfully flat over `A ⧸ (p ^ N)` for every `N`), has functorial tilting `PreTilt A p →+* PreTilt A' p`, and contains a lift `g_tilt : PreTilt A' p` with `g_tilt.untilt = algebraMap A A' g`.

**Main declarations**

- `DirectSummand.isSMulRegular_coeff_zero_of_ker_fontaineTheta`: regularity of `ξ.coeff 0` in `PreTilt A p`.
- `DirectSummand.faithfullyFlat_of_ringEquiv`: transport of faithful flatness along ring equivalences.
- `DirectSummand.faithfullyFlat_of_free_nonempty`: faithful flatness of a free algebra with nonempty basis.
- `DirectSummand.exists_perfectoid_of_prismBase`: general perfection-completion-untilt builder from a mod-`ξ₀` faithfully flat characteristic-`p` algebra.
- `DirectSummand.exists_perfectoid_roots_of_mem`: André's Lemma with `p`-completely faithfully flat integral perfectoid extension.

**Literature-linked results**

- *theorem, exact match* — Proves Fontaine-θ kernel regularity, constructs the perfectoid quotient from a prism base, and proves André's Lemma: every element g of a nontrivial p-torsion-free integral perfectoid ring A acquires compatible p-power roots in a nontrivial p-torsion-free p-completely faithfully flat integral perfectoid A-algebra A'. (3 declarations; Bhatt & Scholze 2022)

**Sources**: [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [André 2017](https://doi.org/10.1007/s10240-017-0096-x), *Le lemme d’Abhyankar perfectoide*


### Artin Approximation for Algebraic Power Series

`PaperLib.RingTheory.BigCohenMacaulay.ArtinApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/ArtinApprox.lean) · 7 public theorems · 8 definitions · 1,486 lines

This file proves the Artin approximation theorem for `AlgPowSer k d` when `CharZero k`: any formal power series solution `y : Fin n → MvPowerSeries (Fin d) k` to a finite system of polynomial equations `F : Fin m → MvPolynomial (Fin n) (MvPolynomial (Fin d) k)` can be approximated arbitrarily closely in the `maximalIdeal`-adic topology by an algebraic power series solution `a : Fin n → AlgPowSer k d`.

**Public declarations** (extracted from source; the module docstring lists none)

`shearPolyAlg`, `shearPolyHom`, `shearPolyHom_symm`, `shearPS_coe_mvPolynomial`, `algShear_symm_algebraMap`, `shearPS_symm_mem_maximalIdeal_pow`, `eval₂_shearPS`, `eval₂_algShear_symm`, `exists_algPowSer_eval_eq_zero_of_mvPowerSeries`

**Literature-linked results**

- *theorem, exact match* — Proves that every formal power series solution y ∈ k⟦X₀, …, X_{d-1}⟧^n to a finite system of polynomial equations over k[X₀, …, X_{d-1}] (char k = 0) can be approximated modulo m^c for any c by an algebraic power series solution a ∈ (AlgPowSer k d)^n. (1 declaration; Artin 1969)

**Sources**: [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*; [Popescu 2000](https://doi.org/10.1016/s1570-7954(00)80031-5), *Artin approximation*; [Hauser 2017](https://doi.org/10.1090/bull/1579), *The classical Artin approximation theorems*


### Division, Order-Valuation, and Jacobian Substitution Helpers for Artin Approximation

`PaperLib.RingTheory.BigCohenMacaulay.ArtinDiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/ArtinDiv.lean) · 18 public theorems · 1 definitions · 531 lines

This file provides truncation, ideal-power evaluation congruences, total-degree order cancellation in `MvPowerSeries`, Weierstrass quotient-remainder helpers over `MvPowerSeries`, and lower-triangular square restriction lemmas for `TauCeti.jacobiMatrixAt`.

**Public declarations** (extracted from source; the module docstring lists none)

`sub_truncTotal_mem_maximalIdeal_pow_mvPowerSeries`, `sub_truncTotal_mem_maximalIdeal_pow_algPowSer`, `mem_maximalIdeal_pow_mvPowerSeries_iff_truncTotal`, `mem_maximalIdeal_pow_mvPowerSeries_iff_coeff`, `exists_notMem_maximalIdeal_pow_of_ne_zero`, `mem_maximalIdeal_pow_of_mul_mem_mvPowerSeries`, `eval₂_sub_eval₂_mem_of_sub_mem`, `algShift_mem_maximalIdeal_pow`, `shiftPS_mem_maximalIdeal_pow`, `evalX0Alg_map_finSuccEquiv`, `polynomial_dvd_of_coe_dvd_powerSeries`, `eq_zero_of_degree_lt_of_distinguished_dvd`, `restrictVarsHom`, `restrictVarsHom_C`, `restrictVarsHom_X_apply`, `restrictVarsHom_X_of_notMem`, `eval_restrictVarsHom`, `pderiv_restrictVarsHom`, `det_jacobiMatrixAt_restrictVarsHom`

**Literature-linked results**

- *theorem, exact match* — Proves m-adic truncation membership criteria, polynomial evaluation congruence modulo m^c, polynomial divisibility descent from formal power series, vanishing of low-degree multiples of distinguished polynomials, and invariance of restricted Jacobian determinants. (5 declarations; Artin 1969)

**Sources**: [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*; [Hauser 2017](https://doi.org/10.1090/bull/1579), *The classical Artin approximation theorems*


### Characteristic-0 Triangular Jacobian Reduction

`PaperLib.RingTheory.BigCohenMacaulay.ArtinJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/ArtinJacobian.lean) · 1 public theorems · 0 definitions · 965 lines

Given an injective ring homomorphism `val : R₀ →+* B` from a characteristic-`0` Noetherian integral domain `R₀` to an integral domain `B`, and a point `y : Fin n → B`, let `P = RingHom.ker (MvPolynomial.eval₂Hom val y)`. By extracting a maximal algebraically independent subset of variables over `FractionRing R₀` and successively taking minimal polynomials, we produce a lower-triangular system `h : Fin r → MvPolynomial (Fin n) R₀` inside `P` with nonvanishing diagonal Jacobian entries modulo `P` that generates `P` up to a single multiplier `s ∉ P`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_triangular_jacobian_of_prime`

**Literature-linked results**

- *theorem, exact match* — Extracts a maximal algebraically independent subset of variables and successive minimal polynomials over FractionRing R₀ to yield a lower-triangular system h with non-vanishing Jacobian determinant at y. (1 declaration; Artin 1969)

**Sources**: [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Bartijn–Strooker Balancing Theorem for Big Cohen–Macaulay Modules and Algebras

`PaperLib.RingTheory.BigCohenMacaulay.BartijnStrooker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/BartijnStrooker.lean) · 12 public theorems · 6 definitions · 1,491 lines

Let `(R, 𝔪)` be a commutative Noetherian local ring, `M` an arbitrary (not necessarily finitely generated) big Cohen–Macaulay `R`-module with respect to a list system of parameters `x : List R`. This file proves the **Bartijn–Strooker balancing theorem**:

- If `M` is `𝔪`-adically complete (`IsAdicComplete (IsLocalRing.maximalIdeal R) M`), then `M` is *balanced big Cohen–Macaulay* (`Module.IsBalancedBigCohenMacaulay R M`): every list system of parameters of `R` is an `M`-regular sequence.
- For any commutative `R`-algebra `B₀ : Type u` that is big Cohen–Macaulay with respect to some system of parameters `x`, its `𝔪`-adic completion `B := AdicCompletion ((IsLocalRing.maximalIdeal R).map (algebraMap R B₀)) B₀ : Type u` is a commutative `R`-algebra that is balanced big Cohen–Macaulay over `R`.

**Public declarations** (extracted from source; the module docstring lists none)

`isHausdorff_iff_of_le_of_pow_le`, `isPrecomplete_iff_of_le_of_pow_le`, `isAdicComplete_iff_of_le_of_pow_le`, `adicCompletionEquivOfLePowLe`, `adicCompletionEquivOfLePowLe_apply_val`, `smul_mem_pow_smul_top_of_isWeaklyRegular`, `adicCompletionQuotSMulTopEquiv`, `quotSMulTopAdicCompletionEquiv`, `isWeaklyRegular_adicCompletion`, `isRegular_adicCompletion`, `quotSMulTop_isAdicComplete_of_ann`, `isWeaklyRegular_swap_of_isHausdorff`, `isRegular_perm_of_isAdicComplete`, `isBalancedBigCohenMacaulay_of_isAdicComplete`, `adicCompletion_isBalancedBigCohenMacaulay`

**Literature-linked results**

- *theorem, exact match* — Proves that parameter regularity survives m-adic completion, that adjacent weakly regular elements swap in m-adically Hausdorff modules, that every m-adically complete big Cohen–Macaulay module is balanced, and that the m-adic completion of any big Cohen–Macaulay module is balanced. (5 declarations; Bartijn & Strooker 1983)

**Sources**: [Bartijn & Strooker 1983](https://doi.org/10.1007/bfb0098932), *Modifications monomiales*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Sharp 1981](https://doi.org/10.1017/s0305004100058680), *Cohen–Macaulay properties for balanced big Cohen–Macaulay modules*


### Depth of Big Cohen–Macaulay Modules, Cohen–Macaulay Local Rings, and Separation Witnesses

`PaperLib.RingTheory.BigCohenMacaulay.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/Basic.lean) · 64 public theorems · 1 definitions · 766 lines

Let `(R, 𝔪)` be a commutative local ring and `M` an arbitrary (not necessarily finitely generated) `R`-module. Because scalar multiplication by `r ∈ 𝔪` annihilates the residue module `R ⧸ 𝔪`, the homological `Ext`-based depth `IsLocalRing.depth` shifts unconditionally along any `M`-regular element `r ∈ 𝔪` (`IsLocalRing.depth_quotSMulTop_add_one_eq_depth`) and, by induction, along any weakly `M`-regular sequence in `𝔪` (`RingTheory.Sequence.IsWeaklyRegular.depth_quot_ofList_smul_add_length`) without any Noetherian or finite-generation assumption.

**Main declarations**

- `IsLocalRing.ext_comp_smul_id_eq_zero_of_mem_maximalIdeal`, `IsLocalRing.depth_quotSMulTop_add_one_eq_depth`, `RingTheory.Sequence.IsWeaklyRegular.depth_quot_ofList_smul_add_length`, `RingTheory.Sequence.IsRegular.depth_quot_ofList_smul_add_length`: unrestricted homological depth shift for arbitrary modules over arbitrary commutative local rings.
- `Module.IsBigCohenMacaulay.maximalIdeal_mem_associatedPrimes_quot_ofList_smul`, `Module.IsBigCohenMacaulay.depth_quot_ofList_smul_eq_zero`, `Module.IsBigCohenMacaulay.depth_eq_length`, `Module.IsBigCohenMacaulay.hasMaximalDepth`, `Module.IsBalancedBigCohenMacaulay.hasMaximalDepth`: maximal depth of arbitrary big and balanced big Cohen–Macaulay modules.
- `Module.IsCohenMacaulay.isBigCohenMacaulay_of_supportDim_eq`, `Module.IsCohenMacaulay.isBalancedBigCohenMacaulay_of_supportDim_eq`, `Module.HasMaximalDepth.supportDim_eq_ringKrullDim`, `Module.HasMaximalDepth.isCohenMacaulay`, `Module.finite_bigCohenMacaulay_tfae`, `Module.isBalancedBigCohenMacaulay_iff_hasMaximalDepth_of_finite`, `Module.exists_isBigCohenMacaulay_iff_hasMaximalDepth_of_finite`, `Module.isBalancedBigCohenMacaulay_iff_isCohenMacaulay_and_supportDim_eq`: equivalence with classical maximal Cohen–Macaulay modules for finitely generated modules.
- `IsRegularLocalRing.free_of_hasMaximalDepth`, `IsRegularLocalRing.nontrivial_and_free_of_hasMaximalDepth`, `IsRegularLocalRing.free_of_isBalancedBigCohenMacaulay`, `IsRegularLocalRing.nontrivial_and_free_of_isBalancedBigCohenMacaulay`: freeness of finitely generated maximal-depth and balanced big Cohen–Macaulay modules over regular local rings.
- `IsLocalRing.isCohenMacaulay_self_bigCohenMacaulay_tfae`, `IsLocalRing.isCohenMacaulay_bigCohenMacaulay_tfae`, `IsRegularLocalRing.isBalancedBigCohenMacaulay_self`, `IsArtinianRing.isBalancedBigCohenMacaulay_self`, `IsLocalRing.isBalancedBigCohenMacaulay_self_of_isDomain_of_krullDimLE_one`, `IsDiscreteValuationRing.isBalancedBigCohenMacaulay_self`: Cohen–Macaulay local ring equivalences and unconditional ring classes.
- `ZMod.isBalancedBigCohenMacaulay_four`, `ZMod.hasMaximalDepth_four`, `IsLocalRing.depth_quotient_maximalIdeal_eq_zero`, `IsLocalRing.depth_residueField_eq_zero`, `IsLocalRing.not_isBalancedBigCohenMacaulay_residueField_of_ringKrullDim_pos`, `TrivSqZeroExt.not_hasMaximalDepth_self`, `TrivSqZeroExt.not_isBalancedBigCohenMacaulay_self`, `TrivSqZeroExt.ringKrullDim_quotient_maximalIdeal_two_int`, `TrivSqZeroExt.depth_quotient_maximalIdeal_two_int`, `TrivSqZeroExt.not_isBalancedBigCohenMacaulay_quotient_maximalIdeal_two_int`: concrete positive and negative separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves unconditional Ext-depth shifting along regular elements/sequences, shows every big Cohen–Macaulay module has maximal depth equal to Krull dimension, establishes the TFAE equivalence for finitely generated modules, deduces freeness over regular local rings, and gives positive-dimension residue-field and trivial-square-zero separation witnesses. (9 declarations; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Cohen Normalization for Complete Noetherian Local Domains

`PaperLib.RingTheory.BigCohenMacaulay.CohenDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/CohenDomain.lean) · 5 public theorems · 0 definitions · 633 lines

This file proves the Noether-normalization / Cohen-structure embedding for complete Noetherian local domains:

- In equal characteristic (when `R` contains a field `K`), any system of parameters `x : Fin d → R` together with a coefficient field `s : ResidueField R →+* R` induces an injective, module-finite ring homomorphism `MvPowerSeries (Fin d) (ResidueField R) →+* R`.
- In mixed characteristic `(0, p)` with perfect residue field `k = ResidueField R`, `(p : R)` extends to a system of parameters `Fin.cons (p : R) x` (`x : Fin d → R`) and together with a Witt vector lift `s : WittVector p k →+* R` induces an injective, module-finite ring homomorphism `MvPowerSeries (Fin d) (WittVector p k) →+* R`.

**Public declarations** (extracted from source; the module docstring lists none)

`ringKrullDim_mvPowerSeries_fin`, `exists_ringHom_mvPowerSeries_of_isAdicComplete`, `moduleFinite_mvPowerSeries_of_eval_of_radical_eq_maximalIdeal`, `exists_injective_moduleFinite_mvPowerSeries_of_isSystemOfParameters`, `exists_injective_moduleFinite_wittMvPowerSeries`

**Literature-linked results**

- *theorem, exact match* — Proves dim k⟦X₀, …, X_{d-1}⟧ = d, constructs continuous power-series homomorphisms into m-adically complete rings, proves module-finiteness when the parameter ideal is m-primary, and establishes injective module-finite Cohen normalization in both equal characteristic and mixed characteristic (0, p) via Witt vectors. (5 declarations; Cohen 1946)

**Sources**: [Cohen 1946](https://doi.org/10.1090/s0002-9947-1946-0016094-3), *On the Structure and Ideal Theory of Complete Local Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Hochster's Monomial Theorem and Homological Direct Summand Consequences

`PaperLib.RingTheory.BigCohenMacaulay.Consequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/Consequences.lean) · 35 public theorems · 0 definitions · 465 lines

This module derives the unconditional `@[megatheorem_corollary]` consequences of Yves André's Direct Summand Theorem (`IsRegularRing.isLinearlySplit_of_finite`) and Balanced Big Cohen–Macaulay Algebra Existence Theorem (`IsLocalRing.exists_balancedBigCohenMacaulay_algebra`) by combining the canonical megatheorems in `PaperLib.RingTheory.BigCohenMacaulay.Andre` with the (Lean with standard axioms) colon-capture, domain torsion-freeness, `ULift` invariance, quotient/socle, regular-sequence descent, and homological transfer machinery in `PaperLib.RingTheory.BigCohenMacaulay.Monomial`, `PaperLib.RingTheory.Flat.Splinter`, and `PaperLib.RingTheory.CohenMacaulay.MiracleFlatness`:

1. **Hochster's Monomial Theorem (André 2018)**: over every commutative Noetherian local ring `R`, every list or tuple system of parameters satisfies `x.prod ^ t ∉ Ideal.ofList (x.map (· ^ (t + 1)))` (`IsLocalRing.prod_pow_notMem_ofList_map_pow_succ`, `IsLocalRing.finset_prod_pow_notMem_span_range_pow_succ`); over a regular local ring `R` and any injective module-finite commutative `R`-algebra `S`, the image of `(∏ i, s i) ^ t` remains outside the extended parameter-power ideal (`IsRegularLocalRing.algebraMap_prod_pow_notMem_map_ofList_pow_succ_of_finite`, `IsRegularLocalRing.algebraMap_finset_prod_pow_notMem_map_span_pow_succ_of_finite`).
2. **Injective, maximal-depth, and universe-polymorphic balanced big Cohen–Macaulay algebras and modules**: every commutative Noetherian local integral domain (not assumed complete) admits a torsion-free balanced big Cohen–Macaulay commutative algebra with injective structure homomorphism (`IsLocalRing.exists_injective_balancedBigCohenMacaulay_algebra_of_isDomain`); arbitrary Noetherian local rings admit balanced big Cohen–Macaulay algebras of maximal depth (`IsLocalRing.exists_balancedBigCohenMacaulay_algebra_and_hasMaximalDepth`), universe-lifted balanced big Cohen–Macaulay algebras and modules and maximal-depth modules (`IsLocalRing.exists_balancedBigCohenMacaulay_algebra_ulift`, `IsLocalRing.exists_isBalancedBigCohenMacaulay_ulift`, `IsLocalRing.exists_hasMaximalDepth_ulift`), and module witnesses for any prescribed list system of parameters (`IsLocalRing.exists_isBigCohenMacaulay_module`, `IsLocalRing.exists_isRegular_module_of_isListSystemOfParameters`).
3. **Full unconditional Direct Summand, purity, contraction, quotient/socle, regular-sequence descent, local cohomology, `Ext`, and depth transfer**: over any commutative regular ring `R` and injective module-finite commutative `R`-algebra `S`, we derive tensor retractions, left- and right-tensor injectivity, surjectivity of ideal contraction and injectivity of ideal extension, quotient and ideal-socle injectivity, regular-sequence descent, split monomorphisms on `Algebra.linearMap R S` and local cohomology `localCohomology I i`, injectivity on `CategoryTheory.Abelian.extFunctorObj N n`, universe-polymorphic ideal-depth bounds `I.depth (ModuleCat.of R S) ≤ I.depth (ModuleCat.of R R)`, and the full suite of regular local ring specializations including `IsRegularLocalRing.isSplinter`, `IsRegularLocalRing.depth_le_ringKrullDim_of_finite`, and `IsRegularLocalRing.localCohomology_maximalIdeal_map_injective_of_finite`.

**Main declarations**

- `IsLocalRing.prod_pow_notMem_ofList_map_pow_succ`, `IsLocalRing.finset_prod_pow_notMem_span_range_pow_succ`, `IsRegularLocalRing.algebraMap_prod_pow_notMem_map_ofList_pow_succ_of_finite`, `IsRegularLocalRing.algebraMap_finset_prod_pow_notMem_map_span_pow_succ_of_finite`: Hochster's Monomial Theorem over arbitrary Noetherian local rings and injective module-finite extensions of regular local rings.
- `IsLocalRing.exists_injective_balancedBigCohenMacaulay_algebra_of_isDomain`, `IsLocalRing.exists_balancedBigCohenMacaulay_algebra_and_hasMaximalDepth`, `IsLocalRing.exists_balancedBigCohenMacaulay_algebra_ulift`, `IsLocalRing.exists_isBalancedBigCohenMacaulay_ulift`, `IsLocalRing.exists_hasMaximalDepth_ulift`, `IsLocalRing.exists_isBigCohenMacaulay_module`, `IsLocalRing.exists_isRegular_module_of_isListSystemOfParameters`: injective domain, maximal-depth, universe-polymorphic, and parameter-sequence big Cohen–Macaulay existence corollaries.
- `IsRegularRing.algebraMap_notMem_map_of_finite`, `IsRegularRing.exists_tensorRetraction_of_finite`, `IsRegularRing.lTensor_algebraLinearMap_injective_of_finite`, `IsRegularRing.rTensor_algebraLinearMap_injective_of_finite`, `IsRegularRing.comap_surjective_of_finite`, `IsRegularRing.map_injective_of_finite`, `IsRegularRing.mapAlgebraQuotient_injective_of_finite`, `IsRegularRing.socleMap_mapAlgebraQuotient_injective_of_finite`, `IsRegularRing.isRegular_of_map_of_finite`, `IsRegularRing.isSplitMono_algebraLinearMap_of_finite`, `IsRegularRing.isSplitMono_localCohomology_map_of_finite`, `IsRegularRing.localCohomology_map_injective_of_finite`, `IsRegularRing.ext_map_injective_of_finite`, `IsRegularRing.ideal_depth_le_of_finite`: purity, contraction, quotient/socle, regular-sequence descent, and homological transfer over commutative regular rings.
- `IsRegularLocalRing.isSplinter`, `IsRegularLocalRing.exists_retraction_of_finite`, `IsRegularLocalRing.exists_tensorRetraction_of_finite`, `IsRegularLocalRing.tmul_one_injective_of_finite`, `IsRegularLocalRing.comap_map_algebraMap_eq_of_finite`, `IsRegularLocalRing.map_algebraMap_ne_top_of_finite`, `IsRegularLocalRing.algebraMap_mem_map_iff_of_finite`, `IsRegularLocalRing.algebraMap_notMem_map_of_finite`, `IsRegularLocalRing.depth_le_ringKrullDim_of_finite`, `IsRegularLocalRing.localCohomology_maximalIdeal_map_injective_of_finite`: regular local ring specializations of André's Direct Summand Theorem.

**Literature-linked results**

- *theorem, exact match* — Derives Hochster's Monomial Theorem (x₁^t ⋯ x_d^t ∉ (x₁^{t+1}, …, x_d^{t+1})), injective balanced big CM algebras for local domains, ideal contraction/extension injectivity, socle-map injectivity, split-monomorphism and injectivity of local cohomology and Ext maps for finite extensions of regular rings. (12 declarations; Hochster 1983)

**Sources**: [André 2017](https://doi.org/10.1007/s10240-017-0097-9), *La conjecture du facteur direct*; [Hochster 1983](https://doi.org/10.1016/0021-8693(83)90092-3), *Canonical elements in local cohomology modules and the direct summand conjecture*; [Hochster & Huneke 1995](https://doi.org/10.1006/aima.1995.1035), *Applications of the Existence of Big Cohen-Macaulay Algebras*


### Coordinate Algebras and Polynomial Witness Bridges

`PaperLib.RingTheory.BigCohenMacaulay.CoordAlg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/CoordAlg.lean) · 29 public theorems · 10 definitions · 1,094 lines

This helper module packages the explicit rank-`r` commutative `K`-algebra `CoordAlg K r c o μ` together with the cleared-denominator evaluation bridges for `ModWitness` equations used in equal-characteristic `0` descent.

**Public declarations** (extracted from source; the module docstring lists none)

`CoordAlg`, `mulStar`, `powStar`, `CoordAlgSpec`, `coordAlgCommRing`, `coordAlgAlgebra`, `lookupCoeff`, `suppStep`, `suppSol`, `mapPolyCoeff`

**Literature-linked results**

- *theorem, exact match* — Proves nontriviality of the structure-constant algebra CoordAlg and verifies the cleared-denominator evaluation bridge translating ModWitness step and solution identities into polynomial equations. (5 declarations; Hochster 1975)

**Sources**: [Hochster 1975](https://doi.org/10.1090/cbms/024), *Topics in the Homological Theory of Modules over Commutative Rings*; [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*


### Linearly Split, Universally Module-Injective, and Cyclically Pure Algebras

`PaperLib.RingTheory.BigCohenMacaulay.CyclicPurity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/CyclicPurity.lean) · 55 public theorems · 5 definitions · 752 lines

Let `R` be a commutative (semi)ring and `S` be an `R`-algebra with structure map `ι : R → S`. This module develops three fundamental direct-summand and purity conditions on algebra extensions and ring homomorphisms, together with their hierarchy, closure properties, unconditional splitting criteria over fields and local rings, and concrete positive and negative witnesses.

**Main declarations**

- `Algebra.IsLinearlySplit`, `Algebra.isLinearlySplit_iff`, `Algebra.isLinearlySplit_iff_forall_algebraMap`, `Algebra.isLinearlySplit_iff_exists_apply_one_eq_one`, `Algebra.IsLinearlySplit.retraction`, `Algebra.IsLinearlySplit.tensorRetraction`: linearly split algebras, chosen `R`-linear retractions, and base-changed tensor retractions `S ⊗[R] M →ₗ[R] M`.
- `Algebra.IsPure`, `Algebra.isPure_iff`, `Algebra.isPure_iff_fg`, `Algebra.IsPure.tmul_one_injective`, `Algebra.IsPure.lTensor_algebraLinearMap_injective`, `Algebra.IsPure.rTensor_algebraLinearMap_injective`: universally module-injective (pure) algebras and universe-polymorphic lifting from finitely generated modules.
- `RingHom.IsCyclicallyPure`, `RingHom.isCyclicallyPure_iff`, `RingHom.IsCyclicallyPure.le_comap_map_iff`, `RingHom.IsCyclicallyPure.mem_map_iff`, `RingHom.IsCyclicallyPure.map_ne_top_of_ne_top`, `RingHom.IsCyclicallyPure.injective`, `RingHom.IsCyclicallyPure.comp`, `RingHom.IsCyclicallyPure.of_comp`, `RingEquiv.isCyclicallyPure`: cyclically pure ring homomorphisms, contraction laws, and composition/reflection closure.
- `Algebra.IsLinearlySplit.isPure`, `Module.FaithfullyFlat.isPure`, `RingHom.IsCyclicallyPure.of_linearMap_retraction`, `Algebra.IsLinearlySplit.isCyclicallyPure_algebraMap`, `Algebra.IsPure.isCyclicallyPure_algebraMap`, `Module.FaithfullyFlat.isCyclicallyPure_algebraMap`: the purity hierarchy and faithful-flatness bridges.
- `Field.isLinearlySplit_of_injective`, `IsLocalRing.isLinearlySplit_of_free`, `IsLocalRing.isLinearlySplit_of_free_of_finite`, `IsRegularLocalRing.isLinearlySplit_of_isCohenMacaulay`: unconditional linear-splitting theorems over fields, local rings, and regular local rings.
- `Polynomial.isLinearlySplit_int`, `Polynomial.isPure_int`, `Polynomial.isCyclicallyPure_algebraMap_int`, `Rat.not_isCyclicallyPure_algebraMap_int`, `Rat.not_isPure_int`, `Rat.not_isLinearlySplit_int`: concrete positive and negative witnesses on `[Nontrivial]` carriers.

**Literature-linked results**

- *theorem, exact match* — Proves retraction-at-1 characterization of linear splitting, reduction of purity to finitely generated modules, the full implication chain split ⇒ pure ⇒ cyclically pure (and faithfully flat ⇒ cyclically pure), splitting of Cohen–Macaulay extensions over regular local rings, and failure of cyclic purity for ℤ ↪ ℚ. (8 declarations; Hochster 1977)

**Sources**: [Hochster 1977](https://doi.org/10.1090/s0002-9947-1977-0463152-5), *Cyclic Purity Versus Purity in Excellent Noetherian Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Big Cohen–Macaulay, Balanced Big Cohen–Macaulay, and Maximal-Depth Modules

`PaperLib.RingTheory.BigCohenMacaulay.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/Defs.lean) · 77 public theorems · 5 definitions · 959 lines

Let `(R, 𝔪)` be a commutative local ring and `M` an `R`-module (not assumed finitely generated). Building on `IsLocalRing.IsSystemOfParameters` and `IsLocalRing.IsListSystemOfParameters` from `PaperLib.RingTheory.BigCohenMacaulay.SystemOfParameters`, this module introduces the three foundational module-theoretic notions of big Cohen–Macaulay theory:

- *Big Cohen–Macaulayness* with respect to a list `x : List R` (`Module.IsBigCohenMacaulay R M x`): `x` is a list system of parameters of `R` and an `M`-regular sequence.
- *Balanced big Cohen–Macaulayness* (`Module.IsBalancedBigCohenMacaulay R M`): `R` is Noetherian, `𝔪 M ≠ M`, and every list system of parameters of `R` is an `M`-regular sequence.
- *Maximal depth* (`Module.HasMaximalDepth R M`): the homological depth `IsLocalRing.depth (ModuleCat.of R M)` equals `ringKrullDim R` in `WithBot ℕ∞`.

**Main declarations**

- `Module.IsBigCohenMacaulay`, `Module.IsBalancedBigCohenMacaulay`, `Module.HasMaximalDepth`: big Cohen–Macaulay, balanced big Cohen–Macaulay, and maximal-depth predicates over a local ring.
- `Module.IsBigCohenMacaulay.maximalIdeal_smul_top_ne_top`: `𝔪 M ≠ M` for any big Cohen–Macaulay module `M`, without finiteness assumptions on `M`.
- `Module.isBalancedBigCohenMacaulay_iff_isWeaklyRegular`, `Module.isBalancedBigCohenMacaulay_iff_forall_isBigCohenMacaulay`, `Module.isBalancedBigCohenMacaulay_tfae`: equivalent characterizations of balanced big Cohen–Macaulay modules over a Noetherian local ring.
- `Module.HasMaximalDepth.depth_lt_top`, `Module.HasMaximalDepth.nontrivial`, `Module.hasMaximalDepth_iff_depth_eq_of_ringKrullDim_eq_natCast`: finiteness of depth and nontriviality of maximal-depth modules over Noetherian local rings.
- `LinearEquiv.isBigCohenMacaulay_iff`, `LinearEquiv.isBalancedBigCohenMacaulay_iff`, `LinearEquiv.hasMaximalDepth_iff`, `CategoryTheory.Iso.hasMaximalDepth_iff`: invariance under linear equivalences across universes and `ModuleCat` isomorphisms.
- `Module.IsBalancedBigCohenMacaulay.isBigCohenMacaulay_of_perm`, `Module.IsBalancedBigCohenMacaulay.isBigCohenMacaulay_map_pow`: permutation and positive-power stability of parameter sequences on balanced big Cohen–Macaulay modules.
- `RingTheory.Sequence.isRegular_append_iff`, `IsLocalRing.IsListSystemOfParameters.map_quotientMk_of_cons`, `Module.IsBigCohenMacaulay.quotSMulTop`, `Module.IsBigCohenMacaulay.isRegular_take`, `Module.IsBigCohenMacaulay.isRegular_quot_of_append`: prefix and quotient stability of regular sequences and big Cohen–Macaulay modules.
- `QuotSMulTop.prodEquiv`, `RingTheory.Sequence.isWeaklyRegular_prod_iff`, `RingTheory.Sequence.IsWeaklyRegular.prod`, `RingTheory.Sequence.IsRegular.prod`, `Module.IsBigCohenMacaulay.prod`, `Module.IsBalancedBigCohenMacaulay.prod`, `Module.HasMaximalDepth.prod`: binary product (direct-sum) stability.
- `Field.isBigCohenMacaulay_nil`, `Field.isBalancedBigCohenMacaulay`, `Field.hasMaximalDepth`, `Rat.isBigCohenMacaulay_nil`, `Rat.not_isBigCohenMacaulay_zero`, `Localization.AtPrime.isBigCohenMacaulay_two_int`, `Localization.AtPrime.not_isBigCohenMacaulay_quotient_maximalIdeal_two_int`, `Localization.AtPrime.isBalancedBigCohenMacaulay_two_int`, `Localization.AtPrime.not_isBalancedBigCohenMacaulay_quotient_maximalIdeal_two_int`, `Localization.AtPrime.hasMaximalDepth_two_int`, `Localization.AtPrime.not_hasMaximalDepth_quotient_maximalIdeal_two_int`: field specializations and `[Nontrivial]` positive and negative witnesses in dimensions `0` and `1`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalent characterizations of balanced big Cohen–Macaulay modules, permutation and power stability of regular parameter lists, quotient and product stability, and concrete witnesses over fields and ℤ_{(2)}. (8 declarations; Bruns & Herzog 1998)

**Sources**: [Hochster 1975](https://doi.org/10.1090/cbms/024), *Topics in the Homological Theory of Modules over Commutative Rings*; [Sharp 1981](https://doi.org/10.1017/s0305004100058680), *Cohen–Macaulay properties for balanced big Cohen–Macaulay modules*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Prismatic `δ`-Ring Equations on Polynomial Rings

`PaperLib.RingTheory.BigCohenMacaulay.DeltaPrism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/DeltaPrism.lean) · 15 public theorems · 4 definitions · 677 lines

This module equips `MvPolynomial ℕ W` with the canonical `δ`-ring structure extending a base `δ`-ring `W` with `δ(X n) = X (n + 1)`, proves that any Witt vector with vanishing `δ` is a Teichmüller lift, and derives the inductive mod-`p` structural decomposition of the prismatic equations `E_n := δ^[n+1](gLift + ξ X₀)` used in the Bhatt–Scholze proof of André's Lemma.

**Main declarations**

- `DirectSummand.mvPolyDeltaRing`: canonical `DeltaRing p (MvPolynomial ℕ W)`.
- `DirectSummand.wittVector_eq_teichmuller_of_delta_eq_zero`: `δ y = 0` implies `y = [y.coeff 0]`.
- `DirectSummand.prismEq`: the prismatic equations `E_n` in `MvPolynomial ℕ W`.
- `DirectSummand.prismEqModP_decomp`: mod-`p` structural decomposition of `E_n`.

**Literature-linked results**

- *theorem, exact match* — Proves δ(X_n) = X_{n+1}, characterizes Witt vectors with δ(w) = 0 as exact Teichmüller lifts, and proves the inductive triangular decomposition of prismEq and prismEqModP. (6 declarations; Bhatt & Scholze 2022)

**Sources**: [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Direct Summand and Balanced Big Cohen–Macaulay Base Cases and Sharpness Witnesses

`PaperLib.RingTheory.BigCohenMacaulay.DirectSummand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/DirectSummand.lean) · 37 public theorems · 3 definitions · 1,008 lines

This module uses only standard Lean axioms (independent of any megatheorem axioms) and establishes two complementary families of theorems supporting André's Direct Summand Theorem and Balanced Big Cohen–Macaulay Algebra Existence Theorem:

1. **Unconditional (under standard Lean axioms) Direct Summand base cases**:
- Every commutative regular integral domain `R` of equal characteristic zero (`[Algebra ℚ R]`), and in particular every regular local ring of equal characteristic zero and `Polynomial ℚ`, splits `R`-linearly out of every injective module-finite commutative `R`-algebra `S` (`IsRegularRing.isLinearlySplit_of_ratAlgebra`, `IsRegularLocalRing.isLinearlySplit_of_ratAlgebra`, `Polynomial.isLinearlySplit_rat_of_finite`).
- Every discrete valuation ring `R` — in equal characteristic OR mixed characteristic `(0, p)` — splits `R`-linearly out of every injective module-finite commutative `R`-algebra `S` (`IsDiscreteValuationRing.isLinearlySplit_of_finite`), by passing to the quotient `S ⧸ T` by the `R`-torsion ideal `T` (which is finitely generated, torsion-free, and hence free over the PID `R`) and descending splitting via `Algebra.IsLinearlySplit.of_tower_left`. Specializing to `ℤ_(2)` and `ℤ_[2]` yields concrete mixed-characteristic `(0, 2)` witnesses (`Localization.AtPrime.isLinearlySplit_two_int_of_finite`, `PadicInt.isLinearlySplit_two_of_finite`).
2. **Unconditional (under standard Lean axioms) balanced big Cohen–Macaulay algebra base cases**: Every Cohen–Macaulay local ring, regular local ring, and field unconditionally admits a balanced big Cohen–Macaulay algebra (witnessed by `B = R`), with concrete witnesses in characteristic `0` (`ℚ`, the complete regular local domain `PowerSeries ℚ`), characteristic `2` (`ZMod 2`), and mixed characteristic `(0, 2)` (the complete DVR `ℤ_[2]`).
3. **Hypothesis-sharpness counterexamples on `[Nontrivial]` carriers**:
- **Non-regular Noetherian integral domain** (`Polynomial.cuspSubring K = K[X², X³] ↪ K[X]`): Noetherian, module-finite, and injective, yet not integrally closed, not regular, and not linearly split, instantiated in characteristic `0` (`ℚ`) and characteristic `2` (`ZMod 2`).
- **Non-regular finite commutative ring** (`Ring.zModFourParitySubring ↪ ZMod 4 × ZMod 4`): non-reduced, hence not regular, module-finite and injective, yet not linearly split.
- **Non-finite and non-injective extensions of `ℤ`**: `ℤ ↪ ℚ` (regular base, injective, not finite, not split) and `ℤ → ZMod 2` (regular base, finite, not injective, not split).
- **Non-Noetherian local domain** (`Localization.AtPrime (MvPolynomial.homogMaxIdeal ℕ ℚ)`): local integral domain that is not Noetherian and admits no balanced big Cohen–Macaulay module or algebra.
- **Non-domain complete Noetherian local ring** (`T := TrivSqZeroExt ℤ_[2] (ℤ_[2] ⧸ IsLocalRing.maximalIdeal ℤ_[2])`): `𝔪`-adically complete, Noetherian, local, mixed-characteristic `(0, 2)`, not a domain, not balanced big Cohen–Macaulay over itself, admitting no injective balanced big Cohen–Macaulay `T`-algebra `B` (yet still admitting the non-injective balanced big Cohen–Macaulay `T`-algebra `B = ℤ_[2]`).

**Main declarations**

- `IsRegularRing.isLinearlySplit_of_ratAlgebra`, `IsRegularLocalRing.isLinearlySplit_of_ratAlgebra`, `Polynomial.isLinearlySplit_rat_of_finite`, `IsDiscreteValuationRing.isLinearlySplit_of_finite`, `Localization.AtPrime.isLinearlySplit_two_int_of_finite`, `PadicInt.isLinearlySplit_two_of_finite`: equal-characteristic-zero and arbitrary-characteristic DVR Direct Summand base cases.
- `TauCeti.Ring.IsCohenMacaulay.exists_balancedBigCohenMacaulay_algebra`, `IsRegularLocalRing.exists_balancedBigCohenMacaulay_algebra`, `Field.exists_balancedBigCohenMacaulay_algebra`, `Rat.exists_balancedBigCohenMacaulay_algebra`, `ZMod.exists_balancedBigCohenMacaulay_algebra_two`, `PowerSeries.isAdicComplete_maximalIdeal_rat`, `PowerSeries.exists_balancedBigCohenMacaulay_algebra_rat`, `PadicInt.exists_balancedBigCohenMacaulay_algebra_two`: balanced big Cohen–Macaulay algebra base cases across characteristics `0`, `2`, and `(0, 2)`.
- `Polynomial.cuspSubring`, `Polynomial.cuspSubring_def`, `Polynomial.mem_cuspSubring_iff`, `Polynomial.nontrivial_cuspSubring`, `Polynomial.isDomain_cuspSubring`, `Polynomial.isNoetherianRing_cuspSubring`, `Polynomial.finite_cuspSubring`, `Polynomial.not_isLinearlySplit_cuspSubring`, `Polynomial.not_isIntegrallyClosed_cuspSubring`, `Polynomial.not_isRegularRing_cuspSubring`, `Polynomial.sharpness_not_isRegularRing_cuspSubring_rat`, `Polynomial.sharpness_not_isRegularRing_cuspSubring_zmod_two`: Noetherian non-regular integral domain sharpness counterexamples (`K[X², X³] ↪ K[X]`).
- `Ring.not_isRegularRing_zModFourParitySubring`, `Ring.sharpness_not_isRegularRing_zModFourParitySubring`, `Rat.not_finite_int`, `Rat.sharpness_not_finite_int`, `ZMod.sharpness_not_injective_int_two`: finite non-regular, non-finite, and non-injective sharpness counterexamples for the Direct Summand Theorem.
- `MvPolynomial.homogMaxIdeal`, `MvPolynomial.homogMaxIdeal_def`, `MvPolynomial.mem_homogMaxIdeal_iff`, `MvPolynomial.isMaximal_homogMaxIdeal`, `MvPolynomial.not_isNoetherianRing_localization_nat_rat`, `MvPolynomial.not_exists_balancedBigCohenMacaulay_module_localization_nat_rat`, `MvPolynomial.not_exists_balancedBigCohenMacaulay_localization_nat_rat`: non-Noetherian local domain sharpness counterexample for balanced big Cohen–Macaulay module and algebra existence.
- `TrivSqZeroExt.isAdicComplete_padicInt_two`, `TrivSqZeroExt.not_isDomain_padicInt_two`, `TrivSqZeroExt.not_isBalancedBigCohenMacaulay_padicInt_two`, `TrivSqZeroExt.not_injective_of_isBalancedBigCohenMacaulay_padicInt_two`, `TrivSqZeroExt.exists_balancedBigCohenMacaulay_algebra_padicInt_two`: non-domain complete Noetherian local ring sharpness counterexample in mixed characteristic `(0, 2)`.

**Literature-linked results**

- *theorem, exact match* — Proves unconditional linear splitting in equal characteristic 0 and over DVRs, balanced big CM existence for CM/regular/Artinian local rings, and sharp counterexamples showing failure when regularity, finiteness, injectivity, Noetherianity, or domain hypotheses are dropped. (9 declarations; Hochster 1975)

**Sources**: [Hochster 1975](https://doi.org/10.1090/cbms/024), *Topics in the Homological Theory of Modules over Commutative Rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Balanced Big Cohen–Macaulay Algebras in Equal Characteristic 0

`PaperLib.RingTheory.BigCohenMacaulay.EquicharZeroBcm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/EquicharZeroBcm.lean) · 2 public theorems · 1 definitions · 920 lines

This module proves `EquicharZeroBcm.exists_balancedBigCohenMacaulay_algebra` for every complete Noetherian local integral domain `(R, 𝔪)` whose residue field has characteristic `0`.

**Public declarations** (extracted from source; the module docstring lists none)

`not_exists_modWitness`, `exists_balancedBigCohenMacaulay_algebra`

**Literature-linked results**

- *theorem, exact match* — Rules out finite ModWitness collapse via Artin approximation and descent to finite characteristic, and deduces existence of a balanced big Cohen–Macaulay algebra for every complete Noetherian local domain of equal characteristic 0. (2 declarations; Hochster & Huneke 1992)

**Sources**: [Hochster 1975](https://doi.org/10.1090/cbms/024), *Topics in the Homological Theory of Modules over Commutative Rings*; [Hochster & Huneke 1992](https://doi.org/10.2307/2946563), *Infinite Integral Extensions and big Cohen--Macaulay Algebras*


### Characteristic-0 Artin Descent to Finite Fields

`PaperLib.RingTheory.BigCohenMacaulay.EquicharZeroDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/EquicharZeroDescent.lean) · 1 public theorems · 2 definitions · 838 lines

Given an `AlgPowSer k d` tuple `(a₀, …, a_{n-1})` over a characteristic-`0` field `k` solving polynomial equations over `ℤ[X₀, …, X_{d-1}]` with `a ν₀ ≠ 0`, we show that all power-series coefficients of every `a ν` lie in a finitely generated `ℤ`-subring `A₀ ⊆ k` in nonzero coefficient of `a ν₀` is a unit. Quotienting `A₀` by a maximal ideal yields a finite field `k_p` of prime characteristic `p` and a solution `(y₀, …, y_{n-1})` in `MvPowerSeries (Fin d) k_p` with `y ν₀ ≠ 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_finiteField_mvPowerSeries_eval_eq_zero`

**Literature-linked results**

- *theorem, exact match* — Proves that any tuple of algebraic power series solving polynomial equations over ℤ[X₀, …, X_{d-1}] with a prescribed nonzero component descends modulo a maximal ideal of a finitely generated ℤ-subring to a nontrivial power-series solution over a finite field. (1 declaration; Hochster 1975)

**Sources**: [Hochster 1975](https://doi.org/10.1090/cbms/024), *Topics in the Homological Theory of Modules over Commutative Rings*; [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*


### Polynomial Encoding and Reconstruction for Equal-Characteristic Zero Reduction

`PaperLib.RingTheory.BigCohenMacaulay.EquicharZeroEncode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/EquicharZeroEncode.lean) · 12 public theorems · 15 definitions · 781 lines

This module provides the polynomial system `descEqList` encoding:

- `CoordAlgSpec` structure constants `(c, o, μ)` over `ℤ[X₀, …, X_{d-1}]`,
- monic integrality equations over `A` for the finitely many coefficients of a `ModWitness`,
- cleared-denominator `stepEq` and `solEq` equations for `ModWitness`,

**Public declarations** (extracted from source; the module docstring lists none)

`DescVar`, `DescPoly`, `cV`, `oV`, `μV`, `zV`, `pV`, `xdV`, `coeffV`, `scaleC`, `oneC`, `stepEqPoly`, `solEqPoly`, `descEqList`, `evPS`

**Literature-linked results**

- *theorem, exact match* — Proves that an equal-characteristic-0 ModWitness satisfies all polynomials in descEqList and reconstructs a valid ModWitness over a prime-characteristic domain quotient from any reduced power-series solution. (4 declarations; Hochster 1975)

**Sources**: [Hochster 1975](https://doi.org/10.1090/cbms/024), *Topics in the Homological Theory of Modules over Commutative Rings*


### `p`-Power Fraction Tower and Perfectoid Comparison Map

`PaperLib.RingTheory.BigCohenMacaulay.FractionTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/FractionTower.lean) · 7 public theorems · 2 definitions · 1,164 lines

This module constructs the generic `p`-power fraction tower `K[X] ⧸ (a_k * X - b_k)` and uses it to build André's perfectoid extension `A' → A'_m` inverting an element `g_tilt.untilt` up to a power of `w.untilt`, together with the Witt-vector comparison homomorphism `ψ : A'_m →+* C_∞ ⧸ (p) ^ M` to the corresponding characteristic-`0` direct limit `C_∞`.

**Main declarations**

- `DirectSummand.FracStage`: stage `k` of the `p`-power fraction tower `K[X] ⧸ (a k * X - b k)`.
- `DirectSummand.fracTrans`: transition homomorphism `X ↦ X ^ (p ^ (j - i))` between stages.
- `DirectSummand.fracTrans_directed`: `DirectedSystem` instance for `fracTrans`.
- `DirectSummand.exists_invert_g_perfectoid_with_mod_map`: perfectoid extension `A' → A'_m` with `g * u₀ = ϖ ^ m` and comparison map `ψ : A'_m →+* C_∞ ⧸ (p) ^ M`.

**Literature-linked results**

- *theorem, exact match* — Proves directed-system compatibility, untilt-Frobenius power identities, and constructs André's perfectoid extension A' → A'_m inverting g_tilt.untilt up to a power of w.untilt with a compatible ring homomorphism into C_∞ / (p^M). (3 declarations; André 2017)

**Sources**: [André 2017](https://doi.org/10.1007/s10240-017-0097-9), *La conjecture du facteur direct*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Equal-Characteristic `p` Big Cohen–Macaulay Algebras

`PaperLib.RingTheory.BigCohenMacaulay.FrobeniusBcm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/FrobeniusBcm.lean) · 3 public theorems · 4 definitions · 927 lines

Over a complete Noetherian local domain `(R, 𝔪)` of prime characteristic `p`, Cohen normalization provides an injective module-finite embedding `A := k⟦X₀, …, X_{d-1}⟧ ↪ R` sending `X_i` to a system of parameters `x`. Using elementary power-series regularity of `(X₀^M, …, X_{d-1}^M)` and Frobenius perfection `RPerf := colim_F R`, every `c_e := of e (φ c)` (where `c ∈ A \ {0}` clears denominators into a free `A`-submodule of `R`) is `x`-almost regular on `RPerf`. Comparing orders in `A` rules out `ModWitness R x R`, yielding a balanced big Cohen–Macaulay `R`-algebra via `ColimMod` and the Bartijn–Strooker balancing theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`not_exists_modWitness`, `exists_balancedBigCohenMacaulay_algebra`

**Literature-linked results**

- *theorem, exact match* — Proves denominator clearing into a free k⟦X₀, …, X_{d-1}⟧-submodule, applies Frobenius perfection and the almost-regularity bound to rule out ModWitness collapse, and constructs a balanced big Cohen–Macaulay algebra for every complete Noetherian local domain of characteristic p. (3 declarations; Hochster & Huneke 1992)

**Sources**: [Hochster 1975](https://doi.org/10.1090/cbms/024), *Topics in the Homological Theory of Modules over Commutative Rings*; [Hochster & Huneke 1992](https://doi.org/10.2307/2946563), *Infinite Integral Extensions and big Cohen--Macaulay Algebras*


### Local, Complete, Monomial, and Equal-Characteristic Reductions for Direct Summand

`PaperLib.RingTheory.BigCohenMacaulay.LocalReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/LocalReduction.lean) · 19 public theorems · 3 definitions · 1,344 lines

This module establishes the (under standard Lean axioms) algebraic reductions for André's Direct Summand Theorem:

1. **Universe reduction** (`Algebra.IsLinearlySplit.of_same_univ_finite`): any module-finite `R`-algebra `S : Type v` is `R`-algebra isomorphic to a quotient of a finite-variable polynomial ring over `R`, reducing splitting across arbitrary universes to `S : Type u`.
2. **Flat base-change of the splitting ideal** (`Algebra.splittingIdeal`, `Algebra.splittingIdeal_baseChange`): for any finitely presented `R`-module algebra `S` and any flat `R`-algebra `A`, the evaluation-at-`1` ideal `I_split(R, S)` commutes with base change to `A`. This simultaneously yields maximal-ideal localization descent and faithfully flat descent (in particular along `𝔪`-adic completion).
3. **Domain quotient reduction** (`IsDomain.exists_prime_comap_bot_of_injective`): passing to a quotient `S ⧸ Q` by a prime lying over `(0) ⊆ R`.
4. **Hochster's Monomial Equivalence** (`IsRegularLocalRing.isLinearlySplit_of_notMem_pow_succ`): over a complete regular local ring `(R, 𝔪)` with regular system of parameters `x`, any `R`-algebra `S` avoiding `(x.prod)^t ∈ (x_1^{t+1}, ..., x_d^{t+1}) S` for all `t` is linearly split, proved via Matlis duality (`TauCeti.IsInjectiveEnvelope.completeEndLinearEquivSelf`) and Gorenstein Artinian socle identification on `R ⧸ I_t`.
5. **Equal characteristic `p` Direct Summand** (`IsRegularLocalRing.isLinearlySplit_of_charP`): Frobenius + colon capture + Krull intersection theorem.
6. **Master reduction to complete mixed-characteristic regular local domains** (`IsRegularRing.isLinearlySplit_of_complete_mixedChar`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_algEquiv_same_univ`, `isLinearlySplit_of_same_univ`, `splittingIdeal`, `mem_splittingIdeal_iff`, `isLinearlySplit_iff_splittingIdeal_eq_top`, `baseChangeHomMap`, `baseChangeHomMap_tmul_tmul`, `precomp`, `baseChangeHomMap_natural`, `baseChangeHomMap_bijective_fin`, `baseChangeHomMap_bijective_of_flat`, `splittingIdeal_baseChange`, `isLinearlySplit_of_forall_localization_atMaximal`, `isLinearlySplit_of_faithfullyFlat`, `algebraMap_baseChange_injective_of_flat`, `exists_prime_comap_bot_of_injective`, `isLinearlySplit_of_isDomain_quotient`, `exists_sub_mul_prod_pow_mem_ofList_pow_succ`, `exists_regular_sop_generating_maximalIdeal`, `isLinearlySplit_of_notMem_pow_succ`, `isLinearlySplit_of_charP`, `isLinearlySplit_of_complete_mixedChar`

**Literature-linked results**

- *theorem, exact match* — Proves splitting iff splittingIdeal = ⊤, flat base-change compatibility of the splitting ideal, reduction to localizations at maximal ideals, faithful-flat descent (hence completion), reduction to domain quotients, equivalence with monomial non-membership, Frobenius proof in char p, and final reduction to complete mixed-characteristic regular local rings. (9 declarations; Hochster 1983)

**Sources**: [Hochster 1983](https://doi.org/10.1016/0021-8693(83)90092-3), *Canonical elements in local cohomology modules and the direct summand conjecture*; [André 2017](https://doi.org/10.1007/s10240-017-0097-9), *La conjecture du facteur direct*


### Balanced Big Cohen–Macaulay Algebras in Mixed Characteristic

`PaperLib.RingTheory.BigCohenMacaulay.MixedBcm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/MixedBcm.lean) · 3 public theorems · 2 definitions · 1,107 lines

This module proves André's Balanced Big Cohen–Macaulay Algebra Existence Theorem for every complete Noetherian local domain `(R, 𝔪)` of mixed characteristic `(0, p)`:

1. **Perfect residue field case (`not_exists_modWitness_perfectResidueField`)**:
- By mixed-characteristic Cohen normalization (`exists_injective_moduleFinite_wittMvPowerSeries`), `R₁` is finite over a regular complete local power-series ring `A₀ = MvPowerSeries (Fin d) (WittVector p k)` along an injective `φ : A₀ →+* R₁` taking `x_A = (p, X₀, …, X_{d-1})` to a list system of parameters `x_R₁` of `R₁`.
- Choose a primitive element conductor `p^a * g` (`MixedSplitting`) and lift `A₀` to a `p`-completely faithfully flat integral perfectoid algebra `B₀` splitting `minpoly A₀ θ` and tilting `g` cleanly (`PerfectoidTower`, `AndreLemma`, `MonicSplitting`).
- For any putative `ModWitness w` for `(R₁, x_R₁)` and any `r ≥ 1`, `conductor_denominator_clear` and `scaledEval` force `π_r ^ N_w ∈ Ideal.ofList x_B`, where `N_w` depends only on `w`.
- Raising to the `p ^ r`-th power, `((p : A₀) * g) ^ N_w` descends modulo `p ^ (p ^ r)` to `(maximalIdeal A₀) ^ (p ^ r)`, contradicting Krull's intersection theorem.
- Hence `ColimMod R₁ x_R₁ R₁` is big Cohen–Macaulay for `x_R₁`, and its adic completion is balanced big Cohen–Macaulay (`BartijnStrooker.adicCompletion_isBalancedBigCohenMacaulay`).
2. **Arbitrary residue field case (`exists_balancedBigCohenMacaulay_algebra`)**:
- Pass from `R` to a faithfully flat complete Noetherian local algebra `R'` with perfect residue field of characteristic `p` (`exists_faithfullyFlat_perfectResidueField_of_local`).
- Pick a prime `P ⊂ R'` with `ringKrullDim (R' ⧸ P) = ringKrullDim R'`. By Going-Down, `P ∩ R = ⊥`, so `R' ⧸ P` is a complete Noetherian local domain of characteristic `0` with perfect residue field and maximal ideal `𝔪_R (R' ⧸ P)` and dimension `ringKrullDim R`.
- Restriction of scalars transfers any balanced big Cohen–Macaulay `(R' ⧸ P)`-algebra back to `R`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isListSystemOfParameters_not_modWitness_perfectResidueField`, `exists_balancedBigCohenMacaulay_algebra_perfectResidueField`, `exists_balancedBigCohenMacaulay_algebra`

**Literature-linked results**

- *theorem, exact match* — Rules out finite ModWitness collapse for a system of parameters starting with p over perfect-residue-field complete mixed-characteristic local domains, constructs a balanced big CM algebra by Bartijn–Strooker completion, and descends to arbitrary residue fields via ResiduePerfection. (3 declarations; André 2017)

**Sources**: [André 2017](https://doi.org/10.1007/s10240-017-0097-9), *La conjecture du facteur direct*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Regularity Transfer and Conductor Denominator Bounds in Mixed Characteristic

`PaperLib.RingTheory.BigCohenMacaulay.MixedConductor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/MixedConductor.lean) · 8 public theorems · 7 definitions · 1,061 lines

This module provides the auxiliary lemmas for `MixedBcm`:

- transitivity of `p`-complete faithful flatness and flat transfer of regular elements;
- persistence of `g`-regularity modulo `p ^ K` and in `p`-adically Hausdorff rings;
- weak regularity of `(p, X₀, …, X_{d-1})` in `MvPowerSeries (Fin d) W` and any `p`-completely flat algebra over it;
- `p`-adic Cauchy convergence for elements in `Ideal.span {c_B, p ^ M}` for all `M ≥ a + 1`;
- clearing conductor denominators using `exists_invert_g_perfectoid_with_mod_map` on a single fixed perfectoid ring `B₀` already splitting `minpoly A₀ θ`.

**Public declarations** (extracted from source; the module docstring lists none)

`faithfullyFlat_mod_p_pow_trans`, `isSMulRegular_algebraMap_of_flat`, `isSMulRegular_mod_p_pow_of_isSMulRegular_mod_p`, `isSMulRegular_of_isSMulRegular_mod_p_pow`, `isWeaklyRegular_mvPowerSeries_X`, `mvPowerSeriesModPEquiv`, `isWeaklyRegular_cons_p_mvPowerSeries`, `mem_span_of_forall_mem_span_add_p_pow`, `conductor_denominator_clear`

**Literature-linked results**

- *theorem, exact match* — Proves transitivity of p-complete faithful flatness, lifting of regular elements from mod p to mod p^K and p-adically Hausdorff rings, weak regularity of (p, X₀, …, X_{d-1}) over W, p-adic ideal closedness, and conductor denominator clearing for finite extensions. (5 declarations; André 2017)

**Sources**: [André 2017](https://doi.org/10.1007/s10240-017-0097-9), *La conjecture du facteur direct*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Mixed-Characteristic Direct Summand Theorem (André 2018)

`PaperLib.RingTheory.BigCohenMacaulay.MixedSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/MixedSplitting.lean) · 3 public theorems · 0 definitions · 1,400 lines

This module completes the pure-proof under standard Lean axioms of **André's Direct Summand Theorem** (`DirectSummand.isLinearlySplit_of_finite`) by resolving the remaining mixed-characteristic case `(R, 𝔪)` complete regular local of characteristic `0` with residue characteristic `p > 0` and integral-domain finite extension `R ↪ S`.

**Main declarations**

- `DirectSummand.isLinearlySplit_of_finite`: André's Direct Summand Theorem in Lean with standard axioms.

**Literature-linked results**

- *theorem, exact match* — Constructs a primitive element with p-regular conductor, eliminates denominators via the perfectoid fraction tower, and proves André's Direct Summand Theorem DirectSummand.isLinearlySplit_of_finite in full generality. (3 declarations; André 2017)

**Sources**: [André 2017](https://doi.org/10.1007/s10240-017-0097-9), *La conjecture du facteur direct*; [Bhatt 2017](https://doi.org/10.1007/s00222-017-0768-7), *On the direct summand conjecture and its derived variant*


### Extracting Finite Modification Witnesses from the Colimit

`PaperLib.RingTheory.BigCohenMacaulay.ModificationExtract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/ModificationExtract.lean) · 1 public theorems · 19 definitions · 878 lines

This file complements `AlgebraModification` by proving `exists_modWitness_of_one_mem_colimMod`: if `(1 : ColimMod R x B₀) ∈ Ideal.ofList x • ⊤`, then there exists a finite triangular modification witness `w : ModWitness R x B₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_modWitness_of_one_mem_colimMod`

**Literature-linked results**

- *theorem, exact match* — Proves by descending induction along the modification tower IterModRing R x B₀ n that 1 ∈ Ideal.ofList x • ⊤ in ColimMod yields a finite triangular modification witness ModWitness R x B₀. (1 declaration; Hochster 1975)

**Sources**: [Hochster 1975](https://doi.org/10.1090/cbms/024), *Topics in the Homological Theory of Modules over Commutative Rings*; [Hochster & Huneke 1992](https://doi.org/10.2307/2946563), *Infinite Integral Extensions and big Cohen--Macaulay Algebras*


### Monic Polynomial Splitting and Integral-Closure Denominator Bounds over Perfectoid Rings

`PaperLib.RingTheory.BigCohenMacaulay.MonicSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/MonicSplitting.lean) · 4 public theorems · 0 definitions · 1,049 lines

This module proves two fundamental tools for mixed-characteristic perfectoid algebra:

1. **Monic Polynomial Splitting** (`DirectSummand.exists_perfectoid_root_of_monic`): for every nontrivial `p`-torsion-free integral perfectoid ring `A` and every monic polynomial `F ∈ A[T]` of degree `d ≥ 1`, there exists a `p`-completely faithfully flat nontrivial `p`-torsion-free integral perfectoid `A`-algebra `A'` containing a root `α ∈ A'` of `F`. The construction reuses the prismatic inverse-limit ring `prismLimitSubring` on `S_T := S₀[T]` modulo `h := F̄ + ξ₀ X₀`, together with `exists_perfectoid_of_prismBase`.
2. **Perfectoid Integral-Closure Denominator Bound** (`DirectSummand.untilt_mul_mem_of_isIntegral_away_p`): in any nontrivial `p`-torsion-free integral perfectoid ring `B` with `ξ` generating `ker θ_B` and `ϖ_k := ((frobeniusEquiv (PreTilt B p) p).symm^[k] (ξ.coeff 0)).untilt` (`k ≥ 1`), for every `z ∈ Localization.Away (p : B)` integral over `B`, the product `ϖ_k * z` lies in the image of `B`.

**Main declarations**

- `DirectSummand.exists_perfectoid_root_of_monic`: monic polynomial root extraction in a `p`-completely faithfully flat integral perfectoid extension.
- `DirectSummand.pow_p_dvd_imp_dvd_of_perfectoid`: `ϖ_k ^ (p * r) ∣ y ^ p → ϖ_k ^ r ∣ y`.
- `DirectSummand.untilt_mul_mem_of_isIntegral_away_p`: `ϖ_k * z ∈ B` for `z ∈ B[1/p]` integral over `B`.

**Literature-linked results**

- *theorem, exact match* — Proves every monic polynomial of positive degree over a p-torsion-free integral perfectoid ring splits a root in a p-completely faithfully flat integral perfectoid cover, establishes perfectoid p-power root divisibility, and bounds integral-closure denominators away from p by untilts. (4 declarations; André 2017)

**Sources**: [André 2017](https://doi.org/10.1007/s10240-017-0096-x), *Le lemme d’Abhyankar perfectoide*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Parameter Quotients, Monomial Colon Capture, and Linearly Split Homological Transfer

`PaperLib.RingTheory.BigCohenMacaulay.Monomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/Monomial.lean) · 31 public theorems · 0 definitions · 749 lines

This module develops three (under standard Lean axioms) pillars of big Cohen–Macaulay and direct-summand algebra over commutative Noetherian local rings `(R, 𝔪)`:

1. **Parameter extension, quotient stability, torsion-freeness, and `ULift` invariance.** Over a Noetherian local ring `(R, 𝔪)` admitting a list system of parameters `r :: xs`, any lift `y` of a list system of parameters of `R ⧸ Ideal.span {r}` extends back to a list system of parameters `r :: y` of `R` (`IsLocalRing.IsListSystemOfParameters.cons_of_map_quotientMk`). Over a Noetherian local domain, every nonzero `r ∈ 𝔪` drops Krull dimension by `1` (`IsLocalRing.ringKrullDim_quotient_span_singleton_add_one_of_isDomain`) and extends to a list system of parameters `r :: xs` (`IsLocalRing.IsListSystemOfParameters.exists_cons_of_isDomain`). Raising the tail of `r :: xs` to any positive power `k ≠ 0` and appending `r` preserves being a list system of parameters (`IsLocalRing.IsListSystemOfParameters.tail_map_pow_append_head`). Consequently, balanced big Cohen–Macaulayness descends to `QuotSMulTop r M` over `R ⧸ Ideal.span {r}` (`Module.IsBalancedBigCohenMacaulay.quotSMulTop`), every balanced big Cohen–Macaulay module over a Noetherian local domain is torsion-free (`Module.IsBalancedBigCohenMacaulay.isTorsionFree`), and every balanced big Cohen–Macaulay algebra over a Noetherian local domain has injective structure homomorphism (`Module.IsBalancedBigCohenMacaulay.algebraMap_injective`) and faithful scalar action (`Module.IsBalancedBigCohenMacaulay.faithfulSMul`). We also record `ULift` invariance of `IsBigCohenMacaulay`, `IsBalancedBigCohenMacaulay`, and `HasMaximalDepth`, together with the Cohen–Macaulay ring equivalence `IsLocalRing.isCohenMacaulay_ring_iff_exists_isBigCohenMacaulay_self`.
2. **Monomial colon capture on balanced big Cohen–Macaulay modules and base cases in Lean with standard axioms.** By induction on the length of a list system of parameters `x` using quotient stability and positive-power tail-append invariance, every balanced big Cohen–Macaulay `R`-module `M` satisfies Hochster's colon-capture equivalence `(x.prod ^ t) • m ∈ Ideal.ofList (x.map (· ^ (t + 1))) • ⊤ ↔ m ∈ Ideal.ofList x • ⊤` (`Module.IsBalancedBigCohenMacaulay.prod_pow_smul_mem_map_pow_succ_iff`). Because `Ideal.ofList x • ⊤ ≠ ⊤`, this immediately forbids the monomial relation `x.prod ^ t ∈ Ideal.ofList (x.map (· ^ (t + 1)))` (`Module.IsBalancedBigCohenMacaulay.prod_pow_notMem_ofList_map_pow_succ` and its tuple form `Module.IsBalancedBigCohenMacaulay.finset_prod_pow_notMem_span_range_pow_succ`), giving unconditional proofs under standard Lean axioms of the Monomial Conjecture over Cohen–Macaulay and regular local rings as well as concrete positive and sharpness witnesses on the discrete valuation ring `ℤ_(2) = Localization.AtPrime (Ideal.span {(2 : ℤ)})`.
3. **Categorical split monomorphisms, local cohomology, `Ext`, and depth transfer.** For any `R`-linearly split algebra `S`, the unit morphism `ModuleCat.ofHom (Algebra.linearMap R S)` is a split monomorphism (`Algebra.IsLinearlySplit.isSplitMono_algebraLinearMap`). Functoriality therefore makes the induced maps on local cohomology `localCohomology I i` split monomorphisms and injective (`Algebra.IsLinearlySplit.isSplitMono_localCohomology_map`, `Algebra.IsLinearlySplit.localCohomology_map_injective`), makes the induced maps on `CategoryTheory.Abelian.extFunctorObj N n` injective (`Algebra.IsLinearlySplit.ext_map_injective`), and yields the depth inequalities `N.depth (ModuleCat.of R S) ≤ N.depth (ModuleCat.of R R)`, `I.depth (ModuleCat.of R S) ≤ I.depth (ModuleCat.of R R)`, and `IsLocalRing.depth (ModuleCat.of R S) ≤ IsLocalRing.depth (ModuleCat.of R R)` across arbitrary universes.

**Main declarations**

- `IsLocalRing.IsListSystemOfParameters.cons_of_map_quotientMk`, `IsLocalRing.ringKrullDim_quotient_span_singleton_add_one_of_isDomain`, `IsLocalRing.IsListSystemOfParameters.exists_cons_of_isDomain`, `IsLocalRing.IsListSystemOfParameters.tail_map_pow_append_head`: parameter lifting, domain hyperplane dimension drop, parameter extension, and positive-power tail-append invariance.
- `Module.IsBalancedBigCohenMacaulay.quotSMulTop`, `Module.IsBalancedBigCohenMacaulay.isSMulRegular_of_ne_zero`, `Module.IsBalancedBigCohenMacaulay.isTorsionFree`, `Module.IsBalancedBigCohenMacaulay.algebraMap_injective`, `Module.IsBalancedBigCohenMacaulay.faithfulSMul`: quotient stability, torsion-freeness, and algebra injectivity for balanced big Cohen–Macaulay modules over local domains.
- `Module.isBigCohenMacaulay_ulift_iff`, `Module.isBalancedBigCohenMacaulay_ulift_iff`, `Module.hasMaximalDepth_ulift_iff`, `IsLocalRing.isCohenMacaulay_ring_iff_exists_isBigCohenMacaulay_self`: `ULift` invariance and Cohen–Macaulay ring characterization.
- `Ideal.prod_pow_mul_mem_ofList_map_pow_succ`, `Module.IsBalancedBigCohenMacaulay.prod_pow_smul_mem_map_pow_succ_iff`, `Module.IsBalancedBigCohenMacaulay.prod_pow_notMem_ofList_map_pow_succ`, `Module.IsBalancedBigCohenMacaulay.finset_prod_pow_notMem_span_range_pow_succ`: Hochster's colon-capture characterization and monomial non-membership on balanced big Cohen–Macaulay modules.
- `TauCeti.Ring.IsCohenMacaulay.prod_pow_notMem_ofList_map_pow_succ`, `TauCeti.Ring.IsCohenMacaulay.finset_prod_pow_notMem_span_range_pow_succ`, `IsRegularLocalRing.prod_pow_notMem_ofList_map_pow_succ`, `IsRegularLocalRing.finset_prod_pow_notMem_span_range_pow_succ`, `Localization.AtPrime.two_pow_notMem_ofList_pow_succ_two_int`, `Localization.AtPrime.two_pow_mem_ofList_pow_two_int`, `Localization.AtPrime.zero_pow_mem_ofList_pow_succ_two_int`: proved under standard Lean axioms, Cohen–Macaulay and regular local ring base cases together with positive and sharpness witnesses on `ℤ_(2)`.
- `Algebra.IsLinearlySplit.isSplitMono_algebraLinearMap`, `Algebra.IsLinearlySplit.isSplitMono_localCohomology_map`, `Algebra.IsLinearlySplit.localCohomology_map_injective`, `Algebra.IsLinearlySplit.ext_map_injective`, `Algebra.IsLinearlySplit.moduleCat_depth_le`, `Algebra.IsLinearlySplit.ideal_depth_le`, `Algebra.IsLinearlySplit.depth_le`: split-mono, local-cohomology, `Ext`, and depth transfer for linearly split algebras.

**Literature-linked results**

- *theorem, exact match* — Proves existence of parameter lists starting with any nonzero nonunit in a local domain, torsion-freeness and faithful algebra map on balanced big CM modules, the monomial colon capture equivalence and non-membership x₁^t⋯x_d^t ∉ (x₁^{t+1}, …, x_d^{t+1}), and split-mono / injectivity / depth transfer along linearly split extensions. (9 declarations; Hochster 1983)

**Sources**: [Hochster 1983](https://doi.org/10.1016/0021-8693(83)90092-3), *Canonical elements in local cohomology modules and the direct summand conjecture*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Perfectoid Tower Construction over Complete Mixed-Characteristic Regular Local Rings

`PaperLib.RingTheory.BigCohenMacaulay.PerfectoidTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/PerfectoidTower.lean) · 12 public theorems · 6 definitions · 1,407 lines

Given a complete regular local ring `(R, 𝔪)` of mixed characteristic `(0, p)` whose residue field `k = ResidueField R` is perfect (`PerfectRing k p`), this module constructs a `p`-torsion-free integral perfectoid `R`-algebra `A` in the same universe that is `p`-completely faithfully flat over `R` (meaning `A ⧸ (p ^ N) A` is faithfully flat over `R ⧸ (p ^ N)` for every `N : ℕ`) and contains a compatible system of `p`-power roots of a unit multiple of `p` (`w : PreTilt A p` with `w.untilt ^ p = u * p`).

**Public declarations** (extracted from source; the module docstring lists none)

`isIntegralPerfectoid_of_frobenius_bijective`, `exists_cohen_presentation`, `mvPowerSeriesExpandEquiv`, `towerIdeal`, `TowerRing`, `towerMap`, `exists_perfectoidTower_of_perfectResidueField`

**Literature-linked results**

- *theorem, exact match* — Proves bijective-Frobenius criterion for integral perfectoid rings, regular-local structure of W(k), Cohen presentation of R over W(k)⟦X₁, …, X_{d-1}⟧, freeness of tower stages, and existence of the p-completely faithfully flat integral perfectoid tower algebra A. (5 declarations; Bhatt, Morrow & Scholze 2018)

**Sources**: [Bhatt, Morrow & Scholze 2018](https://doi.org/10.1007/s10240-019-00102-z), *Integral p-adic Hodge theory*; [André 2017](https://doi.org/10.1007/s10240-017-0097-9), *La conjecture du facteur direct*


### Prismatic Inverse Limit, Perfection, Completion, and Flatness Lifting

`PaperLib.RingTheory.BigCohenMacaulay.PrismLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/PrismLimit.lean) · 10 public theorems · 11 definitions · 1,173 lines

This module constructs the `ξ₀`-torsion-free inverse limit `prismLimitSubring` of the prismatic stages, passes to its colimit perfection `ColimPerf` and `ξ₀`-adic completion `principalCompletion`, and proves that faithful flatness lifts from `mod t` to `mod t ^ N` for `t`-torsion-free rings.

**Main declarations**

- `DirectSummand.prismLimit_regular_and_quotient`: regularity of `ξ₀` and quotient comparison for the prismatic inverse limit.
- `DirectSummand.principalCompletion_properties`: perfection, regularity, and completeness of the completed colimit perfection.
- `DirectSummand.faithfullyFlat_mod_pow_of_faithfullyFlat_mod_one`: lifting faithful flatness from `mod t` to `mod t ^ N`.

**Literature-linked results**

- *theorem, exact match* — Proves ξ₀-torsion-freeness and mod-ξ₀^k quotient comparison for prismLimitSubring, perfection and regularity of ColimPerf, universal properties of principalCompletion, and lifting of flatness / faithful flatness from mod t to mod t^N. (6 declarations; Bhatt & Scholze 2022)

**Sources**: [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Nilpotent Basis Lifting and Freeness of Prismatic Stages

`PaperLib.RingTheory.BigCohenMacaulay.PrismStages` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/PrismStages.lean) · 3 public theorems · 6 definitions · 1,424 lines

This module proves that each finite-level prismatic stage ring `PrismStage ξ gLift k := MvPolynomial ℕ (S₀ ⧸ (ξ₀ ^ k)) ⧸ (Em_n)` is a free module over `S₀ ⧸ (ξ₀ ^ k)` with a common monomial basis `InfExp p`, via a nilpotent Koszul-syzygy basis-lifting induction.

**Main declarations**

- `DirectSummand.nilpotent_basis_bijective`: nilpotent basis lifting for triangular equations.
- `DirectSummand.PrismStage`: the `k`-th mod-`ξ₀^k` prismatic quotient stage.
- `DirectSummand.prismStageBasisMap_bijective`: freeness of every `PrismStage ξ gLift k`.

**Literature-linked results**

- *theorem, exact match* — Proves nilpotent basis lifting for triangular polynomial relations and deduces that prismStageBasisMap is bijective, establishing that every PrismStage is a free S₀/(ξ₀^k)-module on InfExp p. (2 declarations; Bhatt & Scholze 2022)

**Sources**: [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Residue Field Perfection for Complete Regular Local Rings

`PaperLib.RingTheory.BigCohenMacaulay.ResiduePerfection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/ResiduePerfection.lean) · 13 public theorems · 11 definitions · 1,234 lines

Given a complete Noetherian regular local ring `(R, 𝔪)` of mixed characteristic `(0, p)` (`CharZero R`, `Fact p.Prime`, `CharP (ResidueField R) p`), this module constructs a faithfully flat complete regular local `R`-algebra `R'` in the same universe with `(maximalIdeal R).map _ = maximalIdeal R'`, `CharZero R'`, `CharP (ResidueField R') p`, and a **perfect** residue field `PerfectRing (ResidueField R') p`.

**Main declarations**

- `DirectSummand.flat_ringDirectLimit`: flatness of a directed colimit of flat `R`-algebras.
- `DirectSummand.exists_faithfullyFlat_perfectResidueField`: existence of the faithfully flat complete regular local `R`-algebra `R'` with perfect residue field.

**Literature-linked results**

- *theorem, exact match* — Proves flatness of directed limits of flat algebras, existence of a p-basis via Zorn's lemma, freeness and local maximal-ideal preservation of stage rings, and constructs a faithfully flat complete regular local R-algebra R' with m R' = m' and perfect residue field. (6 declarations; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Systems of Parameters of Local Rings

`PaperLib.RingTheory.BigCohenMacaulay.SystemOfParameters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/BigCohenMacaulay/SystemOfParameters.lean) · 48 public theorems · 2 definitions · 588 lines

Let `(R, 𝔪)` be a commutative local ring. For an arbitrary ideal `I` of `R` (without assuming `R` is Noetherian), the radical `√I` coincides with `𝔪` if and only if `I ≤ 𝔪` and the quotient `R ⧸ I` has Krull dimension zero (`IsLocalRing.radical_eq_maximalIdeal_iff_ringKrullDim_quotient_eq_zero`).

**Main declarations**

- `IsLocalRing.radical_eq_maximalIdeal_iff_ringKrullDim_quotient_eq_zero`: over any commutative local ring `(R, 𝔪)`, `I.radical = 𝔪 ↔ I ≤ 𝔪 ∧ ringKrullDim (R ⧸ I) = 0`.
- `IsLocalRing.IsSystemOfParameters`, `IsLocalRing.IsListSystemOfParameters`: tuple-indexed and list-indexed systems of parameters of a Noetherian local ring.
- `IsLocalRing.ringKrullDim_le_length_of_radical_ofList_eq_maximalIdeal`, `IsLocalRing.ringKrullDim_le_of_radical_span_range_eq_maximalIdeal`: Krull's height theorem lower bound on the number of elements generating an `𝔪`-primary ideal up to radical.
- `IsLocalRing.isListSystemOfParameters_iff_radical_and_length_le`, `IsLocalRing.isSystemOfParameters_iff_radical_and_le`: minimal-length characterizations over a Noetherian local ring.
- `IsLocalRing.isListSystemOfParameters_iff_ringKrullDim_quotient_eq_zero`, `IsLocalRing.isSystemOfParameters_iff_ringKrullDim_quotient_eq_zero`: zero-dimensional quotient characterizations over a Noetherian local ring.
- `IsLocalRing.IsListSystemOfParameters.perm`, `IsLocalRing.IsSystemOfParameters.comp_equiv_iff`, `IsLocalRing.IsListSystemOfParameters.map_pow`, `IsLocalRing.IsSystemOfParameters.pow`, `RingEquiv.isSystemOfParameters_iff`, `RingEquiv.isListSystemOfParameters_iff`: invariance under permutations, positive powers, and ring isomorphisms.
- `IsRegularLocalRing.isListSystemOfParameters_of_ofList_eq_maximalIdeal`: a regular system of parameters generating the maximal ideal of a regular local ring is a system of parameters.
- `IsLocalRing.exists_isListSystemOfParameters`, `IsLocalRing.exists_isSystemOfParameters`: every Noetherian local ring admits a system of parameters.
- `IsLocalRing.isListSystemOfParameters_nil_iff`, `Field.isListSystemOfParameters_nil`, `IsLocalRing.isListSystemOfParameters_singleton_iff_of_ringKrullDim_eq_one`: specializations in Krull dimensions zero and one.
- `ZMod.isListSystemOfParameters_nil_four`, `ZMod.not_isListSystemOfParameters_zero_four`, `Localization.AtPrime.ringKrullDim_span_two_int`, `Localization.AtPrime.isListSystemOfParameters_two_int`, `Localization.AtPrime.not_isListSystemOfParameters_nil_two_int`, `Localization.AtPrime.not_isListSystemOfParameters_zero_two_int`: concrete positive and negative witnesses on `[Nontrivial]` local rings of dimensions `0` and `1`.

**Literature-linked results**

- *theorem, exact match* — Proves √I = m iff I ≤ m and dim(R / I) = 0, proves dim R ≤ |x| for any list with √(x) = m, establishes permutation and positive-power invariance, and proves existence of tuple and list systems of parameters in every Noetherian local ring. (8 declarations; Atiyah & Macdonald 1969)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


