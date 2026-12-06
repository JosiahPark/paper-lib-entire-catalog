# Invariant

Area `PaperLib.RepresentationTheory.Invariant` of DeepMind's PaperLib: 12 modules, 731 public theorems, 147 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Form/BaseChange` | 42 | Scalar extension, Scharlau transfer, and tensor products of invariant bilinear forms |
| `Form/Isotypical` | 53 | Isotypical Decomposition and Skew-Hermitian Reduction of Symplectic Centralizers |
| `Form/Orthogonal` | 82 | Radicals, Quotient Descent, Orthogonal Splittings, and Averaging of Invariant Forms |
| `Form/Pairing` | 63 | Invariant Bilinear Pairings, Dual Intertwiners, and Schur Orthogonality |
| `Form/Sesquilinear` | 94 | Sesquilinear Pairings, Contravariant Forms, and Hermitian Semisimplicity |
| `InvariantTheory/BialynickiBirula/WeightGrading` | 67 | Białynicki-Birula Weight Submodules, Ranks, and Adjoint Weight Gradings |
| `InvariantTheory/ModalGap` | 54 | Polynomial Growth Bounds, Truncated Partial-Flag Dimension, and Levi Modal Gap |
| `ReynoldsMolien/NoetherMolienSeries` | 62 | Reynolds Projector, Hilbert–Noether Degree Bound, Molien Series, and Pseudoreflections |
| `SeparatingInvariant/Basic` | 83 | Zero-Separating Homogeneous Invariants and the Degree of Reductivity |
| `SeparatingInvariant/DifferenceOp` | 42 | Polynomial Difference Operators, Monomial Cancellation, and Lucas Base-p Helpers |
| `SeparatingInvariant/ModularBounds` | 55 | Modular Bounds on Zero-Separating Degrees and the Regular Representation |
| `SpinMolien` | 34 | Spin Fake-Degree Polynomials, Spin Molien's Formula, and Uniform Palindromicity |

### Scalar extension, Scharlau transfer, and tensor products of invariant bilinear forms

`PaperLib.RepresentationTheory.Invariant.Form.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/Form/BaseChange.lean) · 42 public theorems · 12 definitions · 823 lines

We study how invariant bilinear forms on monoid and group representations behave under Scharlau transfer along linear functionals, scalar extension and faithful descent along commutative algebras, flat base change, and tensor products of representations.

**Main definitions**

- `PaperLib.LinearMap.BilinForm.scharlauTransfer`, `PaperLib.LinearMap.BilinForm.scharlauTransferLinearMap`: Scharlau transfer of an `A`-bilinear form along an `R`-linear functional `f : A →ₗ[R] R`.
- `PaperLib.Representation.invariantFormsScharlauMap`, `PaperLib.Representation.symmetricInvariantFormsScharlauMap`, `PaperLib.Representation.alternatingInvariantFormsScharlauMap`: `R`-linear Scharlau transfer maps on invariant, symmetric invariant, and alternating invariant bilinear forms.
- `PaperLib.Representation.invariantFormsBaseChangeMap`, `PaperLib.Representation.symmetricInvariantFormsBaseChangeMap`, `PaperLib.Representation.alternatingInvariantFormsBaseChangeMap`: `R`-linear scalar extension maps on invariant, symmetric invariant, and alternating invariant bilinear forms.
- `PaperLib.Representation.baseChangeDualEquiv`, `PaperLib.Representation.invariantFormsBaseChangeEquiv`: equivariant dual base-change equivalence and flat base-change isomorphism for invariant bilinear forms.
- `PaperLib.Representation.invariantFormsTmul`: `k`-bilinear tensor product map on invariant bilinear forms.

**Main results**

- `PaperLib.LinearMap.BilinForm.scharlauTransfer_def`, `PaperLib.LinearMap.BilinForm.scharlauTransfer_apply`, `PaperLib.LinearMap.BilinForm.toQuadraticMap_scharlauTransfer`, `PaperLib.LinearMap.BilinForm.IsSymm.scharlauTransfer`, `PaperLib.LinearMap.BilinForm.IsAlt.scharlauTransfer`, `PaperLib.Representation.IsInvariantForm.scharlauTransfer`: compatibility of Scharlau transfer with quadratic forms, symmetry, alternativity, and `G`-invariance.
- `PaperLib.Representation.isInvariantForm_liftBaseChange_iff`, `PaperLib.Representation.isInvariantForm_baseChange_iff`, `PaperLib.Representation.invariantFormsBaseChangeMap_injective`, `PaperLib.Representation.symmetricInvariantFormsBaseChangeMap_injective`, `PaperLib.Representation.alternatingInvariantFormsBaseChangeMap_injective`: lifted base-change invariance characterization and faithful scalar descent.
- `PaperLib.Representation.baseChangeDualEquiv_tmul`, `PaperLib.Representation.baseChangeDualEquiv_symm_baseChange`, `PaperLib.Representation.coe_invariantFormsBaseChangeEquiv_tmul`, `PaperLib.Representation.invariantFormsBaseChangeEquiv_symm_baseChange`, `PaperLib.Representation.instModuleFreeInvariantFormsBaseChange`, `PaperLib.Representation.instModuleFiniteInvariantFormsBaseChange`, `PaperLib.Representation.finrank_invariantForms_baseChange`: explicit evaluation and rank invariance of invariant bilinear forms under scalar extension.
- `PaperLib.Representation.IsInvariantForm.tmul`, `PaperLib.LinearMap.IsAlt.tmul_isSymm`, `PaperLib.LinearMap.IsSymm.tmul_isAlt`, `PaperLib.LinearMap.IsAlt.tmul_isAlt_of_isSymm`, `PaperLib.LinearMap.BilinForm.instIsPerfPairTmul`, `PaperLib.LinearMap.IsPerfPair.tmul`, `PaperLib.LinearMap.BilinForm.Nondegenerate.tmul`: tensor-product invariance, orthogonal–symplectic parity, perfect pairings, and nondegeneracy.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The algebraic and geometric theory of quadratic forms*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Isotypical Decomposition and Skew-Hermitian Reduction of Symplectic Centralizers

`PaperLib.RepresentationTheory.Invariant.Form.Isotypical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/Form/Isotypical.lean) · 53 public theorems · 22 definitions · 1,357 lines

Given `ρ : Representation k G V`, `PaperLib.Representation.EndDivRing ρ` (canonically `(IntertwiningMap ρ ρ)ᵐᵒᵖ`) is a `DivisionRing` when `ρ` is irreducible over a field `k`, acting on `V` on the right and on `IntertwiningMap ρ σ` on the left by `(d • u) v = u (v <• d)`. A nondegenerate reflexive `G`-invariant form `s` on finite-dimensional `ρ` induces `StarRing (PaperLib.Representation.EndDivRing ρ)` characterized by `s (v <• d) v' = s v (v' <• star d)`.

