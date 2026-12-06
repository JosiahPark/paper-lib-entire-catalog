# Abelian Moduli Singular Locus

Area `PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus` of DeepMind's PaperLib: 12 modules, 301 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianTangent` | 54 | Functorial Differential and Endomorphism Representation on Abelian Varieties |
| `DeformationQuotient` | 67 | Local Moduli Deformation Quotients of Polarized Abelian Varieties |
| `ReidTaiAge/Basic` | 27 | Basic Theory and Strata Formulas for Reid–Tai Ages |
| `ReidTaiAge/Canonical` | 5 | Tai's Genus-Five Canonicity Theorem and Low-Genus Classification |
| `ReidTaiAge/Cyclotomic` | 2 | Cyclotomic CM Half-Blocks, Crystallographic Phases, and Tai's Single-Block Bound |
| `ReidTaiAge/MixedTensor` | 30 | Mixed Tensor Ages, Integral Phase Families, and Toroidal Base Canonicity |
| `ReidTaiAge/Terminal` | 16 | Strict Terminal Threshold, Genus-Five Equality, and Galois-Scaling Invariance |
| `SymmetricSquare/Basic` | 10 | Symmetric-Square Kernel, Genus-One Generation, and Eigenvector Hyperplane Reduction |
| `SymmetricSquare/MixedAction` | 24 | Effective Mixed Action on `Sym² W × (W ⊗ Λ)` and Involution Eigenspaces on `Sym² Λ` |
| `SymmetricSquare/RauchPopp` | 6 | Genus-Two Igusa–Gottschling Criterion and Higher-Genus Rauch–Popp Vanishing |
| `SymmetricSquare/Witnesses` | 27 | Rational Linear and Group Witnesses for Symmetric-Square Pseudoreflections |
| `VertexRegularity` | 33 | Vertex regularity of linear invariant quotient schemes |

### Functorial Differential and Endomorphism Representation on Abelian Varieties

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.AbelianTangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/AbelianTangent.lean) · 54 public theorems · 11 definitions · 884 lines

