# Complex Reflection Group

Area `PaperLib.GroupTheory.ComplexReflectionGroup` of DeepMind's PaperLib: 9 modules, 921 public theorems, 218 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Classification` | 20 | The Shephard–Todd Classification of Irreducible Complex Reflection Groups |
| `ComplexBraid` | 58 | Hyperplane Complements, Complex Braid Groups, and BMR Hecke Algebras |
| `Exponents` | 87 | Exponents, Coexponents, Duality, Coincidental Groups, and Hyperplane Arrangement Forms |
| `MolienSeries` | 44 | Exterior-Power Trace Identities and Bigraded and Trigraded Solomon–Molien Series |
| `Monomial` | 99 | Imprimitive Monomial Reflection Groups and Type $A$ Hyperplane Actions |
| `RankTwoGates` | 156 | Clifford–Zauner and Icosahedral Reflection Gates in Rank Two |
| `RankTwoPrimitive` | 191 | Rank-Two Primitive Complex Reflection Groups |
| `RootReflection` | 155 | Linear Reflections, Unitary Root Reflections, and Maximal Reflection Overgroups |
| `ShephardTodd` | 111 | The Shephard–Todd Enumeration and Tabulated Invariants |

### The Shephard–Todd Classification of Irreducible Complex Reflection Groups

`PaperLib.GroupTheory.ComplexReflectionGroup.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/Classification.lean) · 20 public theorems · 11 definitions · 1,468 lines

Flags: **1 megatheorem** (stated, not proved)

This module connects the imprimitive monomial family `ComplexReflectionGroup.imprimitiveGroupG` ($G(de, e, r)$), the Type $A_r$ zero-sum hyperplane actions `ComplexReflectionGroup.permZeroSumLinearEquiv` ($S_{r+1} \curvearrowright H_0(\mathbb{C}, r+1)$), and the $34$ primitive exceptional labels `ComplexReflectionGroup.ShephardToddPrimitive` ($G_4, \ldots, G_{37}$).

**Megatheorems (literature results taken as axioms)**

- `shephard_todd_classification` — Shephard–Todd Classification of Finite Irreducible Complex Reflection Groups [Shephard & Todd 1954; Lehrer & Taylor 2009]

**Main definitions**

- `LinearEquiv.conjMulEquiv`: group isomorphism `(V ≃ₗ[K] V) ≃* (W ≃ₗ[K] W)` induced by `φ : V ≃ₗ[K] W`.

**Main results**

- `LinearEquiv.det_conjMulEquiv`: conjugation by `φ : V ≃ₗ[K] W` preserves `LinearEquiv.det`.
- `ComplexReflectionGroup.card_imprimitiveGroupG1_complex`, `ComplexReflectionGroup.card_imprimitiveGroupG_complex`: exact cardinalities of $G(m, 1, r)$ and $G(de, e, r)$ over $\mathbb{C}$.
- `ComplexReflectionGroup.permZeroSumLinearEquiv_injective`, `ComplexReflectionGroup.card_range_permZeroSumLinearEquiv`, `ComplexReflectionGroup.finrank_zeroSumHyperplane_complex`, `ComplexReflectionGroup.isReflectionGroup_range_permZeroSumLinearEquiv`: Type $A_{n-1}$ faithfulness, exact order $n!$, rank $n - 1$, and reflection generation.
- `ComplexReflectionGroup.shephard_todd_classification`: atomic `megatheorem` formalizing Shephard–Todd (1954).
- `ComplexReflectionGroup.not_order_120_imprimitive_or_shephardTodd_rank_four`: separation of the rank-$4$ symmetric reflection group $S_5$ (order $120$) from all $G(de, e, 4)$ and all rank-$4$ primitive groups $G_{28}, \ldots, G_{32}$.
- `ComplexReflectionGroup.not_isConjugate_groupG8_groupG13`, `ComplexReflectionGroup.not_isConjugate_groupG10_groupG15`: determinant-exponent separations of $G_8$ from $G_{13}$ and $G_{10}$ from $G_{15}$.
- `ComplexReflectionGroup.finite_realization_G4`, `ComplexReflectionGroup.card_realization_G4`, `ComplexReflectionGroup.card_center_realization_G4`, `ComplexReflectionGroup.isIrreducible_realization_G4`, `ComplexReflectionGroup.ground_witness_G4`: concrete normal-$Q_8$ ($\mathrm{SL}_2(\mathbb{F}_3)$) structure and ground witness for $G_4$.
- `ComplexReflectionGroup.not_satisfies_exceptional_imprimitive_G_one_twelve`: separation of the order-$24$ imprimitive group $G(12, 12, 2)$ from every exceptional realization $G_4$–$G_{37}$.
- `ComplexReflectionGroup.ground_witness_imprimitive_G212`, `ComplexReflectionGroup.ground_witness_typeA4`, `ComplexReflectionGroup.sharpness_shephard_todd_hypotheses`: ground witnesses for the imprimitive and Type $A$ branches and sharpness of all four hypotheses of `shephard_todd_classification`.

**Literature-linked results**

- *theorem, close match* — Induced GL-conjugation group isomorphism transporting reflection groups across linear equivalences. (1 declaration; Shephard & Todd 1954; Lehrer & Taylor 2009)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Shephard–Todd classification of finite nontrivial irreducible complex reflection groups into the imprimitive monomial family G(de, e, r), the symmetric Type A_r hyperplane representations, and the 34 primitive exceptional groups G₄, …, G₃₇. (1 declaration; Shephard & Todd 1954; Lehrer & Taylor 2009)
- *theorem, exact match* — Exact group orders of G(m, 1, r), G(de, e, r), and Type A_{n-1}, order-120 separation at rank 4, non-conjugacy of G₈/G₁₃, and rank-2 realization of G₄. (10 declarations; Shephard & Todd 1954; Lehrer & Taylor 2009)

**Sources**: [Lehrer & Taylor 2009](https://openalex.org/W2235671528), *Unitary Reflection Groups*; [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*


### Hyperplane Complements, Complex Braid Groups, and BMR Hecke Algebras

`PaperLib.GroupTheory.ComplexReflectionGroup.ComplexBraid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/ComplexBraid.lean) · 58 public theorems · 33 definitions · 1,259 lines

