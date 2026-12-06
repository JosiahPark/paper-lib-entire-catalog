# Padic Langlands Drinfeld

Area `PaperLib.NumberTheory.PadicLanglandsDrinfeld` of DeepMind's PaperLib: 12 modules, 295 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ColmezCorrespondence/BanachPredicates` | 24 | Admissible Unitary Non-Ordinary Banach Representation Predicates on $\mathrm{GL}_2(\mathbb{Q}_p)$ |
| `ColmezCorrespondence/BorelInduction` | 36 | Local Reciprocity, Iwasawa Decomposition, and Continuous Borel Parabolic Induction |
| `CongruenceLevel` | 61 | Congruence Levels, Residual Fiber Representations, and Finite Invariant Length |
| `KisinCohomology` | 8 | Local Galois Cohomology Criteria for Unobstructed `GL₂`-Deformations |
| `KisinLifting` | 8 | Trace-Zero Adjoint Representation and Small-Extension `GL₂`-Lifting |
| `KisinResidualRep` | 1 | Residual `GL₂` Reconstruction for Geometrically Irreducible Pseudorepresentations |
| `PaskunasBlock/FrickeVogt` | 5 | Fricke–Vogt 7-Word Generation for Two-Dimensional Pseudorepresentations |
| `PaskunasBlock/GenericReducibility` | 1 | Principality of the Generic Principal Series Reducibility Ideal |
| `PaskunasBlock/IwahoriOrder` | 12 | Upper-Triangular Iwahori Matrix Orders |
| `PaskunasBlock/NyssenRouquier` | 8 | Commutator Reducibility Ideal and Nyssen–Rouquier Reconstruction |
| `PaskunasBlock/UniversalPseudorep` | 1 | Universal Fixed-Determinant Pseudodeformation Ring of `G_{ℚ_p}` |
| `PhiNModule` | 130 | Hodge–Tate Weight Pairs and Rank-Two `(φ, N, Γ)`-Modules |

### Admissible Unitary Non-Ordinary Banach Representation Predicates on $\mathrm{GL}_2(\mathbb{Q}_p)$

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.ColmezCorrespondence.BanachPredicates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/ColmezCorrespondence/BanachPredicates.lean) · 24 public theorems · 9 definitions · 349 lines

Banach-representation predicates, determinant twists, central characters, non-ordinarity, and continuous Banach equivalence invariance underlying Colmez's $p$-adic local Langlands correspondence for $\mathrm{GL}_2(\mathbb{Q}_p)$.

**Main declarations**

- **Irreducibility, Schur endomorphisms, and central characters**: `IsTopIrreducibleBanach`, `HasScalarContinuousEnd`, `HasGL2CentralChar`, `twistDetBanach`, `HasGL2CentralChar.unique`, `HasGL2CentralChar.twistDetBanach`, `exists_hasGL2CentralChar_of_hasScalarContinuousEnd`.
- **Admissible unitary non-ordinary Banach representations**: `IsAdmissibleUnitaryAbsIrredBanach`, `IsOrdinaryBanach`, `IsNonOrdinaryBanach`, `IsNonOrdinaryAdmissibleBanach`.
- **Continuous Banach equivalence and invariance**: `IsContBanachEquiv`, `IsContBanachEquiv.refl`, `IsContBanachEquiv.symm`, `IsContBanachEquiv.trans`, `IsContBanachEquiv.isAdmissibleBanach_iff`, `IsContBanachEquiv.isTopIrreducibleBanach_iff`, `IsContBanachEquiv.hasScalarContinuousEnd_iff`, `IsContBanachEquiv.not_finiteDimensional_iff`, `IsContBanachEquiv.hasGL2CentralChar_iff`, `IsContBanachEquiv.isOrdinaryBanach_iff`, `IsContBanachEquiv.isNonOrdinaryBanach_iff`, `isAdmissibleUnitaryAbsIrredBanach_iff_of_linearIsometryEquiv`, `isNonOrdinaryAdmissibleBanach_iff_of_linearIsometryEquiv`.

**Literature-linked results**

- *theorem, close match* — Uniqueness and determinant-twist laws for GL_2(Q_p) central characters together with invariance of admissibility, topological irreducibility, and non-ordinarity under continuous Banach equivalences. (24 declarations; Schneider & Teitelbaum 2002; Colmez 2010; Paškūnas 2013)

