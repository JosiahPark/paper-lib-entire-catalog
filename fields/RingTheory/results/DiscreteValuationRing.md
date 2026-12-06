# Discrete Valuation Ring

Area `PaperLib.RingTheory.DiscreteValuationRing` of DeepMind's PaperLib: 19 modules, 768 public theorems, 138 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CohenRing` | 17 | Unramified Cohen Rings and Henselian Rigidity |
| `EquicharacteristicCompletion` | 29 | Cohen-Type Equicharacteristic DVR Completion and Formal Taylor Jets |
| `HermiteNormalForm` | 77 | Hermite Normal Form and Valuation Order of Full Matrix Left Ideals |
| `IdealLattice` | 17 | Ideal Lattice Classification, Countability, and Idealization Separation over DVRs |
| `KummerNormalization` | 30 | Abhyankar Residual Exponents and Kummer Normalization of Standard Root Covers |
| `MatrixLeftIdeal` | 39 | Quotient Dimension, Enumeration, and Local Euler Factor of Matrix Left Ideals |
| `NonarchimedeanNorm/Basic` | 92 | Non-Archimedean Norms, Filtrations, Diagonalization, and Relative Weights |
| `NonarchimedeanNorm/LatticeReduction` | 51 | DVR Lattice Norms, Central-Fiber Reduction, Simultaneous Diagonalization, and Lifting |
| `NonarchimedeanNorm/PadicWitnesses` | 7 | Concrete `p`-adic Witnesses and Hypothesis-Sharpness Counterexamples |
| `NonarchimedeanNorm/SpectralDistance` | 47 | Spectral Distances, Quotient Norms, and Empirical Spectral Measures |
| `NottinghamAction` | 34 | The Nottingham Subgroup and Equivariant Formal-Neighborhood Actions on DVRs |
| `RegularSubmodule` | 29 | Kaplansky–Baer Regular Submodules, Regular Elements, and Cyclic DVR Submodules |
| `ResidueRing` | 57 | Truncated Residue Rings and Unramified Maximal Ideals |
| `SyntomicFiber` | 2 | Local Syntomicity from Fiberwise Conditions over Dimension-One Local Domains |
| `Teichmuller` | 50 | Residue Systems, Teichmüller Representatives, and Truncated $\pi$-Adic Expansions |
| `TorsionHeight` | 79 | Torsion Exponent, Divisibility Height, and Finite-Height Modules over DVRs |
| `TorsionLength` | 26 | Lengths of Principal Quotients and Torsion-Coinvariant Bounds over PIDs and DVRs |
| `TorsionRank` | 37 | Truncated Cyclic Rank and Cyclic-Quotient Splitting over Discrete Valuation Rings |
| `VirtualLength` | 48 | Relative Quotients and Virtual Length of Lattices over PIDs and DVRs |

### Unramified Cohen Rings and Henselian Rigidity

`PaperLib.RingTheory.DiscreteValuationRing.CohenRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/CohenRing.lean) · 17 public theorems · 6 definitions · 626 lines

This module develops the canonical theory of unramified Cohen rings over fields of prime characteristic under standard Lean axioms. An unramified Cohen ring `PaperLib.UnramifiedCohenRing k` for a field `k` of prime characteristic `p = ringChar k` consists of a complete discrete valuation ring `ring` with uniformizer `p` and residue field isomorphic to `k`.

**Main declarations**

- `PaperLib.IsRegularLocalRing.of_isDiscreteValuationRing`: every discrete valuation ring is a regular local ring.
- `PaperLib.IsDiscreteValuationRing.isDiscreteValuationRing_adicCompletion`: the `𝔪`-adic completion of a discrete valuation ring is a discrete valuation ring.
- `PaperLib.UnramifiedCohenRing`, `PaperLib.UnramifiedCohenRing.residueMap`: unramified Cohen ring with residue homomorphism to `k`.
- `PaperLib.UnramifiedCohenRing.wittVector`, `PaperLib.UnramifiedCohenRing.padicInt`: canonical unramified Cohen rings via `WittVector (ringChar k) k` and `ℤ_[p]`.
- `PaperLib.UnramifiedCohenRing.existsUnique_hom_of_isAdicComplete`, `PaperLib.UnramifiedCohenRing.equivWittVector`, `PaperLib.UnramifiedCohenRing.equiv`: Henselian universal property into `𝔪_B`-adically complete local rings and canonical uniqueness up to unique isomorphism.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Cohen-Type Equicharacteristic DVR Completion and Formal Taylor Jets

`PaperLib.RingTheory.DiscreteValuationRing.EquicharacteristicCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/EquicharacteristicCompletion.lean) · 29 public theorems · 9 definitions · 716 lines

Let $R$ be a commutative local $k$-algebra with principal maximal ideal $\mathfrak{m}_R = (\varpi)$ and $\mathfrak{m}_R$-adic completion $\widehat{R} = \varprojlim_n R / \mathfrak{m}_R^n$. Given a commutative $k$-algebra $\kappa$ and a $k$-algebra homomorphism $s : \kappa \to \widehat{R}$, truncated evaluation in $\varpi$ defines compatible $k$-algebra maps $\Phi_n : \kappa\llbracket X \rrbracket \to R / \mathfrak{m}_R^n$ assembling into $\Phi_{\varpi, s} : \kappa\llbracket X \rrbracket \to \widehat{R}$.

**Main declarations**

- `IsLocalRing.powerSeriesTruncEvalAlgHom`, `IsLocalRing.powerSeriesToAdicCompletion`: level-$n$ truncated evaluation $\kappa\llbracket X \rrbracket \to_{\mathrm{Alg}} R / \mathfrak{m}_R^n$ and its inverse-limit lift $\kappa\llbracket X \rrbracket \to_{\mathrm{Alg}} \widehat{R}$.
- `IsDiscreteValuationRing.adicCompletionAlgEquiv`, `IsDiscreteValuationRing.adicJet`, `IsDiscreteValuationRing.adicJet_injective`: Cohen-type $k$-algebra isomorphism $\widehat{R} \simeq_{\mathrm{Alg}} \kappa\llbracket X \rrbracket$ and injective formal Taylor jet $R \to_{\mathrm{Alg}} \kappa\llbracket X \rrbracket$.
- `IsDiscreteValuationRing.rationalAdicCompletionAlgEquiv`, `IsDiscreteValuationRing.rationalAdicJet`, `IsDiscreteValuationRing.rationalAdicJet_injective`: rational specializations $\widehat{R} \simeq_{\mathrm{Alg}} k\llbracket X \rrbracket$ and $R \to_{\mathrm{Alg}} k\llbracket X \rrbracket$ at $e_{\mathrm{Res}} : R / \mathfrak{m}_R \simeq_{\mathrm{Alg}} k$.

**Literature-linked results**

- *theorem, close match* — Proves bijectivity of the formal power-series map onto the adic completion of an equicharacteristic DVR with residue section and injectivity of the formal Taylor jet. (4 declarations; Cohen 1946; Matsumura 1987; Serre 1979)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Cohen 1946](https://doi.org/10.1090/s0002-9947-1946-0016094-3), *On the Structure and Ideal Theory of Complete Local Rings*


### Hermite Normal Form and Valuation Order of Full Matrix Left Ideals

`PaperLib.RingTheory.DiscreteValuationRing.HermiteNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/HermiteNormalForm.lean) · 77 public theorems · 17 definitions · 872 lines

This module develops the Morita row-submodule correspondence and $R$-linear quotient decomposition for left ideals of $M_2(R)$ over a commutative ring $R$, fullness criteria and nontrivial examples over $\mathbb{Z}$, right multiplication and unit-equivalence of non-singular generators over integral domains, and the upper-triangular Hermite normal form classification and reduced-norm valuation order of full left ideals over a discrete valuation ring.

**Main declarations**

- `Matrix.leftIdealOrderIsoRowSubmodule`, `Matrix.quotientLeftIdealLinearEquiv`: Morita row correspondence and $R$-linear quotient decomposition for left ideals of $M_2(R)$.
- `Matrix.IsFullRowSubmodule`, `Matrix.IsFullMatrixLeftIdeal`, `Matrix.rightMulLeftIdeal`: fullness predicates on submodules of $R^2$ and left ideals of $M_2(R)$, and right multiplication.
- `Matrix.hnfMatrix`, `Matrix.hnfRowSubmodule`, `Matrix.hnfLeftIdeal`, `Matrix.fstProjIdeal`, `Matrix.sndAxisIdeal`: upper-triangular Hermite normal form data and coordinate ideals.
- `Matrix.fullRowSubmoduleEquivHNF`, `Matrix.fullMatrixLeftIdealEquivHNF`, `Matrix.fullMatrixLeftIdealNormOrd`: Hermite normal form bijections and intrinsic reduced-norm valuation order over a discrete valuation ring.
- All results in this module are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves the non-zero determinant criterion for full left ideals of M_2(R), Hermite normal form classification over DVRs, and additivity of the norm valuation order. (4 declarations; Cohen 1993; Shimura 1971)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; Shimura 1971, *Introduction to the arithmetic theory of automorphic functions*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Ideal Lattice Classification, Countability, and Idealization Separation over DVRs

`PaperLib.RingTheory.DiscreteValuationRing.IdealLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/IdealLattice.lean) · 17 public theorems · 5 definitions · 405 lines