For abelian varieties over an arbitrary field `K`, this module constructs the `K`-linear cotangent differential `cotangentMap` and dual `K`-linear tangent differential `tangentMap` at the identity point, proves functoriality, vanishing on the zero homomorphism, and the binary product tangent space decomposition, establishes additivity with respect to the pointwise group law on homomorphisms, and packages the resulting endomorphism ring homomorphism `End A →+* Module.End K A.TangentSpace` and automorphism representation `Representation K (Aut A) A.TangentSpace`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.AbelianVariety.Hom.zeroSection_comp_toSchemeHom` and `TauCeti.AlgebraicGeometry.AbelianVariety.Hom.toSchemeHom_zeroPoint`: homomorphisms of abelian varieties preserve the zero section and identity point.
- `TauCeti.AlgebraicGeometry.AbelianVariety.cotangentMap` and `TauCeti.AlgebraicGeometry.AbelianVariety.tangentMap`: the `K`-linear cotangent and tangent differentials at the identity point.
- `TauCeti.AlgebraicGeometry.AbelianVariety.prod.inl`, `TauCeti.AlgebraicGeometry.AbelianVariety.prod.inr`, `TauCeti.AlgebraicGeometry.AbelianVariety.finrank_tangentSpace_prod`, and `TauCeti.AlgebraicGeometry.AbelianVariety.prodTangentLinearEquiv`: factor inclusions, product tangent-space dimension, and the canonical `K`-linear isomorphism `(prod A B).TangentSpace ≃ₗ[K] A.TangentSpace × B.TangentSpace`.
- `TauCeti.AlgebraicGeometry.AbelianVariety.mulHom`, `TauCeti.AlgebraicGeometry.AbelianVariety.tangentMap_mulHom`, and `TauCeti.AlgebraicGeometry.AbelianVariety.tangentMap_mul`: the group multiplication homomorphism and additivity of `tangentMap` on `A ⟶ B`.
- `TauCeti.AlgebraicGeometry.AbelianVariety.End.tangentRingHom`, `TauCeti.AlgebraicGeometry.AbelianVariety.tangentMap_mulBy`, and `TauCeti.AlgebraicGeometry.AbelianVariety.tangentMap_mulBy_neg_one`: the unital ring homomorphism `End A →+* Module.End K A.TangentSpace` and action of `[n]`.
- `TauCeti.AlgebraicGeometry.AbelianVariety.autTangentRepresentation`, `TauCeti.AlgebraicGeometry.AbelianVariety.negOneAut`, and `TauCeti.AlgebraicGeometry.AbelianVariety.negOneAut_mem_ker_symmetricAlgebraHomogeneous_two`: the automorphism representation on `A.TangentSpace` and central inversion in the kernel of the degree-two symmetric power.
- `TauCeti.AlgebraicGeometry.AbelianVariety.mulBy_neg_one_ne_id`, `TauCeti.AlgebraicGeometry.AbelianVariety.negOneAut_ne_one`, `TauCeti.AlgebraicGeometry.AbelianVariety.finrank_tangentSpace_toAbelianVariety`, and `TauCeti.AlgebraicGeometry.AbelianVariety.negOneAut_toAbelianVariety_ne_one`: nontriviality of central inversion in positive dimension away from characteristic `2`, instantiated on elliptic curves.

**Sources**: [Milne 1986](https://doi.org/10.1007/978-1-4613-8655-1_5), *Abelian Varieties*; [Lang 1983](https://doi.org/10.1007/978-1-4419-8534-7), *Abelian Varieties*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### Local Moduli Deformation Quotients of Polarized Abelian Varieties

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.DeformationQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/DeformationQuotient.lean) · 67 public theorems · 14 definitions · 1,024 lines

Given an abelian variety `A` over a field `K` equipped with a group action `σ : G →* Aut A`, the polarized first-order deformation space is modeled on the degree-two symmetric power `Sym²_K T₀(A)` (`TauCeti.SymmetricAlgebra.homogeneousSubmodule K A.TangentSpace 2`), carrying the induced representation `polarizedDeformationRepresentation A σ`. Passing to the contragredient invariant subalgebra yields the affine local polarized deformation quotient scheme `deformationQuotientScheme A σ` and its `K`-rational moduli origin vertex `deformationQuotientVertex A σ`.

**Main declarations**

- In `TauCeti.AlgebraicGeometry.AbelianVariety`:
- `tangentRepresentation`, `polarizedDeformationRepresentation`, and `finrank_polarizedDeformationSpace`: the tangent representation `G → GL_K(T₀(A))` and induced polarized first-order deformation representation on `Sym²_K T₀(A)` of dimension `(Module.finrank K A.TangentSpace + 1).choose 2`.
- `deformationQuotientScheme` and `deformationQuotientVertex`: the local polarized deformation quotient scheme `M_{A, σ}` and moduli origin vertex `x_{A, σ}`.
- `regularLocus_deformationQuotientScheme_eq_univ_of_finrank_eq_one`, `deformationQuotientVertex_mem_regularLocus_of_finrank_eq_one`, `regularLocus_deformationQuotientScheme_toAbelianVariety_eq_univ`, `deformationQuotientVertex_mem_regularLocus_iff_of_finrank_eq_two`, and `deformationQuotientVertex_mem_regularLocus_iff_closure_sup_of_finrank_eq_two`: genus-one (Igusa) global regularity and genus-two (Igusa–Gottschling) reflection-plus-inversion generation criteria.
- `prod.autHom`, `intUnitsAutHom`, `prodFactorInversionHom`, `polarizedDeformationRepresentation_prodFactorInversionHom_ne_one`, and `regularLocus_deformationQuotientScheme_prodFactorInversionHom`: product automorphisms and Humbert regularity of the `(ℤ/2ℤ) × (ℤ/2ℤ)` factor-inversion action on a product of two `1`-dimensional abelian varieties (and elliptic Weierstrass curves).
- `pseudoreflectionSubgroup_polarizedDeformationRepresentation_eq_bot`, `mem_ker_polarizedDeformationRepresentation_of_eq_negOneAut`, `deformationQuotientVertex_mem_regularLocus_iff_of_three_le_finrank`, `deformationQuotientVertex_notMem_regularLocus_iff_of_three_le_finrank`, `deformationQuotientVertex_mem_regularLocus_iff_of_three_le_finrank_of_injOn`, and `deformationQuotientVertex_notMem_regularLocus_iff_of_three_le_finrank_of_injOn`: the Rauch–Popp singular locus theorem in genus at least `3`.
- `lemniscateCurveRat`, `lemniscateAbelianVariety`, `lemniscateProdTwo`, `lemniscateProdThree`, `lemniscateSigmaTwo`, `lemniscateSigmaThree`, `lemniscateProdTwo_regular_and_sym2Age`, `lemniscateProdThree_singular_and_sym2Age`, `exists_genus_two_nontrivial_action_mem_regularLocus`, and `exists_genus_three_action_notMem_regularLocus`: rational lemniscate elliptic-product witnesses in genera `2` and `3`.
- In `Representation`:
- `ratPlane_sym2_klein_dihedral_regular_and_cyclicFour_singular` and `ratSpaceReflRepresentation_sym2_vertex_notMem_regularLocus`: scheme-level vertex regularity and singularity corollaries for the rational `Sym²` Klein-four, dihedral `D₄`, cyclic `C₄`, and genus-three hyperplane-reflection witnesses.

**Sources**: [Norman & Oort 1980](https://doi.org/10.2307/1971152), *Moduli of Abelian Varieties*; [Tai 1982](https://doi.org/10.1007/bf01389411), *On the Kodaira dimension of the moduli space of abelian varieties*; [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Igusa 1962](https://doi.org/10.2307/2372812), *On Siegel Modular Forms of Genus Two*; [Rauch 1962](https://doi.org/10.1090/s0002-9904-1962-10818-0), *The singularities of the modulus space*; [Hulek & Sankaran 2018](https://doi.org/10.2969/aspm/03510089), *The Geometry of Siegel Modular Varieties*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Birkenhake & Lange 2004](https://doi.org/10.1007/978-3-662-06307-1), *Complex Abelian Varieties*


### Basic Theory and Strata Formulas for Reid–Tai Ages

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.ReidTaiAge.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/ReidTaiAge/Basic.lean) · 27 public theorems · 4 definitions · 466 lines

This module defines the linear Reid–Tai age $\mathrm{age}(\theta)$ and the symmetric-square deformation age $\mathrm{age}_{\mathrm{Sym}^2}(\theta)$ of a rational phase family $\theta : I \to \mathbb{Q}$, proves the ordered-plus-diagonal doubling identity, invariance and monotonicity properties, central-inversion shift invariance, and the zero-age characterization, and establishes closed-form moduli strata formulas and sharp genus thresholds for half-integral, Gaussian ($j = 1728$), and Eisenstein ($j = 0$) elliptic-factor phases.

**Main declarations**

- `Sym.instFintypeTwo`: scoped computable `Fintype` instance on `Sym α 2` transported from `Sym2 α` without requiring `DecidableEq α`.
- `TauCeti.AlgebraicGeometry.AbelianVariety.reidTaiAge`, `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age`, `TauCeti.AlgebraicGeometry.AbelianVariety.two_mul_sym2Age`: linear Reid–Tai age, symmetric-square deformation age, and the ordered-plus-diagonal doubling identity.
- `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_nonneg`, `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_comp_equiv`, `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_le_of_injective`, `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_add_half`, `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_eq_zero_iff`: nonnegativity, bijection invariance, injective monotonicity, central-inversion shift invariance, and zero-age characterization.
- `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_of_fract_mem_zero_half`, `TauCeti.AlgebraicGeometry.AbelianVariety.one_le_sym2Age_of_fract_mem_zero_half`, `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_fin_cases_const`, `TauCeti.AlgebraicGeometry.AbelianVariety.gaussianPhase`, `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_gaussianPhase`, `TauCeti.AlgebraicGeometry.AbelianVariety.one_le_sym2Age_gaussianPhase_iff`, `TauCeti.AlgebraicGeometry.AbelianVariety.eisensteinPhase`, `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_eisensteinPhase`, `TauCeti.AlgebraicGeometry.AbelianVariety.one_le_sym2Age_eisensteinPhase_iff`: closed-form moduli strata formulas and sharp genus thresholds for half-integral, single-nonzero-phase, Gaussian, and Eisenstein phases.

**Sources**: [Tai 1982](https://doi.org/10.1007/bf01389411), *On the Kodaira dimension of the moduli space of abelian varieties*; [Reid 2018](https://doi.org/10.2969/aspm/00110131), *Minimal Models of Canonical 3-Folds*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Hulek & Sankaran 2018](https://doi.org/10.2969/aspm/03510089), *The Geometry of Siegel Modular Varieties*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*


### Tai's Genus-Five Canonicity Theorem and Low-Genus Classification

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.ReidTaiAge.Canonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/ReidTaiAge/Canonical.lean) · 5 public theorems · 3 definitions · 520 lines

This module establishes the exhaustive classification of subcanonical crystallographic rational phase families across genera $1 \le \lvert I \rvert \le 4$ and deduces Tai's theorem that every non-trivial crystallographic phase family in genus $\lvert I \rvert \ge 5$ has symmetric-square deformation age at least $1$, together with sharp Eisenstein witnesses in genera $4$ and $5$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.AbelianVariety.IsSubcanonicalCrystallographicProfile`, `TauCeti.AlgebraicGeometry.AbelianVariety.isSubcanonicalCrystallographicProfile_iff`: Tai's eight low-genus subcanonical crystallographic profiles in genera $1 \le \lvert I \rvert \le 4$.
- `TauCeti.AlgebraicGeometry.AbelianVariety.sym2Age_lt_one_iff_of_isCrystallographicPhase`: characterization of subcanonical ($\mathrm{age}_{\mathrm{Sym}^2}(\theta) < 1$) non-trivial crystallographic phase families across all genera.
- `TauCeti.AlgebraicGeometry.AbelianVariety.one_le_sym2Age_of_isCrystallographicPhase`: Tai's theorem on canonical singularities in genus $\lvert I \rvert \ge 5$.
- `TauCeti.AlgebraicGeometry.AbelianVariety.exists_isCrystallographicPhase_one_le_sym2Age`, `TauCeti.AlgebraicGeometry.AbelianVariety.exists_isCrystallographicPhase_sym2Age_lt_one`: non-vacuity witness in genus $5$ and sharpness witness in genus $4$.

