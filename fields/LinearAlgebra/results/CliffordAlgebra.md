# Clifford Algebra

Area `PaperLib.LinearAlgebra.CliffordAlgebra` of DeepMind's PaperLib: 34 modules, 1,616 public theorems, 353 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArfDickson` | 14 | Characteristic-2 Arf Invariant and Dickson Orientation Character |
| `ArfGaussSum` | 18 | Characteristic-2 Arf Invariant Gauss Sum and Lagrangian Vanishing |
| `BerezinIntegral` | 30 | Characteristic-Free Berezin–Clifford Integration and Supertrace/Trace Dichotomy |
| `BivectorExponential` | 51 | Spinor Annihilators, Divided Bivector Exponentials, and the Cartan Big-Cell Theorem |
| `Bogolyubov` | 32 | Graded Derivations, Bogolyubov Automorphisms, and Bogolyubov Derivations of Clifford Algebras |
| `BourguignonGauduchonSpin/BourguignonGauduchonMetricGaugeSpinorIsometry` | 116 | Bourguignon–Gauduchon Metric Gauge and Spinor Isometry |
| `CasimirArf` | 41 | Symplectic Polar Frames, Étale Star Folding, and Casimir–Arf Quadratic Centers |
| `CharFreeBasis` | 65 | Characteristic-Free Faithfulness, Parity Transport, and Basis of Clifford Algebras |
| `ChevalleyPairing` | 15 | The Rank-`8` Cartan–Plücker Quadric and the Chevalley–Cartan Spinor Bilinear Form |
| `ComplexInteger` | 44 | Complex Integer Subrings, Monomial Groups, and Quotient Obstructions |
| `CrossStackInterop/BivectorSpinBridge` | 47 | Cross-Stack Interoperability Bridge for Bivectors, Even Clifford Subalgebras, and Spin Groups |
| `DiracGamma` | 92 | Four-Dimensional Minkowski Dirac Matrices, Adjoint Bilinears, and Closed-Chain Spectral Algebra |
| `DiracSpinor` | 14 | Integral Dirac Spinor Representations of Complexified Clifford Algebras |
| `EuclideanThreeDuality` | 73 | Three-Dimensional Euclidean Clifford Algebra and Vector--Bivector Duality |
| `EvenCentralizer` | 15 | Centralizers of Even Clifford Subalgebras and Characteristic-2 Full Centers |
| `Grade` | 61 | Fixed-grade subspaces and grade projections of a Clifford algebra |
| `GradedTensor` | 25 | `ZMod 2`-Graded Tensor Superalgebras and the Graded Chevalley Product Isomorphism |
| `HyperbolicMatrix` | 80 | Hyperbolic-Plane Matrix Periodicity for Clifford Algebras |
| `InfiniteLocallyMatrix` | 10 | Infinite-Dimensional Clifford Algebras as Locally Matrix Algebras |
| `InnerProduct` | 27 | Euclidean Quadratic Forms and Grade Reduction in Real Inner-Product Clifford Algebras |
| `OrderedBasis` | 23 | Subspace Clifford algebras and PBW ordered-product basis |
| `PatodiSupertrace` | 19 | Exterior Operator Supertrace and Patodi's Chirality Supertrace Theorem |
| `PureSpinor` | 15 | Cartan Pure Spinors: Isotropic Grassmannian Bijection, Weyl Parity, and Low-Rank Purity |
| `Similitude` | 91 | Even-Clifford Similitude Functoriality, Proper Similitudes, and the General Spin Group |
| `SpinCGradeInterop/CliffordGradeSpinCOrthogonalBridge` | 75 | Interoperability between Clifford Grades, Spin Adjoint Actions, and `Spinᶜ` Exact Sequences |
| `SpinorChart` | 82 | Pfaffian Spinor Charts, Hyperbolic Cayley Transforms, and Infinitesimal Chart Actions |
| `SubspaceCentralizer` | 2 | Centralizers of Even-Dimensional Nondegenerate Subspace Clifford Algebras |
| `SymplecticClifford/Basic` | 66 | Symplectic Clifford Algebras: Presentation, Ideal Quotient, Universal Property, and Collapses |
| `SymplecticClifford/WeylEquiv` | 57 | Standard Symplectic Forms, Weyl Algebra Isomorphism, and Characteristic-Zero Obstructions |
| `TwoZero` | 27 | Two-Dimensional Positive-Definite Real Clifford Algebra |
| `Vahlen/CliffordTransformer` | 53 | Clifford–Vahlen Transformers, Vector Similitudes, and Maks's Rank-Four Obstruction |
| `Vahlen/MoebiusDistortion` | 83 | Fractional Linear Clifford–Möbius Distortion and Poincaré Ball Invariance |
| `Vahlen/PseudoDeterminant` | 54 | Ahlfors Adjugate and Pseudo-Determinant for $2 \times 2$ Matrices over Rings with Anti-Involution |
| `Vahlen/VahlenGroup` | 99 | The Precise Form of Ahlfors's Clifford–Vahlen Matrix Theorem |

### Characteristic-2 Arf Invariant and Dickson Orientation Character

`PaperLib.LinearAlgebra.CliffordAlgebra.ArfDickson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/ArfDickson.lean) · 14 public theorems · 3 definitions · 918 lines

Building on `PaperLib.LinearAlgebra.CliffordAlgebra.CasimirArf`, this module proves parts (2) and (3) of the main Casimir–Arf–Dickson theorem (`\label{thm:ca-arf-dickson-main}`):

1. **Characteristic-`2` center and Arf invariant**: Over any commutative ring `R` with `2 = 0` and symplectic polar basis of positive half-rank `0 < m`, `Subalgebra.center R (even Q)` equals `Algebra.adjoin R {casimirArf}` (of dimension `2` over a field `K` of characteristic `2`). Quadratic isometries shift `arfScalar` by an Artin–Schreier element in `(ExpChar.artinSchreierHom K 2).range`, defining `QuadraticForm.arfInvariant`, additive under orthogonal direct sums and separating `zmod2HyperbolicForm` from `zmod2AnisotropicForm` over `ZMod 2` despite identical `polarBilin`.
2. **Dickson orientation character**: Over any characteristic-`2` integral domain `R` (such as any field `K` of characteristic `2`) and symplectic polar basis (`0 < m`), `dicksonHom : orthogonalGroup Q →* Multiplicative (ZMod 2)` sends every reflection to `Multiplicative.ofAdd 1` (witnessed over `ZMod 2` by a determinant-`1` reflection).

**Main declarations**

- `CliffordAlgebra.center_even_eq_adjoin_casimirArf_of_charTwo`, `CliffordAlgebra.center_even_eq_adjoin_casimirArf`, `CliffordAlgebra.finrank_center_even_charTwo`: characteristic-`2` center `Z(Cl_0(M, Q)) = K[z]` of dimension `2`.
- `CliffordAlgebra.arfScalar_sub_mem_artinSchreier`, `QuadraticForm.arfInvariant`, `QuadraticForm.arfInvariant_eq_of_isometryEquiv`, `QuadraticForm.arfInvariant_prod`, `QuadraticForm.not_nonempty_isometryEquiv_zmod2`: intrinsic Arf invariant in `K ⧸ ℘(K)`, orthogonal-sum additivity, and `ZMod 2` non-isometry witness.
- `CliffordAlgebra.dicksonHom`, `CliffordAlgebra.dicksonHom_reflectionOrthogonal`, `CliffordAlgebra.zmod2HyperbolicReflection_det_one_and_dicksonHom`: Dickson scalar equations, bundled Dickson homomorphism, and `ZMod 2` determinant-`1` reflection witness.

**Literature-linked results**

- *theorem, exact match* — Intrinsic Arf invariant in K ⧸ ℘(K) and Dickson's orthogonal orientation character O(Q) →* Multiplicative (ZMod 2) in characteristic 2. (2 declarations; Knus 1991; Scharlau 1985; Chevalley 1997)
- *theorem, exact match* — 2-dimensionality of Z(Cl_0(Q)) in characteristic 2, isometry invariance and orthogonal-sum additivity of the Arf invariant, non-isometry of hyperbolic and anisotropic F_2-planes, and nontriviality of Dickson's invariant on reflections. (7 declarations; Knus 1991; Scharlau 1985; Bourbaki 2007)

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*


### Characteristic-2 Arf Invariant Gauss Sum and Lagrangian Vanishing

`PaperLib.LinearAlgebra.CliffordAlgebra.ArfGaussSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/ArfGaussSum.lean) · 18 public theorems · 3 definitions · 448 lines

This module develops the canonical `ZMod 2`-valued Arf invariant of nondegenerate quadratic forms over `ZMod 2`, its Arf--Brown Gauss-sum evaluation over `ℤ` and `ℂ`, and its vanishing in the presence of a totally singular Lagrangian subspace.

**Main results**

- `QuadraticForm.hasSymplecticPolarBasis_of_nondegenerate`: over any characteristic-`2` field, every finite-dimensional quadratic form with nondegenerate polar bilinear form admits a symplectic polar basis.
- `QuadraticForm.finrank_eq_two_mul_of_isSymplecticPolarFrame`: a vector space admitting a basis indexed by `Fin m ⊕ Fin m` has dimension `2 * m`.
- `QuadraticForm.zmod2EquivArfQuotient` and `QuadraticForm.arfInvariantZMod2`: canonical identification `ZMod 2 ≃+ ZMod 2 ⧸ ℘(ZMod 2)` and the resulting `ZMod 2`-valued Arf invariant, together with coordinate evaluation, isometry invariance, and orthogonal-sum additivity.
- `QuadraticForm.sum_neg_one_pow_eq_arfInvariantZMod2` and `QuadraticForm.sum_complex_neg_one_pow_eq_arfInvariantZMod2`: the Arf--Brown Gauss-sum identity `∑ x : V, (-1) ^ (Q x).val = (-1) ^ (Q.arfInvariantZMod2 h).val * 2 ^ (finrank / 2)` over `ℤ` and `ℂ`.
- `QuadraticForm.sum_neg_one_pow_eq_two_pow_of_totallySingularLagrangian` and `QuadraticForm.arfInvariantZMod2_eq_zero_of_exists_totallySingularLagrangian`: if a nondegenerate quadratic form over `ZMod 2` admits a totally singular subspace of half the ambient dimension, its Gauss sum equals `2 ^ (finrank / 2)` and its Arf invariant vanishes.
- Concrete evaluations on `zmod2HyperbolicForm` (Arf invariant `0`) and `zmod2AnisotropicForm` (Arf invariant `1`, hence admitting no totally singular Lagrangian subspace).

**Literature-linked results**

- *theorem, exact match* — Canonical ZMod 2-valued Arf invariant of nondegenerate finite-dimensional quadratic spaces over F_2. (2 declarations; Brown 1972; Scharlau 1985)
- *theorem, exact match* — Existence of symplectic polar bases, the Arf-Brown quadratic Gauss-sum identity over ℤ and ℂ, and vanishing of the Arf invariant when a half-dimensional totally singular subspace exists. (7 declarations; Brown 1972; Scharlau 1985)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Brown 1972](https://doi.org/10.2307/1970804), *Generalizations of the Kervaire Invariant*


### Characteristic-Free Berezin–Clifford Integration and Supertrace/Trace Dichotomy

`PaperLib.LinearAlgebra.CliffordAlgebra.BerezinIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/BerezinIntegral.lean) · 30 public theorems · 2 definitions · 610 lines

Over an arbitrary commutative ring `R`, this module constructs the characteristic-free Berezin–Clifford top-degree integral `CliffordAlgebra.berezinIntegral` via Bourbaki's change-of-form isomorphism along the explicit upper-triangular bilinear lift `CliffordAlgebra.upperTriangularBilin`, establishes its invariance under arbitrary bilinear lifts, filtration and parity vanishing, grade-involution, reversal, and basis-change scaling laws, and `Q`-independent determinant formula, and proves the even/odd supertrace vs. cyclic-trace dichotomy:

1. **Upper-triangular bilinear lifts and finite-card filtration stabilization**:
- `CliffordAlgebra.upperTriangularBilin`, `CliffordAlgebra.upperTriangularBilin_basis_apply`, `CliffordAlgebra.upperTriangularBilin_toQuadraticMap`, and `CliffordAlgebra.filtration_eq_top_of_card_basis`.
2. **Characteristic-free Berezin–Clifford integral, lift invariance, and determinant law**:
- `CliffordAlgebra.berezinIntegral`, `CliffordAlgebra.topIntegral_comp_changeForm`, `CliffordAlgebra.topIntegral_changeForm_apply`, `CliffordAlgebra.topIntegral_equivExterior`, `CliffordAlgebra.berezinIntegral_eq_zero_of_mem_filtration`, `CliffordAlgebra.berezinIntegral_eq_zero_of_mem_evenOdd_ne`, `CliffordAlgebra.berezinIntegral_ofFn_ι`, `CliffordAlgebra.berezinIntegral_involute`, `CliffordAlgebra.berezinIntegral_reverse`, and `CliffordAlgebra.berezinIntegral_basis_change`.
3. **Even/odd supertrace vs. cyclic-trace dichotomy and `[Nontrivial]` separation witnesses**:
- `CliffordAlgebra.berezinIntegral_eq_zero_of_mem_evenOdd_one_of_even`, `CliffordAlgebra.berezinIntegral_mul_comm_koszul_of_even`, `CliffordAlgebra.berezinIntegral_supercommutator_eq_zero_of_even`, `CliffordAlgebra.berezinIntegral_eq_zero_of_mem_evenOdd_zero_of_odd`, `CliffordAlgebra.berezinIntegral_mul_comm_of_odd`, `CliffordAlgebra.exists_berezinIntegral_fin_two_not_cyclic`, and `CliffordAlgebra.berezinIntegral_fin_one_witness`.

**Main declarations**

- `CliffordAlgebra.upperTriangularBilin`, `CliffordAlgebra.upperTriangularBilin_basis_apply`, `CliffordAlgebra.upperTriangularBilin_toQuadraticMap`, `CliffordAlgebra.filtration_eq_top_of_card_basis`
- `CliffordAlgebra.berezinIntegral`, `CliffordAlgebra.topIntegral_comp_changeForm`, `CliffordAlgebra.topIntegral_changeForm_apply`, `CliffordAlgebra.topIntegral_equivExterior`
- `CliffordAlgebra.berezinIntegral_eq_zero_of_mem_filtration`, `CliffordAlgebra.berezinIntegral_eq_zero_of_mem_evenOdd_ne`, `CliffordAlgebra.berezinIntegral_ofFn_ι`, `CliffordAlgebra.berezinIntegral_ofFn_basis`, `CliffordAlgebra.berezinIntegral_involute`, `CliffordAlgebra.berezinIntegral_reverse`, `CliffordAlgebra.berezinIntegral_basis_change`
- `CliffordAlgebra.berezinIntegral_mul_comm_koszul_of_even`, `CliffordAlgebra.berezinIntegral_supercommutator_eq_zero_of_even`, `CliffordAlgebra.berezinIntegral_mul_comm_of_odd`
- `CliffordAlgebra.berezinIntegral_fin_two_swap`, `CliffordAlgebra.exists_berezinIntegral_fin_two_not_cyclic`, `CliffordAlgebra.berezinIntegral_fin_one_witness`

**Literature-linked results**

- *theorem, exact match* — Upper-triangular bilinear lift of a quadratic form on a free module and characteristic-free Berezin-Clifford top-degree integral. (2 declarations; Berline, Getzler & Vergne 1992; Bourbaki 2007; Mathai & Quillen 1986)
- *theorem, exact match* — Bilinear-lift invariance, exterior-top-form agreement when 2 is invertible, filtration vanishing, determinant formula on vector products, and basis-change transformation law for the Berezin-Clifford integral. (8 declarations; Berline, Getzler & Vergne 1992; Bourbaki 2007; Meinrenken 2013)

**Sources**: [Berline, Getzler & Vergne 1992](https://doi.org/10.1007/978-3-642-58088-8), *Heat Kernels and Dirac Operators*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Meinrenken 2013](https://doi.org/10.1007/978-3-642-36216-3), *Clifford Algebras and Lie Theory*; [Mathai & Quillen 1986](https://doi.org/10.1016/0040-9383(86)90007-8), *Superconnections, Thom classes, and equivariant differential forms*


### Spinor Annihilators, Divided Bivector Exponentials, and the Cartan Big-Cell Theorem

`PaperLib.LinearAlgebra.CliffordAlgebra.BivectorExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/BivectorExponential.lean) · 51 public theorems · 6 definitions · 854 lines

Given a quadratic module `(V, Q)` over a commutative ring `K` and a polarization `P : TauCeti.SpinPolarizationData Q` (with even specialization `P.line = ⊥`), this module defines spinor annihilators `spinorAnnihilator` dual to `spinorNullSpace`, constructs the intrinsic characteristic-free divided exterior exponential `ExteriorAlgebra.bivectorExp` of a bivector `β : ⋀[K]^2 W` together with its isotropic graph `bivectorGraph`, and proves the characteristic-free Cartan big-cell theorem for `IsPureSpinor` over arbitrary fields.

**Main declarations**