**Sources**: [Schneider & Teitelbaum 2002](https://doi.org/10.1007/bf02784538), *Banach space representations and Iwasawa theory*; [Colmez 2010](https://openalex.org/W609610580), *Représentations de GL2(Qp) et (phi, Gamma)-modules*; [Paškūnas 2013](https://doi.org/10.1007/s10240-013-0049-y), *The image of Colmez's Montreal functor*; [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*


### Local Reciprocity, Iwasawa Decomposition, and Continuous Borel Parabolic Induction

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.ColmezCorrespondence.BorelInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/ColmezCorrespondence/BorelInduction.lean) · 36 public theorems · 21 definitions · 763 lines

Foundations (under standard Lean axioms) for Colmez's $p$-adic local Langlands correspondence and Breuil--Colmez unitary Banach completions of locally algebraic Steinberg representations on $\mathrm{GL}_2(\mathbb{Q}_p)$:

- **Local reciprocity and $2$-dimensional Galois representations**: `gl2DetHom`, `norm_eq_one_of_continuousMonoidHom_compact`, `recGeom`, `abelianizedLocalCyclotomicCharacter_recGeom_padic`, `padicCyclotomicChar`, `galoisCharToLocal`, `norm_galoisCharToLocal_eq_one`, `galoisDetCentralChar`, `AbsIrredPadicGaloisRep`, `IsConjGaloisRep`, `galoisRepToRep`, `twistGaloisRep`, `isAbsIrreducibleOnSubgroup_twistGaloisRep`, `twistAbsIrred`, `galoisDetCentralChar_twistGaloisRep`.
- **$\mathrm{GL}_2(\mathbb{Z}_p)$, Iwasawa decomposition, and continuous Borel parabolic induction**: `gl2PadicIntOpenSubgroup`, `compactSpace_gl2PadicIntOpenSubgroup`, `lowerUnipGL2`, `weylLowerGL2`, `lowerUnipGL2_mem_padicInt`, `weylLowerGL2_mem_padicInt`, `iwasawaK`, `iwasawaB`, `iwasawa_mul`, `exists_borel_mul_padicInt`, `isOpen_norm10_le_norm11`, `ContBorelIndSubmodule`, `ContBorelIndCarrier`, `isClosed_contBorelIndSubmodule`, `contBorelParabolicInd`, `isBanachNormUnitary_contBorelParabolicInd`, `isAdmissibleBanach_of_padicInt_isometry`, `isAdmissibleBanach_contBorelParabolicInd`.

**Main declarations**

- `PadicLanglands.gl2DetHom`, `PadicLanglands.recGeom`, `PadicLanglands.abelianizedLocalCyclotomicCharacter_recGeom_padic`, `PadicLanglands.padicCyclotomicChar`, `PadicLanglands.galoisCharToLocal`, `PadicLanglands.norm_eq_one_of_continuousMonoidHom_compact`, `PadicLanglands.norm_galoisCharToLocal_eq_one`, `PadicLanglands.galoisDetCentralChar`, `PadicLanglands.AbsIrredPadicGaloisRep`, `PadicLanglands.IsConjGaloisRep`, `PadicLanglands.galoisRepToRep`, `PadicLanglands.twistGaloisRep`, `PadicLanglands.twistAbsIrred`, `PadicLanglands.galoisDetCentralChar_twistGaloisRep`.
- `PadicLanglands.gl2PadicIntOpenSubgroup`, `PadicLanglands.compactSpace_gl2PadicIntOpenSubgroup`, `PadicLanglands.lowerUnipGL2`, `PadicLanglands.weylLowerGL2`, `PadicLanglands.lowerUnipGL2_mem_padicInt`, `PadicLanglands.weylLowerGL2_mem_padicInt`, `PadicLanglands.iwasawaK`, `PadicLanglands.iwasawaB`, `PadicLanglands.iwasawa_mul`, `PadicLanglands.exists_borel_mul_padicInt`, `PadicLanglands.isOpen_norm10_le_norm11`, `PadicLanglands.ContBorelIndSubmodule`, `PadicLanglands.ContBorelIndCarrier`, `PadicLanglands.isClosed_contBorelIndSubmodule`, `PadicLanglands.contBorelParabolicInd`, `PadicLanglands.isBanachNormUnitary_contBorelParabolicInd`, `PadicLanglands.isAdmissibleBanach_of_padicInt_isometry`, `PadicLanglands.isAdmissibleBanach_contBorelParabolicInd`.