For a commutative ring `R`, this module first establishes the canonical `R`-linear isomorphism `R ≃ₗ[R] Ideal.span {x}` and homomorphism evaluation equivalence `(Ideal.span {x} →ₗ[R] M) ≃ₗ[R] M` for any non-zero-divisor `x ∈ nonZeroDivisors R` and `R`-module `M`.

**Main definitions**

- `PaperLib.Ideal.spanSingletonLinearEquiv`, `PaperLib.Ideal.spanSingletonHomEquiv`: `R`-module isomorphism `R ≃ₗ[R] Ideal.span {x}` and evaluation equivalence `(Ideal.span {x} →ₗ[R] M) ≃ₗ[R] M` for `x ∈ nonZeroDivisors R`.
- `PaperLib.IsDiscreteValuationRing.nonzeroIdealOrderIsoNatDual`: order isomorphism `{I : Ideal R // I ≠ ⊥} ≃o ℕᵒᵈ` for a discrete valuation ring `R`.
- `PaperLib.IsDiscreteValuationRing.instCountableIdeal`, `PaperLib.IsDiscreteValuationRing.instCountableNonzeroIdeal`, `PaperLib.IsDiscreteValuationRing.instInfiniteNonzeroIdeal`, `PaperLib.IsDiscreteValuationRing.instInfiniteIdeal`: countability and infinitude scoped instances on `Ideal R` and `{I : Ideal R // I ≠ ⊥}`.
- `PaperLib.IsDiscreteValuationRing.homMaximalIdealResidueEquiv`: `R`-linear equivalence `(IsLocalRing.maximalIdeal R →ₗ[R] IsLocalRing.ResidueField R) ≃ₗ[R] IsLocalRing.ResidueField R`.

**Main results**

- `PaperLib.IsDiscreteValuationRing.maximalIdeal_pow_ne_bot`, `PaperLib.IsDiscreteValuationRing.maximalIdeal_pow_injective`, `PaperLib.IsDiscreteValuationRing.nonzeroIdeal_eq_maximalIdeal_pow`: classification of nonzero ideals of a discrete valuation ring as powers of `IsLocalRing.maximalIdeal R`.
- `PaperLib.IsDiscreteValuationRing.card_nonzeroIdeal`, `PaperLib.IsDiscreteValuationRing.card_ideal`: `ℵ₀` cardinality of `{I : Ideal R // I ≠ ⊥}` and `Ideal R`.
- `PaperLib.IsDiscreteValuationRing.card_annihilatingNonzeroProperIdeals_trivSqZeroExt`, `PaperLib.IsDiscreteValuationRing.card_annihilating_lt_card_nonzeroProperIdeals_trivSqZeroExt`, `PaperLib.IsDiscreteValuationRing.not_behboodiRakeeiProperty_trivSqZeroExt`: cardinality separation and refutation of `CommRing.BehboodiRakeeiProperty` for `TrivSqZeroExt R R` when `IsLocalRing.ResidueField R` is uncountable.

**Literature-linked results**

- *theorem, related* — Proves countability of the nonzero ideal lattice of a DVR and separation of annihilating vs. non-annihilating nonzero proper ideals in the trivial square-zero extension R ⋉ κ(R). (5 declarations; Atiyah & Macdonald 1969; Anderson & Winders 2008)

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Anderson & Winders 2008](https://doi.org/10.1216/jca-2009-1-1-3), *Idealization of a Module*


### Abhyankar Residual Exponents and Kummer Normalization of Standard Root Covers

`PaperLib.RingTheory.DiscreteValuationRing.KummerNormalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/KummerNormalization.lean) · 30 public theorems · 3 definitions · 348 lines

This module develops the valuation-theoretic and commutative-algebraic arithmetic of Abhyankar's ramification-elimination criterion and Kummer branch normalization on `TauCeti.standardTameCover`, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Unit-scaled power cancellation**: in any cancellative commutative monoid with zero, scaling powers of a nonzero non-unit `π` (in particular any irreducible element) by a unit `u` yields `(u : R) * π ^ m = (u : R) * π ^ n ↔ m = n`.
2. **Residual branch exponent and Abhyankar degree pairs**: the residual branch exponent `e / Nat.gcd e (N * a)`, its positivity for `0 < e` and divisibility characterization `= 1 ↔ e ∣ N * a`, the mixin `PaperLib.Algebra.IsAbhyankarDegree e N` (`0 < e`, `0 < N`, `e ∣ N`), tower stability, and ramification elimination.
3. **Kummer branch factorization and standard root cover normalization**: algebraic Kummer branch factorization, cancellation, and unit preservation along `φ(t) = τ ^ N`; nontriviality of `TauCeti.standardTameCover R f e` for `0 < e` over any nontrivial commutative ring `R`; and the canonical Kummer normalization ring homomorphism from `R[Z] / ⟨Z^e - u t^a⟩` to `S[W] / ⟨W^e - φ(u)⟩` sending `Z̄ ↦ τ^((N / e) a) W̄`.

**Main definitions**

- `PaperLib.Algebra.residualBranchExponent`: residual special-fiber branch exponent `e / Nat.gcd e (N * a)` after a degree-`N` ramified base change.
- `PaperLib.Algebra.IsAbhyankarDegree`: mixin asserting that `(e, N)` satisfies `0 < e`, `0 < N`, and `e ∣ N`.
- `PaperLib.StandardTameCover.standardTameCoverKummerNormalizationHom`: canonical Kummer normalization ring homomorphism `TauCeti.standardTameCover R (u * t ^ a) e →+* TauCeti.standardTameCover S (φ u) e`.

**Main results**

- `PaperLib.Units.mul_pow_eq_iff_of_not_isUnit`, `PaperLib.Units.mul_pow_eq_iff_of_irreducible`: unit-scaled power cancellation for nonzero non-units and irreducible elements.
- `PaperLib.Algebra.residualBranchExponent_pos`, `PaperLib.Algebra.residualBranchExponent_eq_one_iff`, `PaperLib.Algebra.residualBranchExponent_eq_one_of_isAbhyankarDegree`: positivity, divisibility characterization, and Abhyankar elimination for residual branch exponents.
- `PaperLib.Algebra.uniformizer_pow_eq_of_dvd`, `PaperLib.Algebra.kummer_branch_sub_eq`, `PaperLib.Algebra.kummer_branch_eq_iff`, `PaperLib.Algebra.isUnit_of_kummer_branch_eq`: Kummer uniformizer factorization, cancellation, and unit preservation along `φ(t) = τ ^ N`.
- `PaperLib.StandardTameCover.nontrivial_standardTameCover`, `PaperLib.StandardTameCover.eval₂_X_pow_sub_C_kummerNormalization`, `PaperLib.StandardTameCover.standardTameCoverKummerNormalizationHom_unique`: nontriviality and canonical Kummer normalization of `TauCeti.standardTameCover`.

**Literature-linked results**

- *theorem, close match* — Establishes unit-scaled power cancellation for irreducibles, divisibility characterization of unit residual branch exponent, and uniqueness of the Kummer normalization map. (4 declarations; Abhyankar 1959; Grothendieck 2003)

**Sources**: [Grothendieck 2003](https://openalex.org/W103812594), *Revêtements étales et groupe fondamental, (SGA1) : séminaire de géométrie algébrique, du Bois Marie, 1960-61*; [Abhyankar 1959](https://doi.org/10.1515/9781400881390), *Ramification Theoretic Methods in Algebraic Geometry (AM-43)*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Quotient Dimension, Enumeration, and Local Euler Factor of Matrix Left Ideals

`PaperLib.RingTheory.DiscreteValuationRing.MatrixLeftIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/MatrixLeftIdeal.lean) · 39 public theorems · 7 definitions · 698 lines