- `TauCeti.SpinPolarizationData.spinorAnnihilator`, `TauCeti.SpinPolarizationData.le_spinorNullSpace_iff_mem_spinorAnnihilator`
- `TauCeti.SpinPolarizationData.spinorNullSpace_basis_univ`, `TauCeti.SpinPolarizationData.isPureSpinor_basis_univ`
- `ExteriorAlgebra.bivectorExp`, `ExteriorAlgebra.contractLeft_bivectorExp`, `ExteriorAlgebra.eq_bivectorExp_of_algebraMapInv_of_contractLeft`, `ExteriorAlgebra.bivectorExp_basis_prod`, `ExteriorAlgebra.bivectorExp_add`, `ExteriorAlgebra.proj_two_bivectorExp`
- `TauCeti.SpinPolarizationData.bivectorGraph`, `TauCeti.SpinPolarizationData.bivectorGraphEquiv`, `TauCeti.SpinPolarizationData.spinorNullSpace_bivectorExp`, `TauCeti.SpinPolarizationData.isTotallyIsotropic_bivectorGraph`
- `TauCeti.SpinPolarizationData.isPureSpinor_bivectorExp`, `TauCeti.SpinPolarizationData.isPureSpinor_iff_exists_bivectorExp`, `TauCeti.SpinPolarizationData.existsUnique_bivectorExp_of_isPureSpinor`

**Literature-linked results**

- *theorem, exact match* — Spinor annihilator submodule, characteristic-free divided bivector exponential in the exterior algebra, and isotropic bivector graph subspace. (6 declarations; Chevalley 1997; Meinrenken 2013; Bourbaki 2007)
- *theorem, exact match* — Galois duality between spinor null-spaces and annihilators, divided-exponential contraction and multiplicativity identities, total isotropy of bivector graphs, and Cartan's big-cell theorem for pure spinors. (14 declarations; Chevalley 1997; Meinrenken 2013; Bourbaki 2007)

**Sources**: [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; [Meinrenken 2013](https://doi.org/10.1007/978-3-642-36216-3), *Clifford Algebras and Lie Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Graded Derivations, Bogolyubov Automorphisms, and Bogolyubov Derivations of Clifford Algebras

`PaperLib.LinearAlgebra.CliffordAlgebra.Bogolyubov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/Bogolyubov.lean) · 32 public theorems · 8 definitions · 664 lines

This module develops general graded derivation and Bogolyubov theory for Clifford algebras `CliffordAlgebra Q` over commutative rings `R`:

1. **Generator extensionality and $\mathbb{Z}/2\mathbb{Z}$-graded derivations**: `CliffordAlgebra.derivation_ext_ι`, `CliffordAlgebra.derivation_ext_basis`, `CliffordAlgebra.IsEvenDerivation`, `CliffordAlgebra.IsOddDerivation`, generator characterizations `CliffordAlgebra.isEvenDerivation_iff_forall_ι` and `CliffordAlgebra.isOddDerivation_iff_forall_ι`, inner-derivation parities, and the canonical direct-sum decomposition `CliffordAlgebra.eq_even_add_odd_derivation` when `2` is invertible.
2. **Bogolyubov automorphisms and Bogolyubov derivations**: `CliffordAlgebra.bogolyubovAut` extending a `Q`-isometry `V ≃ₗ[R] V` and `CliffordAlgebra.bogolyubovDeriv` extending a `QuadraticMap.associated Q`-skew-symmetric linear map `ψ : V →ₗ[R] V`, together with uniqueness (`CliffordAlgebra.bogolyubovAut_unique`, `CliffordAlgebra.bogolyubovDeriv_unique`, `CliffordAlgebra.existsUnique_derivation_of_isSkew`), evenness (`CliffordAlgebra.isEvenDerivation_bogolyubovDeriv`), and innerness on the bivector span (`CliffordAlgebra.exists_bogolyubovDeriv_eq_innerDerivation_of_mem_span`).
3. **Orthogonal basis parity and generator (anti-)commutators**: `CliffordAlgebra.commute_basis_ι_of_even_of_notMem`, `CliffordAlgebra.basis_mul_ι_eq_neg_of_even_of_mem`, `CliffordAlgebra.commute_basis_ι_of_odd_of_mem`, `CliffordAlgebra.basis_mul_ι_eq_neg_of_odd_of_notMem`, `CliffordAlgebra.basis_commutator_ι_of_even`, `CliffordAlgebra.basis_commutator_ι_of_odd`, `CliffordAlgebra.basis_anticommutator_ι_of_even`, `CliffordAlgebra.basis_anticommutator_ι_of_odd`, `CliffordAlgebra.basis_mem_evenOdd_of_even`, and `CliffordAlgebra.basis_mem_evenOdd_of_odd`.

**Main declarations**

- `CliffordAlgebra.derivation_ext_ι`, `CliffordAlgebra.derivation_ext_basis`: extensionality for derivations of `CliffordAlgebra Q`.
- `CliffordAlgebra.IsEvenDerivation`, `CliffordAlgebra.isEvenDerivation_iff_forall_ι`, `CliffordAlgebra.IsOddDerivation`, `CliffordAlgebra.isOddDerivation_iff_forall_ι`, `CliffordAlgebra.eq_even_add_odd_derivation`: even/odd derivation predicates and direct sum.
- `CliffordAlgebra.bogolyubovAut`, `CliffordAlgebra.bogolyubovAut_ι`, `CliffordAlgebra.bogolyubovAut_unique`: Bogolyubov automorphisms.
- `CliffordAlgebra.bogolyubovDeriv`, `CliffordAlgebra.bogolyubovDeriv_ι`, `CliffordAlgebra.isEvenDerivation_bogolyubovDeriv`, `CliffordAlgebra.bogolyubovDeriv_unique`, `CliffordAlgebra.existsUnique_derivation_of_isSkew`, `CliffordAlgebra.exists_bogolyubovDeriv_eq_innerDerivation_of_mem_span`: Bogolyubov derivations.
- `CliffordAlgebra.commute_basis_ι_of_even_of_notMem`, `CliffordAlgebra.basis_mul_ι_eq_neg_of_even_of_mem`, `CliffordAlgebra.commute_basis_ι_of_odd_of_mem`, `CliffordAlgebra.basis_mul_ι_eq_neg_of_odd_of_notMem`, `CliffordAlgebra.basis_mem_evenOdd_of_even`, `CliffordAlgebra.basis_mem_evenOdd_of_odd`: orthogonal basis commutation and grading identities.

**Literature-linked results**

- *theorem, exact match* — Even and odd ℤ/2ℤ-graded Clifford algebra derivations, Bogolyubov automorphisms, and Bogolyubov derivations. (4 declarations; Meinrenken 2013; Berline, Getzler & Vergne 1992)
- *theorem, exact match* — Generator extensionality and parity decomposition of Clifford derivations, uniqueness of Bogolyubov automorphisms and derivations, and inner-derivation realization via bivector spans. (14 declarations; Meinrenken 2013; Berline, Getzler & Vergne 1992; Bourbaki 2007)

**Sources**: [Meinrenken 2013](https://doi.org/10.1007/978-3-642-36216-3), *Clifford Algebras and Lie Theory*; [Berline, Getzler & Vergne 1992](https://doi.org/10.1007/978-3-642-58088-8), *Heat Kernels and Dirac Operators*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Bourguignon–Gauduchon Metric Gauge and Spinor Isometry

`PaperLib.LinearAlgebra.CliffordAlgebra.BourguignonGauduchonSpin.BourguignonGauduchonMetricGaugeSpinorIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/BourguignonGauduchonSpin/BourguignonGauduchonMetricGaugeSpinorIsometry.lean) · 116 public theorems · 40 definitions · 1,491 lines

Develops the canonical Bourguignon–Gauduchon metric gauge isomorphism `b^g_h = (A^g_h)^{-1/2} : (V, g) ≃ (V, h)` between positive inner products on a real inner product space `(V, g)`, its smooth Fréchet derivative `-(1 / 2) • (·)♯` at `g`, equivariant lifts to orthonormal frames, orthogonal/special orthogonal groups, Clifford algebras, Spin groups, and Hermitian Clifford spinor modules, and the symmetric energy–momentum tensor governing first-order metric variations of Dirac operators.

**Public declarations** (extracted from source; the module docstring lists none)

`symBilinSubmodule`, `innerSLSymBilin`, `rieszBilinCLM`, `mem_symBilinSubmodule_iff`, `coe_innerSLSymBilin`, `bgGauge`, `bgGauge_def`, `coe_bgGauge`, `coe_bgGauge_symm`, `bgGauge_apply`, `bgGauge_symm_apply`, `bgGauge_innerSL`, `bgGaugeBetween`, `coe_bgGaugeBetween`, `bgGaugeBetween_apply`, `bgGaugeBetween_self`, `bgGaugeBetween_innerSL`, `bgGaugeBetween_symm`, `bgGaugeBetween_comp_bgGauge`, `bgGauge_isSymmetric`, `bgGauge_isStrictlyPositive`, `bgGauge_det_pos`, `bgGauge_isometry`, `bgGauge_eq_of_nonneg_isometry`, `bgGauge_eq_of_isSymmetric_nonneg_isometry`, `bourguignonGauduchonGauge_uniquePosSymm`, `bgGauge_orthonormal`, `bgGauge_orthonormalBasis_apply`, `rieszBilinCLM_apply`, `isOpen_strictlyPositive_symBilin`, `contDiffOn_metricChangeTransport_symBilin`, `contDiffAt_metricChangeTransport_symBilin`, `hasFDerivAt_metricChangeTransport_symBilin`, `hasFDerivWithinAt_metricChangeTransport_symBilin`, `hasDerivAt_metricChangeTransport_innerSL`, `metricNegQuad`, `ambientNegQuad`, `metricNegQuad_apply`, `ambientNegQuad_apply`, `neg_ambientNegQuad_posDef` …

**Literature-linked results**

- *theorem, exact match* — Bourguignon-Gauduchon positive symmetric metric gauge, induced Clifford/Spin/Hermitian-spinor isometries, pulled-back Dirac operator, and symmetric energy-momentum tensor. (16 declarations; Bourguignon & Gauduchon 1992; Berline, Getzler & Vergne 1992)
- *theorem, exact match* — Uniqueness and polar properties of the Bourguignon-Gauduchon metric gauge, Fréchet derivative -(1/2)•(·)♯ at the reference metric, Spin-equivariant Clifford transport, and first-order metric variation formula for the Dirac operator via the energy-momentum tensor. (15 declarations; Bourguignon & Gauduchon 1992; Berline, Getzler & Vergne 1992)

**Sources**: [Berline, Getzler & Vergne 1992](https://doi.org/10.1007/978-3-642-58088-8), *Heat Kernels and Dirac Operators*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*; [Bourguignon & Gauduchon 1992](https://doi.org/10.1007/bf02099184), *Spineurs, opérateurs de Dirac et variations de métriques*


### Symplectic Polar Frames, Étale Star Folding, and Casimir–Arf Quadratic Centers

`PaperLib.LinearAlgebra.CliffordAlgebra.CasimirArf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/CasimirArf.lean) · 41 public theorems · 7 definitions · 972 lines

On an orthogonal sum of `m` binary planes over an arbitrary commutative ring `R` equipped with a *symplectic polar frame* `(e, f)` (`QuadraticMap.polar Q (e i) (f j) = δ_{i j}`), folding the plane Casimir elements `z_i = ι_Q(e_i) ι_Q(f_i) ∈ even Q` under `etaleStar x y = x + y - 2 * (x * y)` produces `casimirArf Q e f ∈ Z(Cl_0(M, Q))` satisfying `z * ι_Q(v) = ι_Q(v) * (1 - z)` and `z ^ 2 - z + Δ · 1 = 0`, identifying `R[X]/(X^2 - X + Δ) ≃ₐ[R] Algebra.adjoin R {z}` for `0 < m`.

**Main declarations**

- `CliffordAlgebra.planeCasimir`, `CliffordAlgebra.casimirArf`, `CliffordAlgebra.arfScalar`: plane Casimir elements, Casimir–Arf fold, and Arf scalar (`planeCasimir_sq_sub_self`, `planeCasimir_mul_ι_left`, `planeCasimir_mul_ι_right`).
- `CliffordAlgebra.commute_planeCasimir`, `CliffordAlgebra.casimirArf_sq_sub_self`, `CliffordAlgebra.reverseEven_casimirArf_of_even`, `CliffordAlgebra.reverseEven_casimirArf_of_odd`, `CliffordAlgebra.casimirArf_mul_ι`, `CliffordAlgebra.casimirArf_mem_center`, `CliffordAlgebra.linearIndependent_one_casimirArf`, `CliffordAlgebra.adjoinRootEquivAdjoinCasimirArf`, `CliffordAlgebra.dickson_scalar_relations`, `CliffordAlgebra.dicksonHomOfCenter`: main Casimir–Arf and domain Dickson theorems.

**Literature-linked results**

- *theorem, exact match* — Binary plane Casimir elements, étale-folded Casimir-Arf central generator, Arf scalar, quadratic étale algebra isomorphism, and Dickson invariant homomorphism. (6 declarations; Knus 1991; Scharlau 1985; Bourbaki 2007)
- *theorem, exact match* — Artin-Schreier quadratic relation z² - z + Δ = 0, twisted vector commutation z·ι(v) = ι(v)·(1 - z), reversal parity, and centrality of the Casimir-Arf element in the even Clifford subalgebra. (11 declarations; Knus 1991; Scharlau 1985; Bourbaki 2007)

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Characteristic-Free Faithfulness, Parity Transport, and Basis of Clifford Algebras

`PaperLib.LinearAlgebra.CliffordAlgebra.CharFreeBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/CharFreeBasis.lean) · 65 public theorems · 17 definitions · 897 lines

Over a commutative ring `R` in which `2` is not invertible, the symmetrized Chevalley isomorphism is unavailable. Whenever `-Q` is realized as the diagonal of a (not necessarily symmetric) bilinear form `B : M × M → R`—which holds unconditionally for every quadratic form on a free `R`-module— Bourbaki's change-of-form isomorphism `CliffordAlgebra.changeFormEquiv` transports `CliffordAlgebra Q` linearly onto `ExteriorAlgebra R M` without dividing by `2`.

**Main declarations**

- `CliffordAlgebra.changeForm_mem_evenOdd`, `CliffordAlgebra.changeFormEquiv_map_evenOdd`, `CliffordAlgebra.changeForm_mem_evenOdd_iff`: characteristic-free `ℤ/2ℤ` parity preservation and transport under `changeForm` and `changeFormEquiv`.
- `CliffordAlgebra.ιInvOfBilin`: characteristic-free `R`-linear left inverse to `CliffordAlgebra.ι Q` vanishing on `algebraMap R (CliffordAlgebra Q)`.
- `CliffordAlgebra.algebraMap_injective_of_bilin`, `CliffordAlgebra.algebraMap_injective_of_free`, `CliffordAlgebra.ι_injective_of_bilin`, `CliffordAlgebra.ι_injective_of_free`, `CliffordAlgebra.ι_eq_algebraMap_iff_of_bilin`, `CliffordAlgebra.ι_eq_algebraMap_iff_of_free`: characteristic-free faithfulness of scalars and generators and disjointness of `R · 1` and `ι(M)`.
- `CliffordAlgebra.filtration_eq_top_of_basis`: stabilization `filtration Q n = ⊤` for a finite free module of rank `n` over any commutative ring `R`.
- `CliffordAlgebra.charFreeBasis`, `CliffordAlgebra.card_charFreeBasis_index`: characteristic-free subset basis of `CliffordAlgebra Q` indexed by `Finset I` (cardinality `2 ^ n` for `I = Fin n`).
- `CliffordAlgebra.coe_evenEquivOfIsometry_reflection`: characteristic-free conjugation formula for `evenEquivOfIsometry` of an orthogonal reflection `reflectionOrthogonal Q u`.
- `QuadraticForm.IsSymplecticPolarFrame`, `QuadraticForm.HasSymplecticPolarBasis`, `QuadraticForm.zmod2HyperbolicForm`, `QuadraticForm.zmod2AnisotropicForm`: symplectic polar frames, orthogonal direct sums, and the binary `ZMod 2` hyperbolic and anisotropic forms.
- `CliffordAlgebra.etaleStar`, `CliffordAlgebra.arfDiscrOp`: étale star and discriminant operations (`etaleStar_assoc`, `etaleStar_sq_sub_self`, `one_sub_four_mul_arfDiscrOp`).
- `CliffordAlgebra.symplecticOrderedBasis`: ordered subset basis of `CliffordAlgebra Q` attached to a symplectic polar basis `b`.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free vector retraction, subset PBW basis of a Clifford algebra over a free module, symplectic polar frames, and étale star/discriminant operations. (9 declarations; Bourbaki 2007; Knus 1991)
- *theorem, exact match* — Characteristic-free injectivity of algebraMap and ι on free modules, parity invariance of Bourbaki's change-of-form equivalence, rank-n filtration stabilization, and cardinality 2ⁿ of the subset basis. (11 declarations; Bourbaki 2007; Knus 1991; Chevalley 1997)

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*


### The Rank-`8` Cartan–Plücker Quadric and the Chevalley–Cartan Spinor Bilinear Form

`PaperLib.LinearAlgebra.CliffordAlgebra.ChevalleyPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/ChevalleyPairing.lean) · 15 public theorems · 2 definitions · 857 lines

Given a quadratic module `(V, Q)` over a commutative ring `K` and a polarization `P : TauCeti.SpinPolarizationData Q`, this module establishes:

1. **Rank-`8` Cartan–Plücker quadric (`b : Module.Basis (Fin 4) K P.W`)**: the quadratic form `cartanQuadric`, its explicit `8`-coordinate formula, the characteristic-free Cartan–Plücker purity theorem `IsPureSpinor P ψ ↔ ψ ≠ 0 ∧ P.cartanQuadric b ψ = 0` for `ψ ∈ spinPlus Q P` over every field `K` (`P.line = ⊥`), and the explicit impure nonzero even half-spinor `1 + b.ExteriorAlgebra Finset.univ` (`spinorNullSpace = ⊥`).
2. **Chevalley–Cartan spinor bilinear form (`b : Module.Basis (Fin l) K P.W`)**: the unimodular bilinear pairing `chevalleySpinorBilin` (`IsPerfPair` / `SeparatingLeft`) over *any* commutative ring `K`, exact reversal transposition under `spinAction Q P` (`P.line = ⊥`), unconditional `spinGroup Q`-invariance, `(-1) ^ l.choose 2` symmetry, and Weyl half-spinor orthogonality (`Even l`) and total isotropy (`Odd l`).

**Main declarations**

- `TauCeti.SpinPolarizationData.cartanQuadric`, `TauCeti.SpinPolarizationData.cartanQuadric_eq_coords`, `TauCeti.SpinPolarizationData.spinorNullSpace_one_add_basis_univ`, `TauCeti.SpinPolarizationData.isPureSpinor_iff_cartanQuadric_eq_zero`, `TauCeti.SpinPolarizationData.not_isPureSpinor_one_add_basis_univ`
- `TauCeti.SpinPolarizationData.chevalleySpinorBilin`, `TauCeti.SpinPolarizationData.isPerfPair_chevalleySpinorBilin`, `TauCeti.SpinPolarizationData.separatingLeft_chevalleySpinorBilin`, `TauCeti.SpinPolarizationData.chevalleySpinorBilin_spinAction`, `TauCeti.SpinPolarizationData.chevalleySpinorBilin_spinRep`, `TauCeti.SpinPolarizationData.chevalleySpinorBilin_swap`, `TauCeti.SpinPolarizationData.chevalleySpinorBilin_eq_zero_of_even`, `TauCeti.SpinPolarizationData.chevalleySpinorBilin_eq_zero_of_odd`

**Literature-linked results**

- *theorem, exact match* — Rank-8 Cartan-Plücker quadratic form on half-spinors and Chevalley-Cartan bilinear pairing on the exterior spinor space. (2 declarations; Chevalley 1997; Meinrenken 2013)
- *theorem, exact match* — Cartan-Plücker quadric purity criterion in rank 8, unimodularity and Spin-invariance of the Chevalley-Cartan spinor bilinear form, graded symmetry mod 4, and Weyl half-spinor isotropy/orthogonality laws. (10 declarations; Chevalley 1997; Meinrenken 2013; Bourbaki 2007)

**Sources**: [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; [Meinrenken 2013](https://doi.org/10.1007/978-3-642-36216-3), *Clifford Algebras and Lie Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Complex Integer Subrings, Monomial Groups, and Quotient Obstructions

`PaperLib.LinearAlgebra.CliffordAlgebra.ComplexInteger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/ComplexInteger.lean) · 44 public theorems · 18 definitions · 1,123 lines