**Main definitions**

- `PaperLib.Representation.EndDivRing`, `PaperLib.Representation.EndDivRing.equivMulOpposite`: the opposite endomorphism algebra `End_G(ρ)ᵒᵖ`, its bimodule actions, and its Schur `DivisionRing` structure.
- `PaperLib.Representation.IsInvariantForm.intertwiningAdjoint`, `PaperLib.Representation.IsInvariantForm.starRing`: the adjoint intertwiner and `StarRing` anti-involution induced by a nondegenerate reflexive invariant form.
- `PaperLib.Representation.isotypicalTensorRep`, `PaperLib.Representation.isotypicalEval`, `PaperLib.Representation.isotypicSubrep`, `PaperLib.Representation.isotypicalDecompEquiv`, `PaperLib.Representation.isotypicalEndRingEquiv`: balanced tensor isotypical decomposition and endomorphism ring product isomorphism.
- `PaperLib.Representation.inducedSkewHermitianForm`, `PaperLib.Representation.equivariantIsometrySubgroup`, `PaperLib.Representation.pairingIsometryGroup`, `PaperLib.Representation.equivariantIsometrySubgroupMulEquiv`: induced skew-Hermitian forms on multiplicity spaces and the unitary decomposition of equivariant isometry groups.

**Main results**

- `PaperLib.LinearMap.BilinForm.IsRefl.isSymm_or_isAlt`: over any field, every reflexive bilinear form is symmetric or alternating.
- `PaperLib.Representation.IsInvariantForm.star_spec`, `PaperLib.Representation.IsInvariantForm.star_smul`, `PaperLib.Representation.IsInvariantForm.star_eq_of_spec`: characterization, `k`-linearity, and uniqueness of the `s`-adjoint anti-involution on `EndDivRing ρ`.
- `PaperLib.Representation.isotypicalEval_injective`, `PaperLib.Representation.range_isotypicalEval`: injectivity of balanced tensor evaluation and identification of its image with the `ρ`-isotypic subrepresentation.
- `PaperLib.Representation.isotypical_orthogonal_of_ne`, `PaperLib.Representation.inducedSkewHermitianForm_spec`, `PaperLib.Representation.inducedSkewHermitianForm_skew`, `PaperLib.Representation.inducedSkewHermitianForm_nondegenerate`: orthogonality of distinct isotypical components and skew-Hermitian nondegeneracy of the induced multiplicity forms.
- `PaperLib.Representation.exists_nontrivial_two_component_symplectic_decomposition`, `PaperLib.Representation.exists_nontrivial_non_selfDual_alternating_zero`: nontrivial positive and negative witnesses on `ℚ`-representations of `ℤˣ`.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


### Radicals, Quotient Descent, Orthogonal Splittings, and Averaging of Invariant Forms

`PaperLib.RepresentationTheory.Invariant.Form.Orthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/Form/Orthogonal.lean) · 82 public theorems · 14 definitions · 1,054 lines

Given a bilinear form `B` invariant for a representation `ρ` of a group `G` on a `k`-module `V`, this module develops four constructions complementing `TauCeti.RepresentationTheory.InvariantForm` and `TauCeti.RepresentationTheory.InvariantForm.SumOfConjugates`, all proved under standard Lean axioms:

1. **Quotient group invariance and radicals**: `PaperLib.Representation.isInvariantForm_ofQuotient_iff`, `PaperLib.Representation.IsInvariantForm.kerSubrepresentation`, and `PaperLib.Representation.IsInvariantForm.flipKerSubrepresentation`.
2. **Quotient descent modulo the radical**: `PaperLib.Subrepresentation.quotientForm` and, for reflexive `B`, `PaperLib.Representation.IsInvariantForm.quotientKerForm` yielding a nondegenerate invariant form on `V ⧸ ker B`.
3. **Orthogonal complements and anisotropic semisimplicity**: `PaperLib.Representation.IsInvariantForm.orthogonalSubrepresentation`, `PaperLib.Representation.IsInvariantForm.equivProdOrthogonal`, `PaperLib.Representation.IsInvariantForm.orthogonalProj`, and Maschke-free semisimplicity for anisotropic forms.
4. **Polarization and Reynolds averaging**: `PaperLib.Representation.invariantFormsPolarEquiv` (when `2` is invertible) and the idempotent Reynolds operator `PaperLib.Representation.averageForm` (when `|G|` is invertible).

**Main definitions**

- `PaperLib.Representation.IsInvariantForm.kerSubrepresentation`, `PaperLib.Representation.IsInvariantForm.flipKerSubrepresentation`: left and right radical subrepresentations of an invariant bilinear form.
- `PaperLib.Subrepresentation.quotientForm`, `PaperLib.Representation.IsInvariantForm.quotientKerForm`: quotient descent of an invariant bilinear form along an invariant subkernel or modulo its radical.
- `PaperLib.Representation.IsInvariantForm.orthogonalSubrepresentation`, `PaperLib.Representation.IsInvariantForm.equivProdOrthogonal`, `PaperLib.Representation.IsInvariantForm.orthogonalProj`: orthogonal complement subrepresentation, equivariant direct-sum equivalence, and orthogonal intertwining projection.
- `PaperLib.Representation.symmetrizeForm`, `PaperLib.Representation.skewSymmetrizeForm`, `PaperLib.Representation.invariantFormsPolarEquiv`: symmetrization, skew-symmetrization, and polarization decomposition of invariant forms.
- `PaperLib.Representation.averageForm`: normalized Reynolds averaging operator on bilinear forms.

**Main results**

- `PaperLib.Representation.isInvariantForm_ofQuotient_iff`, `PaperLib.Representation.IsInvariantForm.ker_mem_invtSubmodule`, `PaperLib.Representation.IsInvariantForm.kerSubrepresentation_eq_flipKerSubrepresentation`: quotient-group invariance criterion and coincidence of left and right radicals for reflexive forms.
- `PaperLib.Representation.IsInvariantForm.isInvariantForm_quotientForm`, `PaperLib.Representation.IsInvariantForm.isInvariantForm_quotientKerForm`, `PaperLib.Representation.IsInvariantForm.nondegenerate_quotientKerForm`, `PaperLib.Representation.IsInvariantForm.isSymm_quotientKerForm`, `PaperLib.Representation.IsInvariantForm.isAlt_quotientKerForm`: invariance, nondegeneracy, symmetry, and alternativity of the quotient-radical form.
- `PaperLib.Representation.IsInvariantForm.apply_orthogonalProj_left`, `PaperLib.Representation.IsInvariantForm.isCompl_orthogonalSubrepresentation_of_isPerfPair`, `IsInvariantForm.isCompl_orthogonalSubrepresentation_of_restrict_nondegenerate` (in `PaperLib.Representation`), `PaperLib.Representation.IsInvariantForm.isCompl_orthogonalSubrepresentation_of_anisotropic`, `PaperLib.Representation.IsInvariantForm.isSemisimpleRepresentation_of_anisotropic`, `PaperLib.Representation.IsInvariantForm.isSemisimpleModule_asModule_of_anisotropic`: orthogonal complement splitting and anisotropic Maschke-free semisimplicity.
- `PaperLib.Representation.disjoint_symmetricInvariantForms_alternatingInvariantForms`, `PaperLib.Representation.isInvariantForm_averageForm`, `PaperLib.Representation.averageForm_eq_self_iff`, `PaperLib.Representation.averageForm_idempotent`, `PaperLib.Representation.range_averageForm`: polarization direct sum and Reynolds idempotence.
- `PaperLib.Representation.exists_degenerate_isInvariantForm_nontrivial_kerSubrepresentation`, `PaperLib.Representation.exists_anisotropic_isInvariantForm_orthogonal_splitting`: active non-vacuity witnesses on `ℚ × ℚ`.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*


### Invariant Bilinear Pairings, Dual Intertwiners, and Schur Orthogonality

`PaperLib.RepresentationTheory.Invariant.Form.Pairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/Form/Pairing.lean) · 63 public theorems · 17 definitions · 846 lines