Building on the Morita row-submodule correspondence, upper-triangular Hermite normal form classification, and reduced-norm valuation order (`Matrix.fullMatrixLeftIdealEquivHNF` and `Matrix.fullMatrixLeftIdealNormOrd`), this module establishes the short exact sequence, $k$-vector-space dimension, and cardinality formulas for uniformizer-power quotients $R / (\varpi^n)$ over a discrete valuation ring, proves dimension and index formulas for $M_2(R) / I$ and enumerates full left ideals of given norm order, and evaluates the local Euler factor $((1 - t)(1 - q t))^{-1}$ with a specialization to $M_2(\mathbb{Z}_3)$, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.IsDiscreteValuationRing.spanPowSuccIncl`, `PaperLib.IsDiscreteValuationRing.spanPowSuccProj`, `PaperLib.IsDiscreteValuationRing.residueFieldLinearEquivQuotientSpan`: short exact sequence maps for uniformizer-power quotients and canonical $R$-linear residue-field isomorphism.
- `PaperLib.Matrix.sndAxisLinearMap`, `PaperLib.Matrix.hnfQuotientFstProj`, `PaperLib.Matrix.hnfQuotientSndIncl`: Hermite normal form row quotient exact sequence maps.
- `PaperLib.Matrix.fullMatrixLeftIdealNormOrdEqEquiv`: canonical bijection between full left ideals of $M_2(R)$ of prescribed norm order and pairs $(b, z)$.

**Main results**

- `PaperLib.IsDiscreteValuationRing.finiteDimensional_quotient_span_pow`, `PaperLib.IsDiscreteValuationRing.finrank_quotient_span_pow`, `PaperLib.IsDiscreteValuationRing.finite_quotient_span_pow`, `PaperLib.IsDiscreteValuationRing.natCard_quotient_span_pow`: finiteness, dimension, and cardinality of $R / (\varpi^n)$.
- `PaperLib.Matrix.finiteDimensional_quotient_restrictScalars_of_isFullMatrixLeftIdeal`, `PaperLib.Matrix.finrank_quotient_restrictScalars_of_isFullMatrixLeftIdeal`, `PaperLib.Matrix.finite_quotient_restrictScalars_of_isFullMatrixLeftIdeal`, `PaperLib.Matrix.natCard_quotient_restrictScalars_of_isFullMatrixLeftIdeal`, `PaperLib.Matrix.finite_fullMatrixLeftIdeal_normOrd_eq`, `PaperLib.Matrix.natCard_fullMatrixLeftIdeal_normOrd_eq`: finiteness, dimension, index, and enumeration formulas for full left ideals of $M_2(R)$.
- `PaperLib.Matrix.hasSum_localEulerFactor`, `PaperLib.Matrix.summable_localEulerFactor`, `PaperLib.Matrix.tsum_localEulerFactor`, `PaperLib.Matrix.tsum_localEulerFactor_of_lt_inv`, `PaperLib.Matrix.tsum_natCard_fullMatrixLeftIdeal_normOrd_eq`: local matrix-order Euler factor identities.
- `PaperLib.PadicInt.natCard_fullMatrixLeftIdeal_normOrd_one_three`, `PaperLib.PadicInt.natCard_quotient_of_normOrd_one_three`: concrete enumeration on $M_2(\mathbb{Z}_3)$.

**Sources**: Serre 1968, *Corps locaux*; Shimura 1971, *Introduction to the arithmetic theory of automorphic functions*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Non-Archimedean Norms, Filtrations, Diagonalization, and Relative Weights

`PaperLib.RingTheory.DiscreteValuationRing.NonarchimedeanNorm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/NonarchimedeanNorm/Basic.lean) · 92 public theorems · 19 definitions · 1,278 lines

Foundations (under standard Lean axioms) for additive non-Archimedean norms on finite-dimensional vector spaces over valued fields `(F, v)` and over the fraction field `K` of a discrete valuation ring `R`:

**Main declarations**

- `NonarchimedeanNorm.trivAddVal`, `IsDiscreteValuationRing.dvrAddValInt`, `IsDiscreteValuationRing.dvrAddVal`: canonical `WithTop ℤ`- and `WithTop ℝ`-valued additive valuations on trivially valued fields and on fraction fields of DVRs.
- `NonarchimedeanNorm`, `NonarchimedeanNorm.trivial`, `NonarchimedeanNorm.ofBasis`: additive non-Archimedean norms, trivial norms, and basis-defined diagonal norms.
- `NonarchimedeanNorm.IsVectorSpaceFiltration`, `NonarchimedeanNorm.toFiltration`, `NonarchimedeanNorm.ofFiltration`, `NonarchimedeanNorm.toFiltration_ofFiltration`, `NonarchimedeanNorm.ofFiltration_toFiltration`: exact bijection between non-Archimedean norms and decreasing left-continuous, exhaustive, separated, valuation-compatible `ℝ`-filtrations.
- `NonarchimedeanNorm.Diagonalizes`, `NonarchimedeanNorm.IsDiagonalizable`, `NonarchimedeanNorm.IsJointlyDiagonalizable`, `NonarchimedeanNorm.exists_diagonalizes_trivAddVal`: basis diagonalization and unconditional diagonalizability over trivially valued fields.
- `NonarchimedeanNorm.relativeWeightMultiset`, `NonarchimedeanNorm.relativeTotalWeight`, `NonarchimedeanNorm.relativeMeanWeight`, `NonarchimedeanNorm.relativeMaxWeight`, `NonarchimedeanNorm.relativeWeightMultiset_ofBasis_eq`, `NonarchimedeanNorm.sum_norm_sub_sum_norm_eq_val_det`, `NonarchimedeanNorm.relativeTotalWeight_cocycle`, `NonarchimedeanNorm.relativeMeanWeight_cocycle`, `NonarchimedeanNorm.relativeMaxWeight_triangle`: basis independence of relative weights, determinant change-of-basis formula, cocycle identities, and max-weight triangle inequality.

**Literature-linked results**