For a real vector space `V` with `Q : QuadraticForm ℝ V`, linearly ordered `I`, and orthogonal basis `b : Module.Basis I ℝ V` with `Q (b i) = ±1`, we formalize under standard Lean axioms: (1) `realIntSubring` (`ℤ`-span of `basis Q b`, rank `2 ^ |I|`, `realIntSubringEquivCliffordInt`); (2) `complexIntSubring` (`ℤ`-span of `{e_s, i • e_s}`, rank `2 ^ (|I| + 1)`, `complexIntEquivTensorGaussianInt`, `conjStar` stability); (3) `complexMonomialGroup` (generated by `i`, `-1`, `ι (1 ⊗ₜ b i)`, order `2 ^ (|I| + 2)`, embedding into `(complexIntSubring Q b hb hQ)ˣ`, `conjStar Q u * u = ±1`); (4) commutativity mod `1 + i` (`isCommutative_complexIntSubring_quot_oneAddI`) and infinite-order unipotent units `(u - 1) ^ 2 = 0` for `2 ≤ |I|`.

**Main declarations**

- `CliffordAlgebra.realIntSubring`, `CliffordAlgebra.realIntBasis`, `CliffordAlgebra.intQuadraticForm`, `CliffordAlgebra.realIntSubringEquivCliffordInt`
- `CliffordAlgebra.complexIntSubring`, `CliffordAlgebra.complexIntSubring.ofReal`, `CliffordAlgebra.complexIntSubring.ofGaussian`, `CliffordAlgebra.complexIntBasis`, `CliffordAlgebra.complexIntZBasis`, `CliffordAlgebra.complexIntEquivTensorGaussianInt`
- `CliffordAlgebra.complexMonomialGroup`, `CliffordAlgebra.mem_complexMonomialGroup_iff`, `CliffordAlgebra.natCard_complexMonomialGroup`, `CliffordAlgebra.complexMonomialGroupToUnits`
- `CliffordAlgebra.isCommutative_complexIntSubring_quot_oneAddI`, `CliffordAlgebra.exists_infinite_order_unipotent_unit_complexIntSubring`

**Literature-linked results**

- *theorem, close match* — Lipschitz/Clifford integer and Gaussian-integer Clifford subrings, tensor isomorphism with ℤ[i], and finite Clifford monomial group. (12 declarations; Lounesto 2001; Ore 1942; Bourbaki 2007)
- *theorem, close match* — Rank, basis membership, conjugation stability, and integral structure theorems for real and Gaussian-integer Clifford subrings. (7 declarations; Lounesto 2001; Ore 1942; Bourbaki 2007)