For a complex normed space $V$ and $W \le \mathrm{GL}_{\mathbb{C}}(V)$, this module builds:

1. `Subgroup.hyperplaneComplement`, `Subgroup.orbitComplement`, `Subgroup.orbitComplementMk`, and `ComplexReflectionGroup.ComplexBraidGroup` ($B(W, x_0) = \pi_1(X(W)/W, \bar{x}_0)$).
2. `Subgroup.hyperplaneStabilizer`, `Subgroup.IsDistinguishedReflection`, `Subgroup.distinguishedReflections`, `Subgroup.meridianLoop`, `Subgroup.IsBraidedReflection`.
3. `ComplexReflectionGroup.DistinguishedConjClass`, `ComplexReflectionGroup.BMRGenericRing`, `ComplexReflectionGroup.bmrParam`, `ComplexReflectionGroup.BMRHeckeRel`, `ComplexReflectionGroup.BMRHeckeAlgebra`, and basepoint-change isomorphisms.
4. `ComplexReflectionGroup.natCard_imprimitiveGroupG_complex`, empty-arrangement contractibility, base case $W = \bot$, and non-reflection sharpness $W = \{\pm \mathrm{id}_{\mathbb{C}^2}\}$.

**Main declarations**

- `Subgroup.hyperplaneComplement`, `Subgroup.orbitComplement`, `Subgroup.orbitComplementMk`, `ComplexReflectionGroup.ComplexBraidGroup`, `ComplexReflectionGroup.complexBraidMulEquivOfPath`, `ComplexReflectionGroup.complexBraidMulEquiv`, `Subgroup.hyperplaneStabilizer`, `Subgroup.IsDistinguishedReflection`, `Subgroup.distinguishedReflections`, `Subgroup.isCyclic_hyperplaneStabilizer`, `Subgroup.meridianLoop`, `Subgroup.existsUnique_isDistinguishedReflection_of_mem_reflectingHyperplanes`, `Subgroup.IsBraidedReflection`, `Subgroup.exists_isBraidedReflection`, `ComplexReflectionGroup.DistinguishedConjClass`, `ComplexReflectionGroup.BMRGenericRing`, `ComplexReflectionGroup.bmrParam`, `ComplexReflectionGroup.BMRHeckeRel`, `ComplexReflectionGroup.BMRHeckeAlgebra`, `ComplexReflectionGroup.bmrHeckeAlgEquivOfPath`, `ComplexReflectionGroup.bmrHeckeAlgEquiv`, `ComplexReflectionGroup.natCard_imprimitiveGroupG_complex`, `ComplexReflectionGroup.bmrHeckeAlgEquivGenericRing`, `ComplexReflectionGroup.bmrHeckeBasisBot`, `ComplexReflectionGroup.not_nonempty_basis_bmrHeckeAlgebra_zpowers_scalarLinearEquiv_neg_one`.

