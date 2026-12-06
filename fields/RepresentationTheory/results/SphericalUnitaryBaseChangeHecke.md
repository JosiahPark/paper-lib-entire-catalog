# Spherical Unitary Base Change Hecke

Area `PaperLib.RepresentationTheory.SphericalUnitaryBaseChangeHecke` of DeepMind's PaperLib: 5 modules, 204 public theorems, 81 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CayleyLieDescent` | 59 | Cayley Transform and Lie Algebra Descent for Unitary Groups |
| `QuadraticNormCount` | 26 | Unramified Quadratic DVR Norm-Fiber Counting |
| `SplitBaseChange` | 29 | Split-Place Twisted Base-Change Matching |
| `UnramifiedBaseChange` | 33 | Unramified Base-Change Unit Matching on `U(1)` and `U(1, 1)` |
| `UnramifiedFundamentalLemma` | 57 | Unramified Endoscopic Fundamental Lemma for `U(1) × U(1) → U(1, 1)` |

### Cayley Transform and Lie Algebra Descent for Unitary Groups

`PaperLib.RepresentationTheory.SphericalUnitaryBaseChangeHecke.CayleyLieDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SphericalUnitaryBaseChangeHecke/CayleyLieDescent.lean) · 59 public theorems · 12 definitions · 1,273 lines

This module develops the algebraic and measure-theoretic Cayley descent from unitary groups to their Lie algebras, together with the comparison of group and Lie-algebra Weyl discriminants and endoscopic resultant transfer factors.

**Main results**

- **Unitary Lie algebra**: `UnitaryEndoscopy.IsUnitaryLie`, closure under linear combinations, Lie brackets, and conjugation by `BruhatTits.unitaryGroup`, and equivalence with `Matrix.IsSkewHermitian` for the standard Hermitian form.
- **Cayley transform**: `UnitaryEndoscopy.cayleyTransform`, `UnitaryEndoscopy.invCayleyTransform`, the bijection `UnitaryEndoscopy.unitaryCayleyEquiv` on `BruhatTits.unitaryGroup`, conjugation equivariance, and centralizer identification.
- **Cayley differential and orbital integral descent**: the exact difference formula `UnitaryEndoscopy.cayleyTransform_sub_cayleyTransform`, the Jacobian determinant `UnitaryEndoscopy.det_cayleyDifferential`, unit-Jacobian preservation `UnitaryEndoscopy.norm_det_cayleyDifferential_eq_one`, and orbital integral descent `UnitaryEndoscopy.orbitalIntegral_cayley_descent` (including on right coset spaces).
- **Weyl discriminants and resultants**: `UnitaryEndoscopy.groupWeylDisc_scalarCayley`, `UnitaryEndoscopy.resultant_prod_X_sub_C`, `UnitaryEndoscopy.groupEndoscopicCross_scalarCayley`, and `UnitaryEndoscopy.transferFactor_cayley_eq_resultant_char`.
- **Non-vacuity witnesses**: explicit `2 × 2` unitary Cayley witness and `1 × 1` resultant transfer-factor witness.
- All results are proved under standard Lean axioms.

**Sources**: [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1–3*; [Langlands & Shelstad 1987](https://doi.org/10.1007/bf01458070), *On the definition of transfer factors*; [Waldspurger 1997](https://doi.org/10.1023/a:1000103112268), *Le lemme fondamental implique le transfert*


### Unramified Quadratic DVR Norm-Fiber Counting

`PaperLib.RepresentationTheory.SphericalUnitaryBaseChangeHecke.QuadraticNormCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SphericalUnitaryBaseChangeHecke/QuadraticNormCount.lean) · 26 public theorems · 13 definitions · 793 lines

For an unramified quadratic extension of a discrete valuation ring `A` with odd finite residue field of cardinality `q`, proves unconditionally under standard Lean axioms by Cayley parametrization and Hensel lifting that every unit norm fiber modulo `ϖ ^ d` (`d ≥ 1`) has cardinality `(q + 1) * q ^ (d - 1)`, together with a concrete instance over `ℤ_[3]`.

**Public declarations** (extracted from source; the module docstring lists none)

