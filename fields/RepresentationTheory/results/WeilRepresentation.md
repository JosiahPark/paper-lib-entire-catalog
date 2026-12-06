# Weil Representation

Area `PaperLib.RepresentationTheory.WeilRepresentation` of DeepMind's PaperLib: 4 modules, 251 public theorems, 163 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HermitianHasseSign` | 35 | Hermitian Discriminant Signs, Rallis Doubling Spaces, and Lagrangian Splitting |
| `HermitianWittTower` | 43 | Hermitian Witt Towers and the Complementary Doubling Witt-Index Obstruction |
| `KashiwaraWeightLift` | 95 | Kashiwara–Vergne Highest-Weight Lift for Compact–Hermitian Unitary Dual Pairs |
| `VergneHarmonicPoly` | 78 | Pluriharmonic Fock Polynomials for Compact-Hermitian Unitary Dual Pairs |

### Hermitian Discriminant Signs, Rallis Doubling Spaces, and Lagrangian Splitting

`PaperLib.RepresentationTheory.WeilRepresentation.HermitianHasseSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WeilRepresentation/HermitianHasseSign.lean) · 35 public theorems · 24 definitions · 1,039 lines

This module develops the sesquilinear discriminant algebra and Rallis doubling geometry underlying local unitary theta correspondence:

1. **Binomial sign arithmetic and quadratic norm-coset characters**: the triangular sign exponent `t(n) = n * (n - 1) / 2`, its exact additive law `t(m + n) = t(m) + t(n) + m * n`, and quadratic norm-coset sign characters `QuadraticNormSign F d` on `QuadraticAlgebra F d 0`, instantiated both in the archimedean ramified regime `ω(-1) = -1` over `(ℝ, -1)` and `(ℚ, -1)` and in the non-archimedean inert `3`-adic unramified regime `ω₃(-1) = +1`, `ω₃(3) = -1`.
2. **Nondegenerate Hermitian Gram forms and normalized Hasse–Kudla discriminant signs**: `HermitianGram F d n`, congruence invariance `det(gᴴ H g).re = Nm(det g) * (det H).re`, the orthogonal direct sum law `ε(H₁ ⊕ H₂) = ω(-1)^(m * n) * ε(H₁) * ε(H₂)`, hyperbolic plane sign stability `ε(H ⊕ J₂) = ε(H)`, exhaustive realization of both sign fibers in every positive rank when `ω` is nontrivial, and split-extension collapse over `QuadraticAlgebra F 1 0`.
3. **Rallis doubling Hermitian spaces and diagonal Lagrangian splitting**: the rank-`2n` doubling form `H ⊕ (-H)`, conjugate symmetry of the sesquilinear pairing, identical vanishing on the rank-`n` diagonal Lagrangian `Δ_n = {(v, v)}`, canonical normalized Hasse–Kudla sign `+1`, and explicit `GL_{2n}` congruence to the standard split hyperbolic matrix.

**Main declarations**

- `WeilRepresentation.HermitianHasseSign.QuadraticNormSign`
- `WeilRepresentation.HermitianHasseSign.realGaussianNormSign`
- `WeilRepresentation.HermitianHasseSign.ratThreeAdicNormSign`
- `WeilRepresentation.HermitianHasseSign.HermitianGram`
- `WeilRepresentation.HermitianHasseSign.realSplitRankTwoGram`
- `WeilRepresentation.HermitianHasseSign.ratDefiniteRankThreeGram`
- `WeilRepresentation.HermitianHasseSign.hasseSign_ground_hermitianGrams`
- `WeilRepresentation.HermitianHasseSign.HermitianGram.hasseSign_congruenceGram`
- `WeilRepresentation.HermitianHasseSign.HermitianGram.hasseSign_orthogonalSumGram`
- `WeilRepresentation.HermitianHasseSign.exists_complementary_gram_pair`
- `WeilRepresentation.HermitianHasseSign.split_hasseSign_collapse`
- `WeilRepresentation.HermitianHasseSign.rallisDoubling_isotropic_on_diagLagrangian`
- `WeilRepresentation.HermitianHasseSign.rallisDoubling_congruent_splitHyperbolic`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Hermitian Discriminant Signs, Rallis Doubling Spaces, and Lagrangian Splitting. (35 declarations; Sun & Zhu 2014; Gan & Ichino 2013)

**Sources**: [Brylinski 1993](https://doi.org/10.1007/978-0-8176-4731-5), *Loop Spaces, Characteristic Classes and Geometric Quantization*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Sun & Zhu 2014](https://doi.org/10.1090/s0894-0347-2014-00817-1), *Conservation relations for local theta correspondence*; [Gan & Ichino 2013](https://doi.org/10.1007/s00222-013-0460-5), *Formal degrees and local theta correspondence*


### Hermitian Witt Towers and the Complementary Doubling Witt-Index Obstruction

`PaperLib.RepresentationTheory.WeilRepresentation.HermitianWittTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WeilRepresentation/HermitianWittTower.lean) · 43 public theorems · 39 definitions · 1,244 lines