**Literature-linked results**

- *theorem, exact match* — Reflecting hyperplane complement X(W), quotient X(W)/W, complex braid group, cyclic hyperplane stabilizers and distinguished reflections, meridian loops, and BMR Hecke algebra. (10 declarations; Broué, Malle & Rouquier 1998; Lehrer & Taylor 2009)
- *theorem, close match* — Path-connectedness of complex hyperplane complements, basepoint independence of B(W) and H(W), and failure of free rank |W| on the non-reflection group {±I₂}. (5 declarations; Broué, Malle & Rouquier 1998; Lehrer & Taylor 2009)

**Sources**: [Lehrer & Taylor 2009](https://openalex.org/W2235671528), *Unitary Reflection Groups*; [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Broué, Malle & Rouquier 1998](https://doi.org/10.1515/crll.1998.064), *Complex reflection groups, braid groups, Hecke algebras*


### Exponents, Coexponents, Duality, Coincidental Groups, and Hyperplane Arrangement Forms

`PaperLib.GroupTheory.ComplexReflectionGroup.Exponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/Exponents.lean) · 87 public theorems · 17 definitions · 940 lines

Flags: 2 formalization caveats

This module develops the exponent and coexponent numerology of irreducible complex reflection groups across Type $A_m$, the Shephard–Todd imprimitive family $G(de, e, n)$, and all $34$ primitive labels $G_4, \ldots, G_{37}$ (`ShephardToddPrimitive`), proves the exact classifications of duality and coincidental reflection groups, and formalizes reflecting hyperplanes, defining linear forms, and homogeneous arrangement product polynomials bridged to `TauCeti.RepresentationTheory.ReflectingHyperplane`.

**Main declarations**

- `ComplexReflectionGroup.degreeFromExponent`, `ComplexReflectionGroup.reflectionCountFromExponent`, `ComplexReflectionGroup.hyperplaneCountFromCoexponent`, `ComplexReflectionGroup.IsDualityData`, `ComplexReflectionGroup.IsArithProgData`, `ComplexReflectionGroup.IsCoincidentalData`: fundamental invariant degrees, reflection and hyperplane counts, exponent–coexponent duality, arithmetic progressions, and coincidental data.
- `ComplexReflectionGroup.degreeFromExponent_eq_of_arithProg`, `ComplexReflectionGroup.reflectionCountFromExponent_eq_of_arithProg`, `ComplexReflectionGroup.coexponent_eq_of_isCoincidentalData`, `ComplexReflectionGroup.hyperplaneCountFromCoexponent_eq_of_isCoincidentalData`: degree, coexponent, and binomial sum formulas for arithmetic-progression and coincidental tuples.
- `ComplexReflectionGroup.typeAExponent`, `ComplexReflectionGroup.typeACoexponent`, `ComplexReflectionGroup.isCoincidentalData_typeA`, `ComplexReflectionGroup.imprimitiveDegree`, `ComplexReflectionGroup.imprimitiveExponent`, `ComplexReflectionGroup.imprimitiveCoexponent`, `ComplexReflectionGroup.imprimitive_isDualityData_iff`, `ComplexReflectionGroup.imprimitive_isCoincidentalData_iff`: Type $A_m$ and $G(de, e, n)$ exponents, coexponents, and complete `iff` classifications of duality and coincidentalness.
- `ComplexReflectionGroup.ShephardToddPrimitive.isDualityData_iff`, `ComplexReflectionGroup.ShephardToddPrimitive.card_filter_isDualityData`, `ComplexReflectionGroup.ShephardToddPrimitive.isCoincidentalData_iff`, `ComplexReflectionGroup.ShephardToddPrimitive.card_filter_isCoincidentalData`: classification of the $26$ primitive duality groups and $16$ primitive coincidental groups among $G_4, \ldots, G_{37}$.
- `Subgroup.IsReflectingHyperplane`, `Subgroup.reflectingHyperplanes`, `Subgroup.reflectingHyperplanes_eq_linearRepresentation`, `Subgroup.map_mem_reflectingHyperplanes`, `Subgroup.top_notMem_reflectingHyperplanes`: reflecting hyperplanes of $G \le \mathrm{GL}_K(V)$, $G$-equivariance, properness, and the `TauCeti` bridge to `Representation.reflectingHyperplanes`.
- `ComplexReflectionGroup.IsDefiningLinearForm`, `ComplexReflectionGroup.evalBasis`, `ComplexReflectionGroup.linearFormToPoly`, `ComplexReflectionGroup.hyperplaneProductPoly`, `ComplexReflectionGroup.isHomogeneous_linearFormToPoly`, `ComplexReflectionGroup.evalBasis_linearFormToPoly`, `ComplexReflectionGroup.isHomogeneous_hyperplaneProductPoly`, `ComplexReflectionGroup.evalBasis_hyperplaneProductPoly`, `ComplexReflectionGroup.evalBasis_hyperplaneProductPoly_eq_zero_iff`: defining linear forms, basis-coordinate polynomial evaluation, homogeneous linear and arrangement product polynomials, and union-of-kernels zero locus over integral domains.

**Literature-linked results**

- *theorem, exact match* — Exponents, coexponents, reflection/hyperplane counts, exponent–coexponent duality, coincidental arithmetic-progression data, G(de, e, n) degree/coexponent formulas, and arrangement product polynomials. (12 declarations; Orlik & Solomon 1980; Shephard & Todd 1954; Lehrer & Taylor 2009)
- *theorem, exact match* — Sum formulas ∑ m_i = |R| and ∑ m_i* = |A|, duality of coincidental reflection groups, and zero-locus characterization of homogeneous hyperplane product polynomials. (6 declarations; Orlik & Solomon 1980; Shephard & Todd 1954; Orlik & Terao 1992)

**Sources**: [Lehrer & Taylor 2009](https://openalex.org/W2235671528), *Unitary Reflection Groups*; [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Orlik & Solomon 1980](https://doi.org/10.1007/bf01390316), *Unitary reflection groups and cohomology*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*


### Exterior-Power Trace Identities and Bigraded and Trigraded Solomon–Molien Series

`PaperLib.GroupTheory.ComplexReflectionGroup.MolienSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/MolienSeries.lean) · 44 public theorems · 15 definitions · 948 lines

