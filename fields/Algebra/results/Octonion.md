# Octonion

Area `PaperLib.Algebra.Octonion` of DeepMind's PaperLib: 20 modules, 1,418 public theorems, 220 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Artin` | 50 | Split Imaginary Cross Product, Associative Three-Form, and Artin's Theorem |
| `Basic` | 125 | Peirce Grading, Nuclei, and Invertibility in Zorn's Split Octonions |
| `BruckKleinfeld` | 23 | Bruck–Kleinfeld Theorem A for Alternative Division Rings |
| `CayleyDickson` | 113 | Cayley--Dickson Doubling Calculus, Ladder Criteria, Real Forms, and Octonion Structurability |
| `CayleyDickson/Basic` | 131 | Scalar Involutions and Parameterized Cayley–Dickson Doubling |
| `CayleyDickson/Basis` | 22 | Binary Basis, XOR Multiplication Table, and Diagonal Norm of the Cayley–Dickson Tower |
| `CayleyDickson/Ladder` | 55 | The Cayley–Dickson Algebraic Ladder and Splitting Criteria |
| `CayleyDickson/PlacedDoubling` | 70 | Placed Cayley–Dickson Doublings and Quadratic Algebras |
| `CayleyDickson/Tower` | 142 | Iterated Cayley–Dickson Tower, Step Equivalences, Trace, Norm, and Invertibility |
| `CayleyDicksonBasis` | 64 | Doubling Bases, Orthogonality, and Low-Level Bridges Along the Cayley--Dickson Tower |
| `CayleyDicksonTower` | 79 | Iterated Cayley--Dickson Tower, Star-Preserving Embeddings, and Coordinate Projections |
| `CentralQuotient` | 77 | Central Quotient Rings and Central Fraction Rings of Nonassociative Rings |
| `CompactG2` | 82 | Compact Octonion Automorphisms $G_2$, Cayley--Dickson Frames, and Transitivity |
| `CompactG2Stabilizers` | 33 | Stabilizers $\mathrm{Sp}(1) \simeq \mathrm{SU}(2) \subset \mathrm{SU}(3) \subset G_2$ |
| `ConwaySmith` | 137 | Conway--Smith Doubling, 16-ons, $2^n$-ons, and Niners |
| `Derivation` | 38 | The Exceptional Isomorphism $\mathfrak{g}_2 \simeq \mathrm{Der}(\mathbb{O})$ and Inner Derivations |
| `FanoBasis` | 20 | Standard Fano Basis and Tensor-Product Left Octonionic Modules |
| `LeftModule` | 30 | Left Octonionic Modules, Fano Clifford Action, and Direct-Sum Splitting |
| `ModuleClassification` | 23 | Tensor-Product Classification and Schur Vanishing for Left Octonionic Modules |
| `Triality` | 104 | Infinitesimal Triality, Polarized Moufang Triples, and Global Autotopies |

### Split Imaginary Cross Product, Associative Three-Form, and Artin's Theorem

`PaperLib.Algebra.Octonion.Artin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/Artin.lean) · 50 public theorems · 2 definitions · 625 lines

Every element `x` of Zorn's split octonion algebra `TauCeti.Octonion R` over a commutative ring `R` satisfies the quadratic rank-two equation `x * x = trace x • x - norm x • 1`. Polarizing this identity without characteristic assumptions governs the anticommutator `x * y + y * x` across arbitrary commutative rings and shows that every `R`-submodule containing `1` is invariant under octonion conjugation. When `2` is invertible in `R`, half the commutator defines the seven-dimensional imaginary cross product `cross` and its contraction with the associated bilinear form of the norm defines the alternating associative three-form `associativeForm R`, obeying the double-cross-product associator identity and Lagrange's norm identity on `imaginary R`. Returning to arbitrary commutative rings without invertibility hypotheses, the polarized rank-two equation and alternativity imply Emil Artin's theorem: any one element generates a commutative associative subalgebra spanned by `{1, x}`, and any two elements `x, y` generate a conjugation-closed associative subalgebra spanned by `{1, x, y, x * y}`, whereas three elements fail associativity over every nontrivial commutative ring.

**Main declarations**

- `TauCeti.Octonion.norm_add`, `TauCeti.Octonion.mul_add_mul_comm`, `TauCeti.Octonion.mul_self_of_mem_imaginary`, `TauCeti.Octonion.mul_add_mul_comm_of_mem_imaginary`, `TauCeti.Octonion.conj_mem_of_one_mem`: characteristic-free polarized rank-two identity, imaginary square and anticommutator laws, and conjugation invariance of unital submodules.
- `TauCeti.Octonion.cross`, `TauCeti.Octonion.associativeForm`: the commutator cross product `x × y = ⅟2 • (x * y - y * x)` and associative `3`-form `φ(x, y, z) = β(x × y, z)` when `[Invertible (2 : R)]`, with alternating, cyclic-invariance, orthogonality, imaginary-product decomposition (`mul_eq_neg_associated_smul_one_add_cross`, `cross_eq_mul_add_associated_smul_one`), associator (`cross_cross_sub_cross_cross`, `cross_cross_eq_smul_sub_smul`), and Lagrange (`norm_cross`) identities.
- `TauCeti.Octonion.adjoin_single_toSubmodule_eq_span`, `TauCeti.Octonion.mul_comm_of_mem_adjoin_single`, `TauCeti.Octonion.adjoin_toSubmodule_eq_span`, `TauCeti.Octonion.conj_mem_adjoin`, `TauCeti.Octonion.associator_eq_zero_of_mem_adjoin`, `TauCeti.Octonion.mul_assoc_of_mem_adjoin`, `TauCeti.Octonion.exists_not_mul_assoc_adjoin_three`: characteristic-free single-generator commutativity, Artin's two-generator associativity theorem, and `[Nontrivial R]` three-generator nonassociativity witness.

**Sources**: [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Harvey 1990](https://openalex.org/W649989581), *Spinors and Calibrations*; [Zorn 1931](https://doi.org/10.1007/bf02940993), *Theorie der alternativen Ringe*


### Peirce Grading, Nuclei, and Invertibility in Zorn's Split Octonions

`PaperLib.Algebra.Octonion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/Basic.lean) · 125 public theorems · 6 definitions · 824 lines

Over an arbitrary commutative ring `R`, Zorn's `2 × 2` vector-matrix realization `TauCeti.Octonion R` admits a canonical Peirce grading into two complementary isotropic diagonal idempotents `e₁ = ⟨1, 0, 0, 0⟩` and `e₂ = ⟨0, 1, 0, 0⟩` together with two `3`-dimensional Grassmann vector subspaces `upperVec R (Fin 3 → R)` and `lowerVec R (Fin 3 → R)`. This module establishes the complete Peirce multiplication and exterior calculus of `Octonion R`, characterizes its associator, three nuclei, total nucleus, and commutative-associative center as the scalar subring `R · 1`, and proves the characteristic-free norm-unit invertibility criterion, explicit Moufang-inverse cancellation formulas, and universal zero-divisor and nilpotent witnesses.

**Main declarations**

- `TauCeti.Octonion.instNontrivial`: `Octonion R` is nontrivial whenever `R` is nontrivial.
- `TauCeti.Octonion.diagIdempotentOne`, `TauCeti.Octonion.diagIdempotentTwo`: the upper and lower Peirce diagonal idempotents `e₁ = ⟨1, 0, 0, 0⟩` and `e₂ = ⟨0, 1, 0, 0⟩`, satisfying `e₁ + e₂ = 1`, `conj e₁ = e₂`, `conj e₂ = e₁`, `trace eᵢ = 1`, `norm eᵢ = 0`, `eᵢ * eᵢ = eᵢ`, and `e₁ * e₂ = 0 = e₂ * e₁`.
- `TauCeti.Octonion.upperVec`, `TauCeti.Octonion.lowerVec`: injective `R`-linear Grassmann vector embeddings `(Fin 3 → R) →ₗ[R] Octonion R` into `imaginary R`, yielding the unique Peirce decomposition `eq_smul_diagIdempotent_add_upperVec_add_lowerVec` together with the Peirce bimodule table and Grassmann-Clifford pairing laws `upperVec_mul_upperVec`, `lowerVec_mul_lowerVec`, `upperVec_mul_lowerVec`, `lowerVec_mul_upperVec`, `upperVec_mul_self`, `lowerVec_mul_self`, and `upperVec_mul_lowerVec_add_lowerVec_mul_upperVec`.
- `TauCeti.Octonion.trace_associator`, `TauCeti.Octonion.associator_mem_imaginary`, `TauCeti.Octonion.conj_associator`, `TauCeti.Octonion.forall_mul_comm_iff_exists_eq_smul_one`, `TauCeti.Octonion.mem_leftNucleus_iff`, `TauCeti.Octonion.mem_middleNucleus_iff`, `TauCeti.Octonion.mem_rightNucleus_iff`, `TauCeti.Octonion.mem_nucleus_iff`, `TauCeti.Octonion.mem_assocCenter_iff`: imaginary-valuedness of associators and coincidence of all three nuclei, the total nucleus, the commutative center, and the associative center with `R · 1`.
- `TauCeti.Octonion.IsOctonionUnit`, `TauCeti.Octonion.isOctonionUnit_iff_isUnit_norm`, `TauCeti.Octonion.invOfUnitNorm`: two-sided (and one-sided) invertibility in `Octonion R` characterized by `IsUnit (norm x)`, explicit inverse `(↑h.unit⁻¹ : R) • conj x` with uniqueness and Moufang cancellation laws, and `[Nontrivial R]` witnesses `exists_zero_divisors`, `exists_ne_zero_and_mul_self_eq_zero`, and `not_noZeroDivisors`.

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zorn 1931](https://doi.org/10.1007/bf02940993), *Theorie der alternativen Ringe*; [Zorn 1933](https://doi.org/10.1007/bf02940661), *Alternativkörper und quadratische Systeme*


### Bruck–Kleinfeld Theorem A for Alternative Division Rings

`PaperLib.Algebra.Octonion.BruckKleinfeld` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/BruckKleinfeld.lean) · 23 public theorems · 11 definitions · 1,218 lines