**Sources**: [Tai 1982](https://doi.org/10.1007/bf01389411), *On the Kodaira dimension of the moduli space of abelian varieties*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Hulek & Sankaran 2018](https://doi.org/10.2969/aspm/03510089), *The Geometry of Siegel Modular Varieties*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*


### Cyclotomic CM Half-Blocks, Crystallographic Phases, and Tai's Single-Block Bound

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.ReidTaiAge.Cyclotomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/ReidTaiAge/Cyclotomic.lean) · 2 public theorems · 2 definitions · 455 lines

This module defines cyclotomic CM half-blocks of order $d \ge 3$ and crystallographic rational phase families arising from integral symplectic monodromy of polarized abelian variety automorphisms, and proves Tai's single-block lower bound $\mathrm{age}_{\mathrm{Sym}^2}(\theta) \ge 1$ for every cyclotomic CM half-block of order $d \ge 5$ with $d \ne 6$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.AbelianVariety.IsCyclotomicHalfBlock`, `TauCeti.AlgebraicGeometry.AbelianVariety.isCyclotomicHalfBlock_iff`: cyclotomic CM half-blocks of order $d \ge 3$ and their defining equivalence.
- `TauCeti.AlgebraicGeometry.AbelianVariety.IsCrystallographicPhase`: inductive characterization of crystallographic rational phase families generated by empty families, half-integral singletons, cyclotomic CM half-blocks, disjoint unions, and reindexing bijections.
- `TauCeti.AlgebraicGeometry.AbelianVariety.one_le_sym2Age_of_isCyclotomicHalfBlock`: Tai's single-block lower bound $\mathrm{age}_{\mathrm{Sym}^2}(\theta) \ge 1$ for higher cyclotomic orders $d \ge 5$, $d \ne 6$.