**Literature-linked results**

- *theorem, close match* — Compatibility of geometric local reciprocity with the p-adic cyclotomic character, Iwasawa decomposition for GL_2(Q_p), and unitary admissibility of continuous Borel parabolic induction. (36 declarations; Schneider & Teitelbaum 2002; Colmez 2010; Breuil 2003)

**Sources**: [Colmez 2010](https://openalex.org/W609610580), *Représentations de GL2(Qp) et (phi, Gamma)-modules*; [Schneider & Teitelbaum 2002](https://doi.org/10.1007/bf02784538), *Banach space representations and Iwasawa theory*; [Breuil 2003](https://doi.org/10.1023/a:1026191928449), *Sur quelques représentations modulaires et p-adiques de GL2(Qp): I*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Congruence Levels, Residual Fiber Representations, and Finite Invariant Length

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.CongruenceLevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/CongruenceLevel.lean) · 61 public theorems · 15 definitions · 726 lines

Flags: 1 formalization caveat

General representation-theoretic infrastructure on `Representation` and `Subrepresentation` for local and $p$-adic Langlands correspondences, Galois deformation fibers, and Drinfeld towers:

1. **Congruence levels**: `HasCongruenceLevelAtMost`, `HasFiniteCongruenceLevel`, and `congruenceLevel` ($\mathrm{niv}_H(\rho)$) over a semiring $R$ and group $G$, with monotonicity, `Representation.Equiv` invariance, and the $\mathbb{Q}^\times$ witness.
2. **Fiber base change, triple tensor, and quotient equivalences**: `idealQuotientFiber`, `residueFieldFiber`, and `externalTensorTriple` via `baseChange` and `externalTensor`, irreducibility transport, and `quotKerEquivOfSurjective` / `quotSubrepEquivOfSurjective`.
3. **Finite invariant length**: `HasFiniteInvariantLength` on `Subrepresentation ρ`, Artinian / finite-dimensional instances, `Equiv.subrepresentationOrderIso`, and DCC failure on $\mathbb{N} \to \mathbb{Q}$.

**Main declarations**