Parameterized Cayley–Dickson octonion algebras `CayleyDicksonOctonion F α β γ := PaperLib.CayleyDickson.Double F ℍ[F,α,0,β] γ`, non-alternativity of 16-dimensional sedenion algebras, and a complete, characteristic-not-two proof of **Bruck–Kleinfeld Theorem A** (1951):

1. **Cayley–Dickson octonions and sedenions (`CayleyDicksonOctonion`)**: doubling generalized quaternion algebras `ℍ[F, α, 0, β]` via `PaperLib.CayleyDickson.Double` yields the 8-dimensional alternative `CayleyDicksonOctonion F α β γ`, whereas doubling once more gives a 16-dimensional sedenion algebra that fails to be alternative whenever `2 * γ * δ ≠ 0`.
2. **Nucleus, commutator squares, and quadraticity**: in any unital nonassociative alternative `F`-algebra `D` (`char F ≠ 2`) with no zero divisors, `nucleus D = assocCenter D`, every commutator square `(a * b - b * a)^2` lies in `assocCenter D`, and when `assocCenter D = F • 1` every element `x : D` satisfies `x^2 - t • x + n • 1 = 0` over `F`.
3. **Trace, conjugation, anisotropic norm, and Cayley–Dickson doubling**: unique `F`-linear trace `bkTrace : D →ₗ[F] F`, involutive anti-automorphism `bkConj : D →ₗ[F] D`, anisotropic multiplicative norm `bkNorm : D →*₀ F`, nondegenerate bilinear form `bkInner`, and isometric Cayley–Dickson doubling embeddings `PaperLib.CayleyDickson.Double F B (-bkNorm u) ≃ₙₐ[F] B'` from any proper finite-dimensional unital subalgebra `B`.
4. **Bruck–Kleinfeld Theorem A (`bruck_kleinfeld_octonion_division`, `bruck_kleinfeld_centralQuotient`)**: every nonassociative alternative algebra `D` without zero divisors over a field `F` (`char F ≠ 2`) with `assocCenter D = F • 1` has `F`-dimension `8`, is a two-sided nonassociative division ring `IsDivisionRing D`, and is isomorphic to `CayleyDicksonOctonion F α β γ` for some `α, β, γ ∈ Fˣ`. Specializing to `CentralQuotient R` classifies arbitrary nonassociative alternative rings without zero divisors and with nontrivial center and `2 R ≠ {0}` (illustrated on `TauCeti.CayleyDickson ℍ[ℤ]`).

**Main declarations**

- `NonAssocRing.CayleyDicksonOctonion`, `NonAssocRing.finrank_cayleyDicksonOctonion`, `NonAssocRing.instIsAlternativeCayleyDicksonOctonion`, `NonAssocRing.not_associative_cayleyDicksonOctonion`, `NonAssocRing.not_isAlternative_cayleyDicksonDouble_octonion`
- `NonAssocRing.nucleus_eq_assocCenter_of_not_associative`, `NonAssocRing.commutator_sq_mem_assocCenter`, `NonAssocRing.exists_quadratic_eq_zero`
- `NonAssocRing.bkTrace`, `NonAssocRing.bkConj`, `NonAssocRing.bkNorm`, `NonAssocRing.bkInner`, `NonAssocRing.exists_orthogonal_ne_zero_of_ne_top`, `NonAssocRing.bkConj_mem`, `NonAssocRing.doubledSubalgebra`, `NonAssocRing.cayleyDicksonDoubleEquiv`
- `NonAssocRing.bruck_kleinfeld_octonion_division`, `NonAssocRing.bruck_kleinfeld_centralQuotient`, `NonAssocRing.bruck_kleinfeld_centralQuotient_cayleyDickson_int`

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Bruck & Kleinfeld 1951](https://doi.org/10.1090/s0002-9939-1951-0045099-9), *The structure of alternative division rings*; [Schafer 1954](https://doi.org/10.2307/2372583), *On the algebras formed by the Cayley–Dickson process*


### Cayley--Dickson Doubling Calculus, Ladder Criteria, Real Forms, and Octonion Structurability

`PaperLib.Algebra.Octonion.CayleyDickson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CayleyDickson.lean) · 113 public theorems · 6 definitions · 1,067 lines

General Cayley--Dickson doubling invariants, sharp algebraic criteria governing the loss of commutativity, associativity, and alternativity along the Cayley--Dickson ladder, canonical `StarRing` structure and bundled `RingEquiv` realization of Zorn's split octonions, separation of split and compact octonion forms over linearly ordered commutative rings, and characteristic-free Allison structurability of conic alternative and octonion algebras:

1. **General Cayley--Dickson doubling calculus (`\label{def:octonion-cayley-dickson-doubling-invariants}`)**:
- Canonical base ring embedding `TauCeti.CayleyDickson.inl : A →+* CayleyDickson A`, imaginary slot injection `TauCeti.CayleyDickson.inr : A → CayleyDickson A`, and doubling generator `TauCeti.CayleyDickson.doublingUnit` ($\ell = \langle 0, 1 \rangle$) satisfying $\ell^2 = -1$, $\bar{\ell} = -\ell$, $\iota(b) \ell = \langle 0, b \rangle$, and unique decomposition $x = \iota(x_1) + \iota(x_2) \ell$.
- Propagation of scalar-linear involutions (`PaperLib.StructurableAlgebra.IsLinearStar`) and right scalar commutativity (`SMulCommClass`) across `Quaternion`, `QuaternionAlgebra`, and `CayleyDickson`.
- Relative Cayley--Dickson norm `TauCeti.CayleyDickson.cdNorm` and trace `TauCeti.CayleyDickson.cdTrace` over any commutative ring with involution, proving multiplicativity `cdNorm_mul`, `x + star x = inl (cdTrace x)`, `x * star x = star x * x = inl (cdNorm x)`, and the quadratic rank-two identity `mul_self_eq_cdTrace_sub_cdNorm`.
2. **Cayley--Dickson algebraic ladder criteria (`\label{thm:octonion-cayley-dickson-algebraic-ladder}`)**:
- Exact commutativity criterion `TauCeti.CayleyDickson.forall_mul_comm_iff`: `CayleyDickson A` is commutative iff `A` is commutative and `star` on `A` is the identity.
- Exact associativity criterion `TauCeti.CayleyDickson.forall_mul_assoc_iff`: `CayleyDickson A` is associative iff `A` is commutative and associative (hence `CayleyDickson ℍ[R]` is associative iff `(2 : R) = 0`, `associative_mul_quaternion_iff`).
- Retention of flexibility (`TauCeti.CayleyDickson.isFlexible_of_isAlternative_of_conic`, `instIsFlexibleCayleyDicksonOctonion`) and loss of both left and right alternativity at the `16`-dimensional sedenion step `CayleyDickson (Octonion R)` over any nontrivial commutative ring `R` (`not_isLeftAlternative_cayleyDickson_octonion`, `not_isRightAlternative_cayleyDickson_octonion`, `not_isAlternative_cayleyDickson_octonion`).
3. **Split Cayley--Dickson isomorphism and real-form separation (`\label{thm:octonion-cayley-dickson-isomorphism-real-forms}`)**:
- Canonical `Star`, `StarRing`, and `PaperLib.StructurableAlgebra.IsLinearStar R` instances on `TauCeti.Octonion R` via octonion conjugation `conj`, together with bundled star-preserving `R`-algebra isomorphism `TauCeti.Octonion.cayleyDicksonRingEquiv : CayleyDickson ℍ[R,0,1,1] ≃+* Octonion R` commuting with `star`, scalar action, `norm`, and `trace`.
- Over any linearly ordered commutative ring `R`, `CayleyDickson ℍ[R]` has no nonzero nilpotents (`TauCeti.CayleyDickson.mul_self_eq_zero_iff`) and only trivial idempotents `0` and `1` (`TauCeti.CayleyDickson.mul_self_eq_self_iff`), whereas `Octonion R` possesses nonzero square- zero elements and nontrivial idempotents; hence no non-unital ring homomorphism `Octonion R →ₙ+* CayleyDickson ℍ[R]` is injective (`TauCeti.Octonion.not_injective_nonUnitalRingHom_cayleyDickson_quaternion`) and `IsEmpty (Octonion R ≃+* CayleyDickson ℍ[R])` (`TauCeti.Octonion.isEmpty_ringEquiv_cayleyDickson_quaternion`).
4. **Allison structurability of octonion algebras (`\label{thm:octonion-structurability}`)**:
- Characteristic-free master theorem `StructurableAlgebra.isStructurable_of_alternative_of_add_star_eq_smul_one`: every unital alternative `R`-algebra with `R`-linear involution whose trace `z + star z` lies in `R • 1` is structurable over `R`, together with equivalence transfer `RingEquiv.isStructurable_iff`.
- Canonical instances `instIsStructurableOctonion`, `instIsStructurableCayleyDicksonQuaternion`, and `instIsStructurableCayleyDicksonSplitQuaternion` over every commutative ring `R`, plus exact identifications of `PaperLib.StructurableAlgebra.skewSubmodule` with the imaginary octonion submodules.

**Main declarations**

- `TauCeti.CayleyDickson.inl`, `TauCeti.CayleyDickson.inr`, `TauCeti.CayleyDickson.doublingUnit`, `TauCeti.CayleyDickson.decomp_inl_doublingUnit`, `TauCeti.CayleyDickson.cdNorm`, `TauCeti.CayleyDickson.cdTrace`, `TauCeti.CayleyDickson.self_add_star_eq_cdTrace`, `TauCeti.CayleyDickson.self_mul_star_eq_cdNorm`, `TauCeti.CayleyDickson.star_mul_self_eq_cdNorm`
- `TauCeti.CayleyDickson.forall_mul_comm_iff`, `TauCeti.CayleyDickson.forall_mul_assoc_iff`, `TauCeti.CayleyDickson.isFlexible_of_isAlternative_of_conic`, `TauCeti.CayleyDickson.not_isLeftAlternative_cayleyDickson_octonion`, `TauCeti.CayleyDickson.not_isRightAlternative_cayleyDickson_octonion`, `TauCeti.CayleyDickson.not_isAlternative_cayleyDickson_octonion`
- `TauCeti.Octonion.instStar`, `TauCeti.Octonion.instStarRing`, `TauCeti.Octonion.instIsLinearStar`, `TauCeti.Octonion.cayleyDicksonRingEquiv`, `TauCeti.CayleyDickson.mul_self_eq_zero_iff`, `TauCeti.CayleyDickson.mul_self_eq_self_iff`, `TauCeti.Octonion.not_injective_nonUnitalRingHom_cayleyDickson_quaternion`, `TauCeti.Octonion.isEmpty_ringEquiv_cayleyDickson_quaternion`
- `StructurableAlgebra.isStructurable_of_alternative_of_add_star_eq_smul_one`, `RingEquiv.isStructurable_iff`, `instIsStructurableOctonion`, `instIsStructurableCayleyDicksonQuaternion`, `instIsStructurableCayleyDicksonSplitQuaternion`

**Sources**: [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Schafer 1954](https://doi.org/10.2307/2372583), *On the algebras formed by the Cayley–Dickson process*; [Brown 1967](https://doi.org/10.2140/pjm.1967.20.415), *On generalized Cayley–Dickson algebras*; [Allison 1978](https://doi.org/10.1007/bf01351677), *A class of nonassociative algebras with involution containing the class of Jordan algebras*


### Scalar Involutions and Parameterized Cayley–Dickson Doubling

`PaperLib.Algebra.Octonion.CayleyDickson.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CayleyDickson/Basic.lean) · 131 public theorems · 11 definitions · 1,479 lines