**Sources**: [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Ore 1942](https://doi.org/10.1090/s0002-9947-1942-0005739-6), *Theory of Monomial Groups*


### Cross-Stack Interoperability Bridge for Bivectors, Even Clifford Subalgebras, and Spin Groups

`PaperLib.LinearAlgebra.CliffordAlgebra.CrossStackInterop.BivectorSpinBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/CrossStackInterop/BivectorSpinBridge.lean) · 47 public theorems · 9 definitions · 1,450 lines

This module establishes unified interoperability across the `CliffordAlgebra`, `Bivector`, `Even`, `Spin`, `ArfDickson`, `ChevalleyPairing`, and `BivectorExponential` developments under standard Lean axioms:

1. **Bivector Lie subalgebra and `𝔰𝔬(M, Q)` isomorphism**: the image of `CliffordAlgebra.bivectorExterior Q` inside `CliffordAlgebra Q` and inside `CliffordAlgebra.even Q` (`evenBivectorLieSubalgebra Q`) is closed under the commutator bracket `⁅x, y⁆ = x * y - y * x`, generates `CliffordAlgebra.even Q`, lies in filtration degree `2`, and is canonically isomorphic as a Lie algebra (`bivectorLieSubalgebraIsoSO` and `evenBivectorLieSubalgebraIsoSO`) to `skewAdjointLieSubalgebra (QuadraticMap.polarBilin Q)` for nondegenerate `Q` over a field `K` with `[Invertible (2 : K)]` (`bivector_lieSubalgebra_iso_so`).
2. **Bivector exponentials, twisted adjoint action, and `Q`-isometries**: `ExteriorAlgebra.bivectorExp` transports both to `CliffordAlgebra Q` via `(CliffordAlgebra.equivExterior Q).symm` (`cliffordExteriorBivectorExp`) and along any isotropic polarization `P : TauCeti.SpinPolarizationData Q` via `polarizationExteriorToClifford P` to `spinGroup Q` (`spinBivectorExp`), whose twisted adjoint action yields orthogonal transformations in `TauCeti.QuadraticMap.orthogonalGroup Q` fixing `P.W` pointwise and mapping `P.W'` onto `P.bivectorGraph β` (`bivectorExp_twistedAdjoint_isIsometry`).
3. **Even center, signed discriminant, and Arf/Dickson bridge**: the characteristic-free identity `(1 - 2 • casimirArf Q e f) ^ 2 = 1 - 4 * arfScalar Q e f` unifies the characteristic-`≠ 2` discriminant center presentation (`Even.Center`) with the characteristic-`2` Casimir–Arf–Dickson center theory (`ArfDickson`) in `evenCenter_discriminant_arf_bridge`.
4. **Chevalley pairing, exterior filtration, and bivector compatibility**: every element of `CliffordAlgebra.quadraticLieSubalgebra Q` is reversal-anti-invariant, lies in filtration degree `2`, maps to `⋀² M` under `CliffordAlgebra.equivExterior`, and acts skew-adjointly on `P.chevalleySpinorBilin b`, while every `spinBivectorExp P β` preserves `P.chevalleySpinorBilin b` (`chevalleyPairing_exterior_filtration_equiv`).
5. **Concrete non-vacuity witnesses**: explicit nontrivial witnesses over `ℚ` (`TauCeti.splitEvenForm ℚ 2`, `TauCeti.splitEvenForm ℚ 1`) and `ZMod 2` (`QuadraticForm.zmod2HyperbolicForm`, `QuadraticForm.zmod2AnisotropicForm`).

**Main declarations**

- `LinearAlgebra.CliffordInterop.evenBivectorLieSubalgebra`, `LinearAlgebra.CliffordInterop.quadraticLieEquivEvenBivector`, `LinearAlgebra.CliffordInterop.bivectorLieSubalgebraIsoSO`, `LinearAlgebra.CliffordInterop.evenBivectorLieSubalgebraIsoSO`, `LinearAlgebra.CliffordInterop.bivector_lieSubalgebra_iso_so`
- `LinearAlgebra.CliffordInterop.cliffordExteriorBivectorExp`, `LinearAlgebra.CliffordInterop.polarizationExteriorToClifford`, `LinearAlgebra.CliffordInterop.cliffordPolarizationBivectorExp`, `LinearAlgebra.CliffordInterop.spinBivectorExp`, `LinearAlgebra.CliffordInterop.spinVectorAction_spinBivectorExp_coe_W`, `LinearAlgebra.CliffordInterop.spinVectorAction_spinBivectorExp_coe_W'`, `LinearAlgebra.CliffordInterop.bivectorExp_twistedAdjoint_isIsometry`
- `LinearAlgebra.CliffordInterop.one_sub_two_smul_casimirArf_sq`, `LinearAlgebra.CliffordInterop.evenCenter_charNeTwo_discriminant`, `LinearAlgebra.CliffordInterop.evenCenter_charTwo_arf_dickson`, `LinearAlgebra.CliffordInterop.evenCenter_discriminant_arf_bridge`
- `LinearAlgebra.CliffordInterop.reverse_eq_neg_of_mem_quadraticLieSubalgebra`, `LinearAlgebra.CliffordInterop.chevalleySpinorBilin_spinAction_quadraticLieSubalgebra`, `LinearAlgebra.CliffordInterop.chevalleySpinorBilin_spinRep_spinBivectorExp`, `LinearAlgebra.CliffordInterop.chevalleyPairing_exterior_filtration_equiv`
- `LinearAlgebra.CliffordInterop.witness_splitEven_bivector_spin_chevalley`, `LinearAlgebra.CliffordInterop.witness_zmod2_evenCenter_arf_dickson`, `LinearAlgebra.CliffordInterop.witness_rat_evenCenter_discriminant`

**Literature-linked results**

- *theorem, exact match* — Even bivector Lie subalgebra, canonical Lie algebra isomorphisms with 𝔰𝔬(M, Q), and exterior/polarized bivector exponentials landing in Spin(Q). (8 declarations; Meinrenken 2013; Chevalley 1997)
- *theorem, exact match* — Generation of the even Clifford algebra by bivectors, Lie algebra isomorphism between Clifford bivectors and skew-adjoint orthogonal endomorphisms, and exterior/polarization compatibility of bivector exponentials. (9 declarations; Meinrenken 2013; Chevalley 1997; Knus 1991)

**Sources**: [Meinrenken 2013](https://doi.org/10.1007/978-3-642-36216-3), *Clifford Algebras and Lie Theory*; [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Four-Dimensional Minkowski Dirac Matrices, Adjoint Bilinears, and Closed-Chain Spectral Algebra

`PaperLib.LinearAlgebra.CliffordAlgebra.DiracGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/DiracGamma.lean) · 92 public theorems · 24 definitions · 966 lines

This module develops the four-dimensional $(+,-,-,-)$ Minkowski Dirac-Clifford algebra in `Matrix (Fin 4) (Fin 4) ℂ` under standard Lean axioms: Minkowski contractions and index lowering, Dirac matrices `Dirac.gamma`, chirality matrix `Dirac.gamma5`, spin tensor `Dirac.sigmaTensor`, Feynman slash operators, the Dirac adjoint and spinor inner product `Dirac.spinorInner` with $(2, 2)$ spectral inertia bounds, the closed-chain Clifford decomposition and characteristic polynomial of affine vector-scalar Dirac kernels, and the free massive Dirac Hamiltonian symbol.

**Main declarations**

- `Dirac.minkowskiSign`, `Dirac.minkowskiEta`, `Dirac.minkowskiInnerReal`, `Dirac.minkowskiSqReal`, `Dirac.minkowskiCovInner`, `Dirac.minkowskiCovSq`, `Dirac.lowerIndex`.
- `Dirac.gamma`, `Dirac.gamma_mul_add_mul`, `Dirac.gamma5`, `Dirac.sigmaTensor`, `Dirac.gamma_mul_gamma`, `Dirac.feynmanSlashCov`, `Dirac.feynmanSlash`, `Dirac.feynmanSlash_sq`.
- `Dirac.diracAdjoint`, `Dirac.spinorInner`, `Dirac.diracAdjoint_gamma`, `Dirac.diracAdjoint_sigmaTensor`, `Dirac.trace_one`, `Dirac.trace_gamma`, `Dirac.charpoly_gamma_zero`, `Dirac.card_eigenvalues_gamma_zero_eq_one`, `Dirac.card_eigenvalues_gamma_zero_eq_neg_one`, `Dirac.finrank_le_two_of_spinorInner_pos`, `Dirac.finrank_le_two_of_spinorInner_neg`.
- `Dirac.vectorScalarKernel`, `Dirac.closedChainMatrix`, `Dirac.closedChainScalar`, `Dirac.closedChainVector`, `Dirac.closedChainBivector`, `Dirac.closedChainDiscriminant`, `Dirac.closedChainMatrix_eq_decomposition`, `Dirac.closedChainMatrix_sub_scalar_sq`, `Dirac.closedChainScalar_sq_sub_discriminant`, `Dirac.charpoly_closedChainMatrix`.
- `Dirac.diracHamiltonian`, `Dirac.isHermitian_diracHamiltonian`, `Dirac.diracHamiltonian_sq`.

**Literature-linked results**

- *theorem, exact match* — Minkowski (+,-,-,-) metric, 4×4 Dirac gamma and γ₅ matrices, spin bivector tensor, Feynman slash operator, Dirac adjoint, spinor inner product, closed-chain Dirac kernel, and massive Dirac Hamiltonian symbol. (15 declarations; Lounesto 2001; Gilbert & Murray 1991)
- *theorem, exact match* — Clifford anticommutation relation {γ^μ, γ^ν} = 2η^{μν}I₄, closed-chain quadratic and characteristic polynomial identities, Hermiticity and relativistic energy-momentum square H(p)² = (‖p‖² + m²)I₄ of the Dirac Hamiltonian, and (2, 2) signature of the Dirac spinor inner product. (9 declarations; Lounesto 2001; Gilbert & Murray 1991)

**Sources**: [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*; [Berline, Getzler & Vergne 1992](https://doi.org/10.1007/978-3-642-58088-8), *Heat Kernels and Dirac Operators*


### Integral Dirac Spinor Representations of Complexified Clifford Algebras

`PaperLib.LinearAlgebra.CliffordAlgebra.DiracSpinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/DiracSpinor.lean) · 14 public theorems · 12 definitions · 538 lines

For every `k : ℕ`, we construct an explicit `GaussianInt`-integral matrix realization of the complexified Euclidean Clifford algebra `CliffordAlgebra ((diracQuadForm k).baseChange ℂ)` on `Fin (2 * k) → ℝ` with negative-definite form `diracQuadForm k x = -∑ j, x j ^ 2`, under standard Lean axioms:

1. **Inductive Dirac gamma matrices**: `diracGamma k : Fin (2 * k) → Matrix (Fin (2 ^ k)) (Fin (2 ^ k)) ℂ`, built by iterated Kronecker products from the `2 × 2` Pauli blocks `pauliSigma1`, `pauliSigma2`, and `pauliGamma`, satisfying `(diracGamma k j) ^ 2 = -1`, anticommutation for `j ≠ l`, skew-Hermitian symmetry `(diracGamma k j)ᴴ = -diracGamma k j`, and `GaussianInt` entry integrality (`diracGamma_mem_range_gaussianInt`).
2. **Dirac matrix and spinor algebra isomorphisms**:
- `diracMatrixAlgEquiv k : CliffordAlgebra ((diracQuadForm k).baseChange ℂ) ≃ₐ[ℂ] Matrix (Fin (2 ^ k)) (Fin (2 ^ k)) ℂ`,
- `diracSpinorEquiv k : CliffordAlgebra ((diracQuadForm k).baseChange ℂ) ≃ₐ[ℂ] Module.End ℂ (Fin (2 ^ k) → ℂ)`,
- `diracEuclideanSpinorEquiv k : CliffordAlgebra ((diracQuadForm k).baseChange ℂ) ≃ₐ[ℂ] Module.End ℂ (EuclideanSpace ℂ (Fin (2 ^ k)))`.
3. **Integrality and Hermitian compatibility**: `diracMatrixAlgEquiv_mem_range_gaussianInt` shows that `diracMatrixAlgEquiv k` carries `complexIntSubring` into matrices with `GaussianInt` entries, while `diracMatrixAlgEquiv_conjStar`, `dotProduct_star_diracSpinorEquiv`, `inner_diracSpinorEquiv_left`, and `inner_diracEuclideanSpinorEquiv_left` intertwine `conjStar` with conjugate transpose and the standard Euclidean Hermitian inner product.

**Main declarations**

- `CliffordAlgebra.diracQuadForm`, `CliffordAlgebra.diracQuadForm_apply`, `CliffordAlgebra.diracQuadForm_basis`, `CliffordAlgebra.diracQuadForm_isOrtho`
- `CliffordAlgebra.pauliSigma1`, `CliffordAlgebra.pauliSigma2`, `CliffordAlgebra.pauliGamma`
- `CliffordAlgebra.diracGamma`, `CliffordAlgebra.diracGamma_sq`, `CliffordAlgebra.diracGamma_mul_anticomm`, `CliffordAlgebra.diracGamma_conjTranspose`, `CliffordAlgebra.diracGamma_mem_range_gaussianInt`
- `CliffordAlgebra.diracMatrixAlgEquiv`, `CliffordAlgebra.diracMatrixAlgEquiv_ι_single`, `CliffordAlgebra.diracSpinorEquiv`, `CliffordAlgebra.diracSpinorEquiv_apply`, `CliffordAlgebra.diracEuclideanSpinorEquiv`
- `CliffordAlgebra.diracMatrixAlgEquiv_mem_range_gaussianInt`, `CliffordAlgebra.diracMatrixAlgEquiv_conjStar`, `CliffordAlgebra.dotProduct_star_diracSpinorEquiv`, `CliffordAlgebra.inner_diracSpinorEquiv_left`, `CliffordAlgebra.inner_diracEuclideanSpinorEquiv_left`

**Literature-linked results**

- *theorem, exact match* — Negative-definite Euclidean quadratic form, Pauli building blocks, inductive 2ᵏ × 2ᵏ Dirac gamma matrices, and complex Clifford-to-matrix/spinor algebra equivalences. (8 declarations; Gilbert & Murray 1991; Berline, Getzler & Vergne 1992)
- *theorem, exact match* — Skew-Hermiticity, anticommutation, and Gaussian-integer integrality of inductive Dirac gamma matrices, and intertwining of Clifford star conjugation with matrix adjoints on spinor space. (10 declarations; Gilbert & Murray 1991; Berline, Getzler & Vergne 1992; Lounesto 2001)

**Sources**: [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*; [Berline, Getzler & Vergne 1992](https://doi.org/10.1007/978-3-642-58088-8), *Heat Kernels and Dirac Operators*; [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*


### Three-Dimensional Euclidean Clifford Algebra and Vector--Bivector Duality

`PaperLib.LinearAlgebra.CliffordAlgebra.EuclideanThreeDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/EuclideanThreeDuality.lean) · 73 public theorems · 12 definitions · 819 lines

General Clifford commutator product, pure bivectors, Euler's exponential formula in complete real normed algebras, and Euclidean 3D Clifford algebra `Cl(3, 0)` duality theory on `EuclideanSpace ℝ (Fin 3)` and `CliffordAlgebra (TauCeti.realCliffordForm 3 0)`.

**Public declarations** (extracted from source; the module docstring lists none)

`commutatorProd`, `commutatorProd_def`, `commutatorProd_self`, `commutatorProd_anticomm`, `commutatorProd_add_left`, `commutatorProd_add_right`, `commutatorProd_smul_left`, `commutatorProd_smul_right`, `commutatorProd_zero_left`, `commutatorProd_zero_right`, `IsPureBivector`, `isPureBivector_iff`, `isPureBivector_zero`, `IsPureBivector.add`, `IsPureBivector.sub`, `IsPureBivector.smul`, `IsPureBivector.neg`, `isPureBivector_bivector`, `IsPureBivector.mem_even`, `IsPureBivector.reverse_eq_neg`, `exp_smul_of_sq_eq_neg_one`, `euclideanThreeVec`, `euclideanThreeVec_def`, `euclideanThreeVec_apply`, `euclideanThreeVec_injective`, `euclideanThreeVec_inj`, `euclideanThreeVec_sq`, `euclideanThreeVec_mul_add`, `norm_cross3_of_orthonormal`, `euclideanThreeBivector`, `euclideanThreeBivector_apply`, `euclideanThreeBivector_def`, `euclideanThreeBivector_eq_mul_of_ortho`, `euclideanThreeBivector_swap`, `euclideanThreeBivector_self`, `reverse_euclideanThreeBivector`, `euclideanThreeBivector_mem_even`, `isPureBivector_euclideanThreeBivector`, `commutatorProd_euclideanThreeBivector_vec`, `commutatorProd_vec_euclideanThreeBivector` …

**Literature-linked results**

- *theorem, exact match* — Half-commutator product, pure bivector predicate, 3D Euclidean vector and bivector embeddings, pseudoscalar volume element, and Spin(3) vector rotation action. (8 declarations; Lounesto 2001; Gilbert & Murray 1991)
- *theorem, exact match* — Euler formula exp(θB) = cos θ + sin θ·B for unit bivectors, central pseudoscalar duality ι(u × v) = -I₃(u ∧ v), and determinant-one cross-product-preserving Spin(3) action on ℝ³. (10 declarations; Lounesto 2001; Gilbert & Murray 1991)

**Sources**: [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*


### Centralizers of Even Clifford Subalgebras and Characteristic-2 Full Centers

`PaperLib.LinearAlgebra.CliffordAlgebra.EvenCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/EvenCentralizer.lean) · 15 public theorems · 0 definitions · 804 lines

This module establishes three foundational structural results for nondegenerate Clifford algebras across all characteristics:

1. **Symplectic polar coordinate normal form and existence in characteristic `2`**: A quadratic form `Q` on a module with symplectic polar basis `b` expands as `Q(x) = ∑ x_i y_i + ∑ (x_i^2 Q(e_i) + y_i^2 Q(f_i))`, and conversely in characteristic `2` this coordinate identity characterizes symplectic polar frames together with the diagonal values `Q(b j)`. Over a field `K` of characteristic `2`, any finite-dimensional quadratic space whose polar bilinear form `Q.polarBilin` is nondegenerate admits a symplectic polar basis and has even dimension.
2. **Centralizer of `even Q` in characteristic `≠ 2`**: For an anisotropic orthogonal basis `b : Fin n → V` over a field `K` with invertible `2` and volume element `ω = ((List.ofFn b).map (ι Q)).prod`, the centralizer of `even Q` in `CliffordAlgebra Q` is `K ⊕ K · ω = Algebra.adjoin K {ω}` for every `n : ℕ` (including `n = 0`), of dimension `2` whenever `0 < n`.
3. **Centralizer of `even Q` and full centrality in characteristic `2`**: Over any commutative ring `R` of characteristic `2` with a symplectic polar basis `b` of half-rank `m : ℕ` (including `m = 0`), every element of `CliffordAlgebra Q` commuting with `even Q` already lies in `even Q`, giving `Subalgebra.centralizer R (even Q : Set (CliffordAlgebra Q)) = Algebra.adjoin R {casimirArf}` (and `Subalgebra.center R (even Q) = Algebra.adjoin R {casimirArf}` for all `m : ℕ`), and forcing `CliffordAlgebra Q` to be central over `R`. Over a field `K` of characteristic `2`, nondegeneracy of `Q.polarBilin` on a finite-dimensional space implies `Algebra.IsCentral K (CliffordAlgebra Q)`.

**Main declarations**

- `QuadraticForm.IsSymplecticPolarFrame.eq_sum_charTwo`, `QuadraticForm.IsSymplecticPolarFrame.of_eq_sum_charTwo`: coordinate expansion of a quadratic form in a symplectic polar basis and its characteristic-`2` converse.
- `QuadraticForm.hasSymplecticPolarBasis_of_polarBilin_nondegenerate`, `QuadraticForm.even_finrank_of_polarBilin_nondegenerate`: existence of symplectic polar bases and even dimension for finite-dimensional characteristic-`2` quadratic spaces with nondegenerate polar bilinear form.
- `CliffordAlgebra.mem_centralizer_even_iff_exists_eq_add_smul_volume`, `CliffordAlgebra.centralizer_even_eq_adjoin_volume`, `CliffordAlgebra.finrank_centralizer_even_eq_two`: centralizer of `even Q` in `CliffordAlgebra Q` with invertible `2` for all `n : ℕ`.
- `CliffordAlgebra.mem_centralizer_even_iff_exists_eq_add_smul_casimirArf`, `CliffordAlgebra.centralizer_even_eq_adjoin_casimirArf`, `CliffordAlgebra.center_even_eq_adjoin_casimirArf'`, `CliffordAlgebra.finrank_centralizer_even_charTwo`, `CliffordAlgebra.isCentral_of_hasSymplecticPolarFrame`, `CliffordAlgebra.isCentral_of_polarBilin_nondegenerate`: characteristic-`2` centralizer of `even Q` and full centrality of `CliffordAlgebra Q`.

**Literature-linked results**

- *theorem, exact match* — Existence of symplectic polar bases for nondegenerate polar forms in characteristic 2, identification of the centralizer of Cl₀(Q) with K[ω] (char ≠ 2) and R[casimirArf] (char = 2), and centrality of Cl(Q) in characteristic 2. (15 declarations; Bourbaki 2007; Knus 1991; Scharlau 1985; Chevalley 1997)

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*


### Fixed-grade subspaces and grade projections of a Clifford algebra

`PaperLib.LinearAlgebra.CliffordAlgebra.Grade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/Grade.lean) · 61 public theorems · 4 definitions · 940 lines

Away from characteristic `2`, Mathlib's linear isomorphism `CliffordAlgebra.equivExterior Q : CliffordAlgebra Q ≃ₗ[R] ExteriorAlgebra R M` transports the canonical `ℕ`-grading of the exterior algebra `⨁ k : ℕ, ⋀[R]^k M` to an internal direct-sum decomposition of `CliffordAlgebra Q` by fixed-grade subspaces `CliffordAlgebra.gradeSubmodule Q k` and linear projections `CliffordAlgebra.gradeProj Q k`. Unlike the Clifford multiplication, which does not preserve this `ℕ`-grading, the linear grading interacts cleanly with the grade involution, reversion, Clifford conjugation, low-degree spaces (`0`, `1`, `2`), the `ℤ/2ℤ`-grading `CliffordAlgebra.evenOdd`, orthogonal monomial bases, and multiplication by an orthogonal volume element.

**Main declarations**

- `CliffordAlgebra.gradeSubmodule`: the fixed-grade `R`-submodule of degree `k`, defined by transporting `⋀[R]^k M` along `(CliffordAlgebra.equivExterior Q).symm`.
- `CliffordAlgebra.gradeSubmoduleEquiv`: the canonical linear equivalence `gradeSubmodule Q k ≃ₗ[R] ⋀[R]^k M`.
- `CliffordAlgebra.gradeProj`: the idempotent linear projection `CliffordAlgebra Q →ₗ[R] CliffordAlgebra Q` onto `gradeSubmodule Q k`.
- `CliffordAlgebra.isInternal_gradeSubmodule`: internal direct-sum decomposition `DirectSum.IsInternal (gradeSubmodule Q)` of `CliffordAlgebra Q`.
- `CliffordAlgebra.involute_eq_of_mem_gradeSubmodule`, `CliffordAlgebra.reverse_eq_of_mem_gradeSubmodule`, `CliffordAlgebra.star_eq_of_mem_gradeSubmodule`: sign action of the grade involution (`(-1)^k`), reversion (`(-1)^(k.choose 2)`), and Clifford conjugation (`(-1)^((k + 1).choose 2)`).
- `CliffordAlgebra.gradeSubmodule_zero`, `CliffordAlgebra.gradeProj_zero`, `CliffordAlgebra.gradeSubmodule_one`, `CliffordAlgebra.gradeProj_one`, `CliffordAlgebra.gradeSubmodule_two`: identification of degrees `0`, `1`, and `2` with scalars (`CliffordAlgebra.scalarTrace`), generating vectors (`LinearMap.range (ι Q)` and `ExteriorAlgebra.ιInv`), and quadratic bivectors (`CliffordAlgebra.quadraticLieSubalgebra`).
- `CliffordAlgebra.gradeSubmodule_le_evenOdd`, `CliffordAlgebra.evenOdd_eq_iSup_gradeSubmodule`, `CliffordAlgebra.mem_evenOdd_iff_forall_gradeProj`: relation to the `ℤ/2ℤ`-grading `evenOdd Q`.
- `CliffordAlgebra.basis_mem_gradeSubmodule`, `CliffordAlgebra.gradeSubmodule_eq_span_basis`, `CliffordAlgebra.finrank_gradeSubmodule_eq_choose`, `CliffordAlgebra.sum_gradeProj_eq_self`: compatibility with orthogonal and general bases, binomial ranks `(finrank R M).choose k`, vanishing above rank, and finite sum decomposition.
- `CliffordAlgebra.mul_basis_univ_mem_gradeSubmodule_sub`, `CliffordAlgebra.basis_univ_mul_mem_gradeSubmodule_sub`, `CliffordAlgebra.gradeProj_sub_mul_basis_univ`, `CliffordAlgebra.gradeProj_sub_basis_univ_mul`: grade-complement duality under multiplication by an orthogonal volume element.

**Literature-linked results**

- *theorem, exact match* — Fixed-grade k-vector submodules, linear equivalence with exterior powers ⋀ᵏ M, grade-projection operators, and direct-sum grade decomposition. (4 declarations; Lounesto 2001; Meinrenken 2013)
- *theorem, exact match* — Internal direct-sum grading of CliffordAlgebra Q, sign actions (-1)ᵏ and (-1)^{C(k,2)} of grade involution and reversion, degree 0/1/2 identifications, binomial rank formula, and volume-element grade duality. (14 declarations; Lounesto 2001; Meinrenken 2013; Bourbaki 2007)

**Sources**: [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Meinrenken 2013](https://doi.org/10.1007/978-3-642-36216-3), *Clifford Algebras and Lie Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*


### `ZMod 2`-Graded Tensor Superalgebras and the Graded Chevalley Product Isomorphism

`PaperLib.LinearAlgebra.CliffordAlgebra.GradedTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/GradedTensor.lean) · 25 public theorems · 3 definitions · 508 lines

Over an arbitrary commutative ring `R`, this module builds on the canonical total-degree grading `TauCeti.gradedTensorGrading` of the Koszul-signed graded tensor product `𝒜 ᵍ⊗[R] ℬ` to connect superalgebra involutions, functoriality of the Clifford parity grading, Chevalley's orthogonal-sum isomorphism `CliffordAlgebra.prodEquiv`, and parity-separation / Koszul non-commutativity results:

1. **Super-tensor `ZMod 2`-grading API (`PaperLib.GradedTensorProduct`)**:
- Identification of the underlying `AlgHom`s of `TauCeti.gradedTensorIncludeLeft` and `TauCeti.gradedTensorIncludeRight` (`toAlgHom_gradedTensorIncludeLeft`, `toAlgHom_gradedTensorIncludeRight`).
- Action of `Superalgebra.parityInvolution` on pure graded tensors (`parityInvolution_gradedTensorGrading_tmul`), general parity separation for the multiplicative unit (`one_notMem_gradedTensorGrading_one`), and Koszul non-commutativity of odd pure tensors (`tmul_one_mul_one_tmul_ne_comm`).
2. **Graded Chevalley orthogonal-sum homomorphisms and grade-involution intertwining (`PaperLib.CliffordAlgebra`)**:
- Coincidence of `CliffordAlgebra.involute` with `Superalgebra.parityInvolution (evenOdd Q)` (`involute_eq_parityInvolution`), and parity preservation of `CliffordAlgebra.map` along any quadratic isometry (`map_evenOdd_le`, `map_mem_evenOdd`).
- Parity preservation and bidirectional characterizations for `CliffordAlgebra.ofProd` and `CliffordAlgebra.toProd` (`ofProd_mem_gradedTensorGrading`, `toProd_mem_evenOdd`, `ofProd_mem_gradedTensorGrading_iff`, `toProd_mem_evenOdd_iff`), upgrading Chevalley's orthogonal-sum maps to mutually inverse graded `R`-algebra homomorphisms `ofProdGradedAlgHom` and `toProdGradedAlgHom`.
- Grade-involution intertwining for `toProd` and `ofProd` (`toProd_involute_tmul`, `toProd_map_involute`, `ofProd_involute`).
3. **Exterior parity separation and Koszul non-commutativity**:
- `[Nontrivial R]` parity separation of `1 ᵍ⊗ₜ[R] 1` (`one_tmul_one_mem_and_notMem_gradedTensorGrading`) and `(2 : R) ≠ 0` Koszul non-commutativity (`exterior_tmul_mul_ne_comm`) on `evenOdd 0 ᵍ⊗[R] evenOdd 0` over `ExteriorAlgebra R R`.

**Main definitions**

- `PaperLib.CliffordAlgebra.ofProdGradedAlgHom`: Chevalley's forward orthogonal-sum map `CliffordAlgebra.ofProd Q₁ Q₂` upgraded to a `ZMod 2`-graded `R`-algebra homomorphism.
- `PaperLib.CliffordAlgebra.toProdGradedAlgHom`: Chevalley's reverse orthogonal-sum map `CliffordAlgebra.toProd Q₁ Q₂` upgraded to a `ZMod 2`-graded `R`-algebra homomorphism.

**Main results**

- `PaperLib.GradedTensorProduct.toAlgHom_gradedTensorIncludeLeft`, `PaperLib.GradedTensorProduct.toAlgHom_gradedTensorIncludeRight`, `PaperLib.GradedTensorProduct.parityInvolution_gradedTensorGrading_tmul`, `PaperLib.GradedTensorProduct.one_notMem_gradedTensorGrading_one`, `PaperLib.GradedTensorProduct.tmul_one_mul_one_tmul_ne_comm`: underlying algebra inclusions, parity-involution action on pure tensors, unit parity separation, and odd Koszul non-commutativity.
- `PaperLib.CliffordAlgebra.involute_eq_parityInvolution`, `PaperLib.CliffordAlgebra.map_evenOdd_le`, `PaperLib.CliffordAlgebra.map_mem_evenOdd`: parity-involution coincidence and isometry functoriality of `CliffordAlgebra.evenOdd`.
- `PaperLib.CliffordAlgebra.ofProd_mem_gradedTensorGrading`, `PaperLib.CliffordAlgebra.toProd_mem_evenOdd`, `PaperLib.CliffordAlgebra.ofProd_mem_gradedTensorGrading_iff`, `PaperLib.CliffordAlgebra.toProd_mem_evenOdd_iff`, `PaperLib.CliffordAlgebra.toProdGradedAlgHom_comp_ofProdGradedAlgHom`, `PaperLib.CliffordAlgebra.ofProdGradedAlgHom_comp_toProdGradedAlgHom`: graded Chevalley orthogonal-sum isomorphism.
- `PaperLib.CliffordAlgebra.toProd_involute_tmul`, `PaperLib.CliffordAlgebra.toProd_map_involute`, `PaperLib.CliffordAlgebra.ofProd_involute`: grade-involution intertwining under Chevalley's orthogonal-sum isomorphism.
- `PaperLib.CliffordAlgebra.one_tmul_one_mem_and_notMem_gradedTensorGrading`, `PaperLib.CliffordAlgebra.exterior_tmul_mul_ne_comm`: concrete exterior-algebra parity separation and Koszul non-commutativity results.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Hyperbolic-Plane Matrix Periodicity for Clifford Algebras

`PaperLib.LinearAlgebra.CliffordAlgebra.HyperbolicMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/HyperbolicMatrix.lean) · 80 public theorems · 13 definitions · 1,379 lines

For any commutative ring `R`, any `R`-module `M`, and any quadratic form `Q : QuadraticForm R M`, adjoining the split hyperbolic plane `QuadraticMap.splitHyperbolicForm R` (`(x₀, x₁) ↦ x₀² - x₁²` on `Fin 2 → R`) produces the orthogonal direct sum `Q.prod (QuadraticMap.splitHyperbolicForm R)`. When `2` is invertible in `R`, the hyperbolic generators `e₊ = ι (0, ![1, 0])` (`e₊² = 1`) and `e₋ = ι (0, ![0, 1])` (`e₋² = -1`, `e₊ e₋ = -e₋ e₊`) yield complementary orthogonal idempotents `p₊ = ⅟2 • (1 + e₋ e₊)` and `p₋ = ⅟2 • (1 - e₋ e₊)` and an explicit `R`-algebra equivalence

**Main declarations**

- `QuadraticMap.splitHyperbolicForm`, `QuadraticMap.splitHyperbolicForm_def`, `QuadraticMap.splitHyperbolicForm_apply`, `QuadraticMap.isOrtho_splitHyperbolicForm_basis`, `QuadraticMap.splitHyperbolicForm_nondegenerate`: the split binary hyperbolic quadratic form `x₀² - x₁²` on `Fin 2 → R` and its nondegeneracy when `2` is invertible.
- `CliffordAlgebra.ι_mul_mem_adjoin_eq_involute_mul`, `CliffordAlgebra.mul_ι_mem_adjoin_eq_mul_involute`, `CliffordAlgebra.ι_inr_mul_map_inl`, `CliffordAlgebra.map_inl_mul_ι_inr`: parity-twisted commutation of orthogonal generators across subalgebras generated by orthogonal submodules and direct-product summands.
- `CliffordAlgebra.hyperbolicPosGen`, `CliffordAlgebra.hyperbolicNegGen`: hyperbolic basis generators in `CliffordAlgebra (Q.prod (QuadraticMap.splitHyperbolicForm R))` with squaring, anticommutation, `involute`, `reverse`, and `map (.inl Q _)` commutation laws.
- `CliffordAlgebra.hyperbolicProjPos`, `CliffordAlgebra.hyperbolicProjNeg`: minimal-ideal idempotents for `[Invertible (2 : R)]`, their idempotence, mutual orthogonality, partition of unity, `map (.inl Q _)` commutation, generator absorption laws, and `involute`/`reverse` laws.
- `CliffordAlgebra.hyperbolicMatrixEquiv`: explicit `R`-algebra isomorphism onto `2 × 2` matrices over `CliffordAlgebra Q` with `@[simp]` API (`_ι`, `_map_inl`, `_posGen`, `_negGen`, `_projPos`, `_projNeg`, `_symm_apply`, `_rightSpinor`, `_bladeQuarter`, `_leftSpinor`), uniqueness theorems (`existsUnique_hyperbolicRightSpinor`, `existsUnique_hyperbolicBladeQuarter`, `existsUnique_hyperbolicLeftSpinor`), projection laws (`hyperbolicProjPos_mul_bladeQuarter`, `hyperbolicProjNeg_mul_bladeQuarter`), and spinor/corner algebra (`hyperbolicBladeQuarter_mul_hyperbolicBladeQuarter`, `hyperbolicLeftSpinor_mul_hyperbolicRightSpinor`, `hyperbolicPosGen_mul_reverse_hyperbolicRightSpinor`).

**Literature-linked results**

- *theorem, exact match* — Split binary hyperbolic form x₀² - x₁², hyperbolic Clifford generators and orthogonal idempotents, and explicit 2×2 matrix algebra isomorphism Cl(Q ⊕ H) ≃ₐ[R] M₂(Cl(Q)). (9 declarations; Lounesto 2001; Knus 1991; Scharlau 1985)
- *theorem, exact match* — Nondegeneracy of the split hyperbolic plane when 2 is invertible, graded-commutation across orthogonal direct summands, and generator squaring and anticommutation identities underlying matrix periodicity. (9 declarations; Lounesto 2001; Knus 1991; Scharlau 1985; Bourbaki 2007)

**Sources**: [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Infinite-Dimensional Clifford Algebras as Locally Matrix Algebras

`PaperLib.LinearAlgebra.CliffordAlgebra.InfiniteLocallyMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/InfiniteLocallyMatrix.lean) · 10 public theorems · 16 definitions · 1,462 lines