- *theorem, exact match* — Proves sup-norm characterization, triangle inequality, determinant valuation difference formula, and cocycle additivity for relative weights of diagonalizable non-Archimedean norms. (5 declarations; Boucksom & Eriksson 2020; Goldman & Iwahori 1963)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Goldman & Iwahori 1963](https://doi.org/10.1007/bf02391811), *The space of p-adic norms*; [Boucksom & Eriksson 2020](https://doi.org/10.1016/j.aim.2020.107501), *Spaces of norms, determinant of cohomology and Fekete points in non-Archimedean geometry*


### DVR Lattice Norms, Central-Fiber Reduction, Simultaneous Diagonalization, and Lifting

`PaperLib.RingTheory.DiscreteValuationRing.NonarchimedeanNorm.LatticeReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/NonarchimedeanNorm/LatticeReduction.lean) · 51 public theorems · 11 definitions · 1,363 lines

Theory (under standard Lean axioms) of lattice norms, central-fiber reduction to the residue field, simultaneous diagonalization, filtration lifting, and unconditional basis lifting over a discrete valuation ring `R` with fraction field `K` and residue field `κ(R) = IsLocalRing.ResidueField R`:

**Main declarations**

- `IsDiscreteValuationRing.latticeNorm`, `IsDiscreteValuationRing.IsPrimitive`, `IsDiscreteValuationRing.diagonalizes_latticeNorm_tfae`: lattice norm `χ_Λ`, primitive vectors, and the three-way basis characterization of `χ_Λ`-diagonalizing bases.
- `IsDiscreteValuationRing.fiberSpace`, `IsDiscreteValuationRing.res₀`, `IsDiscreteValuationRing.res₀_surjective`, `IsDiscreteValuationRing.basisOfRes₀Lift`, `IsDiscreteValuationRing.basisOfRes₀`: central fiber `Λ ⧸ 𝔪Λ` over `κ(R)` and Nakayama lifting/reduction of bases.
- `IsDiscreteValuationRing.reduceNorm`, `IsDiscreteValuationRing.exists_simultaneous_diagonalizes_latticeNorm`, `IsDiscreteValuationRing.reduceNorm_diagonalizes_of_simultaneous`, `IsDiscreteValuationRing.relativeWeightMultiset_reduceNorm_eq`: central-fiber reduction `χ₀`, simultaneous diagonalization of `(χ, χ_Λ)`, and invariance of relative weights under reduction.
- `IsDiscreteValuationRing.HasUnitSpread`, `IsDiscreteValuationRing.liftFiltration`, `IsDiscreteValuationRing.liftNorm`, `IsDiscreteValuationRing.reduceNorm_liftNorm`, `IsDiscreteValuationRing.liftNorm_reduceNorm`, `IsDiscreteValuationRing.relativeWeightMultiset_liftNorm_eq`: canonical filtration lifting and the exact mutual-inverse bijection with `reduceNorm` on unit-spread norms.
- `IsDiscreteValuationRing.basisLiftNorm`, `IsDiscreteValuationRing.reduceNorm_basisLiftNorm`, `IsDiscreteValuationRing.relativeWeightMultiset_basisLiftNorm_eq`: unconditional basis-lifted right-inverse to `reduceNorm` preserving relative weights for arbitrary norms `η` on `fiberSpace`.

**Literature-linked results**

- *theorem, close match* — Establishes lattice-basis characterization of diagonalizing bases, round-trip correspondence between unit-spread norms and residue norms, and preservation of relative weight multisets. (5 declarations; Boucksom & Eriksson 2020; Goldman & Iwahori 1963; Bruhat & Tits 1972)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*; [Boucksom & Eriksson 2020](https://doi.org/10.1016/j.aim.2020.107501), *Spaces of norms, determinant of cohomology and Fekete points in non-Archimedean geometry*; [Goldman & Iwahori 1963](https://doi.org/10.1007/bf02391811), *The space of p-adic norms*


### Concrete `p`-adic Witnesses and Hypothesis-Sharpness Counterexamples

`PaperLib.RingTheory.DiscreteValuationRing.NonarchimedeanNorm.PadicWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/NonarchimedeanNorm/PadicWitnesses.lean) · 7 public theorems · 3 definitions · 523 lines

Concrete `[Nontrivial]` witnesses and hypothesis-sharpness counterexamples on `Fin 2 → ℚ_[p]` with the standard `ℤ_[p]`-lattice `ℤ_[p]^2` for the DVR non-Archimedean norm, reduction, and lifting theory in `PaperLib.RingTheory.DiscreteValuationRing.NonarchimedeanNorm.LatticeReduction`:

**Main declarations**

- `IsDiscreteValuationRing.stdPadicLattice`, `IsDiscreteValuationRing.stdPadicBasis`: the standard full `ℤ_[p]`-lattice `ℤ_[p]^2 ⊆ ℚ_[p]^2` and its canonical `ℤ_[p]`-basis.
- `IsDiscreteValuationRing.witness_unitSpread_bijection`: positive `[Nontrivial]` witness on `ℚ_[p]^2` verifying the exact reduction–lifting bijection and relative weight preservation `{0, 1}` under `HasUnitSpread`.
- `IsDiscreteValuationRing.witness_relativeMaxWeight_strict_triangle`: strict triangle inequality witness for `NonarchimedeanNorm.relativeMaxWeight` on `ℚ_[p]^2`.
- `IsDiscreteValuationRing.witness_latticeNorm_basis_sharpness`: sharpness of `diagonalizes_latticeNorm_tfae` (diagonalizing bases need not lie in `Λ`, and primitive `K`-bases need not diagonalize `latticeNorm`).
- `IsDiscreteValuationRing.witness_hasUnitSpread_sharpness`: sharpness of `HasUnitSpread` (weights `(0, 2)` on `ℚ_[p]^2` give two distinct norms with the same reduction and a canonical lift whose reduction fails to recover `η`).

**Literature-linked results**

- *theorem, related* — Exhibits explicit ℚ_p^2 witnesses demonstrating unit-spread reduction and hypothesis sharpness for relative max-weight triangle inequalities and lattice basis lifting. (4 declarations; Boucksom & Eriksson 2020; Goldman & Iwahori 1963)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Goldman & Iwahori 1963](https://doi.org/10.1007/bf02391811), *The space of p-adic norms*; [Boucksom & Eriksson 2020](https://doi.org/10.1016/j.aim.2020.107501), *Spaces of norms, determinant of cohomology and Fekete points in non-Archimedean geometry*


### Spectral Distances, Quotient Norms, and Empirical Spectral Measures

`PaperLib.RingTheory.DiscreteValuationRing.NonarchimedeanNorm.SpectralDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/NonarchimedeanNorm/SpectralDistance.lean) · 47 public theorems · 8 definitions · 946 lines

Theory (under standard Lean axioms) of quotient non-Archimedean norms, unconditional joint diagonalizability over trivially valued fields, weight shifts, `d_p`/`d_∞` spectral distances, and spectral measures.

**Main declarations**

- `NonarchimedeanNorm.quotient`, `NonarchimedeanNorm.exists_lift_quotient_eq`, `NonarchimedeanNorm.quotient_apply_ge`, `NonarchimedeanNorm.toFiltration_quotient`: quotient norm.
- `NonarchimedeanNorm.exists_jointly_diagonalizes_trivAddVal`: unconditional joint diagonalization.
- `NonarchimedeanNorm.shift`, `NonarchimedeanNorm.shift_zero`, `NonarchimedeanNorm.shift_add`, `NonarchimedeanNorm.diagonalizes_shift`, `NonarchimedeanNorm.relativeWeightMultiset_shift_left`, `NonarchimedeanNorm.relativeWeightMultiset_shift_right`: additive shift by a real constant.
- `NonarchimedeanNorm.spectralDist`, `NonarchimedeanNorm.spectralSupDist`, `NonarchimedeanNorm.spectralDist_eq_zero_iff`, `NonarchimedeanNorm.spectralSupDist_triangle`, `NonarchimedeanNorm.spectralSupDist_eq_zero_iff`, `NonarchimedeanNorm.tendsto_spectralDist_atTop`, `NonarchimedeanNorm.spectralDist_le_spectralSupDist`, `NonarchimedeanNorm.spectralDist_mono_exponent`, `NonarchimedeanNorm.spectralDist_triangle_of_common_basis`, `NonarchimedeanNorm.quotient_spectralSupDist_le`: `d_p` and `d_∞` spectral distances.
- `NonarchimedeanNorm.spectralMeasure`, `NonarchimedeanNorm.isProbabilityMeasure_spectralMeasure`, `NonarchimedeanNorm.support_spectralMeasure_subset_Icc`, `NonarchimedeanNorm.integral_abs_rpow_spectralMeasure`, `NonarchimedeanNorm.integral_abs_sub_rpow_spectralMeasure`: empirical spectral measure.
- `NonarchimedeanNorm.shearBasisComplex`, `NonarchimedeanNorm.jointBasisComplex`, `NonarchimedeanNorm.witness_noncommuting_filtrations_spectralDist`, `NonarchimedeanNorm.witness_spectralDist_subtriangle_sharpness`, `NonarchimedeanNorm.witness_quotient_spectralSupDist_strict`: concrete witnesses on `Fin 2 → ℂ`.

**Literature-linked results**

- *theorem, exact match* — Proves exact attainment of quotient norms, unconditional joint diagonalizability of pairs of norms over trivially valued fields, and L^p moment formulas for empirical spectral measures. (5 declarations; Boucksom & Eriksson 2020)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Boucksom & Eriksson 2020](https://doi.org/10.1016/j.aim.2020.107501), *Spaces of norms, determinant of cohomology and Fekete points in non-Archimedean geometry*; [Goldman & Iwahori 1963](https://doi.org/10.1007/bf02391811), *The space of p-adic norms*


### The Nottingham Subgroup and Equivariant Formal-Neighborhood Actions on DVRs

`PaperLib.RingTheory.DiscreteValuationRing.NottinghamAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/NottinghamAction.lean) · 34 public theorems · 7 definitions · 615 lines