- `Representation.HasCongruenceLevelAtMost`, `Representation.hasCongruenceLevelAtMost_def`, `Representation.hasCongruenceLevelAtMost_iff`, `Representation.hasCongruenceLevelAtMost_iff_le_ker`, `Representation.HasCongruenceLevelAtMost.mono`, `Representation.hasCongruenceLevelAtMost_trivial`, `Representation.hasCongruenceLevelAtMost_one`, `Representation.HasFiniteCongruenceLevel`, `Representation.hasFiniteCongruenceLevel_def`, `Representation.hasFiniteCongruenceLevel_iff`, `Representation.HasCongruenceLevelAtMost.hasFiniteCongruenceLevel`, `Representation.hasFiniteCongruenceLevel_trivial`, `Representation.hasFiniteCongruenceLevel_one`, `Representation.congruenceLevel`, `Representation.congruenceLevel_def`, `Representation.congruenceLevel_trivial`, `Representation.congruenceLevel_one`, `Representation.congruenceLevel_eq_zero_of_not_hasFiniteCongruenceLevel`, `Representation.HasFiniteCongruenceLevel.hasCongruenceLevelAtMost_congruenceLevel`, `Representation.HasCongruenceLevelAtMost.congruenceLevel_le`, `Representation.HasFiniteCongruenceLevel.congruenceLevel_le_iff`, `Representation.Equiv.hasCongruenceLevelAtMost_iff`, `Representation.Equiv.hasFiniteCongruenceLevel_iff`, `Representation.Equiv.congruenceLevel_eq`, `Representation.ratUnitsFiltration`, `Representation.ratUnitsFiltration_def`, `Representation.ratUnitsFiltration_zero`, `Representation.ratUnitsFiltration_succ`, `Representation.antitone_ratUnitsFiltration`, `Representation.not_hasCongruenceLevelAtMost_ratUnits_zero`, `Representation.hasCongruenceLevelAtMost_ratUnits_one`, `Representation.hasFiniteCongruenceLevel_ratUnits`, `Representation.congruenceLevel_ratUnits_eq_one`, `Representation.not_hasFiniteCongruenceLevel_top_ratUnits`, `Representation.idealQuotientFiber`, `Representation.idealQuotientFiber_def`, `Representation.idealQuotientFiber_apply_tmul`, `Representation.residueFieldFiber`, `Representation.residueFieldFiber_def`, `Representation.residueFieldFiber_apply_tmul`, `Representation.baseChangeSubrepresentationOrderIso`, `Representation.isIrreducible_baseChange_iff_of_surjective`, `Representation.IsIrreducible.baseChange_of_surjective`, `Representation.isIrreducible_residueFieldFiber_of_field_iff`, `Representation.IsIrreducible.residueFieldFiber_of_field`, `Representation.isIrreducible_baseChange_idealResidueField_of_field_iff`, `Representation.IsIrreducible.baseChange_idealResidueField_of_field`, `Representation.isSimpleOrder_subrepresentation_idealQuotientFiber_of_field_iff`, `Representation.IsIrreducible.idealQuotientFiber_of_field`, `Representation.externalTensorTriple`, `Representation.externalTensorTriple_def`, `Representation.externalTensor_triple_tmul`, `Representation.IntertwiningMap.quotKerEquivOfSurjective`, `Representation.IntertwiningMap.quotKerEquivOfSurjective_mk`, `Representation.IntertwiningMap.quotSubrepEquivOfSurjective`, `Representation.IntertwiningMap.quotSubrepEquivOfSurjective_mk`, `Representation.HasFiniteInvariantLength`, `Representation.hasFiniteInvariantLength_def`, `Representation.hasFiniteInvariantLength_iff`, `Representation.subrepresentationInvtSubmoduleOrderIso`, `Representation.hasFiniteInvariantLength_iff_invtSubmodule`, `Representation.hasFiniteInvariantLength_of_isArtinian_of_isNoetherian`, `Representation.hasFiniteInvariantLength_of_finiteDimensional`, `Representation.Equiv.subrepresentationOrderIso`, `Representation.Equiv.toSubmodule_subrepresentationOrderIso`, `Representation.Equiv.mem_subrepresentationOrderIso_iff`, `Representation.Equiv.subrepresentationOrderIso_symm`, `Representation.Equiv.hasFiniteInvariantLength_iff`, `Representation.ratSeqScalarRep`, `Representation.ratSeqScalarRep_def`, `Representation.ratSeqScalarRep_apply`, `Representation.hasFiniteInvariantLength_ratUnits`, `Representation.not_wellFoundedLT_subrepresentation_ratSeqScalarRep`, `Representation.not_hasFiniteInvariantLength_ratSeqScalarRep`, `Representation.not_finiteDimensional_nat_arrow_rat`.

**Literature-linked results**

- *theorem, close match* — Monotonicity and equivalence invariance of congruence levels, preservation of irreducibility under surjective base change to residue fibers, and Jordan-Holder finite invariant length criteria. (61 declarations; Bushnell & Henniart 2006; Paškūnas 2013)

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Paškūnas 2013](https://doi.org/10.1007/s10240-013-0049-y), *The image of Colmez's Montreal functor*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Local Galois Cohomology Criteria for Unobstructed `GL₂`-Deformations

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.KisinCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/KisinCohomology.lean) · 8 public theorems · 1 definitions · 711 lines

This module provides local Galois cohomology criteria over `G_{ℚ_p}` (`TauCeti.ClassFieldTheory`) used to prove unobstructedness (`H² = 0`) and construct non-coboundary tangent cocycles (`H¹ ≠ 0`):

1. `padicModPCyclo`, `exists_padicModPCyclo_ne_one`, `exists_padicModPCyclo_sq_ne_one`: the residual mod-`p` cyclotomic character into a characteristic-`p` field `k`.
2. `subsingleton_H2_of_no_equivariant_linearMap`: `k`-linear local Tate duality criterion for `H²(G_{ℚ_p}, V) = 0`.
3. `exists_mem_Z1_not_mem_B1_of_nontrivial`: Tate's local Euler characteristic gives a non-coboundary `1`-cocycle for any nontrivial finite discrete `k`-representation.
4. `exists_two_linIndep_locallyConstant_addHom`: Tate's local Euler characteristic on trivial `ZMod p` produces two linearly independent locally constant homomorphisms `G_{ℚ_p} →+ k`.
5. `exists_cocycle_lift_of_subsingleton_H2`: on-the-nose continuous `1`-cocycle lifting along a short exact sequence with vanishing `H²` on the kernel.

**Public declarations** (extracted from source; the module docstring lists none)