Over an algebraically closed field `F` of characteristic different from `2`, every even-dimensional nondegenerate quadratic space admits an orthonormal frame of length `2 * k`, and its Clifford algebra is isomorphic as an `F`-algebra to the matrix algebra `Matrix (Fin (2 ^ k)) (Fin (2 ^ k)) F`. Consequently, for any nondegenerate quadratic form `Q` on an infinite-dimensional `F`-vector space `V`, the Clifford algebra `CliffordAlgebra Q` is locally a `2 ^ k × 2 ^ k` matrix algebra: every finite subset of `CliffordAlgebra Q` is contained in a unital `F`-subalgebra isomorphic to `Matrix (Fin (2 ^ k)) (Fin (2 ^ k)) F` for some `k ≥ 1`, and unital subalgebras isomorphic to `Matrix (Fin (2 ^ k)) (Fin (2 ^ k)) F` exist for every `k : ℕ`.

**Main declarations**

- `CliffordAlgebra.algEquivMatrixFinTwoOfOrthonormal`: explicit `F`-algebra isomorphism `CliffordAlgebra Q ≃ₐ[F] Matrix (Fin 2) (Fin 2) F` for a `2`-dimensional orthonormal basis over any field `F` with `NeZero (2 : F)`.
- `CliffordAlgebra.algEquivTensorMatrixFinTwoOfOrthonormal`: ungraded tensor product isomorphism `CliffordAlgebra (Q₁.prod Q₂) ≃ₐ[F] CliffordAlgebra Q₁ ⊗[F] Matrix (Fin 2) (Fin 2) F` over an algebraically closed field `F` with `NeZero (2 : F)`.
- `CliffordAlgebra.algEquivMatrixPowTwoOfOrthonormalFrame`: inductive isomorphism `CliffordAlgebra Q ≃ₐ[F] Matrix (Fin (2 ^ k)) (Fin (2 ^ k)) F` for an orthonormal frame of length `2 * k`.
- `QuadraticForm.exists_le_orthonormalFrame_even`, `QuadraticForm.exists_orthonormalFrame_two_mul`: existence of finite-dimensional subspaces of arbitrary even dimension `2 * k` containing any given finite-dimensional subspace and admitting an orthonormal frame inside an infinite-dimensional nondegenerate quadratic space.
- `CliffordAlgebra.exists_matrixSubalgebra_of_finset`, `CliffordAlgebra.exists_matrixSubalgebra_pow_two`: local matrix subalgebra exhaustion of `CliffordAlgebra Q` by unital subalgebras isomorphic to `Matrix (Fin (2 ^ k)) (Fin (2 ^ k)) F`.

**Literature-linked results**

- *theorem, exact match* — Pauli 2×2 matrix isomorphism for binary orthonormal frames and inductive 2ᵏ × 2ᵏ matrix algebra equivalence for 2k-element orthonormal frames. (3 declarations; Chevalley 1997; Bourbaki 2007)
- *theorem, exact match* — Orthonormal even-frame extension in infinite-dimensional nondegenerate quadratic spaces and local exhaustion of CliffordAlgebra Q by unital 2ᵏ × 2ᵏ matrix subalgebras. (7 declarations; Chevalley 1997; Bourbaki 2007; Scharlau 1985)

**Sources**: [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Euclidean Quadratic Forms and Grade Reduction in Real Inner-Product Clifford Algebras

`PaperLib.LinearAlgebra.CliffordAlgebra.InnerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/InnerProduct.lean) · 27 public theorems · 1 definitions · 396 lines

This module equips any real inner product space `V` with its canonical positive-definite Euclidean quadratic form `QuadraticForm.ofRealInner V` (`x ↦ ⟪x, x⟫ = ‖x‖ ^ 2`) and establishes the grade-reduction and sandwich-power invariance identities in `CliffordAlgebra (QuadraticForm.ofRealInner V)` (as well as over general commutative rings with `2` invertible).

**Main declarations**

- `QuadraticForm.ofRealInner`, `QuadraticForm.ofRealInner_def`, `QuadraticForm.ofRealInner_apply`, `QuadraticForm.ofRealInner_eq_norm_sq`, `QuadraticForm.polar_ofRealInner`, `QuadraticForm.associated_ofRealInner`, `QuadraticForm.isOrtho_ofRealInner_iff`, `QuadraticForm.posDef_ofRealInner`, `QuadraticForm.nondegenerate_ofRealInner`: canonical Euclidean quadratic form on `V`.
- `CliffordAlgebra.bivector_mul_ι`, `CliffordAlgebra.ι_mul_bivector`, `CliffordAlgebra.bivector_mul_ι_mem_range_ι`, `CliffordAlgebra.bivector_mul_ι_of_sq_eq_one`, `CliffordAlgebra.pow_ι_mul_ι_mul_ι_eq`, `CliffordAlgebra.pow_ι_mul_ι_mul_ι_mem_range_ι`: general bivector-vector grade-reduction and iterated sandwich-power identities over commutative rings with `2` invertible.
- `CliffordAlgebra.ι_sq_ofRealInner`, `CliffordAlgebra.ι_sq_one_of_norm_eq_one`, `CliffordAlgebra.norm_eq_one_iff_ι_sq_one`, `CliffordAlgebra.ι_mul_ι_ofRealInner`, `CliffordAlgebra.ι_mul_ι_mem_sup_bivector`, `CliffordAlgebra.bivector_mul_ι_ofRealInner`, `CliffordAlgebra.bivector_mul_self_ofRealInner`, `CliffordAlgebra.pow_ι_mul_ι_mul_ι_eq_of_norm_eq_one`, `CliffordAlgebra.pow_ι_mul_ι_mul_ι_mem_range_ι_ofRealInner`, `CliffordAlgebra.pow_ι_mul_ι_mul_ι_mem_range_ι_of_norm_eq_one`, `CliffordAlgebra.bivector_orthonormalBasis_mul_ι`, `CliffordAlgebra.bivector_orthonormalBasis_mul_ι_add_symm`, `CliffordAlgebra.sandwich_orthonormalBasis_eq`: Euclidean Clifford grade-reduction and orthonormal-basis coordinate formulas.

**Literature-linked results**

- *theorem, exact match* — Canonical positive-definite quadratic form x ↦ ⟪x, x⟫ induced by a real inner product space. (1 declaration; Lounesto 2001; Bourbaki 2007)
- *theorem, exact match* — Positive definiteness and polarization of the inner-product quadratic form, geometric product decomposition uv = ⟪u, v⟫ + u ∧ v, bivector-vector contraction into grade 1, and iterated Householder sandwich-power formulas. (14 declarations; Lounesto 2001; Gilbert & Murray 1991; Bourbaki 2007)

**Sources**: [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Subspace Clifford algebras and PBW ordered-product basis

`PaperLib.LinearAlgebra.CliffordAlgebra.OrderedBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/OrderedBasis.lean) · 23 public theorems · 5 definitions · 470 lines

This module develops the subspace inclusion theory and the Poincaré-Birkhoff-Witt ordered-product basis for Clifford algebras over possibly infinite-dimensional modules, together with the determinant action of an orthogonal equivalence on the top product of an orthogonal basis. All results are proved using only standard Lean axioms.

**Main declarations**

- `CliffordAlgebra.subspaceIsometry`: the canonical quadratic isometry `(f.restrict W) →qᵢ f` induced by submodule inclusion `W.subtype`.
- `CliffordAlgebra.subspaceMap`: the algebra homomorphism `CliffordAlgebra (f.restrict W) →ₐ[R] CliffordAlgebra f` induced by `subspaceIsometry f W`.
- `CliffordAlgebra.subspaceAlgebra`: the subalgebra `(subspaceMap f W).range` of `CliffordAlgebra f`, coinciding with `Algebra.adjoin R (ι f '' (W : Set M))`.
- `CliffordAlgebra.subspaceMap_injective`: over a field with `2 ≠ 0`, `subspaceMap f W` is injective.
- `CliffordAlgebra.subspaceMap_mem_evenOdd_iff`: over a field with `2 ≠ 0`, `subspaceMap f W` reflects and preserves the `ℤ/2`-grading `evenOdd`.
- `CliffordAlgebra.orderedProd`: the ordered product `((s.sort.map b).map (ι f)).prod` attached to a linearly ordered basis `b` and finite subset `s : Finset I`.
- `CliffordAlgebra.pbwBasis`: the PBW basis of `CliffordAlgebra f` indexed by `Finset I` when `2` is invertible, for any linearly ordered index type `I` (possibly infinite).
- `CliffordAlgebra.exists_finiteDimensional_subspace_mem` and `CliffordAlgebra.exists_finiteDimensional_subspace_mem_pair`: over a field, any element (or pair of elements) of `CliffordAlgebra f` lies in `subspaceAlgebra f W` for a finite-dimensional subspace `W`.
- `CliffordAlgebra.equivOfIsometry_prod_map_ι_eq_det_smul`: over a field with `2 ≠ 0`, an isometric automorphism acts on the ordered product of a finite orthogonal basis by scalar multiplication by its determinant.
- `CliffordAlgebra.equivOfIsometry_subspaceMap`: intertwining of `equivOfIsometry` with `subspaceMap` under a compatible invariant subspace restriction.

**Literature-linked results**

- *theorem, exact match* — Quadratic subspace inclusion homomorphism, subspace Clifford subalgebra, ordered Finset product of basis vectors, and PBW basis of CliffordAlgebra f. (5 declarations; Bourbaki 2007; Chevalley 1997)
- *theorem, exact match* — Injectivity and parity preservation of subspace Clifford maps, linear independence and spanning of PBW ordered products, finite-dimensional subspace exhaustion, and determinant action of orthogonal isometries on top-degree orthogonal products. (10 declarations; Bourbaki 2007; Chevalley 1997; Lounesto 2001)

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*


### Exterior Operator Supertrace and Patodi's Chirality Supertrace Theorem

