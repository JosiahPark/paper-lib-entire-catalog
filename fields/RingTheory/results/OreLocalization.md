# Ore Localization

Area `PaperLib.RingTheory.OreLocalization` of DeepMind's PaperLib: 39 modules, 1,942 public theorems, 405 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinRees` | 42 | The Right Artin–Rees Property and `1 + I` Ore Localizations |
| `Basic` | 65 | Noncommutative Left and Right Ore Localizations |
| `BavulaEigenvalue` | 55 | Bavula's Eigenvalue Theorem for Division Algebras |
| `CentralPolynomial` | 76 | Central-Variable Polynomial Evaluation, Product Formula, Hilbert Basis, and Left Ore Fractions |
| `CentralSubmonoid` | 90 | Central Submonoid Ore Localization and Commuting Indeterminates |
| `ConductorIdeal` | 96 | Simple Right Modules, Hereditary Noetherian Prime Rings, and Conductor Ideals |
| `DenominatorClassicalQuotient/RightDenominatorRing` | 89 | Right Denominator Sets, Classical Right Quotient Rings, and Left Flatness |
| `DenominatorSet` | 84 | Noncommutative Denominator Sets, Torsion Ideals, and Saturation |
| `Derivation` | 27 | Unique Extension of Derivations to Left Ore Localizations |
| `EnvelopingDivisionSubalgebra` | 54 | Division Subalgebras, Enveloping Ideals, and Localization Descent |
| `EnvelopingTensor` | 16 | Tensor Products of Ore Extensions and Enveloping Algebras, Goldie Extensions, and Ideals |
| `GabrielOverring` | 61 | Subquotients, Gabriel Filters, Gabriel Overrings, and Goodearl's Localization Theory |
| `GabrielTopology` | 77 | Gabriel Topologies, Torsion Theories, and Relative Injectivity |
| `GoldieRing` | 45 | Goldie Rings, Injective Endomorphisms, and Goldie's Regular Element Theorem |
| `GoodearlLocalization` | 33 | Goodearl's Localization Theorem for Hereditary Noetherian Prime Domains |
| `HeightOnePrime` | 35 | Simple Left Ore Localizations and Noncommutative Height-One Prime Ideals |
| `HopfModuleAlgebra` | 33 | Left Hopf Module Algebras, Module $*$-Algebras, and Ore Localization |
| `IdealExtension` | 59 | Ideal Extensions, Quotient Reductions, and Duality for Noncommutative Ore Localizations |
| `IntermediateOverring/BaseChange` | 52 | Residual Right Ideals, Subring Contraction–Extension, and Right-Module Base Change |
| `IntermediateOverring/HNP` | 27 | Intermediate Overrings, Conductor Dominance, Dual Bases, and HNP Inheritance |
| `LargestQuotientRing` | 67 | Largest Regular Ore Submonoids, Largest Quotient Rings, and Associated Denominator Sets |
| `LeftOreDomain` | 66 | Left Ore Domains and the Goldie Division Ring of Fractions |
| `NonsingularModule/Annihilator` | 39 | Annihilator Ideals, Galois Connection Duality, and Ascending Chain Conditions |
| `NonsingularModule/Singular` | 41 | Singular Submodules, Nonsingular Modules, and Johnson's Nonsingularity Theorem |
| `NormalElement` | 70 | Prime and Semiprime Ring Invariance, Normal Elements, and Height-One Prime Ideals |
| `PrimeHNP` | 96 | Localization in Non-Artinian Two-Sided Hereditary Noetherian Prime Rings |
| `QuotientModule` | 35 | Gabriel Modules and Rings of Quotients |
| `RightOreMonoid` | 60 | Right Ore Monoids and Localization Groups of Fractions |
| `SelfAdjointSubmonoid` | 26 | Quasicommuting Elements and Self-Adjoint Ore Localizations |
| `SemiprimeGoldie` | 31 | Goldie's Theorems and Weak Injectivity of Nonsingular Modules |
| `SemisimpleQuotient` | 41 | Semisimple Artinian Quotient Rings, Uniform Dimension, and Minimal Primes |
| `SkewFractionField/Basic` | 46 | Skew Polynomial Rings and Skew Fields of Fractions |
| `SkewFractionField/LaurentSeries` | 65 | Skew Laurent Series Embeddings, Causality, and Hamming Weight |
| `SkewPolynomial/Basic` | 40 | $\sigma$-Derivations, Skew Polynomial Basis, Universal Property, and Extensions |
| `SkewPolynomial/HilbertBasis` | 9 | Skew-Degree Filtration and the Skew-Unit Hilbert Basis Theorem |
| `SkewPolynomial/Iterated` | 8 | Iterated Skew Polynomial Subalgebras, Tensor Products, and Witnesses |
| `UniformDimAdditivity` | 10 | Additivity of Goldie Uniform Dimension |
| `UniformDimension` | 43 | Goldie Uniform Dimension, Uniform Modules, and Finite Goldie Dimension |
| `UniversalLocalization` | 33 | Universal Ring Localization, Localizable Submonoids, and Bavula's Two-Sided Ore Theorem |

### The Right Artin–Rees Property and `1 + I` Ore Localizations

`PaperLib.RingTheory.OreLocalization.ArtinRees` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/ArtinRees.lean) · 42 public theorems · 10 definitions · 751 lines

Given an ideal `I` of an associative unital ring `A`, `TauCeti.RingTheory.Ideal.OneAddLocalisation` defines the multiplicative submonoid `Ideal.oneAdd I` (`1 + I = {1 + a | a ∈ I}`), `PaperLib.RingTheory.Localization.OneAdd` establishes properness `0 ∉ Ideal.oneAdd I` when `I ≠ ⊤`, and `PaperLib.RingTheory.Localization.CentralOre` constructs canonical left `OreLocalization.OreSet` structures on central submonoids (`OreLocalization.oreSetOfLeCenter`) and `algebraMap` images (`OreLocalization.oreSetMapAlgebraMap`).

**Main definitions**

- `PaperLib.Ideal.HasRightArtinReesAt`, `PaperLib.Ideal.HasRightArtinReesProperty`: right Artin–Rees containment `J ⊓ I ^ n ≤ I * J` at exponent `n` and the right Artin–Rees property across all left ideals `J` of `A`.
- `PaperLib.Module.End.upperTriangularSubring`, `PaperLib.Module.End.firstRowIdeal`, `PaperLib.Module.End.strictUpperIdeal`: noncommutative upper-triangular subring of `Module.End ℤ (ℤ × ℤ)` and its canonical ideals refuting the Artin–Rees property in general rings.
- `PaperLib.OreLocalization.oreSetOneAddOfCentral`, `PaperLib.OreLocalization.oreSetOpOneAddOfCentral`, `PaperLib.OreLocalization.oreSetOpMapAlgebraMap`, `PaperLib.OreLocalization.instOreSetOneAdd`, `PaperLib.OreLocalization.instOreSetOpOneAdd`: central and commutative `OreSet` structures on `Ideal.oneAdd I`, `(Ideal.oneAdd I).op`, and `algebraMap` images of submonoids.
- `PaperLib.OreLocalization.oreLocalizationOneAddAlgEquiv`, `PaperLib.OreLocalization.oreLocalizationOneAddRingEquiv`: canonical `A`-algebra and ring equivalences `A[(Ideal.oneAdd I)⁻¹] ≃ₐ[A] Localization (Ideal.oneAdd I)` over a commutative ring `A`.

**Main results**

- `PaperLib.Ideal.exists_pow_inf_le_mul`, `PaperLib.Ideal.hasRightArtinReesProperty_of_isNoetherianRing`, `PaperLib.Ideal.mem_mul_of_hasRightArtinReesProperty_of_mem_iInf_pow`: right Artin–Rees property over commutative Noetherian rings and intersection stabilization for `⨅ n : ℕ, I ^ n` over arbitrary semirings.
- `PaperLib.Ideal.not_hasRightArtinReesProperty_firstRowIdeal`: failure of `PaperLib.Ideal.HasRightArtinReesProperty` for the two-sided ideal `PaperLib.Module.End.firstRowIdeal` in `PaperLib.Module.End.upperTriangularSubring`.
- `PaperLib.Ideal.coe_oneAdd_eq_one_sub`, `PaperLib.Ideal.exists_oneAdd_mul_eq_zero_of_hasRightArtinReesProperty`, `PaperLib.Ideal.mem_iInf_pow_of_mul_oneAdd_eq_zero`, `PaperLib.Ideal.ore_right_cancel_oneAdd_of_hasRightArtinReesProperty`: equality of `Ideal.oneAdd I` with `{s | ∃ x ∈ I, 1 - x = s}`, Artin–Rees left annihilators in `Ideal.oneAdd I`, right-annihilator containment in `⨅ n : ℕ, I ^ n`, and right Ore cancellation for `Ideal.oneAdd I`.
- `PaperLib.Submonoid.op_le_center_of_le_center`: opposite-submonoid preservation of centrality.
- `PaperLib.OreLocalization.oreDiv_eq_zero_of_hasRightArtinReesProperty`, `PaperLib.OreLocalization.numeratorRingHom_eq_zero_of_hasRightArtinReesProperty`, `PaperLib.OreLocalization.isUnit_numeratorRingHom_one_add_of_mem`, `PaperLib.OreLocalization.isLocalization_oneAdd`, `PaperLib.OreLocalization.nontrivial_oneAdd_of_ne_top`: vanishing of `⨅ n : ℕ, I ^ n` in `A[(Ideal.oneAdd I)⁻¹]`, unit property of `1 + x`, `IsLocalization` characterization, and nontriviality when `I ≠ ⊤`.

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Noncommutative Left and Right Ore Localizations

`PaperLib.RingTheory.OreLocalization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/Basic.lean) · 65 public theorems · 9 definitions · 744 lines

This module develops regular submonoids, left and right Ore conditions, left and right Ore localizations, universal ring isomorphisms for left Ore localizations, preservation of domains and left Noetherianity, simultaneous left and right Ore localizations, common denominator clearing for finite families, and multiplicative-opposite regular Ore duality.

**Main declarations**

- `OreLocalization.IsRegularSubmonoid`, `OreLocalization.SatisfiesLeftOre`, `OreLocalization.SatisfiesRightOre`: regular submonoids ($S \le A^0$) and the left and right Ore common-multiple conditions on a multiplicative submonoid $S \subseteq A$.
- `OreLocalization.IsLeftOreLocalization`, `OreLocalization.IsRightOreLocalization`: predicate characterizations of left and right Ore localization homomorphisms $h : A \to T$.
- `OreLocalization.oreSetOfRegularAndLeftOre`, `OreLocalization.isLeftOreLocalization_numeratorRingHom`: canonical `OreLocalization.OreSet` construction from a regular left Ore submonoid and proof that `OreLocalization.numeratorRingHom` is a left Ore localization whenever $S \le \mathrm{nonZeroDivisorsLeft}(A)$.
- `OreLocalization.IsLeftOreLocalization.ringEquiv`: universal ring isomorphism $A[S^{-1}] \simeq+* T$ for any left Ore localization $h : A \to T$, with evaluation and inverse (`symm`) simplification lemmas.
- `OreLocalization.IsLeftOreLocalization.isDomain`, `OreLocalization.isDomain_of_isRegularSubmonoid`, `OreLocalization.isDomain_of_zero_notMem`, `OreLocalization.IsLeftOreLocalization.isNoetherianRing`, `OreLocalization.instIsNoetherianRing`: preservation of `IsDomain` and `IsNoetherianRing` under left Ore localization.
- `OreLocalization.IsLeftOreLocalization.isRightOreLocalization`, `OreLocalization.IsLeftOreLocalization.exists_common_left_denom`, `OreLocalization.IsLeftOreLocalization.exists_common_left_denom_finset`, `OreLocalization.IsRightOreLocalization.exists_common_right_denom`, `OreLocalization.IsRightOreLocalization.exists_common_right_denom_finset`: simultaneous left/right Ore localizations and common denominator clearing over `Fin n` and `Finset`.
- `OreLocalization.mem_nonZeroDivisors_mulOpposite_iff`, `OreLocalization.satisfiesRightOre_nonZeroDivisors_iff_satisfiesLeftOre_op`: preservation of two-sided regular elements under `MulOpposite.op` and equivalence between `SatisfiesRightOre A⁰` and `SatisfiesLeftOre (Aᵐᵒᵖ)⁰`.

**Literature-linked results**

- *theorem, exact match* — Proves injectivity and fraction representation for regular Ore localizations, finite-family common right denominators, existence of right Ore localizations, preservation of domains, and opposite-ring duality between left and right Ore conditions. (6 declarations; Goodearl & Warfield 2004)

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Ore 1931](https://doi.org/10.2307/1968245), *Linear Equations in Non-Commutative Fields*


### Bavula's Eigenvalue Theorem for Division Algebras

`PaperLib.RingTheory.OreLocalization.BavulaEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/BavulaEigenvalue.lean) · 55 public theorems · 8 definitions · 903 lines

This module combines localization descent for enveloping algebras with the skew Hilbert basis theorem to establish left Noetherianity of $D \otimes_k D^{\mathrm{op}}$ for division algebras generated as left fractions by iterated skew polynomial subalgebras, develops abstract commutative-group-graded eigenspace families (`PaperLib.Algebra.IsEigenspaceFamily`), their realized eigenvalue subgroups and graded subalgebras, and proves Bavula's Eigenvalue Theorem establishing finite generation of the eigenvalue groups of $k$-algebra endomorphisms and $k$-linear derivations whenever $D \otimes_k D^{\mathrm{op}}$ is left Noetherian.

**Main definitions**

- `PaperLib.Algebra.IsEigenspaceFamily`: abstract $G$-graded eigenspace families in $D$.
- `PaperLib.Algebra.IsEigenspaceFamily.eigenSubgroup`: the realized eigenvalue subgroup $\Gamma(E) \le G$.
- `PaperLib.Algebra.IsEigenspaceFamily.eigenSubalgebra`: the graded subalgebra $A_E(H) \subseteq D$.
- `PaperLib.Algebra.IsEigenspaceFamily.eigenSubalgebraConjEquiv`: conjugation ring automorphisms of $A_E(H)$ by homogeneous units.
- `PaperLib.AlgHom.unitEigenspace`, `PaperLib.AlgHom.eigenvalueSubgroup`: multiplicative eigenspaces and eigenvalue subgroup $\mathcal{E}(\tau) \le k^\times$ of $\tau : D \to_k D$.
- `PaperLib.LinearMap.mulEigenspace`, `PaperLib.LinearMap.derivationEigenvalueAddSubgroup`: multiplicative-indexed eigenspaces and additive eigenvalue subgroup $\mathcal{E}(\delta) \le (k, +)$ of a $k$-linear derivation $\delta : D \to_k D$.

**Main results**

- `PaperLib.Subalgebra.IsIteratedSkewPoly.isNoetherianRing_enveloping`: left Noetherianity of $D \otimes_k D^{\mathrm{op}}$ when $D$ is generated as left fractions by an iterated skew polynomial $k$-subalgebra $A \subseteq D$.
- `PaperLib.Algebra.IsEigenspaceFamily.isNoetherianRing_eigenSubalgebra_sup_zpowers`, `PaperLib.Algebra.IsEigenspaceFamily.isNoetherianRing_eigenSubalgebra_of_fg`: left Noetherianity of $A_E(H)$ for finitely generated $H \le \Gamma(E)$.
- `PaperLib.Algebra.IsEigenspaceFamily.mem_of_mem_leftFractionDivSubalgebra`, `PaperLib.Algebra.IsEigenspaceFamily.leftFractionDivSubalgebra_eigenSubalgebra_lt_iff`: strict separation of left-fraction division subalgebras $Q_L(A_E(H))$.
- `PaperLib.Algebra.IsEigenspaceFamily.fg_eigenSubgroup`: abstract Bavula Eigenvalue Theorem proving finite generation of $\Gamma(E)$ when $D \otimes_k D^{\mathrm{op}}$ is left Noetherian.
- `PaperLib.AlgHom.fg_eigenvalueSubgroup`, `PaperLib.LinearMap.fg_derivationEigenvalueAddSubgroup`, `PaperLib.SigmaDerivation.fg_derivationEigenvalueAddSubgroup`: finite generation of the eigenvalue groups of $k$-algebra endomorphisms and $k$-linear derivations, plus iterated skew polynomial corollaries (`PaperLib.Subalgebra.IsIteratedSkewPoly.fg_eigenSubgroup`, `PaperLib.Subalgebra.IsIteratedSkewPoly.fg_eigenvalueSubgroup`, `PaperLib.Subalgebra.IsIteratedSkewPoly.fg_derivationEigenvalueAddSubgroup`).

**Literature-linked results**