This module proves the exterior-power trace generating polynomial over arbitrary commutative rings, constructs the `Finset.finsuppAntidiag`-indexed monomial basis and pullback endomorphisms on homogeneous polynomial submodules, proves the single-endomorphism formal Molien trace series over algebraically closed fields for arbitrary endomorphisms via upper-triangularization, and derives single-element character series and group-averaged $G$-invariant Hilbert series for the Solomon–Molien bigraded (untwisted and $U$-twisted) and Orlik–Solomon–Terao trigraded representations. This complements `TauCeti.RepresentationTheory.SymmetricAlgebra.Molien` (ungraded symmetric-algebra Molien formula for finite-order operators) by handling arbitrary endomorphisms on `MvPolynomial.homogeneousSubmodule` alongside `TauCeti.LinearAlgebra.ExteriorPower.Basis` and `TauCeti.RepresentationTheory.ExteriorPower`.

**Main declarations**

- `trace_exteriorPower_map_eq_coeff_det`, `sum_pow_mul_trace_exteriorPower_map`, `sum_pow_mul_trace_exteriorPower_map_finrank`: exterior-power trace generating polynomial.
- `homogeneousMonomialBasis`, `pullbackHomogeneousEnd`, `molienDenomSeries`, `molienSeries`, `mk_trace_pullbackHomogeneousEnd_eq_molienSeries`, `trace_pullbackHomogeneousEnd_eq_coeff_molienSeries`: homogeneous monomial basis and formal Molien trace series.
- `repInvariants`, `polyHomogeneousRep`, `bigradedRep`, `trigradedRep`, `finrank_repInvariants_eq_trace_sum`, `mk_bigraded_character_eq`, `mk_bigraded_tprod_character_eq`, `mk_trigraded_character_eq`, `mk_bigraded_invariants_finrank_eq`, `mk_bigraded_tprod_invariants_finrank_eq`, `mk_trigraded_invariants_finrank_eq`, `finTwoSwapRep`: Solomon–Molien and Orlik–Solomon–Terao series and rank-$2$ witness.