`UnramifiedQuadraticDVR`, `residueField`, `residueCard`, `residueCard_pos`, `residueCard_ne_zero`, `modPow`, `quadModPow`, `quadRing`, `quadField`, `ϖQuad`, `ϖQuad_def`, `re_ϖQuad`, `im_ϖQuad`, `ϖ_ne_zero`, `quadToField`, `re_algebraMap_quad`, `im_algebraMap_quad`, `algebraMap_quad_injective`, `quadToModPow`, `re_quadToModPow`, `im_quadToModPow`, `norm_quadToModPow`, `quadToModPow_surjective`, `pow_ϖQuad_re`, `pow_ϖQuad_im`, `quadToModPow_eq_iff`, `isUnit_of_not_dvd_ϖ`, `not_dvd_pow_succ_of_associated`, `dvd_re_and_im_of_dvd_norm`, `exists_eq_pow_mul_unit_quadRing`, `not_isSquare_ε_fractionRing`, `ϖUnit`, `coe_ϖUnit`, `exists_eq_zpow_mul_unit_quadField`, `zpow_ϖUnit_mem_range_iff`, `modPowSuccEquiv`, `card_quadAlg_norm_eq_unit_mod_pow`, `padicIntThreeUnramifiedDVR`, `padicIntThreeUnramifiedDVR_residueCard`

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*


### Split-Place Twisted Base-Change Matching

`PaperLib.RepresentationTheory.SphericalUnitaryBaseChangeHecke.SplitBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SphericalUnitaryBaseChangeHecke/SplitBaseChange.lean) · 29 public theorems · 18 definitions · 544 lines

For a group `G` with an involutive automorphism `θ : G ≃* G`, constructs the orbit equivalence `H_θ(g) \ (G × G) ≃ (H(N_θ(g)) \ G) × G` and proves unconditionally under standard Lean axioms that twisted orbital integrals of `φ₁ ⊗ φ₂` match ordinary orbital integrals of `φ₁ * φ₂^θ` at `N_θ(g)`, specializing to `GL_n(F)` with the anti-diagonal split unitary involution and compactly supported continuous test functions.

**Public declarations** (extracted from source; the module docstring lists none)

`swapTwistedInvolution`, `swapTwistedInvolution_apply`, `swapTwistedInvolution_involutive`, `splitNorm`, `splitNorm_def`, `splitNorm_apply`, `swapTwistedConj`, `swapTwistedConj_def`, `swapTwistedConj_apply`, `swapTwistedConj_one`, `swapTwistedConj_mul`, `splitNorm_swapTwistedConj`, `splitTwistedCentralizer`, `mem_splitTwistedCentralizer_iff`, `ordinaryCentralizer`, `mem_ordinaryCentralizer_iff`, `splitTwistedCentralizerEquiv`, `splitTwistedCentralizerEquiv_apply`, `splitTwistedOrbitEval`, `splitTwistedOrbitEval_mk`, `ordinaryOrbitEval`, `ordinaryOrbitEval_mk`, `splitTwistedOrbitEquiv`, `splitTwistedOrbitEquiv_mk`, `swapTwistedConj_of_splitTwistedOrbitEquiv`, `splitTwistedOrbitEval_eq_of_splitTwistedOrbitEquiv`, `twistedTestFun`, `twistedTestFun_apply`, `leftGroupConv`, `leftGroupConv_apply`, `splitTwistedOrbitalIntegral`, `splitTwistedOrbitalIntegral_def`, `ordinaryOrbitalIntegral`, `ordinaryOrbitalIntegral_def`, `split_twisted_baseChange_matching`, `antiDiagMatrix`, `antiDiagMatrix_apply`, `antiDiagMatrix_mul_self`, `antiDiagGL`, `antiDiagGL_inv` …

**Sources**: [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Clozel 1990](https://doi.org/10.1215/s0012-7094-90-06112-5), *The fundamental lemma for stable base change*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Kottwitz 1986](https://openalex.org/W2115386778), *Base change for unit elements of Hecke algebras*


### Unramified Base-Change Unit Matching on `U(1)` and `U(1, 1)`

`PaperLib.RepresentationTheory.SphericalUnitaryBaseChangeHecke.UnramifiedBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SphericalUnitaryBaseChangeHecke/UnramifiedBaseChange.lean) · 33 public theorems · 15 definitions · 1,218 lines

Proves unconditionally under standard Lean axioms:

1. **Rank-1 (`U(1)`) unramified base-change unit matching**: Galois base-change involution and norm `δ ↦ δ σ(δ)⁻¹` on `Eˣ`, Hilbert's Theorem 90 surjectivity onto `E^1`, and exact twisted coset count (`1` for even valuation, `0` for odd valuation).
2. **Rank-2 (`U(1, 1)`) unramified base-change unit matching**: outer involution `θ(g) = H (g^{σ,⊤})⁻¹ H` on `GL_2(E)` and norm `N(δ) = δ θ(δ)`, the exact lattice identity `g⁻¹ δ θ(g) ∈ GL_2(O_E) ↔ δ • L♯ = L`, lower-triangular shell classification of even (`δ`) and odd (`ϖ δ`) base-change fixed lattices matching `SelfDualFixed` and `PiModularFixed`, and both stable and `κ`-twisted base-change unit matching.