- *theorem, exact match* — Proves left Noetherianity of D ⊗_k D^op when D is generated as left fractions of an iterated skew polynomial subalgebra and deduces finite generation of automorphism and σ-derivation eigenvalue groups. (6 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Central-Variable Polynomial Evaluation, Product Formula, Hilbert Basis, and Left Ore Fractions

`PaperLib.RingTheory.OreLocalization.CentralPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/CentralPolynomial.lean) · 76 public theorems · 13 definitions · 1,093 lines

Flags: 1 formalization caveat

This module develops the evaluation theory, generalized remainder theorem, twisted product formula, Galois correspondence, noncommutative Hilbert basis theorem, and Goldie left Ore division ring of fractions for polynomial rings `AddMonoidAlgebra R (σ →₀ ℕ)` in central indeterminates over associative noncommutative rings `R` and division rings `K`, building on Mathlib's `IsDomain` instance and `PaperLib.Polynomial.isNoetherianRing_of_ring` from `PaperLib.Algebra.Algebra.WordFiltration.Noetherian`.

**Main declarations**

- `AddMonoidAlgebra.centralX`, `AddMonoidAlgebra.centralX_mem_center`, `AddMonoidAlgebra.centralX_commute`: central indeterminates $X_s$ in `AddMonoidAlgebra R (σ →₀ ℕ)`.
- `AddMonoidAlgebra.commPointSet`, `AddMonoidAlgebra.commConj`, `AddMonoidAlgebra.commConj_mem_commPointSet`: the commuting locus $R^\sigma_c$ and its invariance under coordinatewise conjugation $b p b^{-1}$ over division rings.
- `AddMonoidAlgebra.commMonomialEval`, `AddMonoidAlgebra.commEval`, `AddMonoidAlgebra.sub_commEval_mem_spanCentralXSubSingleZero`, `AddMonoidAlgebra.commEval_eq_iff_sub_mem_spanCentralXSubSingleZero`: left evaluation at commuting points and the generalized left-ideal remainder theorem.
- `AddMonoidAlgebra.commEval_mul_eq_zero_of_eq_zero`, `AddMonoidAlgebra.commEval_mul_eq_commEval_mul_single_zero`, `AddMonoidAlgebra.commEval_mul_single_zero_eq_commConj`, `AddMonoidAlgebra.commEval_mul`, `AddMonoidAlgebra.commEval_mul_of_ne_zero`, `AddMonoidAlgebra.commEval_mul_single_zero_mul_eq_of_commute`, `AddMonoidAlgebra.commEval_single_zero_mul_pow_eq_of_commute`: the twisted product formula over rings and division rings, together with fixed-point conjugation invariance for commuting shifts.
- `AddMonoidAlgebra.commZeroLocus`, `AddMonoidAlgebra.commVanishingIdeal`, `AddMonoidAlgebra.subset_commZeroLocus_iff_le_commVanishingIdeal`: commuting zero loci, vanishing left ideals, and Galois identities.
- `AddMonoidAlgebra.isNoetherianRing`, `AddMonoidAlgebra.isLeftOreDomain_polynomial`, `AddMonoidAlgebra.isLeftOreDomain`, `AddMonoidAlgebra.oreSetNonZeroDivisors`: multivariate noncommutative Hilbert basis theorem, left Ore persistence, and Goldie division ring of fractions.
- `AddMonoidAlgebra.vecCons_i_i_mem_commPointSet`, `AddMonoidAlgebra.vecCons_i_j_notMem_commPointSet`, `AddMonoidAlgebra.exists_commEval_mul_ne_commEval_commConj`, `AddMonoidAlgebra.not_isTwoSided_commVanishingIdeal_singleton_i`: concrete quaternionic separating witnesses in $\mathbb{H}[x]$ and $\mathbb{H}[x, y]$.

**Literature-linked results**

- *theorem, exact match* — Proves centrality of indeterminates, the left Noetherian Hilbert basis theorem for finite-variable AddMonoidAlgebra, Goldie left Ore domain structure over left Noetherian domains, and quaternion evaluation/vanishing-ideal witnesses. (6 declarations; Lam 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Amitsur 1970](https://doi.org/10.1090/s0002-9947-1970-0258869-5), *A Noncommutative Hilbert Basis Theorem and Subrings of Matrices*


### Central Submonoid Ore Localization and Commuting Indeterminates

`PaperLib.RingTheory.OreLocalization.CentralSubmonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/CentralSubmonoid.lean) · 90 public theorems · 11 definitions · 901 lines

This module develops Ore localization at central multiplicative submonoids over associative monoids and rings, characterizing the center of a central regular Ore localization, extending common central denominator clearing (`OreLocalization.exists_polynomial_map_eq_C_mul` from `PaperLib.RingTheory.Localization.CentralOre`) with scalar-action and zero-divisor equivalences, establishing the canonical Ore localization isomorphism for Laurent polynomials over arbitrary rings, and constructing variable-splitting, pushforward, finite-variable support, and complement-killing retractions on commuting-indeterminate polynomial rings `AddMonoidAlgebra R (σ →₀ ℕ)`.

**Main declarations**

- `OreLocalization.IsCentralSubmonoid`, `OreLocalization.IsCentralSubmonoid.oreSet`, `OreLocalization.IsCentralSubmonoid.satisfiesLeftOre`, `OreLocalization.IsCentralSubmonoid.satisfiesRightOre`: central submonoid predicate bridging `S ≤ Submonoid.center R` to `OreLocalization.oreSetOfLeCenter`, with `[Nontrivial]` witnesses.
- `OreLocalization.numeratorRingHom_mem_center`, `OreLocalization.oreDiv_mem_center`, `OreLocalization.ne_zero_iff_of_numeratorRingHom_mul_eq`, `OreLocalization.oreDiv_ne_zero_iff_of_isRegularSubmonoid`, `OreLocalization.mem_center_of_numeratorRingHom_mul_eq`, `OreLocalization.oreDiv_mem_center_iff`: characterization $r /_{\mathrm{o}} s \in Z(S^{-1}R) \iff r \in Z(R)$ for central regular $S$.
- `OreLocalization.exists_polynomial_map_eq_smul`, `OreLocalization.polynomial_ne_zero_iff_of_C_mul_eq_map`, `OreLocalization.polynomial_ne_zero_iff_of_smul_eq_map`, `OreLocalization.polynomial_mul_eq_zero_iff_of_C_mul_eq_map`, `OreLocalization.polynomial_mul_eq_zero_iff_of_smul_eq_map`: scalar-action common denominator clearing and regular zero-divisor equivalences in $(S^{-1}R)[X]$.
- `Polynomial.isCentralSubmonoid_powers_X`, `Polynomial.oreSetPowersX`, `Polynomial.X_pow_mem_nonZeroDivisors`, `Polynomial.isRegularSubmonoid_powers_X`, `Polynomial.isLeftOreLocalization_toLaurent`, `LaurentPolynomial.oreLocalizationEquiv`: canonical ring isomorphism $(R[X])[\{X^n\}^{-1}] \simeq+* R[T, T^{-1}]$ over any ring $R$.
- `Finsupp.optionAddEquiv`, `AddMonoidAlgebra.finsuppIsEmptyRingEquiv`, `AddMonoidAlgebra.finsuppOptionEquivLeft`, `AddMonoidAlgebra.finsuppRenameRingHom`, `AddMonoidAlgebra.finsuppKillComplRingHom`, `AddMonoidAlgebra.finsuppVars`, `AddMonoidAlgebra.single_one_mem_center`, `MvPolynomial.toAddMonoidAlgebraRingEquiv`: commuting indeterminates over noncommutative semirings and rings and bridges to `MvPolynomial`.

**Literature-linked results**

- *theorem, exact match* — Proves every central submonoid satisfies both left and right Ore conditions, proves polynomial common-denominator clearing, and characterizes central elements in central Ore localizations. (5 declarations; Goodearl & Warfield 2004)

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Simple Right Modules, Hereditary Noetherian Prime Rings, and Conductor Ideals

`PaperLib.RingTheory.OreLocalization.ConductorIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/ConductorIdeal.lean) · 96 public theorems · 20 definitions · 967 lines

This module develops isomorphism classes of simple right modules (`MaximalRightIdeal`, `SimpleRightModuleClass`, `HasInfinitelyManySimpleRightModules`), right hereditary, right Noetherian, and hereditary Noetherian prime rings (`IsRightHereditaryRing`, `IsRightNoetherianRing`, `IsHNPRing`), conductor right ideals (`conductorRightIdeal`) inside `GoldieQuotient`, Dual Basis recovery (`dualQuotientElem`, `dualLeftIdeal`), and finite length of proper quotients (`isFiniteLength_quotient_of_ne_bot`).

**Main declarations**

- `MaximalRightIdeal`, `SimpleRightModuleSetoid`, `SimpleRightModuleClass`, `SimpleRightModuleClass.mk`, `SimpleRightModuleClass.ofSimpleModule`, `HasInfinitelyManySimpleRightModules`, `piCoordKernel`, `quotientPiCoordKernelEquiv`, `hasInfinitelyManySimpleRightModules_pi`
- `IsRightHereditaryRing`, `isRightHereditaryRing_iff_isHereditary_mulOpposite`, `IsRightNoetherianRing`, `isRightNoetherianRing_iff_isNoetherianRing_mulOpposite`, `IsHNPRing`, `isRightNoetherianRing_int`, `isHNPRing_int`
- `GoldieQuotient.ringSubmodule`, `GoldieQuotient.supMulRightSubmodule`, `conductorRightIdeal`, `conductorRightIdeal_ne_bot`, `quotientSupSpanSingletonEquivQuotientConductor`
- `dualQuotientElem`, `exists_notMem_ring_conductorRightIdeal_eq`, `dualLeftIdeal`, `isArtinian_quotient_of_ne_bot`, `isFiniteLength_quotient_of_ne_bot`

**Literature-linked results**

- *theorem, exact match* — Establishes classification of simple right modules via maximal right ideals and proves that every nonzero right ideal I of an HNP domain yields an Artinian and finite-length quotient R / I. (5 declarations; Goodearl 1974)

**Sources**: [Goodearl 1974](https://doi.org/10.2140/pjm.1974.53.137), *Localization and splitting in hereditary noetherian prime rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Right Denominator Sets, Classical Right Quotient Rings, and Left Flatness

`PaperLib.RingTheory.OreLocalization.DenominatorClassicalQuotient.RightDenominatorRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/DenominatorClassicalQuotient/RightDenominatorRing.lean) · 89 public theorems · 21 definitions · 1,277 lines

Extensions to `OreLocalization` and `RingHom` under standard Lean axioms: right Ore and right reversibility transport for `OreLocalization.{SatisfiesRightOre, IsRightDenominatorSet, rightAssocIdeal}`, the Gabriel–Ore criterion for right rings of fractions `OreLocalization.IsRightFractionRing` and `OreLocalization.RightOreQuotient`, finite-family common right denominators, the $S$-saturated right-ideal order isomorphism `rightIdealOrderIso`, left flatness `RingHom.IsLeftFlat` via `TauCeti.BalancedTensorProduct`, uniqueness and existence of classical right quotient rings (`OreLocalization.IsRightOreLocalization R⁰` and `OreLocalization.HasRightClassicalQuotient`), and concrete positive/negative witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`satisfiesRightOre_of_commRing`, `SatisfiesRightOre.map_ringEquiv`, `satisfiesRightOre_map_ringEquiv_iff`, `leftTorsionSet_subset_rightTorsionSet_of_isRegularSubmonoid`, `leftTorsionSet_subset_rightTorsionSet_of_commRing`, `leftTorsionSet_subset_rightTorsionSet_map_ringEquiv_iff`, `nontrivial`, `isRightDenominatorSet_iff_zero_notMem_and_nonempty_oreSet_op`, `isRightDenominatorSet_of_isRegularSubmonoid`, `isRightDenominatorSet_map_ringEquiv_iff`, `rightAssocIdeal_mono`, `disjoint_rightAssocIdeal`, `rightAssocIdeal_eq_bot_iff_isRegularSubmonoid`, `IsRightFractionRing`, `isRightFractionRing_def`, `isRightFractionRing_iff`, `IsRightFractionRing.isUnit`, `IsRightFractionRing.exists_mul_eq`, `IsRightFractionRing.map_eq_zero_iff`, `IsRightFractionRing.satisfiesRightOre`, `IsRightFractionRing.leftTorsionSet_subset_rightTorsionSet`, `IsRightFractionRing.nonempty_oreSet_op`, `IsRightFractionRing.comp_ringEquiv`, `HasRightFractionRing`, `hasRightFractionRing_def`, `hasRightFractionRing_iff`, `RightOreQuotient`, `rightFractionHom`, `rightFractionHom_apply`, `rightFrac`, `rightFrac_def`, `rightFrac_one`, `rightFrac_mul_rightFractionHom`, `rightFractionHom_mul_rightFrac_one`, `rightFractionHom_eq_zero_iff`, `ker_rightFractionHom`, `isRightFractionRing_rightFractionHom`, `liftRightFractionHom`, `liftRightFractionHom_rightFractionHom`, `liftRightFractionHom_rightFrac` …

**Literature-linked results**

- *theorem, exact match* — Proves the Gabriel–Ore criterion characterizing right denominator sets and right fraction rings, vanishing of the right torsion ideal iff S consists of regular elements, and failure on matrix idempotent powers and free algebras. (5 declarations; Stenström 1975)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Noncommutative Denominator Sets, Torsion Ideals, and Saturation

`PaperLib.RingTheory.OreLocalization.DenominatorSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/DenominatorSet.lean) · 84 public theorems · 13 definitions · 948 lines

This module develops noncommutative left, right, and two-sided denominator sets (`OreLocalization.IsLeftDenominatorSet`, `OreLocalization.IsRightDenominatorSet`, `OreLocalization.IsDenominatorSet`, `OreLocalization.IsLeftDenominatorSetWith`), left and right torsion sets (`OreLocalization.leftTorsionSet`, `OreLocalization.rightTorsionSet`) and their associated two-sided ideals (`OreLocalization.leftAssocIdeal`, `OreLocalization.rightAssocIdeal`), the exact kernel of `OreLocalization.numeratorRingHom`, the denominator-set enlargement and saturation theorem with canonical isomorphism (`OreLocalization.ringEquivOfLeOfIsUnit`), the Artinian and semisimple regular-element characterization (`IsArtinianRing.isUnit_iff_mem_nonZeroDivisorsRight`, `IsSemisimpleRing.isUnit_tfae`), and the classical quotient identification theorem showing that whenever a torsion-free left Ore localization $R[S^{-1}]$ is left Artinian (or semisimple), $R^0$ is a left denominator set with $\mathrm{GoldieQuotient}(R) \simeq+* R[S^{-1}]$ (and $R$ is semiprime left Goldie when $R[S^{-1}]$ is semisimple).

**Main declarations**

- `OreLocalization.IsMultiplicativeSet`, `OreLocalization.nontrivial_of_isMultiplicativeSet`, `OreLocalization.leftTorsionSet`, `OreLocalization.rightTorsionSet`, `OreLocalization.leftAssocIdeal`, `OreLocalization.rightAssocIdeal`: multiplicative submonoids excluding $0$, left/right $S$-torsion subsets, and their associated two-sided ideals.
- `OreLocalization.IsLeftDenominatorSet`, `OreLocalization.IsLeftDenominatorSetWith`, `OreLocalization.IsRightDenominatorSet`, `OreLocalization.IsDenominatorSet`, `OreLocalization.nonempty_oreSet_iff_satisfiesLeftOre_and_rightTorsionSet_subset`, `OreLocalization.isLeftDenominatorSet_iff_nonempty_oreSet`, `OreLocalization.IsLeftDenominatorSet.oreSet`, `OreLocalization.isRightDenominatorSet_iff_isLeftDenominatorSet_mulOpposite`, `OreLocalization.IsDenominatorSet.leftTorsionSet_eq_rightTorsionSet`: left, right, and two-sided denominator sets, exact equivalence with Mathlib's `OreLocalization.OreSet`, and opposite duality.
- `OreLocalization.oreDiv_eq_zero_iff_mem_leftTorsionSet`, `OreLocalization.numeratorRingHom_eq_zero_iff`, `OreLocalization.ker_numeratorRingHom_eq_leftAssocIdeal`, `OreLocalization.numeratorRingHom_injective_iff`, `OreLocalization.isLeftOreLocalization_numeratorRingHom_of_leftTorsionSet_eq_zero`: exact kernel and injectivity characterization for `OreLocalization.numeratorRingHom`.
- `OreLocalization.leftTorsionSet_eq_of_le_of_isUnit`, `OreLocalization.rightTorsionSet_subset_of_le_of_isUnit`, `OreLocalization.satisfiesLeftOre_of_le_of_isUnit`, `OreLocalization.nonempty_oreSet_of_le_of_isUnit`, `OreLocalization.isLeftDenominatorSet_of_le_of_isUnit`, `OreLocalization.isLeftDenominatorSetWith_of_le_of_isUnit`, `OreLocalization.ringEquivOfLeOfIsUnit`: denominator-set enlargement/saturation theorem and canonical isomorphism $R[T^{-1}] \simeq+* R[S^{-1}]$.
- `IsArtinianRing.isUnit_iff_mem_nonZeroDivisorsRight`, `IsSemisimpleRing.isUnit_tfae`, `OreLocalization.le_nonZeroDivisors_of_leftTorsionSet_eq_zero`, `OreLocalization.isUnit_numeratorRingHom_of_mem_nonZeroDivisorsRight_of_isArtinianRing`, `OreLocalization.isUnit_numeratorRingHom_of_mem_nonZeroDivisors_of_isArtinianRing`, `OreLocalization.satisfiesLeftOre_nonZeroDivisors_of_isArtinianRing`, `OreLocalization.nonempty_oreSet_nonZeroDivisors_of_isArtinianRing`, `OreLocalization.isLeftDenominatorSetWith_nonZeroDivisors_of_isArtinianRing`, `OreLocalization.goldieQuotientRingEquivOfIsArtinianRing`, `OreLocalization.isLeftDenominatorSetWith_nonZeroDivisors_of_isSemisimpleRing`, `OreLocalization.goldieQuotientRingEquivOfIsSemisimpleRing`, `OreLocalization.isSemiprimeRing_and_isLeftGoldieRing_of_isSemisimpleRing`: regular-element unit characterization in Artinian/semisimple rings and classical quotient identification.
- `OreLocalization.isLeftDenominatorSetWith_nonZeroDivisors_int`, `OreLocalization.isDenominatorSet_nonZeroDivisors_int`, `OreLocalization.isLeftDenominatorSetWith_powers_prod_int`, `OreLocalization.not_isLeftDenominatorSet_top_int`, `OreLocalization.not_isLeftDenominatorSet_powers_matrix`: concrete `[Nontrivial]` positive, nonzero-torsion, and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves opposite duality between left and right Ore conditions, exact equivalence between left denominator sets (left Ore + left reversible) and nonempty OreSet structures, and positive/negative witnesses. (5 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Unique Extension of Derivations to Left Ore Localizations

`PaperLib.RingTheory.OreLocalization.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/Derivation.lean) · 27 public theorems · 11 definitions · 506 lines