**Sources**: [Tai 1982](https://doi.org/10.1007/bf01389411), *On the Kodaira dimension of the moduli space of abelian varieties*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Hulek & Sankaran 2018](https://doi.org/10.2969/aspm/03510089), *The Geometry of Siegel Modular Varieties*


### Mixed Tensor Ages, Integral Phase Families, and Toroidal Base Canonicity

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.ReidTaiAge.MixedTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/ReidTaiAge/MixedTensor.lean) · 30 public theorems · 5 definitions · 912 lines

Defines the mixed tensor age $\lambda_{W \otimes \Lambda}(\theta, \varphi)$ and total toroidal base age $\lambda_V(\theta, \varphi) = \lambda_{\mathrm{Sym}^2 W}(\theta) + \lambda_{W \otimes \Lambda}(\theta, \varphi)$ for $V = \mathrm{Sym}^2 W \oplus (W \otimes \Lambda)$, full cyclotomic blocks, and integral phase families `IsIntegralPhase` ($\mathrm{GL}_r(\mathbb{Z})$ eigenvalues). Proves Galois scaling invariance, uniform spacing bounds for higher full cyclotomic blocks, a linear lower bound across all integral phase families, and the (under standard Lean axioms) classification of subcanonical toroidal base ages in genus $g \ge 5$.

**Main declarations**

- `tensorAge`, `toroidalBaseAge`: mixed tensor age and total toroidal base age with complete API (`_def`, `_nonneg`, `_zero`, `_isEmpty_left`/`_right`, `_comp_equiv`, `_le_of_injective_right`, `_congr_fract`, `_add_half`, `toroidalBaseAge_eq_zero_iff`).
- `IsFullCyclotomicBlock`, `isFullCyclotomicBlock_iff`, `IsIntegralPhase`, `IsFullCyclotomicBlock.mul_coprime`, `IsIntegralPhase.mul_coprime`: full cyclotomic blocks, integral phase families, and Galois scaling invariance.
- `one_le_sum_fract_add_of_isFullCyclotomicBlock`, `sum_fract_add_ge_of_isIntegralPhase`: cyclotomic spacing and linear integral-phase bounds.
- `toroidalBaseAge_lt_one_imp`, `toroidalBaseAge_eq_half_of_subcanonical`, `toroidalBaseAge_lt_one_iff`, `one_le_toroidalBaseAge_of_not_order_two`: subcanonical classification and non-order-two canonicity in genus $g \ge 5$.
- `exists_toroidalBaseAge_eq_half_five`, `exists_toroidalBaseAge_eq_half_six`, `exists_toroidalBaseAge_eq_one_non_order_two`, `not_isFullCyclotomicBlock_zero`, `not_isIntegralPhase_const_one_third`: positive, tightness, and negative witnesses.

**Sources**: [Tai 1982](https://doi.org/10.1007/bf01389411), *On the Kodaira dimension of the moduli space of abelian varieties*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Faltings & Chai 1990](https://doi.org/10.1007/978-3-662-02632-8), *Degeneration of Abelian Varieties*; [Hulek & Sankaran 2018](https://doi.org/10.2969/aspm/03510089), *The Geometry of Siegel Modular Varieties*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*


### Strict Terminal Threshold, Genus-Five Equality, and Galois-Scaling Invariance

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.ReidTaiAge.Terminal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/ReidTaiAge/Terminal.lean) · 16 public theorems · 2 definitions · 806 lines