**Public declarations** (extracted from source; the module docstring lists none)

`starUnits`, `coe_starUnits`, `coe_inv_starUnits`, `u1NormOfUnit`, `u1NormOfUnit_def`, `norm_u1NormOfUnit`, `u1BaseChangeInvolution`, `u1BaseChangeInvolution_involutive`, `u1BaseChangeNorm`, `coe_u1BaseChangeNorm`, `u1BaseChangeNorm_mem_normOne`, `u1BaseChangeNorm_twistedConj`, `exists_u1BaseChangeNorm_eq`, `U1BaseChangeOrbit`, `eq_zero_of_zpow_ϖUnit_mul_unit`, `u1BaseChangeOrbitEquivUnit`, `u1BaseChangeOrbit_isEmpty_of_odd`, `u11FormGL`, `u11FormGL_mul_self`, `inv_u11FormGL`, `sigmaTransposeGL_u11FormGL`, `u11BaseChangeInvolution`, `u11BaseChangeInvolution_involutive`, `u11FormGL_mem_stabilizer`, `u11BaseChangeInvolution_smul_stdLattice`, `u11BaseChangeNorm`, `u11BaseChangeNorm_twistedConj`, `mem_stabilizer_twistedConj_iff_smul_dualLat`, `u11BaseChangeNorm_smul_of_smul_dualLat`, `diagGLOfUnits`, `u11BaseChangeNorm_diagGLOfUnits`, `u11BaseChangeNorm_scalar_ϖUnit`, `BaseChangeEvenFixed`, `BaseChangeOddFixed`, `star_ratio_sub_self_eq`, `dvd_im_ratio_iff_dvd_norm_sub`, `isUnit_mk_re_ratio`, `lowerTriGL_baseChange_iff`, `baseChangeLatticeAt`, `baseChangeLatticeAt_eq_iff` …

**Sources**: [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Kottwitz 1986](https://openalex.org/W2115386778), *Base change for unit elements of Hecke algebras*; [Clozel 1990](https://doi.org/10.1215/s0012-7094-90-06112-5), *The fundamental lemma for stable base change*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*


### Unramified Endoscopic Fundamental Lemma for `U(1) × U(1) → U(1, 1)`

`PaperLib.RepresentationTheory.SphericalUnitaryBaseChangeHecke.UnramifiedFundamentalLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SphericalUnitaryBaseChangeHecke/UnramifiedFundamentalLemma.lean) · 57 public theorems · 23 definitions · 1,412 lines

Classifies all self-dual and `ϖ`-modular full-rank lattices in the Bruhat–Tits tree of `U(1, 1)` via lower-triangular Hermite normal form, characterizes fixed lattices of diagonal unitary elements `γ = diag(γ₁, γ₂)`, proves the exact alternating telescoping identity, and establishes the unconditional unit and full spherical Hecke endoscopic fundamental lemmas under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`quadSigma`, `quadSigma_involutive`, `quadSigma_int`, `quadSigma_algebraMap`, `star_ϖQuad`, `quadSigma_ϖUnit`, `u11Form`, `u11Form_def`, `u11Form_det_isUnit`, `u11Form_herm`, `dualLat`, `dualLat_def`, `IsSelfDualLat`, `IsPiModularLat`, `det_map_quad`, `mem_stabilizer_of_entries_det_unit`, `det_unit_of_mem_stabilizer`, `lowerTriGL`, `coe_lowerTriGL`, `coe_inv_lowerTriGL`, `lowerTriGL_smul_eq_iff`, `exists_lowerTriGL_smul_stdLattice`, `coe_scalar_zpow`, `lowerTriGL_dual_eq_scalar_iff`, `lowerTriGL_zero`, `dualLat_stdLattice_eq_self`, `hermitianLatticeAt`, `evenLattice`, `oddLattice`, `hermitianLatticeAt_isSelfDual_of_even`, `hermitianLatticeAt_isPiModular_of_odd`, `evenLattice_isSelfDual`, `oddLattice_isPiModular`, `hermitianLatticeAt_eq_iff`, `hermitianLatticeAt_injective`, `evenLattice_eq_iff`, `oddLattice_eq_iff`, `evenLattice_ne_stdLattice`, `exists_eq_stdLattice_or_evenLattice_of_isSelfDual`, `exists_eq_oddLattice_of_isPiModular` …

**Sources**: [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Waldspurger 1997](https://doi.org/10.1023/a:1000103112268), *Le lemme fondamental implique le transfert*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Clozel 1990](https://doi.org/10.1215/s0012-7094-90-06112-5), *The fundamental lemma for stable base change*