Given representations `ρ : Representation k G V` and `σ : Representation k G W` of a monoid `G` over a commutative semiring `k`, a `k`-bilinear pairing `B : V →ₗ[k] W →ₗ[k] k` is **`(ρ, σ)`-invariant** (`PaperLib.Representation.IsInvariantPairing ρ σ B`) when `B (ρ g v) (σ g w) = B v w` for all `g : G`, `v : V`, and `w : W`. On the diagonal `V = W` with `ρ = σ`, this coincides with `TauCeti.Representation.IsInvariantForm ρ B`.

**Main definitions**

- `PaperLib.Representation.IsInvariantPairing`, `PaperLib.Representation.invariantPairings`: the predicate of `(ρ, σ)`-invariance and the `k`-submodule of invariant bilinear pairings.
- `PaperLib.Representation.invariantPairingsFlipEquiv`: argument-flipping linear equivalence between `(ρ, σ)`-invariant and `(σ, ρ)`-invariant pairings.
- `PaperLib.Representation.invariantPairingsPullback`, `PaperLib.Representation.invariantPairingsCongr`: contravariant pullback along intertwining maps and induced equivalence from representation equivalences.
- `PaperLib.Representation.invariantFormsCongr`, `PaperLib.Representation.symmetricInvariantFormsCongr`, `PaperLib.Representation.alternatingInvariantFormsCongr`: congruences on submodules of invariant, symmetric invariant, and alternating invariant bilinear forms.
- `PaperLib.Representation.IsInvariantPairing.equivDual`, `PaperLib.Representation.invariantPairingsEquivIntertwiningMapDual`, `PaperLib.Representation.IsInvariantForm.equivDualOfIsPerfPair`, `PaperLib.Representation.IsInvariantPairing.equivDualOfIrreducible`: dual-intertwiner identification and contragredient equivalences induced by perfect or irreducible invariant pairings.

**Main results**

- `PaperLib.Representation.isInvariantPairing_iff`, `PaperLib.Representation.IsInvariantPairing.apply`, `PaperLib.Representation.isInvariantPairing_self_iff`, `PaperLib.Representation.mem_invariantPairings`, `PaperLib.Representation.invariantPairings_self_eq`, `PaperLib.Representation.isInvariantPairing_zero`, `PaperLib.Representation.IsInvariantPairing.add`, `PaperLib.Representation.IsInvariantPairing.smul`, `PaperLib.Representation.IsInvariantPairing.neg`, `PaperLib.Representation.isInvariantPairing_neg_iff`, `PaperLib.Representation.IsInvariantPairing.sub`, `PaperLib.Representation.isInvariantPairing_trivial`: characterizations, diagonal identification with `TauCeti.Representation.invariantForms`, and submodule closure properties.
- `PaperLib.Representation.IsInvariantPairing.flip`, `PaperLib.Representation.isInvariantPairing_flip_iff`, `PaperLib.Representation.IsInvariantPairing.comp`, `PaperLib.Representation.IsInvariantPairing.compl₁₂`, `PaperLib.Representation.invariantPairingsPullback_id`, `PaperLib.Representation.invariantPairingsPullback_comp`, `PaperLib.Representation.isInvariantForm_prod_iff`: functoriality under flipping, restriction, intertwiner pullback, and direct sums.
- `PaperLib.Representation.IsInvariantPairing.apply_left`, `PaperLib.Representation.IsInvariantPairing.apply_right`, `PaperLib.Representation.isInvariantPairing_iff_isIntertwiningMap`, `PaperLib.Representation.invariantPairings_eq_invariants_linHom_dual`: contragredient adjointness and identification with `G`-invariant dual intertwiners.
- `PaperLib.Representation.IsInvariantPairing.ker_eq_bot`, `PaperLib.Representation.IsInvariantPairing.separatingLeft`, `PaperLib.Representation.IsInvariantPairing.separatingRight`, `PaperLib.Representation.IsInvariantPairing.nondegenerate`, `PaperLib.Representation.IsInvariantPairing.isPerfPair`, `PaperLib.Representation.IsInvariantPairing.finiteDimensional_left`, `PaperLib.Representation.IsInvariantPairing.finrank_eq`, `PaperLib.Representation.IsInvariantPairing.eq_zero_of_isEmpty_equiv_dual`, `PaperLib.Representation.invariantPairings_eq_bot_of_isEmpty_equiv_dual`, `PaperLib.Representation.IsInvariantForm.apply_eq_zero_of_isEmpty_equiv_dual`: Schur orthogonality and nondegeneracy for irreducible representations.
- `PaperLib.Representation.exists_nontrivial_isInvariantPairing`, `PaperLib.Representation.exists_nontrivial_not_isInvariantPairing`, `PaperLib.Representation.exists_nontrivial_orthogonal_irreducible_subrepresentations`: nontrivial witnesses on `ℚ × ℚ` under `ℤˣ`.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*


### Sesquilinear Pairings, Contravariant Forms, and Hermitian Semisimplicity