**Literature-linked results**

- *theorem, exact match* — Homogeneous polynomial monomial bases, formal Molien denominator det(1 - X α) and inverse series, and Solomon–Molien bigraded and Orlik–Solomon–Terao trigraded representations. (8 declarations; Solomon 1963; Orlik & Solomon 1980; Lehrer & Taylor 2009)
- *theorem, exact match* — Exterior-power trace determinant identity det(1 + t α) = ∑ t^k Tr(⋀^k α) and Solomon–Molien / Orlik–Solomon–Terao invariant Hilbert series. (6 declarations; Solomon 1963; Chevalley 1955; Orlik & Solomon 1980)

**Sources**: [Lehrer & Taylor 2009](https://openalex.org/W2235671528), *Unitary Reflection Groups*; [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Solomon 1963](https://doi.org/10.1017/s0027763000011028), *Invariants of Finite Reflection Groups*; [Orlik & Solomon 1980](https://doi.org/10.1007/bf01390316), *Unitary reflection groups and cohomology*; [Chevalley 1955](https://doi.org/10.2307/2372597), *Invariants of Finite Groups Generated by Reflections*


### Imprimitive Monomial Reflection Groups and Type $A$ Hyperplane Actions

`PaperLib.GroupTheory.ComplexReflectionGroup.Monomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/Monomial.lean) · 99 public theorems · 22 definitions · 1,064 lines

Coordinate monomial automorphisms, the Shephard–Todd imprimitive groups $G(de, e, \iota)$, and Type $A_{|\iota|-1}$ quotient and zero-sum hyperplane actions, bridged to `TauCeti.monomialGroup`, `TauCeti.standardRepresentation`, and `Representation.IsIrreducible`.

**Main declarations**

- `monomialLinearEquiv`, `diagLinearEquiv`, `permLinearEquiv`, `coordScaleLinearEquiv`, `monomialSwapLinearEquiv`, `monomialWreathMulAut`, `monomialSemidirectHom`, `imprimitiveGroupG1`, `imprimitiveGroupG`, `monomialSemidirectMulEquiv`, `imprimitiveDiagDetChar`.
- `det_monomialLinearEquiv`, `isReflectionGroup_imprimitiveGroupG`, `imprimitiveGroupG_le_unitarySubgroup`, `isIrreducible_imprimitiveGroupG1_complex`, `isIrreducible_imprimitiveGroupG_complex`, `not_isIrreducible_imprimitiveGroupG_two_two_two`.
- `diagOneSubspace`, `zeroSumHyperplane`, `permQuotientLinearEquiv`, `permZeroSumLinearEquiv`, `permZeroSumRepresentation`, `zeroSumQuotientLinearEquiv`, `det_one_add_smul_permLinearEquiv`, `fixedSubmodule_permutationGroup`, `isIrreducible_permZeroSumRepresentation`.

**Literature-linked results**

- *theorem, exact match* — Monomial semidirect decomposition, imprimitive complex reflection groups G(m, 1, ι) and G(de, e, ι), and the Type A zero-sum hyperplane representation. (10 declarations; Shephard & Todd 1954; Lehrer & Taylor 2009)
- *theorem, exact match* — Direct-sum splitting of the standard permutation module and irreducibility of G(de, e, r) and the Type A_{n-1} zero-sum hyperplane representation. (5 declarations; Shephard & Todd 1954; Lehrer & Taylor 2009)

**Sources**: [Lehrer & Taylor 2009](https://openalex.org/W2235671528), *Unitary Reflection Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*


### Clifford–Zauner and Icosahedral Reflection Gates in Rank Two

`PaperLib.GroupTheory.ComplexReflectionGroup.RankTwoGates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/RankTwoGates.lean) · 156 public theorems · 29 definitions · 969 lines