`padicModPCyclo`, `exists_padicModPCyclo_ne_one`, `exists_padicModPCyclo_sq_ne_one`, `subsingleton_H2_of_no_equivariant_linearMap`, `exists_mem_Z1_not_mem_B1_of_nontrivial`, `exists_two_linIndep_locallyConstant_addHom`, `exists_cocycle_lift_of_subsingleton_H2`

**Literature-linked results**

- *theorem, close match* — Local Tate duality vanishing criteria for H^2, Tate local Euler characteristic existence of non-coboundary 1-cocycles, and unobstructed cocycle lifting. (8 declarations; Kisin 2007; Mazur 1989)

**Sources**: [Kisin 2007](https://doi.org/10.1090/s0894-0347-07-00576-0), *Potentially semi-stable deformation rings*; [Mazur 1989](https://doi.org/10.1007/978-1-4613-9649-9_7), *Deforming Galois Representations*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Trace-Zero Adjoint Representation and Small-Extension `GL₂`-Lifting

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.KisinLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/KisinLifting.lean) · 8 public theorems · 3 definitions · 680 lines

This module defines the trace-zero adjoint representation `Ad0Rep ρ₀` (`sl₂(k)`) attached to a residual representation `ρ₀ : G →* GL₂(k)` and proves unobstructed small-extension fixed-determinant lifting (`exists_gl2_lift_of_small_extension`) whenever `H²(G, Ad0Rep ρ₀) = 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`Ad0Rep`, `oneAddNilGL2`, `exists_gl2_lift_of_small_extension`

**Literature-linked results**

- *theorem, close match* — Obstruction-theory lifting of fixed-determinant GL_2-representations across small local ring extensions when H^2 of the trace-zero adjoint vanishes. (8 declarations; Mazur 1989; Kisin 2007)

**Sources**: [Mazur 1989](https://doi.org/10.1007/978-1-4613-9649-9_7), *Deforming Galois Representations*; [Kisin 2007](https://doi.org/10.1090/s0894-0347-07-00576-0), *Potentially semi-stable deformation rings*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Residual `GL₂` Reconstruction for Geometrically Irreducible Pseudorepresentations

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.KisinResidualRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/KisinResidualRep.lean) · 1 public theorems · 1 definitions · 974 lines

This module constructs a surjective `k`-algebra homomorphism `k[G] ↠ M₂(k)` and a locally constant residual representation `ρ₀ : G →* GL₂(k)` realizing any locally constant geometrically irreducible `2`-dimensional pseudorepresentation `P₀` over a finite field `k` of odd characteristic (`exists_surj_gl2_of_geomIrreducible`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_surj_gl2_of_geomIrreducible`

**Literature-linked results**

- *theorem, close match* — Realization of a locally constant geometrically irreducible two-dimensional pseudorepresentation over an odd-characteristic finite field by a surjective group-algebra homomorphism onto M_2(k). (1 declaration; Rouquier 1996; Chenevier 2014; Paškūnas 2013)

**Sources**: [Rouquier 1996](https://doi.org/10.1006/jabr.1996.0083), *Caractérisation des caractères et Pseudo-caractères*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Paškūnas 2013](https://doi.org/10.1007/s10240-013-0049-y), *The image of Colmez's Montreal functor*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Fricke–Vogt 7-Word Generation for Two-Dimensional Pseudorepresentations

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.PaskunasBlock.FrickeVogt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/PaskunasBlock/FrickeVogt.lean) · 5 public theorems · 4 definitions · 477 lines

For a 3-generated group `H = ⟨g₀, g₁, g₂⟩`, every trace value `P.trace x` (`x ∈ H`) of a two-dimensional pseudorepresentation `P` over any commutative ring `A` is determined by `P.det` and the seven traces on the Fricke–Vogt words `g₀, g₁, g₂, g₀ g₁, g₀ g₂, g₁ g₂, g₀ g₁ g₂`, and lies in the `Λ`-subalgebra generated by those seven traces whenever `P.det` takes values in the image of `Λ → A`.

**Main declarations**

- `PadicLanglands.frickeWord`
- `PadicLanglands.frickeWord_closure_pred`
- `PadicLanglands.pseudorep_trace_eq_of_frickeWord`
- `PadicLanglands.pseudorep_trace_mem_adjoin_frickeWord`
- `PadicLanglands.eq_of_isLocallyConstant_of_dense_subgroup`
- `PadicLanglands.mem_of_isLocallyConstant_of_dense_subgroup`