`PaperLib.RepresentationTheory.Invariant.Form.Sesquilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/Form/Sesquilinear.lean) · 94 public theorems · 17 definitions · 1,079 lines

This module defines the conjugate-transpose flip `PaperLib.LinearMap.sesqAdjoint` of a sesquilinear pairing `S : V →ₗ⋆[R] W →ₗ[R] R`, develops contravariant sesquilinear pairings on star-monoid representations, extends the functorial and radical theory of `TauCeti.Representation.IsInvariantSesqForm`, and proves irreducible nondegeneracy, Schur uniqueness, complex Cartesian Hermitian decomposition, and orthogonal-complement semisimplicity under anisotropic invariant Hermitian forms, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.LinearMap.sesqAdjoint`, `PaperLib.LinearMap.sesqOrthogonal`, `PaperLib.LinearMap.hermitianRealPart`, `PaperLib.LinearMap.hermitianImagPart`: conjugate-transpose flip, sesquilinear orthogonal complement, and Cartesian Hermitian real and imaginary parts.
- `PaperLib.Representation.IsContravariantSesqPairing`, `PaperLib.Representation.IsContravariantSesqForm`, `PaperLib.Representation.contravariantSesqPairings`: contravariant sesquilinear pairings and forms on star-monoid representations.
- `PaperLib.Representation.invariantSesqFormsCongr`, `PaperLib.Representation.IsInvariantSesqForm.kerSubrepresentation`, `PaperLib.Representation.IsInvariantSesqForm.sesqAdjointKerSubrepresentation`, `PaperLib.Representation.IsContravariantSesqPairing.kerSubrepresentation`, `PaperLib.Representation.IsContravariantSesqPairing.sesqAdjointKerSubrepresentation`: congruence transport and left and right radical subrepresentations.
- `PaperLib.Representation.IsInvariantSesqForm.orthogonalSubrepresentation`, `PaperLib.Representation.IsContravariantSesqForm.orthogonalSubrepresentation`: orthogonal complement subrepresentations for invariant and contravariant sesquilinear forms.

**Main results**

- `PaperLib.LinearMap.isSymm_iff_sesqAdjoint_eq_self`, `PaperLib.LinearMap.eq_hermitianRealPart_and_eq_hermitianImagPart_iff`: Hermitian symmetry and uniqueness of the Cartesian Hermitian decomposition.
- `PaperLib.Representation.IsContravariantSesqForm.exists_eq_smul`, `PaperLib.Representation.IsInvariantSesqForm.exists_eq_smul`, `PaperLib.Representation.IsInvariantSesqForm.invariantSesqForms_eq_span`, `PaperLib.Representation.finiteDimensional_invariantSesqForms`, `PaperLib.Representation.finrank_invariantSesqForms_le_one`, `PaperLib.Representation.invariantSesqForms_ne_bot_iff_exists_isSymm`: Schur uniqueness, one-dimensionality on irreducibles, and Hermitian reduction over `ℂ`.
- `PaperLib.Representation.IsInvariantSesqForm.isCompl_orthogonalSubrepresentation`, `PaperLib.Representation.IsInvariantSesqForm.isSemisimpleRepresentation`, `PaperLib.Representation.isSemisimpleRepresentation_complex_of_finite`: orthogonal-complement splitting and Maschke-Weyl semisimplicity over `ℂ`.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Białynicki-Birula Weight Submodules, Ranks, and Adjoint Weight Gradings

`PaperLib.RepresentationTheory.Invariant.InvariantTheory.BialynickiBirula.WeightGrading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/InvariantTheory/BialynickiBirula/WeightGrading.lean) · 67 public theorems · 19 definitions · 649 lines

This module develops Białynicki-Birula coordinate weight decompositions over general semirings: coordinate weight submodules built from `Submodule.pi`, weight index partitions, complementary attracting/repelling direct-sum splittings, `Module.finrank` identities under `StrongRankCondition`, and adjoint matrix-index weight gradings induced by cocharacter pairs.

**Main definitions**

- `PaperLib.Submodule.weightSubspace`: the `R`-submodule of `ι → R` consisting of coordinate functions vanishing outside a finite subset `s : Finset ι`.
- `PaperLib.Submodule.weightSubspaceLinearEquiv`: canonical `R`-linear equivalence `weightSubspace R s ≃ₗ[R] (s → R)`.
- `PaperLib.Submodule.posWeights`, `PaperLib.Submodule.zeroWeights`, `PaperLib.Submodule.negWeights`, `PaperLib.Submodule.nonnegWeights`, `PaperLib.Submodule.nonposWeights`: positive, zero, negative, nonnegative, and nonpositive weight index subsets of a finite index type `ι` under `w : ι → ℤ`.
- `PaperLib.Submodule.dimC`, `PaperLib.Submodule.dimPos`, `PaperLib.Submodule.dimNeg`, `PaperLib.Submodule.dimCPlus`, `PaperLib.Submodule.dimNonPos`, `PaperLib.Submodule.dimX`: cardinalities of the Białynicki-Birula weight index subsets and ambient index type.
- `PaperLib.Submodule.zeroSubspace`, `PaperLib.Submodule.posSubspace`, `PaperLib.Submodule.negSubspace`, `PaperLib.Submodule.nonnegSubspace`, `PaperLib.Submodule.nonposSubspace`: coordinate weight submodules associated with a weight function `w : ι → ℤ`.
- `PaperLib.Submodule.flagTangentWeight`: adjoint matrix-pair integer weight grading on `((Fin n₁ × Fin n₁) ⊕ (Fin n₂ × Fin n₂)) ⊕ (Fin (n₁ * n₂) × Fin (n₁ * n₂))` (including diagonal Cartan pairs) induced by a cocharacter pair `τ : (Fin n₁ → ℤ) × (Fin n₂ → ℤ)`.

**Main results**

- `PaperLib.Submodule.weightSubspace_empty`, `PaperLib.Submodule.weightSubspace_univ`, `PaperLib.Submodule.disjoint_weightSubspace`, `PaperLib.Submodule.weightSubspace_union`, `PaperLib.Submodule.weightSubspace_mono`, `PaperLib.Submodule.single_mem_weightSubspace`: empty/universe characterizations, disjointness, finite-union suprema, inclusion monotonicity, and standard basis vector membership for `weightSubspace`.
- `PaperLib.Submodule.dimCPlus_eq`, `PaperLib.Submodule.dimNonPos_eq`, `PaperLib.Submodule.dimX_eq`, `PaperLib.Submodule.dim_add_eq`: combinatorial dimension identities for Białynicki-Birula weight partitions.
- `PaperLib.Submodule.disjoint_zeroSubspace_posSubspace`, `PaperLib.Submodule.nonnegSubspace_eq_sup`, `PaperLib.Submodule.disjoint_zeroSubspace_negSubspace`, `PaperLib.Submodule.nonposSubspace_eq_sup`, `PaperLib.Submodule.isCompl_nonnegSubspace_negSubspace`, `PaperLib.Submodule.isCompl_nonposSubspace_posSubspace`: internal direct-sum and complementary decompositions of `ι → R`.
- `PaperLib.Submodule.finrank_weightSubspace`, `PaperLib.Submodule.finrank_zeroSubspace`, `PaperLib.Submodule.finrank_posSubspace`, `PaperLib.Submodule.finrank_negSubspace`, `PaperLib.Submodule.finrank_nonnegSubspace`, `PaperLib.Submodule.finrank_nonposSubspace`: `Module.finrank` identities over semirings satisfying `StrongRankCondition`.
- `PaperLib.Submodule.inr_mem_negWeights_flagTangentWeight_iff`, `PaperLib.Submodule.dimC_flagTangentWeight_pos`, `PaperLib.Submodule.dimPos_flagTangentWeight_pos`, `PaperLib.Submodule.dimNeg_flagTangentWeight_pos`: ambient negative-weight correspondence and positivity of weight-space dimensions for `flagTangentWeight`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Polynomial Growth Bounds, Truncated Partial-Flag Dimension, and Levi Modal Gap

`PaperLib.RepresentationTheory.Invariant.InvariantTheory.ModalGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/InvariantTheory/ModalGap.lean) · 54 public theorems · 6 definitions · 783 lines