Rank-$2$ eigenbasis criteria over an arbitrary field $K$, explicit Clifford–Zauner reflection gates ($F, R, Z$ and their conjugates) and $24$-th root of unity $\zeta_{24}$, hidden-reflection word identities in $G_{12}$, and golden-ratio icosahedral reflection gates ($A, M$ and their conjugates) inside $\mathrm{GL}_2(\mathbb{C})$.

**Main declarations**

- `ComplexReflectionGroup.eq_of_apply_eigenbasis_fin2`, `det2_of_apply_eigenbasis`, `fixedSubmodule_eq_span_of_eigenbasis`, `isReflection_of_eigenbasis_fin2`: rank-$2$ eigenbasis determinant, fixed-hyperplane, and reflection criteria over any field.
- `ComplexReflectionGroup.cSqrt2`, `cSqrt3`, `fourierMatrix`, `phaseMatrix`, `zeta24`, `zeta24Unit`, `zaunerMatrix`, `fourierConjZ`, `fourierConjZSq`, `phaseConjF`, `zaunerConjR`, `phaseSqConjZ`, `phaseSqConjZSq`, `shiftConjR`, `zaunerConjS`, `zaunerConjRS`, `omegaZaunerMatrix`: Clifford–Zauner gates and conjugate reflections.
- `ComplexReflectionGroup.cSqrt5`, `goldenRatio`, `icosahedralSin`, `icosahedralHalfScale`, `icosahedralScale`, `icosahedralScaleUnit`, `icosahedralCore`, `icosahedralMatrix`, `phaseSqConjM`, `phaseSqConjMinv`, `zaunerConjM`, `icosahedralConjR2`: golden-ratio scalars and order-$5$ icosahedral reflection gates.

**Literature-linked results**

- *theorem, close match* — Explicit 2×2 unitary Fourier, phase, Zauner, and golden-ratio icosahedral matrices and their conjugate reflection gates generating G₄–G₂₂. (10 declarations; Shephard & Todd 1954; Lehrer & Taylor 2009)
- *theorem, close match* — Eigenbasis reflection criterion in dimension 2 and unitarity and reflection properties of the octahedral and icosahedral gate generators. (6 declarations; Shephard & Todd 1954; Lehrer & Taylor 2009)

**Sources**: [Lehrer & Taylor 2009](https://openalex.org/W2235671528), *Unitary Reflection Groups*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*


### Rank-Two Primitive Complex Reflection Groups

`PaperLib.GroupTheory.ComplexReflectionGroup.RankTwoPrimitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/RankTwoPrimitive.lean) · 191 public theorems · 24 definitions · 979 lines

Explicit unitary reflection realizations inside $\mathrm{GL}_2(\mathbb{C})$ of the nineteen rank-two primitive Shephard–Todd complex reflection groups $G_4, \dots, G_{22}$ together with $G(4, 2, 2)$, $G(4, 1, 2)$, $C_3 \times C_3$, $G_4^{(Z^R)}$, and $G_6^{(Z^R)}$, their tetrahedral, octahedral, and icosahedral subgroup lattices, unitarity, trivial pointwise fixed subspaces, and reflection rank $2$.

**Main declarations**

- `ComplexReflectionGroup.groupG4`–`groupG22`, `groupG422`, `groupG412`, `groupC3Sq`, `groupG4ZR`, `groupG6ZR`: rank-two primitive and auxiliary reflection subgroups.
- `ComplexReflectionGroup.isReflectionGroup_groupG4`–`isReflectionGroup_groupG22`, `isReflectionGroup_groupG422`: reflection-group generation witnesses.
- `ComplexReflectionGroup.dihedralG212_le_groupG422`, `groupG7_le_groupG11_inf_groupG19`: subgroup lattice inclusions inside $G_{11}$ and $G_{19}$.
- `ComplexReflectionGroup.isUnitary_of_mem_groupG422`, `isUnitary_of_mem_groupG4`–`isUnitary_of_mem_groupG22`: unitarity of every element on $\mathbb{C}^2$.
- `ComplexReflectionGroup.fixedSubmodule_groupG422_eq_bot`, `fixedSubmodule_groupG4_eq_bot`–`fixedSubmodule_groupG22_eq_bot`, `reflectionRank_eq_two_of_fixedSubmodule_eq_bot`: trivial fixed subspaces and reflection rank $2$.

**Literature-linked results**

- *theorem, exact match* — Explicit generator-closure definitions of the nineteen rank-2 primitive complex reflection groups G₄ through G₂₂ and auxiliary imprimitive groups G(4, 2, 2) and G(4, 1, 2). (21 declarations; Shephard & Todd 1954; Lehrer & Taylor 2009)
- *theorem, exact match* — Exact reflection-rank-2 verification across the tetrahedral, octahedral, and icosahedral primitive rank-2 Shephard–Todd groups. (14 declarations; Shephard & Todd 1954; Lehrer & Taylor 2009)

**Sources**: [Lehrer & Taylor 2009](https://openalex.org/W2235671528), *Unitary Reflection Groups*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*


### Linear Reflections, Unitary Root Reflections, and Maximal Reflection Overgroups

`PaperLib.GroupTheory.ComplexReflectionGroup.RootReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/RootReflection.lean) · 155 public theorems · 31 definitions · 1,169 lines