**Literature-linked results**

- *theorem, close match* — Generation of all two-dimensional pseudorepresentation traces on a 3-generated group (and dense profinite closures) by the seven Fricke-Vogt words. (5 declarations; Magnus 1980; Chenevier 2014)

**Sources**: [Magnus 1980](https://doi.org/10.1007/bf01214715), *Rings of Fricke characters and automorphism groups of free groups*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Principality of the Generic Principal Series Reducibility Ideal

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.PaskunasBlock.GenericReducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/PaskunasBlock/GenericReducibility.lean) · 1 public theorems · 6 definitions · 1,276 lines

For a prime `p > 3`, a finite field `k` of characteristic `p`, a complete Noetherian local ring `(R, 𝔪_R)` with surjective residue map `res : R →+* k`, and a two-dimensional pseudorepresentation `P : Pseudorep G_{ℚ_p} R` that is locally constant modulo every power `𝔪_R^(n+1)` and reduces modulo `𝔪_R` to `χ₁ + χ₂` with `χ₁ ≠ χ₂`, `χ₁ ≠ χ₂ * χ̄_cyc`, and `χ₂ ≠ χ₁ * χ̄_cyc`, this module constructs the Peirce corner reducibility ideal `r ⊆ R` and proves that `r` is principal:

1. Local Galois cohomology bound (`finrank_z1Norm_le_one`): Tate's local Euler characteristic formula and local Tate duality give `dim_k Z¹_norm(G_{ℚ_p}, k(ψ)) ≤ 1` for every locally constant character `ψ : G_{ℚ_p} →* kˣ` with `ψ ≠ 1`, `ψ ≠ χ̄_cyc`.
2. Henselian idempotent and Peirce corner pairing: lifting the distinct residual eigenvalues of `g₀` via `TauCeti.IsAdicComplete.henselianLocalRing` produces an idempotent `e` in the trace radical quotient of `MonoidAlgebra R G_{ℚ_p}`, whose Bellaïche–Chenevier corner pairing generates a reducibility ideal `r`.
3. Artin–Rees and Nakayama principality: Artin–Rees gives local constancy of the normalized corner pairing modulo `𝔪_R · r`, the left/right bimodule cocycle identities collapse its image in `r / 𝔪_R r` to a line over `k`, and Nakayama's lemma concludes `r = Ideal.span {c}`.

**Main declarations**

- `PadicLanglands.exists_principal_reducibilityIdeal_genericPrincipal`

**Literature-linked results**

- *theorem, close match* — Principality of the reducibility ideal of a two-dimensional pseudodeformation in the generic principal-series residual block. (1 declaration; Paškūnas 2013; Chenevier 2014)

**Sources**: [Paškūnas 2013](https://doi.org/10.1007/s10240-013-0049-y), *The image of Colmez's Montreal functor*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Upper-Triangular Iwahori Matrix Orders

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.PaskunasBlock.IwahoriOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/PaskunasBlock/IwahoriOrder.lean) · 12 public theorems · 4 definitions · 476 lines

For a commutative ring `R`, an integer `d : ℕ`, and an ideal `r : Ideal R`, this module defines the upper-triangular Iwahori order `iwahoriSubalgebra R d r ⊆ Matrix (Fin d) (Fin d) R` consisting of matrices whose strictly subdiagonal entries lie in `r`, and proves its structural properties:

- Finiteness over Noetherian `R` (`iwahoriSubalgebra_finite`).
- Canonical center isomorphism `R ≃ Subring.center (iwahoriSubalgebra R d r)` when `1 ≤ d` (`bijective_algebraMap_center_iwahoriSubalgebra`).
- Residual diagonal quotient `(k ⊗[R] iwahoriSubalgebra R d r) ↠ (Fin c → k)` and non-simplicity when `2 ≤ d` and `r ≤ ker (algebraMap R k)` (`exists_surjective_iwahoriResidualHom`, `not_isSimpleRing_iwahoriResidual`).
- Explicit matrix splitting `Lx ⊗[R] iwahoriSubalgebra R d r ≃ₐ[Lx] Matrix (Fin d) (Fin d) Lx` for every field specialization `Algebra R Lx` with `¬ r ≤ RingHom.ker (algebraMap R Lx)` (`iwahoriBaseChangeAlgEquiv`).

**Main declarations**