Over a commutative ring `R`, a unital nonassociative `R`-algebra `A` equipped with a `StarRing` involution `star` carries a *scalar involution* (`PaperLib.StructurableAlgebra.IsScalarInvolution R A`) if `star` is `R`-linear and every element `x : A` has scalar trace `x + star x ∈ R • 1` and scalar norm `x * star x ∈ R • 1`.

**Main declarations**

- `PaperLib.StructurableAlgebra.IsScalarInvolution`, `PaperLib.StructurableAlgebra.isScalarInvolution_iff`, `PaperLib.StructurableAlgebra.IsScalarInvolution.star_mul_self_eq_mul_star`, `PaperLib.StructurableAlgebra.IsScalarInvolution.exists_sq_sub_smul_add_smul_eq_zero`, `PaperLib.StructurableAlgebra.IsScalarInvolution.rightMulPow_mem_span`, `PaperLib.StructurableAlgebra.isPowerAssociative_of_isScalarInvolution`, `PaperLib.StructurableAlgebra.isConicAlternative_iff_isAlternative_and_isScalarInvolution`, `PaperLib.StructurableAlgebra.isTwoSidedInverse_of_mul_star_eq_smul_one`
- `PaperLib.StructurableAlgebra.instIsScalarInvolutionSelf`, `PaperLib.StructurableAlgebra.instIsScalarInvolutionQuadraticAlgebra`, `PaperLib.StructurableAlgebra.instIsScalarInvolutionQuaternionAlgebra`, `PaperLib.StructurableAlgebra.instIsScalarInvolutionCayleyDicksonQuaternion`, `PaperLib.StructurableAlgebra.instIsScalarInvolutionOctonion`, `PaperLib.StructurableAlgebra.not_isScalarInvolution_matrixRat2`, `PaperLib.StructurableAlgebra.not_isScalarInvolution_prod_rat`
- `PaperLib.TrivialStarWrapper.instField`, `PaperLib.TrivialStarWrapper.ringEquivBase`, `PaperLib.TrivialStarWrapper.equivBase`, `PaperLib.TrivialStarWrapper.instIsScalarInvolution`
- `PaperLib.CayleyDickson.Double`, `PaperLib.CayleyDickson.Double.linearEquivProd`, `PaperLib.CayleyDickson.Double.finrank_eq`, `PaperLib.CayleyDickson.Double.inl`, `PaperLib.CayleyDickson.Double.inr`, `PaperLib.CayleyDickson.Double.doublingUnit`, `PaperLib.CayleyDickson.Double.equivCayleyDickson`, `PaperLib.CayleyDickson.Double.cdNorm`, `PaperLib.CayleyDickson.Double.cdTrace`, `PaperLib.CayleyDickson.Double.cdNorm_mul`
- `PaperLib.StructurableAlgebra.IsScalarInvolution.instDouble`, `PaperLib.CayleyDickson.IsFlexible.instDouble`, `PaperLib.CayleyDickson.IsPowerAssociative.instDouble`, `PaperLib.CayleyDickson.Double.forall_mul_comm_iff`, `PaperLib.CayleyDickson.Double.forall_mul_assoc_iff`

**Literature-linked results**

- *theorem, close match* — Proves the quadratic characteristic equation x^2 - T(x)x + N(x) = 0, conic-alternative equivalence, trace and norm formulas on the double, and the associativity criterion for Cayley-Dickson doubling. (7 declarations; McCrimmon 1985; Kunze & Scheinberg 1986; Schafer 1954)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [McCrimmon 1985](https://doi.org/10.2140/pjm.1985.116.85), *Nonassociative algebras with scalar involution*; [Schafer 1954](https://doi.org/10.2307/2372583), *On the algebras formed by the Cayley–Dickson process*; [Allison & Faulkner 1984](https://doi.org/10.1090/s0002-9947-1984-0735416-2), *A Cayley–Dickson process for a class of structurable algebras*; [Kunze & Scheinberg 1986](https://doi.org/10.2140/pjm.1986.124.159), *Alternative algebras having scalar involutions*


### Binary Basis, XOR Multiplication Table, and Diagonal Norm of the Cayley–Dickson Tower

`PaperLib.Algebra.Octonion.CayleyDickson.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CayleyDickson/Basis.lean) · 22 public theorems · 4 definitions · 624 lines

This module constructs the canonical ordered `R`-basis `(e_i)_{0 ≤ i < 2 ^ t}` of the iterated Cayley–Dickson algebra `PaperLib.CayleyDickson.Tower R t γ` and establishes its multiplicative and quadratic-form structure:

1. **Canonical binary basis (`Tower.basis`)**:
- `Tower.basis : Module.Basis (Fin (2 ^ t)) R (Tower R t γ)`, `Module.Free`, `Module.Finite`, `Tower.finrank_eq : Module.finrank R (Tower R t γ) = 2 ^ t`.
- Recursive decomposition `Tower.basis_apply_lt` (`e_i = inl (e_i)` for `i < 2 ^ t`) and `Tower.basis_apply_ge` (`e_{2^t + j} = inr (e_j)`), `Tower.basis_zero`, `Tower.star_basis_zero`, `Tower.star_basis_of_pos`, `Tower.snocEquiv_basis_lt`, `Tower.snocEquiv_basis_ge`, and trace coordinate extraction `Tower.cdTrace_eq_two_mul_repr_zero`.
2. **XOR basis multiplication table (`Tower.basisMulCoeff`, `Tower.basis_mul`)**:
- `Tower.basis_mul`: `e_i * e_j = basisMulCoeff γ i j • e_{i ^^^ j}` via bitwise XOR.
- Unit preservation `Tower.isUnit_basisMulCoeff`, square law `Tower.basis_sq`, `-1` specialization `Tower.basisMulCoeff_self_neg_one`, and characteristic-free anticommutativity `Tower.basis_mul_anticomm` for distinct imaginary basis elements `e_i, e_j` (`0 < i, j`).
3. **Diagonal norm formula and division criterion (`Tower.basisNormWeight`)**:
- `Tower.cdNorm_eq_sum_basisNormWeight`: `cdNorm x = ∑ i, basisNormWeight γ i * x_i ^ 2`, specializing to `Tower.cdNorm_eq_sum_sq_of_neg_one` when `γ_k = -1`.
- Schafer's finite-dimensional division characterization `Tower.isDivisionRing_iff_noZeroDivisors` over any field `K`.

**Main declarations**

- `PaperLib.CayleyDickson.Tower.basis`, `PaperLib.CayleyDickson.Tower.finrank_eq`, `PaperLib.CayleyDickson.Tower.basis_apply_lt`, `PaperLib.CayleyDickson.Tower.basis_apply_ge`, `PaperLib.CayleyDickson.Tower.basis_zero`, `PaperLib.CayleyDickson.Tower.star_basis_zero`, `PaperLib.CayleyDickson.Tower.star_basis_of_pos`, `PaperLib.CayleyDickson.Tower.cdTrace_eq_two_mul_repr_zero`
- `PaperLib.CayleyDickson.Tower.basisMulCoeff`, `PaperLib.CayleyDickson.Tower.isUnit_basisMulCoeff`, `PaperLib.CayleyDickson.Tower.basisMulCoeff_self_neg_one`, `PaperLib.CayleyDickson.Tower.basis_mul`, `PaperLib.CayleyDickson.Tower.basis_sq`, `PaperLib.CayleyDickson.Tower.basis_mul_anticomm`
- `PaperLib.CayleyDickson.Tower.basisNormWeight`, `PaperLib.CayleyDickson.Tower.basisNormWeight_neg_one`, `PaperLib.CayleyDickson.Tower.cdNorm_eq_sum_basisNormWeight`, `PaperLib.CayleyDickson.Tower.cdNorm_basis`, `PaperLib.CayleyDickson.Tower.cdNorm_eq_sum_sq_of_neg_one`, `PaperLib.CayleyDickson.Tower.isDivisionRing_iff_noZeroDivisors`

**Literature-linked results**

- *theorem, close match* — Proves rank 2^t, conjugation sign on non-identity basis vectors, anticommutativity and square laws for basis products, diagonalization of the Cayley-Dickson norm, and equivalence of division and no-zero-divisors. (8 declarations; Schafer 1954; Brown 1967; Baez 2001)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Schafer 1954](https://doi.org/10.2307/2372583), *On the algebras formed by the Cayley–Dickson process*; [Brown 1967](https://doi.org/10.2140/pjm.1967.20.415), *On generalized Cayley–Dickson algebras*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### The Cayley–Dickson Algebraic Ladder and Splitting Criteria

`PaperLib.Algebra.Octonion.CayleyDickson.Ladder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CayleyDickson/Ladder.lean) · 55 public theorems · 6 definitions · 1,086 lines

This module establishes the low-step structural identifications, the Cayley–Dickson algebraic ladder across dimensions `2^t` (`t = 0, 1, 2, 3` and `t ≥ 4`), real division forms, finite-field splitting, and rational prime quaternion splitting:

1. **Low-step identifications (`PaperLib.CayleyDickson.Tower`)**:
- `t = 1`: `Tower.oneEquivQuadraticAlgebra : Tower R 1 γ ≃+* QuadraticAlgebra R (γ 0) 0`, intertwining involution, scalar multiplication, trace, and norm.
- `t = 2`: `Tower.twoEquivQuaternion : Tower R 2 γ ≃+* ℍ[R,γ 0,0,γ 1]`, intertwining involution, scalar multiplication, norm form, and invertibility.
- `t = 3`: `Tower.threeEquivDoubleQuat : Tower R 3 γ ≃+* Double R ℍ[R,γ 0,0,γ 1] (γ 2)`, `Tower.threeNegOneEquivCayleyDickson : Tower R 3 (fun _ ↦ -1) ≃+* TauCeti.CayleyDickson ℍ[R]`, and `Tower.threeEquivOctonion : Tower R 3 ![1, 1, -1] ≃+* TauCeti.Octonion R` (when `[Invertible (2 : R)]`).
2. **The Cayley–Dickson algebraic ladder**:
- `t ≤ 1`: commutativity and associativity (`Tower.mul_comm_of_le_one`, `Tower.mul_assoc_of_le_one`).
- `t = 2`: associativity (`Tower.mul_assoc_two`) and exact commutativity criterion (`Tower.forall_mul_comm_two_iff : ... ↔ (2 : R) = 0`), propagating noncommutativity to all `t ≥ 2` (`Tower.not_forall_mul_comm_of_two_le`).
- `t = 3`: exact associativity criterion (`Tower.forall_mul_assoc_three_iff : ... ↔ (2 : R) = 0`), unconditional alternativity via `double_isAlternative_of_ring` (`Tower.instIsAlternativeThree`), and norm multiplicativity (`Tower.cdNorm_mul_three`, `Tower.cdNorm_mul_of_le_three`) over any commutative ring `R`, yielding `Tower.isDivisionRing_of_le_three_iff_forall_cdNorm_ne_zero` and `Tower.exists_mul_eq_zero_of_le_three_iff_cdNorm_eq_zero` over fields.
- `t ≥ 4`: universal non-alternativity (`Tower.not_isLeftAlternative_of_four_le`, `Tower.not_isRightAlternative_of_four_le`, `Tower.not_isAlternative_of_four_le` whenever `(2 : R) ≠ 0`), universal non-composition (`Tower.exists_cdNorm_mul_ne_of_four_le` whenever `4 * γ 0 * γ 1 * γ 2 * γ 3 ≠ 0`), and the classical sedenion zero-divisor identity `(e_3 + e_{10})(e_6 - e_{15}) = 0` (`Tower.sedenion_zeroDivisor_mul_eq_zero`) when `γ_k = -1`.
- Real division forms: anisotropic norms for all `t` when `γ_k = -1` over `ℝ` (`Tower.cdNorm_eq_zero_real_iff`), universal two-sided invertibility of nonzero elements (`Tower.exists_isTwoSidedInverse_real_of_neg_one`), and `IsDivisionRing (Tower ℝ t (fun _ ↦ -1))` for `t ≤ 3` (`Tower.isDivisionRing_real_of_le_three`).
3. **Splitting over finite fields and rational prime quaternions**:
- Over every finite field `F` with `[Invertible (2 : F)]`, `b = x ^ 2 - a * y ^ 2` is solvable whenever `a ≠ 0` (`PaperLib.CayleyDickson.FiniteField.exists_eq_sq_sub_mul_sq`), so every `ℍ[F,a,b]` (`a, b ∈ Fˣ`) splits as `M₂(F)` (`PaperLib.CayleyDickson.QuaternionAlgebra.nonempty_algEquiv_matrix_of_finiteField`), and every `Tower F t γ` with `t ≥ 2` and `γ 0 ≠ 0`, `γ 1 ≠ 0` has nonzero elements of zero norm, zero divisors, and is not a division algebra (`Tower.not_isDivisionRing_of_finiteField_of_two_le`).
- Over `ℚ`, for prime `q : ℕ`, `(∃ x y : ℚ, (q : ℚ) = x ^ 2 + y ^ 2) ↔ q = 2 ∨ q % 4 = 1` (`PaperLib.CayleyDickson.sq_add_sq_rat_prime_iff`), so `ℍ[ℚ,-1,q]` (and `Tower ℚ 2 ![-1, q]`) splits as `M₂(ℚ)` if and only if `q = 2 ∨ q % 4 = 1`.

**Main declarations**

- `PaperLib.CayleyDickson.Tower.oneEquivQuadraticAlgebra`, `PaperLib.CayleyDickson.Tower.twoEquivQuaternion`, `PaperLib.CayleyDickson.Tower.threeEquivDoubleQuat`, `PaperLib.CayleyDickson.Tower.threeNegOneEquivCayleyDickson`, `PaperLib.CayleyDickson.Tower.threeEquivOctonion`
- `PaperLib.CayleyDickson.Tower.mul_comm_of_le_one`, `PaperLib.CayleyDickson.Tower.mul_assoc_of_le_one`, `PaperLib.CayleyDickson.Tower.mul_assoc_two`, `PaperLib.CayleyDickson.Tower.forall_mul_comm_two_iff`, `PaperLib.CayleyDickson.Tower.forall_mul_assoc_three_iff`, `PaperLib.CayleyDickson.double_isAlternative_of_ring`, `PaperLib.CayleyDickson.Tower.instIsAlternativeThree`, `PaperLib.CayleyDickson.Tower.cdNorm_mul_three`, `PaperLib.CayleyDickson.Tower.cdNorm_mul_of_le_three`, `PaperLib.CayleyDickson.Tower.isDivisionRing_of_le_three_iff_forall_cdNorm_ne_zero`, `PaperLib.CayleyDickson.Tower.exists_mul_eq_zero_of_le_three_iff_cdNorm_eq_zero`
- `PaperLib.CayleyDickson.Tower.not_isAlternative_of_four_le`, `PaperLib.CayleyDickson.Tower.exists_cdNorm_mul_ne_of_four_le`, `PaperLib.CayleyDickson.Tower.sedenion_zeroDivisor_mul_eq_zero`, `PaperLib.CayleyDickson.Tower.not_noZeroDivisors_neg_one_of_four_le`, `PaperLib.CayleyDickson.Tower.cdNorm_eq_zero_real_iff`, `PaperLib.CayleyDickson.Tower.isDivisionRing_real_of_le_three`
- `PaperLib.CayleyDickson.FiniteField.exists_eq_sq_sub_mul_sq`, `PaperLib.CayleyDickson.QuaternionAlgebra.nonempty_algEquiv_matrix_of_finiteField`, `PaperLib.CayleyDickson.Tower.not_isDivisionRing_of_finiteField_of_two_le`, `PaperLib.CayleyDickson.sq_add_sq_rat_prime_iff`, `PaperLib.CayleyDickson.QuaternionAlgebra.nonempty_algEquiv_matrix_rat_neg_one_prime_iff`, `PaperLib.CayleyDickson.Tower.nonempty_ringEquiv_matrix_rat_neg_one_prime_iff`

**Literature-linked results**

- *theorem, close match* — Proves loss of commutativity at t >= 2, associativity at t >= 3, and alternativity/norm-multiplicativity/division at t >= 4, real division for t &lt;= 3, Wedderburn finite-field splitting, and rational prime quaternion splitting. (11 declarations; Schafer 1954; Albert 1942; Baez 2001; Brown 1967)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Schafer 1954](https://doi.org/10.2307/2372583), *On the algebras formed by the Cayley–Dickson process*; [Albert 1942](https://doi.org/10.2307/1968887), *Quadratic Forms Permitting Composition*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Brown 1967](https://doi.org/10.2140/pjm.1967.20.415), *On generalized Cayley–Dickson algebras*


### Placed Cayley–Dickson Doublings and Quadratic Algebras

`PaperLib.Algebra.Octonion.CayleyDickson.PlacedDoubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CayleyDickson/PlacedDoubling.lean) · 70 public theorems · 18 definitions · 835 lines

Parameterized Cayley–Dickson doublings $(A, \gamma)_p$ over nonassociative rings with involution at general noncentral parameters `γ : A` under the left, middle, and right placement conventions `p ∈ {left, middle, right}` (`PaperLib.CayleyDickson.Placed.DoublePlaced p A γ`), together with quadratic algebras (`PaperLib.CayleyDickson.Placed.IsQuadratic`) and the scalar-parameter bridge to `PaperLib.CayleyDickson.Double`:

1. **Quadratic algebras**: `PaperLib.CayleyDickson.Placed.IsStarOne`, `PaperLib.CayleyDickson.Placed.IsQuadratic`, and the implication from `PaperLib.StructurableAlgebra.IsScalarInvolution` to quadraticity.
2. **Placed doublings `(A, γ)_L / _M / _R`**: `PaperLib.CayleyDickson.Placed.Placement`, `PaperLib.CayleyDickson.Placed.DoublePlaced`, `PaperLib.CayleyDickson.Placed.Double`, `PaperLib.CayleyDickson.Placed.DoubleM`, `PaperLib.CayleyDickson.Placed.DoubleR`, `NonAssocRing` and module structures, embeddings `inl` and `inr`, equivalence when `γ ∈ NonAssocRing.assocCenter A`, bridge `ringEquivTauCetiDouble` to `PaperLib.CayleyDickson.Double`, failure of third-power-associativity and flexibility when `star γ ≠ γ`, and exact division-ring and nucleus characterizations over fields with involution.

**Main declarations**

- `PaperLib.CayleyDickson.Placed.IsStarOne`, `PaperLib.CayleyDickson.Placed.IsQuadratic`, `PaperLib.CayleyDickson.Placed.IsQuadratic.of_isScalarInvolution`
- `PaperLib.CayleyDickson.Placed.Placement`, `PaperLib.CayleyDickson.Placed.DoublePlaced`, `PaperLib.CayleyDickson.Placed.Double`, `PaperLib.CayleyDickson.Placed.DoubleM`, `PaperLib.CayleyDickson.Placed.DoubleR`, `PaperLib.CayleyDickson.Placed.DoublePlaced.linearEquivConwaySmith`, `PaperLib.CayleyDickson.Placed.DoublePlaced.linearEquivProd`, `PaperLib.CayleyDickson.Placed.DoublePlaced.equivLeftOfMemAssocCenter`, `PaperLib.CayleyDickson.Placed.DoublePlaced.ringEquivTauCetiDouble`, `PaperLib.CayleyDickson.Placed.DoublePlaced.not_isThirdPowerAssociative`, `PaperLib.CayleyDickson.Placed.DoublePlaced.not_isFlexible`, `PaperLib.CayleyDickson.Placed.DoublePlaced.noZeroDivisors_of_star_ne`, `PaperLib.CayleyDickson.Placed.DoublePlaced.isDivisionRing_of_star_ne`, `PaperLib.CayleyDickson.Placed.DoublePlaced.nucleusRingEquiv`

**Literature-linked results**

- *theorem, close match* — Proves doubling-unit square and commutation laws, failure of third-power associativity for general noncentral placements, and zero-divisor criteria when gamma != star(gamma). (7 declarations; Allison & Faulkner 1984; Brown 1967; Albert 1942)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Polishchuk & Positselski 2005](https://doi.org/10.1090/ulect/037), *Quadratic Algebras*; [Allison & Faulkner 1984](https://doi.org/10.1090/s0002-9947-1984-0735416-2), *A Cayley–Dickson process for a class of structurable algebras*; [Brown 1967](https://doi.org/10.2140/pjm.1967.20.415), *On generalized Cayley–Dickson algebras*; [McCrimmon 1985](https://doi.org/10.2140/pjm.1985.116.85), *Nonassociative algebras with scalar involution*; [Albert 1942](https://doi.org/10.2307/1968887), *Quadratic Forms Permitting Composition*


### Iterated Cayley–Dickson Tower, Step Equivalences, Trace, Norm, and Invertibility

`PaperLib.Algebra.Octonion.CayleyDickson.Tower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CayleyDickson/Tower.lean) · 142 public theorems · 27 definitions · 1,169 lines