Flags: 3 formalization caveats

Coordinate-free and coordinate-realized foundations for linear reflections, definite Hermitian inner product spaces, unitary root reflections, central scalar homotheties, collineation and hidden reflections, maximal reflection overgroups, and rank-$2$ dihedral $G(2, 1, 2)$ witnesses.

**Main declarations**

- `LinearEquiv.IsReflection`, `LinearEquiv.quotFixedSubmoduleEquivRange`, `Subgroup.reflections`, `Subgroup.reflectionSubgroup`, `Subgroup.IsReflectionGroup`, `Subgroup.IsReflectionGeneratingSet`, `Subgroup.fixedSubmodule`, `Subgroup.reflectionRank`, `Subgroup.IsNormalIn`, `Subgroup.linearRepresentation`, `Subgroup.map_pseudoreflectionSubgroup_linearRepresentation`.
- `ComplexReflectionGroup.IsHermitianInner`, `LinearEquiv.IsUnitary`, `LinearEquiv.unitarySubgroup`, `LinearEquiv.IsUnitary.toEuclideanLinearIsometryEquiv`, `ComplexReflectionGroup.rootReflection`, `ComplexReflectionGroup.exists_eq_rootReflection_of_isUnitary_of_isReflection`, `ComplexReflectionGroup.det_rootReflection`, `ComplexReflectionGroup.primRootUnits`.
- `ComplexReflectionGroup.scalarLinearEquiv`, `LinearEquiv.IsCollineationReflection`, `LinearEquiv.IsHiddenReflection`, `Subgroup.maximalReflections`, `Subgroup.maximalReflectionGroup`, `Subgroup.IsMaximalReflectionGroup`, `Subgroup.missingReflections`, `ComplexReflectionGroup.dihedralG212`.

**Literature-linked results**

- *theorem, exact match* — Pseudoreflections, reflection subgroups, reflection rank, Hermitian unitary root reflections, primitive complex roots of unity, collineation/hidden reflections, and maximal reflection overgroups. (16 declarations; Shephard & Todd 1954; Lehrer & Taylor 2009)
- *theorem, exact match* — Codimension-one fixed-hyperplane characterization of reflections and rank-2 witnesses distinguishing reflections, central homotheties, and hidden collineation reflections. (5 declarations; Shephard & Todd 1954; Lehrer & Taylor 2009)