This module constructs the Nottingham subgroup of formal power series automorphisms over an arbitrary commutative ring and develops the equivariant formal-neighborhood representation of groups (and `p`-groups) acting on equicharacteristic discrete valuation rings, building on `PaperLib.RingTheory.DiscreteValuationRing.EquicharacteristicCompletion`:

1. **Tangent chain rule and Nottingham subgroup (`PowerSeries.nottinghamSubgroup`)**: over any commutative ring `A`, `A`-algebra endomorphisms `φ : A⟦X⟧ →ₐ[A] A⟦X⟧` with `constantCoeff (φ X) = 0` preserve constant coefficients and scale linear coefficients by `coeff 1 (φ X)`, making `{φ | constantCoeff (φ X) = 0 ∧ coeff 1 (φ X) = 1}` a subgroup of `A⟦X⟧ ≃ₐ[A] A⟦X⟧`, witnessed by `PowerSeries.addXSqAlgEquiv` and `PowerSeries.negXAlgEquivInt`.
2. **Induced adic-completion and formal-neighborhood actions**: `IsLocalRing.localQuotientSmulAlgHom` and `IsLocalRing.adicCompletionSmulAlgHom` lift a `G`-action on a local `k`-algebra `R` to `AdicCompletion (maximalIdeal R) R`, and conjugation by `IsDiscreteValuationRing.rationalAdicCompletionAlgEquiv` defines `IsDiscreteValuationRing.powerSeriesAutHom : G →* (k⟦X⟧ ≃ₐ[k] k⟦X⟧)`.
3. **`p`-group image in the Nottingham subgroup over `ZMod p`**: when `p` is prime, `k = ZMod p`, and `hG : IsPGroup p G`, every `g ∈ G` maps into `PowerSeries.nottinghamSubgroup (ZMod p)`, yielding `IsPGroup.dvrNottinghamSubgroupHom : G →* PowerSeries.nottinghamSubgroup (ZMod p)`.

**Main declarations**

- `PowerSeries.constantCoeff_algHom_apply_of_constantCoeff_eq_zero`, `PowerSeries.coeff_one_algHom_apply_of_constantCoeff_eq_zero`, `PowerSeries.nottinghamSubgroup`, `PowerSeries.addXSqAlgEquiv`, `PowerSeries.negXAlgEquivInt`: tangent chain rule on `A⟦X⟧`, the Nottingham subgroup `Aut₀(A⟦X⟧)`, and nontrivial positive and negative witnesses.
- `IsLocalRing.localQuotientSmulAlgHom`, `IsLocalRing.adicCompletionSmulAlgHom`, `IsDiscreteValuationRing.powerSeriesAutHom`, `IsDiscreteValuationRing.powerSeriesAutHom_apply_jet`, `IsDiscreteValuationRing.powerSeriesAutHom_injective`: induced `G`-action on truncated local quotients and adic completions, and equivariant formal power series representation.
- `IsPGroup.powerSeriesAutHom_mem_nottinghamSubgroup`, `IsPGroup.dvrNottinghamSubgroupHom`, `IsPGroup.dvrNottinghamSubgroupHom_apply_jet`, `IsPGroup.dvrNottinghamSubgroupHom_injective`: equivariant representation of a `p`-group into `PowerSeries.nottinghamSubgroup (ZMod p)`.

**Literature-linked results**

- *theorem, close match* — Proves coefficient criteria for Nottingham automorphisms and faithfulness of the formal-neighborhood representation of p-groups acting on equicharacteristic DVRs. (4 declarations; Camina 1997; Fesenko & Vostokov 1993; Serre 1968)

**Sources**: [Fesenko & Vostokov 1993](https://doi.org/10.1090/mmono/121), *Local Fields and Their Extensions*; [Camina 1997](https://doi.org/10.1006/jabr.1997.7082), *Subgroups of the Nottingham Group*; [Klopsch 2000](https://doi.org/10.1006/jabr.1999.8040), *Automorphisms of the Nottingham Group*; Serre 1968, *Corps locaux*


### Kaplansky–Baer Regular Submodules, Regular Elements, and Cyclic DVR Submodules

`PaperLib.RingTheory.DiscreteValuationRing.RegularSubmodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/RegularSubmodule.lean) · 29 public theorems · 2 definitions · 525 lines

This module develops Kaplansky–Vilenkin `p`-regular submodules, Baer `p`-regular elements, and the unit-power normal form of elements in cyclic submodules over discrete valuation rings, building on `PaperLib.RingTheory.DiscreteValuationRing.TorsionHeight`:

1. **`p`-regular submodules**: `Submodule.IsPRegular p W`, its reverse-inclusion characterization `Submodule.isPRegular_iff_le`, invariance under `R`-linear equivalences, `p`-regularity of complemented direct summands (`Submodule.isPRegular_of_isCompl`), and nontrivial witnesses on `ZMod 4 × ZMod 4` and `ZMod 8 × ZMod 2`.
2. **`p`-regular elements**: `Module.IsPRegularElem p x`, invariance under negation, units, and `R`-linear equivalences, intermediate height pinning, `p`-exponent and single-step characterizations on `p`-power torsion modules, and witnesses on `ZMod 4` and `ZMod 8 × ZMod 2`.
3. **Cyclic DVR submodules**: unit-power normal form `y = γ • (p ^ t) • x` (`t < Module.pExponent p x` under `p`-power torsion) for nonzero `y ∈ Submodule.span R {x}`.

**Main declarations**

- `Submodule.IsPRegular`, `Submodule.isPRegular_iff_le`, `LinearEquiv.isPRegular_map_iff`, `Submodule.isPRegular_of_isCompl`: `p`-regular submodules and direct summands.
- `Module.IsPRegularElem`, `Module.pHeight_pPow_smul_eq_of_add_eq`, `Module.isPRegularElem_iff_lt_pExponent`, `Module.isPRegularElem_iff_pHeight_pPow_pred_eq`: `p`-regular elements, height pinning, and `p`-exponent characterizations.
- `Submodule.eq_zero_or_exists_isUnit_pPow_smul_of_mem_span_singleton`, `Submodule.eq_zero_or_exists_lt_pExponent_isUnit_pPow_smul_of_mem_span_singleton`: unit-power factorization of elements in cyclic submodules over discrete valuation rings.

**Literature-linked results**

- *theorem, close match* — Proves direct-summand purity, height characterizations of Baer p-regular elements, and unit-uniformizer normal forms in cyclic DVR submodules. (4 declarations; Kaplansky 1954; Fuchs 1970)

**Sources**: [Kaplansky 1954](https://openalex.org/W1551313231), *Infinite Abelian groups*; [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian groups*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Truncated Residue Rings and Unramified Maximal Ideals

`PaperLib.RingTheory.DiscreteValuationRing.ResidueRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/ResidueRing.lean) · 57 public theorems · 13 definitions · 841 lines

This module develops the projective system of truncated residue rings $\mathrm{Res}(R, k) = R / \mathfrak{m}_R^k$ of a commutative local ring $R$, their local principal ideal ring structure, and the classification of all ideals of $\mathrm{Res}(R, k)$ over a discrete valuation ring by powers of a uniformizer up to exponent $k$. It further introduces the unramified-maximal-ideal condition $\mathfrak{m}_R S = \mathfrak{m}_S$ (`PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal`) for algebras of commutative local rings, bridges it with `Algebra.FormallyUnramified`, proves base change and free-module basis reduction to $\mathrm{Res}(S, k)$ and $\overline{S}$ together with ideal contraction $\varphi^{-1}(\mathfrak{m}_S^k) = \mathfrak{m}_R^k$, and evaluates these constructions on $\mathbb{Z}_p$ and $F\llbracket X \rrbracket$.

**Main definitions**