Flags: 1 formalization caveat

This module develops the linear-algebraic theory of Hermitian $\star$-sesquilinear spaces, $r$-fold hyperbolic spaces $\mathbb{H}_E^r$, Witt's exact isotropic-rank theorem $\mathrm{wittIndex}(H_0 \perp \mathbb{H}_E^r) = r$, complementary Hermitian Witt towers of even and odd dimension parity, and the fundamental Sun–Zhu doubling Witt-index obstruction $\mathrm{wittIndex}(W_{r_+}^+ \oplus (-W_{r_-}^-)) = r_+ + r_- = (n_+ + n_-)/2 - 1$, following M. Harris, S. S. Kudla, and W. J. Sweet (*Theta dichotomy for unitary groups*, J. Amer. Math. Soc. 9 (1996), 941–1004), S. S. Kudla and S. Rallis (*On first occurrence in the local theta correspondence*, Ohio State Univ. Math. Res. Inst. Publ. 11, de Gruyter, 2005, 273–308), and B. Sun and C.-B. Zhu (*Conservation relations for local theta correspondence*, J. Amer. Math. Soc. 28 (2015), 939–983).

**Main declarations**

- **Hermitian sesquilinear forms, hyperbolic spaces, and exact Witt index**: `prodFinLinearEquiv`, `diagonalIsotropicMap`, `orthogonalSumSesq`, `hyperbolicPlaneSesq`, `hyperbolicSpaceSesq`, `IsAnisotropicSesq`, `IsIsotropicMap`, `SesqIsometry`, `sesqWittIndex`, `negHyperbolicSpaceIsometry`, `hyperbolicSpaceJoinIsometry`, `isotropicRank_le_of_anisotropic_orthSum`, `sesqWittIndex_orthSum_hyperbolic`, `sesqWittIndex_congr`.
- **Complementary Hermitian Witt towers and opposite-difference Witt-index obstruction**: `NonNormScalar`, `complexMinusOneNonNorm`, `complexMinusTwoNonNorm`, `rankOneHermitianForm`, `binaryNormPlaneForm`, `isAnisotropicSesq_binaryNormPlaneForm`, `complexHyperbolicSwapIsometry`, `complexNormPlanePhaseIsometry`, `HermitianWittTower`, `ComplementaryWittPair`, `evenComplementaryWittPair`, `oddComplementaryWittPair`, `complexSplitEvenWittTower`, `complexAnisotropicPlaneWittTower`, `complexEvenComplementaryPair`, `complexOddComplementaryPair`, `ComplementaryWittPair.stepDim_parity_eq`, `ComplementaryWittPair.stepDim_add_eq`, `ComplementaryWittPair.diffDecompIsometry`, `ComplementaryWittPair.sesqWittIndex_diffForm`, `ComplementaryWittPair.sesqWittIndex_diffForm_lt_of_sum_le_two_mul`, `complex_ground_isometries_properties`, `complex_ground_wittTowers_dims`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Hermitian Witt Towers and the Complementary Doubling Witt-Index Obstruction. (43 declarations; Sun & Zhu 2014; Gan & Ichino 2013)