This module establishes the universal property of left Ore localizations for associative $k$-algebras and the unique extension of associative $k$-derivations via trivial square-zero extensions:

1. **Trivial square-zero characterization of derivations and units**: Graph $k$-algebra homomorphism `PaperLib.TrivSqZeroExt.graphAlgHom`, characterizations `PaperLib.TrivSqZeroExt.exists_algHom_inl_add_inr_iff` and `PaperLib.TrivSqZeroExt.mem_derivationLieAlgebra_iff_exists_algHom`, unit characterization `PaperLib.TrivSqZeroExt.isUnit_inl_add_inr_iff`, explicit unit constructor `PaperLib.TrivSqZeroExt.unitsOfInlAddInr`, and inverse formula `PaperLib.TrivSqZeroExt.val_inv_eq_inl_sub_inr`.
2. **Algebra universal property and unique derivation lift along left Ore localizations**: Numerator $k$-algebra homomorphism `PaperLib.OreLocalization.numeratorAlgHom`, universal $k$-algebra homomorphism `PaperLib.OreLocalization.universalAlgHom`, universal lift `PaperLib.OreLocalization.liftDerivation`, left-fraction quotient formulas `PaperLib.OreLocalization.liftDerivation_oreDiv` and `PaperLib.OreLocalization.liftDerivation_one_oreDiv_mul_numeratorRingHom`, inner derivation compatibility `PaperLib.OreLocalization.liftDerivation_innerDerivation`, induced $\mathrm{HH}^1$ Lie map `PaperLib.OreLocalization.mapFirstHochschildCohomology`, and regular injectivity `PaperLib.OreLocalization.liftDerivation_injective`.

**Main definitions**

- `PaperLib.TrivSqZeroExt.graphAlgHom`, `PaperLib.TrivSqZeroExt.unitsOfInlAddInr`: graph $k$-algebra homomorphism into a trivial square-zero extension and explicit unit constructor for $\mathrm{inl}(u) + \mathrm{inr}(m)$.
- `PaperLib.OreLocalization.numeratorAlgHom`, `PaperLib.OreLocalization.universalAlgHom`: canonical numerator $k$-algebra map and universal $k$-algebra extension out of $A[S^{-1}]$.
- `PaperLib.OreLocalization.liftDerivationAlgHom`, `PaperLib.OreLocalization.liftDerivation`: universal square-zero lift and unique $k$-Lie algebra derivation extension $\mathrm{Der}_k(A) \to \mathrm{Der}_k(A[S^{-1}])$.
- `PaperLib.OreLocalization.mapFirstHochschildCohomology`: induced $k$-Lie homomorphism $\mathrm{HH}^1(A) \to \mathrm{HH}^1(A[S^{-1}])$.

**Main results**

- `PaperLib.TrivSqZeroExt.exists_algHom_inl_add_inr_iff`, `PaperLib.TrivSqZeroExt.mem_derivationLieAlgebra_iff_exists_algHom`: square-zero graph characterization of $f$-Leibniz maps and associative $k$-derivations.
- `PaperLib.TrivSqZeroExt.isUnit_inl_add_inr_iff`, `PaperLib.TrivSqZeroExt.val_inv_eq_inl_sub_inr`: unit criterion and inverse formula in $B \oplus \varepsilon B$.
- `PaperLib.OreLocalization.universalAlgHom_numeratorRingHom`, `PaperLib.OreLocalization.universalAlgHom_unique`: compatibility and uniqueness for the $k$-algebra universal property of $A[S^{-1}]$.
- `PaperLib.OreLocalization.liftDerivation_numeratorRingHom`, `PaperLib.OreLocalization.liftDerivation_numeratorAlgHom`, `PaperLib.OreLocalization.liftDerivation_unique`: extension and uniqueness of the lifted derivation $\widetilde{D}$.
- `PaperLib.OreLocalization.liftDerivation_oreDiv`, `PaperLib.OreLocalization.liftDerivation_one_oreDiv_mul_numeratorRingHom`: noncommutative left quotient rule for $\widetilde{D}$.
- `PaperLib.OreLocalization.liftDerivation_innerDerivation`, `PaperLib.OreLocalization.mapFirstHochschildCohomology_mk`, `PaperLib.OreLocalization.liftDerivation_injective`: preservation of inner derivations, descent to first Hochschild cohomology, and injectivity for regular Ore submonoids.

**Literature-linked results**

- *theorem, exact match* — Characterizes derivations via trivial square-zero sections, proves uniqueness and the noncommutative quotient rule for liftDerivation, preserves inner derivations, and proves injectivity of derivation lifting on regular Ore localizations. (6 declarations; Goodearl & Warfield 2004)

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Division Subalgebras, Enveloping Ideals, and Localization Descent

`PaperLib.RingTheory.OreLocalization.EnvelopingDivisionSubalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/EnvelopingDivisionSubalgebra.lean) · 54 public theorems · 7 definitions · 747 lines

This module develops the enveloping algebra $D \otimes_k D^{\mathrm{op}}$ of a division algebra $D$ over a commutative ring $k$, base-change homomorphisms along intermediate scalar towers $k \to K \to D$, the Galois injection $F \mapsto L(F)$ from inversion-closed $k$-subalgebras of $D$ into left ideals of $D \otimes_k D^{\mathrm{op}}$, Goldie's left Ore condition for left Noetherian domains and subalgebras, division subalgebras of left fractions, and localization descent of left Noetherianity from $R \otimes_k D^{\mathrm{op}}$ to $D \otimes_k D^{\mathrm{op}}$.

**Main declarations**

- `Algebra.TensorProduct.envelopingBaseChangeHom`, `Algebra.TensorProduct.isNoetherianRing_enveloping_of_isScalarTower`: the canonical surjective $k$-algebra homomorphism $(D \otimes_k D^{\mathrm{op}}) \to_k (D \otimes_K D^{\mathrm{op}})$ and descent of `IsNoetherianRing` along scalar towers $k \to K \to D$.
- `Algebra.TensorProduct.envelopingCommutator`: the enveloping commutator element $\Delta_k(d) = d \otimes_k 1 - 1 \otimes_k d^{\mathrm{op}} \in D \otimes_k D^{\mathrm{op}}$ and its $k$-linear and bimodule derivation identities.
- `Subalgebra.IsInvClosed`, `Subalgebra.IsInvClosed.toDivisionRing`: inversion-closed $k$-subalgebras (division $k$-subalgebras) of a division $k$-algebra $D$, their induced `DivisionRing` structure, lattice closure (`⊤`, `⊓`, `sInf`, `⨅`, `⊥`), and `[Nontrivial]` positive and negative witnesses.
- `DivisionRing.exists_rightLinear_retraction`, `Subalgebra.IsInvClosed.exists_rightLinear_retraction`: right-linear retractions $D \to E$ and $k$-linear right $F$-linear retractions $D \to_k D$ onto an inversion-closed subalgebra $F$.
- `Subalgebra.envelopingLeftIdeal`, `Subalgebra.IsInvClosed.envelopingCommutator_mem_envelopingLeftIdeal_iff`, `Subalgebra.wellFoundedGT_isInvClosed_of_isNoetherianRing`: the left ideal $L(F)$ of $D \otimes_k D^{\mathrm{op}}$ generated by $\{\Delta_k(f) \mid f \in F\}$, the Fundamental Left-Ideal Galois Injection, and the Ascending Chain Condition on division $k$-subalgebras.
- `OreLocalization.exists_left_ore_of_isNoetherianRing`, `OreLocalization.satisfiesLeftOre_nonZeroDivisors_of_isNoetherianRing`: Goldie's left Ore condition for left Noetherian domains and subalgebras.
- `Subalgebra.leftFractionDivSubalgebra`, `Subalgebra.isInvClosed_leftFractionDivSubalgebra`: the inversion-closed $k$-subalgebra $Q_L(A) = \{b^{-1} a \mid a, b \in A,\, b \neq 0\} \subseteq D$ of left fractions of a left Noetherian $k$-subalgebra $A \subseteq D$.
- `Subalgebra.exists_common_denom_enveloping`, `Subalgebra.isNoetherianRing_enveloping_of_subalgebra`, `Subalgebra.isNoetherianRing_enveloping_of_leftFractionDivSubalgebra_eq_top`, `Subalgebra.isNoetherianRing_enveloping_of_isLeftOreLocalization`: common left denominator clearing in $D \otimes_k D^{\mathrm{op}}$ and localization descent of `IsNoetherianRing` from $R \otimes_k D^{\mathrm{op}}$ to $D \otimes_k D^{\mathrm{op}}$.

**Literature-linked results**

- *theorem, exact match* — Proves left Noetherianity descent along scalar towers and from R ⊗_k R^op to D ⊗_k D^op whenever D is a left Ore localization (or generated as left fractions) of R. (5 declarations; McConnell & Robson 2001)

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Tensor Products of Ore Extensions and Enveloping Algebras, Goldie Extensions, and Ideals

`PaperLib.RingTheory.OreLocalization.EnvelopingTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/EnvelopingTensor.lean) · 16 public theorems · 24 definitions · 1,491 lines

This module develops four reusable tools for iterated Ore extensions, Goldie quotient rings, and universal enveloping algebras under standard Lean axioms:

1. **Tensor products with Ore extensions (`OreExtension.tensorAlgEquiv`, `PaperLib.OreExtension.IsIteratedSurjOreExtension.isNoetherianRing_tensorProduct`)**: identifies `(OreExtension σ δ) ⊗[k] E` with `OreExtension (OreExtension.tensorTwist σ E) (OreExtension.tensorSigmaDerivation δ E)`, proving left Noetherianity of `B ⊗[k] E` and `GoldieQuotient B ⊗[k] (GoldieQuotient B)ᵐᵒᵖ` for surjective iterated Ore extensions `B`.
2. **Enveloping algebras of finite-dimensional Lie algebras tensored with Noetherian algebras (`UniversalEnvelopingAlgebra.isNoetherianRing_tensorProduct`, `UniversalEnvelopingAlgebra.isNoetherianRing_enveloping_goldieQuotient`)**: proves left Noetherianity of `U(L) ⊗[k] E` for any finite-dimensional Lie algebra `L` over a field `k` and any left Noetherian `k`-algebra `E`, and deduces Noetherianity of `Q(U(L)) ⊗[k] Q(U(L))ᵐᵒᵖ`.
3. **Extending automorphisms and skew derivations to Goldie quotient rings (`GoldieQuotient.algEquivOfAlgEquiv`, `GoldieQuotient.sigmaDerivationOfSigmaDerivation`, `GoldieQuotient.oreExtensionAlgEquiv`)**: lifts a `k`-algebra automorphism `eτ` and a `eσ`-derivation `δ` of a left Ore domain `R` to `GoldieQuotient R`, and identifies `Q(R[X; σ, δ])` with `Q(R)[X; σ_Q, δ_Q]`.
4. **Codimension-one Lie ideals (`UniversalEnvelopingAlgebra.exists_oreExtension_equiv_of_codimOne`)**: identifies `U(L)` with a differential Ore extension `U(H)[X; δ]` whenever `H` is a Lie ideal of codimension `1` in `L`.

**Public declarations** (extracted from source; the module docstring lists none)

`tensorTwist`, `tensorTwist_tmul`, `tensorTwist_surjective`, `tensorSigmaDerivation`, `tensorSigmaDerivation_tmul`, `tensorAlgEquiv`, `tensorAlgEquiv_C_tmul`, `tensorAlgEquiv_X_tmul`, `IsIteratedSurjOreExtension.isNoetherianRing_tensorProduct`, `numeratorAlgHom`, `numeratorAlgHom_apply`, `numeratorAlgHom_injective`, `isNoetherianRing_enveloping_of_tensorProduct`, `IsIteratedSurjOreExtension.isNoetherianRing_enveloping_goldieQuotient`, `isNoetherianRing_tensorProduct`, `isNoetherianRing_enveloping_goldieQuotient`, `algEquivOfAlgEquiv`, `algEquivOfAlgEquiv_numeratorAlgHom`, `algEquivOfAlgEquiv_symm_numeratorAlgHom`, `sigmaDerivationOfSigmaDerivation`, `sigmaDerivationOfSigmaDerivation_numeratorAlgHom`, `oreExtensionAlgEquiv`, `exists_oreExtension_equiv_of_codimOne`

**Literature-linked results**

- *theorem, exact match* — Proves left Noetherianity of tensor products and enveloping algebras of Goldie quotient rings for iterated surjective Ore extensions and universal enveloping algebras, plus Ore-extension realization from codimension-one Lie ideals. (6 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Subquotients, Gabriel Filters, Gabriel Overrings, and Goodearl's Localization Theory

`PaperLib.RingTheory.OreLocalization.GabrielOverring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/GabrielOverring.lean) · 61 public theorems · 8 definitions · 832 lines

This module develops right-module subquotients (`subquotient`, `simpleSubquotientClasses`), Gabriel filters of right ideals (`gabrielFilter`), torsion-theoretic Gabriel overrings (`gabrielOverring`) inside `GoldieQuotient`, Goodearl's strict order-reversal theorem (`gabrielOverring_strictAnti`), injectivity and uncountability of intermediate Gabriel overrings, and the non-finite generation of `GoldieQuotient` over right hereditary Noetherian domains with infinitely many simple right module classes.

**Main declarations**

- `subquotient`, `subquotientBotLeftEquiv`, `subquotientInfEquiv`, `subquotientEquivOfSupInfEq`, `subquotientEquivOfInfLe`: right $R$-module subquotients $B / (A \cap B)$ and canonical right $R$-linear equivalences.
- `simpleSubquotientClasses`, `mem_simpleSubquotientClasses_iff`, `mk_mem_simpleSubquotientClasses_quotient`, `simpleSubquotientClasses_eq_union`, `finite_simpleSubquotientClasses_of_isFiniteLength`: simple subquotient classes, functoriality, short-exact additivity, and finiteness under `IsFiniteLength`.
- `gabrielFilter`, `mem_gabrielFilter_iff`, `maximalRightIdeal_mem_gabrielFilter_iff`, `isPFilter_gabrielFilter`: Gabriel filters $\mathcal{F}_X$ and order-filter structure.
- `gabrielOverring`, `mem_gabrielOverring_iff`, `range_numeratorRingHom_subset_gabrielOverring`, `gabrielOverring_anti`, `gabrielOverring_empty`, `gabrielOverring_univ`, `coe_gabrielOverring_univ`: Gabriel overrings $R_X \le Q(R)$, boundary evaluations, and concrete witnesses on $\mathbb{Z}$.
- `gabrielOverring_strictAnti`, `gabrielOverring_injective`, `not_countable_intermediateSubring_of_hasInfinitelyManySimpleRightModules`, `top_ne_subringClosure_range_union_finset`, `not_fg_top_goldieQuotient`, `not_fg_top_subalgebra_goldieQuotient`, `not_finiteType_goldieQuotient`, `not_finiteType_center_goldieQuotient`: Goodearl's strict order-reversal theorem, uncountability of intermediate overrings, and non-finite generation of `GoldieQuotient`.

**Literature-linked results**

- *theorem, exact match* — Proves additivity of simple subquotient classes along exact sequences, finiteness for finite-length modules, non-finite-generation (as ring or algebra) of Q(R) when R has infinitely many simple right modules, and strict separation on ℤ ⊂ ℚ. (5 declarations; Goodearl 1974)

**Sources**: [Goodearl 1974](https://doi.org/10.2140/pjm.1974.53.137), *Localization and splitting in hereditary noetherian prime rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Gabriel Topologies, Torsion Theories, and Relative Injectivity

`PaperLib.RingTheory.OreLocalization.GabrielTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/GabrielTopology.lean) · 77 public theorems · 17 definitions · 937 lines

This file develops filters of left ideals (linear topologies), Gabriel topologies (idempotent filters of left ideals), torsion preradicals and radicals, $\kappa$-injective and $\kappa$-closed modules, $\kappa$-closure of submodules, and canonical Gabriel topologies from descending chains of two-sided ideals in left Noetherian rings and from left Ore sets. All results are proved under standard Lean axioms.

**Main declarations**