`PaperLib.LinearAlgebra.CliffordAlgebra.PatodiSupertrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/PatodiSupertrace.lean) · 19 public theorems · 8 definitions · 896 lines

Over an arbitrary commutative ring `K`, this module defines the exterior operator supertrace `ExteriorAlgebra.operatorSupertrace` on the polarized Fock spinor module `ExteriorAlgebra K P.W`, proves finite freeness of the half-spin summands `TauCeti.spinPlus` and `TauCeti.spinMinus`, establishes the half-spin trace difference formula on even elements and odd supertrace vanishing, constructs the interleaved symplectic basis `TauCeti.SpinPolarizationData.interleavedBasis`, and proves Patodi's chirality supertrace theorem identifying the operator supertrace of the Fock action with `(-1) ^ l` times the Berezin–Clifford integral:

1. **Exterior operator supertrace and half-spin trace decomposition**:
- `ExteriorAlgebra.operatorSupertrace`, `TauCeti.instFreeSpinPlus`, `TauCeti.instFiniteSpinPlus`, `TauCeti.instFreeSpinMinus`, `TauCeti.instFiniteSpinMinus`, `TauCeti.operatorSupertrace_spinAction_even`, and `TauCeti.operatorSupertrace_spinAction_eq_zero_of_mem_odd`.
2. **Interleaved symplectic bases for even polarizations**:
- `TauCeti.SpinPolarizationData.interleaveFinEquiv`, `TauCeti.SpinPolarizationData.evenPolarizationEquiv`, and `TauCeti.SpinPolarizationData.interleavedBasis`.
3. **Patodi's chirality supertrace theorem**:
- `TauCeti.operatorSupertrace_spinAction_eq_berezinIntegral`, `TauCeti.operatorSupertrace_spinAction_eq_zero_of_mem_filtration`, and `TauCeti.operatorSupertrace_spinAction_prod_basis_mul_dualBasis`.

**Main declarations**

- `ExteriorAlgebra.operatorSupertrace`, `ExteriorAlgebra.operatorSupertrace_apply`
- `TauCeti.instFreeSpinPlus`, `TauCeti.instFiniteSpinPlus`, `TauCeti.instFreeSpinMinus`, `TauCeti.instFiniteSpinMinus`
- `TauCeti.operatorSupertrace_spinAction_even`, `TauCeti.operatorSupertrace_spinAction_eq_zero_of_mem_odd`
- `TauCeti.SpinPolarizationData.interleaveFinEquiv`, `TauCeti.SpinPolarizationData.evenPolarizationEquiv`, `TauCeti.SpinPolarizationData.interleavedBasis`
- `TauCeti.operatorSupertrace_spinAction_eq_berezinIntegral`, `TauCeti.operatorSupertrace_spinAction_eq_zero_of_mem_filtration`, `TauCeti.operatorSupertrace_spinAction_prod_basis_mul_dualBasis`

**Literature-linked results**

- *theorem, exact match* — ℤ/2ℤ-graded operator supertrace on ExteriorAlgebra K P.W and interleaved symplectic polarization basis. (4 declarations; Berline, Getzler & Vergne 1992; Patodi 1971; Mathai & Quillen 1986)
- *theorem, exact match* — Half-spin trace difference formula, vanishing of spinor supertraces below top Clifford filtration degree, and Patodi's chirality supertrace identity str_S(ρ(x)) = (-1)^l ∫_B x. (6 declarations; Patodi 1971; Berline, Getzler & Vergne 1992; Mathai & Quillen 1986)

**Sources**: [Berline, Getzler & Vergne 1992](https://doi.org/10.1007/978-3-642-58088-8), *Heat Kernels and Dirac Operators*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Patodi 1971](https://doi.org/10.4310/jdg/1214429791), *Curvature and the eigenforms of the Laplace operator*; [Mathai & Quillen 1986](https://doi.org/10.1016/0040-9383(86)90007-8), *Superconnections, Thom classes, and equivariant differential forms*


### Cartan Pure Spinors: Isotropic Grassmannian Bijection, Weyl Parity, and Low-Rank Purity

`PaperLib.LinearAlgebra.CliffordAlgebra.PureSpinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/PureSpinor.lean) · 15 public theorems · 1 definitions · 768 lines

Given an even polarization `P : TauCeti.SpinPolarizationData Q` (`P.line = ⊥`), this module proves the isotropic dimension bound `finrank ≤ finrank K P.W` for nonzero spinors, the maximal isotropic Grassmannian spinor line bijection (`finrank (spinorAnnihilator L) = 1`) and Cartan–Weyl parity theorem (`IsPureSpinor → ∈ spinPlus ∨ ∈ spinMinus`), and automatic purity of all nonzero even and odd Weyl half-spinors when `Module.finrank K P.W ≤ 3` (ranks `2, 4, 6`).

**Main declarations**

- `TauCeti.SpinPolarizationData.finrank_le_finrank_W_of_isTotallyIsotropic`, `TauCeti.SpinPolarizationData.finrank_spinorNullSpace_le`
- `TauCeti.SpinPolarizationData.exists_pureSpinor_of_isTotallyIsotropic`, `TauCeti.SpinPolarizationData.finrank_spinorAnnihilator_eq_one`, `TauCeti.SpinPolarizationData.IsPureSpinor.mem_spinPlus_or_mem_spinMinus`
- `TauCeti.SpinPolarizationData.isPureSpinor_basis_mul_bivectorExp`, `TauCeti.SpinPolarizationData.isPureSpinor_ι`, `TauCeti.SpinPolarizationData.isPureSpinor_ι_mul_ι`, `TauCeti.SpinPolarizationData.isPureSpinor_of_mem_spinPlus_of_finrank_le_three`, `TauCeti.SpinPolarizationData.isPureSpinor_of_mem_spinMinus_of_finrank_le_three`

**Literature-linked results**

- *theorem, exact match* — One-dimensionality of the spinor annihilator of a maximal totally isotropic subspace, Cartan-Weyl parity theorem forcing every pure spinor into S⁺ or S⁻, and automatic purity of nonzero Weyl half-spinors in dimensions ≤ 6. (12 declarations; Chevalley 1997; Meinrenken 2013)

**Sources**: [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; [Meinrenken 2013](https://doi.org/10.1007/978-3-642-36216-3), *Clifford Algebras and Lie Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Even-Clifford Similitude Functoriality, Proper Similitudes, and the General Spin Group

`PaperLib.LinearAlgebra.CliffordAlgebra.Similitude` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/Similitude.lean) · 91 public theorems · 27 definitions · 1,088 lines

Over a commutative ring $R$, a quadratic similitude $(f, u)$ ($u \in R^\times$) induces $\mathrm{Cl}_0(f, u) : \mathrm{Cl}_0(Q_1) \to \mathrm{Cl}_0(Q_2)$ sending $\iota^{(0)}_{Q_1}(x, y) \mapsto u^{-1} \iota^{(0)}_{Q_2}(f(x), f(y))$. We build this functoriality and the $\mathrm{GO}(Q)$-actions on $\mathrm{Cl}_0(Q)$ and $Z(\mathrm{Cl}_0(Q))$, define `QuadraticMap.properGeneralOrthogonalGroup Q m` and prove even-rank volume scaling $\Phi_Q(g)(\omega_b) = (\mu_Q(g)^{-m} \det(g)) \, \omega_b$ when $2 \in R^\times$, and develop `CliffordAlgebra.gspinGroup Q`, `CliffordAlgebra.gspinNorm Q`, and the similitude sandwich `CliffordAlgebra.gspinToGeneralOrthogonal Q` landing in $\mathrm{GSO}(Q)$ in rank $2m$.

**Main declarations**

- `CliffordAlgebra.evenMapOfSimilitude`, `CliffordAlgebra.evenEquivOfSimilitude`, `CliffordAlgebra.generalOrthogonalToEvenAut`, `CliffordAlgebra.generalOrthogonalToCenterEvenAut`.
- `QuadraticMap.properGeneralOrthogonalGroup`, `CliffordAlgebra.coe_generalOrthogonalToEvenAut_prod_ofFn_basis`, `CliffordAlgebra.mem_properGeneralOrthogonalGroup_iff_generalOrthogonalToEvenAut_volume`, `CliffordAlgebra.mem_properGeneralOrthogonalGroup_iff_generalOrthogonalToCenterEvenAut_eq_one`.
- `CliffordAlgebra.gspinGroup`, `CliffordAlgebra.gspinNorm`, `CliffordAlgebra.kerGSpinNormEquivSpinGroup`, `CliffordAlgebra.gspinToOrthogonal`, `CliffordAlgebra.gspinSandwich`, `CliffordAlgebra.gspinToGeneralOrthogonal`.

**Literature-linked results**

- *theorem, exact match* — Functorial action Cl₀(f, u) of quadratic similitudes on even Clifford algebras, proper general orthogonal group GSO(Q), general spin group GSpin(Q), spinor similitude norm, and vector sandwich homomorphism into GSO(Q). (12 declarations; Knus 1991; Scharlau 1985)
- *theorem, exact match* — Functoriality and reversal compatibility of even-Clifford similitude maps, spinor-norm kernel identification ker(N) ≃ Spin(Q), and proof that the GSpin sandwich representation lands in the proper general orthogonal group GSO(Q). (9 declarations; Knus 1991; Scharlau 1985; Bourbaki 2007)

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Interoperability between Clifford Grades, Spin Adjoint Actions, and `Spinᶜ` Exact Sequences

`PaperLib.LinearAlgebra.CliffordAlgebra.SpinCGradeInterop.CliffordGradeSpinCOrthogonalBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/SpinCGradeInterop/CliffordGradeSpinCOrthogonalBridge.lean) · 75 public theorems · 9 definitions · 1,242 lines

This module bridges the Spin and `Spinᶜ` orthogonal-action APIs with the exterior-grade decomposition of a Clifford algebra away from characteristic `2`, together with the central order-two element of the even unitary group and the three canonical exact sequences governing `Spinᶜ(Q)`. All results are proved from standard Lean axioms.

**Main declarations**

- `LinearAlgebra.SpinCCartanInterop.spinAdjointAlgEquiv`, `LinearAlgebra.SpinCCartanInterop.spinAdjointAlgEquiv_apply`, `LinearAlgebra.SpinCCartanInterop.spinAdjointAlgEquivHom`: the `R`-algebra automorphism of `CliffordAlgebra Q` induced by `CliffordAlgebra.spinToOrthogonal Q s`, coinciding with twisted adjoint conjugation `x ↦ s * x * star s`.
- `LinearAlgebra.SpinCCartanInterop.spinConj_involute`, `LinearAlgebra.SpinCCartanInterop.spinConj_reverse`, `LinearAlgebra.SpinCCartanInterop.spinConj_star`, `LinearAlgebra.SpinCCartanInterop.map_spinConj`, `LinearAlgebra.SpinCCartanInterop.spinConj_mem_evenOdd_iff`, `LinearAlgebra.SpinCCartanInterop.spinConj_mem_even_iff`: characteristic-free commutation with involution, reversion, Clifford conjugation `star`, isometry naturality, and parity invariance.
- `LinearAlgebra.SpinCCartanInterop.spinVectorAction_preserves_gradeOne`, `LinearAlgebra.SpinCCartanInterop.spinConj_mem_gradeSubmodule_iff`, `LinearAlgebra.SpinCCartanInterop.spinConj_gradeProj`, `LinearAlgebra.SpinCCartanInterop.gradeDecomposeEquiv_spinConj`: preservation of fixed-grade submodules and commutation with grade projections and direct-sum decomposition.
- `LinearAlgebra.SpinCCartanInterop.spinAdjointGradeEquiv`, `LinearAlgebra.SpinCCartanInterop.exteriorPowerOrthogonalEquiv`, `LinearAlgebra.SpinCCartanInterop.spinVectorAction_gradeSubmodule_equiv`: intertwining of the restricted Spin adjoint action on `gradeSubmodule Q k` with `⋀^k (spinVectorAction Q s)`.
- `LinearAlgebra.SpinCCartanInterop.evenUnitary_negOne_central_orderTwo`: centrality and exact order `2` of `CliffordAlgebra.evenUnitaryGroup.negOne Q` when `2` is invertible and `R` is nontrivial.
- `LinearAlgebra.SpinCCartanInterop.spinCKernelInclusion`, `LinearAlgebra.SpinCCartanInterop.spinCKernelEquivZModTwo`, `LinearAlgebra.SpinCCartanInterop.spinCGroup_shortExact_spin_circle`, `LinearAlgebra.SpinCCartanInterop.spinCGroup_shortExact_ofSpin_det`, `LinearAlgebra.SpinCCartanInterop.spinCGroup_shortExact_ofCircle_toSpecialOrthogonal`, `LinearAlgebra.SpinCCartanInterop.spinCAdjointAlgEquiv`: exactness of the central `ℤ/2ℤ`-quotient sequence and companion sequences for `Spinᶜ(Q)` and the induced grade-preserving adjoint action on `CliffordAlgebra Q`.
- `LinearAlgebra.SpinCCartanInterop.euclideanPlaneForm` and concrete non-vacuity witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, exact match* — Spin and Spinᶜ twisted adjoint algebra automorphisms of CliffordAlgebra Q, induced fixed-grade equivalences, and central ℤ/2ℤ kernel isomorphism for Spinᶜ(Q). (7 declarations; Berline, Getzler & Vergne 1992; Meinrenken 2013)
- *theorem, exact match* — Grade preservation and ⋀ᵏ-intertwining of Spin adjoint conjugation on CliffordAlgebra Q, order-2 centrality of -1, and exactness of the three fundamental short exact sequences of Spinᶜ(Q). (11 declarations; Berline, Getzler & Vergne 1992; Gilbert & Murray 1991; Meinrenken 2013)

**Sources**: [Berline, Getzler & Vergne 1992](https://doi.org/10.1007/978-3-642-58088-8), *Heat Kernels and Dirac Operators*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*; [Meinrenken 2013](https://doi.org/10.1007/978-3-642-36216-3), *Clifford Algebras and Lie Theory*


### Pfaffian Spinor Charts, Hyperbolic Cayley Transforms, and Infinitesimal Chart Actions

`PaperLib.LinearAlgebra.CliffordAlgebra.SpinorChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/SpinorChart.lean) · 82 public theorems · 21 definitions · 1,460 lines

Flags: 2 formalization caveats

Coordinate theory of the big-cell spinor chart on a split hyperbolic `2h`-dimensional space: matrix-to-bivector correspondence and characteristic-free Pfaffian coordinates of `bivectorExp`, split hyperbolic graph subspaces and `bivectorGraph`, hyperbolic Lie algebra `so(2h, Q)` and Cayley transform into `SO(2h, Q)`, fractional-linear chart action, projective `Spin` equivariance, and infinitesimal chart differential along the Cayley curve.

**Public declarations** (extracted from source; the module docstring lists none)

`matrixBivector`, `matrixBivector_def`, `matrixBivector_zero`, `matrixBivector_add`, `matrixBivector_smul`, `matrixBivector_neg`, `coe_matrixBivector`, `matrixBivector_ofStrictUpper_strictUpperOfMatrix`, `repr_matrixBivector_pair`, `matrixBivectorLinearEquiv`, `matrixBivectorLinearEquiv_apply`, `matrixBivectorLinearEquiv_symm_apply`, `contractLeft_coord_matrixBivector`, `repr_bivectorExp_matrixBivector`, `repr_bivectorExp_matrixBivector_even`, `bivectorExp_matrixBivector_injective`, `hyperbolicCoordEquiv`, `hyperbolicCoordEquiv_apply_fst`, `hyperbolicCoordEquiv_apply_snd`, `hyperbolicCoordEquiv_symm_apply_inl`, `hyperbolicCoordEquiv_symm_apply_inr`, `hyperbolicQuadraticForm`, `hyperbolicQuadraticForm_def`, `hyperbolicQuadraticForm_apply`, `hyperbolicIsometryEquiv`, `toLinearEquiv_hyperbolicIsometryEquiv`, `hyperbolicIsometryEquiv_apply`, `hyperbolicIsometryEquiv_symm_apply`, `hyperbolicGraphMap`, `hyperbolicGraphMap_def`, `hyperbolicGraphMap_apply`, `hyperbolicGraphSubspace`, `hyperbolicGraphSubspace_def`, `mem_hyperbolicGraphSubspace_iff`, `isTotallyIsotropic_hyperbolicGraphSubspace_iff`, `hyperbolicPolarizationBasis`, `coe_hyperbolicPolarizationBasis_apply`, `hyperbolic_bivectorGraph_matrixBivector`, `hyperbolicForm`, `hyperbolicForm_def` …

**Literature-linked results**

- *theorem, exact match* — Matrix-to-bivector correspondence, split hyperbolic quadratic form and isotropic graph subspace, hyperbolic orthogonal Lie algebra, Cayley transform, and fractional-linear spinor chart action and differential. (12 declarations; Chevalley 1997; Meinrenken 2013)
- *theorem, exact match* — Sub-Pfaffian coordinate expansion of exp(matrixBivector A), Cayley orthogonality and unit determinant in SO(2h, Q), projective Spin equivariance of the fractional-linear chart action, and infinitesimal Riccati derivative formula. (12 declarations; Chevalley 1997; Meinrenken 2013; Bourbaki 2007)