Over any commutative ring `R`, given a dimension parameter `t : ℕ` and parameter tuple `γ : Fin t → R`, the **iterated Cayley–Dickson tower** `PaperLib.CayleyDickson.Tower R t γ` starts at `t = 0` from `PaperLib.TrivialStarWrapper R` and doubles inductively via `Double R (Tower R t (Fin.init γ)) (γ (Fin.last t))`.

**Main declarations**

- `PaperLib.CayleyDickson.Double.congr`
- `PaperLib.CayleyDickson.Tower`, `PaperLib.CayleyDickson.Tower.zeroEquiv`, `PaperLib.CayleyDickson.Tower.zeroEquivBase`, `PaperLib.CayleyDickson.Tower.succEquiv`, `PaperLib.CayleyDickson.Tower.zeroLinearEquiv`, `PaperLib.CayleyDickson.Tower.succLinearEquiv`, `PaperLib.CayleyDickson.Tower.castParam`, `PaperLib.CayleyDickson.Tower.snocEquiv`, `PaperLib.CayleyDickson.Tower.mkZero`, `PaperLib.CayleyDickson.Tower.mkPair`, `PaperLib.CayleyDickson.Tower.fst`, `PaperLib.CayleyDickson.Tower.snd`, `PaperLib.CayleyDickson.Tower.inl`, `PaperLib.CayleyDickson.Tower.inr`, `PaperLib.CayleyDickson.Tower.doublingUnit`, `PaperLib.CayleyDickson.Tower.embedLe`
- `PaperLib.CayleyDickson.Tower.cdTrace`, `PaperLib.CayleyDickson.Tower.cdTraceLinearMap`, `PaperLib.CayleyDickson.Tower.cdNorm`, `PaperLib.CayleyDickson.Tower.self_add_star_eq_cdTrace`, `PaperLib.CayleyDickson.Tower.self_mul_star_eq_cdNorm`, `PaperLib.CayleyDickson.Tower.star_mul_self_eq_cdNorm`, `PaperLib.CayleyDickson.Tower.mul_self_eq_cdTrace_smul_sub_cdNorm`, `PaperLib.CayleyDickson.Tower.isTwoSidedInverse_of_cdNorm_isUnit`, `PaperLib.CayleyDickson.Tower.isTwoSidedInverse_inv_smul_star`, `PaperLib.CayleyDickson.Tower.exists_isTwoSidedInverse_of_cdNorm_ne_zero`

**Literature-linked results**

- *theorem, close match* — Proves inductive multiplication, sub-tower embedding injectivity, doubling-unit conjugation, and recursive trace and norm identities across all steps of the Cayley-Dickson tower. (8 declarations; Schafer 1954; Brown 1967; Baez 2001)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Schafer 1954](https://doi.org/10.2307/2372583), *On the algebras formed by the Cayley–Dickson process*; [Brown 1967](https://doi.org/10.2140/pjm.1967.20.415), *On generalized Cayley–Dickson algebras*; [McCrimmon 1985](https://doi.org/10.2140/pjm.1985.116.85), *Nonassociative algebras with scalar involution*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### Doubling Bases, Orthogonality, and Low-Level Bridges Along the Cayley--Dickson Tower

`PaperLib.Algebra.Octonion.CayleyDicksonBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CayleyDicksonBasis.lean) · 64 public theorems · 11 definitions · 760 lines

Canonical `2 ^ k * d`-element doubling `R`-bases `iterBasis b k` of the iterated Cayley--Dickson tower `CayleyDicksonIter A k` induced by a base `R`-basis `b : Module.Basis (Fin d) R A`, recursive lower/upper-half evaluations, imaginary conjugation and `-1` square identities, doubling product law, `d`-block and scalar-functional orthogonality under `baseProj`, specialization `octIterBasis R k` to the `2 ^ (k + 3)`-dimensional octonion tower generated by `fanoBasis R`, and star- and scalar-preserving ring equivalences connecting `CayleyDicksonIter` to `ℂ`, `ℍ[R]`, `CayleyDickson ℍ[R]`, and the shifted octonion tower, proved under standard Lean axioms.

**Main declarations**

- `CayleyDicksonTower.iterBasisEquiv`, `CayleyDicksonTower.iterBasis`, `CayleyDicksonTower.doublingUnitIter`: canonical doubling `R`-basis of `CayleyDicksonIter A k` with recursive lower/upper-half formulas (`iterBasis_succ_castLE`, `iterBasis_succ_natAdd`, `iterBasis_succ_stepEmbed`, `iterBasis_succ_inr`, `iterBasis_succ_eq_mul_doublingUnit`) and embedding compatibility `iterEmbed_iterBasis`.
- `CayleyDicksonTower.iterBasis_zero_unit`, `CayleyDicksonTower.star_iterBasis_of_ne_zero`, `CayleyDicksonTower.iterBasis_mul_self_of_ne_zero`, `CayleyDicksonTower.iterBasis_doubling_mul`, `CayleyDicksonTower.iterBasis_mul_star_self`, `CayleyDicksonTower.baseProj_mul_star_iterBasis_of_div_ne`, `CayleyDicksonTower.map_baseProj_iterBasis_mul_star`: unit, conjugation, square, doubling multiplication, block-orthogonality, and scalar-orthonormality laws for `iterBasis`.
- `CayleyDicksonTower.octIterBasis`, `CayleyDicksonTower.finrank_octonion_cayleyDicksonIter`, `CayleyDicksonTower.re_baseProj_octIterBasis_mul_star`, `CayleyDicksonTower.octIterBasis_repr_eq`: standard `2 ^ (k + 3)`-element Fano-induced basis of `CayleyDicksonIter (CayleyDickson ℍ[R]) k` with real-part orthonormality and coordinate recovery.
- `CayleyDicksonTower.congrIterSucc`, `CayleyDicksonTower.iterOneEquivComplex`, `CayleyDicksonTower.iterTwoEquivQuaternion`, `CayleyDicksonTower.iterThreeEquivOctonion`, `CayleyDicksonTower.iterShiftEquiv`: functorial step equivalence and canonical star- and scalar-preserving ring isomorphisms `CayleyDicksonIter ℝ 1 ≃+* ℂ`, `CayleyDicksonIter R 2 ≃+* ℍ[R]`, `CayleyDicksonIter R 3 ≃+* CayleyDickson ℍ[R]`, and `CayleyDicksonIter R (k + 3) ≃+* CayleyDicksonIter (CayleyDickson ℍ[R]) k`.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Dickson 1919](https://doi.org/10.2307/1967865), *On quaternions and their generalization and the history of the eight square theorem*; [Schafer 1954](https://doi.org/10.2307/2372583), *On the algebras formed by the Cayley–Dickson process*


### Iterated Cayley--Dickson Tower, Star-Preserving Embeddings, and Coordinate Projections

`PaperLib.Algebra.Octonion.CayleyDicksonTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CayleyDicksonTower.lean) · 79 public theorems · 10 definitions · 736 lines

Iterated Cayley--Dickson doubling tower `CayleyDicksonIter A k` over an arbitrary base carrier `A`, coherence-preserving recursive algebraic, star-ring, module, scalar-tower, and finiteness instances for all `k : ℕ`, rank-doubling formula `finrank_cayleyDicksonIter`, canonical star-preserving ring embeddings (`stepEmbed`, `iterEmbed`, `iterEmbedLe`), index-transport ring equivalences (`castRingEquiv`), and `R`-linear coordinate projections (`stepProj`, `baseProj`), proved under standard Lean axioms.

**Main declarations**