- `PadicLanglands.iwahoriSubalgebra`
- `PadicLanglands.iwahoriSubalgebra_finite`
- `PadicLanglands.bijective_algebraMap_center_iwahoriSubalgebra`
- `PadicLanglands.exists_surjective_iwahoriResidualHom`
- `PadicLanglands.not_isSimpleRing_iwahoriResidual`
- `PadicLanglands.iwahoriBaseChangeAlgEquiv`

**Literature-linked results**

- *theorem, close match* — Module finiteness, center bijectivity, surjective diagonal residual projections, and non-simplicity of residual Iwahori matrix orders. (12 declarations; Paškūnas 2013; Bushnell & Henniart 2006)

**Sources**: [Paškūnas 2013](https://doi.org/10.1007/s10240-013-0049-y), *The image of Colmez's Montreal functor*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Commutator Reducibility Ideal and Nyssen–Rouquier Reconstruction

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.PaskunasBlock.NyssenRouquier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/PaskunasBlock/NyssenRouquier.lean) · 8 public theorems · 3 definitions · 725 lines

For a two-dimensional pseudorepresentation `P : GaloisDeformation.Pseudorep G R` of a group `G` over a commutative ring `R`, this module defines the commutator reducibility ideal `commutatorReducibilityIdeal P`, generated by `P.trace (g * h * l) - P.trace (g * l * h)`, and proves over any algebraically closed field `Ω` with `(2 : Ω) ≠ 0`:

- Commutativity criterion: `P` is a sum of two unit-valued characters `G →* Ωˣ` if and only if `∀ g h l : G, P.trace (g * h * l) = P.trace (g * l * h)` (`exists_ofCharacters_iff_forall_trace_comm`).
- Nyssen–Rouquier reconstruction: if `P` is not a sum of two unit-valued characters over `Ω`, then `P = GaloisDeformation.Pseudorep.ofGL2 ρ` for an absolutely irreducible representation `ρ : G →* GL (Fin 2) Ω` (`exists_absIrreducible_ofGL2_of_not_ofCharacters`).
- Burnside criterion: an absolutely irreducible `GL_2`-representation over a field `k` has a nonvanishing trace commutator over `k` (`exists_trace_comm_ne_of_isAbsIrreducible`).
- Universal reducibility ideal property of `commutatorReducibilityIdeal` when `IsUnit (2 : R)` (`commutatorReducibilityIdeal_le_ker_iff_geomReducible`) and unit-ideal collapse for residual absolutely irreducible lifts (`commutatorReducibilityIdeal_eq_top_of_isAbsIrreducible`).

**Main declarations**

- `PadicLanglands.commutatorReducibilityIdeal`
- `PadicLanglands.exists_ofCharacters_iff_forall_trace_comm`
- `PadicLanglands.exists_absIrreducible_ofGL2_of_not_ofCharacters`
- `PadicLanglands.exists_trace_comm_ne_of_isAbsIrreducible`
- `PadicLanglands.commutatorReducibilityIdeal_le_ker_iff_geomReducible`
- `PadicLanglands.commutatorReducibilityIdeal_eq_top_of_isAbsIrreducible`

**Literature-linked results**

- *theorem, close match* — Characterization of geometric reducibility via the commutator reducibility ideal and reconstruction of absolutely irreducible GL_2-representations over algebraically closed fields. (8 declarations; Rouquier 1996; Chenevier 2014)

**Sources**: [Rouquier 1996](https://doi.org/10.1006/jabr.1996.0083), *Caractérisation des caractères et Pseudo-caractères*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*


### Universal Fixed-Determinant Pseudodeformation Ring of `G_{ℚ_p}`

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.PaskunasBlock.UniversalPseudorep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/PaskunasBlock/UniversalPseudorep.lean) · 1 public theorems · 2 definitions · 1,012 lines

This module constructs the complete Noetherian local universal fixed-determinant two-dimensional pseudodeformation ring `(Rps, resMap, Puniv)` of `G_{ℚ_p}` for any prime `p`, nonarchimedean local field `L`, locally constant residual pseudorepresentation `P₀ : Pseudorep G_{ℚ_p} 𝓀[L]`, and continuous determinant lift `ζ : G_{ℚ_p} →ₜ* 𝒪[L]ˣ` lifting `P₀.det`.

**Main declarations**

- `PadicLanglands.exists_universal_fixedDet_pseudodeformation_ring`

**Literature-linked results**