**Sources**: [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; [Meinrenken 2013](https://doi.org/10.1007/978-3-642-36216-3), *Clifford Algebras and Lie Theory*; [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Centralizers of Even-Dimensional Nondegenerate Subspace Clifford Algebras

`PaperLib.LinearAlgebra.CliffordAlgebra.SubspaceCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/SubspaceCentralizer.lean) · 2 public theorems · 2 definitions · 527 lines

This module characterizes the centralizer inside `CliffordAlgebra f` of the Clifford subalgebra `subspaceAlgebra f U` generated by a finite-dimensional nondegenerate even-dimensional subspace `U` of a quadratic space `(V, f)` over a field `F` of characteristic different from `2`. Given any orthogonal basis `v` of `U`, the centralizer decomposes as the sum of the even part of the Clifford subalgebra of `U^⊥` and the odd part of the Clifford subalgebra of `U^⊥` multiplied on the left by the volume element `ω = ι f (v 0) * ⋯ * ι f (v (n - 1))`.

**Main declarations**

- `CliffordAlgebra.mem_centralizer_subspaceAlgebra_iff`: elementwise characterization of membership in the centralizer of `subspaceAlgebra f U` via the `ℤ/2`-grading of `CliffordAlgebra (f.restrict U^⊥)` and the volume element of an orthogonal basis of `U`.
- `CliffordAlgebra.centralizer_subspaceAlgebra_eq`: submodule equality expressing the centralizer of `subspaceAlgebra f U` as the supremum of the even part of `CliffordAlgebra (f.restrict U^⊥)` and the left-translate by the volume element of its odd part.

**Literature-linked results**

- *theorem, exact match* — Characterization of the centralizer of Cl(f|_U) inside Cl(f) for an even-dimensional nondegenerate subspace U as Cl₀(f|_{U^⊥}) ⊕ ω · Cl₁(f|_{U^⊥}). (2 declarations; Bourbaki 2007; Scharlau 1985; Chevalley 1997)

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Chevalley 1997](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*


### Symplectic Clifford Algebras: Presentation, Ideal Quotient, Universal Property, and Collapses

`PaperLib.LinearAlgebra.CliffordAlgebra.SymplecticClifford.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/SymplecticClifford/Basic.lean) · 66 public theorems · 16 definitions · 979 lines

Over a commutative ring `R`, an `R`-module `V`, and an `R`-bilinear form `ω : LinearMap.BilinForm R V`, this module constructs the *symplectic Clifford algebra* (also called the *Weyl algebra of a bilinear space*) `PaperLib.SymplecticClifford ω` as the quotient of `TensorAlgebra R V` by the canonical commutator relation `[ι v, ι u] = -ω v u`:

1. **Quotient construction and defining relations**: `PaperLib.SymplecticClifford.Rel ω`, `PaperLib.SymplecticClifford ω`, canonical `Ring`/`Algebra` instances, quotient surjection `PaperLib.SymplecticClifford.mkAlgHom ω`, generator map `PaperLib.SymplecticClifford.ι ω`, commutator identities (`PaperLib.SymplecticClifford.ι_mul_ι_sub_ι_mul_ι`, `PaperLib.SymplecticClifford.ι_mul_ι_eq`, `PaperLib.SymplecticClifford.lie_ι_ι`, and alternating specializations), and scalar consistency relations (`PaperLib.SymplecticClifford.algebraMap_self_eq_zero`, `PaperLib.SymplecticClifford.algebraMap_add_symm_eq_zero`).
2. **Universal property, extensionality, and generation**: `PaperLib.SymplecticClifford.lift`, `PaperLib.SymplecticClifford.lift_ι`, `PaperLib.SymplecticClifford.ι_comp_lift`, `PaperLib.SymplecticClifford.algHom_ext`, `PaperLib.SymplecticClifford.algEquiv_ext`, `PaperLib.SymplecticClifford.induction_on`, and `PaperLib.SymplecticClifford.adjoin_range_ι_eq_top`.
3. **Two-sided ideal presentation**: `PaperLib.SymplecticClifford.ideal ω : TwoSidedIdeal (TensorAlgebra R V)`, exact identification of the defining congruence (`PaperLib.SymplecticClifford.ringCon_rel_iff_sub_mem_ideal`), `PaperLib.SymplecticClifford.ker_mkAlgHom_eq_ideal`, and the canonical $R$-algebra isomorphism `PaperLib.SymplecticClifford.equivTwoSidedQuotient` onto `(PaperLib.SymplecticClifford.ideal ω).ringCon.Quotient`.
4. **Functoriality**: `PaperLib.SymplecticClifford.map` for form-preserving `R`-linear maps and `PaperLib.SymplecticClifford.equiv` for isometric `R`-linear equivalences.
5. **Zero-form collapse and integral nontriviality witnesses**: `PaperLib.SymplecticClifford.instCommRingZero`, `PaperLib.SymplecticClifford.zeroEquivSymmetricAlgebra` identifying `PaperLib.SymplecticClifford 0` with `SymmetricAlgebra R V`, scalar injectivity and nontriviality at `ω = 0`, linear independence of powers of `ι 0 1` over `ℤ`, and nontriviality/noncommutativity of the standard symplectic form `PaperLib.SymplecticClifford.stdSymplecticTwoInt` on `ℤ × ℤ` via differential operators on `ℤ[X]`.

**Main declarations**

- `PaperLib.SymplecticClifford.Rel`, `PaperLib.SymplecticClifford`, `PaperLib.SymplecticClifford.mkAlgHom`, `PaperLib.SymplecticClifford.ι`, `PaperLib.SymplecticClifford.ι_mul_ι_sub_ι_mul_ι`, `PaperLib.SymplecticClifford.ι_mul_ι_eq`, `PaperLib.SymplecticClifford.lie_ι_ι`.
- `PaperLib.SymplecticClifford.lift`, `PaperLib.SymplecticClifford.lift_ι`, `PaperLib.SymplecticClifford.ι_comp_lift`, `PaperLib.SymplecticClifford.algHom_ext`, `PaperLib.SymplecticClifford.induction_on`, `PaperLib.SymplecticClifford.adjoin_range_ι_eq_top`.
- `PaperLib.SymplecticClifford.ideal`, `PaperLib.SymplecticClifford.ringCon_rel_iff_sub_mem_ideal`, `PaperLib.SymplecticClifford.ker_mkAlgHom_eq_ideal`, `PaperLib.SymplecticClifford.equivTwoSidedQuotient`.
- `PaperLib.SymplecticClifford.map`, `PaperLib.SymplecticClifford.equiv`.
- `PaperLib.SymplecticClifford.zeroEquivSymmetricAlgebra`, `PaperLib.SymplecticClifford.zeroAlgebraMap_injective`, `PaperLib.SymplecticClifford.zero_int_ι_one_pow_linearIndependent`, `PaperLib.SymplecticClifford.stdSymplecticTwoInt`, `PaperLib.SymplecticClifford.nontrivial_stdSymplecticTwoInt`, `PaperLib.SymplecticClifford.ι_stdSymplecticTwoInt_noncomm`, `PaperLib.SymplecticClifford.isEmpty_algHom_commRing_stdSymplecticTwoInt`.

**Sources**: [Crumeyrolle 1990](https://doi.org/10.1007/978-94-015-7877-6), *Orthogonal and Symplectic Clifford Algebras*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Standard Symplectic Forms, Weyl Algebra Isomorphism, and Characteristic-Zero Obstructions

`PaperLib.LinearAlgebra.CliffordAlgebra.SymplecticClifford.WeylEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/SymplecticClifford/WeylEquiv.lean) · 57 public theorems · 10 definitions · 845 lines

Over a commutative ring `R`, this module identifies the symplectic Clifford algebra of the standard symplectic space `(σ →₀ R) × (σ →₀ R)` (and its finite specializations `(σ → R) × (σ → R)` and `SymplecticModule.hyperbolicSpace R n`) with the universal Weyl algebra `WeylAlgebra R σ`, and derives Darboux reduction, the Wintner–Wielandt trace obstruction, and characteristic-zero infinite-dimensionality in contrast with finite-dimensional orthogonal Clifford algebras:

1. **Standard symplectic forms and hyperbolic models**: `PaperLib.SymplecticClifford.stdSymplecticForm` on `(σ →₀ R) × (σ →₀ R)`, standard basis vectors `PaperLib.SymplecticClifford.stdBasisE` and `PaperLib.SymplecticClifford.stdBasisF` with exact pairing formulas, the finite model `PaperLib.SymplecticClifford.stdSymplecticPiForm` on `(σ → R) × (σ → R)`, and isometric `LinearEquiv` bridges `PaperLib.SymplecticClifford.stdSymplecticPiEquivFinsupp` and `PaperLib.SymplecticClifford.stdSymplecticFinEquivHyperbolicSpace` onto `SymplecticModule.hyperbolicSpace R n`.
2. **Weyl algebra isomorphism**: `PaperLib.SymplecticClifford.weylAlgEquiv` identifying `PaperLib.SymplecticClifford (stdSymplecticForm σ R)` with `WeylAlgebra R σ` (`ι _ (stdBasisE i) ↦ X R i`, `ι _ (stdBasisF i) ↦ D R i`), together with the finite specializations `PaperLib.SymplecticClifford.weylAlgEquivPi` and `PaperLib.SymplecticClifford.weylAlgEquivHyperbolicSpace`.
3. **Darboux reduction, Wintner–Wielandt obstruction, and characteristic-zero infinite dimensionality**: `PaperLib.SymplecticClifford.exists_algEquiv_weylAlgebra_of_nondegenerate`, `PaperLib.SymplecticClifford.isEmpty_algHom_end_charZero`, `PaperLib.SymplecticClifford.not_finiteDimensional_charZero` (covering arbitrary alternating forms without nondegeneracy), and the orthogonal Clifford contrast `PaperLib.SymplecticClifford.finiteDimensional_cliffordAlgebra` / `PaperLib.SymplecticClifford.finrank_cliffordAlgebra_eq_two_pow` via `CliffordAlgebra.charFreeBasis`.

**Main declarations**

- `PaperLib.SymplecticClifford.stdSymplecticForm`, `PaperLib.SymplecticClifford.isAlt_stdSymplecticForm`, `PaperLib.SymplecticClifford.isSkewSymm_stdSymplecticForm`, `PaperLib.SymplecticClifford.stdBasisE`, `PaperLib.SymplecticClifford.stdBasisF`, `PaperLib.SymplecticClifford.stdSymplecticPiForm`, `PaperLib.SymplecticClifford.stdSymplecticPiEquivFinsupp`, `PaperLib.SymplecticClifford.stdSymplecticFinEquivHyperbolicSpace`.
- `PaperLib.SymplecticClifford.weylAlgEquiv`, `PaperLib.SymplecticClifford.weylAlgEquivPi`, `PaperLib.SymplecticClifford.weylAlgEquivHyperbolicSpace`.
- `PaperLib.SymplecticClifford.exists_algEquiv_weylAlgebra_of_nondegenerate`, `PaperLib.SymplecticClifford.exists_algEquiv_weylAlgebra_of_nondegenerate_of_nontrivial`, `PaperLib.SymplecticClifford.isEmpty_algHom_end_charZero`, `PaperLib.SymplecticClifford.nontrivial_of_isAlt_nondegenerate`, `PaperLib.SymplecticClifford.not_finiteDimensional_charZero`, `PaperLib.SymplecticClifford.finiteDimensional_cliffordAlgebra`, `PaperLib.SymplecticClifford.finrank_cliffordAlgebra_eq_two_pow`, `PaperLib.SymplecticClifford.nonempty_algHom_end_zmod_two`.

**Literature-linked results**

- *theorem, exact match* — Proves via trace of [P, Q] = 1 that a nontrivial nondegenerate symplectic Clifford algebra in characteristic zero admits no finite-dimensional representations and is infinite-dimensional. (2 declarations; Crumeyrolle 1990)

**Sources**: [Crumeyrolle 1990](https://doi.org/10.1007/978-94-015-7877-6), *Orthogonal and Symplectic Clifford Algebras*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Two-Dimensional Positive-Definite Real Clifford Algebra

`PaperLib.LinearAlgebra.CliffordAlgebra.TwoZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/TwoZero.lean) · 27 public theorems · 12 definitions · 801 lines

This module develops the canonical explicit identifications for the Clifford algebra of the two-dimensional sum-of-squares form:

1. Over any commutative ring `R` in which `2` is invertible, the Clifford algebra `CliffordAlgebra (QuadraticMap.weightedSumSquares R ![(1 : R), 1])` is isomorphic as an `R`-algebra to `Matrix (Fin 2) (Fin 2) R`, sending `e₀` to `diag(1, -1)` and `e₁` to the swap matrix `[[0, 1], [1, 0]]` and identifying Clifford reversal with matrix transpose. Over `ℝ`, this specializes to `TauCeti.realCliffordForm 2 0`.
2. Over `ℝ`, the even subalgebra `CliffordAlgebra.even (TauCeti.realCliffordForm 2 0)` is isomorphic as an `ℝ`-algebra to `ℂ`, sending the unit bivector `e₀ e₁` to `Complex.I`, identifying even Clifford reversal with complex conjugation, and expressing planar vectors `ι v` in `Cl(2, 0)` in complex even-subalgebra form `e₀ * z = star z * e₀`.

**Main declarations**

- `CliffordAlgebra.weightedSumSquaresTwoEquivMatrix`: explicit `R`-algebra isomorphism from `CliffordAlgebra (QuadraticMap.weightedSumSquares R ![1, 1])` to `Matrix (Fin 2) (Fin 2) R`.
- `CliffordAlgebra.realCliffordTwoZeroEquivMatrix`: specialization to `TauCeti.realCliffordForm 2 0`.
- `CliffordAlgebra.realCliffordTwoZeroBivectorUnit`: the unit bivector `e₀ e₁` in `Cl⁺(2, 0)`.
- `CliffordAlgebra.realCliffordTwoZeroEvenEquivComplex`: explicit `ℝ`-algebra isomorphism `CliffordAlgebra.even (TauCeti.realCliffordForm 2 0) ≃ₐ[ℝ] ℂ`.
- Vector-even product, dot/bivector decomposition, vector inverse, and Euler-rotation identities.

**Literature-linked results**

- *theorem, exact match* — Explicit algebra equivalences Cl(x₀² + x₁²) ≃ₐ[R] M₂(R) and Cl⁺(2, 0) ≃ₐ[ℝ] ℂ, and the planar unit bivector e₀e₁. (4 declarations; Lounesto 2001; Gilbert & Murray 1991)
- *theorem, exact match* — Intertwining of Cl(2, 0) reversal with M₂(ℝ) transpose and ℂ conjugation, unit-bivector relation (e₀e₁)² = -1, and planar geometric product decomposition uv = (u·v) + (u₀v₁ - u₁v₀)e₀e₁. (9 declarations; Lounesto 2001; Gilbert & Murray 1991)

**Sources**: [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*


### Clifford–Vahlen Transformers, Vector Similitudes, and Maks's Rank-Four Obstruction

`PaperLib.LinearAlgebra.CliffordAlgebra.Vahlen.CliffordTransformer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/Vahlen/CliffordTransformer.lean) · 53 public theorems · 7 definitions · 933 lines

This module develops the algebraic theory of Clifford–Vahlen transformers inside the Clifford algebra `CliffordAlgebra Q` of an arbitrary quadratic form `Q : QuadraticForm R M` over a commutative ring `R`:

1. **Clifford–Vahlen transformers (`PaperLib.CliffordAlgebra.IsVahlenTransformer`)**: elements `x : CliffordAlgebra Q` whose two-sided reverse products `x * reverse x` and `reverse x * x` coincide with a common scalar `algebraMap R (CliffordAlgebra Q) r` and whose vector sandwich operations `v ↦ x * ι Q v * reverse x` and `v ↦ reverse x * ι Q v * x` both preserve the vector submodule `LinearMap.range (ι Q)`. Characteristic-free closure under `0`, `1`, scalars, generators `ι Q u` (including isotropic vectors), multiplication, powers, scalar multiples, negation, `reverse`, `involute`, `star`, and vector lists yields the submonoid `PaperLib.CliffordAlgebra.vahlenTransformerSubmonoid Q`, containing `lipschitzGroup Q` whenever `2` is invertible in `R`.
2. **Vector sandwich endomorphisms (`PaperLib.CliffordAlgebra.vahlenSandwich`)**: when `2` is invertible in `R`, extracting the vector part via `CliffordAlgebra.ιInv` yields a linear endomorphism `vahlenSandwich Q x : M →ₗ[R] M` that scales `Q` by `r ^ 2` for every transformer `x` of scalar reverse norm `r`.
3. **Rank-one sufficiency**: over an integral domain `R` with `2` invertible, for the scaled squaring form `c • QuadraticMap.sq` on `R`, every Clifford element with scalar `x * reverse x` is either a scalar or a vector, hence automatically a Clifford–Vahlen transformer.
4. **Maks's rank-four obstruction (`PaperLib.CliffordAlgebra.maksElement`)**: in the rank-four Euclidean Clifford algebra over `R`, the inhomogeneous element `e₀ + e₁ * e₂` satisfies `x * reverse x = reverse x * x = 2` (so it is a unit when `2` is invertible), yet sandwiches `e₃` to `-(2 : R) • (e₀ * e₁ * e₂ * e₃)`, which lies outside `LinearMap.range (ι Q)` whenever `R` is nontrivial and `2` is invertible.

**Main declarations**

- `PaperLib.CliffordAlgebra.IsVahlenTransformer`: predicate cutting out Clifford–Vahlen transformers.
- `PaperLib.CliffordAlgebra.vahlenTransformerSubmonoid`: multiplicative submonoid of Clifford–Vahlen transformers inside `CliffordAlgebra Q`.
- `PaperLib.CliffordAlgebra.prod_map_ι_mul_reverse_prod_map_ι`: characteristic-free right reverse norm of a product of generating vectors.
- `PaperLib.CliffordAlgebra.IsVahlenTransformer.of_mem_lipschitzGroup`: every unit in `lipschitzGroup Q` is a Clifford–Vahlen transformer when `2` is invertible.
- `PaperLib.CliffordAlgebra.vahlenSandwich`: linear endomorphism `v ↦ ιInv Q (x * ι Q v * reverse x)` on `M`.
- `PaperLib.CliffordAlgebra.quadraticForm_vahlenSandwich`: quadratic similitude identity `Q (vahlenSandwich Q x v) = r ^ 2 * Q v`.
- `PaperLib.CliffordAlgebra.mul_reverse_mem_range_algebraMap_iff_rank_one`: rank-one scalar-or-vector dichotomy for elements with scalar reverse norm over an integral domain.
- `PaperLib.CliffordAlgebra.isVahlenTransformer_iff_exists_mul_reverse_eq_algebraMap_rank_one`: rank-one equivalence between `IsVahlenTransformer` and scalar reverse norm.
- `PaperLib.CliffordAlgebra.euclideanQuadForm4`, `PaperLib.CliffordAlgebra.maksElement`, `PaperLib.CliffordAlgebra.maksElementUnit`, `PaperLib.CliffordAlgebra.ringInverse_maksElement`: the rank-four sum-of-squares form, Maks's inhomogeneous element `e₀ + e₁ * e₂`, and its explicit inverse `⅟(2 : R) • reverse (maksElement R)`.
- `PaperLib.CliffordAlgebra.not_isVahlenTransformer_maksElement`, `PaperLib.CliffordAlgebra.maksElementUnit_notMem_lipschitzGroup`: Maks's element belongs to neither `IsVahlenTransformer` nor `lipschitzGroup` when `R` is nontrivial and `2` is invertible.

**Sources**: [Elstrodt, Grunewald & Mennicke 1987](https://doi.org/10.1007/bf01200359), *Vahlen's group of Clifford matrices and spin-groups*; [Waterman 1993](https://doi.org/10.1006/aima.1993.1043), *Möbius Transformations in Several Dimensions*; [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*; [Ahlfors 1981](https://openalex.org/W2061096368), *Möbius Transformations in Several Dimensions*


### Fractional Linear Clifford–Möbius Distortion and Poincaré Ball Invariance

`PaperLib.LinearAlgebra.CliffordAlgebra.Vahlen.MoebiusDistortion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/Vahlen/MoebiusDistortion.lean) · 83 public theorems · 10 definitions · 1,062 lines

Flags: 1 formalization caveat

This module develops the fractional linear Möbius action of $2 \times 2$ Clifford matrices on a quadratic module `(M, Q)`, Ahlfors's noncommutative difference distortion formula, four-point quadratic cross-ratio invariance, and Poincaré hyperbolic ball geometry via ball transvections:

1. **Clifford–Möbius action, Ahlfors bracket, and ball transvections**: over any commutative ring `R`, `g : Matrix (Fin 2) (Fin 2) (CliffordAlgebra Q)` defines `PaperLib.CliffordAlgebra.moebiusDenom` and `PaperLib.CliffordAlgebra.moebiusQuotient`, with vector extraction `PaperLib.CliffordAlgebra.moebiusAct` when `2` is invertible. For `a, x : M`, `PaperLib.CliffordAlgebra.ahlforsBracket` and `PaperLib.CliffordAlgebra.ballTransvection` satisfy two-sided Ahlfors adjugate identities (`PaperLib.Matrix.ahlforsAdjugate`, `PaperLib.Matrix.ahlforsPseudoDet`) with `1 - Q a`.
2. **Denominator cocycle, Ahlfors difference identity, quadratic distortion, and cross-ratios**: when `2` is invertible in `R`, `moebiusDenom` satisfies `D_{g h}(x) = D_g(h · x) D_h(x)`, inducing covariant composition for `moebiusQuotient` and `moebiusAct`. When `g^♯ g = δ • 1`, differences satisfy `D_g(y)^* (ι Q (g · x) - ι Q (g · y)) D_g(x) = δ • ι Q (x - y)`, yielding `ny * nx * Q (g · x - g · y) = δ ^ 2 * Q (x - y)` and invariance of `PaperLib.CliffordAlgebra.quadCrossRatio`.
3. **Lagrange–Ahlfors identity, ball transvections, and Poincaré ball invariance**: characteristic-free reverse-norm and numerator identities yield the closed vector formula for `moebiusAct Q (ballTransvection Q a) x`, the defect identity `ahlforsBracket Q a x * (1 - Q (B_a · x)) = (1 - Q a) * (1 - Q x)`, and inversion by `B_{-a}`. Over strictly ordered fields with `Q ≥ 0`, ball transvections preserve `PaperLib.CliffordAlgebra.poincareBall Q` and `PaperLib.CliffordAlgebra.poincareChordalSq Q`.
4. **Rational witnesses over `ℚ²`**: explicit calculations for `PaperLib.CliffordAlgebra.euclideanQuadForm2` on `Fin 2 → ℚ` verify ball membership, non-membership, transvection images, and chordal invariance.

**Main declarations**

- `PaperLib.CliffordAlgebra.moebiusDenom`, `PaperLib.CliffordAlgebra.moebiusQuotient`, `PaperLib.CliffordAlgebra.moebiusAct`: automorphy denominator, raw Clifford quotient, and vector Möbius image.
- `PaperLib.CliffordAlgebra.ahlforsBracket`, `PaperLib.CliffordAlgebra.ballTransvection`: Ahlfors bracket and $2 \times 2$ Clifford ball transvection matrix.
- `PaperLib.CliffordAlgebra.moebiusDenom_mul`, `PaperLib.CliffordAlgebra.moebiusQuotient_mul`, `PaperLib.CliffordAlgebra.moebiusAct_mul`: denominator cocycle and covariant action laws.
- `PaperLib.CliffordAlgebra.moebiusDenom_reverse_mul_sub_mul_moebiusDenom`, `PaperLib.CliffordAlgebra.mul_quadraticForm_moebiusAct_sub`: Ahlfors difference and quadratic distortion.
- `PaperLib.CliffordAlgebra.quadCrossRatio`, `PaperLib.CliffordAlgebra.quadraticForm_moebiusAct_four_point_mul`, `PaperLib.CliffordAlgebra.quadCrossRatio_moebiusAct`: quadratic cross-ratio and four-point invariance.
- `PaperLib.CliffordAlgebra.ahlforsBracket_sub_quadraticForm_sub`, `PaperLib.CliffordAlgebra.moebiusAct_ballTransvection`, `PaperLib.CliffordAlgebra.ahlforsBracket_mul_one_sub_quadraticForm_moebiusAct_ballTransvection`, `PaperLib.CliffordAlgebra.moebiusAct_ballTransvection_neg_moebiusAct`: ball transvection identities.
- `PaperLib.CliffordAlgebra.poincareBall`, `PaperLib.CliffordAlgebra.poincareChordalSq`, `PaperLib.CliffordAlgebra.moebiusAct_ballTransvection_mem_poincareBall`, `PaperLib.CliffordAlgebra.poincareChordalSq_moebiusAct_ballTransvection`: Poincaré ball invariance.
- `PaperLib.CliffordAlgebra.euclideanQuadForm2`, `PaperLib.CliffordAlgebra.moebiusAct_ballTransvection_euclideanQuadForm2_rat`, `PaperLib.CliffordAlgebra.poincareChordalSq_moebiusAct_euclideanQuadForm2_rat`: `ℚ²` witnesses.

**Sources**: [Ahlfors 1984](https://doi.org/10.5186/aasfm.1984.0901), *Old and new in Möbius groups*; [Ahlfors 1986](https://doi.org/10.1007/978-94-009-4728-3_15), *Clifford Numbers and Möbius Transformations in R^n*; [Waterman 1993](https://doi.org/10.1006/aima.1993.1043), *Möbius Transformations in Several Dimensions*; [Elstrodt, Grunewald & Mennicke 1987](https://doi.org/10.1007/bf01200359), *Vahlen's group of Clifford matrices and spin-groups*; [Ahlfors 1981](https://openalex.org/W2061096368), *Möbius Transformations in Several Dimensions*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*; [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*


### Ahlfors Adjugate and Pseudo-Determinant for $2 \times 2$ Matrices over Rings with Anti-Involution

`PaperLib.LinearAlgebra.CliffordAlgebra.Vahlen.PseudoDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/Vahlen/PseudoDeterminant.lean) · 54 public theorems · 6 definitions · 719 lines

Given an associative unital ring `A` and a ring anti-endomorphism `τ : A →+* Aᵐᵒᵖ`, this module develops the $2 \times 2$ Ahlfors adjugate `PaperLib.Matrix.ahlforsAdjugate τ M` and Ahlfors pseudo-determinant `PaperLib.Matrix.ahlforsPseudoDet τ M` underlying Ahlfors-type Clifford and noncommutative Möbius matrix calculus:

1. **Core operations (`PaperLib.Matrix.ahlforsAdjugate`, `PaperLib.Matrix.ahlforsPseudoDet`)**: entrywise formulas, diagonal and triangular specializations, additive compatibility, and unconditional reversal of matrix products `ahlforsAdjugate τ (M * N) = ahlforsAdjugate τ N * ahlforsAdjugate τ M`.
2. **Involutive anti-automorphism and commutative bridge**: when `τ` is involutive (`∀ x, (τ (τ x).unop).unop = x`), `ahlforsAdjugate τ` is involutive and upgrades to a ring isomorphism `PaperLib.Matrix.ahlforsAdjugateRingEquiv` onto `(Matrix (Fin 2) (Fin 2) A)ᵐᵒᵖ`; over a commutative ring `R` with `(RingEquiv.toOpposite R).toRingHom`, `ahlforsAdjugate` and `ahlforsPseudoDet` recover `Matrix.adjugate` and `Matrix.det`.
3. **Matrix-adjugate products, scalar criterion, multiplicativity, and units**: explicit entries of `M * ahlforsAdjugate τ M` and `ahlforsAdjugate τ M * M`, exact `iff` characterizations of when either product lies in the image of `algebraMap R (Matrix (Fin 2) (Fin 2) A)` in terms of the pseudo-determinant and off-diagonal `τ`-symmetry, multiplicative closure of scalar-adjugate matrices, multiplicativity of `ahlforsPseudoDet` on that locus, and constructive units `PaperLib.Matrix.unitOfAhlforsAdjugate` with explicit `Ring.inverse` formula.
4. **Noncommutative separation and nontrivial witnesses**: using `PaperLib.Matrix.transposeAntiHom` on `Matrix (Fin 2) (Fin 2) ℤ`, explicit $2 \times 2$ block matrices show that `ahlforsPseudoDet` is not globally multiplicative without off-diagonal symmetry, while genuinely non-scalar, non-identity block matrices satisfy both two-sided scalar adjugate identities with scalar `2`.

**Main declarations**

- `PaperLib.Matrix.ahlforsAdjugate`: the $2 \times 2$ τ-adjugate matrix `Matrix.of ![![(τ (M 1 1)).unop, -(τ (M 0 1)).unop], ![-(τ (M 1 0)).unop, (τ (M 0 0)).unop]]`.
- `PaperLib.Matrix.ahlforsPseudoDet`: the Ahlfors pseudo-determinant `M 0 0 * (τ (M 1 1)).unop - M 0 1 * (τ (M 1 0)).unop`.
- `PaperLib.Matrix.ahlforsAdjugate_mul`, `PaperLib.Matrix.ahlforsAdjugateRingHom`: unconditional product reversal and bundled opposite-ring homomorphism for `PaperLib.Matrix.ahlforsAdjugate`.
- `PaperLib.Matrix.ahlforsAdjugateRingEquiv`: ring isomorphism `Matrix (Fin 2) (Fin 2) A ≃+* (Matrix (Fin 2) (Fin 2) A)ᵐᵒᵖ` when `τ` is involutive.
- `PaperLib.Matrix.ahlforsAdjugate_toOpposite_eq_adjugate`, `PaperLib.Matrix.ahlforsPseudoDet_toOpposite_eq_det`: commutative specialization recovering `Matrix.adjugate` and `Matrix.det`.
- `PaperLib.Matrix.mul_ahlforsAdjugate_eq_algebraMap_iff`, `PaperLib.Matrix.ahlforsAdjugate_mul_self_eq_algebraMap_iff`: scalar product characterizations via the pseudo-determinant and off-diagonal `τ`-symmetry.
- `PaperLib.Matrix.mul_ahlforsAdjugate_mul`, `PaperLib.Matrix.ahlforsAdjugate_mul_self_mul`, `PaperLib.Matrix.ahlforsPseudoDet_mul_of_mul_ahlforsAdjugate`: multiplicative closure and pseudo-determinant multiplicativity on scalar-adjugate matrices.
- `PaperLib.Matrix.unitOfAhlforsAdjugate`, `PaperLib.Matrix.isUnit_of_mul_ahlforsAdjugate_eq_algebraMap`, `PaperLib.Matrix.ringInverse_of_mul_ahlforsAdjugate_eq_algebraMap`: constructive invertibility and `Ring.inverse` formula when `r` is a unit in `R`.
- `PaperLib.Matrix.transposeAntiHom`, `PaperLib.Matrix.exists_ahlforsPseudoDet_mul_ne`, `PaperLib.Matrix.exists_nonscalar_mul_ahlforsAdjugate_eq_two`: noncommutative separation and nontrivial positive witness over `Matrix (Fin 2) (Fin 2) ℤ`.

**Sources**: [Ahlfors 1984](https://doi.org/10.5186/aasfm.1984.0901), *Old and new in Möbius groups*; [Elstrodt, Grunewald & Mennicke 1987](https://doi.org/10.1007/bf01200359), *Vahlen's group of Clifford matrices and spin-groups*; [Waterman 1993](https://doi.org/10.1006/aima.1993.1043), *Möbius Transformations in Several Dimensions*; [Ahlfors 1981](https://openalex.org/W2061096368), *Möbius Transformations in Several Dimensions*; [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*


### The Precise Form of Ahlfors's Clifford–Vahlen Matrix Theorem

`PaperLib.LinearAlgebra.CliffordAlgebra.Vahlen.VahlenGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/CliffordAlgebra/Vahlen/VahlenGroup.lean) · 99 public theorems · 19 definitions · 1,237 lines

Specializing `PaperLib.Matrix.ahlforsAdjugate` and `PaperLib.Matrix.ahlforsPseudoDet` to Clifford reversion `(CliffordAlgebra.reverseOp (Q := Q)).toRingHom`, this module establishes:

1. Elementary matrices `PaperLib.CliffordAlgebra.vahlenTransvection` ($T_v$) and `PaperLib.CliffordAlgebra.vahlenSymplecticJ` ($J_-$), `PaperLib.CliffordAlgebra.extendedLipschitzGroup` ($\Gamma(Q)$), `PaperLib.CliffordAlgebra.extendedCliffordNorm`, `PaperLib.CliffordAlgebra.extendedLipschitzReverse`, `PaperLib.CliffordAlgebra.IsExtendedLipschitzOrZero` ($\Gamma_0(Q)$), and the one-sided, two-sided, and naive classes.
2. Three-way equivalence (`PaperLib.CliffordAlgebra.isOneSidedAhlforsMatrix_tfae`) and unique Bruhat factorizations over any field $K$ (`Invertible (2 : K)`) and quadratic space $(V, Q)$.
3. On anisotropic $(V, Q)$, `PaperLib.CliffordAlgebra.cliffordVahlenGroup` ($\mathrm{GV}(Q)$), `PaperLib.CliffordAlgebra.vahlenPseudoDetHom`, normal kernel `PaperLib.CliffordAlgebra.specialCliffordVahlenGroup`, and generation by $T_v$, $J_-$, $D_{u, \delta(u^*)^{-1}}$.
4. Maks's rank-four counterexample ($D_{w, w}$, $T_{e_3}$, $D_{w, w} T_{e_3}$) over $K$ and anisotropic $(\mathbb{Q}^4, Q_4)$, plus nontrivial existential witnesses.

**Main declarations**

- `PaperLib.CliffordAlgebra.vahlenTransvection`, `PaperLib.CliffordAlgebra.vahlenSymplecticJ`, `PaperLib.CliffordAlgebra.extendedLipschitzGroup`, `PaperLib.CliffordAlgebra.extendedCliffordNorm`, `PaperLib.CliffordAlgebra.extendedLipschitzReverse`, `PaperLib.CliffordAlgebra.IsExtendedLipschitzOrZero`
- `PaperLib.CliffordAlgebra.IsOneSidedAhlforsMatrix`, `PaperLib.CliffordAlgebra.IsTwoSidedVahlenMatrix`, `PaperLib.CliffordAlgebra.IsNaiveAhlforsMatrix`, `PaperLib.CliffordAlgebra.isOneSidedAhlforsMatrix_tfae`, `PaperLib.CliffordAlgebra.bruhatFactorization_of_lowerLeft_eq_zero`, `PaperLib.CliffordAlgebra.bruhatFactorization_of_lowerLeft_ne_zero`
- `PaperLib.CliffordAlgebra.cliffordVahlenGroup`, `PaperLib.CliffordAlgebra.vahlenPseudoDetHom`, `PaperLib.CliffordAlgebra.specialCliffordVahlenGroup`, `PaperLib.CliffordAlgebra.closure_vahlenElementaryGenerators_eq_cliffordVahlenGroup`, `PaperLib.CliffordAlgebra.maks_counterexample_rat`

**Sources**: [Elstrodt, Grunewald & Mennicke 1987](https://doi.org/10.1007/bf01200359), *Vahlen's group of Clifford matrices and spin-groups*; [Waterman 1993](https://doi.org/10.1006/aima.1993.1043), *Möbius Transformations in Several Dimensions*; [Ahlfors 1986](https://doi.org/10.1007/978-94-009-4728-3_15), *Clifford Numbers and Möbius Transformations in R^n*; [Lounesto 2001](https://doi.org/10.1017/cbo9780511526022), *Clifford Algebras and Spinors*; [Gilbert & Murray 1991](https://doi.org/10.1017/cbo9780511611582), *Clifford Algebras and Dirac Operators in Harmonic Analysis*; [Ahlfors 1981](https://openalex.org/W2061096368), *Möbius Transformations in Several Dimensions*