- `TorsionTheory.leftResidual`, `TorsionTheory.LeftIdealFilter`, `TorsionTheory.IsIdempotent`, `TorsionTheory.GabrielTopology`: left ideal filters, idempotence, and Gabriel topologies.
- `TorsionTheory.leftAnnihilator`, `TorsionTheory.torsionSubmodule`, `TorsionTheory.IsTorsion`, `TorsionTheory.IsTorsionFree`: torsion preradicals, radicals, and closure properties.
- `TorsionTheory.IsKappaInjective`, `TorsionTheory.IsKappaClosed`, `TorsionTheory.isKappaInjective_iff_ideal_extend`, `TorsionTheory.isKappaClosed_submodule_iff`, `TorsionTheory.kappaClosure`: relative injectivity, Goldman's Baer-type criterion, Stenström's closed-submodule theorem, and $\kappa$-closure.
- `TorsionTheory.descendingChainGabrielTopology`, `TorsionTheory.oreGabrielTopology`, `TorsionTheory.isKappaClosed_of_module_oreLocalization`: descending-chain and left-Ore Gabriel topologies.
- Section `sec:gabriel-topologies-torsion`: Definitions `def:gabriel-left-residual`, `def:gabriel-topology`, `def:gabriel-torsion`, `def:gabriel-kappa-closed`, `def:gabriel-kappa-closure`; Propositions `prop:gabriel-idempotent-closure`, `prop:gabriel-torsion-radical`, `prop:gabriel-kappa-closed-iff`, `prop:gabriel-stenstrom-closed-submodule`, `prop:gabriel-kappa-closure`, `prop:gabriel-descending-chain`, `prop:gabriel-ore-topology`; Theorem `thm:gabriel-goldman-baer`. Classical references: O. Goldman, *Rings and modules of quotients*, J. Algebra 13 (1969), 10–47 (Prop. 3.2); B. Stenström, *Rings of Quotients*, Grundlehren 217, Springer (1975), Ch. VI and Ch. IX (Prop. 4.2).

**Literature-linked results**

- *theorem, exact match* — Proves multiplicative closure and idempotence of Gabriel topologies, minimality and idempotence of κ-closure, membership characterization for Ore Gabriel topologies, and κ-closedness of modules over Ore localizations. (6 declarations; Goldman 1969)

**Sources**: [Goldman 1969](https://doi.org/10.1016/0021-8693(69)90004-0), *Rings and modules of quotients*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Goldie Rings, Injective Endomorphisms, and Goldie's Regular Element Theorem

`PaperLib.RingTheory.OreLocalization.GoldieRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/GoldieRing.lean) · 45 public theorems · 3 definitions · 580 lines

This module develops left, right, and two-sided Goldie rings (`IsLeftGoldieRing`, `IsRightGoldieRing`, `IsGoldieRing`), opposite-ring and `RingEquiv` invariance, Noetherian and left Ore domain specializations, `[Nontrivial]` positive and negative witnesses on $\mathbb{Z}$ and $\mathbb{N} \to \mathbb{Z}/2\mathbb{Z}$, essentiality of the range of any injective endomorphism of a module of finite Goldie dimension, two-sided regularity of left-regular elements in left nonsingular rings of finite Goldie dimension, and Goldie's Regular Element Theorem characterizing essential left ideals of semiprime left Goldie rings as those containing regular elements.

**Main declarations**

- `IsLeftGoldieRing`, `IsRightGoldieRing`, `IsGoldieRing`: left, right, and two-sided Goldie ring predicates (`_def`, `@[grind =] _iff`, projections), opposite duality, and `RingEquiv` invariance (`isRightGoldieRing_iff_isLeftGoldieRing_mulOpposite`, `isGoldieRing_mulOpposite_iff`).
- `isLeftGoldieRing_of_isNoetherianRing`, `isRightGoldieRing_of_isNoetherian_mulOpposite`, `isRightGoldieRing_of_isNoetherianRing_mulOpposite`, `isLeftGoldieRing_of_isLeftOreDomain`, `isGoldieRing_int`, `not_isGoldieRing_pi_nat_zmod_two`: Noetherian/Ore examples and witnesses.
- `Module.HasFiniteGoldieDim.isEssential_range_of_injective`, `isEssential_span_singleton_of_torsionOf_eq_bot`, `mem_nonZeroDivisors_of_torsionOf_eq_bot`: essential range of injective endomorphisms and promotion of left non-zero-divisors to two-sided regular elements ($c \in R^0$).
- `IsSemiprimeRing.exists_ne_zero_torsionOf_eq_sq`, `IsSemiprimeRing.isEssential_iff_exists_mem_nonZeroDivisors`: Goldie's Regular Element Theorem proving `TauCeti.IsEssential I ↔ ∃ c ∈ I, c ∈ R⁰` over any semiprime left Goldie ring $R$.

**Literature-linked results**

- *theorem, exact match* — Proves left Noetherian rings and left Ore domains are left Goldie (while ℕ → F₂ is not), proves every injective endomorphism of a finite-Goldie-dimension module has essential image, and proves Goldie's regular element theorem for semiprime left Goldie rings. (5 declarations; Goldie 1960)

**Sources**: [Goldie 1960](https://doi.org/10.1112/plms/s3-10.1.201), *Semi-Prime Rings with Maximum Condition*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Goodearl's Localization Theorem for Hereditary Noetherian Prime Domains

`PaperLib.RingTheory.OreLocalization.GoodearlLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/GoodearlLocalization.lean) · 33 public theorems · 7 definitions · 617 lines

This module completes Goodearl's localization theorem for two-sided Noetherian, right hereditary Ore domains $R$ inside `GoldieQuotient R`: surviving simple module classes `subringSimpleClasses` with mutually inverse recovery `subringSimpleClasses_gabrielOverring` ($\mathcal{C}(R_X) = X$) and `gabrielOverring_subringSimpleClasses` ($R_{\mathcal{C}(T)} = T$), the order-reversing bijection `gabrielOverringOrderIso` (`gabrielOverringOrderIsoInt` on $\mathbb{Z}$), scalar-extension simplicity `isSimpleModule_rightModuleTensorProduct_iff`, and simple right $R_X$-module classification (`exists_mem_simpleRightModuleClass_tensorEquiv_of_isSimpleModule`, `gabrielOverringSimpleClassEquiv`).

**Main declarations**

- `subringSimpleClasses`, `subringSimpleClasses_gabrielOverring`, `gabrielOverring_subringSimpleClasses`, `gabrielOverringOrderIso`, `gabrielOverringOrderIsoInt`
- `isSimpleModule_rightModuleTensorProduct_iff`, `not_isSimpleModule_gabrielOverring_of_nonempty`, `exists_mem_simpleRightModuleClass_tensorEquiv_of_isSimpleModule`, `gabrielOverringSimpleClassEquiv`

**Literature-linked results**

- *theorem, exact match* — Proves both inverse identities C(R_X) = X and R_{C(T)} = T completing Goodearl's localization theorem for HNP domains, and characterizes surviving simple right modules under base change to R_X. (5 declarations; Goodearl 1974)

**Sources**: [Goodearl 1974](https://doi.org/10.2140/pjm.1974.53.137), *Localization and splitting in hereditary noetherian prime rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Simple Left Ore Localizations and Noncommutative Height-One Prime Ideals

`PaperLib.RingTheory.OreLocalization.HeightOnePrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/HeightOnePrime.lean) · 35 public theorems · 3 definitions · 596 lines

This module develops two-sided ideal extension and contraction along left Ore localizations at multiplicative submonoids of normal elements (`Ring.IsNormalElement`), the simplicity criterion characterizing `IsSimpleRing R[S⁻¹]` via nonzero two-sided ideals meeting $S$, the classification of height-one prime two-sided ideals (`TwoSidedIdeal.IsHeightOnePrime`) generated by families of normal elements when $R[S^{-1}]$ is simple, concrete witnesses over $\mathbb{Z}$ localized at positive primes, and ring-isomorphism invariance and functorial index equivalences (`RingEquiv.heightOnePrimeIndexEquiv`) for height-one prime families.

**Main declarations**

- `TwoSidedIdeal.localizedTwoSidedIdeal`, `TwoSidedIdeal.localizedTwoSidedIdeal_comap_eq`, `OreLocalization.isSimpleRing_iff`, `OreLocalization.isSimpleRing_iff_of_isRegularSubmonoid`: extension and contraction of two-sided ideals in $R[S^{-1}]$ at submonoids of normal elements and exact characterization of `IsSimpleRing R[S⁻¹]`.
- `TwoSidedIdeal.isHeightOnePrime_iff_mem_range_span_singleton`, `TwoSidedIdeal.setOf_isHeightOnePrime_eq_range_span_singleton`, `TwoSidedIdeal.setOf_isHeightOnePrime_eq_range_span_singleton_of_isSimpleRing`, `TwoSidedIdeal.setOf_isHeightOnePrime_int`: classification of height-one prime two-sided ideals generated by normal elements and concrete witness over $\mathbb{Z}$.
- `RingEquiv.isHeightOnePrime_mapTwoSidedIdeal_iff`, `RingEquiv.heightOnePrimeIndexEquiv`, `RingEquiv.eq_of_heightOnePrime_fin`: ring-isomorphism invariance of prime, completely prime, and height-one prime two-sided ideals, functorial index equivalence $\sigma_e : \iota \simeq \iota'$, and cardinality invariance on `Fin n`.

**Literature-linked results**

- *theorem, exact match* — Proves extension-contraction surjectivity, characterizes simplicity of R[S⁻¹] by every nonzero two-sided ideal meeting S, and classifies all height-one prime two-sided ideals when R[S⁻¹] is simple (with ℤ witness). (5 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Left Hopf Module Algebras, Module $*$-Algebras, and Ore Localization

`PaperLib.RingTheory.OreLocalization.HopfModuleAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/HopfModuleAlgebra.lean) · 33 public theorems · 11 definitions · 735 lines

This module develops left $H$-module algebras (`Bialgebra.LeftModuleAlgebra`), $H$-invariant subalgebras (`Bialgebra.invariantSubalgebra`), left $H$-module $*$-algebras (`HopfAlgebra.LeftModuleStarAlgebra`), unit and Ore-fraction action formulas for group-like and skew-primitive elements, and canonical left $H$-module algebra and module $*$-algebra structures on central $H$-invariant Ore localizations $A[S^{-1}]$.

**Main declarations**

- `Bialgebra.LeftModuleAlgebra`, `Bialgebra.invariantSubalgebra`, `HopfAlgebra.LeftModuleStarAlgebra`: left $H$-module ($*$-)algebras and invariants $A^H$.
- `IsGroupLikeElem.smul_inv_eq`, `Coalgebra.IsSkewPrimitiveElem.smul_inv_eq`, `OreLocalization.smul_oreDiv_of_isSkewPrimitive`: unit and Ore-fraction action formulas.
- `OreLocalization.instModuleOfCentralInvariant`, `OreLocalization.instLeftModuleAlgebraOfCentralInvariant`, `OreLocalization.instLeftModuleStarAlgebraOfCentralInvariant`: localization at central $H$-invariant (and self-adjoint) Ore submonoids, with `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves inverse and Ore-fraction action identities for group-like and skew-primitive elements and verifies that central H-invariant Ore localizations inherit left H-module algebra and module *-algebra structures. (6 declarations; Montgomery 1993)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Ideal Extensions, Quotient Reductions, and Duality for Noncommutative Ore Localizations

`PaperLib.RingTheory.OreLocalization.IdealExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/IdealExtension.lean) · 59 public theorems · 11 definitions · 1,183 lines

Building on `PaperLib.RingTheory.OreLocalization.DenominatorSet`, `PaperLib.RingTheory.OreLocalization.NormalElement`, and `PaperLib.RingTheory.TwoSidedIdeal.Mul`, this module develops:

1. **Left, Right, and Two-Sided Ore Sets (`IsLeftOreSet`, `IsRightOreSet`, `IsTwoSidedOreSet`)**: Multiplicative submonoids excluding $0$ that satisfy the left, right, or two-sided Ore condition, normal-element Ore sets (`isTwoSidedOreSet_of_forall_isNormalElement`), and regularity and disjointness characterizations for `leftAssocIdeal`.
2. **Quotient Reductions and Opposite Localization Duality**: Preservation of `IsLeftOreSet` in quotients modulo disjoint two-sided ideals, reduction of any left denominator set $S$ modulo `leftAssocIdeal` to a regular left denominator set with canonical ring isomorphism $R[S^{-1}] \simeq+* (R / \mathrm{ass}_l(S))[\bar{S}^{-1}]$ (`IsLeftDenominatorSet.quotientEquiv`), and canonical left–right equivalence $R[S^{-1}] \simeq+* (R^{\mathrm{op}}[(S^{\mathrm{op}})^{-1}])^{\mathrm{op}}$ for two-sided denominator sets (`IsDenominatorSet.leftRightEquiv`).
3. **Left and Two-Sided Ideal Extension and Quotient Isomorphisms**: Extension of left ideals (`OreLocalization.mapLeftIdeal`) and two-sided ideals (`OreLocalization.mapTwoSidedIdeal`) to $R[S^{-1}]$, contraction identities, finite intersection distributivity, product compatibility, the $R[S^{-1}]$-linear module quotient isomorphism $(R[S^{-1}] \mathbin{/\!/} S^{-1} L) \simeq_{R[S^{-1}]} (R \mathbin{/\!/} L)[S^{-1}]$ (`OreLocalization.quotientMapLeftIdealLinearEquiv`), and the ring quotient isomorphism $(R[S^{-1}] \mathbin{/\!/} S^{-1} I) \simeq+* (R \mathbin{/\!/} I)[\bar{S}^{-1}]$ (`OreLocalization.quotientMapTwoSidedIdealEquiv`), together with concrete witnesses on $\mathbb{Z}/6\mathbb{Z}$ and $M_2(\mathbb{Z})$.

**Main declarations**

- `OreLocalization.IsLeftOreSet`, `OreLocalization.IsRightOreSet`, `OreLocalization.IsTwoSidedOreSet`, `OreLocalization.isTwoSidedOreSet_of_forall_isNormalElement`, `OreLocalization.leftAssocIdeal_ne_top`, `OreLocalization.disjoint_leftAssocIdeal`, `OreLocalization.IsLeftDenominatorSet.leftAssocIdeal_eq_bot_iff_isRegularSubmonoid`, `OreLocalization.isLeftDenominatorSet_of_isRegularSubmonoid_and_satisfiesLeftOre`.
- `OreLocalization.IsLeftOreSet.map_quotient`, `OreLocalization.IsLeftDenominatorSet.map_quotient_leftAssocIdeal_isRegularSubmonoid`, `OreLocalization.IsLeftDenominatorSet.map_quotient_leftAssocIdeal_isLeftDenominatorSet`, `OreLocalization.IsLeftDenominatorSet.quotientEquiv`, `OreLocalization.IsDenominatorSet.leftRightEquiv`.
- `OreLocalization.mapLeftIdeal`, `OreLocalization.mem_mapLeftIdeal_iff`, `OreLocalization.mapLeftIdeal_comap`, `OreLocalization.mem_comap_mapLeftIdeal_iff`, `OreLocalization.mapLeftIdeal_eq_top_iff_not_disjoint`, `OreLocalization.mapLeftIdeal_biInf`, `OreLocalization.mapLeftIdeal_isTwoSided_iff`.
- `OreLocalization.mapTwoSidedIdeal`, `OreLocalization.mem_mapTwoSidedIdeal_iff`, `OreLocalization.mapTwoSidedIdeal_comap`, `OreLocalization.mapTwoSidedIdeal_mul`.
- `OreLocalization.quotientMapLeftIdealLinearEquiv`, `OreLocalization.quotientMapTwoSidedIdealEquiv`.
- `OreLocalization.isDenominatorSet_powers_two_zmod6`, `OreLocalization.leftAssocIdeal_powers_two_zmod6_eq_span_three`, `OreLocalization.mapLeftIdeal_span_two_matrix_int_isTwoSided_ne_top`.

**Literature-linked results**

- *theorem, exact match* — Proves opposite duality of Ore sets, that submonoids of normal elements are two-sided Ore, regular left Ore sets are left denominator sets with trivial torsion ideal, and computes the torsion ideal (3) for powers of 2 in ZMod 6. (6 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Residual Right Ideals, Subring Contraction–Extension, and Right-Module Base Change

`PaperLib.RingTheory.OreLocalization.IntermediateOverring.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/IntermediateOverring/BaseChange.lean) · 52 public theorems · 11 definitions · 559 lines

This module develops the residual right ideal API (`residualRightIdeal`), contraction and extension of right ideals along the canonical inclusion `subringInclusion` into an intermediate subring $T \le Q(R)$ (`comapSubringRightIdeal`, `mapSubringRightIdeal`) with their Galois adjunction and conductor-ideal compatibility, and the right-module tensor product `RightModuleTensorProduct` along ring homomorphisms together with its quotient base-change isomorphisms (`quotientTensorEquivQuotientSpan`, `quotientTensorSubringEquivQuotientMap`).

**Main declarations**

- `residualRightIdeal`, `ker_mkQ_comp_mulLeft`, `eq_top_iff_mem_of_residualRightIdeal`: residual right ideals $(A :_r b)$ and their lattice and kernel characterizations.
- `subringInclusion`, `comapSubringRightIdeal`, `mapSubringRightIdeal`, `mapSubringRightIdeal_le_iff_le_comapSubringRightIdeal`, `subringInclusion_mem_mapSubringRightIdeal_of_residual_eq_top`, `mul_mem_subring_of_mem_mapSubringRightIdeal_of_le_conductorRightIdeal`, `mem_subring_of_mapSubringRightIdeal_conductorRightIdeal_eq_top`: canonical inclusion $R \to T$, contraction/extension of right ideals with Galois adjunction, residual extension, and conductor membership criteria.
- `tensorRelSubmodule`, `RightModuleTensorProduct`, `RightModuleTensorProduct.tmul`, `RightModuleTensorProduct.lift`, `RightModuleTensorProduct.map`, `quotientTensorEquivQuotientSpan`, `nontrivial_rightModuleTensorProduct_int`, `quotientTensorSubringEquivQuotientMap`: right-module tensor products and quotient base change.

**Literature-linked results**

- *theorem, exact match* — Proves the Galois connection between mapSubringRightIdeal and comapSubringRightIdeal and characterizes membership in T via extension of conductor right ideals. (4 declarations; Goodearl 1974)

**Sources**: [Goodearl 1974](https://doi.org/10.2140/pjm.1974.53.137), *Localization and splitting in hereditary noetherian prime rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Intermediate Overrings, Conductor Dominance, Dual Bases, and HNP Inheritance

`PaperLib.RingTheory.OreLocalization.IntermediateOverring.HNP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/IntermediateOverring/HNP.lean) · 27 public theorems · 5 definitions · 469 lines