This module develops upper polynomial growth bounds `O(n ^ d)` on `ℕ`-valued sequences, their uniform constant characterization and algebraic closure properties, asymptotic degree separation against monomials and polynomials with positive leading coefficient over archimedean linearly ordered fields, strict separation of exposed faces of pointed cones via polynomial growth bounds, and combinatorial dimension and modal-gap identities associated with truncated partial flags and two-block Levi centralizer parameters.

**Main definitions**

- `PaperLib.Nat.HasPolyGrowth`: polynomial growth bound of degree at most `d` on `f : ℕ → ℕ`.
- `PaperLib.LieAlgebra.truncatedFlagDim`: truncated partial-flag dimension `δ_Fl(m, N) = m.choose 2 + m * (N - m)`.
- `PaperLib.LieAlgebra.twoBlockMaxDegree`: two-block stretched Littlewood–Richardson degree bound `d_max(r, s, a, b) : ℤ`.
- `PaperLib.LieAlgebra.leviAmbientDim`, `PaperLib.LieAlgebra.leviGroupDim`, `PaperLib.LieAlgebra.leviModalGap`: Levi fixed-component ambient dimension, Levi centralizer group dimension, and Levi centralizer modal gap `Δ_mode(r, s, a, b) : ℤ`.

**Main results**

- `PaperLib.Nat.hasPolyGrowth_iff_forall`, `PaperLib.Nat.hasPolyGrowth_const`, `PaperLib.Nat.HasPolyGrowth.mono`, `PaperLib.Nat.HasPolyGrowth.of_le_degree`, `PaperLib.Nat.HasPolyGrowth.add`, `PaperLib.Nat.hasPolyGrowth_sum`, `PaperLib.Nat.HasPolyGrowth.mul`, `PaperLib.Nat.HasPolyGrowth.le_of_monomial_lower_bound`, `PaperLib.Nat.hasPolyGrowth_pow_iff`: uniform bound characterization, closure properties, and monomial degree separation for `PaperLib.Nat.HasPolyGrowth`.
- `PaperLib.Polynomial.natDegree_le_of_hasPolyGrowth_of_pos_leadingCoeff`, `PaperLib.Polynomial.degree_le_of_hasPolyGrowth_of_pos_leadingCoeff`: asymptotic polynomial degree dominance over archimedean linearly ordered fields.
- `PaperLib.PointedCone.notMem_exposedFace_of_hasPolyGrowth`, `PaperLib.PointedCone.exposedFace_lt_of_hasPolyGrowth`, `PaperLib.PointedCone.exposedFace_lt_of_hasPolyGrowth_monomial`: strict exposed-face separation on pointed cones from polynomial growth separation.
- `PaperLib.LieAlgebra.sum_range_sub_eq_truncatedFlagDim`, `PaperLib.LieAlgebra.twoBlockMaxDegree_eq`, `PaperLib.LieAlgebra.twoBlockMaxDegree_nonneg`, `PaperLib.LieAlgebra.sq_sum_le_choose_sum_add_two`, `PaperLib.LieAlgebra.choose_sum_add_two_sub_sq_sum_eq`: projective-bundle dimension sum and two-block `ℤ` and non-clamping `ℕ` degree factorizations.
- `PaperLib.LieAlgebra.leviAmbientDim_eq`, `PaperLib.LieAlgebra.leviModalGap_eq`, `PaperLib.LieAlgebra.one_le_leviModalGap`, `PaperLib.LieAlgebra.leviModalGap_pos`, `PaperLib.LieAlgebra.leviAmbientDim_add_three_sub_leviGroupDim_sub_eq`, `PaperLib.LieAlgebra.twoBlockMaxDegree_lt_of_leviAmbientDim_sub_le`: modal-gap cancellation `a * b * (r + s) - 1`, strict positivity, non-clamping `ℕ` subtraction guards, and strict modal dominance.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Reynolds Projector, Hilbert–Noether Degree Bound, Molien Series, and Pseudoreflections

`PaperLib.RepresentationTheory.Invariant.ReynoldsMolien.NoetherMolienSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/ReynoldsMolien/NoetherMolienSeries.lean) · 62 public theorems · 10 definitions · 1,352 lines

Flags: 1 formalization caveat

This module develops core polynomial invariant theory for finite groups under standard Lean axioms, unifying the Reynolds averaging projector, integrality and finite generation, Noether's degree bound, Molien's formal power-series identity, and the Chevalley–Shephard–Todd characterization of polynomial invariant rings.

**Main Definitions**

- `RepresentationTheory.InvariantMaschke.reynoldsProjector`: the Reynolds averaging operator `f ↦ |G|⁻¹ • ∑ g : G, g • f` as an `A^G`-linear endomorphism of `A` when `(|G| : R)` is a unit.
- `RepresentationTheory.InvariantMaschke.linearPolyAction`: the linear `MulSemiringAction` of `G` on `MvPolynomial ι R` induced by a representation `ρ : Representation R G V` in a basis `b`.
- `RepresentationTheory.InvariantMaschke.polyInvariantSubalgebra` and `RepresentationTheory.InvariantMaschke.polyHomogeneousInvariants`: the invariant subalgebra `R[x]^G` and its homogeneous components `R[x]_d^G`, with equivalences to symmetric-algebra invariants.
- `RepresentationTheory.InvariantMaschke.molienSeries`: the formal Molien power series `|G|⁻¹ • ∑ g : G, det(I - X · ρ(g))⁻¹`.
- `RepresentationTheory.InvariantMaschke.IsPseudoreflection`: predicate stating that the fixed subspace of `ρ g` has codimension `1`.

**Main Theorems**

- `RepresentationTheory.InvariantMaschke.reynoldsProjector_idempotent_moduleHom`: idempotence, `A^G`-linearity, group invariance, and retraction properties of the Reynolds projector.
- `RepresentationTheory.InvariantMaschke.invariantSubalgebra_isIntegral` and `RepresentationTheory.InvariantMaschke.invariantSubalgebra_integralExtension`: integrality of `A` over `A^G` via the monic orbit polynomial `∏ g : G, (X - g • f)`.
- `RepresentationTheory.InvariantMaschke.invariantSubalgebra_finiteType_of_noetherian`: Hilbert–Noether finite generation of `A^G` over a Noetherian base ring.
- `RepresentationTheory.InvariantMaschke.noether_degreeBound_charZero`: Noether's bound showing `𝕜[x]^G` is generated by finitely many homogeneous invariants of degree `0 < d ≤ |G|` in characteristic zero (and more generally whenever `|G|!` is a unit in `R`).
- `RepresentationTheory.InvariantMaschke.molienSeries_gradedDim_eq`: Molien's identity equating the Hilbert–Poincaré series `∑ d, dim(𝕜[x]_d^G) X^d` with `molienSeries b ρ`.
- `RepresentationTheory.InvariantMaschke.chevalleyShephardTodd_pseudoreflection_det`: for a pseudoreflection `g` in non-modular characteristic, `det(ρ g) ≠ 1`, `det(ρ g)^|G| = 1`, and `tr(ρ g) = (dim V - 1) + det(ρ g)`.
- `RepresentationTheory.InvariantMaschke.chevalleyShephardTodd_iff_polynomialInvariants`: the Chevalley–Shephard–Todd equivalence between pseudoreflection generation and polynomial invariant algebras in characteristic zero.

**Sources**: [Noether 1915](https://doi.org/10.1007/bf01456821), *Der Endlichkeitssatz der Invarianten endlicher Gruppen*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*; [Chevalley 1955](https://doi.org/10.2307/2372597), *Invariants of Finite Groups Generated by Reflections*; [Stanley 1979](https://doi.org/10.1090/s0273-0979-1979-14597-x), *Invariants of finite groups and their applications to combinatorics*; [Benson 1993](https://doi.org/10.1017/cbo9780511565809), *Polynomial Invariants of Finite Groups*; [Sturmfels 1993](https://doi.org/10.1007/978-3-7091-4368-1), *Algorithms in Invariant Theory*; [Derksen & Kemper 2015](https://doi.org/10.1007/978-3-662-48422-7), *Computational Invariant Theory*


### Zero-Separating Homogeneous Invariants and the Degree of Reductivity

`PaperLib.RepresentationTheory.Invariant.SeparatingInvariant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/SeparatingInvariant/Basic.lean) · 83 public theorems · 12 definitions · 1,105 lines