- `CayleyDicksonTower.CayleyDicksonIter`, `CayleyDicksonTower.mkIter`: the `k`-th iterated Cayley--Dickson double `CayleyDicksonIter A 0 = A`, `CayleyDicksonIter A (k + 1) = CayleyDickson (CayleyDicksonIter A k)`, with recursive `AddCommGroupWithOne`, `NonAssocRing`, `StarRing`, `Module R`, `SMulCommClass`, `IsScalarTower`, `PaperLib.StructurableAlgebra.IsLinearStar`, `Nontrivial`, `Module.Free`, and `Module.Finite` instances.
- `CayleyDicksonTower.zeroLinearEquiv`, `CayleyDicksonTower.linearEquivProdIter`, `CayleyDicksonTower.finrank_cayleyDicksonIter`: canonical `R`-linear identifications at levels `0` and `k + 1` and the rank-doubling formula `Module.finrank R (CayleyDicksonIter A k) = 2 ^ k * Module.finrank R A`.
- `CayleyDicksonTower.stepEmbed`, `CayleyDicksonTower.iterEmbed`, `CayleyDicksonTower.castRingEquiv`, `CayleyDicksonTower.iterEmbedLe`: canonical star- and scalar-preserving injective ring homomorphisms and transport equivalences along the tower, with directed-system functoriality `iterEmbed_add` and `iterEmbedLe_comp`.
- `CayleyDicksonTower.stepProj`, `CayleyDicksonTower.baseProj`: canonical `R`-linear coordinate projections onto the predecessor level and the base algebra `A`, satisfying `stepProj_mul_star`, `baseProj_iterEmbed_zero`, `baseProj_iterEmbedLe_zero`, `baseProj_star`, and `baseProj_one`.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Dickson 1919](https://doi.org/10.2307/1967865), *On quaternions and their generalization and the history of the eight square theorem*; [Schafer 1954](https://doi.org/10.2307/2372583), *On the algebras formed by the Cayley–Dickson process*; [Brown 1967](https://doi.org/10.2140/pjm.1967.20.415), *On generalized Cayley–Dickson algebras*


### Central Quotient Rings and Central Fraction Rings of Nonassociative Rings

`PaperLib.Algebra.Octonion.CentralQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CentralQuotient.lean) · 77 public theorems · 18 definitions · 1,206 lines

Flags: 4 formalization caveats

Over an arbitrary (not necessarily unital, not necessarily associative) ring `R`, Bruck and Kleinfeld (1951) localized `R` at the multiplicative subset `centralRegular R` of regular elements in `assocCenter R`. Formal fractions `r / c` with `c ∈ centralRegular R` form a unital nonassociative ring `CentralQuotient R` (`R // C`) into which `R` embeds canonically when `centralRegular R` is nonempty, while the analogous localization `CentralFractionRing R` of `assocCenter R` acts centrally on `CentralQuotient R`, identifies canonically with `assocCenter (CentralQuotient R)`, and forms a field when `R` has no zero divisors and nontrivial center.

**Main declarations**

- `NonAssocRing.centralRegular`, `NonAssocRing.mul_mem_centralRegular`, `NonAssocRing.mem_centralRegular_iff_ne_zero`, `NonAssocRing.nonempty_centralRegular_iff`, `NonAssocRing.one_mem_centralRegular`: central regular elements and their closure properties.
- `NonAssocRing.CentralQuotient`, `NonAssocRing.instNonAssocRingCentralQuotient`, `NonAssocRing.CentralQuotient.mk`, `NonAssocRing.CentralQuotient.exists_common_denom₂`, `NonAssocRing.CentralQuotient.exists_common_denom₃`, `NonAssocRing.toCentralQuotient`, `NonAssocRing.toCentralQuotientRingHom`, `NonAssocRing.toCentralQuotient_injective`.
- `NonAssocRing.CentralFractionRing`, `NonAssocRing.instCommRingCentralFractionRing`, `NonAssocRing.isField_centralFractionRing`, `NonAssocRing.instFieldCentralFractionRing`, `NonAssocRing.instModuleCentralFractionRingCentralQuotient`, `NonAssocRing.assocCenterCentralQuotientEquiv`, `NonAssocRing.centralFractionRingEquivFractionRing`.
- `NonAssocRing.nontrivial_centralQuotient_iff`, `NonAssocRing.instIsAlternativeCentralQuotient`, `NonAssocRing.noZeroDivisors_centralQuotient`, `NonAssocRing.not_associative_centralQuotient`, `NonAssocRing.two_ne_zero_centralQuotient`, `NonAssocRing.two_ne_zero_centralFractionRing`, and concrete witnesses on `TauCeti.CayleyDickson ℍ[ℤ]`.

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Bruck & Kleinfeld 1951](https://doi.org/10.1090/s0002-9939-1951-0045099-9), *The structure of alternative division rings*


### Compact Octonion Automorphisms $G_2$, Cayley--Dickson Frames, and Transitivity

`PaperLib.Algebra.Octonion.CompactG2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CompactG2.lean) · 82 public theorems · 16 definitions · 768 lines

Compact exceptional group $G_2 = \mathrm{Aut}(\mathbb{O})$ realized canonically as `RingAut TauCeti.DivisionOctonionReal`, delegating automatic real-linearity, metric/cross-product preservation, Cayley--Dickson doubling rules, and frame transitivity to `PaperLib.Analysis.Octonion.Automorphism` (`DivisionOctonionReal.AlgAut.ofRingEquiv`, `TauCeti.CayleyDickson.*`, and `DivisionOctonionReal.cayleyDoublingAut`), together with quaternion basis sum identities in `namespace Quaternion`.

**Main declarations**

- **Automatic $\mathbb{R}$-linearity & isometries (`namespace TauCeti.DivisionOctonionReal`)**: `forall_mul_comm_iff`, `map_smul_one`, `map_smul_real`, `map_re`, `map_trace`, `map_star`, `map_normSq`, `map_norm`, `map_inner`, `map_cross`, `map_imaginary`, `map_mem_imaginary_iff`, `toLinearIsometryEquiv`, `imaginaryIsometry`, `imaginaryIsometry_injective`.
- **Cayley--Dickson frames & doubling rules (`namespace TauCeti.DivisionOctonionReal`)**: `stdI`, `stdJ`, `stdK`, `stdL`, `inl_eq_sum`, `IsOrthonormalImagPair`, `IsCayleyDicksonTriple`, `isCayleyDicksonTriple_std`, `quatSubspace`, `quatEmbed`, `quatLinearIsometry`, `finrank_quatSubspace`, `quatEmbed_mul_perp`, `perp_mul_quatEmbed_mul_quatEmbed`, `quatEmbed_mul_perp_mul_quatEmbed`, `quatEmbed_mul_quatEmbed_mul_perp`, `quatEmbed_mul_perp_mul_quatEmbed_mul_perp`, `IsCayleyDicksonTriple.quatEmbed_mul_quatEmbed_mul_l`, `IsCayleyDicksonTriple.quatEmbed_mul_l_mul_quatEmbed`, `IsCayleyDicksonTriple.quatEmbed_mul_l_mul_quatEmbed_mul_l`.
- **Quaternion frame sums (`namespace Quaternion`)**: `quatImagBasis`, `quatBasis`, `quatBasis_eq_orthonormalBasisOneIJK`, `sum_quatImagBasis_mul_mul`, `sum_quatBasis_mul_mul_star`, `sum_star_quatBasis_mul_mul_star`, `sum_star_quatBasis_mul_mul`.
- **Frame automorphisms & transitivity (`namespace TauCeti.DivisionOctonionReal`)**: `frameEquiv`, `eq_of_map_stdTriple`, `eq_of_map_triple`, `exists_aut_map_triple`, `existsUnique_aut_map_triple`, `exists_cdTriple_of_orthonormal_pair`, `exists_aut_map_orthonormal_pair`, `exists_orthonormal_pair_of_unit_imaginary`, `exists_aut_map_unit_imaginary`.

**Sources**: [Harvey 1990](https://openalex.org/W649989581), *Spinors and Calibrations*; [Adams 1996](https://openalex.org/W1530215243), *Lectures on Exceptional Lie Groups*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*


### Stabilizers $\mathrm{Sp}(1) \simeq \mathrm{SU}(2) \subset \mathrm{SU}(3) \subset G_2$

`PaperLib.Algebra.Octonion.CompactG2Stabilizers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/CompactG2Stabilizers.lean) · 33 public theorems · 23 definitions · 1,048 lines

Explicit stabilizer subgroups and derivation subalgebras of the compact exceptional group $G_2 = \mathrm{Aut}(\mathbb{O})$ in `namespace DivisionOctonionReal`:

- The pair stabilizer $\mathrm{Stab}_{G_2}(u, v) \simeq \mathrm{Sp}(1)$ of an orthonormal imaginary pair, together with the Lie algebra of derivations vanishing on $\mathbb{H} = \langle 1, u, v, uv \rangle$ and its $\mathrm{Ad}$-equivariant isomorphism $\mathrm{Im}(\mathbb{H}) \simeq \mathrm{Der}_{\mathbb{H}}(\mathbb{O})$.
- The unit imaginary stabilizer $\mathrm{Stab}_{G_2}(n) \simeq \mathrm{SU}(3)$, constructed explicitly via the $\mathbb{C} \oplus \mathbb{C}^3$ splitting of $\mathbb{O}$.
- Exact compatibility of the block-diagonal inclusion $\mathrm{Sp}(1) \simeq \mathrm{SU}(2) \hookrightarrow \mathrm{SU}(3)$ with $\mathrm{Stab}_{G_2}(i, j) \le \mathrm{Stab}_{G_2}(i)$.

**Main declarations**

- **Pair stabilizer & derivations (`namespace DivisionOctonionReal`)**: `stabPair`, `sp1ToStabPair`, `stabPairEquivOfTriple`, `sp1ToStabPairOfTriple`, `exists_sp1_mulEquiv_stabPair`, `imQuat`, `pairStabDer`, `imQuatToDer`, `imQuatToDer_lie`, `imQuatToDer_ad_equivariant`, `pairStabDerEquivOfTriple`, `imQuatToDerOfTriple`.
- **Unit stabilizer $\mathrm{SU}(3)$ & $\mathrm{SU}(2)$ (`namespace DivisionOctonionReal`)**: `stabUnit`, `stdPerp`, `octOfC1C3`, `stdPerpEquivC3`, `su3ToStabStdI`, `exists_su3_mulEquiv_stabUnit`, `su2BlockDiag`, `sp1ToSu2`, `mem_stabPair_iff_mem_range_su2BlockDiag`, `su3ToStabStdI_su2BlockDiag_sp1ToSu2`.

**Sources**: [Harvey 1990](https://openalex.org/W649989581), *Spinors and Calibrations*; [Adams 1996](https://openalex.org/W1530215243), *Lectures on Exceptional Lie Groups*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### Conway--Smith Doubling, 16-ons, $2^n$-ons, and Niners

`PaperLib.Algebra.Octonion.ConwaySmith` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/ConwaySmith.lean) · 137 public theorems · 11 definitions · 1,488 lines