This module develops Goodearl's conductor dominance and dual-basis theory for right hereditary, right Noetherian Ore domains inside their Goldie division ring `GoldieQuotient`, and proves that every intermediate subring $T \le Q(R)$ containing $\iota(R)$ is an HNP left Ore domain with `GoldieQuotient T ≃+* GoldieQuotient R`.

**Main declarations**

- `projective_supMulRightSubmodule`, `apply_eq_mul_of_mem_supMulRightSubmodule`, `exists_eq_mul_add_of_conductorRightIdeal_le`, `mem_subring_of_conductorRightIdeal_le`, `exists_dualBasis_conductorRightIdeal`: projectivity of $\iota(R) + t \iota(R)$, conductor dominance, and dual bases in `GoldieQuotient R`.
- `mapSubringRightIdeal_conductorRightIdeal`, `exists_dualBasis_sum_of_mem_subring`, `mapSubringRightIdeal_comapSubringRightIdeal`, `comapSubringRightIdealOrderEmbedding`: conductor extension, dual-basis decomposition in $T$, and the right-ideal contraction order embedding.
- `isRightNoetherianRing_of_range_subset`, `isRightHereditaryRing_of_range_subset`, `isHNPRing_of_range_subset`, `isLeftOreDomain_of_range_subset`, `oreSetSubringGoldieQuotient`, `goldieQuotientSubringEquiv`: HNP and left Ore domain inheritance on $T$ and $Q(T) \simeq+* Q(R)$.

**Literature-linked results**

- *theorem, exact match* — Proves projectivity of R + q R, dual-basis decomposition of conductor right ideals, (J ∩ R) T = J for every right ideal J of T, and deduces that every intermediate overring T is right Noetherian, right hereditary, HNP, and left Ore with quotient ring Q(R). (9 declarations; Goodearl 1974)

**Sources**: [Goodearl 1974](https://doi.org/10.2140/pjm.1974.53.137), *Localization and splitting in hereditary noetherian prime rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Largest Regular Ore Submonoids, Largest Quotient Rings, and Associated Denominator Sets

`PaperLib.RingTheory.OreLocalization.LargestQuotientRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/LargestQuotientRing.lean) · 67 public theorems · 16 definitions · 1,255 lines

Every associative unital ring $R$ admits a unique largest regular left Ore submonoid $S_l(R)$, largest regular right Ore submonoid $S_r(R)$, and largest regular two-sided Ore submonoid $S_{l,r}(R)$, together with the corresponding largest left, right, and two-sided quotient rings $Q_l(R) := R[S_l(R)^{-1}]$, $Q_r(R) := (R^{\mathrm{op}}[S_l(R^{\mathrm{op}})^{-1}])^{\mathrm{op}}$, and $Q(R) := R[S_{l,r}(R)^{-1}]$ (V. V. Bavula, *The largest left quotient ring of a ring*, Comm. Algebra 44 (2016), 3219–3261).

**Main declarations**

- `OreLocalization.largestLeftOreSubmonoid`, `OreLocalization.largestRightOreSubmonoid`, `OreLocalization.largestTwoSidedOreSubmonoid`, `OreLocalization.isGreatest_largestLeftOreSubmonoid`, `OreLocalization.isGreatest_largestRightOreSubmonoid`, `OreLocalization.isGreatest_largestTwoSidedOreSubmonoid`.
- `OreLocalization.LargestLeftQuotientRing`, `OreLocalization.largestLeftQuotientRingHom`, `OreLocalization.LargestRightQuotientRing`, `OreLocalization.largestRightQuotientRingHom`, `OreLocalization.LargestTwoSidedQuotientRing`, `OreLocalization.largestTwoSidedQuotientRingHom`, `OreLocalization.largestTwoSidedQuotientRingLeftRightEquiv`.
- `OreLocalization.largestLeftOreSubmonoid_largestLeftQuotientRing`, `OreLocalization.isUnit_largestLeftQuotientRingHom_iff`, `OreLocalization.isUnit_largestLeftQuotientRing_iff`, `OreLocalization.subgroupClosure_range_unitMonoidHom_largestLeftQuotientRing`, `OreLocalization.largestLeftQuotientRingIdempotentEquiv`.
- `OreLocalization.largestLeftOreSubmonoid_eq_nonZeroDivisors_of_isSemisimpleRing`, `OreLocalization.isSemisimpleRing_largestLeftQuotientRing_tfae`, `OreLocalization.largestLeftQuotientRingEquivGoldieQuotient`.
- `OreLocalization.IsLeftAssIdeal`, `OreLocalization.largestAssocLeftOreSubmonoid`, `OreLocalization.IsLeftAssIdeal.isGreatest_largestAssocLeftOreSubmonoid`, `OreLocalization.LargestAssocLeftQuotientRing`, `OreLocalization.largestAssocLeftQuotientRingEquiv`.

**Literature-linked results**

- *theorem, exact match* — Proves that largestLeftOreSubmonoid, largestRightOreSubmonoid, and largestTwoSidedOreSubmonoid are greatest among regular Ore submonoids, proves injectivity into Q_l(R), and verifies coincidence with classical Goldie quotients on ℤ and M₂(ℤ) plus an associated ideal witness in ZMod 6. (7 declarations; Bavula 2015)

**Sources**: [Bavula 2015](https://doi.org/10.1142/s0219498816501656), *Left localizations of left Artinian rings*; [Goldie 1960](https://doi.org/10.1112/plms/s3-10.1.201), *Semi-Prime Rings with Maximum Condition*


### Left Ore Domains and the Goldie Division Ring of Fractions

`PaperLib.RingTheory.OreLocalization.LeftOreDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/LeftOreDomain.lean) · 66 public theorems · 6 definitions · 816 lines

This module develops the theory of left Ore domains (`IsLeftOreDomain`), their module-theoretic and lattice-theoretic characterizations via Goldie uniform dimension and uniform left regular modules, Goldie's left Ore theorem for left Noetherian domains, preservation of the left Ore domain property under denominator-clearing extensions and Ore localizations, canonical `OreLocalization.OreSet` structures on the regular submonoid $R^0$, and the classical left quotient ring (`GoldieQuotient`), specializing on left Ore domains to the Goldie division ring of fractions.

**Main declarations**

- `IsLeftOreDomain`, `isLeftOreDomain_def`, `isLeftOreDomain_iff`, `isLeftOreDomain_tfae`: left Ore domain predicate and six-way characterization via principal left ideals, `Module.IsUniform`, `Ring.leftUniformDim`, and `Module.HasFiniteGoldieDim`.
- `Ring.leftUniformDim_eq_one_or_top`, `IsNoetherianRing.isLeftOreDomain`: uniform dimension dichotomy $\mathrm{ludim}(R) \in \{1, \top\}$ and Goldie's left Ore theorem.
- `IsLeftOreDomain.of_exists_mul_mem_range`, `OreLocalization.oreDiv_eq_zero_iff`, `OreLocalization.isLeftOreDomain`, `Int.instIsLeftOreDomain`, `not_isLeftOreDomain_monoidAlgebra_freeMonoid_bool`, `not_isLeftOreDomain_freeAlgebra_bool`: denominator-clearing extensions, Ore localizations, and concrete positive/negative witnesses.
- `Submodule.spanRange`, `OreLocalization.exists_ore_of_sum_range`, `IsLeftOreDomain.oreSetNonZeroDivisors`, `oreSetOfIsNoetherianDomain`, `oreSetOpOfIsRightNoetherianDomain`: ascending span chains, right-cancellation descent, and canonical `OreLocalization.OreSet` structures on $R^0$ and $(R^{\mathrm{op}})^0$.
- `GoldieQuotient`, `GoldieQuotient.isLeftOreLocalization_numeratorRingHom`, `GoldieQuotient.numeratorRingHom_injective`, `GoldieQuotient.numeratorRingHom_mul_oreDiv`, `GoldieQuotient.oreDiv_eq_zero_iff`, `GoldieQuotient.oreDiv_one_eq_zero_iff`, `GoldieQuotient.numeratorRingHom_coe_ne_zero`, `GoldieQuotient.leftUniformDim_eq_one`: classical left quotient ring $Q(R) = R[(R^0)^{-1}]$, fraction cancellation, division ring structure, uniformity, and center properties.

**Literature-linked results**