Flags: 3 formalization caveats

For a representation `ρ : Representation R G V` over a commutative semiring `R`, the contragredient action `ρ.dual` extends to `SymmetricAlgebra R (Module.Dual R V)`. A homogeneous invariant `f` of positive degree `d` *separates `v` from zero* when `SymmetricAlgebra.lift (Module.Dual.eval R V v) f ≠ 0`.

**Main definitions**

- `PaperLib.Representation.dualInvariantsVanishing`: vanishing locus `𝒱((V*)^G)` of all `G`-invariant linear forms on `V`.
- `PaperLib.Representation.dualInvariantsVanishingSubrep`: `𝒱((V*)^G)` as a subrepresentation.
- `PaperLib.Representation.HasHomogeneousInvariantSeparating`: predicate asserting that a vector is separated from zero by a homogeneous `G`-invariant of degree `d`.
- `PaperLib.Representation.sepDeg`: pointwise zero-separation degree `ε(G, v)`.
- `PaperLib.Representation.gammaDeg`: uniform zero-separating degree `γ(G, V)`.
- `PaperLib.Representation.IsZeroSeparated`: uniform zero-separation of a representation.
- `PaperLib.Representation.reductivityDeg`: degree of reductivity `δ(G, V)`.
- `PaperLib.Representation.orbitNormSym`: orbit norm `∏_{g ∈ G} g • ι(φ)` in `Sym(V*)`.
- `PaperLib.Representation.repPolyAction`: induced `G`-action on `MvPolynomial ι R` in a basis.

**Main results**

- `PaperLib.Representation.reductivityDeg_le_card`: sharp orbit-norm bound `δ(G, V) ≤ |G|` for any finite group over a field.
- `PaperLib.Representation.reductivityDeg_eq_zero_iff`: `δ(G, V) = 0 ↔ V^G = ⊥`.
- `PaperLib.Representation.sepDeg_eq_one_iff`, `PaperLib.Representation.reductivityDeg_eq_one_iff`: degree-`1` separation and reductivity criteria via `𝒱((V*)^G)`.
- `PaperLib.Representation.gammaDeg_prod`, `PaperLib.Representation.reductivityDeg_prod`, `PaperLib.Representation.gammaDeg_pi`, `PaperLib.Representation.reductivityDeg_pi`: binary and finite indexed direct-sum formulas for `γ` and `δ`.
- `PaperLib.Representation.hasHomogeneousInvariantSeparating_iff_mvPolynomial`: coordinate bridge between basis-free zero-separation in `Sym(V*)` and homogeneous invariants in `MvPolynomial ι R`.

**Literature-linked results**

- *theorem, close match* — Proves polynomial-ring characterization, orbit-norm and degree-1 bounds, and direct-sum formulas for separating invariants and reductivity degree. (7 declarations; Derksen & Kemper 2002; Kemper 2009)