Conway--Smith modified Cayley--Dickson doubling `PaperLib.ConwaySmith`, its sixteen-dimensional real realization `PaperLib.SixteenOnReal := ConwaySmith DivisionOctonionReal` (the **16-ons**), the $2^n$-on tower `PaperLib.TwoPowOnReal`, the inductive mixin `PaperLib.ConwaySmith.IsTwoPowOnAlgebra` capturing Smith's ten algebraic laws for all $n \ge 0$, and the `9`-dimensional **niner** subspace `PaperLib.SixteenOnReal.ninerSubmodule` with separation witnesses for failure of general right distributivity and right alternativity.

**Main definitions**

- `PaperLib.ConwaySmith`: Conway--Smith double with additive, module, `L²` normed/inner-product, `Star`, `StarModule`, `Inv`, and twisted `Mul` structures.
- `PaperLib.ConwaySmith.IsTwoPowOnAlgebra`: inductive `Prop` mixin preserved under doubling.
- `PaperLib.SixteenOnReal`, `PaperLib.SixteenOnReal.linearIsometryEquivTuple`, `PaperLib.SixteenOnReal.IsNiner`, `PaperLib.SixteenOnReal.ninerSubmodule`: the 16-ons, their `EuclideanSpace ℝ (Fin 16)` model, and their `9`-dimensional niner subspace.
- `PaperLib.TwoPowOnReal`: the $2^n$-dimensional real $2^n$-on tower (`0 ↦ ℝ`, `n + 1 ↦ ConwaySmith (TwoPowOnReal n)`).

**Main results**

- `PaperLib.CayleyDickson.*`: division-octonion inversion, adjunction, and Moufang helpers.
- `PaperLib.ConwaySmith.IsTwoPowOnAlgebra.smith_ten_properties`, `PaperLib.ConwaySmith.instIsTwoPowOnAlgebra`: inductive preservation of Smith's ten laws under Conway--Smith doubling, under standard Lean axioms.
- `PaperLib.SixteenOnReal.finrank_eq_sixteen`, `PaperLib.SixteenOnReal.finrank_ninerSubmodule`, `PaperLib.SixteenOnReal.add_mul_of_isNiner_right`, `PaperLib.SixteenOnReal.add_mul_of_isNiner_left`, `PaperLib.SixteenOnReal.exists_add_mul_ne`, `PaperLib.SixteenOnReal.exists_mul_mul_self_ne`: dimension counts, niner right distributivity, and non-distributivity / non-right-alternativity witnesses.
- `PaperLib.TwoPowOnReal.finrank_eq`, `PaperLib.TwoPowOnReal.smith_ten_properties`: real dimension `2 ^ n` and all ten Conway--Smith laws for every $n \ge 0$.

**Literature-linked results**

- *theorem, close match* — Proves Moufang transport, Conway–Smith double API, inductive preservation under doubling, niner right distributivity, non-right-distributivity/alternativity witnesses, and all ten algebraic laws of W. D. Smith (2004, Theorem 15) on 16-ons and 2^n-ons. (145 declarations; Conway & Smith 2003; Schafer 1954)

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Schafer 1954](https://doi.org/10.2307/2372583), *On the algebras formed by the Cayley–Dickson process*


### The Exceptional Isomorphism $\mathfrak{g}_2 \simeq \mathrm{Der}(\mathbb{O})$ and Inner Derivations

`PaperLib.Algebra.Octonion.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/Derivation.lean) · 38 public theorems · 2 definitions · 602 lines

This file complements `TauCeti.Algebra.Octonion.G2` for the Serre presentation isomorphism of the derivation Lie algebra of the split octonions over a field of characteristic zero, develops the derivation calculus on commutators, associators, the commutator cross product, the associative three-form, and the triality trilinear form over commutative rings, and constructs Schafer's inner derivations of the split octonions over arbitrary commutative rings.

**Main declarations**

- `TauCeti.Octonion.isSerreSystem_lieBasis_heq`, `TauCeti.Octonion.g₂ToDerivationLieAlgebra_bijective`, `TauCeti.Octonion.g₂EquivDerivationLieAlgebra_def`: over any field `K` of characteristic zero, the Serre homomorphism `g₂ToDerivationLieAlgebra : LieAlgebra.g₂ (R := K) →ₗ⁅K⁆ Der 𝕆` is bijective and its isomorphism `g₂EquivDerivationLieAlgebra` (re-exported from `TauCeti.Algebra.Octonion.G2` together with `g₂ToDerivationLieAlgebra_injective`, `coe_g₂EquivDerivationLieAlgebra`, `instFiniteDimensionalG₂`, `finrank_g₂`, and `instIsKillingG₂`) agrees with `LieEquiv.ofBijective`.
- `TauCeti.Octonion.rank_g₂`, `TauCeti.Octonion.instNontrivialG₂`, `TauCeti.Octonion.isSimple_g₂`: over a field `K` of characteristic zero, `LieAlgebra.g₂` is a nontrivial simple Lie algebra of module rank `14`, sharpening `fourteen_le_rank_g₂` to equality.
- `TauCeti.Octonion.derivation_apply_commutator`, `TauCeti.Octonion.derivation_apply_associator`, `TauCeti.Octonion.derivation_apply_cross`, `TauCeti.Octonion.associativeForm_derivation_sum_eq_zero`, `TauCeti.Octonion.trialityTrilinearForm_derivation_sum_eq_zero`: over any commutative ring `R`, every derivation of `Octonion R` acts as a derivation on the commutator and associator (and on `cross` when `2` is invertible) and leaves `associativeForm R` and `trialityTrilinearForm R` infinitesimally invariant.
- `TauCeti.Octonion.innerDerivationEnd`, `TauCeti.Octonion.innerDerivationEnd_apply`, `TauCeti.Octonion.innerDerivationEnd_mem_derivationLieAlgebra`, `TauCeti.Octonion.innerDerivation`, `TauCeti.Octonion.lie_derivation_innerDerivation`: Schafer's inner derivations $D_{x, y} = [L_x, L_y] + [L_x, R_y] + [R_x, R_y]$ over an arbitrary commutative ring `R`, their commutator-associator action formula $D_{x, y}(z) = [[x, y], z] - 3 [x, y, z]$, their `R`-bilinearity and alternating laws, and their equivariance under `Der 𝕆`.

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Adams 1996](https://openalex.org/W1530215243), *Lectures on Exceptional Lie Groups*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*


### Standard Fano Basis and Tensor-Product Left Octonionic Modules

`PaperLib.Algebra.Octonion.FanoBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/FanoBasis.lean) · 20 public theorems · 2 definitions · 271 lines

Coordinate isomorphism `OctonionModule.tupleLinearEquiv` and standard `R`-basis `OctonionModule.fanoBasis` (`e₀, e₁, …, e₇`) of `TauCeti.CayleyDickson ℍ[R]` over an arbitrary commutative ring `R`, norm/trace/real-part orthogonality, conjugation and anticommutativity of imaginary Fano units, the seven oriented cyclic Fano multiplication triples, scalar-tower compatibility on `NonAssocModule.ConjModule`, and canonical left `CayleyDickson ℍ[S]`-module structures on tensor products `M ⊗[R] N` under standard Lean axioms.

**Main declarations**

- `OctonionModule.tupleLinearEquiv`, `OctonionModule.fanoBasis`: canonical `R`-linear coordinate equivalence `(Fin 8 → R) ≃ₗ[R] CayleyDickson ℍ[R]` and the standard Fano `R`-basis `e₀ = 1, e₁, …, e₇`.
- `OctonionModule.re_mul_star_eq`, `OctonionModule.normSq_fanoBasis`, `OctonionModule.trace_fanoBasis_of_ne_zero`, `OctonionModule.re_fanoBasis_mul_star_of_ne`, `OctonionModule.star_fanoBasis_of_ne_zero`, `OctonionModule.fanoBasis_mul_self_of_ne_zero`, `OctonionModule.fanoBasis_mul_anticomm`: norm, trace, real-part orthogonality, conjugation, and Clifford-type square and anticommutation identities for Fano basis elements.
- `OctonionModule.fanoBasis_triple_123`, `OctonionModule.fanoBasis_triple_145`, `OctonionModule.fanoBasis_triple_176`, `OctonionModule.fanoBasis_triple_246`, `OctonionModule.fanoBasis_triple_257`, `OctonionModule.fanoBasis_triple_347`, `OctonionModule.fanoBasis_triple_365`: cyclic multiplication rules along the seven oriented lines of the Fano plane.
- `OctonionModule.instIsScalarTowerConjModule`, `OctonionModule.instSMulTensorProduct`, `OctonionModule.tensor_smul_tmul`, `OctonionModule.instIsNonAssocModuleTensorProduct`, `OctonionModule.instSMulCommClassTensorProduct`, `OctonionModule.instIsScalarTowerTensorProduct`, `OctonionModule.instIsLeftAltModuleTensorProduct`: scalar-tower compatibility on `NonAssocModule.ConjModule` and canonical left `CayleyDickson ℍ[S]`-module instances on `M ⊗[R] N`.