**Sources**: [Brylinski 1993](https://doi.org/10.1007/978-0-8176-4731-5), *Loop Spaces, Characteristic Classes and Geometric Quantization*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Sun & Zhu 2014](https://doi.org/10.1090/s0894-0347-2014-00817-1), *Conservation relations for local theta correspondence*; [Gan & Ichino 2013](https://doi.org/10.1007/s00222-013-0460-5), *Formal degrees and local theta correspondence*


### Kashiwara–Vergne Highest-Weight Lift for Compact–Hermitian Unitary Dual Pairs

`PaperLib.RepresentationTheory.WeilRepresentation.KashiwaraWeightLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WeilRepresentation/KashiwaraWeightLift.lean) · 95 public theorems · 60 definitions · 1,432 lines

Formalizes the highest-weight correspondence of Kashiwara–Vergne (1978, Theorem 7.2) and Howe (1989, Theorem 8) for `(U(m), U(r, s))`: bounded-depth `U(m)` signatures (`kashiwaraSigEquiv`), the `[Field K] [CharZero K]` highest-weight shift `kvShiftedWeight` on `U(r) × U(s)` with `Fin.rev` dominance preservation, injectivity, parity/support image characterization, and `(r, s) ↔ (s, r)` duality, Harish-Chandra holomorphic discrete series stability (`r + s ≤ m`) and Capelli–Casimir matching (`casimirHermitian_eq_unitary`), tube-domain Gaussian test weights, pluriharmonic bideterminants, guarded metaplectic factors, sharpness counterexamples, and closed `0`-binder ground realizations at `(4, 2, 2)` and `(5, 3, 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`subGuard`, `subGuard_self`, `add_subGuard_eq`, `subGuard_add_right`, `subGuard_le_left`, `IsDominantNat`, `IsDominantInt`, `IsDominantField`, `isDominantNat_const`, `isDominantNat_zero`, `isDominantInt_zero`, `posSupportLen`, `negSupportLen`, `posSupportLen_le`, `negSupportLen_le`, `posSupportLen_zero`, `negSupportLen_zero`, `lt_posSupportLen_iff`, `lt_negSupportLen_iff`, `eq_zero_iff_posSupportLen_le`, `BipartiteSig`, `bipartiteSig_ext`, `zero_posPart`, `zero_negPart`, `IsKashiwaraSig`, `isKashiwaraSig_zero`, `isKashiwaraSig_of_stable`, `extendPos`, `extendNeg`, `extendPos_zero`, `extendNeg_zero`, `extendPos_antitone`, `extendNeg_monotone`, `toUnitarySig`, `toUnitarySig_zero`, `extendPos_or_extendNeg_eq_zero`, `isDominantInt_toUnitary`, `posDepthInt`, `negDepthInt`, `posDepthInt_add_negDepthInt_le` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Kashiwara–Vergne Highest-Weight Lift for Compact–Hermitian Unitary Dual Pairs. (95 declarations; Howe 1989; Kashiwara & Vergne 1978)

**Sources**: [Brylinski 1993](https://doi.org/10.1007/978-0-8176-4731-5), *Loop Spaces, Characteristic Classes and Geometric Quantization*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Howe 1989](https://doi.org/10.1090/s0894-0347-1989-0985172-6), *Transcending Classical Invariant Theory*; [Kashiwara & Vergne 1978](https://doi.org/10.1007/bf01389900), *On the Segal-Shale-Weil representations and harmonic polynomials*


### Pluriharmonic Fock Polynomials for Compact-Hermitian Unitary Dual Pairs

`PaperLib.RepresentationTheory.WeilRepresentation.VergneHarmonicPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WeilRepresentation/VergneHarmonicPoly.lean) · 78 public theorems · 40 definitions · 1,421 lines

This module formalizes foundational Fock-space polynomial calculus motivated by the Kashiwara--Vergne (1978) and Howe (1989) theory for $(\mathrm{U}(m), \mathrm{U}(r, s))$: guarded arithmetic and unit inversions, bimodule matrix coordinates, bigraded Fock polynomials and mixed Laplacians, left $\mathrm{GL}_m(\mathbb{C})$ contragredient equivariance and right $\mathrm{U}(r) \times \mathrm{U}(s)$ stability, bi-degree $(1, 1)$ Fischer harmonic projection, admissible weight pairs and the algebraic Type $A_{m - 1}$ Weyl dimension formula, pluriharmonic determinantal minor products with diagonal-torus weight eigenvalues and linear independence, sharpness counterexamples, and closed ground realizations.

**Public declarations** (extracted from source; the module docstring lists none)

`subGuard`, `subGuard_zero_right`, `add_subGuard_cancel`, `subGuard_irrel`, `subGuard_self`, `subGuard_add_cancel`, `subGuard_succ_one`, `matInvGuard`, `mul_matInvGuard`, `matInvGuard_mul`, `matInvGuard_eq_of_mul_eq_one`, `isUnit_det_conjTranspose`, `fieldDivGuard`, `fieldDivGuard_mul_cancel`, `half_add_half_charZero`, `zpowGuard`, `zpowGuard_zero`, `zpowGuard_natCast`, `zpowGuard_add`, `zpowGuard_two_injective`, `BimodulePair`, `bimodulePair_ext`, `groundPairTwo`, `groundPairThree`, `hermitianGram`, `bilinearPair`, `glLeftPoint`, `unitaryRightPoint`, `hermitianGram_glLeftPoint`, `glLeftPoint_unitary_eq`, `hermitianGram_unitaryRightPoint`, `glLeftPoint_right_comm`, `holoVar`, `antiVar`, `evalBimodule`, `evalBimodule_holoVar`, `evalBimodule_antiVar`, `bidegWeight`, `bidegWeight_inl_add_inr`, `bidegSubmodule` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Kashiwara--Vergne Pluriharmonic Polynomials for Compact-Hermitian Unitary Dual Pairs. (78 declarations; Howe 1989; Kashiwara & Vergne 1978)

**Sources**: [Brylinski 1993](https://doi.org/10.1007/978-0-8176-4731-5), *Loop Spaces, Characteristic Classes and Geometric Quantization*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Howe 1989](https://doi.org/10.1090/s0894-0347-1989-0985172-6), *Transcending Classical Invariant Theory*; [Kashiwara & Vergne 1978](https://doi.org/10.1007/bf01389900), *On the Segal-Shale-Weil representations and harmonic polynomials*