- `PaperLib.IsLocalRing.ResidueRing`, `PaperLib.IsLocalRing.toResidueRing`, `PaperLib.IsLocalRing.ResidueRing.castLE`, `PaperLib.IsLocalRing.ResidueRing.equivResidueField`: the $k$-th residue ring $\mathrm{Res}(R, k) = R / \mathfrak{m}_R^k$, quotient projection, transition homomorphisms, and level-$1$ isomorphism with `IsLocalRing.ResidueField R`.
- `PaperLib.IsLocalRing.ResidueRing.residueFieldEquivBase`, `PaperLib.IsLocalRing.ResidueRing.idealExp`: canonical residue-field identification $\overline{\mathrm{Res}(R, k)} \simeq \overline{R}$ ($k \ge 1$) and the unique generator exponent $0 \le j \le k$ of an ideal $I \le \mathrm{Res}(R, k)$ over a discrete valuation ring.
- `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal`: typeclass asserting that an algebra $R \to S$ of commutative local rings satisfies $\mathfrak{m}_R S = \mathfrak{m}_S$.
- `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal.tensorEquivResidueRing`, `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal.basisResidueRing`, `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal.tensorEquivResidueField`, `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal.basisResidueField`: base-change isomorphisms and reduced bases over $\mathrm{Res}(R, k)$ and $\overline{R}$.
- `PaperLib.PadicInt.residueRingEquivZModPow`, `PaperLib.PowerSeries.residueRingOneEquiv`: concrete residue-ring identifications for $\mathbb{Z}_p$ and $F\llbracket X \rrbracket$.

**Main results**

- `PaperLib.IsLocalRing.maximalIdeal_pow_ne_top`, `PaperLib.IsLocalRing.ResidueRing.isUnit_toResidueRing_iff`, `PaperLib.IsLocalRing.ResidueRing.maximalIdeal_eq`, `PaperLib.IsLocalRing.ResidueRing.residueFieldEquivBase_map_castLE`, `PaperLib.IsLocalRing.ResidueRing.ker_castLE`, `PaperLib.IsLocalRing.ResidueRing.ker_castLE_of_irreducible`, `PaperLib.IsLocalRing.ResidueRing.existsUnique_eq_span_pow`: local principal ideal ring structure, unit criterion, residue-field compatibility, transition kernels, and ideal classification $I = (\pi_k(\varpi)^j)$ ($0 \le j \le k$) over a discrete valuation ring.
- `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal.of_formallyUnramified`, `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal.formallyUnramified_of_isSeparable`, `PaperLib.PowerSeries.hasUnramifiedMaximalIdeal`, `PaperLib.PowerSeries.not_hasUnramifiedMaximalIdeal`: bridges with formal unramifiedness and formal power series positive/negative benchmarks.
- `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal.mem_maximalIdeal_pow_iff_repr`, `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal.comap_maximalIdeal_pow`, `PaperLib.IsLocalRing.HasUnramifiedMaximalIdeal.algebraMap_residueRing_injective`: coordinatewise characterization of $\mathfrak{m}_S^k$, ideal contraction $\varphi^{-1}(\mathfrak{m}_S^k) = \mathfrak{m}_R^k$, and injectivity of $\mathrm{Res}(R, k) \to \mathrm{Res}(S, k)$.
- `PaperLib.PadicInt.card_residueRing`, `PaperLib.PadicInt.residueField_residue`, `PaperLib.PadicInt.residueField_symm_toZMod`: explicit cardinality and residue-field formulas on $\mathbb{Z}_p$.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Serre 1968, *Corps locaux*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Local Syntomicity from Fiberwise Conditions over Dimension-One Local Domains

`PaperLib.RingTheory.DiscreteValuationRing.SyntomicFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/SyntomicFiber.lean) · 2 public theorems · 0 definitions · 182 lines

Over a local integral domain `R` of Krull dimension at most one (in particular, any discrete valuation ring) with maximal ideal `𝔪`, this module proves that a flat, finitely presented `R`-algebra `B` whose special fiber `𝔪.Fiber B` is locally standard syntomic of relative dimension `d` and whose generic fiber `(⊥ : Ideal R).Fiber B` has Krull dimension at most `d` admits a standard syntomic principal open neighborhood `Localization.Away g` of relative dimension `d` around every prime ideal `q` of `B` lying over `𝔪`.

**Main results**

- `exists_notMem_isStandardSyntomicOfRelativeDimension_of_krullDimLE_one`
- `exists_notMem_isStandardSyntomicOfRelativeDimension_of_isDiscreteValuationRing`

**Sources**: [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Residue Systems, Teichmüller Representatives, and Truncated $\pi$-Adic Expansions

`PaperLib.RingTheory.DiscreteValuationRing.Teichmuller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/Teichmuller.lean) · 50 public theorems · 9 definitions · 711 lines

This module develops systems of residue representatives $\tau : k_S \to S$ and multiplicative (Teichmüller) systems of residue representatives on a commutative local ring $S$ with residue field $k_S = S / \mathfrak{m}_S$. It bridges `TauCeti.teichmuller` to construct the canonical multiplicative Teichmüller system on any Henselian local ring with finite residue field, constructs the constant-series Teichmüller embedding on $F\llbracket X \rrbracket$, and proves existence and uniqueness of length-$k$ truncated $\pi$-adic digit expansions modulo $\mathfrak{m}_S^k$ in $S$ and in indexed function spaces $G \to S$, together with congruence invariance of operator ranges modulo $\mathfrak{m}_S^k$.

**Main definitions**

- `PaperLib.IsLocalRing.IsResidueSystem`, `PaperLib.IsLocalRing.residueSystem`, `PaperLib.IsLocalRing.IsMultiplicativeResidueSystem`: systems of residue representatives and multiplicative (Teichmüller) systems of residue representatives on commutative local rings.
- `PaperLib.IsLocalRing.henselianTeichmullerSystem`, `PaperLib.PowerSeries.teichmullerRep`: canonical multiplicative Teichmüller systems on Henselian local rings with finite residue field (bridging `TauCeti.teichmuller`) and on formal power series rings $F\llbracket X \rrbracket$.
- `PaperLib.IsLocalRing.piDigitSum`, `PaperLib.IsLocalRing.piDigits`: truncated $\pi$-adic digit sums and canonical length-$k$ digit tuples modulo $\mathfrak{m}_S^k$.
- `PaperLib.IsLocalRing.funPiDigitSum`, `PaperLib.IsLocalRing.funPiDigits`: pointwise $\pi$-adic digit sums and canonical coefficientwise digit families in $G \to S$.

**Main results**