Sharpens Tai's canonicity theorem (`Canonical.lean`) to the strict terminal bound $\mathrm{age}_{\mathrm{Sym}^2}(\theta) > 1$ in genus $\lvert I \rvert \ge 6$, characterizes exact crepant equality $\mathrm{age}_{\mathrm{Sym}^2}(\theta) = 1$ in genus $\lvert I \rvert = 5$, proves coprime Galois-scaling invariance, and verifies the draft order-$8$/$10$ arithmetic erratum.

**Main declarations**

- `one_lt_sym2Age_of_isCyclotomicHalfBlock`, `tai_even_totient_bound_eight_and_ten`: strict single-block bound ($d \ge 5$, $d \ne 6, 12$) and the $m \in \{8, 10\}$ draft check.
- `half_le_fract_add_fract_add_half`, `sym2Age_gt_one_of_twelve_pair`, `one_lt_sym2Age_of_twelve_halfBlock`: half-shift bound and order-$12$ strictness ($\lvert I \rvert \ge 3$).
- `one_lt_sym2Age_of_two_smallCyclotomic`, `one_lt_sym2Age_of_fract_mem_zero_half`, `one_lt_sym2Age_of_isCrystallographicPhase`, `sym2Age_eq_one_iff_of_card_eq_five`: strict genus-$6$ terminal theorem and exact genus-$5$ equality via `eisensteinPhase 4`.
- `IsCyclotomicHalfBlock.mul_coprime`, `IsCrystallographicPhase.mul_coprime`, `sym2Age_mul_ne_zero_of_coprime`, `one_le_sym2Age_mul_of_isCrystallographicPhase`, `one_lt_sym2Age_mul_of_isCrystallographicPhase`: coprime Galois-scaling invariance and bounds.
- `exists_isCrystallographicPhase_sym2Age_eq_one`, `exists_isCrystallographicPhase_one_lt_sym2Age`: concrete Eisenstein witnesses in genera $5$ and $6$.

**Sources**: [Tai 1982](https://doi.org/10.1007/bf01389411), *On the Kodaira dimension of the moduli space of abelian varieties*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Hulek & Sankaran 2018](https://doi.org/10.2969/aspm/03510089), *The Geometry of Siegel Modular Varieties*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*


### Symmetric-Square Kernel, Genus-One Generation, and Eigenvector Hyperplane Reduction

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.SymmetricSquare.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/SymmetricSquare/Basic.lean) · 10 public theorems · 0 definitions · 392 lines

Foundational linear-algebraic infrastructure for the degree-two symmetric power `Sym²_R V`, modeled on the homogeneous submodule `TauCeti.SymmetricAlgebra.homogeneousSubmodule` with induced representation `Representation.symmetricAlgebraHomogeneous ρ 2`:

- **Kernel**: over any integral domain `R` and free `R`-module `V`, an endomorphism `f : V →ₗ[R] V` acts as the identity on `Sym²_R V` if and only if `f = id` or `f = -id`, without characteristic assumptions.
- **Genus one**: when `finrank K V = 1`, `Sym²_K V` is `1`-dimensional, every `f ∉ {±id}` induces a pseudoreflection, and `R(Sym² ρ) ⊔ ker(Sym² ρ) = ⊤`.
- **Eigenvector hyperplane reduction**: over an algebraically closed field `L`, if `Sym²(f) - id` has rank at most `1` for `f : V ≃ₗ[L] V`, then `f` has an eigenspace of codimension at most `1`.
- **Base change**: for any field extension `L / K` and degree `n`, the rank of `Symⁿ(f ⊗_K L) - id` equals the codimension of the fixed subspace of `Symⁿ(f)`.

**Main declarations**

- In `TauCeti.SymmetricAlgebra`:
- `homogeneousSubmoduleMapₛₗ_two_id`, `homogeneousSubmoduleMapₛₗ_two_neg_id`, `homogeneousSubmoduleMapₛₗ_two_eq_id_iff`: action of `±id` and kernel criterion for `Sym²(f)`.
- `finrank_homogeneousSubmodule_two_of_finrank_eq_one`, `finrank_quotient_fixedSubmodule_sym2_eq_one_iff_of_finrank_eq_one`: genus-one dimension and pseudoreflection criterion.
- `exists_ne_zero_finrank_quotient_ker_sub_smul_le_one`: eigenvector hyperplane reduction over algebraically closed fields.
- `finrank_range_homogeneousSubmoduleMapₛₗ_baseChange_sub_id`: base-change invariance of the codimension of the fixed subspace of `Symⁿ(f)`.
- In `Representation`:
- `mem_ker_symmetricAlgebraHomogeneous_two_iff`, `ker_symmetricAlgebraHomogeneous_two_eq`: kernel of `Sym² ρ`.
- `pseudoreflectionSubgroup_sup_ker_sym2_eq_top_of_finrank_eq_one`: genus-one universal pseudoreflection generation.