**Sources**: [Lehrer & Taylor 2009](https://openalex.org/W2235671528), *Unitary Reflection Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*


### The Shephard–Todd Enumeration and Tabulated Invariants

`PaperLib.GroupTheory.ComplexReflectionGroup.ShephardTodd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ComplexReflectionGroup/ShephardTodd.lean) · 111 public theorems · 36 definitions · 876 lines

This module formalizes the finite classification tables of Shephard and Todd (1954) and Orlik and Solomon (1980) for irreducible primitive complex reflection groups:

1. **The $34$ primitive complex reflection group labels (`ShephardToddPrimitive`)**: explicit equivalence `ShephardToddPrimitive.equivFin34` with `Fin 34`, Shephard–Todd indices $4, \ldots, 37$, ranks $2 \le r \le 8$, group orders $|G|$, center orders $|Z(G)|$, and projective collineation orders $|G_{\mathrm{coll}}| = |G| / |Z(G)|$.
2. **Reflection-orbit numerology and cyclic abelianizations**: reflection-type multiplicity–order lists `ShephardToddPrimitive.reflectionType`, orbit-order lists `ShephardToddPrimitive.orbitOrders`, orbit counts $1 \le m \le 3$, primary reflection orders `ShephardToddPrimitive.primaryReflectionOrder`, divisor-count bounds `ShephardToddPrimitive.normalReflectionDivisorBound` ($\le 12$ with equality iff $G = G_{11}$), and the pairwise-coprime orbit-order test `ShephardToddPrimitive.hasCyclicAbelianization` excluding `{G5, G7, G9, G11, G13, G15, G28}`.
3. **Fundamental invariant degrees, exponents, and coexponents**: sorted degree tuples `ShephardToddPrimitive.degrees`, exponent tuples `ShephardToddPrimitive.exponents`, and coexponent tuples `ShephardToddPrimitive.coexponents`, monotonicity, `coexponents_zero`, center-order gcd identity, and the Chevalley–Shephard–Todd order law, Shephard–Todd reflection-count law, and Orlik–Solomon hyperplane-count law.
4. **Maximal primitive collineation representatives and imprimitive normal subgroups**: the $17$ maximal primitive labels `ShephardToddMaximalPrimitive` with surjective collineation projection `ShephardToddPrimitive.maximalRepresentative`, rank/collineation invariance, and unique determination by $(r, |M|)$, together with the $3$ full-rank imprimitive normal reflection subgroup labels `ImprimitiveNormalInPrimitive` ($G(4, 2, 2)$, $G(3, 3, 3)$, $G(2, 2, 4)$).

**Main declarations**

- `ComplexReflectionGroup.ShephardToddPrimitive`, `ShephardToddPrimitive.equivFin34`: finite enumeration of $G_4, \ldots, G_{37}$ and explicit equivalence with `Fin 34`.
- `ShephardToddPrimitive.shephardToddIndex`, `ShephardToddPrimitive.rank`, `ShephardToddPrimitive.groupOrder`, `ShephardToddPrimitive.centerOrder`, `ShephardToddPrimitive.collineationOrder`: tabulated indices, ranks, and group/center/collineation orders.
- `ShephardToddPrimitive.reflectionType`, `ShephardToddPrimitive.orbitOrders`, `ShephardToddPrimitive.numOrbits`, `ShephardToddPrimitive.primaryReflectionOrder`, `ShephardToddPrimitive.normalReflectionDivisorBound`, `ShephardToddPrimitive.hasCyclicAbelianization`: reflection-orbit data, divisor-count bound, and cyclic-abelianization criterion.
- `ShephardToddPrimitive.degrees`, `ShephardToddPrimitive.exponents`, `ShephardToddPrimitive.coexponents`, `ShephardToddPrimitive.prod_degrees_eq_groupOrder`, `ShephardToddPrimitive.sum_exponents_eq_reflectionCount`, `ShephardToddPrimitive.sum_coexponents_eq_hyperplaneCount`: sorted invariant degrees, exponents, coexponents, and product/sum laws.
- `ComplexReflectionGroup.ShephardToddMaximalPrimitive`, `ShephardToddPrimitive.maximalRepresentative`, `ComplexReflectionGroup.ImprimitiveNormalInPrimitive`: maximal primitive representatives and full-rank imprimitive normal reflection subgroup labels.

**Literature-linked results**

- *theorem, exact match* — Tabulated ranks, group/center/collineation orders, reflection-orbit multiplicities, fundamental invariant degrees, exponents, coexponents, and maximal collineation representatives for G₄–G₃₇. (13 declarations; Shephard & Todd 1954; Orlik & Solomon 1980; Lehrer & Taylor 2009)
- *theorem, exact match* — Verification of the 34 primitive labels in ranks 2 ≤ r ≤ 8 and the 3 full-rank imprimitive normal reflection subgroups G(4,2,2), G(3,3,3), and G(2,2,4). (5 declarations; Shephard & Todd 1954; Chevalley 1955; Orlik & Solomon 1980)

**Sources**: [Lehrer & Taylor 2009](https://openalex.org/W2235671528), *Unitary Reflection Groups*; [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*; [Orlik & Solomon 1980](https://doi.org/10.1007/bf01390316), *Unitary reflection groups and cohomology*; [Chevalley 1955](https://doi.org/10.2307/2372597), *Invariants of Finite Groups Generated by Reflections*