- `PaperLib.LinearMap.sup_range_eq_of_sub_mem`: congruence invariance $\mathrm{im}(f) + P = \mathrm{im}(f') + P$ for $R$-linear maps congruent modulo a submodule $P$.
- `PaperLib.IsLocalRing.isMultiplicativeResidueSystem_henselianTeichmullerSystem`, `PaperLib.PowerSeries.isMultiplicativeResidueSystem`: multiplicativity of the Henselian Teichmüller lift and of the constant-series embedding on $F\llbracket X \rrbracket$.
- `PaperLib.IsLocalRing.piDigitSum_succ`, `PaperLib.IsLocalRing.isUnit_piDigitSum`, `PaperLib.IsLocalRing.piDigitSum_eq_of_dvd_sub_of_isRegular`, `PaperLib.IsLocalRing.existsUnique_piDigitSum_sub_mem_pow`: Horner recurrence, unit criterion, regularity-based digit uniqueness, and unique truncated $\pi$-adic expansions modulo $\mathfrak{m}_S^k$.
- `PaperLib.IsLocalRing.existsUnique_funPiDigitSum_sub_mem_pow`, `PaperLib.IsLocalRing.sup_range_sum_funPiDigitSum_eq`: unique pointwise truncated $\pi$-adic expansions in $G \to S$ and operator-image congruence modulo $\mathfrak{m}_S^k$.

**Literature-linked results**

- *theorem, close match* — Proves multiplicativity of the Henselian Teichmüller lift and existence and uniqueness of truncated π-adic digit expansions. (4 declarations; Teichmüller 1937; Serre 1979; Hazewinkel 2012)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Teichmüller 1937](https://doi.org/10.1515/crll.1937.176.141), *Diskret bewertete perfekte Körper mit unvollkommenem Restklassenkörper.*; [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*


### Torsion Exponent, Divisibility Height, and Finite-Height Modules over DVRs

`PaperLib.RingTheory.DiscreteValuationRing.TorsionHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/TorsionHeight.lean) · 79 public theorems · 5 definitions · 797 lines

This module develops the divisibility and torsion filtrations associated with an element `p` of a commutative (semi)ring `R` acting on an `R`-module `M`, specialized to uniformizers of discrete valuation rings:

1. **Uniformizer factorization, extended multiplicity, and `p`-power torsion**: monotonicity and directed supremum characterization of `p ^ k`-torsion submodules (`Module.IsTorsion' M (Submonoid.powers p)`), unit-power factorization in a discrete valuation ring, agreement of `emultiplicity p α` with `IsDiscreteValuationRing.addVal R α`, invertibility of `1 - γ * p ^ t` and `1 - p ^ t * γ` (`t ≥ 1`), and equivalence of `Module.IsTorsion R M` with `p`-power torsion.
2. **Filtered height-exponent submodules, `p`-exponent, and `p`-height**: the submodules `M^s_k = p^s M ⊓ M[p^k]` (`Submodule.pHeightExpSubmodule`), the `p`-exponent `Module.pExponent` (bridged to `Submodule.pOrder`), the `p`-height `Module.pHeight` and relative `p`-height `Submodule.pHeightRelative` valued in `ℕ∞`, their invariance under units and `R`-linear equivalences, and their ultrametric inequalities.
3. **Finite `p`-height (`p`-reduced) modules**: `Module.HasFinitePHeight`, its equivalence with vanishing intersection `⨅ s, p^s M = ⊥` and `(p)`-adic Hausdorffness `IsHausdorff (Ideal.span {p}) M`, sufficient condition from bounded divisibility `p^m M = ⊥`, and nontrivial positive and negative witnesses on `ZMod 2`.

**Main declarations**

- `Module.isTorsion'_powers_iff_iSup_torsionBy_eq_top`, `IsDiscreteValuationRing.exists_eq_pow_mul_unit_of_irreducible`, `IsDiscreteValuationRing.emultiplicity_eq_addVal`, `Module.isTorsion_iff_isTorsion'_powers`: supremum characterization of `p`-power torsion, unit-power factorization, multiplicity-valuation agreement, and equivalence of DVR torsion with `p`-power torsion.
- `Submodule.pHeightExpSubmodule`, `LinearEquiv.map_pHeightExpSubmodule`: the bigraded family `M^s_k = (p ^ s • ⊤) ⊓ Submodule.torsionBy R M (p ^ k)` and its `R`-linear invariance.
- `Module.pExponent`, `Module.pExponent_eq_pOrder`, `LinearEquiv.pExponent_apply`: element `p`-exponent, agreement with `Submodule.pOrder` on `p`-power torsion modules, and ultrametricity.
- `Module.pHeight`, `Submodule.pHeightRelative`, `LinearEquiv.pHeight_apply`, `LinearEquiv.pHeightRelative_map`: element `p`-height and relative submodule `p`-height in `ℕ∞`.
- `Module.HasFinitePHeight`, `Module.hasFinitePHeight_iff_iInf_pPow_smul_top_eq_bot`, `Module.hasFinitePHeight_iff_isHausdorff`, `LinearEquiv.hasFinitePHeight_iff`: finite `p`-height (`p`-reduced) modules and equivalence with `(p)`-adic Hausdorffness.

**Literature-linked results**

- *theorem, close match* — Relates extended uniformizer multiplicity to DVR valuation and proves equivalence between finite p-height, trivial filtration intersection, and Hausdorffness. (3 declarations; Kaplansky 1954; Fuchs 1970; Matsumura 1987)

**Sources**: [Kaplansky 1954](https://openalex.org/W1551313231), *Infinite Abelian groups*; [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian groups*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Lengths of Principal Quotients and Torsion-Coinvariant Bounds over PIDs and DVRs

`PaperLib.RingTheory.DiscreteValuationRing.TorsionLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/TorsionLength.lean) · 26 public theorems · 2 definitions · 532 lines

This module develops Jordan–Hölder length formulas for principal quotients and sharp inequalities comparing torsion submodules `Submodule.torsionBy R M a`, coinvariant quotients `M ⧸ (a • ⊤)`, and residue-field dimensions over principal ideal domains and discrete valuation rings, building on `TauCeti.RingTheory.Length` (in particular `TauCeti.length_residueField_eq_one` and `TauCeti.length_quotient_maximalIdeal_eq_one`) and `Mathlib.RingTheory.OrderOfVanishing.Noetherian`:

1. **Simplicity and Jordan–Hölder length of principal quotients**: simplicity of the residue field `IsLocalRing.ResidueField A` over any commutative local ring `A`, simplicity of `R ⧸ (p)` over a principal ideal ring for irreducible `p`, the length formula `Module.length R (R ⧸ (p ^ n)) = n` over a principal ideal domain, and the discrete valuation ring identities `Module.length R (R ⧸ (a)) = IsDiscreteValuationRing.addVal R a = emultiplicity π a` for all `a ∈ R` (finite whenever `a ≠ 0`).
2. **Torsion-coinvariant length comparison over PIDs**: equality `Module.length R M[a] = Module.length R (M ⧸ a • ⊤)` on finite-length modules, finiteness of Jordan–Hölder length for finitely generated torsion modules over a principal ideal domain, and the inequality `Module.length R M[a] ≤ Module.length R (M ⧸ a • ⊤)` for all finitely generated modules over a principal ideal domain.
3. **Uniformizer-power coinvariant and torsion bounds over DVRs**: subadditivity `Module.length R (M ⧸ (π ^ α) • ⊤) ≤ α * Module.length R (M ⧸ π • ⊤)` over any commutative ring, the residue-dimension identity `Module.length R (M ⧸ π • ⊤) = Module.finrank κ(R) (κ(R) ⊗[R] M)`, and the resulting `ℕ∞`- and `ℕ`-valued upper bounds on `M[π ^ α]` and `M ⧸ (π ^ α) • ⊤` for finitely generated modules over a discrete valuation ring.

**Main declarations**

- `IsLocalRing.instSimpleModuleResidueField`, `Module.isSimpleModule_quotient_span_of_irreducible`, `Module.length_quotient_span_pow_of_irreducible`: simplicity of `IsLocalRing.ResidueField A` and `R ⧸ Ideal.span {p}`, and length `n` of `R ⧸ Ideal.span {p ^ n}` over a PID.
- `IsDiscreteValuationRing.length_quotient_span_pow`, `IsDiscreteValuationRing.length_quotient_span_eq_addVal`, `IsDiscreteValuationRing.length_quotient_span_eq_emultiplicity`, `IsDiscreteValuationRing.length_quotient_span_ne_top`, `IsDiscreteValuationRing.isFiniteLength_quotient_span`: length formulas and finiteness for principal quotients over a discrete valuation ring.
- `Module.length_torsionBy_eq_length_quotient_smul_top_of_ne_top`, `Module.isFiniteLength_of_isTorsion_of_pid`, `Module.length_torsionBy_le_length_quotient_smul_top`, `Module.toNat_length_torsionBy_le_toNat_length_quotient_smul_top`: torsion-coinvariant length equality on finite-length modules and inequality on finitely generated PID modules.
- `Module.length_quotient_pow_smul_top_le`, `IsDiscreteValuationRing.length_quotient_smul_top_eq_finrank_tensorProduct`, `IsDiscreteValuationRing.length_quotient_pow_smul_top_le_mul_finrank_tensorProduct`, `IsDiscreteValuationRing.length_torsionBy_pow_le_mul_finrank_tensorProduct`, `IsDiscreteValuationRing.toNat_length_quotient_pow_le_mul_finrank_tensorProduct`, `IsDiscreteValuationRing.toNat_length_torsionBy_pow_le_mul_finrank_tensorProduct`: uniformizer coinvariant residue-dimension formula and torsion/coinvariant length bounds over a DVR.

**Literature-linked results**

- *theorem, close match* — Proves length formulas length_R(R/(ϖ^n)) = n and length_R(R/(x)) = v(x) over DVRs together with torsion-coinvariant length equalities and residue-rank bounds. (6 declarations; Fulton 1998; Eisenbud 1995; Bourbaki 1989)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Truncated Cyclic Rank and Cyclic-Quotient Splitting over Discrete Valuation Rings

`PaperLib.RingTheory.DiscreteValuationRing.TorsionRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/TorsionRank.lean) · 37 public theorems · 5 definitions · 1,443 lines

This module develops the truncated cyclic rank `IsDiscreteValuationRing.torsionRankGt R ϖ t M` (`ρ_t(M) = dim_{κ(R)}(κ(R) ⊗_R ϖ^t M)`) and the exact-sequence and cyclic-summand splitting calculus for finitely generated modules over discrete valuation rings, building on `PaperLib.RingTheory.DiscreteValuationRing.TorsionHeight` and `PaperLib.RingTheory.DiscreteValuationRing.TorsionLength`:

1. **Truncated cyclic rank (`IsDiscreteValuationRing.torsionRankGt`)**: canonical definition as the `IsLocalRing.ResidueField R`-dimension of `κ(R) ⊗[R] ↥((ϖ ^ t) • ⊤)`, evaluation at `t = 0` and on subsingletons, invariance under `R`-linear equivalences, antitonicity in `t`, additivity on binary and finite indexed products, Nakayama vanishing criterion `ρ_t(M) = 0 ↔ (ϖ ^ t) • ⊤ = ⊥`, evaluation on cyclic quotients `R ⧸ Ideal.span {ϖ ^ d}` and finite cyclic decompositions, positivity criterion via `Module.pExponent`, and Jordan–Hölder length summation formulas.
2. **Monotonicity and exact-sequence shift inequalities**: surjective monotonicity over any local ring, injective monotonicity over a discrete valuation ring, and `t ↦ t + e` shift bounds across exact sequences `K → A → B` when `(ϖ ^ e) • ⊤ = ⊥` holds on `K` or on `B`.
3. **Cyclic-quotient surjection splitting and exponent shift calculus**: direct-summand splitting of elements attaining maximal `ϖ`-exponent, existence of a complementary cyclic summand mapping surjectively under `f : A →ₗ[R] R ⧸ Ideal.span {ϖ ^ c}`, induced short exact sequence on `LinearMap.ker f`, kernel shift bounds for `torsionRankGt`, and preservation of `Module.pExponent` under `R`-linear maps modulo bounded direct-sum complements.
4. **Concrete `p`-adic examples (`PadicInt`)**: explicit evaluations of `torsionRankGt`, Jordan–Hölder length, and sharp kernel-shift examples on `(ℤ_[p] ⧸ Ideal.span {(p : ℤ_[p]) ^ 3}) × (ℤ_[p] ⧸ Ideal.span {(p : ℤ_[p])})`.

**Main declarations**

- `IsDiscreteValuationRing.torsionRankGt`, `LinearEquiv.torsionRankGt_eq`, `IsDiscreteValuationRing.torsionRankGt_antitone`, `IsDiscreteValuationRing.torsionRankGt_prod`, `IsDiscreteValuationRing.torsionRankGt_pi`, `IsDiscreteValuationRing.torsionRankGt_eq_zero_iff`, `IsDiscreteValuationRing.torsionRankGt_quotient_span_pow`, `IsDiscreteValuationRing.torsionRankGt_pi_quotient_span_pow`, `IsDiscreteValuationRing.torsionRankGt_pos_iff_exists_pExponent_gt`, `IsDiscreteValuationRing.length_eq_sum_torsionRankGt`, `IsDiscreteValuationRing.toNat_length_le_mul_torsionRankGt_zero`: truncated cyclic rank `ρ_t(M)`, structural properties, cyclic counting, and Jordan–Hölder length identities.
- `IsDiscreteValuationRing.torsionRankGt_le_of_surjective`, `IsDiscreteValuationRing.torsionRankGt_le_of_injective`, `IsDiscreteValuationRing.torsionRankGt_add_le_of_exact_of_ker_annihilated`, `IsDiscreteValuationRing.torsionRankGt_add_le_of_exact_of_coker_annihilated`: monotonicity and exact-sequence shift inequalities for `torsionRankGt`.
- `IsDiscreteValuationRing.exists_isCompl_span_of_pExponent_eq_max`, `IsDiscreteValuationRing.exists_cyclic_summand_surj_of_surj_quotient_span_pow`, `IsDiscreteValuationRing.torsionRankGt_le_ker_add_one_of_surj_quotient_span_pow`, `IsDiscreteValuationRing.torsionRankGt_ker_add_le_sub_one_of_surj_quotient_span_pow`, `IsDiscreteValuationRing.torsionRankGt_ker_add_le_sub_one_of_max_ord_image`, `IsDiscreteValuationRing.pExponent_map_smul_add_eq_sub_of_gt_exp`, `IsDiscreteValuationRing.pExponent_map_eq_sub_of_gt_exp`: cyclic-summand splitting, kernel rank comparisons, and `ϖ`-exponent preservation under linear maps.
- `PadicInt.torsionRankGt_prod_quotient_cube_one`, `PadicInt.length_prod_quotient_cube_one`, `PadicInt.projCubeToSq`, `PadicInt.torsionRankGt_ker_proj_cube_to_sq_eq`: explicit evaluations and sharp splitting examples over `ℤ_[p]`.

**Literature-linked results**

- *theorem, close match* — Establishes monotonicity, invariant-factor counting formulas, finite cyclic decomposition of finitely generated torsion DVR modules, and exponent positivity criteria for truncated cyclic ranks. (4 declarations; Kaplansky 1954; Fuchs 1970; Bourbaki 1998)

**Sources**: [Kaplansky 1954](https://openalex.org/W1551313231), *Infinite Abelian groups*; [Fuchs 1970](https://openalex.org/W591591544), *Infinite Abelian groups*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Relative Quotients and Virtual Length of Lattices over PIDs and DVRs

`PaperLib.RingTheory.DiscreteValuationRing.VirtualLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DiscreteValuationRing/VirtualLength.lean) · 48 public theorems · 7 definitions · 808 lines

This module introduces the relative quotient `PaperLib.Submodule.relativeQuotient Λ₁ Λ₂ = Λ₁ ⧸ Λ₂.comap Λ₁.subtype` and the signed virtual Jordan–Hölder length `PaperLib.Submodule.virtualLength Λ₁ Λ₂ ∈ ℤ` of submodules, and develops their cocycle, monotonicity, invariance, and uniformizer-scaling theory for full `R`-lattices (`Submodule.IsFullLattice`) over principal ideal domains and discrete valuation rings, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Submodule.relativeQuotient`, `PaperLib.Submodule.relativeQuotientInfRightLinearEquiv`, `PaperLib.Submodule.relativeQuotientInfLeftLinearEquiv`, `PaperLib.Submodule.relativeQuotientMapLinearEquiv`: relative quotient `Λ₁ ⧸ (Λ₁ ⊓ Λ₂)` and its canonical `R`-linear equivalences.
- `PaperLib.Submodule.virtualLength`: signed virtual Jordan–Hölder length of two `R`-submodules in `ℤ`.

**Main results**

- `PaperLib.Submodule.isFullLattice_iff_fg_free_and_span_eq_top`, `PaperLib.Submodule.isFullLattice_iff_free_and_span_eq_top`, `PaperLib.Submodule.IsFullLattice.exists_ne_zero_smul_le`, `PaperLib.Submodule.IsFullLattice.length_relativeQuotient_ne_top`, `PaperLib.Submodule.IsFullLattice.virtualLength_eq_sub_of_le`, `PaperLib.Submodule.IsFullLattice.virtualLength_eq_sub_of_ge`, `PaperLib.Submodule.IsFullLattice.virtualLength_add_virtualLength`, `PaperLib.Submodule.IsFullLattice.virtualLength_mono`, `PaperLib.Submodule.virtualLength_smul_units`: PID lattice characterizations, finiteness, reference-lattice independence, Chasles cocycle law, monotonicity, and `Kˣ`-homothety invariance.
- `PaperLib.Submodule.IsFullLattice.zpow_smul`, `PaperLib.Submodule.IsFullLattice.units_smul_zpow_smul`, `PaperLib.IsDiscreteValuationRing.length_relativeQuotient_pow_smul`, `PaperLib.IsDiscreteValuationRing.virtualLength_pow_smul_self`, `PaperLib.IsDiscreteValuationRing.virtualLength_zpow_neg_smul_left`, `PaperLib.IsDiscreteValuationRing.virtualLength_zpow_smul_right`, `PaperLib.IsDiscreteValuationRing.virtualLength_units_smul_zpow_smul_left`, `PaperLib.IsDiscreteValuationRing.virtualLength_zpow_neg_smul_le`, `PaperLib.IsDiscreteValuationRing.le_virtualLength_zpow_neg_smul`: DVR uniformizer scaling laws and scaled-lattice sandwich bounds.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Serre 1968, *Corps locaux*