**Sources**: [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Huo, Li & Ren 2021](https://doi.org/10.1007/s00006-020-01113-4), *Classification of left octonionic modules*


### Left Octonionic Modules, Fano Clifford Action, and Direct-Sum Splitting

`PaperLib.Algebra.Octonion.LeftModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/LeftModule.lean) · 30 public theorems · 15 definitions · 779 lines

Clifford algebra action generated by the seven imaginary Fano units on any left alternative module over `TauCeti.CayleyDickson ℍ[R]`, the central pseudoscalar operator `OctonionModule.pseudoscalarOp` ($\omega = L_1 L_2 L_3 L_4 L_5 L_6 L_7$), explicit spectral projections `OctonionModule.assocProj`, `OctonionModule.assocPartProj`, and `OctonionModule.conjAssocPartProj`, and the Huo--Li--Ren internal direct-sum decomposition $$M = \mathbb{O}_c(R)\mathscr{A}(M) \oplus \mathbb{O}_c(R)\mathscr{A}^-(M)$$ when `Invertible (2 : R)`, proved under standard Lean axioms.

**Main declarations**

- `OctonionModule.cliffordOp`, `OctonionModule.fanoInvol`, `OctonionModule.pseudoscalarOp`: left Fano multiplication operators $L_i \in \mathrm{End}_R(M)$, triple Fano involutions $S_{a b c} = -L_a L_b L_c$, and the central pseudoscalar $\omega = L_1 L_2 L_3 L_4 L_5 L_6 L_7$, with Clifford relations `OctonionModule.cliffordOp_sq` and `OctonionModule.cliffordOp_anticomm`, centrality `OctonionModule.pseudoscalarOp_comm_smul`, involution `OctonionModule.pseudoscalarOp_sq`, and opposite eigenvalues `-1` and `+1` on `NonAssocModule.assocSpan` and `NonAssocModule.conjAssocSpan`.
- `OctonionModule.assocProj`, `OctonionModule.assocPartProj`, `OctonionModule.conjAssocPartProj`: explicit $R$-linear projections onto `NonAssocModule.assocSubmodule`, `NonAssocModule.assocSpan`, and `NonAssocModule.conjAssocSpan` when `Invertible (2 : R)`.
- `OctonionModule.isCompl_assocSpan_conjAssocSpan`, `OctonionModule.mem_assocSpan_iff_pseudoscalarOp`, `OctonionModule.mem_conjAssocSpan_iff_pseudoscalarOp`: Huo--Li--Ren direct-sum decomposition `IsCompl (assocSpan R (CayleyDickson ℍ[R]) M) (conjAssocSpan R (CayleyDickson ℍ[R]) M)` and characterization of both summands as the `∓1`-eigenspaces of `OctonionModule.pseudoscalarOp`.

**Sources**: [Huo, Li & Ren 2021](https://doi.org/10.1007/s00006-020-01113-4), *Classification of left octonionic modules*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Schafer 1952](https://doi.org/10.1090/s0002-9947-1952-0045101-x), *Representations of alternative algebras*


### Tensor-Product Classification and Schur Vanishing for Left Octonionic Modules

`PaperLib.Algebra.Octonion.ModuleClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/ModuleClassification.lean) · 23 public theorems · 5 definitions · 529 lines

Huo--Li--Ren tensor-product classification of left alternative modules over `TauCeti.CayleyDickson ℍ[R]` when `Invertible (2 : R)`: $$M \cong \bigl(\mathbb{O}_c(R) \otimes_R \mathscr{A}(M)\bigr) \oplus \bigl(\overline{\mathbb{O}_c(R)} \otimes_R \mathscr{A}^-(M)\bigr),$$ exact computation of the associative and conjugate-associative nuclei of the regular module `CayleyDickson ℍ[R]`, Schur vanishing of intertwiners between associative and conjugate-associative octonionic modules, and split real non-vacuity and characteristic-`2` sharpness witnesses. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `OctonionModule.assocTensorMap`, `OctonionModule.conjAssocTensorMap`: `CayleyDickson ℍ[R]`-equivariant `R`-linear action maps from `CayleyDickson ℍ[R] ⊗[R] assocSubmodule R (CayleyDickson ℍ[R]) M` and `ConjModule R (CayleyDickson ℍ[R]) (CayleyDickson ℍ[R]) ⊗[R] conjAssocSubmodule` to `M`.
- `OctonionModule.assocTensorEquiv`, `OctonionModule.conjAssocTensorEquiv`, `OctonionModule.leftModuleTensorEquiv`: bundled `R`-linear equivalences intertwining the left `CayleyDickson ℍ[R]`-action onto `assocSpan`, `conjAssocSpan`, and `M`.

**Main results**

- `OctonionModule.assocTensorMap_smul`, `OctonionModule.range_assocTensorMap`, `OctonionModule.conjAssocTensorMap_smul`, `OctonionModule.range_conjAssocTensorMap`, `OctonionModule.assocTensorMap_injective`, `OctonionModule.conjAssocTensorMap_injective`: equivariance, exact ranges, and injectivity of the associative and conjugate-associative tensor action maps.
- `OctonionModule.leftModuleTensorEquiv_smul`, `OctonionModule.leftModuleTensorEquiv_symm_smul`: left `CayleyDickson ℍ[R]`-equivariance of the Huo--Li--Ren decomposition isomorphism and its inverse.
- `OctonionModule.assocSubmodule_self`, `OctonionModule.conjAssocSubmodule_self`: exact nuclei `assocSubmodule R (CayleyDickson ℍ[R]) (CayleyDickson ℍ[R]) = Submodule.span R {1}` and `conjAssocSubmodule R (CayleyDickson ℍ[R]) (CayleyDickson ℍ[R]) = ⊥`.
- `OctonionModule.eq_zero_of_map_smul_of_assoc_of_conjAssoc`, `OctonionModule.eq_zero_of_map_mul_eq_star_mul`, `OctonionModule.eq_zero_of_map_mul_eq_mul_left`: Schur vanishing of intertwiners between associative and conjugate-associative octonionic modules.
- `OctonionModule.exists_nontrivial_split_leftModule_real`, `OctonionModule.exists_nonzero_star_intertwiner_zmod2`: split real non-vacuity witness and characteristic-`2` sharpness witness.

**Sources**: Schafer 1995, *An Introduction to Nonassociative Algebras*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### Infinitesimal Triality, Polarized Moufang Triples, and Global Autotopies

`PaperLib.Algebra.Octonion.Triality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Octonion/Triality.lean) · 104 public theorems · 16 definitions · 987 lines

The three Moufang identities of Zorn's split octonion algebra `TauCeti.Octonion R` bind left multiplications, right multiplications, and bi-multiplications into compatible triples acting simultaneously on the three factors of the octonion product `x * y`. At the Lie algebra level over an arbitrary commutative ring `R`, this produces the infinitesimal triality Lie algebra `trialityLieAlgebra R` ($\mathfrak{tri}(\mathbb{O}(R))$) of norm-skew endomorphism triples `(D₁, D₂, D₃)` satisfying `D₃ (x * y) = D₁ x * y + x * D₂ y`, containing `derivationLieAlgebra R (Octonion R)` diagonally and the three polarized Moufang families `(Lₐ, Rₐ, Lₐ + Rₐ)`, `(Lₐ + Rₐ, -Lₐ, Lₐ)`, and `(-Rₐ, Lₐ + Rₐ, Rₐ)` for `a ∈ imaginary R`. At the group level, multiplicative autotopies `(g₁, g₂, g₃) ∈ GL_R(𝕆(R))³` obeying `g₃ (x * y) = g₁ x * g₂ y` form a subgroup `autotopySubgroup R`, populated for every unit-norm octonion `norm u = 1` by the three global Moufang loop triples `(Lᵤ, Rᵤ, Bᵤ)`, `(Bᵤ, L_{ū}, Lᵤ)`, and `(R_{ū}, Bᵤ, Rᵤ)`.

**Main declarations**

- `TauCeti.Octonion.mem_skewAdjointLieSubalgebra_polarBilin_iff`: characterization of membership in $\mathfrak{so}(N)$ (`skewAdjointLieSubalgebra (QuadraticMap.polarBilin (normQuadraticForm R))`) by `polar N (D x) y + polar N x (D y) = 0`.
- `TauCeti.Octonion.IsTrialityTriple`, `TauCeti.Octonion.trialityLieAlgebra`: predicate and bundled `R`-Lie subalgebra $\mathfrak{tri}(\mathbb{O}(R)) \subseteq \mathrm{End}_R(\mathbb{O}(R))^3$ of infinitesimal triality triples `(D₁, D₂, D₃)`.
- `TauCeti.Octonion.isTrialityTriple_diag_iff`, `TauCeti.Octonion.derivationToTrialityLieAlgebra`, `TauCeti.Octonion.derivationToTrialityLieAlgebra_injective`: diagonal triples `(D, D, D)` lie in $\mathfrak{tri}(\mathbb{O}(R))$ iff `D ∈ Der 𝕆`, inducing an injective Lie algebra homomorphism `Der 𝕆 →ₗ⁅R⁆ trialityLieAlgebra R` whose range is `{t | t.fst 1 = 0 ∧ t.snd 1 = 0}`.
- `TauCeti.Octonion.IsTrialityTriple.apply_one`, `TauCeti.Octonion.IsTrialityTriple.fst_apply`, `TauCeti.Octonion.IsTrialityTriple.snd_apply`, `TauCeti.Octonion.conjEnd`, `TauCeti.Octonion.IsTrialityTriple.conjSwap`, `TauCeti.Octonion.trialityConjSwapEquiv`: unit evaluation laws, pairwise determination of any component from the other two, and the involutive conjugation-transposition Lie automorphism `(D₁, D₂, D₃) ↦ (conjEnd D₂, conjEnd D₁, conjEnd D₃)`.
- `TauCeti.Octonion.mulLeft_mem_skewAdjointLieSubalgebra`, `TauCeti.Octonion.mulRight_mem_skewAdjointLieSubalgebra`, `TauCeti.Octonion.moufangTrialityMid`, `TauCeti.Octonion.moufangTrialityLeft`, `TauCeti.Octonion.moufangTrialityRight`: polarized Moufang identities and the three imaginary- parameter families in `trialityLieAlgebra R`, with `[Nontrivial R]` non-diagonal witness `exists_mem_trialityLieAlgebra_not_diagonal`.
- `TauCeti.Octonion.IsAutotopy`, `TauCeti.Octonion.autotopySubgroup`, `TauCeti.Octonion.mulLeftLinearEquiv`, `TauCeti.Octonion.mulRightLinearEquiv`, `TauCeti.Octonion.bimulLinearEquiv`, `TauCeti.Octonion.moufangAutotopyMid`, `TauCeti.Octonion.moufangAutotopyLeft`, `TauCeti.Octonion.moufangAutotopyRight`: global multiplicative autotopy subgroup of `GL_R(𝕆(R))³`, unit-norm multiplication automorphisms, and global Moufang triality triples with `[Nontrivial R]` non-diagonal witness.

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Adams 1996](https://openalex.org/W1530215243), *Lectures on Exceptional Lie Groups*; [Harvey 1990](https://openalex.org/W649989581), *Spinors and Calibrations*