**Sources**: [Derksen & Kemper 2002](https://doi.org/10.1007/978-3-662-04958-7), *Computational Invariant Theory*; [Kemper 2009](https://doi.org/10.1016/j.jsc.2008.02.012), *Separating invariants*; [Dufresne 2009](https://doi.org/10.1016/j.aim.2009.03.013), *Separating invariants and finite reflection groups*; [Campbell & Wehlau 2011](https://doi.org/10.1007/978-3-642-17404-9), *Modular Invariant Theory*


### Polynomial Difference Operators, Monomial Cancellation, and Lucas Base-p Helpers

`PaperLib.RepresentationTheory.Invariant.SeparatingInvariant.DifferenceOp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/SeparatingInvariant/DifferenceOp.lean) · 42 public theorems · 4 definitions · 529 lines

Reusable infrastructure for multivariate polynomial difference operators `Δ_σ = σ - 1` associated to an `R`-algebra endomorphism `σ` of `MvPolynomial κ R`, the monomial "appears in" and "lies above" relations, the cancellation lemma for `σ`-invariant polynomials, the Frobenius power identity `(σ - 1) ^ (p ^ s) = σ ^ (p ^ s) - 1` in prime characteristic `p`, and Lucas's theorem helpers for explicit base-`p` expansions and prime-power binomial coefficients.

**Main definitions**

- `PaperLib.MvPolynomial.AppearsIn`: predicate that a monomial exponent `M` has nonzero coefficient in a multivariate polynomial `f`.
- `PaperLib.MvPolynomial.algHomIterate`: iterated `R`-algebra endomorphism `σ ^ n` defined recursively via `AlgHom.id` and `AlgHom.comp`.
- `PaperLib.MvPolynomial.diffOp`: the `R`-linear difference operator `Δ_σ = σ - id`.
- `PaperLib.MvPolynomial.LiesAbove`: predicate that `M'` appears in `diffOp σ (monomial M 1)`.

**Main results**

- `PaperLib.MvPolynomial.coeff_diffOp_eq_sum`, `PaperLib.MvPolynomial.coeff_diffOp_eq_sum_of_subset`: monomial-by-monomial and finite-subset expansions of `(diffOp σ f).coeff M'`.
- `PaperLib.MvPolynomial.sum_coeff_mul_coeff_diffOp_eq_zero`, `PaperLib.MvPolynomial.add_mul_coeff_diffOp_eq_zero_of_subset`: finite-subset and two-monomial coefficient cancellation identities for `σ`-invariant polynomials.
- `PaperLib.MvPolynomial.exists_ne_appearsIn_of_diffOp_eq_zero`, `PaperLib.MvPolynomial.exists_ne_appearsIn_and_liesAbove`: monomial cancellation lemma for polynomials annihilated by `diffOp σ` (in particular, `σ`-invariant polynomials) over rings with `NoZeroDivisors`.
- `PaperLib.MvPolynomial.diffOp_pow_char_pow`, `PaperLib.MvPolynomial.algHomIterate_char_pow_apply`: Frobenius power identity `(diffOp σ) ^ (p ^ s) = diffOp (algHomIterate σ (p ^ s))` in prime characteristic `p`.
- `PaperLib.Nat.sum_Iic_mul_pow_lt`, `PaperLib.Nat.sum_Iic_mul_pow_div_mod`: upper bound and base-`p` digit extraction for finite sums `∑ i ∈ Finset.Iic m, c i * p ^ i` with `∀ i ≤ m, c i < p`.
- `PaperLib.Nat.choose_modEq_prod_Iic_of_basePExpansion`, `PaperLib.Nat.cast_choose_eq_prod_Iic_of_basePExpansion`: Lucas's theorem for explicit base-`p` expansions and its cast into commutative semirings of characteristic `p`.
- `PaperLib.Nat.choose_pow_modEq_div_pow_mod`, `PaperLib.Nat.cast_choose_pow_ne_zero_of_div_mod_ne_zero`: unconditional prime-power binomial congruence `a.choose (p ^ t) ≡ a / p ^ t % p [MOD p]` and nonzero cast criterion in characteristic `p`.
- `PaperLib.Nat.exists_pow_dvd_and_div_mod_ne_zero_of_not_pow_dvd`, `PaperLib.Nat.not_pow_dvd_sub_of_pow_dvd_of_lt`: base-`p` divisibility and guarded subtraction helpers.

**Literature-linked results**

- *theorem, close match* — Proves characteristic-p difference-operator power identities Δ^{p^k} = σ^{p^k} - 1 and Lucas-type base-p binomial congruences. (3 declarations; Campbell & Wehlau 2011; Domokos 2007)

**Sources**: [Campbell & Wehlau 2011](https://doi.org/10.1007/978-3-642-17404-9), *Modular Invariant Theory*; [Kemper 2009](https://doi.org/10.1016/j.jsc.2008.02.012), *Separating invariants*; [Domokos 2007](https://doi.org/10.1007/s00031-005-1131-4), *Typical separating invariants*; [Derksen & Kemper 2002](https://doi.org/10.1007/978-3-662-04958-7), *Computational Invariant Theory*


### Modular Bounds on Zero-Separating Degrees and the Regular Representation

`PaperLib.RepresentationTheory.Invariant.SeparatingInvariant.ModularBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/SeparatingInvariant/ModularBounds.lean) · 55 public theorems · 6 definitions · 931 lines

Modular and infinite-field bounds for the zero-separation degrees `ε`, `γ`, and `δ` of a representation `ρ : Representation R G V`, without finite-dimensionality of `V` or infinitude of the ground field `K`:

1. **Left-coset transfer & Sylow bound**: relative transfer on `Sym(V*)` for finite-index `H ≤ G`, transversal independence, `ε` invariance under index-unit restriction, the Sylow upper bound `δ(G, V) ≤ |P|` in characteristic `p`, and the Maschke bound `δ(G, V) ≤ 1` when `|G| ≠ 0` in `K`.
2. **Nagata–Miyata / Elmer–Kohls `p`-divisibility**: basis-free jet and directional gradient via `TrivSqZeroExt`, Euler's identity `(∇_v f)(v) = d * eval_v(f)`, and `p ∣ d` for invariants separating `v ∈ V^G ∩ 𝒱((V*)^G)` in characteristic `p`.
3. **Dade's bound over infinite fields**: `γ(G, V) ≤ |G|` and uniform zero-separation without finite-dimensionality.
4. **Regular representation (Elmer–Kohls)**: `γ(G, K[G]) ≤ |G|` over any field `K` via elementary symmetric polynomials, `δ = γ = |P|` for finite `p`-groups `P`, and `δ(G, K[G]) = |P|` for any finite group `G` and Sylow `p`-subgroup `P ≤ G`.

**Main definitions**

- `PaperLib.Representation.cosetTransferSym`: left-coset transfer operator on `Sym(V*)` for a finite-index subgroup `H ≤ G`.
- `PaperLib.Representation.symJetAt`: first-order jet homomorphism `Sym(V*) →ₐ[R] TrivSqZeroExt R V*`.
- `PaperLib.Representation.symGradAt`: basis-free directional gradient `∇f(v) ∈ V*`.
- `PaperLib.Representation.regularSumVec`: canonical constant-`1` fixed vector in `MonoidAlgebra R G`.

**Main results**

- `PaperLib.Representation.cosetTransferSym_eq_sum`, `PaperLib.Representation.cosetTransferSym_mem_symmetricAlgebraInvariants`, `PaperLib.Representation.cosetTransferSym_mem_homogeneousSubmodule`: transversal independence, invariance, and degree preservation for left-coset transfer.
- `PaperLib.Representation.reductivityDeg_le_comp_of_isUnit_index`, `PaperLib.Representation.reductivityDeg_le_card_sylow`, `PaperLib.Representation.reductivityDeg_le_one_of_natCard_ne_zero`, `PaperLib.Representation.reductivityDeg_eq_one_iff_invariants_ne_bot`: index-unit restriction, Sylow `p`-subgroup upper bound, and Maschke degree-`1` bounds.
- `PaperLib.Representation.symGradAt_apply_self`, `PaperLib.Representation.dvd_of_hasHomogeneousInvariantSeparating_of_mem_dualInvariantsVanishing`, `PaperLib.Representation.reductivityDeg_eq_zero_or_one_or_prime_dvd`, `PaperLib.Representation.prime_dvd_reductivityDeg_of_one_lt`: basis-free Euler identity and Nagata–Miyata / Elmer–Kohls `p`-divisibility.
- `PaperLib.Representation.isZeroSeparated_of_infinite`, `PaperLib.Representation.gammaDeg_le_card`: Dade's uniform zero-separation and upper bound over infinite fields.
- `PaperLib.Representation.isZeroSeparated_leftRegular`, `PaperLib.Representation.gammaDeg_leftRegular_le_card`, `PaperLib.Representation.reductivityDeg_leftRegular_of_isPGroup`, `PaperLib.Representation.gammaDeg_leftRegular_of_isPGroup`, `PaperLib.Representation.reductivityDeg_leftRegular`: universal regular-representation bound and Elmer–Kohls Sylow equality `δ(G, K[G]) = |P|`.

**Literature-linked results**

- *theorem, exact match* — Proves γ(G, k[G]) ≤ |G| (Noether bound for separating invariants of the regular representation), exact equality γ(P, k[P]) = |P| for p-groups in characteristic p, and Sylow p-subgroup reductivity degree. (7 declarations; Fleischmann 2000; Domokos & Hegedűs 2000; Kemper 2009; Dufresne 2009)

**Sources**: [Noether 1915](https://doi.org/10.1007/bf01456821), *Der Endlichkeitssatz der Invarianten endlicher Gruppen*; [Fleischmann 2000](https://doi.org/10.1006/aima.2000.1952), *The Noether Bound in Invariant Theory of Finite Groups*; [Domokos & Hegedűs 2000](https://doi.org/10.1007/s000130050426), *Noether's bound for polynomial invariants of finite groups*; [Kemper 2009](https://doi.org/10.1016/j.jsc.2008.02.012), *Separating invariants*; [Dufresne 2009](https://doi.org/10.1016/j.aim.2009.03.013), *Separating invariants and finite reflection groups*; [Derksen & Kemper 2002](https://doi.org/10.1007/978-3-662-04958-7), *Computational Invariant Theory*; [Campbell & Wehlau 2011](https://doi.org/10.1007/978-3-642-17404-9), *Modular Invariant Theory*


### Spin Fake-Degree Polynomials, Spin Molien's Formula, and Uniform Palindromicity

`PaperLib.RepresentationTheory.Invariant.SpinMolien` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Invariant/SpinMolien.lean) · 34 public theorems · 8 definitions · 1,467 lines

Flags: 2 formalization caveats

For a finite group $G$ acting linearly on finite-dimensional $K$-vector spaces $V$, $B$, and $W$ via representations $\rho$, $\beta$, and $\sigma$, this module develops the graded multiplicities of $\sigma$ inside the twisted symmetric algebra $B \otimes_K \mathrm{Sym}_K(V)$ and the twisted coinvariant algebra $B \otimes_K \mathrm{Coinv}_K(\rho)$:

- the **spin fake-degree polynomial** $P_{\rho,\beta,\sigma}(t) = \sum_j \dim_K \mathrm{Hom}_G(\sigma, B \otimes_K \mathrm{Coinv}_{K,j}(\rho))\, t^j \in \mathbb{N}[t]$,
- the **spin Molien series** $H_{\rho,\beta,\sigma}(t) = \sum_{j \ge 0} \dim_K \mathrm{Hom}_G(\sigma, B \otimes_K \mathrm{Sym}_K^j(V))\, t^j \in \mathbb{N}[\![t]\!]$.

**Main declarations**

- `PaperLib.Polynomial.isReciprocalAt_of_map_injective`, `PaperLib.Polynomial.isReciprocalAt_of_mul_reverse_charpoly_sum`: standalone denominator-clearing palindromicity criterion over $K[t]$ and $K[\![t]\!]$.
- `PaperLib.LinearEquiv.reflect_charpoly_reverse_of_det_eq_one`, `PaperLib.Representation.reflect_charpoly_reverse_of_det_eq_one`: reflection symmetry $\mathrm{reflect}_n(\det(1 - t T)) = (-1)^n \det(1 - t T)$ for automorphisms of determinant $1$ with inverse-invariant characteristic polynomial.
- `PaperLib.Representation.intertwiningMapTprodEquivDualTprod`: $K$-linear tensor–Hom adjunction $\mathrm{Hom}_G(\sigma, \beta \otimes \tau) \simeq_K \mathrm{Hom}_G(\beta^* \otimes \sigma, \tau)$ for finite-dimensional $\beta$.
- `PaperLib.Representation.spinFakeDegreePoly`, `PaperLib.Representation.spinMolienSeries`: spin fake-degree polynomials and spin Molien series with `_def`, `@[simp, grind =]` coefficient lemmas, degree bounds, and reduction `PaperLib.Representation.spinFakeDegreePoly_eq_fakeDegreePoly_dual_tprod`.
- `PaperLib.Representation.map_spinMolienSeries_eq_sum_inv_reverse_charpoly`, `PaperLib.Representation.map_spinFakeDegreePoly_eq_sum_character`, `PaperLib.Representation.coe_map_spinFakeDegreePoly_eq_sum_inv_reverse_charpoly_mul_prod`, `PaperLib.Representation.coe_map_spinFakeDegreePoly_eq_spinMolienSeries_mul_prod`, `PaperLib.Representation.map_spinMolienSeries_eq_sum_conjClasses`, `PaperLib.Representation.coe_map_spinFakeDegreePoly_eq_sum_conjClasses`: spin Molien formulas in group-sum and double-cover conjugacy-class forms.
- `PaperLib.Representation.isReciprocalAt_map_spinFakeDegreePoly`, `PaperLib.Representation.isReciprocalAt_spinFakeDegreePoly`: uniform palindromicity of spin fake degrees.
- `PaperLib.Representation.intertwiningMapLeftRegularEquivDual`, `PaperLib.Representation.finrank_intertwiningMap_leftRegular`, `PaperLib.Representation.eval_one_spinFakeDegreePoly_eq_mul_finrank`, `PaperLib.Representation.eval_one_spinFakeDegreePoly_comp_doubleCover`, and `eval_one_spinFakeDegreePoly_eq_finrank_intertwiningMap_coinvariantAlgebra` (under `PaperLib.Representation`): Hilbert sum rules at $t = 1$.
- Concrete $C_2$ and odd/even-rank palindromicity witnesses and a $\det = -1$ sharpness counterexample over $\mathbb{Q}$.

**Sources**: [Hoffman & Humphreys 1992](https://doi.org/10.1093/oso/9780198535560.001.0001), *Projective Representations of the Symmetric Groups*; [Benson 1993](https://doi.org/10.1017/cbo9780511565809), *Polynomial Invariants of Finite Groups*; [Kane 2001](https://doi.org/10.1007/978-1-4757-3542-0), *Reflection Groups and Invariant Theory*; [Stanley 1979](https://doi.org/10.1090/s0273-0979-1979-14597-x), *Invariants of finite groups and their applications to combinatorics*; [Beynon & Lusztig 1978](https://doi.org/10.1017/s0305004100055249), *Some numerical results on the characters of exceptional Weyl groups*