- *theorem, exact match* — Proves a domain is left Ore iff it is uniform as a left module iff it has left uniform dimension 1 iff it has finite Goldie dimension (establishing the 1-or-∞ dichotomy) and proves Goldie's theorem that every left Noetherian domain is a left Ore domain. (6 declarations; Goodearl & Warfield 2004)

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Goldie 1960](https://doi.org/10.1112/plms/s3-10.1.201), *Semi-Prime Rings with Maximum Condition*


### Annihilator Ideals, Galois Connection Duality, and Ascending Chain Conditions

`PaperLib.RingTheory.OreLocalization.NonsingularModule.Annihilator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/NonsingularModule/Annihilator.lean) · 39 public theorems · 6 definitions · 509 lines

Building on the canonical subset annihilators `Ring.leftAnnihilator` and `Ring.rightAnnihilator` and their antitone Galois connection from `PaperLib.RingTheory.QuasiFrobenius.Annihilator`, this module develops left and right annihilator ideals (`IsLeftAnnihilatorIdeal`, `IsRightAnnihilatorIdeal`), double-annihilator characterizations, the order-reversing bijection between left and right annihilator ideals (`leftRightAnnihilatorIdealOrderIso`), opposite-ring duality (`rightAnnihilatorIdealOpOrderIso`), ascending chain conditions (`HasLeftAnnihilatorACC`, `HasRightAnnihilatorACC`), Noetherian and domain specializations, and concrete witnesses on $\mathbb{Z}$, $\mathbb{Z}/4\mathbb{Z}$, and $\prod_{n \in \mathbb{N}} \mathbb{Z}/2\mathbb{Z}$.

**Main declarations**

- `IsLeftAnnihilatorIdeal`, `IsRightAnnihilatorIdeal`, `HasLeftAnnihilatorACC`, `HasRightAnnihilatorACC`: left and right annihilator ideal predicates (defined via `Ring.leftAnnihilator` and `Ring.rightAnnihilator` from `PaperLib.RingTheory.QuasiFrobenius.Annihilator`) and ascending chain conditions (`_def` and `@[simp, grind =]` characterization APIs).
- `isLeftAnnihilatorIdeal_iff_eq_leftAnnihilator_rightAnnihilator`, `isRightAnnihilatorIdeal_iff_eq_rightAnnihilator_leftAnnihilator`, `leftRightAnnihilatorIdealOrderIso`, `rightAnnihilatorIdealOpOrderIso`, `hasLeftAnnihilatorACC_iff_wellFoundedLT_right`, `hasRightAnnihilatorACC_iff_wellFoundedLT_left`, `hasRightAnnihilatorACC_iff_hasLeftAnnihilatorACC_mulOpposite`, `hasLeftAnnihilatorACC_op_op_iff`: double-annihilator characterizations, order-reversing bijection between left and right annihilator ideals, chain-condition duality, and `MulOpposite` invariance.
- `hasLeftAnnihilatorACC_of_isNoetherianRing`, `hasRightAnnihilatorACC_of_isNoetherian_mulOpposite`, `hasRightAnnihilatorACC_of_isNoetherianRing_mulOpposite`, `isLeftAnnihilatorIdeal_iff_eq_bot_or_eq_top`, `isRightAnnihilatorIdeal_iff_eq_bot_or_eq_top`, `hasLeftAnnihilatorACC_of_isDomain`, `hasRightAnnihilatorACC_of_isDomain`, `not_hasLeftAnnihilatorACC_pi_nat_zmod_two`, `not_hasRightAnnihilatorACC_pi_nat_zmod_two`: Noetherian and domain examples together with concrete witnesses on `ℤ`, `ZMod 4`, and `ℕ → ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Proves double-annihilator closure criteria, equivalence of left annihilator ACC with right annihilator DCC, Noetherian and domain implications, and failure on ℕ → F₂. (6 declarations; Lam 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Singular Submodules, Nonsingular Modules, and Johnson's Nonsingularity Theorem

`PaperLib.RingTheory.OreLocalization.NonsingularModule.Singular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/NonsingularModule/Singular.lean) · 41 public theorems · 4 definitions · 464 lines

This module develops singular submodules and nonsingular modules and rings over semirings and rings built directly on `Ideal.torsionOf`, `TauCeti.IsEssential`, and `TauCeti.IsInjectiveEnvelope`, two-sidedness of the left singular ideal, closure under submodules, products, direct sums, essential monomorphisms, and injective envelopes, and Johnson's nonsingularity theorem for semiprime rings satisfying the ascending chain condition on annihilator ideals.

**Main declarations**

- `Module.singularSubmodule`, `Module.IsNonsingular`, `Ring.IsLeftNonsingular`, `Ring.IsRightNonsingular`, `Module.instIsTwoSidedSingularSubmoduleSelf`: singular submodules and nonsingular modules/rings, two-sidedness of the left singular ideal $Z({}_R R)$, closure under submodules, `LinearEquiv`, products `∀ i, P i`, direct sums `Π₀ i, P i`, `MulOpposite`, essential monomorphisms (`TauCeti.IsEssential.isNonsingular_iff_of_injective`), and injective envelopes (`TauCeti.IsInjectiveEnvelope.isNonsingular_iff`, `Module.isNonsingular_iff_exists_isInjectiveEnvelope`).
- `IsSemiprimeRing.isLeftNonsingular_of_hasLeftAnnihilatorACC`, `IsSemiprimeRing.isRightNonsingular_of_hasRightAnnihilatorACC`, `Ring.isLeftNonsingular_of_isDomain`, `Ring.isRightNonsingular_of_isDomain`, `Module.isNonsingular_int_rat`, `Ring.not_isLeftNonsingular_zmod_four`, `Ring.not_isRightNonsingular_zmod_four`: Johnson's nonsingularity theorem, domain specializations, and `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves closure of nonsingular modules under products, direct sums, essential extensions, and injective envelopes, proves every semiprime ring with left/right annihilator ACC is left/right nonsingular, and shows ZMod 4 is not nonsingular. (7 declarations; Lam 1999)

**Sources**: [Johnson 1951](https://doi.org/10.1090/s0002-9939-1951-0045695-9), *The Extended Centralizer of a Ring Over a Module*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Prime and Semiprime Ring Invariance, Normal Elements, and Height-One Prime Ideals

`PaperLib.RingTheory.OreLocalization.NormalElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/NormalElement.lean) · 70 public theorems · 2 definitions · 734 lines

Building on `IsPrimeRing`, `IsSemiprimeRing`, `TwoSidedIdeal.IsPrime`, and `TwoSidedIdeal.IsCompletelyPrime` (and their commutative and quotient characterizations) imported from `PaperLib.RingTheory.TwoSidedIdeal.Prime`, this module develops:

- Opposite-ring, ring-equivalence, and commutative-domain characterizations of `IsPrimeRing` and `IsSemiprimeRing`, together with concrete commutative and noncommutative witnesses over `ℤ`, `ZMod 4`, and `Matrix (Fin 2) (Fin 2) ℤ`.
- Normal elements in multiplicative types and associative rings (`Ring.IsNormalElement`), closure under `0`, `1`, `*`, and `Submonoid.closure`, and concrete normal/non-normal matrix witnesses.
- Height-one prime two-sided ideals (`TwoSidedIdeal.IsHeightOnePrime`) and their prime-ring characterization, principal two-sided ideal membership for normal elements, normal prime avoidance on `Submonoid.closure`, and concrete prime and height-one prime witnesses over `ℤ`, `ZMod 4`, and `Matrix (Fin 2) (Fin 2) ℤ`.

**Main declarations**

- `IsPrimeRing.eq_zero_or_eq_zero`, `IsSemiprimeRing.eq_zero_of_forall_mul_self`, `IsPrimeRing.instIsPrimeRingOfIsDomain`, `isPrimeRing_of_isDomain`, `isSemiprimeRing_of_isDomain`, `isPrimeRing_iff_isDomain`, `isPrimeRing_mulOpposite_iff`, `isSemiprimeRing_mulOpposite_iff`, `RingEquiv.isPrimeRing_iff`, `RingEquiv.isSemiprimeRing_iff`, `isPrimeRing_matrix_int`, `not_isPrimeRing_zmod_four`, and `not_isSemiprimeRing_zmod_four`: supplementary API and witnesses for `IsPrimeRing` and `IsSemiprimeRing` (defined in `PaperLib.RingTheory.TwoSidedIdeal.Prime`).
- `Ring.IsNormalElement`: an element $z \in R$ satisfying $z R = R z$, with closure under `0`, `1`, `*`, and `Submonoid.closure`, scalar matrix witness `Ring.isNormalElement_two_smul_one_matrix`, and non-normal projection witness `Ring.not_isNormalElement_inl_comp_fst`.
- `TwoSidedIdeal.IsHeightOnePrime`: height-one prime two-sided ideals in associative rings, with `TwoSidedIdeal.mem_span_singleton_iff_exists_mul_right`, `TwoSidedIdeal.asIdeal_eq_top_iff`, `TwoSidedIdeal.ringCon_mk'_eq_zero_iff`, and `TwoSidedIdeal.noZeroDivisors_quotient_of_isCompletelyPrime`.
- `TwoSidedIdeal.mem_or_mem_of_isNormalElement_of_mul_mem`, `TwoSidedIdeal.exists_mem_of_mem_submonoid_closure_of_isPrime`: normal prime avoidance on `Submonoid.closure`.
- `TwoSidedIdeal.isHeightOnePrime_iff_of_isPrimeRing`, `TwoSidedIdeal.isPrime_span_two_smul_one_matrix`, `TwoSidedIdeal.not_isCompletelyPrime_span_two_smul_one_matrix`, `TwoSidedIdeal.isHeightOnePrime_span_natPrime`, `TwoSidedIdeal.not_isHeightOnePrime_span_two_zmod4`: prime-ring characterization and concrete witnesses over `Matrix (Fin 2) (Fin 2) ℤ`, `ℤ`, and `ZMod 4`.

**Literature-linked results**

- *theorem, exact match* — Proves opposite invariance and commutative-domain equivalence of prime rings, multiplicative closure of normal elements, and exhibits 2 M₂(ℤ) as a prime two-sided ideal that is not completely prime. (6 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Localization in Non-Artinian Two-Sided Hereditary Noetherian Prime Rings

`PaperLib.RingTheory.OreLocalization.PrimeHNP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/PrimeHNP.lean) · 96 public theorems · 19 definitions · 1,499 lines

This module generalizes Goodearl's localization theorem inside `GoldieQuotient R` from HNP domains to arbitrary non-Artinian two-sided hereditary Noetherian prime (HNP) rings `OreLocalization.IsTwoSidedHNPRing R`, proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTwoSidedHNPRing`, `isTwoSidedHNPRing_def`, `isTwoSidedHNPRing_iff`, `IsTwoSidedHNPRing.isRightHereditaryRing`, `IsTwoSidedHNPRing.isRightHereditaryRing_op`, `IsTwoSidedHNPRing.isHereditary`, `IsTwoSidedHNPRing.isNoetherianRing`, `IsTwoSidedHNPRing.isRightNoetherianRing`, `IsTwoSidedHNPRing.isPrimeRing`, `IsTwoSidedHNPRing.toIsHNPRing`, `IsTwoSidedHNPRing.isLeftGoldieRing`, `IsTwoSidedHNPRing.isRightGoldieRing`, `isTwoSidedHNPRing`, `isTwoSidedHNPRing_iff`, `IsTwoSidedHNPRing.mulOpposite`, `isTwoSidedHNPRing_mulOpposite_iff`, `isTwoSidedHNPRing_of_divisionRing`, `isTwoSidedHNPRing_of_isDedekindDomain`, `isTwoSidedHNPRing_of_isPrincipalIdealRing`, `isTwoSidedHNPRing_int`, `not_isTwoSidedHNPRing_zmod_four`, `mulOppositeRingEquiv`, `mulOppositeRingEquiv_apply`, `mulOppositeRingEquiv_symm_apply`, `isNoetherianRing`, `isRightNoetherianRing`, `isHereditary`, `isRightHereditaryRing`, `isTwoSidedHNPRing`, `isEssential_of_ne_bot_twoSided`, `isEssential_right_iff_exists_mem_nonZeroDivisors`, `isUnit_of_mem_nonZeroDivisorsRight_of_isArtinianRing`, `IsTwoSidedHNPRing.isArtinianRing_of_isArtinian_op`, `IsTwoSidedHNPRing.isEssential_maximalRightIdeal`, `dualQuotientElemRegular`, `dualQuotientElemRegular_def`, `rightHom_eq_mul_dualQuotientElemRegular`, `le_conductorRightIdeal_dualQuotientElemRegular`, `mem_of_forall_mem_conductorRightIdeal_dualQuotientElemRegular`, `dualLeftIdealRegular` …

**Literature-linked results**

- *theorem, exact match* — Proves Dedekind domains and matrix rings M_n(R) over two-sided HNP rings are two-sided HNP, proves regular-element characterization of essential right ideals, and verifies that M₂(ℤ) is a non-Artinian two-sided HNP ring. (6 declarations; Goodearl 1974)

**Sources**: [Goodearl 1974](https://doi.org/10.2140/pjm.1974.53.137), *Localization and splitting in hereditary noetherian prime rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Gabriel Modules and Rings of Quotients

`PaperLib.RingTheory.OreLocalization.QuotientModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/QuotientModule.lean) · 35 public theorems · 31 definitions · 1,250 lines

This file constructs the direct limit $M_{\mathscr{L}} = \varinjlim_{I \in \mathscr{L}} \mathrm{Hom}_R(I, M)$ and the module of quotients $Q_\kappa(M) = (M / \kappa(M))_{\mathscr{L}}$ associated with a Gabriel topology $\mathscr{L}$ on a ring $R$. It establishes the ring structure on $R_{\mathscr{L}}$ and $Q_\kappa(R)$, the corresponding module and scalar-tower structures on $M_{\mathscr{L}}$ and $Q_\kappa(M)$, functoriality, the $\kappa$-closedness of $Q_\kappa(M)$, Goldman's characterization of $\kappa$-closed modules, and the canonical $R$-linear isomorphism $Q_S(M) \simeq_R S^{-1} M$ for any left Ore set $S \subseteq R$. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TorsionTheory.FilterPair`, `TorsionTheory.FilterQuotient`: pairs `(I, f)` with `I ∈ 𝓛` and `f : I →ₗ[R] M`, and their direct limit $M_{\mathscr{L}}$.
- `TorsionTheory.toFilterQuotientRingHom`, `TorsionTheory.toFilterQuotient`, `TorsionTheory.FilterQuotient.map`: canonical homomorphisms $\varphi_R : R \to R_{\mathscr{L}}$ and $\varphi_M : M \to M_{\mathscr{L}}$, and functoriality of $M_{\mathscr{L}}$.
- `TorsionTheory.QuotientModule`, `TorsionTheory.toQuotientModule`, `TorsionTheory.toQuotientModuleRingHom`, `TorsionTheory.QuotientModule.map`: the module of quotients $Q_\kappa(M)$, the ring of quotients $Q_\kappa(R)$, their module and scalar-tower structures, and functoriality.
- `TorsionTheory.QuotientModule.equivOfIsTorsionFree`, `TorsionTheory.equivQuotientModuleOfIsKappaClosed`, `TorsionTheory.oreQuotientEquiv`: canonical $R$-linear isomorphisms $Q_\kappa(M) \simeq_R M_{\mathscr{L}}$ for torsion-free $M$, $M \simeq_R Q_\kappa(M)$ for $\kappa$-closed $M$, and $Q_S(M) \simeq_R S^{-1} M$ for a left Ore set $S \subseteq R$.

**Main results**

- `TorsionTheory.ker_toFilterQuotient`, `TorsionTheory.isTorsion_coker_toFilterQuotient`, `TorsionTheory.isKappaClosed_filterQuotient_of_isTorsionFree`: kernel, torsion cokernel, and $\kappa$-closedness of $M_{\mathscr{L}}$ when $M$ is $\mathscr{L}$-torsion-free.
- `TorsionTheory.ker_toQuotientModule`, `TorsionTheory.isTorsion_coker_toQuotientModule`, `TorsionTheory.isKappaClosed_quotientModule`: kernel, torsion cokernel, and $\kappa$-closedness of $Q_\kappa(M)$.
- `TorsionTheory.bijective_of_isKappaClosed_of_isTorsion_coker`, `TorsionTheory.bijective_toQuotientModule_iff`: Goldman's characterization of $\kappa$-closed modules.
- `TorsionTheory.oreQuotientEquiv_toQuotientModule`: compatibility of $Q_S(M) \simeq_R S^{-1} M$ with the canonical localization maps.

**Literature-linked results**

- *theorem, exact match* — Proves that ker(M → Q_κ(M)) equals the torsion submodule, coker(M → Q_κ(M)) is torsion, Q_κ(M) is κ-closed (torsion-free and κ-injective), and M → Q_κ(M) is bijective iff M is κ-closed. (7 declarations; Goldman 1969)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Goldman 1969](https://doi.org/10.1016/0021-8693(69)90004-0), *Rings and modules of quotients*


### Right Ore Monoids and Localization Groups of Fractions

`PaperLib.RingTheory.OreLocalization.RightOreMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/RightOreMonoid.lean) · 60 public theorems · 20 definitions · 824 lines

This module develops the right Ore condition on monoids (`Monoid.HasRightOreProperty`), left-cancellative right Ore monoids (`Monoid.IsRightOreMonoid`), their equivalence with left `OreLocalization.OreSet` structures on the top submonoid of the multiplicative opposite $M^{\mathrm{op}}$, the right Ore equivalence relation (`OreGroup.rel`) and its characterization via elementary right-scaling steps (`OreGroup.stepRel`), the Ore localization group (`OreGroup`), its universal mapping property (`OreGroup.lift`), and its canonical multiplicative isomorphism with $\bigl((M^{\mathrm{op}})[(M^{\mathrm{op}})^{-1}]\bigr)^{\mathrm{op}}$ (`OreGroup.mulEquivOreLocalization`).

**Main declarations**

- `Monoid.HasRightOreProperty`, `Monoid.IsRightOreMonoid`, `Monoid.IsRightOreMonoid.oreSetTopMulOpposite`, `Monoid.isRightOreMonoid_iff_nonempty_oreSetTopMulOpposite`: right Ore common-multiple property, left-cancellative right Ore monoids, and the equivalence with a left `OreLocalization.OreSet` structure on $\top \le M^{\mathrm{op}}$.
- `OreGroup.stepRel`, `OreGroup.relFun`, `OreGroup.rel`, `OreGroup.rel_iff_eqvGen_stepRel`: elementary right-scaling steps and the right Ore equivalence relation on $M \times M$.
- `OreGroup`, `OreGroup.mk`, `OreGroup.comp`, `OreGroup.instGroup`: the Ore localization group of right fractions $M \times M / {\sim}$ and its group structure.
- `OreGroup.of`, `OreGroup.injective_of_iff`, `OreGroup.liftHom`, `OreGroup.lift`, `OreGroup.mulEquivOreLocalization`: canonical homomorphism $\iota : M \to^* \mathrm{OreGroup}(M)$, its right-cancellativity injectivity criterion, the universal bijection on group homomorphisms, and the canonical group isomorphism with $\bigl((M^{\mathrm{op}})[(M^{\mathrm{op}})^{-1}]\bigr)^{\mathrm{op}}$.

**Literature-linked results**

- *theorem, exact match* — Characterizes right Ore monoids via opposite OreSet structures, proves the quotient relation coincides with EqvGen stepRel, verifies positive ℕ and negative free-monoid examples, and verifies the OreLocalization isomorphism on generators. (5 declarations; Ore 1931)

**Sources**: [Ore 1931](https://doi.org/10.2307/1968245), *Linear Equations in Non-Commutative Fields*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Quasicommuting Elements and Self-Adjoint Ore Localizations

`PaperLib.RingTheory.OreLocalization.SelfAdjointSubmonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/SelfAdjointSubmonoid.lean) · 26 public theorems · 8 definitions · 453 lines

This module develops the theory of quasicommuting elements and left Ore sets of powers in associative semirings, together with self-adjoint multiplicative submonoids and the induced $*$-semiring and $*$-module structures on left Ore localizations $A[S^{-1}]$:

1. **Quasicommuting elements and left Ore sets of powers**:
- `OreLocalization.IsQuasicommutingVia`: elements $s \in A$ satisfying $s a = \alpha(a) s$ for all $a \in A$, iterated quasicommutation $s^n a = \alpha^{[n]}(a) s^n$ (`OreLocalization.IsQuasicommutingVia.pow_mul`), product closure (`OreLocalization.IsQuasicommutingVia.mul`), and two-sided regularity from left cancellativity under ring automorphisms (`OreLocalization.IsQuasicommutingVia.isRegular_of_isLeftRegular`).
- `OreLocalization.oreSetPowersOfQuasicommuting`: the left Ore set structure on $S_s = \{s^n \mid n \in \mathbb{N}\}$ for right-regular quasicommuting $s$, and injectivity of `OreLocalization.numeratorRingHom` when $s$ is two-sided regular (`OreLocalization.numeratorRingHom_injective_of_quasicommuting`).
2. **Self-adjoint submonoids and $*$-localization**:
- `OreLocalization.IsSelfAdjointSubmonoid`: multiplicative submonoids $S \subseteq A$ whose elements satisfy $s^* = s$, commutativity (`OreLocalization.IsSelfAdjointSubmonoid.mul_comm`), and closure of powers (`OreLocalization.IsSelfAdjointSubmonoid.powers`).
- `OreLocalization.starOfSelfAdjoint`: the unique $*$-involution on $A[S^{-1}]$ extending that of $A$ via $(a /_{\mathrm{o}} s)^* = (a^* /_{\mathrm{o}} 1)(1 /_{\mathrm{o}} s)$, the induced `StarRing` structure `OreLocalization.instStarRingOfSelfAdjoint`, uniqueness (`OreLocalization.starOfSelfAdjoint_unique`), and the `StarModule` structure `OreLocalization.instStarModuleOfSelfAdjoint` for central self-adjoint Ore submonoids.
3. **Non-vacuity and non-tautology witnesses**:
- Noncommutative `[Nontrivial]` positive and negative witnesses on $M_2(\mathbb{Z})$ under matrix transpose for `OreLocalization.IsQuasicommutingVia` and `OreLocalization.IsSelfAdjointSubmonoid`.

**Main declarations**

- `OreLocalization.IsQuasicommutingVia`, `OreLocalization.IsQuasicommutingVia.pow_mul`, `OreLocalization.IsQuasicommutingVia.isRegular_of_isLeftRegular`, `OreLocalization.IsQuasicommutingVia.mul`, `OreLocalization.oreSetPowersOfQuasicommuting`, `OreLocalization.numeratorRingHom_injective_of_quasicommuting`
- `OreLocalization.IsSelfAdjointSubmonoid`, `OreLocalization.IsSelfAdjointSubmonoid.mul_comm`, `OreLocalization.IsSelfAdjointSubmonoid.powers`, `OreLocalization.starOpRingHom`, `OreLocalization.starOpUnitsHom`, `OreLocalization.starOpRingHom_coe_eq_starOpUnitsHom`, `OreLocalization.starOfSelfAdjoint`, `OreLocalization.starOfSelfAdjoint_oreDiv`, `OreLocalization.starOfSelfAdjoint_involutive`, `OreLocalization.starOfSelfAdjoint_oreDiv_of_central`, `OreLocalization.instStarRingOfSelfAdjoint`, `OreLocalization.starOfSelfAdjoint_unique`, `OreLocalization.instStarModuleOfSelfAdjoint`

**Literature-linked results**

- *theorem, exact match* — Proves iterated power commutation, injectivity of localization at regular quasicommuting powers, the explicit star formula on fractions, involutivity, uniqueness of the extended involution, and StarModule compatibility. (6 declarations; Goodearl & Warfield 2004)

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Goldie's Theorems and Weak Injectivity of Nonsingular Modules

`PaperLib.RingTheory.OreLocalization.SemiprimeGoldie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/SemiprimeGoldie.lean) · 31 public theorems · 5 definitions · 895 lines

This module establishes Goldie's Left and Right Ore Theorems, Goldie's First Theorem (characterizing semiprime left Goldie rings as the orders in semisimple Artinian classical left quotient rings), Goldie's Second Theorem (characterizing prime left Goldie rings as the orders in simple Artinian matrix rings over division rings via the Wedderburn–Artin theorem), the unique `GoldieQuotient`-module structure on nonsingular Baer modules, and the López-Permouth–Rizvi–Yousif theorem proving weak injectivity of nonsingular modules over two-sided semiprime Goldie rings via `TauCeti.IsInjectiveEnvelope` and `TauCeti.exists_isInjectiveEnvelope`.

**Main declarations**

- `IsSemiprimeRing.satisfiesLeftOre_nonZeroDivisors`, `IsSemiprimeRing.satisfiesRightOre_nonZeroDivisors`, `IsSemiprimeRing.oreSetLeftGoldie`, `IsSemiprimeRing.isRightOreLocalization_goldieQuotient`: Goldie's Left and Right Ore Theorems.
- `IsSemiprimeRing.isSemisimpleRing_goldieQuotient`, `IsSemiprimeRing.isArtinianRing_goldieQuotient`, `isSemiprimeRing_and_isLeftGoldieRing_of_isLeftOreLocalization`, `isSemiprimeRing_and_isLeftGoldieRing_iff_exists_isLeftOreLocalization`: Goldie's First Theorem.
- `IsPrimeRing.isSimpleRing_and_isArtinianRing_goldieQuotient`, `isPrimeRing_and_isLeftGoldieRing_of_isLeftOreLocalization`, `isPrimeRing_and_isLeftGoldieRing_iff_exists_isLeftOreLocalization`, `IsPrimeRing.exists_ringEquiv_matrix_divisionRing_goldieQuotient`: Goldie's Second Theorem and Wedderburn–Artin matrix isomorphism $Q(R) \simeq+* M_n(D)$ ($n > 0$, `DivisionRing D`).
- `Module.IsNonsingular.bijective_smul_of_baer`, `Module.IsNonsingular.moduleGoldieQuotient`, `Module.IsNonsingular.numeratorRingHom_smul`, `Module.IsNonsingular.moduleGoldieQuotient_unique`: unique `GoldieQuotient`-module structure extending `Module R E` on nonsingular Baer modules.
- `Module.IsNonsingular.exists_aut_map_le_range_of_isInjectiveEnvelope`, `Module.IsNonsingular.exists_submodule_le_and_equiv_of_isInjectiveEnvelope`, `Module.IsNonsingular.exists_isInjectiveEnvelope_and_weaklyInjective`, `Module.IsNonsingular.exists_aut_op_map_le_range_of_isInjectiveEnvelope`, `Module.IsNonsingular.exists_submodule_op_le_and_equiv_of_isInjectiveEnvelope`, `Module.IsNonsingular.exists_isInjectiveEnvelope_op_and_weaklyInjective`: weak injectivity of nonsingular left and right modules over two-sided semiprime Goldie rings.

**Literature-linked results**

- *theorem, exact match* — Proves both directions of Goldie's theorem for semiprime and prime left Goldie rings, the Artin–Wedderburn isomorphism Q(R) ≃ M_n(D) for prime Goldie rings, and existence of weakly injective hulls for nonsingular modules. (9 declarations; Goldie 1960)

**Sources**: [Goldie 1960](https://doi.org/10.1112/plms/s3-10.1.201), *Semi-Prime Rings with Maximum Condition*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Semisimple Artinian Quotient Rings, Uniform Dimension, and Minimal Primes

`PaperLib.RingTheory.OreLocalization.SemisimpleQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/SemisimpleQuotient.lean) · 41 public theorems · 2 definitions · 936 lines

This module develops the uniform-dimension, composition-length, two-sided ideal block-splitting, and minimal-prime decomposition theory of semisimple Artinian quotient rings and semiprime left Goldie rings:

1. **Essential invariance, scalar restriction, and semisimple length**: `Module.uniformDim` is invariant under essential submodules, monotone under scalar restriction and subrings, bounded above by `Module.length`, and equal to `Module.length` on semisimple modules and rings.
2. **Left Ore localizations and localized left ideals**: left Ore localization at $R^0$ preserves the uniform dimension of every left ideal $L \le {}_R R$ and of $R$ itself, identifying the uniform dimension of left ideals in semiprime left Goldie rings with lengths in `GoldieQuotient R`.
3. **Two-sided ideal splitting and Wedderburn blocks**: surjective-pullback and product length additivity, the complemented splitting $Q \simeq+* (Q \⧸ K^{\complement}) \times (Q \⧸ K)$, and the Wedderburn–Artin decomposition into a finite product of simple Artinian rings.
4. **Minimal primes of semiprime left Goldie rings**: essentiality and regular elements in nonzero two-sided ideals of prime left Goldie rings, coordinate-kernel localization to each simple Artinian block, the finite pairwise-incomparable minimal-prime decomposition of any semiprime left Goldie ring, and its subring contraction companion.
5. **Concrete examples**: exact length and left uniform dimension computations on $\mathbb{Q} \times \mathbb{Q}$ and $\mathbb{Z} \times \mathbb{Z}$.

**Main declarations**

- `TauCeti.IsEssential.uniformDim_eq`, `Module.uniformDim_le_restrictScalars`, `Subring.uniformDim_le`, `Module.uniformDim_le_length`, `IsSemisimpleModule.uniformDim_eq_length`, `IsSemisimpleRing.leftUniformDim_eq_length`, `IsSemisimpleRing.leftUniformDim_lt_top`
- `OreLocalization.IsLeftOreLocalization.uniformDim_span_image_eq`, `OreLocalization.IsLeftOreLocalization.leftUniformDim_eq`, `GoldieQuotient.leftUniformDim_eq`, `IsSemiprimeRing.leftUniformDim_eq_length_goldieQuotient`, `IsSemiprimeRing.leftUniformDim_eq_goldieQuotient`, `IsSemiprimeRing.leftUniformDim_lt_top`, `IsSemiprimeRing.uniformDim_eq_length_span_goldieQuotient`
- `Module.length_compHom_eq_of_surjective`, `Module.length_prod_self`, `TwoSidedIdeal.length_self_eq_add_quotient`, `TwoSidedIdeal.ringEquivProdQuotientOfIsSemisimpleRing`, `TwoSidedIdeal.snd_ringEquivProdQuotientOfIsSemisimpleRing`, `TwoSidedIdeal.length_quotient_complOfIsSemisimple_eq`, `TwoSidedIdeal.length_self_eq_add_quotient_of_isSemisimpleRing`, `IsSemisimpleRing.exists_ringEquiv_pi_simpleArtinian`
- `IsPrimeRing.isEssential_asIdeal_of_ne_bot`, `IsPrimeRing.exists_mem_nonZeroDivisors_of_ne_bot`, `TwoSidedIdeal.kerLiftRingHom`, `OreLocalization.IsLeftOreLocalization.comp_ringEquiv`, `OreLocalization.IsLeftOreLocalization.iInf_ker_eval_eq_bot`, `OreLocalization.IsLeftOreLocalization.mk_mem_nonZeroDivisors_ker_eval`, `OreLocalization.IsLeftOreLocalization.isLeftOreLocalization_kerLift_eval`, `OreLocalization.IsLeftOreLocalization.isPrime_ker_eval`, `OreLocalization.IsLeftOreLocalization.isPrime_and_isLeftGoldie_quot_ker_eval`, `OreLocalization.IsLeftOreLocalization.eq_of_ker_eval_le`, `OreLocalization.IsLeftOreLocalization.exists_ker_eval_le_of_isPrime`, `IsSemiprimeRing.exists_finite_prime_quotient_decomposition`, `OreLocalization.IsLeftOreLocalization.comap_ker_eval_minimal_primes`
- `Module.length_rat_prod_rat`, `Ring.leftUniformDim_rat_prod_rat`, `Ring.leftUniformDim_int_prod_int`

**Literature-linked results**

- *theorem, exact match* — Proves uniform dimension is invariant under essential extensions, equals length for semisimple modules and for Q(R), decomposes semisimple rings into finitely many simple Artinian rings, and yields the finite minimal-prime quotient decomposition of semiprime Goldie rings. (8 declarations; Goodearl & Warfield 2004)

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Goldie 1960](https://doi.org/10.1112/plms/s3-10.1.201), *Semi-Prime Rings with Maximum Condition*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Skew Polynomial Rings and Skew Fields of Fractions

`PaperLib.RingTheory.OreLocalization.SkewFractionField.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/SkewFractionField/Basic.lean) · 46 public theorems · 21 definitions · 765 lines

Flags: 1 formalization caveat

Given an associative unital ring $R$ and a ring automorphism $\theta : R \simeq+* R$, the skew polynomial ring $\mathcal{R} = R[X; \theta]$ (with zero derivation) consists of left-coefficient polynomials $\sum_{i \ge 0} a_i X^i$ subject to the commutation law $X a = \theta(a) X$. When $R$ is a left and right Noetherian domain (in particular, any division ring or field), $\mathcal{R}$ is both a left and right Noetherian domain and hence a simultaneous left and right Ore domain, admitting a canonical Goldie division ring of fractions $\mathcal{Q} = R(X; \theta)$ together with a canonically isomorphic right fraction field.

**Main declarations**

- `PaperLib.RingEquiv.toIntAlgHom`, `PaperLib.RingEquiv.opSymm`: $\mathbb{Z}$-algebra endomorphism and opposite-ring inverse-twist automorphism attached to `θ : R ≃+* R`.
- `PaperLib.SkewPolynomialRing`: left-coefficient skew polynomial ring $R[X; \theta]$ realized as `TauCeti.OreExtension (PaperLib.RingEquiv.toIntAlgHom θ) 0`, with constants `PaperLib.SkewPolynomialRing.C`, indeterminate `PaperLib.SkewPolynomialRing.X`, commutation `PaperLib.SkewPolynomialRing.X_mul_C`, twisted Cauchy product formula `PaperLib.SkewPolynomialRing.coeff_mul`, Mathlib bridge `PaperLib.SkewPolynomialRing.equivMathlibSkewPolynomial`, opposite ring equivalence `PaperLib.SkewPolynomialRing.opRingEquiv`, left and right Noetherianity, domain structure, and left/right Ore conditions on regular elements.
- `PaperLib.SkewFractionField`: Goldie division ring of fractions $R(X; \theta) = \mathrm{GoldieQuotient}(R[X; \theta])$ with `DivisionRing` structure, canonical embeddings `PaperLib.SkewFractionField.ofPoly` and `PaperLib.SkewFractionField.ofCoeff`, indeterminate `PaperLib.SkewFractionField.D`, simultaneous left and right Ore localizations `PaperLib.SkewFractionField.isLeftOreLocalization_ofPoly` and `PaperLib.SkewFractionField.isRightOreLocalization_ofPoly`, and common left/right denominator clearing for vectors and matrices.
- `PaperLib.RightSkewFractionField`, `PaperLib.RightSkewFractionField.equivSkewFractionField`: canonical skew field of right fractions and its ring isomorphism onto `PaperLib.SkewFractionField R θ` fixing $R[X; \theta]$.
- `PaperLib.gf4FrobeniusEquiv`, `PaperLib.exists_noncomm_skewPolynomialRing`, `PaperLib.exists_noncomm_skewFractionField`: concrete non-vacuity witnesses over $\mathbb{F}_{2^2}$ with the Frobenius automorphism $a \mapsto a^2$.

**Sources**: [Cohn 1995](https://openalex.org/W1529220174), *Skew Fields: Theory of General Division Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Lam 1991](https://doi.org/10.1007/978-1-4684-0406-7), *A First Course in Noncommutative Rings*; [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*


### Skew Laurent Series Embeddings, Causality, and Hamming Weight

`PaperLib.RingTheory.OreLocalization.SkewFractionField.LaurentSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/SkewFractionField/LaurentSeries.lean) · 65 public theorems · 10 definitions · 799 lines

Given a division ring $D$ and a ring automorphism $\theta : D \simeq+* D$, the skew Laurent series ring $\mathcal{L} = D((X; \theta)) = \mathrm{PaperLib.SkewLaurentSeries}\, D\, \theta$ is a division ring via `PaperLib.SkewLaurentSeries.instDivisionRing` (from `PaperLib.RingTheory.PowerSeries.SkewPowerSeries.DivisionRing`).

**Main declarations**

- `PaperLib.SkewPolynomialRing.toLaurentSeries`, `PaperLib.SkewFractionField.toLaurentSeries`: canonical injective ring embeddings of $D[X; \theta]$ and $D(X; \theta)$ into `PaperLib.SkewLaurentSeries D θ`.
- `PaperLib.SkewLaurentSeries.IsCausal`, `PaperLib.SkewFractionField.IsCausal`, `PaperLib.SkewLaurentSeries.seqCoeff`, `PaperLib.SkewFractionField.seqCoeff`: causal series/fractions ($f_n = 0$ for $n < 0$), their $\mathbb{N}$-indexed coefficient sequences, the causal twisted Cauchy product formula `PaperLib.SkewLaurentSeries.seqCoeff_mul_of_isCausal`, and closure of causal units under inversion (`PaperLib.SkewLaurentSeries.isCausal_inv_of_coeff_one_ne_zero`, `PaperLib.SkewFractionField.isCausal_inv_of_coeff_zero_ne_zero`).
- `PaperLib.SkewLaurentSeries.hammingWeight`, `PaperLib.SkewFractionField.hammingWeight`: extended-natural Hamming weight in $\mathbb{N}_\infty$, subadditivity, finite weight of polynomials, and infinite weight of $(1 - \mathrm{ofCoeff}(a) D)^{-1}$ for $a \ne 0$.
- `PaperLib.RightSkewLaurentSeries`: opposite-ring realization $(D^{\mathrm{op}}((X; \theta^{\mathrm{op}})))^{\mathrm{op}}$ of right skew Laurent series as a `DivisionRing`.

**Sources**: [Cohn 1995](https://openalex.org/W1529220174), *Skew Fields: Theory of General Division Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Schneider & Venjakob 2010](https://doi.org/10.1353/ajm.0.0089), *Localizations and completions of skew power series rings*; [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*


### $\sigma$-Derivations, Skew Polynomial Basis, Universal Property, and Extensions

`PaperLib.RingTheory.OreLocalization.SkewPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/SkewPolynomial/Basic.lean) · 40 public theorems · 10 definitions · 648 lines

This module develops $\sigma$-derivations, the free left-module basis and universal mapping property of Mathlib's skew polynomial ring `SkewPolynomial R`, and general skew polynomial extension predicates, building directly on `TauCeti.SigmaDerivation` and `TauCeti.OreExtension.skewPolynomialEquiv`:

- `SkewPolynomial.IsSkewDerivation`, inner derivations `SkewPolynomial.innerSkewDerivation` ($r \mapsto \sigma(r) - r$) and `SkewPolynomial.adSkewDerivation` ($r \mapsto a r - \sigma(r) a$), non-centrality characterization `SkewPolynomial.adSkewDerivation_id_ne_zero_iff`, and bridge `TauCeti.SigmaDerivation.isSkewDerivation`.
- `SkewPolynomial.X_mul_C`, `SkewPolynomial.toFinsuppLinearEquiv`, `SkewPolynomial.leftBasis`, and `SkewPolynomial.lift` (`SkewPolynomial.lift_unique`).
- `SkewPolynomial.skewMonomialEval`, `SkewPolynomial.IsSkewPolynomialExtension` (`.IsDerivationType`, `.IsEndomorphismType`), the shifted-generator theorem `SkewPolynomial.isSkewPolynomialExtension_cRingHom_X_add_C`, and domain-authentic `[Nontrivial]` witnesses separating derivation type and endomorphism type on $\mathbb{Z} \times \mathbb{Z}$ and $M_2(\mathbb{Z})$.

**Main declarations**

- `SkewPolynomial.IsSkewDerivation`, `SkewPolynomial.innerSkewDerivation`, `SkewPolynomial.adSkewDerivation`, `SkewPolynomial.adSkewDerivation_id_ne_zero_iff`, `TauCeti.SigmaDerivation.isSkewDerivation`
- `SkewPolynomial.X_mul_C`, `SkewPolynomial.toFinsuppLinearEquiv`, `SkewPolynomial.leftBasis`, `SkewPolynomial.lift`, `SkewPolynomial.lift_unique`
- `SkewPolynomial.skewMonomialEval`, `SkewPolynomial.IsSkewPolynomialExtension`, `SkewPolynomial.IsSkewPolynomialExtension.IsDerivationType`, `SkewPolynomial.IsSkewPolynomialExtension.IsEndomorphismType`, `SkewPolynomial.isEndomorphismType_cRingHom_X`, `SkewPolynomial.isSkewPolynomialExtension_cRingHom_X`, `SkewPolynomial.bijective_skewMonomialEval_cRingHom_X_add_C`, `SkewPolynomial.isSkewPolynomialExtension_cRingHom_X_add_C`, `SkewPolynomial.isDerivationType_cRingHom_X_add_C`, `SkewPolynomial.adSkewDerivation_ne_zero_iff_of_eq_id`, `SkewPolynomial.exists_isEndomorphismType_and_not_isDerivationType_intProd`, `SkewPolynomial.exists_isDerivationType_and_not_isEndomorphismType_matrix`

**Literature-linked results**

- *theorem, exact match* — Proves X · C(r) = C(σ(r)) · X + C(δ(r)), uniqueness of universal lifts, abstract extension criteria, and explicit separating witnesses showing neither endomorphism type nor derivation type implies the other. (7 declarations; Goodearl & Warfield 2004)

**Sources**: [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Skew-Degree Filtration and the Skew-Unit Hilbert Basis Theorem

`PaperLib.RingTheory.OreLocalization.SkewPolynomial.HilbertBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/SkewPolynomial/HilbertBasis.lean) · 9 public theorems · 2 definitions · 419 lines

This module develops the skew-degree additive filtration and the skew-unit Hilbert basis criterion for left Noetherianity of twisted polynomial and skew-unit-spanned ring extensions:

- `SkewPolynomial.skewDegSubgroup`: the additive subgroup of $S$ generated by right $R$-multiples $x^k \iota(r)$ of degree $k < n$, together with shift and monotonicity APIs (`SkewPolynomial.pow_mul_iota_mem_skewDegSubgroup`, `SkewPolynomial.skewDegSubgroup_mono`, `SkewPolynomial.mul_mem_skewDegSubgroup_succ`, `SkewPolynomial.pow_mul_mem_skewDegSubgroup_add`).
- `SkewPolynomial.isNoetherianRing_of_skewUnitSpan`: if $R$ is left Noetherian, $\sigma : R \to R$ is surjective, $\iota(\sigma(r)) x = x \iota(r) + \iota(d)$ for all $r \in R$, and every element of $S$ enters `SkewPolynomial.skewDegSubgroup` after left multiplication by a unit of $S$, then $S$ is left Noetherian.
- `SkewPolynomial.isNoetherianRing_of_surjective_phi`: specialization to Mathlib's skew polynomial ring `SkewPolynomial R` when `SkewPolynomial.φ` is surjective.

**Main declarations**

- `SkewPolynomial.skewDegSubgroup`, `SkewPolynomial.skewDegSubgroup_def`, `SkewPolynomial.mem_skewDegSubgroup_iff`, `SkewPolynomial.skewDegSubgroup_zero`, `SkewPolynomial.pow_mul_iota_mem_skewDegSubgroup`, `SkewPolynomial.skewDegSubgroup_mono`, `SkewPolynomial.mul_mem_skewDegSubgroup_succ`, `SkewPolynomial.pow_mul_mem_skewDegSubgroup_add`
- `SkewPolynomial.isNoetherianRing_of_skewUnitSpan`, `SkewPolynomial.isNoetherianRing_of_surjective_phi`

**Literature-linked results**

- *theorem, exact match* — Proves monotonicity and multiplicative compatibility of the skew degree filtration and establishes the skew Hilbert basis theorem for left Noetherian coefficient rings with surjective σ. (4 declarations; Goodearl & Warfield 2004)

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Iterated Skew Polynomial Subalgebras, Tensor Products, and Witnesses

`PaperLib.RingTheory.OreLocalization.SkewPolynomial.Iterated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/SkewPolynomial/Iterated.lean) · 8 public theorems · 3 definitions · 515 lines

This module defines iterated skew polynomial $k$-subalgebras, proves left Noetherianity of their tensor products with left Noetherian $k$-algebras (and of the subalgebras themselves), and provides noncommutative positive and negative witnesses for skew polynomial extensions and iterated skew polynomial subalgebras:

- `Subalgebra.IsIteratedSkewPoly`: inductive predicate for iterated skew polynomial $k$-subalgebras $A \subseteq B$, closed under skew polynomial extensions with surjective twisting endomorphisms.
- `Subalgebra.IsIteratedSkewPoly.isNoetherianRing_tensorProduct` and `Subalgebra.IsIteratedSkewPoly.isNoetherianRing`: left Noetherianity of $A \otimes_k E$ for any left Noetherian $k$-algebra $E$, and of $A$ over a Noetherian commutative base ring $k$.
- Concrete positive and negative witnesses on $\mathbb{Z} \times \mathbb{Z}$, $M_2(\mathbb{Z})$, $k[X]$, and $\mathbb{N} \to \mathbb{Q}$ (`SkewPolynomial.exists_isEndomorphismType`, `SkewPolynomial.exists_isSkewPolynomialExtension`, `SkewPolynomial.exists_isDerivationType`, `SkewPolynomial.not_isSkewPolynomialExtension_id_zero`, `Subalgebra.isIteratedSkewPoly_top_polynomial`, `Subalgebra.not_isIteratedSkewPoly_top_pi_nat_rat`).

**Main declarations**

- `Subalgebra.IsIteratedSkewPoly`, `Subalgebra.IsIteratedSkewPoly.isNoetherianRing_tensorProduct`, `Subalgebra.IsIteratedSkewPoly.isNoetherianRing`
- `SkewPolynomial.instMulSemiringActionProdComm`, `SkewPolynomial.exists_isEndomorphismType`, `SkewPolynomial.exists_isSkewPolynomialExtension`, `SkewPolynomial.exists_isDerivationType`, `SkewPolynomial.not_isSkewPolynomialExtension_id_zero`
- `Subalgebra.isIteratedSkewPoly_top_polynomial`, `Subalgebra.not_isIteratedSkewPoly_top_pi_nat_rat`

**Literature-linked results**

- *theorem, exact match* — Proves left Noetherianity of A ⊗_k S and S for iterated skew polynomial extensions S, verifies k[X] is iterated skew polynomial, and proves ℕ → ℚ is not. (4 declarations; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Additivity of Goldie Uniform Dimension

`PaperLib.RingTheory.OreLocalization.UniformDimAdditivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/UniformDimAdditivity.lean) · 10 public theorems · 0 definitions · 1,184 lines

This module proves the additivity of Goldie uniform dimension (`Module.uniformDim`) and finite Goldie dimension (`Module.HasFiniteGoldieDim`) under finite products, finite dependent products, and finite direct sums over arbitrary rings (T. Y. Lam, *Lectures on Modules and Rings*, Corollary 6.10):

1. **Essential submodules and direct products**:
- `TauCeti.IsEssential.hasIndependentSubmodulesOfCard`: an essential submodule $E \le M$ has the same independent submodule cardinalities as $M$.
- `TauCeti.IsEssential.sup_inl_inr`: if $E_1 \le M$ and $E_2 \le N$ are essential submodules, then $E_1 \oplus E_2 \le M \times N$ is essential.
2. **Binary product additivity (`Module.uniformDim_prod`)**:
- $\mathrm{udim}_R(M \times N) = \mathrm{udim}_R(M) + \mathrm{udim}_R(N)$ in $\mathbb{N}_\infty$ for arbitrary left modules $M, N$ over a ring $R$.
3. **Characterization of finite Goldie dimension (`Module.HasFiniteGoldieDim.prod_iff`)**:
- `Module.hasFiniteGoldieDim_iff_uniformDim_lt_top`: a left $R$-module $M$ has finite Goldie dimension if and only if $\mathrm{udim}_R(M) < \top$.
- `Module.HasFiniteGoldieDim.prod_iff`: $M \times N$ has finite Goldie dimension if and only if both $M$ and $N$ have finite Goldie dimension.
4. **Finite products and finite direct sums (`Module.uniformDim_pi`, `Module.uniformDim_finsupp`)**:
- For any finite index type $\iota$, $\mathrm{udim}_R(\prod_{i \in \iota} M_i) = \sum_{i \in \iota} \mathrm{udim}_R(M_i)$ and $\mathrm{udim}_R(\bigoplus_{i \in \iota} M_i) = \sum_{i \in \iota} \mathrm{udim}_R(M_i)$.

**Main declarations**

- `TauCeti.IsEssential.hasIndependentSubmodulesOfCard`, `TauCeti.IsEssential.sup_inl_inr`
- `Module.HasIndependentSubmodulesOfCard.prod_add`
- `Module.uniformDim_prod`
- `Module.hasFiniteGoldieDim_iff_uniformDim_lt_top`, `Module.HasFiniteGoldieDim.prod_iff`
- `Module.uniformDim_pi`, `Module.uniformDim_finsupp`
- `Module.uniformDim_int_prod`, `Module.uniformDim_fin_fun_int`

**Literature-linked results**

- *theorem, exact match* — Proves independent-family invariance under essential extensions, additivity of uniform dimension on binary products, finite products, and Finsupp direct sums, and equivalence of HasFiniteGoldieDim with uniformDim &lt; ⊤. (7 declarations; Lam 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Goldie Uniform Dimension, Uniform Modules, and Finite Goldie Dimension

`PaperLib.RingTheory.OreLocalization.UniformDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/UniformDimension.lean) · 43 public theorems · 5 definitions · 656 lines

This module develops the lattice-theoretic and module-theoretic foundations of Goldie uniform dimension, uniform modules, and finite Goldie dimension over semirings and rings, building directly on `TauCeti.IsEssential`:

1. **Supremum-independent families of nonzero submodules**:
- `Module.HasIndependentSubmodulesOfCard`: existence of an indexed family of $n$ nonzero submodules that are supremum-independent (`iSupIndep`).
- Low-cardinality characterizations at $n = 0$, $n = 1$ (`Nontrivial M`), and $n = 2$ (existence of two disjoint nonzero submodules), downward closure in $n$, and invariance/transfer along order isomorphisms, injective linear maps, submodules, linear equivalences, and ring equivalences.
2. **Goldie uniform dimension (`Module.uniformDim`) and left uniform dimension (`Ring.leftUniformDim`)**:
- Exact supremum definition in $\mathbb{N}_\infty$ (`Module.uniformDim`, `Ring.leftUniformDim`), order bounds (`Module.uniformDim_le_iff`, `Module.le_uniformDim_of_hasIndependentSubmodulesOfCard`), monotonicity along injective linear maps and submodules (`Module.uniformDim_le_of_injective`, `Submodule.uniformDim_le`), invariance (`LinearEquiv.uniformDim_eq`, `RingEquiv.leftUniformDim_eq`), and characterization of uniform dimension $0$ (`Subsingleton M`) and $\ge 1$ (`Nontrivial M`).
3. **Uniform modules (`Module.IsUniform`)**:
- Class mixin `Module.IsUniform` characterized via `TauCeti.IsEssential` on all nonzero submodules, pairwise non-disjointness, nonvanishing binary intersections, and $\mathrm{udim}_R(M) = 1$ (`Module.isUniform_tfae`), together with inheritance of uniform dimension $1$ by nonzero submodules (`Module.IsUniform.uniformDim_submodule_eq_one`).
4. **Finite Goldie dimension (`Module.HasFiniteGoldieDim`)**:
- Absence of infinite $\mathbb{N}$-indexed supremum-independent sequences of nonzero submodules, prefix-disjointness equivalence (`iSupIndep_nat_iff`, `Module.hasFiniteGoldieDim_iff_not_exists_inf_biSup_lt_eq_bot`), inheritance along injective linear maps and submodules, and sufficiency of finite uniform dimension or Noetherianity.
5. **Non-vacuity and non-tautology witnesses**:
- Concrete witnesses on $\mathbb{Z}$ (`Module.IsUniform ℤ ℤ`, `Ring.leftUniformDim ℤ = 1`), $\mathbb{Z} \times \mathbb{Z}$ (`¬ Module.IsUniform ℤ (ℤ × ℤ)`), and $\mathbb{N} \to_0 \mathbb{Q}$ (`¬ Module.HasFiniteGoldieDim ℚ (ℕ →₀ ℚ)`).

**Main declarations**

- `Module.HasIndependentSubmodulesOfCard`, `OrderIso.exists_ne_bot_and_iSupIndep_iff`, `Module.HasIndependentSubmodulesOfCard.of_injective`, `Submodule.hasIndependentSubmodulesOfCard`, `LinearEquiv.hasIndependentSubmodulesOfCard_iff`, `RingEquiv.hasIndependentSubmodulesOfCard_iff`
- `Module.uniformDim`, `Ring.leftUniformDim`, `Module.uniformDim_le_of_injective`, `Submodule.uniformDim_le`, `LinearEquiv.uniformDim_eq`, `RingEquiv.leftUniformDim_eq`, `Module.uniformDim_eq_zero_iff`, `Module.one_le_uniformDim_iff_nontrivial`
- `Module.IsUniform`, `Module.isUniform_iff`, `Module.isUniform_iff_not_disjoint`, `Module.isUniform_iff_inf_ne_bot`, `Module.uniformDim_eq_one_iff`, `Module.isUniform_tfae`, `Module.IsUniform.uniformDim_submodule_eq_one`
- `Module.HasFiniteGoldieDim`, `iSupIndep_nat_iff`, `Module.hasFiniteGoldieDim_iff_not_exists_inf_biSup_lt_eq_bot`, `Module.HasFiniteGoldieDim.of_injective`, `Submodule.hasFiniteGoldieDim`, `LinearEquiv.hasFiniteGoldieDim_iff`, `Module.hasFiniteGoldieDim_of_uniformDim_lt_top`, `Module.hasFiniteGoldieDim_of_isNoetherian`

**Literature-linked results**

- *theorem, exact match* — Proves monotonicity of uniformDim under injective linear maps, characterizes u.dim = 0 and u.dim = 1, establishes TFAE for uniform modules, characterizes finite Goldie dimension by absence of infinite independent families, proves Noetherian modules have finite Goldie dimension, and gives the Finsupp ℕ counterexample. (7 declarations; Lam 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Universal Ring Localization, Localizable Submonoids, and Bavula's Two-Sided Ore Theorem

`PaperLib.RingTheory.OreLocalization.UniversalLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/OreLocalization/UniversalLocalization.lean) · 33 public theorems · 12 definitions · 764 lines

This module develops the universal localization $R\langle S^{-1}\rangle$ of an associative unital ring $R$ at an arbitrary subset $S \subseteq R$, localizable multiplicative submonoids, and Bavula's Two-Sided Ore Localization Theorem:

1. **Universal Unital Ring Localization (`Ring.UniversalLocalization`)**: Constructs $R\langle S^{-1}\rangle$ as the quotient `RingQuot` of `FreeRing (R ⊕ S)` by the ring relations of $R$ together with two-sided inverse relations for $S$, establishing the universal mapping property (`lift`, `lift_mkHom`), uniqueness of ring homomorphisms (`ringHom_ext`), the associated kernel ideal `assIdeal R S = TwoSidedIdeal.ker (mkHom R S)`, and `Ring.IsLocalizable`.
2. **Comparison with Left Denominator Sets**: For any left denominator set $S \in \mathrm{Den}_l(R)$, `OreLocalization.IsLeftDenominatorSet.universalLocalizationEquiv` gives a canonical $R$-ring isomorphism $R\langle S^{-1}\rangle \simeq+* R[S^{-1}]$, identifying `assIdeal R S = leftAssocIdeal hS.satisfiesLeftOre` and proving `Ring.IsLocalizable S`.
3. **Bavula's Two-Sided Ore Localization Theorem**: For any two-sided Ore set $S \in \mathrm{Ore}(R)$, the two-sided $S$-torsion set $\mathfrak{a} := \{r \in R \mid \exists s, t \in S,\; s r t = 0\}$ forms a proper two-sided ideal `OreLocalization.twoSidedAssocIdeal hS ≠ ⊤` disjoint from $S$, the image $\bar{S}$ of $S$ in $\bar{R} := R / \mathfrak{a}$ is a regular two-sided denominator set, $S$ is localizable with $\mathrm{ass}_R(S) = \mathfrak{a}$, and `IsTwoSidedOreSet.universalLocalizationEquiv` gives a canonical $R$-ring isomorphism $R\langle S^{-1}\rangle \simeq+* \bar{R}[\bar{S}^{-1}]$.
4. **Concrete Witnesses**: Non-localizable multiplicative submonoid witness in $M_2(\mathbb{Z})$ (`Submonoid.powers E₀₀`) excludes $0$ yet satisfies `¬ Ring.IsLocalizable`, alongside a positive two-sided Ore witness with nonzero torsion ideal in $\mathbb{Z}/6\mathbb{Z}$.

**Main definitions**

- `Ring.UniversalLocalizationRel`, `Ring.UniversalLocalization`: generating congruence on `FreeRing (R ⊕ S)` and universal unital ring localization $R\langle S^{-1}\rangle$.
- `Ring.UniversalLocalization.mkHom`, `Ring.UniversalLocalization.inv`, `Ring.UniversalLocalization.unit`, `Ring.UniversalLocalization.lift`, `Ring.UniversalLocalization.assIdeal`: canonical map $R \to+* R\langle S^{-1}\rangle$, formal inverses, bundled units, universal lift, and kernel ideal $\mathrm{ass}_R(S)$.
- `Ring.IsLocalizable`: localizability predicate $1 \neq 0$ on $R\langle S^{-1}\rangle$.
- `OreLocalization.IsLeftDenominatorSet.universalLocalizationEquiv`: canonical isomorphism $R\langle S^{-1}\rangle \simeq+* R[S^{-1}]$ for a left denominator set $S$.
- `OreLocalization.twoSidedAssocIdeal`: two-sided $S$-torsion ideal of a two-sided Ore set.
- `OreLocalization.IsTwoSidedOreSet.universalLocalizationEquiv`: Bavula's canonical isomorphism $R\langle S^{-1}\rangle \simeq+* (R / \mathfrak{a})[\bar{S}^{-1}]$ for a two-sided Ore set.

**Main results**

- `Ring.UniversalLocalization.isUnit_mkHom`, `Ring.UniversalLocalization.lift_mkHom`, `Ring.UniversalLocalization.ringHom_ext`: universal mapping property and epimorphism uniqueness.
- `PaperLib.Ring.UniversalLocalization.val_unit`, `PaperLib.Ring.UniversalLocalization.val_inv_unit`, `PaperLib.Ring.UniversalLocalization.lift_comp_mkHom`, `PaperLib.Ring.UniversalLocalization.lift_unique`, `PaperLib.Ring.UniversalLocalization.lift_inv`: coercion, composition, uniqueness, and formal inverse evaluation rules for `Ring.UniversalLocalization.unit` and `Ring.UniversalLocalization.lift`.
- `Ring.isLocalizable_iff_assIdeal_ne_top`: localizability iff $\mathrm{ass}_R(S) \neq \top$.
- `OreLocalization.IsLeftDenominatorSet.universalLocalizationEquiv_mkHom`, `PaperLib.OreLocalization.IsLeftDenominatorSet.universalLocalizationEquiv_symm_numeratorRingHom`, `OreLocalization.IsLeftDenominatorSet.assIdeal_eq_leftAssocIdeal`, `OreLocalization.IsLeftDenominatorSet.isLocalizable`: comparison with left Ore localization.
- `OreLocalization.disjoint_twoSidedAssocIdeal`, `OreLocalization.twoSidedAssocIdeal_ne_top`, `OreLocalization.IsTwoSidedOreSet.map_quotient_isRegularSubmonoid`, `OreLocalization.IsTwoSidedOreSet.map_quotient_isDenominatorSet`, `OreLocalization.IsTwoSidedOreSet.universalLocalizationEquiv_mkHom`, `PaperLib.OreLocalization.IsTwoSidedOreSet.universalLocalizationEquiv_symm_numeratorRingHom`, `OreLocalization.IsTwoSidedOreSet.assIdeal_eq_twoSidedAssocIdeal`, `OreLocalization.IsTwoSidedOreSet.isLocalizable`: Bavula's Two-Sided Ore Localization Theorem.
- `Ring.not_isLocalizable_powers_matrix_e00`, `Ring.exists_not_isLocalizable_of_isMultiplicativeSet`, `OreLocalization.isLocalizable_powers_two_zmod6`: negative and positive concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves universal invertibility and lift identity, characterizes localizability via assIdeal ≠ ⊤, proves left denominator sets and two-sided Ore sets (with 0 ∉ S) are localizable via quotienting by twoSidedAssocIdeal, and shows powers of matrix unit E₀₀ are not localizable. (7 declarations; Bavula 2015)

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Bavula 2015](https://doi.org/10.1142/s0219498816501656), *Left localizations of left Artinian rings*