- *theorem, close match* — Existence of a complete Noetherian local universal fixed-determinant two-dimensional pseudodeformation ring for the absolute Galois group of Q_p. (1 declaration; Chenevier 2014; Paškūnas 2013; Mazur 1989)

**Sources**: [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Paškūnas 2013](https://doi.org/10.1007/s10240-013-0049-y), *The image of Colmez's Montreal functor*; [Mazur 1989](https://doi.org/10.1007/978-1-4613-9649-9_7), *Deforming Galois Representations*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Hodge–Tate Weight Pairs and Rank-Two `(φ, N, Γ)`-Modules

`PaperLib.NumberTheory.PadicLanglandsDrinfeld.PhiNModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicLanglandsDrinfeld/PhiNModule.lean) · 130 public theorems · 29 definitions · 1,087 lines

Algebraic and combinatorial foundations for ordered integer Hodge–Tate weight pairs and rank-two `(φ, N, Γ)`-modules over coefficient fields at a nonzero Frobenius-monodromy scale:

- **Hodge–Tate weight pairs (`\label{def:pld-hodge-tate-weights}`, `\label{prop:pld-weight-pair-properties}`)**: `PadicLanglands.HodgeTateWeight`, invariants `gap`, `symPowerDeg`, and `totalWeight`, diagonal twist `shift`, coordinate `swap`, two-step tuple `toAlgTuple` and inverse `algTupleToHT`, bridge `toDominantWeight` into `TauCeti.DominantWeight 2`, descending/ascending regularity predicates, and strict regime separations across `ℤ²`;
- **Rank-two `(φ, N, Γ)`-modules (`\label{def:pld-rank-two-phin-module}`, `\label{thm:pld-rank-two-phin-classification}`)**: `PadicLanglands.PhiNGaloisModule` over a field `L` and monoid `Γ`, scale predicate `IsRankTwoAtScale`, Frobenius `twist`, stable subspaces, irreducibility, special non-exceptionality, `q`-exceptionality, inertial type kinds `PadicLanglands.InertialTypeKind`, monodromy filtration `im N ⊆ ker N` and rank-one coincidence `im N = ker N` when `N ≠ 0`, pairwise mutual exclusion, explicit models in all three regimes, and the irreducible quarter-turn representation `PadicLanglands.ratQuarterTurnRep`.

**Main declarations**

- `PadicLanglands.HodgeTateWeight`, `gap`, `symPowerDeg`, `totalWeight`, `shift`, `swap`, `toAlgTuple`, `PadicLanglands.algTupleToHT`, `toDominantWeight`
- `HodgeTateWeight.IsRegularDominant`, `IsVeryRegularDominant`, `IsEffectiveDominant`, `IsRegularAscending`, `IsVeryRegularAscending`, `IsEffectiveAscending`
- `PadicLanglands.PhiNGaloisModule`, `IsRankTwoAtScale`, `twist`, `IsStableSubspace`, `IsIrreducible`, `IsSpecialNonExceptional`, `IsExceptional`, `PadicLanglands.InertialTypeKind`, `InertialTypeKind.IsSpecial`
- `IsRankTwoAtScale.monodromy_eq_zero_of_isIrreducible`, `finrank_ker_monodromy_eq_one`, `finrank_range_monodromy_eq_one`, `range_monodromy_eq_ker_monodromy`
- `PadicLanglands.specialPhiNGaloisModule`, `exceptionalPhiNGaloisModule`, `ratQuarterTurnEquiv`, `irreducibleRotPhiNGaloisModule`, `ratQuarterTurnRep`, `isIrreducible_ratQuarterTurnRep`

**Literature-linked results**

- *theorem, close match* — Combinatorics of dominant Hodge-Tate weights together with monodromy kernel-range equalities and trichotomy between irreducible, special non-exceptional, and exceptional rank-two (phi, N)-modules. (130 declarations; Berger 2002; Breuil 2003; Colmez 2010)

**Sources**: [Berger 2002](https://doi.org/10.1007/s002220100202), *Représentations p-adiques et équations différentielles*; [Berger 2008](https://doi.org/10.2140/ant.2008.2.91), *Construction de (φ, Γ)-modules: représentations p-adiques et B-paires*; [Colmez 2010](https://openalex.org/W609610580), *Représentations de GL2(Qp) et (phi, Gamma)-modules*; [Breuil 2003](https://doi.org/10.1017/s1474748003000021), *Sur quelques représentations modulaires et p-adiques de GL2(Qp). II*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