**Sources**: [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*; [Chevalley 1955](https://doi.org/10.2307/2372597), *Invariants of Finite Groups Generated by Reflections*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Benson 1993](https://doi.org/10.1017/cbo9780511565809), *Polynomial Invariants of Finite Groups*


### Effective Mixed Action on `Sym² W × (W ⊗ Λ)` and Involution Eigenspaces on `Sym² Λ`

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.SymmetricSquare.MixedAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/SymmetricSquare/MixedAction.lean) · 24 public theorems · 2 definitions · 535 lines

Two reusable linear-algebraic pillars extending `SymmetricSquare.Basic` to toroidal boundary strata of moduli spaces of polarized abelian varieties:

- **Effective mixed action (Lemma 1.2 of Armstrong & Shepherd-Barron)**: over any integral domain `R`, a nontrivial free `R`-module `W`, and an arbitrary `R`-module `Λ`, `(f, g)` acts trivially on `Sym²_R W × (W ⊗_R Λ)` iff `(f, g) = (id, id)` or `(-id, -id)`, with zero hypothesis on `char(R)` or freeness of `Λ`. Packaged as `Representation.toroidalBaseRepresentation` with its kernel and dimension formula `finrank_toroidalBaseSpace`.
- **Involution eigenspaces and fixed-basis obstruction on `Sym²_K Λ`**: over a field `K` with `2 ≠ 0`, an involution `g` on a finite-dimensional space `Λ` splits `Λ` into complementary `±1` eigenspaces of dimensions `a, b` (`a + b = finrank K Λ`), induces an involution on `Sym²_K Λ` invariant under `g ↦ -g`, with `dim (Sym² Λ)⁺ = (a + 1).choose 2 + (b + 1).choose 2` and `dim (Sym² Λ)⁻ = a * b`. For a reflection (`a = 1` or `b = 1`), `dim (Sym² Λ)⁻ = r - 1`, so for `r ≥ 4` no linearly independent family in `Sym²_K Λ` contains `(r + 1).choose 2 - 2` fixed vectors; at `r = 3`, `diag(1, -1, -1)` on `Fin 3 → ℚ` fixes `4 = (3 + 1).choose 2 - 2` basis elements.

**Main declarations**

- In `TauCeti.SymmetricAlgebra`:
- `homogeneousSubmoduleMapₛₗ_id`, `homogeneousSubmoduleMapₛₗ_comp`, `homogeneousSubmoduleMapₛₗ_comp_self_eq_id`, `homogeneousSubmoduleMapₛₗ_two_neg`, `finrank_homogeneousSubmodule_two`: functoriality, sign-invariance, and rank of `Sym²`.
- `homogeneousSubmoduleMapₛₗ_two_and_tensor_eq_id_iff`: kernel criterion on `Sym²_R W × (W ⊗_R Λ)`.
- `isCompl_ker_sub_id_ker_add_id_of_involutive`, `finrank_ker_sub_id_add_finrank_ker_add_id_of_involutive`: eigenspace splitting when `2 ≠ 0`.
- `finrank_neg_eigenspace_sym2_of_involutive`, `finrank_pos_eigenspace_sym2_of_involutive`, `finrank_neg_eigenspace_sym2_of_reflection`, `finrank_pos_eigenspace_sym2_of_reflection`: eigenspace dimension formulas for `Sym²(g)` and their reflection specialization.
- `card_fixed_linearIndependent_le_finrank_pos`, `not_card_fixed_basis_ge_choose_sub_two`: fixed-basis obstruction for `4 ≤ finrank K Λ`.
- `ratSpacePosNegNegEquiv`, `exists_reflection_fixed_basis_rank_three`: sharpness witness (`r = 3`).
- `mixedAction_kernel_witness_rat`: positive/negative witness on `W = ℚ`, `Λ = Fin 2 → ℚ`.
- In `Representation`:
- `toroidalBaseRepresentation`, `toroidalBaseRepresentation_def`, `toroidalBaseRepresentation_apply`, `mem_ker_toroidalBaseRepresentation_iff`, `finrank_toroidalBaseSpace`, `toroidalBaseRepresentation_witness_rat`.

**Sources**: [Faltings & Chai 1990](https://doi.org/10.1007/978-3-662-02632-8), *Degeneration of Abelian Varieties*; [Hulek & Sankaran 2018](https://doi.org/10.2969/aspm/03510089), *The Geometry of Siegel Modular Varieties*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*


### Genus-Two Igusa–Gottschling Criterion and Higher-Genus Rauch–Popp Vanishing

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.SymmetricSquare.RauchPopp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/SymmetricSquare/RauchPopp.lean) · 6 public theorems · 1 definitions · 723 lines

This module classifies pseudoreflections of the degree-two symmetric-power representation `Sym² ρ` in dimensions `g = finrank K V ≥ 2`:

- **Genus two (Igusa–Gottschling)**: when `char(K) ≠ 2` and `finrank K V = 2`, `Sym²(f)` is a pseudoreflection if and only if `f` is an involutive reflection (`f² = id` and `f ≠ ±id`), and `R(Sym² ρ)` is generated by the elements acting as involutions distinct from `±id`.
- **Higher genus (Rauch–Popp)**: when `finrank K V ≥ 3` over any field `K` of arbitrary characteristic, no linear automorphism of `V` ever induces a pseudoreflection on `Sym²_K V`, so `R(Sym² ρ) = ⊥` and `R(Sym² ρ) ⊔ ker(Sym² ρ) = ⊤ ↔ ∀ g, ρ g ∈ {±id}`.

**Main declarations**

- In `TauCeti.SymmetricAlgebra`:
- `finrank_quotient_fixedSubmodule_sym2_eq_one_iff_of_finrank_eq_two`, `finrank_quotient_fixedSubmodule_eq_one_and_comp_self_eq_id_iff_of_finrank_eq_two`: genus-two Igusa–Gottschling involution criterion.
- `finrank_quotient_fixedSubmodule_homogeneousSubmoduleMapₛₗ_two_ne_one`: higher-genus Rauch–Popp vanishing theorem (linear-map form).
- In `Representation`:
- `pseudoreflectionSubgroup_symmetricAlgebraHomogeneous_two_eq_of_finrank_eq_two`: genus-two pseudoreflection subgroup closure formula.
- `pseudoreflectionSubgroup_sym2_eq_bot_of_three_le_finrank`, `pseudoreflectionSubgroup_sup_ker_sym2_eq_top_iff_of_three_le_finrank`: higher-genus Rauch–Popp vanishing theorem (representation form).

**Sources**: [Rauch 1962](https://doi.org/10.1090/s0002-9904-1962-10818-0), *The singularities of the modulus space*; [Popp 1969](https://doi.org/10.1016/0022-314x(69)90027-4), *The singularities of the moduli schemes of curves*; [Igusa 1962](https://doi.org/10.2307/2372812), *On Siegel Modular Forms of Genus Two*; [Gottschling 1961](https://doi.org/10.1007/bf01470754), *Über die Fixpunktuntergruppen der Siegelschen Modulgruppe*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Hulek & Sankaran 2018](https://doi.org/10.2969/aspm/03510089), *The Geometry of Siegel Modular Varieties*; [Igusa 1972](https://doi.org/10.1007/978-3-642-65315-5), *Theta Functions*


### Rational Linear and Group Witnesses for Symmetric-Square Pseudoreflections

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.SymmetricSquare.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/SymmetricSquare/Witnesses.lean) · 27 public theorems · 8 definitions · 450 lines

Explicit low-genus and genus-three rational linear automorphisms and finite group representations witnessing the sharpness of the genus-two Igusa–Gottschling criterion and the genus-three Rauch–Popp vanishing theorem:

- **Genus-two planar reflections and quarter-turn**: on `ℚ × ℚ`, the reflections `(-x, y)` (`ratPlaneFirstNegEquiv`) and `(y, x)` (`ratPlaneSwapEquiv`) induce pseudoreflections on `Sym²_ℚ (ℚ × ℚ)`, whereas the quarter-turn `(-y, x)` (`ratPlaneQuarterTurnEquiv`) acts nontrivially without inducing a pseudoreflection.
- **Genus-two group representations**: the Klein four-group (`ratPlaneKleinRepresentation`) and dihedral group `D₄` (`ratPlaneDihedralRepresentation`) satisfy `R(Sym² ρ) ⊔ ker(Sym² ρ) = ⊤`, whereas the cyclic subgroup `C₄` (`ratPlaneCyclicFourRepresentation`) has trivial `Sym²` pseudoreflection subgroup and `R(Sym² ρ) ⊔ ker(Sym² ρ) ≠ ⊤`.
- **Genus-three hyperplane reflection obstruction**: on `Fin 3 → ℚ`, the reflection `(-x, y, z)` (`ratSpaceFirstNegEquiv`, `ratSpaceReflRepresentation`) has codimension-`1` fixed plane yet induces a codimension-`2` fixed subspace in `Sym²_ℚ (Fin 3 → ℚ)`, so `R(Sym² ρ) = ⊥` and `R(Sym² ρ) ⊔ ker(Sym² ρ) ≠ ⊤`.

**Main declarations**

- In `TauCeti.SymmetricAlgebra`:
- `ratPlaneFirstNegEquiv`, `ratPlaneSwapEquiv`, `ratPlaneQuarterTurnEquiv`, `ratSpaceFirstNegEquiv`: explicit rational reflections and quarter-turn linear equivalences.
- `finrank_quotient_fixedSubmodule_ratPlaneReflections_eq_one`, `ratPlaneQuarterTurnEquiv_sym2_nontrivial_and_not_pseudoreflection`, `ratSpaceFirstNegEquiv_reflection_and_sym2_codim_two`: linear-level `Sym²` witnesses.
- In `Representation`:
- `ratPlaneKleinRepresentation`, `ratPlaneDihedralRepresentation`, `ratPlaneCyclicFourRepresentation`, `ratSpaceReflRepresentation`: rational finite group representations.
- `ratPlane_sym2_klein_dihedral_top_and_cyclicFour_ne_top`, `ratSpaceReflRepresentation_sym2_pseudoreflectionSubgroup_eq_bot_and_ne_top`: group-level pseudoreflection generation and obstruction witnesses.

**Sources**: [Igusa 1962](https://doi.org/10.2307/2372812), *On Siegel Modular Forms of Genus Two*; [Gottschling 1961](https://doi.org/10.1007/bf01470754), *Über die Fixpunktuntergruppen der Siegelschen Modulgruppe*; [Rauch 1962](https://doi.org/10.1090/s0002-9904-1962-10818-0), *The singularities of the modulus space*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Benson 1993](https://doi.org/10.1017/cbo9780511565809), *Polynomial Invariants of Finite Groups*


### Vertex regularity of linear invariant quotient schemes

`PaperLib.AlgebraicGeometry.AbelianModuliSingularLocus.VertexRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AbelianModuliSingularLocus/VertexRegularity.lean) · 33 public theorems · 10 definitions · 575 lines

Given a linear representation `ρ : Representation K G V` of a group `G` on a vector space `V` over a field `K` (without assuming `ρ` is faithful), the contragredient representation `ρ.dual` acts on the graded polynomial algebra `Sym_K(V*)`, cutting out the invariant subalgebra `A_ρ = ρ.dual.symmetricAlgebraInvariants`. This module constructs the affine invariant quotient scheme `X_ρ = Spec(A_ρ)`, its origin augmentation `ε_ρ : A_ρ →ₐ[K] K`, maximal vertex ideal `𝔪_ρ = ker(ε_ρ)`, and `K`-rational origin vertex `v_ρ ∈ X_ρ`, and characterizes regularity at `v_ρ` in terms of the pseudoreflection subgroup `ρ.pseudoreflectionSubgroup` and the representation kernel `ρ.ker`.

**Main declarations**

- `Representation.invariantQuotientAugmentation`: the origin augmentation `A_ρ →ₐ[K] K` sending positive-degree invariants to `0`.
- `Representation.invariantQuotientVertexIdeal`: the vertex ideal `𝔪_ρ = ker(ε_ρ)`, proved equal to the contracted irrelevant ideal `S_+ ∩ A_ρ` (`Representation.invariantQuotientVertexIdeal_eq_under_irrelevant`), maximal (`Representation.isMaximal_invariantQuotientVertexIdeal`), and having residue field canonically isomorphic to `K` (`Representation.quotientInvariantQuotientVertexIdealRingEquiv`).
- `Representation.invariantQuotientScheme` and `Representation.invariantQuotientSchemeIsoAffineInvariantQuotient`: the affine quotient scheme `X_ρ = Spec(A_ρ)` and its canonical isomorphism with `TauCeti.AffineInvariantQuotient.quotient`.
- `Representation.invariantQuotientVertex`: the origin vertex `v_ρ ∈ X_ρ` defined by `ε_ρ`.
- `Representation.invariantQuotientVertex_mem_regularLocus_iff_isRegularLocalRing`, `Representation.ringKrullDim_localization_invariantQuotientVertexIdeal`, and `Representation.invariantQuotientVertex_mem_regularLocus_iff_finrank_cotangent`: stalk regularity, local Krull dimension `finrank K V`, and cotangent dimension criterion at `v_ρ`.
- `isRegularRing_symmetricAlgebraInvariants_dual_of_pseudoreflectionSubgroup_sup_ker_eq_top`, `regularLocus_invariantQuotientScheme_eq_univ_of_pseudoreflectionSubgroup_sup_ker_eq_top`, and `invariantQuotientVertex_mem_regularLocus_of_pseudoreflectionSubgroup_sup_ker_eq_top` (in `Representation`): global Chevalley–Shephard–Todd regularity when `G ⧸ ρ.ker` is finite of invertible order and `ρ.pseudoreflectionSubgroup ⊔ ρ.ker = ⊤`.
- `Representation.invariantQuotientVertex_mem_regularLocus_iff`, `Representation.invariantQuotientVertex_notMem_regularLocus_iff`, `Representation.invariantQuotientVertex_mem_regularLocus_iff_of_injective`, and `invariantQuotientVertex_mem_regularLocus_iff_ker_eq_top_of_pseudoreflectionSubgroup_eq_bot`: characteristic-zero Pringsheim–Chevalley–Shephard–Todd vertex regularity and singularity criteria.
- `Representation.planarReflection`, `Representation.planarConeInversion`, `Representation.exists_invariantQuotientVertex_mem_regularLocus`, and `Representation.exists_invariantQuotientVertex_notMem_regularLocus`: faithful `ℤˣ`-actions on `ℚ × ℚ` witnessing both regular and singular quotient vertices.

**Sources**: [Chevalley 1955](https://doi.org/10.2307/2372597), *Invariants of Finite Groups Generated by Reflections*; [Shephard & Todd 1954](https://doi.org/10.4153/cjm-1954-028-3), *Finite Unitary Reflection Groups*; [Benson 1993](https://doi.org/10.1017/cbo9780511565809), *Polynomial Invariants of Finite Groups*; [Smith 1995](https://doi.org/10.1201/9781439864470), *Polynomial Invariants of Finite Groups*; [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*


