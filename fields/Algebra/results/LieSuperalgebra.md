# Lie Superalgebra

Area `PaperLib.Algebra.LieSuperalgebra` of DeepMind's PaperLib: 43 modules, 2,210 public theorems, 724 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 87 | Lie Superalgebras, Substructures, Lie Superderivations, and Lie Biderivations |
| `BilinearForm` | 140 | Superspace Bilinear Forms and Quasi-Frobenius Lie Superalgebras |
| `CharTwo` | 48 | Lie Superalgebras and Derivations in Characteristic Two |
| `CharTwoForms` | 40 | Characteristic-Two Superalgebra Forms, NIS Equivalences, and Left-Alternating Algebras |
| `ChevalleyEilenbergAlgebra` | 27 | The Chevalley–Eilenberg Exterior Differential Graded Algebra |
| `ColorLie` | 64 | Color Lie Superalgebras and Commutation Factors |
| `Conformal` | 23 | Lie Conformal Superalgebras and Formal Conformal Polynomials |
| `ConformalDerivation` | 31 | Conformal Linear Maps and Conformal Derivations |
| `ConformalEndomorphismBracket` | 9 | Algebraic Structure of the General Linear Conformal Bracket |
| `Connection` | 69 | Connections, Graded Representations, Dual Superspaces, and Quasi-Frobenius Connections |
| `DividedPowerGrassmann` | 68 | Divided-Power Grassmann Superalgebras, Special Superderivations, and Witt Superalgebras |
| `EnvelopingAlgebra` | 21 | Universal Enveloping Superalgebra |
| `EnvelopingPBW` | 14 | Super-Poincaré--Birkhoff--Witt Basis Theorem |
| `EvenPoints` | 60 | Functor of Even Points for Lie Superalgebras |
| `ExteriorPairing` | 26 | Basis-Free Interior Contraction, Natural Exterior Pairing, and Adjoint Operators |
| `ExteriorSchouten` | 21 | The Schouten–Nijenhuis Bracket and Exterior Lie Superalgebras |
| `FreePresentation` | 33 | Free Lie Superalgebras, Bracket Ideals, Free Presentations, and Hopf's Formula |
| `GL11` | 94 | The Lie Superalgebra $\mathfrak{gl}(1∣1)$, Its $2$-Dimensional Representations, and Its Casimir |
| `GlOneOne` | 10 | Concrete Representation Theory of $\mathfrak{gl}(1\mid 1)$ |
| `Hamiltonian` | 86 | Hamiltonian Lie Superalgebras, Symplectic Involution, and Poisson Superbracket |
| `HamiltonianStructure` | 54 | Explicit Monomial Basis and Structure of Modular Hamiltonian Lie Superalgebras |
| `Heisenberg` | 31 | Heisenberg Lie Superalgebras: Models and Classification |
| `HighestWeight` | 82 | Graded Lie Supermodules, Triangular Decompositions, and Super Verma Modules |
| `HomLieSuperalgebra` | 36 | Hom-Superalgebras, Hom-Lie Superalgebras, and Hom-Malcev Superalgebras |
| `HomQuotient` | 55 | Lie Superalgebra Quotients, Direct Products, Capability, and Epicenter |
| `Homological` | 66 | Homological Odd Elements, Exact BRST Identities, and Odd-Tangent Lie Superalgebras |
| `IrreducibleQuotient` | 73 | Irreducible Highest-Weight Quotients, Weight Spaces, and Supercharacters |
| `LagrangianExtension` | 43 | Lagrangian (`T*` and `Π T*`) Extensions of Lie Superalgebras |
| `LocalMaps` | 76 | Inner Superderivations, Graded Quotients, Equivalences, and Local Maps on Lie Superalgebras |
| `Morphism` | 97 | Morphisms, Subalgebras, Modules, and Classical Matrix Lie Superalgebras |
| `Orthosymplectic` | 52 | Orthosymplectic Lie Superalgebra Action and Invariant Quadratic Form |
| `OrthosymplecticExt` | 114 | The Orthosymplectic Lie Superalgebra `osp(1∣2)` |
| `OrthosymplecticInvariants` | 16 | Orthosymplectic Invariant Potentials on Semi-Free Superalgebras |
| `RelativeEnvelopingPBW` | 6 | Relative Super-PBW Factorization and Character-Induced Modules |
| `SchurMultiplier` | 5 | Central-Ideal Exact Sequence and Epicenter Criterion for the Schur Multiplier |
| `SergeevVeselovFiniteness` | 21 | Orbit Finiteness for the Sergeev-Veselov Weyl Groupoid Action |
| `SuperVirasoro` | 149 | The N = 1 Super Virasoro and Centerless Super Virasoro Lie Superalgebras |
| `SuperVirasoroAutomorphisms` | 19 | Automorphisms of the N = 1 Super Virasoro Lie Superalgebras |
| `SuperVirasoroDerivations` | 14 | Derivations of the N = 1 Super Virasoro and Centerless Super Virasoro Lie Superalgebras |
| `SuperWeylGroup` | 20 | Super Weyl Groups, Even and Odd Reflections, and Associated Coxeter Matrices |
| `Superconnection` | 75 | Parity-Graded Block Supermatrices, Koszul Tensor Actions, and Superconnections |
| `UniversalEnveloping` | 59 | Universal Enveloping Superalgebras, Invariant Superforms, and Kac's Quadratic Casimir |
| `WeylGroupoid` | 76 | Cartan Space $\mathbb{k}^{n∣m}$, Weyl Groupoid of $\mathfrak{gl}(n∣m)$, and Sergeev-Veselov |

### Lie Superalgebras, Substructures, Lie Superderivations, and Lie Biderivations

`PaperLib.Algebra.LieSuperalgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/Basic.lean) · 87 public theorems · 24 definitions · 1,028 lines

Foundational theory of Lie superalgebras over commutative rings: graded submodules and homogeneous bilinear maps on `ZMod 2`-graded modules (superspaces), canonical Lie superalgebra constructions, graded substructures, graded Lie superderivations, and ordinary Lie biderivations connecting to Mathlib's `LieDerivation`.

**Main declarations**

- `Superalgebra.IsGradedSubmodule`, `Superalgebra.subGrading`, `Superalgebra.decompositionSubGrading`, `Superalgebra.coe_proj_subGrading`.
- `Superalgebra.IsHomogeneousBilinearMap`, `Superalgebra.bilinearHomogeneousPart`, `Superalgebra.bilinearHomogeneousPart_zero_add_one`, `Superalgebra.bilinearMap_ext_of_mem`.
- `LieSuperalgebra`, `LieSuperalgebra.ofLieAlgebra`, `LieSuperalgebra.ofGradedAlgebra`, `LieSuperalgebra.subalgebra`.
- `LieSuperalgebra.derivedSubmodule`, `LieSuperalgebra.centralizerSubmodule`, `LieSuperalgebra.centerSubmodule`, `LieSuperalgebra.IsAbelianSubalgebra`.
- `LieSuperalgebra.IsLieSuperderivation`, `LieSuperalgebra.lieSuperderivationSubmodule`, `LieSuperalgebra.totalLieSuperderivationSubmodule`, `LieSuperalgebra.isLieSuperderivation_bracket`, `LieSuperalgebra.IsLieSuperderivation.supercommutator`.
- `LieAlgebra.IsBiderivation`, `LieAlgebra.IsBiderivation.toLieDerivationLeft`, `LieAlgebra.IsSkewSymmetricBiderivation`, `LieAlgebra.innerBiderivation`.
- Non-vacuity and non-tautology witnesses over any nontrivial commutative ring `R` using the `2`-dimensional affine Lie algebra on `R × R` and `End_R(R × R)`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Corwin, Ne'eman & Sternberg 1975](https://doi.org/10.1103/revmodphys.47.573), *Graded Lie algebras in mathematics and physics (Bose-Fermi symmetry)*; [Xia, Wang & Xiu 2016](https://doi.org/10.1080/00927872.2016.1172617), *Linear Super-Commuting Maps and Super-Biderivations on the Super-Virasoro Algebras*; [Kac 1977](https://doi.org/10.1007/bf01609166), *A sketch of Lie superalgebra theory*


### Superspace Bilinear Forms and Quasi-Frobenius Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.BilinearForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/BilinearForm.lean) · 140 public theorems · 24 definitions · 1,135 lines

Foundational theory of bilinear forms on `ZMod 2`-graded modules (superspaces) and quasi-Frobenius and Frobenius Lie superalgebras over commutative rings, proved under standard Lean axioms.

**Main declarations**

- `LieSuperalgebra.bilinForm_ext_of_mem`, `LieSuperalgebra.IsHomogeneousBilinForm`, `LieSuperalgebra.bilinFormHomogeneousPart`, `LieSuperalgebra.upsetBilinForm`, `LieSuperalgebra.IsSuperSymmBilinForm`, `LieSuperalgebra.IsSuperSkewBilinForm`, `LieSuperalgebra.IsOrthosymplecticForm`, `LieSuperalgebra.IsPeriplecticForm`.
- `LieSuperalgebra.even_finrank_zero_of_orthosymplectic`, `LieSuperalgebra.finrank_zero_eq_finrank_one_of_periplectic`.
- `LieSuperalgebra.IsClosedSuperForm`, `LieSuperalgebra.IsExactSuperForm`, `LieSuperalgebra.IsQuasiFrobenius`, `LieSuperalgebra.IsOrthosymplecticQuasiFrobenius`, `LieSuperalgebra.IsPeriplecticQuasiFrobenius`, `LieSuperalgebra.IsFrobenius`, `LieSuperalgebra.isClosedSuperForm_iff_bracket_left`.
- `LieSuperalgebra.IsGradedIdeal`, `LieSuperalgebra.superOrtho`, `LieSuperalgebra.IsLagrangianSubmodule`, `LieSuperalgebra.IsLagrangianIdeal`, `LieSuperalgebra.IsStrongPolarization`, `LieSuperalgebra.IsLagrangianIdeal.isAbelian`, `LieSuperalgebra.finrank_add_finrank_superOrtho`, `LieSuperalgebra.two_mul_finrank_of_isLagrangianSubmodule`.
- `LieSuperalgebra.IsHomogeneousDual`, `LieSuperalgebra.superTensorBilin`, `LieSuperalgebra.superWedge`, `LieSuperalgebra.isSuperSkewBilinForm_superWedge`, `LieSuperalgebra.isHomogeneousBilinForm_superWedge`.
- `LieSuperalgebra.stdSymplecticForm`, `LieSuperalgebra.stdOrthosymplecticForm`, `LieSuperalgebra.stdPeriplecticForm`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Bouarroudj & Maeda 2022](https://doi.org/10.1142/s0219498824500014), *Double and Lagrangian extensions for quasi-Frobenius Lie superalgebras*; [Bajo, Benayadi & Medina 2007](https://doi.org/10.1016/j.jalgebra.2007.06.001), *Symplectic structures on quadratic Lie algebras*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


### Lie Superalgebras and Derivations in Characteristic Two

`PaperLib.Algebra.LieSuperalgebra.CharTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/CharTwo.lean) · 48 public theorems · 22 definitions · 932 lines

Foundational formalization of Lie superalgebraic structures over commutative rings `R` of characteristic `2`:

1. **Dual superspace grading**: canonical internal `ZMod 2`-decomposition `Superalgebra.dualGrading` on `Module.Dual R M` for any internally `ZMod 2`-graded `R`-module `(M, ℳ)`.
2. **Characteristic-two Lie superalgebras and desuperization**: `LieSuperalgebraTwo` equipping `LieSuperalgebra` with alternating even bracket `[x, x] = 0` (`x ∈ ℒ 0`) and squaring `s : ↥(ℒ 1) → ↥(ℒ 0)` satisfying quadratic scaling, polarization, and `[s(x), y] = [x, [x, y]]`; consequences including `[x, x] = 0` on all elements, ungraded symmetry and Jacobi identity, component-wise constructor `LieSuperalgebraTwo.mkOfDecomp`, desuperization `LieRing`/`LieAlgebra` (`F(g)`), morphisms `IsLieSuperalgebraHomTwo`, subalgebras `subalgebraTwo`, derived series `derivedSeriesTwo`, special center `specialCenterSubmodule`, and null-squaring cone `coneSet`.
3. **Derivations in characteristic two**: ungraded derivations `IsLieDerivationTwo` (even-argument Leibniz rule and squaring derivation rule), proof that the squaring derivation rule implies the Leibniz rule on odd arguments and hence ungraded Leibniz everywhere, closure under inner brackets and commutators, and graded superderivations `IsLieSuperderivationTwo`.
4. **Non-vacuity and sharpness witnesses**: concrete `[CharP R 2]` `[Nontrivial R]` Heisenberg-type superalgebra `heiLieSuperalgebraTwo R` and shift endomorphism `heiShiftEnd R` separating `IsLieSuperderivation` from `IsLieDerivationTwo`.

**Main declarations**

- `Superalgebra.dualGrading`, `Superalgebra.dualProj`, `Superalgebra.instDecompositionDualGrading`, `Superalgebra.proj_dualGrading_apply`, `Superalgebra.dualEval_eq_zero_of_mem_ne`.
- `LieSuperalgebraTwo`, `LieSuperalgebraTwo.mkOfDecomp`, `LieSuperalgebraTwo.coe_squaring_smul`, `LieSuperalgebraTwo.coe_squaring_add`, `LieSuperalgebraTwo.squaring_zero`, `LieSuperalgebraTwo.bracket_self_od`, `LieSuperalgebraTwo.bracket_self`, `LieSuperalgebraTwo.bracket_symm`, `LieSuperalgebraTwo.bracket_jacobi_cyclic`, `LieSuperalgebraTwo.bracket_jacobi_ungraded`, `LieSuperalgebraTwo.desuperizeLieRing`, `LieSuperalgebraTwo.desuperizeLieAlgebra`, `LieSuperalgebraTwo.bilinLieRing`, `LieSuperalgebraTwo.bilinLieAlgebra`, `LieSuperalgebraTwo.subalgebraTwo`, `LieSuperalgebraTwo.coe_subalgebraTwo_squaring`, `LieSuperalgebraTwo.derivedStep`, `LieSuperalgebraTwo.derivedSeriesTwo`, `LieSuperalgebraTwo.isGradedSubmodule_derivedSeriesTwo`, `LieSuperalgebraTwo.specialCenterSubmodule`, `LieSuperalgebraTwo.isGradedSubmodule_specialCenterSubmodule`, `LieSuperalgebraTwo.coneSet`, `LieSuperalgebraTwo.smul_mem_coneSet`, `LieSuperalgebraTwo.IsLieSuperalgebraHomTwo`, `LieSuperalgebraTwo.isLieSuperalgebraHomTwo_id`, `LieSuperalgebraTwo.IsLieSuperalgebraHomTwo.comp`.
- `LieSuperalgebraTwo.IsLieDerivationTwo`, `LieSuperalgebraTwo.IsLieDerivationTwo.leibniz`, `LieSuperalgebraTwo.isLieDerivationTwo_iff_leibniz`, `LieSuperalgebraTwo.IsLieDerivationTwo.commutator`, `LieSuperalgebraTwo.isLieDerivationTwo_bracket`, `LieSuperalgebraTwo.IsLieSuperderivationTwo`, `LieSuperalgebraTwo.IsLieSuperderivationTwo.isLieSuperderivation`, `LieSuperalgebraTwo.lieDerivationTwoSubmodule`, `LieSuperalgebraTwo.homogLieDerivationTwoSubmodule`.
- `LieSuperalgebraTwo.heiBracket`, `LieSuperalgebraTwo.heiBracket_apply`, `LieSuperalgebraTwo.heiLieSuperalgebraTwo`, `LieSuperalgebraTwo.heiLieSuperalgebraTwo_bracket`, `LieSuperalgebraTwo.coe_heiLieSuperalgebraTwo_squaring`, `LieSuperalgebraTwo.heiLieSuperalgebraTwo_nontrivial`, `LieSuperalgebraTwo.heiShiftEnd`, `LieSuperalgebraTwo.isLieSuperderivation_and_not_isLieDerivationTwo`.

**Sources**: [Seligman 1967](https://doi.org/10.1007/978-3-642-94985-2), *Modular Lie Algebras*; [Strade 2004](https://doi.org/10.1515/9783110197945), *Simple Lie Algebras over Fields of Positive Characteristic*; [Bouarroudj, Lebedev, Leites & Shchepochkina 2021](https://doi.org/10.1093/imrn/rnab265), *Classification of Simple Lie Superalgebras in Characteristic 2*; [Benayadi & Bouarroudj 2018](https://doi.org/10.1016/j.jalgebra.2018.06.005), *Double extensions of Lie superalgebras in characteristic 2 with nondegenerate invariant supersymmetric bilinear form*


### Characteristic-Two Superalgebra Forms, NIS Equivalences, and Left-Alternating Algebras

`PaperLib.Algebra.LieSuperalgebra.CharTwoForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/CharTwoForms.lean) · 40 public theorems · 13 definitions · 808 lines

Theory of bilinear forms on Lie superalgebras in characteristic `2` and their correspondence with invertible even derivations and left-alternating (hence left-symmetric) star products:

1. **Characteristic-two bilinear forms**: parity-homogeneous forms `LinearMap.BilinForm.IsHomogeneous`, `0̄`-antisymmetric (`IsZeroAntisymmetric`), `1̄`-antisymmetric (`IsOneAntisymmetric`), representing operators `opOfBilin` and `opOfBilinEquiv`, invariant forms (`LieSuperalgebra.IsInvariantForm`), non-degenerate invariant `0̄`-antisymmetric forms (`LieSuperalgebra.IsNIS`), and `Δ`-invariant endomorphisms (`LieSuperalgebra.IsDeltaInvariant`).
2. **Closed `1̄`-antisymmetric forms and NIS bridge**: closed `2`-cocycle forms `LieSuperalgebraTwo.IsClosedForm` and the equivalence `isOneAntisymmetric_and_isClosedForm_iff_isDeltaInvariant` linking them to even `B`-invariant derivations.
3. **Left-alternating algebras and star products**: `LinearMap.IsLeftAlternating`, polarization to `LinearMap.IsLeftSymmetric` in characteristic `2`, the star product `derivStarMul Δ` from an invertible derivation (and `2`-step nilpotent / finite-dimensional criteria), the dual star product `sympStarMul ℒ ω` from a closed `1̄`-antisymmetric perfect pairing, and reconstruction `LieSuperalgebraTwo.ofDerivStarMul`.
4. **Sharpness witnesses**: `LieSuperalgebraTwo.forms_sharpness_witnesses` separating `IsZeroAntisymmetric`, `IsOneAntisymmetric`, and `IsDeltaInvariant` from plain self-adjointness.

**Main declarations**

- `LinearMap.BilinForm.IsHomogeneous`, `LinearMap.BilinForm.IsZeroAntisymmetric`, `LinearMap.BilinForm.IsOneAntisymmetric`, `LinearMap.BilinForm.isHomogeneous_compLeft_of_isHomogeneous`, `LinearMap.BilinForm.opOfBilin`, `LinearMap.BilinForm.apply_opOfBilin_left`, `LinearMap.BilinForm.eq_opOfBilin_of_forall_apply`, `LinearMap.BilinForm.opOfBilinEquiv`, `LinearMap.BilinForm.opOfBilinEquiv_toLinearMap`, `LinearMap.BilinForm.apply_opOfBilinEquiv_left`, `LinearMap.BilinForm.isPerfPair_compLeft`.
- `LieSuperalgebra.IsInvariantForm`, `LieSuperalgebra.IsNIS`, `LieSuperalgebra.IsDeltaInvariant`, `LieSuperalgebra.isDeltaInvariant_iff_of_isHomogeneous_one`.
- `LieSuperalgebraTwo.IsClosedForm`, `LieSuperalgebraTwo.isOneAntisymmetric_and_isClosedForm_of_isDeltaInvariant`, `LieSuperalgebraTwo.isOneAntisymmetric_and_isClosedForm_iff_isDeltaInvariant`, `LieSuperalgebraTwo.exists_isOneAntisymmetric_isClosedForm_iff_isDeltaInvariant`.
- `LinearMap.IsLeftAlternating`, `LinearMap.IsLeftAlternating.isLeftSymmetric`, `LieAlgebra.derivStarMul`, `LieAlgebra.commBracket_derivStarMul_apply`, `LieAlgebra.isLeftSymmetric_derivStarMul`, `LieAlgebra.mulAssociator_derivStarMul_self`, `LieAlgebra.isLeftAlternating_derivStarMul_of_twoStepNilpotent`, `LieAlgebra.isLeftAlternating_derivStarMul_of_finiteDimensional`.
- `LieSuperalgebraTwo.lie_derivStarMul_self_eq_iff`, `LieSuperalgebraTwo.ofDerivStarMul`, `LieSuperalgebraTwo.ofDerivStarMul_bracket`, `LieSuperalgebraTwo.coe_ofDerivStarMul_squaring`, `LieSuperalgebraTwo.sympStarMul`, `LieSuperalgebraTwo.apply_sympStarMul_left`, `LieSuperalgebraTwo.sympStarMul_add_swap`, `LieSuperalgebraTwo.sympStarMul_self_eq_squaring`, `LieSuperalgebraTwo.sympStarMul_eq_inv_bracket_apply`, `LieSuperalgebraTwo.isLeftSymmetric_sympStarMul`, `LieSuperalgebraTwo.mulAssociator_sympStarMul_self_of_mem_one`, `LieSuperalgebraTwo.forms_sharpness_witnesses`.

**Sources**: [Strade 2004](https://doi.org/10.1515/9783110197945), *Simple Lie Algebras over Fields of Positive Characteristic*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Benayadi & Bouarroudj 2018](https://doi.org/10.1016/j.jalgebra.2018.06.005), *Double extensions of Lie superalgebras in characteristic 2 with nondegenerate invariant supersymmetric bilinear form*; [Bouarroudj, Lebedev, Leites & Shchepochkina 2021](https://doi.org/10.1093/imrn/rnab265), *Classification of Simple Lie Superalgebras in Characteristic 2*; [Medina & Revoy 1985](https://doi.org/10.24033/asens.1496), *Algèbres de Lie et produit scalaire invariant*


### The Chevalley–Eilenberg Exterior Differential Graded Algebra

`PaperLib.Algebra.LieSuperalgebra.ChevalleyEilenbergAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/ChevalleyEilenbergAlgebra.lean) · 27 public theorems · 8 definitions · 983 lines

This module constructs the Chevalley–Eilenberg exterior commutative differential graded algebra on `ExteriorAlgebra R (Module.Dual R 𝔪)` for any Lie `R`-algebra `𝔪` over a commutative ring `R` admitting a finite totally ordered basis `b : Module.Basis ι R 𝔪`, proved under standard Lean axioms:

1. **Degree-one coboundary and basis invariance** (`ChevalleyEilenberg.oneDiff`): for `α : Module.Dual R 𝔪`, `oneDiff b α ∈ ⋀[R]^2 (Module.Dual R 𝔪)` is characterized by the natural exterior pairing identity `⟨oneDiff b α, x ∧ y⟩ = -α ⁅x, y⁆` (`oneDiff_pairing`) and is therefore independent of the choice of finite ordered basis (`oneDiff_eq`).
2. **Odd graded derivation extension** (`ChevalleyEilenberg.diff`): lifting `α ↦ (ι α, oneDiff b α)` into a twisted square-zero jet algebra produces the unique odd graded derivation `diff b` extending `oneDiff b`, shifting `ℕ`- and `ℤ`-degrees by `+1`, and enjoying full basis invariance (`diff_eq`).
3. **Square-zero coboundary and CDGA structure** (`ChevalleyEilenberg.diff_comp_self`, `ChevalleyEilenberg.isDGAlgebra`, `ChevalleyEilenberg.isCommDGAlgebra`): evaluating `diff b` of any `2`-form against a decomposable `3`-vector (`diff_twoForm_pairing`) reduces `d (d (ι α)) = 0` to the Jacobi identity of `𝔪`; graded Leibniz induction then yields `d ∘ d = 0` and the full Koszul commutative differential graded `R`-algebra structure.
4. **Abelian vanishing characterization and non-abelian rank-two affine witness**: `diff b = 0 ↔ IsLieAbelian 𝔪` (`diff_eq_zero_iff_isLieAbelian`), `diff_ne_zero_of_not_isLieAbelian`, and an explicit rank-`2` affine Lie algebra (`⁅b 0, b 1⁆ = b 1`) with `diff b ≠ 0` over any nontrivial commutative ring `R` (`exists_rank_two_lieAlgebra_diff_ne_zero`).

**Main declarations**

- `ChevalleyEilenberg.oneDiff`, `ChevalleyEilenberg.oneDiff_def`, `ChevalleyEilenberg.oneDiff_mem`, `ChevalleyEilenberg.oneDiff_mem_integerGrading`, `ChevalleyEilenberg.oneDiff_pairing`, `ChevalleyEilenberg.oneDiff_eq`.
- `ChevalleyEilenberg.diff`, `ChevalleyEilenberg.diff_one`, `ChevalleyEilenberg.diff_algebraMap`, `ChevalleyEilenberg.diff_ι`, `ChevalleyEilenberg.diff_ι_pairing`, `ChevalleyEilenberg.diff_mul`, `ChevalleyEilenberg.diff_mul_of_mem_exteriorPower`, `ChevalleyEilenberg.diff_mul_of_mem_integerGrading`, `ChevalleyEilenberg.diff_unique`, `ChevalleyEilenberg.diff_mem_exteriorPower`, `ChevalleyEilenberg.diff_mem`, `ChevalleyEilenberg.diff_eq`.
- `ChevalleyEilenberg.diff_twoForm_pairing`, `ChevalleyEilenberg.diff_diff_apply`, `ChevalleyEilenberg.diff_comp_self`, `ChevalleyEilenberg.isDGAlgebra`, `ChevalleyEilenberg.isCommDGAlgebra`.
- `ChevalleyEilenberg.oneDiff_eq_zero_of_isLieAbelian`, `ChevalleyEilenberg.diff_eq_zero_of_isLieAbelian`, `ChevalleyEilenberg.oneDiff_eq_zero_iff_isLieAbelian`, `ChevalleyEilenberg.diff_eq_zero_iff_isLieAbelian`, `ChevalleyEilenberg.diff_ne_zero_of_not_isLieAbelian`, `ChevalleyEilenberg.exists_rank_two_lieAlgebra_diff_ne_zero`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*; [Chevalley & Eilenberg 1948](https://doi.org/10.1090/s0002-9947-1948-0024908-8), *Cohomology theory of Lie groups and Lie algebras*; [Koszul 1985](https://openalex.org/W7008767060), *Crochet de Schouten-Nijenhuis et cohomologie*


### Color Lie Superalgebras and Commutation Factors

`PaperLib.Algebra.LieSuperalgebra.ColorLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/ColorLie.lean) · 64 public theorems · 16 definitions · 868 lines

General theory of $\Gamma$-graded color Lie algebras ($\varepsilon$-Lie algebras / color Lie superalgebras) over a commutative ring `R`, specializing canonically to the $\mathbb{Z}/2\mathbb{Z}$ Koszul sign bicharacter and the $\mathbb{Z}_2^2 = \mathrm{ZMod}\,2 \times \mathrm{ZMod}\,2$ dot-product commutation factor $(-1)^{a_1 b_1 + a_2 b_2}$.

**Main declarations**

- `CommutationFactor`: symmetric `ℤˣ`-valued bicharacter `ε : Γ → Γ → ℤˣ` on an additive commutative group `Γ`, with canonical instances `CommutationFactor.trivial`, `CommutationFactor.zmod2`, and `CommutationFactor.zmod2Prod`.
- `ColorLieAlgebra.colorBracket`: generalized commutator/anticommutator `x * y - ε a b • (y * x)` on any ring `A`, with graded skew-symmetry, graded Leibniz identities, cyclic and Leibniz graded Jacobi identities, and grading closure.
- `ColorLieAlgebra`: typeclass for `Γ`-graded color Lie algebras over a commutative ring `R`, with `ColorLieAlgebra.bracket_swap`, `ColorLieAlgebra.bracket_jacobi_cyclic`, `ColorLieAlgebra.bracket_eq_zero_comm_of_mem`, `ColorLieAlgebra.ofGradedAlgebra`, `ColorLieAlgebra.ofLieSuperalgebra`, and `ColorLieAlgebra.centerSubmodule`.
- `ColorLieAlgebra.shiftMatrixSubmodule`, `ColorLieAlgebra.shiftMatrixGradedAlgebra`: canonical $\Gamma$-grading on `Matrix Γ Γ R` by shift degree `i - j = a`, providing a concrete nontrivial $\mathbb{Z}_2^2$-graded color Lie superalgebra witness over any nontrivial commutative ring `R` exhibiting both nonzero commutator and nonzero anticommutator brackets.

**Sources**: [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Scheunert 1979](https://doi.org/10.1063/1.524113), *Generalized Lie algebras*; [Rittenberg & Wyler 1978](https://doi.org/10.1016/0550-3213(78)90186-4), *Generalized superalgebras*; [Rittenberg & Wyler 1978](https://doi.org/10.1063/1.523552), *Sequences of Z2 x Z2 graded Lie algebras and superalgebras*; [Kleeman 1985](https://doi.org/10.1063/1.526756), *Commutation factors on generalized Lie algebras*


### Lie Conformal Superalgebras and Formal Conformal Polynomials

`PaperLib.Algebra.LieSuperalgebra.Conformal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/Conformal.lean) · 23 public theorems · 17 definitions · 583 lines

This module introduces univariate and bivariate finitely supported formal conformal polynomials (`ConfPoly`, `BivConfPoly`), the `LieConformalSuperalgebra` typeclass over a characteristic-zero field `K`, the derived formal `λ`-bracket `[a_λ b]` together with sesquilinearity and the conformal Jacobi identity, the center `Z(R)`, centralizers `Z_a(R)`, and conformal automorphisms `ConformalAut`.

**Main declarations**

- `LieConformalSuperalgebra.ConfPoly`, `LieConformalSuperalgebra.BivConfPoly`: univariate and bivariate finitely supported formal conformal polynomials `ℕ →₀ M` and `(ℕ × ℕ) →₀ M`.
- `LieConformalSuperalgebra.IsEvenTranslation`: parity preservation of the translation action `∂ = (X : K[X]) • ·`.
- `LieSuperalgebra.LieConformalSuperalgebra`: typeclass encoding a Lie conformal superalgebra structure on an internally `ZMod 2`-graded `K[X]`-module `(R, ℛ)` via its `n`-products `(C0)`–`(C3)`.
- `LieConformalSuperalgebra.lambdaBracket`: formal `λ`-bracket `[a_λ b]`, left sesquilinearity, and the conformal Jacobi identity.
- `LieConformalSuperalgebra.center`, `LieConformalSuperalgebra.centralizer`, `LieConformalSuperalgebra.ConformalAut`: center, centralizer, and automorphism group.

**Sources**: [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [D'Andrea & Kac 1998](https://doi.org/10.1007/s000290050036), *Structure theory of finite conformal algebras*; [Fattori & Kac 2002](https://doi.org/10.1016/s0021-8693(02)00504-5), *Classification of finite simple Lie conformal superalgebras*


### Conformal Linear Maps and Conformal Derivations

`PaperLib.Algebra.LieSuperalgebra.ConformalDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/ConformalDerivation.lean) · 31 public theorems · 22 definitions · 1,412 lines

This module develops conformal linear maps `Chom(M, N)` and conformal endomorphisms `Cend(R) = Chom(R, R)` over a characteristic-zero field `K`, the formal evaluation `f_λ(x)`, the general linear `λ`-bracket `[f_λ g]_μ` on `Cend(R)`, left and right composition with conformal automorphisms, and the spaces of conformal derivations `CDer(R)`, generalized conformal derivations `GDer(R)`, conformal quasiderivations `QDer(R)`, conformal centroids `C(R)`, conformal quasicentroids `QC(R)`, central conformal derivations `ZDer(R)`, and the adjoint representation `ad : R →ₗ[K[X]] Cend(R)`.

**Main declarations**

- `LieConformalSuperalgebra.ConformalLinearMap`: conformal linear maps `Chom(M, N)` equipped with their `ZMod 2`-grading `chomGrading`, `K[X]`-module structure, and formal evaluation `evalLambda`.
- `LieConformalSuperalgebra.ConformalLinearMap.gcBracket`: general linear `λ`-bracket `[f_λ g]_μ` on `Cend(R)`.
- `LieConformalSuperalgebra.cderSubmodule`, `gderSubmodule`, `qderSubmodule`, `centroidSubmodule`, `quasicentroidSubmodule`, `zderSubmodule`: graded `K[X]`-submodules of `Cend(R)`.
- `LieConformalSuperalgebra.adHom`, `LieConformalSuperalgebra.ker_adHom`: the `K[X]`-linear adjoint representation `ad : R →ₗ[K[X]] Cend(R)` and equality `ker ad = center ℛ`.

**Sources**: [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [D'Andrea & Kac 1998](https://doi.org/10.1007/s000290050036), *Structure theory of finite conformal algebras*; [Fattori & Kac 2002](https://doi.org/10.1016/s0021-8693(02)00504-5), *Classification of finite simple Lie conformal superalgebras*; [Boyallían, Kac & Liberati 2003](https://doi.org/10.1016/s0021-8693(02)00632-4), *On the classification of subalgebras of CendN and gcN*


### Algebraic Structure of the General Linear Conformal Bracket

`PaperLib.Algebra.LieSuperalgebra.ConformalEndomorphismBracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/ConformalEndomorphismBracket.lean) · 9 public theorems · 0 definitions · 796 lines

This module establishes the defining unfolding lemma and the Lie conformal superalgebra axioms for the general linear `λ`-bracket `[f_λ g]_μ = ∑_{m ≥ 0} (λ^m / m!) [f_{(m)} g]_μ` on the conformal endomorphism algebra `Cend(R) = Chom(R, R)` over a field `K` of characteristic zero: `K`-bilinearity, compatibility with the `ZMod 2`-grading `chomGrading`, left conformal sesquilinearity `(C1)`, skew-supersymmetry `(C2)`, and the conformal Jacobi identity `(C3)`.

**Main declarations**

- `LieConformalSuperalgebra.ConformalLinearMap.gcBracketMode_def`: defining formula for `ConformalLinearMap.gcBracketMode`.
- `LieConformalSuperalgebra.ConformalLinearMap.gcBracketMode_add_left`, `ConformalLinearMap.gcBracketMode_add_right`, `ConformalLinearMap.gcBracketMode_smul_left`, `ConformalLinearMap.gcBracketMode_smul_right`: `K`-bilinearity of `gcBracketMode`.
- `LieConformalSuperalgebra.ConformalLinearMap.gcBracketMode_mem_chomGrading`: `ZMod 2`-grading compatibility of `gcBracketMode`.
- `LieConformalSuperalgebra.ConformalLinearMap.gcBracketMode_partial_left`: left conformal sesquilinearity `[(∂f)_{(m)} g] = -m [f_{(m-1)} g]`.
- `LieConformalSuperalgebra.ConformalLinearMap.gcBracketMode_skew`: skew-supersymmetry `(C2)` for `gcBracketMode`.
- `LieConformalSuperalgebra.ConformalLinearMap.gcBracketMode_jacobi`: conformal Jacobi identity `(C3)` for `gcBracketMode`.

**Sources**: [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [D'Andrea & Kac 1998](https://doi.org/10.1007/s000290050036), *Structure theory of finite conformal algebras*; [Boyallían, Kac & Liberati 2003](https://doi.org/10.1016/s0021-8693(02)00632-4), *On the classification of subalgebras of CendN and gcN*


### Connections, Graded Representations, Dual Superspaces, and Quasi-Frobenius Connections

`PaperLib.Algebra.LieSuperalgebra.Connection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/Connection.lean) · 69 public theorems · 15 definitions · 1,054 lines

Foundational theory of algebraic connections on Lie superalgebras, graded representations, dual and parity-shifted dual superspaces, dual representations of flat connections, and the canonical torsion-free flat connection associated with a homogeneous quasi-Frobenius Lie superalgebra, proved under standard Lean axioms.

**Main declarations**

- `LieSuperalgebra.IsConnection`, `LieSuperalgebra.connectionTorsion`, `LieSuperalgebra.IsTorsionFree`, `LieSuperalgebra.connectionCurvature`, `LieSuperalgebra.IsFlat`, `LieSuperalgebra.IsTorsionFreeFlat`, `LieSuperalgebra.isTorsionFreeFlat_iff_isCompatibleLSSA`.
- `LieSuperalgebra.IsGradedLieSuperRep`, `LieSuperalgebra.isConnection_and_isFlat_iff_isGradedLieSuperRep`.
- `LieSuperalgebra.dualGrading`, `LieSuperalgebra.instDecompositionDualGrading`, `LieSuperalgebra.parityShiftGrading`, `LieSuperalgebra.instDecompositionParityShiftGrading`, `LieSuperalgebra.piDualGrading`, `LieSuperalgebra.instDecompositionPiDualGrading`.
- `LieSuperalgebra.dualConnRep`, `LieSuperalgebra.isGradedLieSuperRep_dualConnRep`, `LieSuperalgebra.piDualConnRep`, `LieSuperalgebra.isGradedLieSuperRep_piDualConnRep`.
- `LieSuperalgebra.qfConnection`, `LieSuperalgebra.isTorsionFreeFlat_qfConnection`, `LieSuperalgebra.isCompatibleLSSA_qfConnection`.
- `LieSuperalgebra.affineConnection`, `LieSuperalgebra.isTorsionFreeFlat_affineConnection`, `LieSuperalgebra.qfConnection_affineLieAlgebra_eq`.

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Bouarroudj & Maeda 2022](https://doi.org/10.1142/s0219498824500014), *Double and Lagrangian extensions for quasi-Frobenius Lie superalgebras*; [Medina & Revoy 1985](https://doi.org/10.24033/asens.1496), *Algèbres de Lie et produit scalaire invariant*; [Bajo, Benayadi & Medina 2007](https://doi.org/10.1016/j.jalgebra.2007.06.001), *Symplectic structures on quadratic Lie algebras*


### Divided-Power Grassmann Superalgebras, Special Superderivations, and Witt Superalgebras

`PaperLib.Algebra.LieSuperalgebra.DividedPowerGrassmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/DividedPowerGrassmann.lean) · 68 public theorems · 18 definitions · 1,068 lines

Divided-power Grassmann superalgebras $\Lambda_R(m, n) = \Gamma_R(R^m) \otimes_R \Lambda_R(R^n)$, truncated graded subalgebras $\Lambda_R(m, n; \underline{t})$, special superderivations $D_y$, and generalized/truncated Witt Lie superalgebras $W_R(m, n)$ and $W_R(m, n; \underline{t})$.

**Main declarations**

- `DividedPowerGrassmann`, `dpGrassmannBasis`, `dpGrassmannMonomial`, `varParity`, `genVar`, `dpMonomial_mul_dpMonomial`, `dpGrassmannMonomial_mul_dpGrassmannMonomial`, `genVar_inl_mul_dpGrassmannMonomial`, `genVar_inr_mul_dpGrassmannMonomial`, `dpGrassmannGrading`, `instGradedAlgebraDPGrassmannGrading`, `instIsSuperCommutativeDPGrassmannGrading`.
- `truncBound`, `IsTruncMultiIndex`, `truncDPGrassmannSubmodule`, `mul_mem_truncDPGrassmannSubmodule`, `proj_mem_truncDPGrassmannSubmodule`.
- `dpCoordDeriv`, `specialDeriv`, `specialDeriv_inl_monomial`, `specialDeriv_inr_monomial`, `specialDeriv_genVar`, `isSuperderivation_specialDeriv`, `specialDeriv_comp_comm`, `specialDeriv_mem_truncDPGrassmannSubmodule`, `eq_algebraMap_of_forall_specialDeriv_eq_zero`.
- `WittSuperalgebra`, `wittGrading`, `wittAction`, `wittAction_injective`, `isSuperderivation_wittAction`, `wittBracket`, `wittAction_wittBracket_of_mem`, `wittBracket_mem_grading`, `wittBracket_skew`, `wittBracket_jacobi`, `truncWittSubmodule`, `wittBracket_mem_truncWittSubmodule`, `truncWittGradedPart`, `truncWittGradedPart_neg_one_iff`.

**Sources**: [Strade 2004](https://doi.org/10.1515/9783110197945), *Simple Lie Algebras over Fields of Positive Characteristic*; [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Kostrikin & Shafarevich 1969](https://doi.org/10.1070/im1969v003n02abeh000766), *Graded Lie algebras of finite characteristic*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


### Universal Enveloping Superalgebra

`PaperLib.Algebra.LieSuperalgebra.EnvelopingAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/EnvelopingAlgebra.lean) · 21 public theorems · 13 definitions · 489 lines

Constructs the universal enveloping superalgebra `EnvelopingSuperalgebra R ℒ` of a Lie superalgebra `(L, ℒ)` over a commutative ring `R` as a `RingQuot` of `TensorAlgebra R L` by the graded supercommutator relations, equips it with its canonical internal `ZMod 2`-grading `envelopingSuperGrading R ℒ` (`GradedAlgebra`), establishes its universal property `envelopingLift` and functoriality `envelopingMap`, defines subalgebra spans `envelopingSubalgebra R ℒ N`, and proves that the character-induced left ideal `inducedCharacterLeftIdeal R ℒ B χ` is `ZMod 2`-graded.

**Main declarations**

- `LieSuperalgebra.EnvelopingSuperRel`, `LieSuperalgebra.EnvelopingSuperalgebra`, `LieSuperalgebra.envelopingSuperGrading`, `LieSuperalgebra.instGradedAlgebraEnvelopingSuperGrading`: universal enveloping superalgebra `U(L)` and its internal `ZMod 2`-grading.
- `LieSuperalgebra.envelopingι`, `LieSuperalgebra.envelopingι_mem`, `LieSuperalgebra.envelopingι_supercommutator`, `LieSuperalgebra.envelopingLift`, `LieSuperalgebra.envelopingLift_unique`, `LieSuperalgebra.envelopingMap`: canonical embedding, universal property, and functoriality.
- `LieSuperalgebra.envelopingSubalgebra`, `LieSuperalgebra.inducedCharacterLeftIdeal`, `LieSuperalgebra.isGradedSubmodule_inducedCharacterLeftIdeal`: subalgebra spans and grading of character-induced left ideals.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*


### Super-Poincaré--Birkhoff--Witt Basis Theorem

`PaperLib.Algebra.LieSuperalgebra.EnvelopingPBW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/EnvelopingPBW.lean) · 14 public theorems · 25 definitions · 1,373 lines

Proves the Super-Poincaré--Birkhoff--Witt (Super-PBW) basis theorem for the universal enveloping superalgebra `EnvelopingSuperalgebra K ℒ` over any field `K` of characteristic zero and deduces injectivity of the canonical Lie superalgebra embedding `envelopingι K ℒ`.

**Main declarations**

- `LieSuperalgebra.wordProd`, `LieSuperalgebra.IsSuperExponent`, `LieSuperalgebra.pbwMonomial`, `LieSuperalgebra.pbwSuperMonomial`: ordered PBW monomials and super-exponent vectors.
- `LieSuperalgebra.pbwUnifiedBasis`, `LieSuperalgebra.pbwBasis`, `LieSuperalgebra.pbwSuperMonomial_linearIndependent`: unified and parity-split Super-PBW bases over `[Field K] [CharZero K]`.
- `LieSuperalgebra.envelopingι_injective`: injectivity of `envelopingι K ℒ : L →ₗ[K] U(L)`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Corwin, Ne'eman & Sternberg 1975](https://doi.org/10.1103/revmodphys.47.573), *Graded Lie algebras in mathematics and physics (Bose-Fermi symmetry)*; [Ross 1965](https://doi.org/10.1090/s0002-9947-1965-0185043-1), *Representations of Graded Lie Algebras*


### Functor of Even Points for Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.EvenPoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/EvenPoints.lean) · 60 public theorems · 19 definitions · 830 lines

Equips `EvenPoints 𝒜 ℒ = (𝒜_0 ⊗_R ℒ_0) ⊕ (𝒜_1 ⊗_R ℒ_1)` with `R`- and `↥(𝒜 0)`-module structures, the Koszul-signed Lie bracket (`LieRing`, `LieAlgebra` over `R` and `↥(𝒜 0)`), lifts of even superderivations and grading-preserving `Derivation R A A` maps, extensions of graded invariant bilinear forms, and a non-vacuity witness over `ExteriorAlgebra R (R × R)`.

**Public declarations** (extracted from source; the module docstring lists none)

`EvenPoints`, `zero_evenPart`, `zero_oddPart`, `add_evenPart`, `add_oddPart`, `neg_evenPart`, `neg_oddPart`, `smul_evenPart`, `smul_oddPart`, `inEven`, `inOdd`, `tmulEven`, `tmulOdd`, `tmulEven_def`, `tmulOdd_def`, `inEven_apply`, `inOdd_apply`, `evenPart_tmulEven`, `oddPart_tmulEven`, `evenPart_tmulOdd`, `oddPart_tmulOdd`, `inEven_evenPart_add_inOdd_oddPart`, `inductionOn`, `ext_tmul`, `hom_ext`, `evenMulOdd`, `coe_evenMulOdd_apply`, `evenMulOdd_one`, `evenMulOdd_mul`, `gradeZero_smul_evenPart`, `gradeZero_smul_oddPart`, `gradeZero_smul_tmulEven`, `gradeZero_smul_tmulOdd`, `bracketBilin`, `bracket_eq_bracketBilin`, `bracketBilin_apply`, `bracket_tmulEven_tmulEven`, `bracket_tmulEven_tmulOdd`, `bracket_tmulOdd_tmulEven`, `bracket_tmulOdd_tmulOdd` …

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*; [Corwin, Ne'eman & Sternberg 1975](https://doi.org/10.1103/revmodphys.47.573), *Graded Lie algebras in mathematics and physics (Bose-Fermi symmetry)*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*


### Basis-Free Interior Contraction, Natural Exterior Pairing, and Adjoint Operators

`PaperLib.Algebra.LieSuperalgebra.ExteriorPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/ExteriorPairing.lean) · 26 public theorems · 6 definitions · 626 lines

This module develops the duality theory between multivectors `ExteriorAlgebra R V` and exterior forms `ExteriorAlgebra R (Module.Dual R V)` over an arbitrary commutative ring `R`, proved under standard Lean axioms:

1. **Basis-free interior contraction** (`ExteriorAlgebra.interiorContract`): for any `R`-module `V`, left Clifford contraction along the evaluation map `Module.Dual.eval R V` squares to zero and therefore lifts by the universal property of the exterior algebra to an `R`-algebra homomorphism into `(Module.End R (ExteriorAlgebra R (Module.Dual R V)))ᵐᵒᵖ`. Contraction by a `k`-vector lowers exterior form degree by `k`.
2. **Natural exterior duality pairing** (`ExteriorAlgebra.exteriorPairing`): applying the degree-zero augmentation `ExteriorAlgebra.algebraMapInv` to `U ⌟ Ω` defines a canonical `R`-bilinear pairing `⟨Ω, U⟩` under which exterior powers of distinct degrees are orthogonal without any basis assumption (`exteriorPairing_eq_zero_of_mem_exteriorPower_ne`). Over a finite ordered basis `b`, the induced exterior bases `b.dualBasis.ExteriorAlgebra` and `b.ExteriorAlgebra` are biorthogonal (`exteriorPairing_basis`), contraction against the top volume form yields a signed complementary basis form (`interiorContract_basis_univ`), and the pairing is nondegenerate on both sides.
3. **Adjoint operators and degree reversal** (`ExteriorAlgebra.dualOp`): associated to any `R`-linear endomorphism `Φ` of `ExteriorAlgebra R V` over a finite ordered basis `b` is the unique adjoint operator `dualOp b Φ` satisfying `⟨dualOp b Φ Ω, U⟩ = ⟨Ω, Φ U⟩`, contravariant functoriality `(Φ₁ ∘ Φ₂)* = Φ₂* ∘ Φ₁*`, preservation of the square-zero property `Φ ∘ Φ = 0`, and reversal of homogeneous degree transitions between `⋀[R]^m V → ⋀[R]^n V` and `⋀[R]^n (Module.Dual R V) → ⋀[R]^m (Module.Dual R V)`.

**Main declarations**

- `ExteriorAlgebra.interiorContract`, `ExteriorAlgebra.interiorContract_one`, `ExteriorAlgebra.interiorContract_ι`, `ExteriorAlgebra.interiorContract_mul`, `ExteriorAlgebra.interiorContract_mem_integerGrading`, `ExteriorAlgebra.interiorContract_mem_exteriorPower`.
- `ExteriorAlgebra.exteriorPairing`, `ExteriorAlgebra.exteriorPairing_apply`, `ExteriorAlgebra.exteriorPairing_one_one`, `ExteriorAlgebra.exteriorPairing_ι_ι`, `ExteriorAlgebra.exteriorPairing_eq_zero_of_mem_exteriorPower_ne`, `ExteriorAlgebra.exteriorPairing_basis`, `ExteriorAlgebra.interiorContract_basis_univ`, `ExteriorAlgebra.exteriorPairing_of_mem_exteriorPower_ne`, `ExteriorAlgebra.exteriorPairing_left_nondegenerate`, `ExteriorAlgebra.exteriorPairing_right_nondegenerate`.
- `ExteriorAlgebra.dualOp`, `ExteriorAlgebra.dualOp_apply`, `ExteriorAlgebra.dualOp_pairing`, `ExteriorAlgebra.dualOp_unique`, `ExteriorAlgebra.dualOp_comp`, `ExteriorAlgebra.dualOp_comp_self_eq_zero`, `ExteriorAlgebra.dualOp_mem_exteriorPower_of_degree`, `ExteriorAlgebra.dualOp_mem_exteriorPower_add`, `ExteriorAlgebra.dualOp_mem_integerGrading`.

**Sources**: [Bourbaki 1989](https://openalex.org/W3174989280), *Lie Groups and Lie Algebras: Chapters 1-3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Koszul 1985](https://openalex.org/W7008767060), *Crochet de Schouten-Nijenhuis et cohomologie*; [Chevalley & Eilenberg 1948](https://doi.org/10.1090/s0002-9947-1948-0024908-8), *Cohomology theory of Lie groups and Lie algebras*


### The Schouten–Nijenhuis Bracket and Exterior Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.ExteriorSchouten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/ExteriorSchouten.lean) · 21 public theorems · 4 definitions · 662 lines

Given any Lie algebra `L` over an arbitrary commutative ring `R`, this module constructs and characterizes the canonical Schouten–Nijenhuis bracket on the exterior algebra `ExteriorAlgebra R L` under standard Lean axioms:

1. **Transport from the trivial-anchor Lie–Rinehart algebra**: `ExteriorAlgebra.trivialLieAlgEquiv` identifies `ExteriorAlgebra R L` with the exterior algebra of `LieRinehartAlgebra.Trivial R L`, transporting the Schouten–Rinehart bracket to the `R`-bilinear Schouten–Nijenhuis bracket `ExteriorAlgebra.schoutenBracket R L` together with generator evaluation rules on scalars and degree-`1` vectors.
2. **Gerstenhaber algebra, generator uniqueness, and shifted Lie superalgebra**: `ExteriorAlgebra.isGerstenhaberAlgebra_schoutenBracket` proves that `ExteriorAlgebra.schoutenBracket R L` equips `(ExteriorAlgebra R L, integerGrading R L)` with a Gerstenhaber algebra structure, `ExteriorAlgebra.eq_schoutenBracket` proves uniqueness among `R`-bilinear Gerstenhaber brackets extending the Lie bracket on `L`, and `ExteriorAlgebra.isGradedLieAlgebra_schoutenBracket` establishes the shifted degree-`0` `ℤ`-graded Lie superalgebra structure placing `⋀[R]^(i + 1) L` in degree `i`.
3. **Decomposable multivector wedge formulas and positive multivector grading**: `ExteriorAlgebra.schoutenBracket_ιMulti_ι` and `ExteriorAlgebra.schoutenBracket_ιMulti_mul_ιMulti` give the alternating Koszul expansion of the Schouten–Nijenhuis bracket on pure exterior products `ιMulti R (r + 1) X` and `ιMulti R (s + 1) Y`, while `ExteriorAlgebra.posGrading` and `ExteriorAlgebra.isGradedLieAlgebra_posGrading` construct the positive multivector Lie sub-superalgebra `⨁ j ≥ 1, ⋀[R]^j L`.
4. **Abelian vanishing characterization and non-abelian separation**: `ExteriorAlgebra.schoutenBracket_eq_zero_iff` proves that `schoutenBracket R L = 0` if and only if `L` is an abelian Lie algebra (`IsLieAbelian L`), illustrated by unconditional vanishing on `Derivation R R R` (`schoutenBracket_derivation_self_eq_zero`) and non-vanishing on the polynomial derivation Lie algebra `Derivation R (Polynomial R) (Polynomial R)` over any nontrivial commutative ring `R` (`schoutenBracket_derivation_polynomial_ne_zero`).

**Main declarations**

- **Trivial-anchor identification and bracket**: `ExteriorAlgebra.trivialLieAlgEquiv`, `ExteriorAlgebra.trivialLieAlgEquiv_ι`, `ExteriorAlgebra.trivialLieAlgEquiv_symm_ι`, `ExteriorAlgebra.schoutenBracket`, `ExteriorAlgebra.schoutenBracket_def`, `ExteriorAlgebra.schoutenBracket_algebraMap_algebraMap`, `ExteriorAlgebra.schoutenBracket_ι_algebraMap`, `ExteriorAlgebra.schoutenBracket_algebraMap_ι`, `ExteriorAlgebra.schoutenBracket_ι_ι`, `ExteriorAlgebra.schoutenBracket_ι_self`.
- **Gerstenhaber structure, uniqueness, and superalgebra**: `ExteriorAlgebra.isGerstenhaberAlgebra_schoutenBracket`, `ExteriorAlgebra.eq_schoutenBracket`, `ExteriorAlgebra.isGradedLieAlgebra_schoutenBracket`.
- **Multivector formulas and positive grading**: `ExteriorAlgebra.schoutenBracket_ιMulti_ι`, `ExteriorAlgebra.schoutenBracket_ιMulti_mul_ιMulti`, `ExteriorAlgebra.posGrading`, `ExteriorAlgebra.posGrading_natCast`, `ExteriorAlgebra.posGrading_of_nonneg`, `ExteriorAlgebra.posGrading_of_neg`, `ExteriorAlgebra.isGradedLieAlgebra_posGrading`.
- **Abelian characterization and separation witnesses**: `ExteriorAlgebra.schoutenBracket_eq_zero_of_isLieAbelian`, `ExteriorAlgebra.schoutenBracket_eq_zero_iff`, `ExteriorAlgebra.schoutenBracket_derivation_self_eq_zero`, `ExteriorAlgebra.schoutenBracket_derivation_polynomial_ne_zero`.

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Koszul 1985](https://openalex.org/W7008767060), *Crochet de Schouten-Nijenhuis et cohomologie*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*; [Huebschmann 1998](https://doi.org/10.5802/aif.1624), *Lie-Rinehart algebras, Gerstenhaber algebras and Batalin-Vilkovisky algebras*


### Free Lie Superalgebras, Bracket Ideals, Free Presentations, and Hopf's Formula

`PaperLib.Algebra.LieSuperalgebra.FreePresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/FreePresentation.lean) · 33 public theorems · 20 definitions · 1,138 lines

Construction of free Lie superalgebras over an arbitrary commutative ring `R`, bracket ideals `[L, I]`, free presentations, Hopf's invariant formula `M(L) = ([F, F] ∩ R) ⧸ [F, R]` for the Schur multiplier of a Lie superalgebra, and canonical presentation invariance `schurMultiplierIso`.

**Main declarations**

- `LieSuperalgebra.FreeLieSuperalgebra`, `LieSuperalgebra.freeLieSuperGrading`, `LieSuperalgebra.FreeLieSuperalgebra.ofEven`, `LieSuperalgebra.FreeLieSuperalgebra.ofOdd`, `LieSuperalgebra.FreeLieSuperalgebra.ofEven_mem_grading`, `LieSuperalgebra.FreeLieSuperalgebra.ofOdd_mem_grading`, `LieSuperalgebra.FreeLieSuperalgebra.hom_ext`, `LieSuperalgebra.FreeLieSuperalgebra.lift`, `LieSuperalgebra.FreeLieSuperalgebra.lift_ofEven_apply`, `LieSuperalgebra.FreeLieSuperalgebra.lift_ofOdd_apply`, `LieSuperalgebra.FreeLieSuperalgebra.lift_unique`: free Lie superalgebras on `ZMod 2`-graded generator sets and their universal property.
- `LieSuperalgebra.bracketIdeal`, `LieSuperalgebra.isGradedIdeal_bracketIdeal`, `LieSuperalgebra.bracketIdeal_le_derivedSubmodule_inf`, `LieSuperalgebra.bracketIdeal_mono`, `LieSuperalgebra.bracketIdeal_eq_bot_of_le_center`: bracket ideals `[L, I]` of graded ideals.
- `LieSuperalgebra.FreePresentation`, `LieSuperalgebra.FreePresentation.canonical`, `LieSuperalgebra.FreePresentation.quotient`, `LieSuperalgebra.schurMultiplier`, `LieSuperalgebra.schurMultiplier.mk`, `LieSuperalgebra.schurMultiplierIso`: free presentations and presentation-invariance of the Schur multiplier.

**Sources**: [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hopf 1941](https://doi.org/10.1007/bf02565622), *Fundamentalgruppe und zweite Bettische Gruppe*; [Batten, Moneyhun & Stitzinger 1996](https://doi.org/10.1080/00927879608825817), *On characterizing nilpotent lie algebras by their multipliers*; [Padhan & Nayak 2020](https://doi.org/10.1080/03081087.2020.1764902), *On capability and the Schur multiplier of some nilpotent Lie superalgebras*


### The Lie Superalgebra $\mathfrak{gl}(1|1)$, Its $2$-Dimensional Representations, and Its Casimir

`PaperLib.Algebra.LieSuperalgebra.GL11` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/GL11.lean) · 94 public theorems · 13 definitions · 812 lines

This module formalizes the four-dimensional Lie superalgebra $\mathfrak{gl}(1|1)$ over an arbitrary commutative ring `R`, its canonical basis $(N, H, Q^+, Q^-)$, its $2$-dimensional parametric supermatrix representations $\rho_{a,e}$ on $R^{1|1}$ (including the standard symmetric choice $a = 1/2$ with Pauli generator $\sigma_z/2$), its invariant supertrace bilinear form, and the quadratic Casimir identity $C = NH - Q^+ Q^- = [Q^+, N Q^-]_s$.

**Main declarations**

- `LieSuperalgebra.GL11`: four-component coordinate type $(n, h, q^+, q^-)$ for $\mathfrak{gl}(1|1)$ over any commutative ring `R`, with generators `N`, `H`, `QPlus`, `QMinus`.
- `LieSuperalgebra.GL11.grading`, `LieSuperalgebra.GL11.instDecompositionGrading`, `LieSuperalgebra.GL11.instLieSuperalgebra`: $\mathbb{Z}/2\mathbb{Z}$-grading and Lie superalgebra structure on `GL11 R`.
- `LieSuperalgebra.GL11.isHomologicalOdd_QPlus`, `LieSuperalgebra.GL11.isHomologicalOdd_QMinus`, `LieSuperalgebra.GL11.mem_centerSubmodule_iff`, `LieSuperalgebra.GL11.mem_derivedSubmodule_iff`: homological charges, center $R \cdot H$, and derived ideal.
- `LieSuperalgebra.GL11.repMatrix`, `LieSuperalgebra.GL11.repLinear`, `LieSuperalgebra.GL11.repHalf`: two-parameter family $\rho_{a,e}$ of $2 \times 2$ $(1|1)$-block supermatrix representations and the $a = 1/2$ specialization.
- `LieSuperalgebra.GL11.tau`, `LieSuperalgebra.GL11.tauHalf`, `LieSuperalgebra.GL11.tau_bracket_left`: invariant supertrace bilinear pairing and exact matrix evaluation.
- `LieSuperalgebra.GL11.casimir`, `LieSuperalgebra.GL11.casimir_eq_supercommutator`, `LieSuperalgebra.GL11.casimir_repMatrix`: quadratic Casimir $N H - Q^+ Q^- = [Q^+, N Q^-]_s$, centrality in any associative graded representation, and scalar value $(a - 1)e I_2$ on $R^{1|1}$.
- `LieSuperalgebra.GL11.rat_witness`: faithfulness, nondegenerate invariant pairing, and nonzero Casimir witness over `ℚ`.

**Sources**: [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Rozansky & Saleur 1992](https://doi.org/10.1016/0550-3213(92)90118-u), *Quantum field theory for the multi-variable Alexander-Conway polynomial*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*


### Concrete Representation Theory of $\mathfrak{gl}(1\mid 1)$

`PaperLib.Algebra.LieSuperalgebra.GlOneOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/GlOneOne.lean) · 10 public theorems · 12 definitions · 747 lines

Constructs the $4$-dimensional matrix Lie superalgebra $\mathfrak{gl}(1\mid 1)$ on $2 \times 2$ matrices over any commutative ring `K` (and studies its highest-weight representations over a characteristic-zero field `K`), equips it with its canonical `SuperTriangularDecomposition`, and proves:

1. Every super Verma module `M(lam, p₀)` of $\mathfrak{gl}(1\mid 1)$ has `K`-dimension `2` with explicit basis `{v₀, E₁₀ v₀}`.
2. At `lam = 0`, `M(0, p₀)` is strictly reducible (`superMaximalSubmodule ≠ ⊥`), and its irreducible quotient `L(0, p₀)` is `1`-dimensional with supercharacter `(-1)^p₀ * weightVal 0`.
3. Whenever `lam(I) ≠ 0`, `M(lam, p₀)` is already irreducible (`superMaximalSubmodule = ⊥`), witnessed non-vacuously by the diagonal weight `glOneOneUnitWeight`.

**Main declarations**

- `LieSuperalgebra.glOneOneGrading`, `LieSuperalgebra.glOneOne`, `LieSuperalgebra.glOneOneTriangular`, `LieSuperalgebra.glOneOne_one_mem_H`
- `LieSuperalgebra.glOneOne_verma_finrank`, `LieSuperalgebra.glOneOne_superMaximalSubmodule_zero_ne_bot`, `LieSuperalgebra.glOneOne_superMaximalSubmodule_eq_bot_of_ne_zero`, `LieSuperalgebra.glOneOneUnitWeight`, `LieSuperalgebra.glOneOne_superIrreducible_zero_finrank`, `LieSuperalgebra.glOneOne_weightDims_zero`, `LieSuperalgebra.glOneOne_superCharacter_zero`

**Sources**: [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Rozansky & Saleur 1992](https://doi.org/10.1016/0550-3213(92)90118-u), *Quantum field theory for the multi-variable Alexander-Conway polynomial*; [Brundan 2002](https://doi.org/10.1090/s0894-0347-02-00408-3), *Kazhdan-Lusztig polynomials and character formulae for the Lie superalgebra gl(m|n)*; [Serganova 1996](https://doi.org/10.1007/bf02433452), *Kazhdan-Lusztig polynomials and character formula for the Lie superalgebra gl(m|n)*


### Hamiltonian Lie Superalgebras, Symplectic Involution, and Poisson Superbracket

`PaperLib.Algebra.LieSuperalgebra.Hamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/Hamiltonian.lean) · 86 public theorems · 13 definitions · 1,040 lines

Equips `W_R(m, n)` and `W_R(m, n; t)` with `LieSuperalgebra` instances, develops the symplectic involution and sign in even dimensions `(2k, 2t)`, defines `D_H` and `{·, ·}`, proves `[D_H(f), D_H(g)] = D_H({f, g})`, and constructs `H_R(2k, 2t)`, `H̄_R(2k, 2t; t)`, `H_R(2k, 2t; t)`, and its standard `ℤ`-grading.

**Main declarations**

- `instLieSuperalgebraWittGrading`, `wittBracket_self_of_mem_zero`, `isGradedSubmodule_truncWittSubmodule`, `instLieSuperalgebraTruncWitt`.
- `halfShift`, `halfShiftEquiv`, `symplecticConj`, `symplecticConjEquiv`, `symplecticSign`, `symplecticSign_symplecticConj`.
- `hamiltonianMap`, `hamiltonianMap_mem_wittGrading`, `hamiltonianMap_eq_zero_iff`, `hamiltonianMap_genVar`, `hamiltonianMap_genVar_mul_symplecticConj`, `poissonBracket`, `wittBracket_hamiltonianMap`, `poissonBracket_skew`, `poissonBracket_jacobi`, `poissonLieSuperalgebra`.
- `hamiltonianSuperalgebra`, `truncHamiltonianBar`, `truncHamiltonian`, `truncHamiltonian_eq_map_derivedSubmodule`, `truncHamiltonianGradedPart`, `truncHamiltonianGradedPartSub`, `wittBracket_mem_truncHamiltonianGradedPart`.

**Sources**: [Strade 2004](https://doi.org/10.1515/9783110197945), *Simple Lie Algebras over Fields of Positive Characteristic*; [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Kostrikin & Shafarevich 1969](https://doi.org/10.1070/im1969v003n02abeh000766), *Graded Lie algebras of finite characteristic*; [Zhang & Fu 2002](https://doi.org/10.1081/agb-120003981), *Finite-dimensional Hamiltonian Lie superalgebra*


### Explicit Monomial Basis and Structure of Modular Hamiltonian Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.HamiltonianStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/HamiltonianStructure.lean) · 54 public theorems · 8 definitions · 1,058 lines

Constructs the monomial `R`-basis of `H_R(2k, 2t; t)` indexed by `TruncHamiltonianIndex`, proves the super-divergence identity for `{·, ·}`, defines degree-`-1` generators, quadratic elements, and the standard toral subalgebra `T_H` with its exact toral weight formula, and proves `Z_H(H_{-1}) = H_{-1}`, `[H, H] = H`, and `Z(H) = 0`.

**Main declarations**

- Basis: `TruncHamiltonianIndex`, `repr_specialDeriv_top_eq_zero`, `poissonBracket_eq_sum_specialDeriv_of_mem`, `repr_poissonBracket_top_eq_zero`, `hamiltonianMap_monomial_mem_truncHamiltonian`, `mem_truncHamiltonian_iff`, `existsUnique_preimage_of_mem_truncHamiltonian`, `truncHamiltonianBasis`, `truncHamiltonianGradedPart_le_truncHamiltonian`.
- Elements & Toral API: `truncHamiltonianGenElem`, `eq_of_smul_truncHamiltonianGenElem_eq`, `truncHamiltonianQuadElem`, `toralElem`, `toralElemSub`, `toralHamiltonianSubmodule`, `toralWeight`, `wittBracket_toralElem_monomial`, `bracket_genElem_quadElem`.
- Structure & Witnesses: `mem_truncHamiltonianGradedPartSub_neg_one_iff`, `centralizer_truncHamiltonianGradedPartSub_neg_one`, `derived_truncHamiltonian_eq_top`, `center_truncHamiltonian_eq_bot`, `centralizer_derived_truncHamiltonian_eq_bot`, `truncHamiltonianGenElem_ne_zero`, `toralElemSub_ne_zero`, `nontrivial_truncHamiltonian`.

**Sources**: [Strade 2004](https://doi.org/10.1515/9783110197945), *Simple Lie Algebras over Fields of Positive Characteristic*; [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Kostrikin & Shafarevich 1969](https://doi.org/10.1070/im1969v003n02abeh000766), *Graded Lie algebras of finite characteristic*; [Zhang & Fu 2002](https://doi.org/10.1081/agb-120003981), *Finite-dimensional Hamiltonian Lie superalgebra*


### Heisenberg Lie Superalgebras: Models and Classification

`PaperLib.Algebra.LieSuperalgebra.Heisenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/Heisenberg.lean) · 31 public theorems · 18 definitions · 1,448 lines

Structural classification of finite-dimensional Heisenberg and generalized Heisenberg Lie superalgebras over fields:

1. **Heisenberg and generalized Heisenberg Lie superalgebras**: definitions (`IsHeisenberg`, `IsEvenCenterHeisenberg`, `IsOddCenterHeisenberg`, `IsGeneralizedHeisenberg`) and the even/odd center dichotomy (`IsHeisenberg.even_or_odd`).
2. **Canonical concrete models**: the purely abelian superspace model `abelianGrading` / `abelianModel` of superdimension `(m | n)`, the even-center Heisenberg model `evenHeisenbergGrading` / `evenHeisenbergModel` (`H(m, n)` of superdimension `(2m + 1 | n)`), and the odd-center Heisenberg model `oddHeisenbergGrading` / `oddHeisenbergModel` (`H_m` of superdimension `(m | m + 1)`).
3. **Classification theorems**: isomorphism of every finite-dimensional odd-center Heisenberg Lie superalgebra over any field `F` with `oddHeisenbergModel F m` (`exists_iso_oddHeisenbergModel`), and isomorphism of every finite-dimensional even-center Heisenberg Lie superalgebra (over a quadratically closed field of characteristic not `2`) with `evenHeisenbergModel F m n` (`exists_iso_evenHeisenbergModel`).

**Main declarations**

- `LieSuperalgebra.IsHeisenberg`, `LieSuperalgebra.IsEvenCenterHeisenberg`, `LieSuperalgebra.IsOddCenterHeisenberg`, `LieSuperalgebra.IsHeisenberg.even_or_odd`, `LieSuperalgebra.IsGeneralizedHeisenberg`: Heisenberg and generalized Heisenberg predicates and the center-parity dichotomy.
- `LieSuperalgebra.abelianGrading`, `LieSuperalgebra.abelianModel`, `LieSuperalgebra.evenHeisenbergGrading`, `LieSuperalgebra.evenHeisenbergModel`, `LieSuperalgebra.oddHeisenbergGrading`, `LieSuperalgebra.oddHeisenbergModel`: canonical models of abelian, even-center Heisenberg, and odd-center Heisenberg Lie superalgebras.
- `LieSuperalgebra.exists_iso_oddHeisenbergModel`, `LieSuperalgebra.exists_iso_evenHeisenbergModel`: classification of finite-dimensional Heisenberg Lie superalgebras up to isomorphism.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Rodríguez-Vallarte, Salgado & Sánchez-Valenzuela 2011](https://doi.org/10.1016/j.jalgebra.2011.02.003), *Heisenberg Lie superalgebras and their invariant superorthogonal and supersymplectic forms*; [Padhan & Nayak 2020](https://doi.org/10.1080/03081087.2020.1764902), *On capability and the Schur multiplier of some nilpotent Lie superalgebras*


### Graded Lie Supermodules, Triangular Decompositions, and Super Verma Modules

`PaperLib.Algebra.LieSuperalgebra.HighestWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/HighestWeight.lean) · 82 public theorems · 30 definitions · 1,245 lines

Develops the foundational highest-weight representation theory of Lie superalgebras over commutative rings and characteristic-zero fields:

1. **Graded Lie supermodules**: `LieSupermodule`, graded submodules `IsLieSuperSubmodule`, graded hull `gradedHull`, quotient supermodules `M ⧸ N`, parity shifts `parityShift` and `shiftGrading`, degree-`0` morphisms `LieSupermoduleHom` and `LieSupermoduleEquiv`, irreducibility `LieSupermodule.IsIrreducible`, and the enveloping algebra dictionary (`envelopingAct`, `envelopingOrbit`).
2. **Triangular decompositions**: `SuperTriangularDecomposition` with purely even abelian Cartan subalgebra `H`, graded nilradicals `nNeg` and `nPos`, regular Cartan grading element `gradingElem : ↥H` grading `nNeg` by strictly negative integers, and canonical Borel character extension `borelChar`.
3. **Verma modules and highest-weight vectors**: `IsHighestWeightSuperVector`, `superVermaIdeal`, `SuperVermaModule`, `superVermaGrading`, `superVermaGenerator`, and the universal property `superVermaLift` / `existsUnique_lieSupermoduleHom_of_isHighestWeight`.

**Main declarations**

- `LieSuperalgebra.LieSupermodule`, `LieSuperalgebra.IsLieSuperSubmodule`, `LieSuperalgebra.gradedHull`, `LieSuperalgebra.LieSupermodule.IsIrreducible`, `LieSuperalgebra.quotientGrading`, `LieSuperalgebra.quotientLieSupermodule`, `LieSuperalgebra.parityShift`, `LieSuperalgebra.shiftGrading`, `LieSuperalgebra.LieSupermoduleHom`, `LieSuperalgebra.LieSupermoduleEquiv`, `LieSuperalgebra.envelopingAct`, `LieSuperalgebra.envelopingOrbit`.
- `LieSuperalgebra.SuperTriangularDecomposition`, `LieSuperalgebra.SuperTriangularDecomposition.borelSubmodule`, `LieSuperalgebra.SuperTriangularDecomposition.borelChar`.
- `LieSuperalgebra.IsHighestWeightSuperVector`, `LieSuperalgebra.superVermaIdeal`, `LieSuperalgebra.SuperVermaModule`, `LieSuperalgebra.superVermaGrading`, `LieSuperalgebra.superVermaMk`, `LieSuperalgebra.superVermaGenerator`, `LieSuperalgebra.superVermaLift`, `LieSuperalgebra.existsUnique_lieSupermoduleHom_of_isHighestWeight`.

**Sources**: [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Brundan 2002](https://doi.org/10.1090/s0894-0347-02-00408-3), *Kazhdan-Lusztig polynomials and character formulae for the Lie superalgebra gl(m|n)*; [Serganova 1996](https://doi.org/10.1007/bf02433452), *Kazhdan-Lusztig polynomials and character formula for the Lie superalgebra gl(m|n)*


### Hom-Superalgebras, Hom-Lie Superalgebras, and Hom-Malcev Superalgebras

`PaperLib.Algebra.LieSuperalgebra.HomLieSuperalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/HomLieSuperalgebra.lean) · 36 public theorems · 14 definitions · 664 lines

Foundational theory of multiplicative Hom-superalgebras, Hom-Lie superalgebras (Ammar and Makhlouf, 2010), and Hom-Malcev superalgebras (Abdaoui, Ammar, and Makhlouf; Nan, Wang, and Zhang, 2014) over commutative rings, built on internally `ZMod 2`-graded modules (superspaces) and multiplicative Hom-algebras:

1. **Hom-superalgebras and super anticommutativity**: `HomSuperalgebra` equipping an internally `ZMod 2`-graded `R`-module `(M, ℳ)` with an even `R`-bilinear multiplication `mul` and an even multiplicative `R`-linear twisting map `twist` (bridging to `HomAlgebra` via `HomSuperalgebra.toHomAlgebra`), together with graded skew-symmetry `IsSuperAnticommutative`.
2. **The Hom-super-Jacobian**: `Superalgebra.homSuperJacobian`, its grading closure, twist commutation, `R`-multilinearity, and graded skew-symmetry under `IsSuperAnticommutative`.
3. **Hom-Lie and Hom-Malcev superalgebras**: `HomLieSuperalgebra`, `HomMalcevSuperalgebra`, canonical embeddings `LieSuperalgebra.toHomLieSuperalgebra` and `HomLieSuperalgebra.toHomMalcevSuperalgebra`, and the alternative Hom-Malcev super-identity `Superalgebra.SatisfiesHomMalcevAltIdentity`.
4. **Affine `(1 | 1)`-dimensional example**: an explicit non-abelian `(1 | 1)`-dimensional Hom-Lie and Hom-Malcev superalgebra on `R × R` with nonzero even and odd sectors and a non-identity twisting map.

**Main declarations**

- `HomSuperalgebra`, `HomSuperalgebra.toHomAlgebra`, `Superalgebra.IsSuperAnticommutative`
- `Superalgebra.homSuperJacobian`, `Superalgebra.homSuperJacobian_mem`, `Superalgebra.map_twist_homSuperJacobian`, `Superalgebra.homSuperJacobian_skew_left`, `Superalgebra.homSuperJacobian_skew_right`, `Superalgebra.homSuperJacobian_cycle_left`
- `HomLieSuperalgebra`, `HomMalcevSuperalgebra`, `LieSuperalgebra.toHomLieSuperalgebra`, `HomLieSuperalgebra.toHomMalcevSuperalgebra`
- `Superalgebra.SatisfiesHomMalcevAltIdentity`
- `Superalgebra.affineHomSuperalgebra`, `Superalgebra.affineHomLieSuperalgebra`, `Superalgebra.affineHomMalcevSuperalgebra`

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Ammar, Makhlouf & Saadaoui 2013](https://doi.org/10.1007/s10587-013-0049-6), *Cohomology of Hom-Lie superalgebras and q-deformed Witt superalgebra*; [Liu, Chen & Ma 2013](https://doi.org/10.1016/j.laa.2013.06.006), *Hom-Nijienhuis operators and T⁎ -extensions of hom-Lie superalgebras*; [Nan, Wang & Zhang 2014](https://doi.org/10.1007/s11464-014-0351-0), *Hom-Malcev superalgebras*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*


### Lie Superalgebra Quotients, Direct Products, Capability, and Epicenter

`PaperLib.Algebra.LieSuperalgebra.HomQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/HomQuotient.lean) · 55 public theorems · 24 definitions · 1,091 lines

Foundational quotient, direct-product, and central-extension theory for Lie superalgebras over commutative rings built on canonical `LieSuperalgebra.Hom` and `LieSuperalgebra.Equiv` from `PaperLib.Algebra.LieSuperalgebra.Morphism` and graded ideals / quotient Lie superalgebras (`quotientLieSuperalgebra`) from `PaperLib.Algebra.LieSuperalgebra.LocalMaps`: morphism extensions (`Hom.rangeRestrict`, `Equiv.ofHom`), quotient universal property (`mkQ`, `quotientLift`, `quotientKerEquivRange`, `quotientEquivOfSurjective`), binary direct products (`directProdGrading`, `prod`), nilpotency of class two (`IsNilpotentOfClassAtMostTwo`, `IsNilpotentOfClassTwo`), central extensions (`IsCentralExtension`), capability (`IsCapable`), and the epicenter (`epicenter`) characterized both as the intersection of projected centers over all central extensions and as the least graded ideal whose quotient is capable.

**Main declarations**

- `LieSuperalgebra.Hom.isHomogeneous`, `LieSuperalgebra.Hom.bracket_mem_rangeSubmodule`, `LieSuperalgebra.Hom.rangeRestrict`, `LieSuperalgebra.Equiv.ofHom`, `LieSuperalgebra.Equiv.bijective`, `LieSuperalgebra.Equiv.injective`, `LieSuperalgebra.Equiv.surjective`: extensions of `Hom` and `Equiv`.
- `LieSuperalgebra.IsGradedIdeal.inf`, `LieSuperalgebra.isGradedIdeal_iInf`, `LieSuperalgebra.isGradedIdeal_sInf`, `LieSuperalgebra.Hom.isGradedIdeal_kerSubmodule`, `LieSuperalgebra.mkQ`, `LieSuperalgebra.quotientLift`, `LieSuperalgebra.quotientKerEquivRange`, `LieSuperalgebra.quotientEquivOfSurjective`: graded ideal lattice closure, quotient projections, and the First Isomorphism Theorem.
- `LieSuperalgebra.directProdGrading`, `LieSuperalgebra.decompositionDirectProdGrading`, `LieSuperalgebra.prod`, `LieSuperalgebra.inl`, `LieSuperalgebra.inr`, `LieSuperalgebra.fst`, `LieSuperalgebra.snd`: binary direct product of Lie superalgebras.
- `LieSuperalgebra.IsAbelian`, `LieSuperalgebra.IsNilpotentOfClassAtMostTwo`, `LieSuperalgebra.IsNilpotentOfClassTwo`: abelian and class-two nilpotent Lie superalgebras.
- `LieSuperalgebra.IsCentralExtension`, `LieSuperalgebra.IsCapable`, `LieSuperalgebra.epicenter`, `LieSuperalgebra.isCapable_quotient_epicenter`, `LieSuperalgebra.epicenter_le_of_isCapable_quotient`, `LieSuperalgebra.isLeast_isCapable_quotient`, `LieSuperalgebra.epicenter_eq_sInf_isCapable_quotient`, `LieSuperalgebra.isCapable_iff_epicenter_eq_bot`: central extensions, capability, and the epicenter characterization theorems.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Padhan & Nayak 2020](https://doi.org/10.1080/03081087.2020.1764902), *On capability and the Schur multiplier of some nilpotent Lie superalgebras*; [Batten, Moneyhun & Stitzinger 1996](https://doi.org/10.1080/00927879608825817), *On characterizing nilpotent lie algebras by their multipliers*


### Homological Odd Elements, Exact BRST Identities, and Odd-Tangent Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.Homological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/Homological.lean) · 66 public theorems · 12 definitions · 907 lines

Characteristic-free theory of homological odd elements (odd square-zero adjoint elements / BRST charges) in Lie superalgebras over commutative rings, their cycle and boundary substructures, exact BRST commutator identities for odd primitives, characteristic-`2` and central-extension sharpness witnesses, and the odd-tangent (Takiff) and BRST-extended odd-tangent Lie superalgebras associated to an arbitrary Lie algebra.

**Main declarations**

- Homological odd elements and self-superbracket characterizations: `LieSuperalgebra.IsHomologicalOdd`, `LieSuperalgebra.isHomologicalOdd_iff`, `LieSuperalgebra.IsHomologicalOdd.mem_one`, `LieSuperalgebra.IsHomologicalOdd.bracket_self_eq_zero`, `LieSuperalgebra.IsHomologicalOdd.bracket_bracket_self`, `LieSuperalgebra.IsHomologicalOdd.comp_bracket_self`, `LieSuperalgebra.two_smul_bracket_bracket_of_mem_one`, `LieSuperalgebra.bracket_bracket_self_eq_zero_iff_mem_centerSubmodule`, `LieSuperalgebra.isHomologicalOdd_of_bracket_self_eq_zero`, `LieSuperalgebra.isHomologicalOdd_iff_bracket_self_eq_zero`, `LieSuperalgebra.ofGradedAlgebra_bracket_self_of_mem_one`, `LieSuperalgebra.ofGradedAlgebra_bracket_bracket_of_mem_one`, `LieSuperalgebra.isHomologicalOdd_ofGradedAlgebra_of_sq_eq_zero`.
- Matrix index-parity superalgebras and sharpness witnesses: `LieSuperalgebra.matrixParityGrading`, `LieSuperalgebra.instGradedAlgebraMatrixParityGrading`, `LieSuperalgebra.block21Parity`, `LieSuperalgebra.charTwoCounterexampleQ`, `LieSuperalgebra.exists_mem_one_bracket_self_eq_zero_not_isHomologicalOdd_zmod2`, `LieSuperalgebra.superHeisenbergLieSuperalgebra`, `LieSuperalgebra.superHeisenberg_ad_sq_eq_zero_and_bracket_self_ne_zero`.
- Cycles, boundaries, and exact BRST commutator identities: `LieSuperalgebra.IsHomologicalOdd.isLieSuperderivation_bracket`, `LieSuperalgebra.homologicalCycles`, `LieSuperalgebra.homologicalBoundaries`, `LieSuperalgebra.IsHomologicalOdd.homologicalBoundaries_le_homologicalCycles`, `LieSuperalgebra.IsHomologicalOdd.isGradedSubmodule_homologicalCycles`, `LieSuperalgebra.IsHomologicalOdd.isGradedSubmodule_homologicalBoundaries`, `LieSuperalgebra.IsHomologicalOdd.bracket_mem_homologicalCycles`, `LieSuperalgebra.IsHomologicalOdd.cyclesLieSuperalgebra`, `LieSuperalgebra.IsHomologicalOdd.bracket_mem_homologicalBoundaries_of_mem_cycles_left`, `LieSuperalgebra.IsHomologicalOdd.bracket_mem_homologicalBoundaries_of_mem_cycles_right`, `LieSuperalgebra.IsHomologicalOdd.bracket_mem_zero`, `LieSuperalgebra.IsHomologicalOdd.bracket_self_right_eq_zero`, `LieSuperalgebra.IsHomologicalOdd.bracket_exact_exact`, `LieSuperalgebra.IsHomologicalOdd.bracket_exact_exact_eq_neg`.
- Odd-tangent (Takiff) and BRST-extended odd-tangent Lie superalgebras: `LieSuperalgebra.oddTangentLieSuperalgebra`, `LieSuperalgebra.oddTangentBRSTLieSuperalgebra`, `LieSuperalgebra.brstCharge`, `LieSuperalgebra.isHomologicalOdd_brstCharge`, `LieSuperalgebra.oddTangentBRST_bracket_brstCharge_odd`, `LieSuperalgebra.homologicalBoundaries_brstCharge_eq_zero`, `LieSuperalgebra.oddTangentBRST_bracket_exact_exact_ne_pos_of_lie_ne_zero`, `LieSuperalgebra.oddTangentBRST_sign_sensitive_matrix_rat`, `LieSuperalgebra.oddTangentBRST_sign_sensitive_sl2_rat`.

**Sources**: [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Duflo & Serganova 2005](https://doi.org/10.48550/arxiv.math/0507198), *On associated variety for Lie superalgebras*; [Takiff 1971](https://doi.org/10.1090/s0002-9947-1971-0281839-9), *Rings of Invariant Polynomials for a Class of Lie Algebras*


### Irreducible Highest-Weight Quotients, Weight Spaces, and Supercharacters

`PaperLib.Algebra.LieSuperalgebra.IrreducibleQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/IrreducibleQuotient.lean) · 73 public theorems · 21 definitions · 1,486 lines

Flags: 2 formalization caveats

Develops the Kac highest-weight quotient theory for Lie superalgebras equipped with a `SuperTriangularDecomposition` over characteristic-zero fields:

1. **Eigenvalue separation**: `shiftedEigenspace` and `strictLowerSpan` decompose any Verma module or cyclic highest-weight module as `(K ∙ v) ⊔ strictLowerSpan`, showing every proper action-stable `K`-submodule (even ungraded) lies inside `strictLowerSpan`.
2. **Maximal proper submodule and irreducible quotient**: `superMaximalSubmodule`, `SuperIrreducibleQuotient`, `superIrreducibleGrading`, `instIsIrreducibleSuperIrreducibleQuotient`, the ungraded simplicity theorem `superIrreducibleQuotient_eq_bot_or_eq_top_of_act_mem`, isomorphism classification `quotientMaximalSubmoduleEquiv`, parity-shift equivalence `superIrreducibleParityShiftEquiv`, trivial-module realization `superIrreducibleZeroEquivTrivial`, and parity-aware uniqueness `nonempty_lieSupermoduleEquiv_iff_eq`.
3. **Weight spaces, characters, supercharacters, and direct sums**: `weightSpace`, `weightEvenDim`, `weightOddDim`, `character`, `superCharacter`, `signedCharacter`, parity-shift transformation laws, invariance under `LieSupermoduleEquiv`, trivial-weight evaluations, and direct-sum additivity on `prodGrading`.

**Main declarations**

- `LieSuperalgebra.shiftedEigenspace`, `LieSuperalgebra.strictLowerSpan`, `LieSuperalgebra.envelopingOrbit_le_sup_strictLowerSpan`, `LieSuperalgebra.disjoint_shiftedEigenspace_zero_strictLowerSpan`, `LieSuperalgebra.le_strictLowerSpan_of_act_mem_of_ne_top`.
- `LieSuperalgebra.superMaximalSubmodule`, `LieSuperalgebra.SuperIrreducibleQuotient`, `LieSuperalgebra.superIrreducibleGrading`, `LieSuperalgebra.superIrreducibleMk`, `LieSuperalgebra.superIrreducibleGenerator`, `LieSuperalgebra.instIsIrreducibleSuperIrreducibleQuotient`, `LieSuperalgebra.quotientMaximalSubmoduleEquiv`, `LieSuperalgebra.superIrreducibleParityShiftEquiv`, `LieSuperalgebra.superIrreducibleZeroEquivTrivial`, `LieSuperalgebra.nonempty_lieSupermoduleEquiv_iff_eq`.
- `LieSuperalgebra.weightSpace`, `LieSuperalgebra.weightEvenDim`, `LieSuperalgebra.weightOddDim`, `LieSuperalgebra.character`, `LieSuperalgebra.superCharacter`, `LieSuperalgebra.signedCharacter`, `LieSuperalgebra.prodGrading`, `LieSuperalgebra.HasFiniteWeightSpaces`, `LieSuperalgebra.signedCharacter_prodGrading`.

**Sources**: [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Brundan 2002](https://doi.org/10.1090/s0894-0347-02-00408-3), *Kazhdan-Lusztig polynomials and character formulae for the Lie superalgebra gl(m|n)*; [Serganova 1996](https://doi.org/10.1007/bf02433452), *Kazhdan-Lusztig polynomials and character formula for the Lie superalgebra gl(m|n)*


### Lagrangian (`T*` and `Π T*`) Extensions of Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.LagrangianExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/LagrangianExtension.lean) · 43 public theorems · 26 definitions · 1,478 lines

Foundational theory of Chevalley–Eilenberg super `2`-cocycles, cyclic `2`-cocycles, `T*`- and `Π T*`-extensions (Lagrangian extensions) of Lie superalgebras equipped with torsion-free flat connections, quotient connections associated with Lagrangian ideals, and the structural equivalence between strongly polarized orthosymplectic (respectively periplectic) quasi-Frobenius Lie superalgebras and `T*`-extensions (respectively `Π T*`-extensions), proved under standard Lean axioms.

**Main declarations**

- `LieSuperalgebra.IsSuperTwoCocycle`, `LieSuperalgebra.IsCyclicTwoCocycle`, `LieSuperalgebra.tStarGrading`, `LieSuperalgebra.instDecompositionTStarGrading`, `LieSuperalgebra.piTStarGrading`, `LieSuperalgebra.instDecompositionPiTStarGrading`.
- `LieSuperalgebra.tStarForm`, `LieSuperalgebra.isOrthosymplecticForm_tStarForm`, `LieSuperalgebra.piTStarForm`, `LieSuperalgebra.isPeriplecticForm_piTStarForm`, `LieSuperalgebra.tStarLieSuperalgebra`, `LieSuperalgebra.piTStarLieSuperalgebra`.
- `LieSuperalgebra.isClosedSuperForm_tStarForm_iff`, `LieSuperalgebra.isClosedSuperForm_piTStarForm_iff`, `LieSuperalgebra.tStar_isStronglyPolarizedOrthosymplectic`, `LieSuperalgebra.piTStar_isStronglyPolarizedPeriplectic`.
- `LieSuperalgebra.IsGradedLieSuperIso`, `LieSuperalgebra.IsStronglyPolarizedQFIso`, `LieSuperalgebra.quotGrading`, `LieSuperalgebra.decompositionQuotGrading`, `LieSuperalgebra.quotLieSuperalgebra`, `LieSuperalgebra.quotPairing`, `LieSuperalgebra.quotConnection`, `LieSuperalgebra.isTorsionFreeFlat_quotConnection`.
- `LieSuperalgebra.tStar_converse`, `LieSuperalgebra.piTStar_converse`, `LieSuperalgebra.abelianLieSuperalgebra`, `LieSuperalgebra.trivialTStar_isStronglyPolarizedOrthosymplectic`, `LieSuperalgebra.trivialPiTStar_isStronglyPolarizedPeriplectic`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Bouarroudj & Maeda 2022](https://doi.org/10.1142/s0219498824500014), *Double and Lagrangian extensions for quasi-Frobenius Lie superalgebras*; [Bajo, Benayadi & Medina 2007](https://doi.org/10.1016/j.jalgebra.2007.06.001), *Symplectic structures on quadratic Lie algebras*


### Inner Superderivations, Graded Quotients, Equivalences, and Local Maps on Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.LocalMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/LocalMaps.lean) · 76 public theorems · 16 definitions · 796 lines

Inner and total Lie superderivations, graded ideals and quotient Lie superalgebras, bundled Lie superalgebra equivalences (`SuperEquiv`) with automorphism group and parity automorphism, and local superderivations, local superautomorphisms, and `2`-local superautomorphisms over commutative rings, with sharpness witnesses on `superHeisenbergLieSuperalgebra`. All declarations are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `LieSuperalgebra.innerSuperderivation`, `LieSuperalgebra.innerSuperderivationSubmodule`, `LieSuperalgebra.innerSuperderivation_mem_totalLieSuperderivationSubmodule`, `LieSuperalgebra.innerSuperderivationSubmodule_le_total`, `LieSuperalgebra.mem_totalLieSuperderivationSubmodule_iff`.
- `LieSuperalgebra.IsGradedIdeal`, `LieSuperalgebra.isGradedIdeal_centerSubmodule`, `LieSuperalgebra.quotientGrading`, `LieSuperalgebra.decompositionQuotientGrading`, `LieSuperalgebra.coe_proj_quotientGrading`, `LieSuperalgebra.quotientLieSuperalgebra`, `LieSuperalgebra.quotientLieSuperalgebra_bracket_mk`, `LieSuperalgebra.SuperEquiv`, `LieSuperalgebra.SuperEquiv.refl`, `LieSuperalgebra.SuperEquiv.symm`, `LieSuperalgebra.SuperEquiv.trans`, `LieSuperalgebra.SuperEquiv.instGroup`, `LieSuperalgebra.SuperEquiv.parityAut`, `LieSuperalgebra.IsLocalSuperderivation`, `LieSuperalgebra.IsLocalSuperautomorphism`, `LieSuperalgebra.IsTwoLocalSuperautomorphism`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Kadison 1990](https://doi.org/10.1016/0021-8693(90)90095-6), *Local derivations*; [Šemrl 1997](https://doi.org/10.1090/s0002-9939-97-04073-2), *Local automorphisms and derivations on B(H)*; [Xia, Wang & Xiu 2016](https://doi.org/10.1080/00927872.2016.1172617), *Linear Super-Commuting Maps and Super-Biderivations on the Super-Virasoro Algebras*


### Morphisms, Subalgebras, Modules, and Classical Matrix Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/Morphism.lean) · 97 public theorems · 46 definitions · 1,480 lines

Extends `PaperLib.Algebra.LieSuperalgebra.Basic` with bundled morphisms and isomorphisms of Lie superalgebras, graded Lie subsuperalgebras and generated subalgebras, graded modules and irreducibility, even-part Lie algebras, and the classical matrix Lie superalgebras $\mathfrak{gl}(m|n)$, $\mathfrak{sl}(m|n)$, and $\mathfrak{osp}(V, F)$ over commutative rings.

**Main declarations**

- `LieSuperalgebra.Hom` (`ℒ →ₗₛ[R] ℒ'`), `LieSuperalgebra.Equiv` (`ℒ ≃ₗₛ[R] ℒ'`): parity- and bracket-preserving `R`-linear maps and isomorphisms, graded kernels/ranges, `Equiv.ofBijective`.
- `LieSuperalgebra.Subalgebra`, `LieSuperalgebra.lieSpan`: graded Lie subsuperalgebras, lattice structure, `Subalgebra.toLieSuperalgebra`, and generated subalgebras.
- `LieSuperalgebra.Module`, `LieSuperalgebra.LieSupermodule`, `LieSuperalgebra.IsIrreducible`, `LieSuperalgebra.evenLieRing`, `LieSuperalgebra.evenLieAlgebra`: graded representations, irreducibility, and the even Lie algebra on `ℒ 0`.
- `Superalgebra.blockMatrixGrading`, `Superalgebra.IsEvenSupersymmetricBilin`, `Superalgebra.orthosymplecticBilin`, `LieSuperalgebra.glMatrixEquivEnd`, `LieSuperalgebra.conjByEvenGL`, `LieSuperalgebra.matrixSupertrace`, `LieSuperalgebra.slMatrixSubalgebra`, `LieSuperalgebra.evenLieEquivProd`, `LieSuperalgebra.ospSubalgebra`: canonical block-matrix realizations of $\mathfrak{gl}(m|n)$, $\mathfrak{sl}(m|n)$, and $\mathfrak{osp}(V, F)$, plus concrete witnesses over `ℚ`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Kac 1977](https://doi.org/10.1007/bf01609166), *A sketch of Lie superalgebra theory*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*; [Corwin, Ne'eman & Sternberg 1975](https://doi.org/10.1103/revmodphys.47.573), *Graded Lie algebras in mathematics and physics (Bose-Fermi symmetry)*


### Orthosymplectic Lie Superalgebra Action and Invariant Quadratic Form

`PaperLib.Algebra.LieSuperalgebra.Orthosymplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/Orthosymplectic.lean) · 52 public theorems · 22 definitions · 1,277 lines

Explicit construction of the orthosymplectic Lie superalgebra $\mathfrak{osp}(1|2M)$ acting by graded superderivations on the semi-free supercommutative polynomial-Grassmann algebra $S_M = R[\sigma] \otimes_R \Lambda_R(\theta_1, \dots, \theta_M, \bar{\theta}_1, \dots, \bar{\theta}_M)$: general even and odd superderivations on `SemiFreeAlgebra R Unit ι₁`, superderivation extensionality, the odd supercharges $Q_k, \bar{Q}_k$ and even symplectic $\mathfrak{sp}(2M)$ generators, graded bracket closure into a `LieSuperalgebra` instance, invariance of the quadratic form $\sigma^2 + 2 \sum_{i=1}^M \theta_i \bar{\theta}_i$ and all its powers, and a concrete non-degenerate domain witness.

**Main declarations**

- `LieSuperalgebra.semiFree_superderivation_ext`: extensionality on generators for superderivations of `SemiFreeAlgebra R ι₀ ι₁`.
- `LieSuperalgebra.semiFreeOddDeriv`, `LieSuperalgebra.isSuperderivation_semiFreeOddDeriv`, `LieSuperalgebra.semiFreeEvenOddPartDeriv`, `LieSuperalgebra.isSuperderivation_semiFreeEvenOddPartDeriv`, `LieSuperalgebra.supercommutator_semiFreeEvenOddPartDeriv_semiFreeOddDeriv`: general odd and even superderivations on `SemiFreeAlgebra R Unit ι₁`.
- `LieSuperalgebra.ospSigma`, `LieSuperalgebra.ospTheta`, `LieSuperalgebra.ospThetaBar`, `LieSuperalgebra.ospQuadInvariant`, `LieSuperalgebra.ospOddQ`, `LieSuperalgebra.ospOddQBar`, `LieSuperalgebra.ospSympA`, `LieSuperalgebra.ospSympB`, `LieSuperalgebra.ospSympC`.
- `LieSuperalgebra.ospEvenSubmodule`, `LieSuperalgebra.ospOddSubmodule`, `LieSuperalgebra.ospSubmodule`, `LieSuperalgebra.ospLieSuperalgebra`: graded Lie superalgebra $\mathfrak{osp}(1|2M)$ of superderivations on `SemiFreeAlgebra R Unit (Fin M ⊕ Fin M)`.
- `LieSuperalgebra.apply_ospQuadInvariant_pow_eq_zero`, `LieSuperalgebra.apply_ospQuadInvariant_eq_zero`, `LieSuperalgebra.exists_ospLieSuperalgebra_witness`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Sergeev 2001](https://doi.org/10.1307/mmj/1008719038), *An analog of the classical invariant theory for Lie superalgebras. I*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*


### The Orthosymplectic Lie Superalgebra `osp(1|2)`

`PaperLib.Algebra.LieSuperalgebra.OrthosymplecticExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/OrthosymplecticExt.lean) · 114 public theorems · 18 definitions · 804 lines

Rank-`1` orthosymplectic Lie superalgebra `osp(1|2)` over `[CommRing R] [Invertible (2 : R)]`: carrier `Osp12`, `ZMod 2`-grading `Osp12.grading`, basis `Osp12.basis`, superbracket `Osp12.bracket`, `LieSuperalgebra` instance, `(2|1)` supermatrix embedding `Osp12.toMatrix`, even `sl₂` isomorphism `Osp12.sl2ToEvenLieEquiv`, and `ad`-invariant nondegenerate form `Osp12.supertraceForm`.

**Main declarations**

- `LieSuperalgebra.Osp12`, `Osp12.toProdLinearEquiv`, `Osp12.grading`, `Osp12.basis`, `Osp12.eq_sum_gens`, `Osp12.bracket`, `Osp12.instLieSuperalgebra`.
- `Osp12.parity`, `Osp12.toMatrix`, `Osp12.toMatrix_mem_grading`, `Osp12.toMatrix_injective`, `Osp12.toMatrix_bracket`, `Osp12.EvenLieSubalgebra`, `Osp12.sl2ToOsp12`, `Osp12.sl2ToEven`, `Osp12.sl2ToEvenLieEquiv`, `Osp12.isSl2Triple_even`.
- `Osp12.supertraceForm`, `Osp12.supertraceForm_symm`, `Osp12.supertraceForm_bracket_left`, `Osp12.supertraceForm_nondegenerate`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Kac 1977](https://doi.org/10.1007/bf01609166), *A sketch of Lie superalgebra theory*; [Corwin, Ne'eman & Sternberg 1975](https://doi.org/10.1103/revmodphys.47.573), *Graded Lie algebras in mathematics and physics (Bose-Fermi symmetry)*


### Orthosymplectic Invariant Potentials on Semi-Free Superalgebras

`PaperLib.Algebra.LieSuperalgebra.OrthosymplecticInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/OrthosymplecticInvariants.lean) · 16 public theorems · 8 definitions · 952 lines

Exact algebraic characterization of $\mathfrak{osp}(1|2M)$-invariant polynomial potentials in the semi-free supercommutative algebra $S_M = R[\sigma] \otimes_R \Lambda_R(\theta_1, \dots, \theta_M, \bar{\theta}_1, \dots, \bar{\theta}_M)$ over any $\mathbb{Q}$-algebra $R$: construction of the canonical degree-$(2M+1)$ potential `LieSuperalgebra.ospPowerPotential`, its square identity against `ospQuadInvariant R M ^ (2 * M + 1)` via `PaperLib.Algebra.Superalgebra.polySuperPower_sq`, nonvanishing over nontrivial $\mathbb{Q}$-algebras, annihilation equivalence `LieSuperalgebra.apply_ospSubmodule_eq_zero_iff`, the coefficient recurrence for supercharge-annihilated `Sp(2M)`-invariant potentials, vanishing of all subcritical ($n < M$) $\mathfrak{osp}(1|2M)$-invariant potentials, exact $1$-dimensional uniqueness of `ospPowerPotential R M` at degree $2M+1$, and concrete non-degenerate witnesses for $M = 1$ and $M = 2$.

**Main declarations**

- `LieSuperalgebra.ospSymmetricPotential`, `LieSuperalgebra.ospSymmetricPotential_def`, `LieSuperalgebra.ospSymmetricPotential_mem_zero`: homogeneous $\mathrm{Sp}(2M)$-invariant degree-$(2n+1)$ potentials in $S_M$.
- `LieSuperalgebra.ospPowerPotential`, `LieSuperalgebra.ospPowerPotential_def`, `LieSuperalgebra.ospPowerPotential_mem_zero`, `LieSuperalgebra.ospPowerPotential_sq`, `LieSuperalgebra.ospPowerPotential_ne_zero`: canonical degree-$(2M+1)$ $\mathfrak{osp}(1|2M)$-invariant superpower potential.
- `LieSuperalgebra.ospOddQ_ospPowerPotential`, `LieSuperalgebra.ospOddQBar_ospPowerPotential`, `LieSuperalgebra.apply_ospSubmodule_eq_zero_iff`, `LieSuperalgebra.apply_ospPowerPotential_eq_zero`.
- `LieSuperalgebra.ospSymmetricPotential_coeff_recurrence`, `LieSuperalgebra.ospSymmetricPotential_subcritical_eq_zero`, `LieSuperalgebra.ospSymmetricPotential_mem_ospInvariant_iff`, `LieSuperalgebra.ospSymmetricPotential_eq_smul_ospPowerPotential`.
- `LieSuperalgebra.exists_osp_one_two_witness`, `LieSuperalgebra.exists_osp_one_four_witness`: concrete non-degenerate witnesses under standard Lean axioms.

**Sources**: [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Sergeev 2001](https://doi.org/10.1307/mmj/1008719038), *An analog of the classical invariant theory for Lie superalgebras. I*; [Sergeev 2001](https://doi.org/10.1307/mmj/1008719039), *An analog of the classical invariant theory for Lie superalgebras. II*


### Relative Super-PBW Factorization and Character-Induced Modules

`PaperLib.Algebra.LieSuperalgebra.RelativeEnvelopingPBW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/RelativeEnvelopingPBW.lean) · 6 public theorems · 10 definitions · 647 lines

Establishes relative Poincaré--Birkhoff--Witt factorization `U(L) ≃ U(N) ⊗ U(B)` for complementary graded Lie subalgebras `L = N ⊕ B` over any characteristic-zero field `K`, proves freeness of character-induced quotients `U(L) / U(L) · ker(χ)` over `U(N)`, and exhibits the odd Heisenberg witness `H(0|1)`.

**Main declarations**

- `LieSuperalgebra.envelopingSubalgebraMulMap`, `LieSuperalgebra.relativePBWMulEquiv`, `LieSuperalgebra.envelopingSubalgebra_mul_eq_top`: relative PBW factorization `U(N) ⊗[K] U(B) ≃ₗ[K] U(L)`.
- `LieSuperalgebra.inducedCharacterLinearEquiv`, `LieSuperalgebra.inducedCharacterLeftIdeal_ne_top`: freeness over `U(N)` and properness of character-induced left ideals.
- `LieSuperalgebra.oddHeisenberg`, `LieSuperalgebra.oddHeisenberg_theta_sq`: nontrivial `H(0|1)` witness with `ι(θ) ≠ 0` and `ι(θ)^2 = (1/2) • ι(c)`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*


### Central-Ideal Exact Sequence and Epicenter Criterion for the Schur Multiplier

`PaperLib.Algebra.LieSuperalgebra.SchurMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/SchurMultiplier.lean) · 5 public theorems · 13 definitions · 1,156 lines

The five-term exact sequence for a central graded ideal `H ≤ Z(L)` of a Lie superalgebra `(L, ℒ)` over an arbitrary commutative ring `R`, ``` (L ⧸ [L, L]) ⊗[R] H —→ M(L) —→ M(L ⧸ H) —→ H ⊓ [L, L] —→ 0, ``` together with the epicenter criterion characterizing `H ≤ Z^*(L)` by the vanishing of `centralExtensionMap`.

**Main declarations**

- `LieSuperalgebra.centralExtensionMap`, `LieSuperalgebra.centralExtensionMap_tmul`: the map `(L ⧸ [L, L]) ⊗[R] H →ₗ[R] M(L)`.
- `LieSuperalgebra.quotientMultiplierMap`: the induced map `M(L) →ₗ[R] M(L ⧸ H)`.
- `LieSuperalgebra.transgressionMap`, `LieSuperalgebra.transgressionMap_surjective`: the transgression map `M(L ⧸ H) →ₗ[R] H ⊓ [L, L]` and its surjectivity.
- `LieSuperalgebra.range_quotientMultiplierMap_eq_ker_transgressionMap`, `LieSuperalgebra.range_centralExtensionMap_eq_ker_quotientMultiplierMap`: exactness at `M(L ⧸ H)` and `M(L)`.
- `LieSuperalgebra.le_epicenter_iff_range_centralExtensionMap_eq_bot`: `H ≤ epicenter ℒ` if and only if `LinearMap.range (centralExtensionMap P hH hHZ) = ⊥`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Padhan & Nayak 2020](https://doi.org/10.1080/03081087.2020.1764902), *On capability and the Schur multiplier of some nilpotent Lie superalgebras*; [Batten, Moneyhun & Stitzinger 1996](https://doi.org/10.1080/00927879608825817), *On characterizing nilpotent lie algebras by their multipliers*; [Hopf 1941](https://doi.org/10.1007/bf02565622), *Fundamentalgruppe und zweite Bettische Gruppe*


### Orbit Finiteness for the Sergeev-Veselov Weyl Groupoid Action

`PaperLib.Algebra.LieSuperalgebra.SergeevVeselovFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/SergeevVeselovFiniteness.lean) · 21 public theorems · 8 definitions · 1,197 lines

This module proves the Sergeev-Veselov orbit finiteness theorem for the deformed Weyl groupoid action on $\mathbb{k}^{n|m}$ under standard Lean axioms together with its canonical parameter predicate, scaled and isotropic-subgroupoid corollaries, infinite-orbit uniqueness conjecture, and unconditional boundary, infinite-orbit, and positive-characteristic sharpness results:

1. **Negative-special parameter predicate and base vector**: `IsNegativeSpecial 𝕜 n m κ` ($\kappa = -p/q$ with $1 \le p \le m$, $1 \le q \le n$, $\gcd(p, q) = 1$), its characteristic-zero rational characterization `isNegativeSpecial_neg_div_iff`, and the canonical base supervector `baseLambda0SuperVec` with $\Lambda_0 = (m(n-1), \dots, 0 \mid 0, \dots, n(m-1))$.
2. **Sergeev-Veselov finiteness theorem and corollaries**: `svWeylAction_all_orbits_finite_iff` (valid over any characteristic-zero field for $\kappa \neq 0$) and `sergeevVeselov_all_orbits_finite_iff` stating Theorem 1.1 of Sergeev and Veselov (2017) over any algebraically closed field of characteristic zero, plus the deductions `svTIsoAction_all_orbits_finite_iff`, `svScaledWeylAction_all_orbits_finite_iff`, `svScaledAction_all_orbits_finite_iff`, and `svScaledAction_nat_all_orbits_finite_iff`.
3. **Open conjecture on infinite orbits**: the canonical predicate `InfiniteOrbitConjecture 𝕜 n m` asserting that for coprime $n, m > 0$ over an algebraically closed field of characteristic zero, every infinite $\mathfrak{W}$-orbit for `svScaledWeylAction 𝕜 n m m n` meets a constant translate of `baseLambda0SuperVec 𝕜 n m`.
4. **Unconditional theorems under standard Lean axioms**: finite orbits for $n = 0$ (`svWeylAction_all_orbits_finite_of_zero_left`), $m = 0$ (`svWeylAction_all_orbits_finite_of_zero_right`), and $(n, m) = (1, 1)$ with $\kappa \neq -1$ (`svWeylAction_one_one_all_orbits_finite`); an explicit infinite-orbit witness at $(1, 1, -1)$ in characteristic zero (`not_svWeylAction_all_orbits_finite_one_one_neg_one`); and a characteristic-2 sharpness counterexample over `AlgebraicClosure (ZMod 2)` showing the necessity of `[CharZero 𝕜]` (`svWeylAction_all_orbits_finite_char_two`).

**Main declarations**

- `LieSuperalgebra.IsNegativeSpecial`, `LieSuperalgebra.isNegativeSpecial_def`, `LieSuperalgebra.isNegativeSpecial_neg_div_iff`, `LieSuperalgebra.baseLambda0SuperVec`, `LieSuperalgebra.baseLambda0SuperVec_fst`, `LieSuperalgebra.baseLambda0SuperVec_snd`.
- `LieSuperalgebra.svWeylAction_all_orbits_finite_iff`, `LieSuperalgebra.sergeevVeselov_all_orbits_finite_iff`, `LieSuperalgebra.svTIsoAction_all_orbits_finite_iff`, `LieSuperalgebra.svScaledWeylAction_all_orbits_finite_iff`, `LieSuperalgebra.svScaledAction_all_orbits_finite_iff`, `LieSuperalgebra.svScaledAction_nat_all_orbits_finite_iff`.
- `LieSuperalgebra.InfiniteOrbitConjecture`, `LieSuperalgebra.infiniteOrbitConjecture_def`.
- `LieSuperalgebra.svWeylAction_all_orbits_finite_of_zero_left`, `LieSuperalgebra.svWeylAction_all_orbits_finite_of_zero_right`, `LieSuperalgebra.svWeylAction_one_one_all_orbits_finite`, `LieSuperalgebra.not_svWeylAction_all_orbits_finite_one_one_neg_one`, `LieSuperalgebra.svWeylAction_all_orbits_finite_char_two`.

**Sources**: [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Sergeev & Veselov 2016](https://doi.org/10.1093/imrn/rnw182), *Orbits and Invariants of Super Weyl Groupoid*; [Sergeev & Veselov 2011](https://doi.org/10.4007/annals.2011.173.2.2), *Grothendieck rings of basic classical Lie superalgebras*


### The N = 1 Super Virasoro and Centerless Super Virasoro Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.SuperVirasoro` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/SuperVirasoro.lean) · 149 public theorems · 25 definitions · 1,260 lines

Constructs the `N = 1` super Virasoro Lie superalgebras `PaperLib.LieSuperalgebra.SuperVirasoro K s` (`s ∈ {ramond, neveuSchwarz}`) over any commutative `ℚ`-algebra `K` and their centerless quotients `PaperLib.LieSuperalgebra.CenterlessSuperVirasoro K s`, together with their `ZMod 2`-gradings, canonical bases, fermionic 2-cocycles, `LieSuperalgebra` structures, centers, perfectness, and the zero-mode `osp(1|2)` subsuperalgebra in the Neveu--Schwarz sector.

**Main definitions**

- `PaperLib.LieSuperalgebra.SuperVirasoro.Sector`, `PaperLib.LieSuperalgebra.SuperVirasoro`: sector tag (`ramond`, `neveuSchwarz`), carrier `Virasoro K × (ℤ →₀ K)`, generators `L`, `C`, `G`, canonical basis `basis`, and `ZMod 2`-grading `grading`.
- `PaperLib.LieSuperalgebra.SuperVirasoro.oddCentralCoeff`, `PaperLib.LieSuperalgebra.SuperVirasoro.instLieSuperalgebra`: fermionic central-extension 2-cocycle and `LieSuperalgebra` structure on `SuperVirasoro K s`.
- `PaperLib.LieSuperalgebra.SuperVirasoro.ospOneTwoSubmodule`, `PaperLib.LieSuperalgebra.SuperVirasoro.instLieSuperalgebraOspOneTwo`: the `(3|2)` zero-mode `osp(1|2)` graded Lie subsuperalgebra in the Neveu--Schwarz sector.
- `PaperLib.LieSuperalgebra.CenterlessSuperVirasoro`, `PaperLib.LieSuperalgebra.CenterlessSuperVirasoro.instLieSuperalgebra`, `PaperLib.LieSuperalgebra.SuperVirasoro.toCenterless`: centerless `N = 1` super Virasoro Lie superalgebra and canonical central quotient homomorphism.

**Main results**

- `PaperLib.LieSuperalgebra.SuperVirasoro.oddCentralCoeff_jacobi`: cross-Jacobi cocycle identity.
- `PaperLib.LieSuperalgebra.SuperVirasoro.centerSubmodule_eq_span_C`, `PaperLib.LieSuperalgebra.SuperVirasoro.centerSubmodule_eq_bot_iff`, `PaperLib.LieSuperalgebra.SuperVirasoro.derivedSubmodule_eq_top`: center characterization (`K · C`) and perfectness of `SuperVirasoro K s`.
- `PaperLib.LieSuperalgebra.SuperVirasoro.ospOneTwo_sl2_relations`, `PaperLib.LieSuperalgebra.SuperVirasoro.ospOneTwo_even_odd_relations`, `PaperLib.LieSuperalgebra.SuperVirasoro.bracket_mem_ospOneTwoSubmodule`: `osp(1|2)` bracket relations and closure in `SuperVirasoro K .neveuSchwarz`.
- `PaperLib.LieSuperalgebra.SuperVirasoro.ker_toCenterless`, `PaperLib.LieSuperalgebra.CenterlessSuperVirasoro.mem_centerSubmodule_eq_bot`, `PaperLib.LieSuperalgebra.CenterlessSuperVirasoro.derivedSubmodule_eq_top`: central quotient theorem, trivial center, and perfectness of `CenterlessSuperVirasoro K s`.

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Xu 1998](https://doi.org/10.1007/978-94-015-9097-6), *Introduction to Vertex Operator Superalgebras and Their Modules*; [Ramond 1971](https://doi.org/10.1103/physrevd.3.2415), *Dual Theory for Free Fermions*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Goddard, Kent & Olive 1986](https://doi.org/10.1007/bf01464283), *Unitary representations of the Virasoro and super-Virasoro algebras*; [Friedan, Martinec & Shenker 1986](https://doi.org/10.1016/0550-3213(86)90356-1), *Conformal invariance, supersymmetry and string theory*; [Xia, Wang & Xiu 2016](https://doi.org/10.1080/00927872.2016.1172617), *Linear Super-Commuting Maps and Super-Biderivations on the Super-Virasoro Algebras*


### Automorphisms of the N = 1 Super Virasoro Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.SuperVirasoroAutomorphisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/SuperVirasoroAutomorphisms.lean) · 19 public theorems · 8 definitions · 1,450 lines

Constructs explicit graded automorphisms of `LieSuperalgebra.SuperVirasoro K s` (`ramondAut` and `neveuSchwarzAut`), classifies all `SuperEquiv` automorphisms over characteristic-zero fields (together with the square-root parametrization over algebraically closed fields), establishes ungraded bracket-equivalence rigidity (`superEquivOfBracketEquiv`), and proves nontriviality of the parity automorphism.

**Public declarations** (extracted from source; the module docstring lists none)

`ramondAut`, `ramondAut_apply_L`, `ramondAut_apply_G`, `ramondAut_apply_C`, `ramondAut_symm`, `ramondAut_one_one_neg_one_eq_parityAut`, `neveuSchwarzAut`, `neveuSchwarzAut_apply_L`, `neveuSchwarzAut_apply_G`, `neveuSchwarzAut_apply_C`, `neveuSchwarzAut_symm`, `neveuSchwarzAut_one_one_neg_one_eq_parityAut`, `eq_ramondAut_of_superEquiv`, `eq_neveuSchwarzAut_of_superEquiv`, `eq_neveuSchwarzAut_sqrt_of_isAlgClosed`, `bracket_self_eq_zero_iff_mem_grading_zero`, `map_mem_of_bracketEquiv`, `superEquivOfBracketEquiv`, `superEquivOfBracketEquiv_apply`, `parityAut_apply_L_one`, `parityAut_apply_G_zero`, `parityAut_ne_one`

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Xia, Wang & Xiu 2016](https://doi.org/10.1080/00927872.2016.1172617), *Linear Super-Commuting Maps and Super-Biderivations on the Super-Virasoro Algebras*; [Farnsteiner 1988](https://doi.org/10.1016/0021-8693(88)90046-4), *Derivations and central extensions of finitely generated graded Lie algebras*


### Derivations of the N = 1 Super Virasoro and Centerless Super Virasoro Lie Superalgebras

`PaperLib.Algebra.LieSuperalgebra.SuperVirasoroDerivations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/SuperVirasoroDerivations.lean) · 14 public theorems · 2 definitions · 890 lines

Proves that every homogeneous (and hence every total) Lie superderivation of the `N = 1` super Virasoro Lie superalgebra `SuperVirasoro K s` and its centerless quotient `CenterlessSuperVirasoro K s` (`s ∈ {ramond, neveuSchwarz}`) over any commutative `ℚ`-algebra `K` is inner, establishes the canonical Lie superalgebra equivalence between the central quotient of `SuperVirasoro K s` and `CenterlessSuperVirasoro K s`, and deduces that every Lie superderivation of the central quotient is inner. All declarations are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `SuperEquiv.conj_innerSuperderivation`, `totalLieSuperderivationSubmodule_eq_inner_of_superEquiv`, `SuperVirasoro.quotientCenterEquiv`, `SuperVirasoro.quotientCenterEquiv_mk`.
- `CenterlessSuperVirasoro.exists_innerSuperderivation_eq_even`, `CenterlessSuperVirasoro.exists_innerSuperderivation_eq_odd`, `CenterlessSuperVirasoro.totalLieSuperderivationSubmodule_eq_inner`, `CenterlessSuperVirasoro.exists_innerSuperderivation_eq_of_mem_total`.
- `SuperVirasoro.exists_innerSuperderivation_eq_even`, `SuperVirasoro.exists_innerSuperderivation_eq_odd`, `SuperVirasoro.totalLieSuperderivationSubmodule_eq_inner`, `SuperVirasoro.exists_innerSuperderivation_eq_of_mem_total`, `SuperVirasoro.quotient_totalLieSuperderivationSubmodule_eq_inner`.
- `SuperVirasoro.innerSuperderivation_L_one_ramond_ne_zero`, `SuperVirasoro.not_isLieSuperderivation_id`.

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Farnsteiner 1988](https://doi.org/10.1016/0021-8693(88)90046-4), *Derivations and central extensions of finitely generated graded Lie algebras*; [Xia, Wang & Xiu 2016](https://doi.org/10.1080/00927872.2016.1172617), *Linear Super-Commuting Maps and Super-Biderivations on the Super-Virasoro Algebras*


### Super Weyl Groups, Even and Odd Reflections, and Associated Coxeter Matrices

`PaperLib.Algebra.LieSuperalgebra.SuperWeylGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/SuperWeylGroup.lean) · 20 public theorems · 8 definitions · 462 lines

Flags: 3 formalization caveats

Foundational theory of even and isotropic odd reflections on fundamental root systems of basic classical Lie superalgebras, the super Weyl group generated by reflections in an extended fundamental system, its associated Coxeter matrix and Coxeter graph, and the canonical quotient homomorphism from the corresponding Coxeter group.

**Main declarations**

- `LieSuperalgebra.evenRootReflection`, `LieSuperalgebra.evenRootReflection_involutive`, `LieSuperalgebra.evenRootReflection_bilin`, `LieSuperalgebra.evenRootReflection_comm`, `LieSuperalgebra.evenRootReflectionFinset`.
- `LieSuperalgebra.oddRootReflectionElem`, `LieSuperalgebra.oddRootReflectionFinset`, `LieSuperalgebra.oddRootReflectionFinset_involutive`, `LieSuperalgebra.evenRootReflectionFinset_comm_odd`.
- `LieSuperalgebra.superWeylGroup`, `LieSuperalgebra.coxeterMatrixOfInvolutions`, `LieSuperalgebra.isLiftable_of_involutions`, `LieSuperalgebra.coxeterGroupQuotient`, `LieSuperalgebra.coxeterGroupQuotient_surjective`.
- `LieSuperalgebra.orderOf_perm_dvd_of_iterate_eq`, `LieSuperalgebra.orderOf_perm_eq_of_witnesses`.

**Sources**: [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; Bourbaki 2002, *Lie Groups and Lie Algebras. Chapters 4–6*; [Sergeev & Veselov 2011](https://doi.org/10.4007/annals.2011.173.2.2), *Grothendieck rings of basic classical Lie superalgebras*; [Serganova 1996](https://doi.org/10.1007/bf02433452), *Kazhdan-Lusztig polynomials and character formula for the Lie superalgebra gl(m|n)*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*


### Parity-Graded Block Supermatrices, Koszul Tensor Actions, and Superconnections

`PaperLib.Algebra.LieSuperalgebra.Superconnection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/Superconnection.lean) · 75 public theorems · 22 definitions · 1,487 lines

This module develops three foundational algebraic structures in supergeometry over a commutative ring `R`:

1. **Parity-graded block supermatrices (`matrixParitySubmodule`)**: for `p : ι → ZMod 2` and internally `ZMod 2`-graded `R`-algebra `(A, 𝒜)`, `matrixParitySubmodule p 𝒜 γ` consists of matrices `M` with `M i j ∈ 𝒜 (p i + p j + γ)`, yielding `DirectSum.Decomposition`, `GradedAlgebra`, and `LieSuperalgebra` (`gl(p; 𝒜)`). The parity-graded supertrace `matrixParitySupertrace p γ M = ∑ i, koszulSign (p i) (γ + 1) • M i i` vanishes on homogeneous supercommutators when `𝒜` is supercommutative, and its kernel `slParitySubmodule p 𝒜` forms a graded Lie subsuperalgebra `sl(p; 𝒜)`.
2. **Koszul tensor multiplication (`koszulEndAction`)**: on `(ℱ ⊗[R] Module.End R V) ⊗ (ℱ ⊗[R] V)` with total-parity grading `tensorGrading ℱ_gr 𝒱`, `koszulEndAction ℱ_gr 𝒱 (f ⊗ₜ M) (g ⊗ₜ v) = koszulSign d_M d_g • ((f * g) ⊗ₜ (M v))` satisfies Koszul composition, supercommutator, and derivation-supercommutator laws.
3. **Reduced superconnections and superconnections (`ReducedSuperconnection`, `Superconnection`)**: covariant derivatives along a `ZMod 2`-graded family `𝒟 : ZMod 2 → Submodule R (ℱ →ₗ[R] ℱ)` (not necessarily closed under supercommutators), curvature `R(D₁, D₂) = [conn_{D₁}, conn_{D₂}]_s - conn_{[D₁, D₂]_s}` whenever `[D₁, D₂]_s ∈ 𝒟 (d₁ + d₂)`, `ℱ`-tensoriality, graded skew-symmetry, construction from connection 1-forms, and witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`matrixParitySubmodule`, `matrixParitySubmodule_def`, `mem_matrixParitySubmodule_iff`, `matrixParityPart`, `matrixParityPart_def`, `matrixParityPart_apply`, `matrixParityPart_mem`, `matrixParityPart_zero_add_one`, `matrixParityPart_of_mem`, `matrixParityPart_eq_zero_of_ne`, `proj_matrixParitySubmodule_apply`, `bracket_matrixParitySubmodule_apply_of_mem`, `mem_matrixParitySubmodule_sumElim_zero_iff`, `mem_matrixParitySubmodule_sumElim_one_iff`, `matrixParitySupertrace`, `matrixParitySupertrace_def`, `matrixParitySupertrace_zero`, `matrixParitySupertrace_one`, `matrixParitySupertrace_add`, `matrixParitySupertrace_neg`, `matrixParitySupertrace_sub`, `matrixParitySupertrace_units_smul`, `matrixParitySupertrace_sumElim_zero`, `matrixParitySupertrace_smul`, `matrixParitySupertrace_mem`, `matrixParitySupertrace_supercommutator_eq_zero`, `totalMatrixParitySupertrace`, `totalMatrixParitySupertrace_def`, `totalMatrixParitySupertrace_apply_of_mem`, `slParitySubmodule`, `slParitySubmodule_def`, `mem_slParitySubmodule_iff`, `mem_slParitySubmodule_iff_parts`, `mem_slParitySubmodule_of_mem`, `isGradedSubmodule_slParitySubmodule`, `bracket_mem_slParitySubmodule`, `tensorProj`, `tensorGrading`, `tensorProj_def`, `tensorGrading_def` …

**Sources**: [Berline, Getzler & Vergne 1992](https://doi.org/10.1007/978-3-642-58088-8), *Heat Kernels and Dirac Operators*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Quillen 1985](https://doi.org/10.1016/0040-9383(85)90028-x), *Superconnections and the Chern character*


### Universal Enveloping Superalgebras, Invariant Superforms, and Kac's Quadratic Casimir

`PaperLib.Algebra.LieSuperalgebra.UniversalEnveloping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/UniversalEnveloping.lean) · 59 public theorems · 28 definitions · 1,447 lines

This module constructs the universal enveloping superalgebra of a Lie superalgebra over an arbitrary commutative ring, equips it with a computable characteristic-free `ZMod 2`-graded algebra structure, develops invariant supersymmetric bilinear forms and representation supertrace pairings, and proves Kac's centrality theorem for the quadratic Casimir element together with concrete non-vacuity and order-sensitivity witnesses on `End_ℚ(ℚ × ℚ)`.

**Main declarations**

- `LieSuperalgebra.IsLieSuperHom`, `LieSuperalgebra.isLieSuperHom_id`, `LieSuperalgebra.isLieSuperHom_bracket`, `LieSuperalgebra.IsLieSuperHom.comp_algHom`: parity-preserving linear morphisms from a Lie superalgebra into an associative superalgebra intertwining the superbracket with the Koszul supercommutator.
- `LieSuperalgebra.EnvelopingRel`, `LieSuperalgebra.UniversalEnveloping`, `LieSuperalgebra.mkAlgHom`, `LieSuperalgebra.ι`, `LieSuperalgebra.supercommutator_ι`, `LieSuperalgebra.lift`, `LieSuperalgebra.algHom_ext`, `LieSuperalgebra.mem_center_iff_forall_comm_ι`: the universal enveloping superalgebra, its universal property, and generator-level centrality.
- `LieSuperalgebra.envelopingGrading`, `LieSuperalgebra.instDecompositionEnvelopingGrading`, `LieSuperalgebra.instGradedAlgebraEnvelopingGrading`, `LieSuperalgebra.ι_mem_envelopingGrading`, `LieSuperalgebra.isLieSuperHom_ι`, `LieSuperalgebra.lift_mem_grading`: computable `ZMod 2` `GradedAlgebra` structure over any commutative ring `R` (without requiring `Invertible (2 : R)`), built via the `ZMod 2` double algebra.
- `LieSuperalgebra.IsInvariantSuperBilin`, `LieSuperalgebra.supertraceBilin`, `LieSuperalgebra.isInvariantSuperBilin_supertraceBilin`: even supersymmetric `ad`-invariant bilinear forms and supertrace forms of representations on finitely generated free modules.
- `LieSuperalgebra.quadraticCasimir`, `LieSuperalgebra.quadraticCasimir_mem_envelopingGrading_zero`, `LieSuperalgebra.comm_quadraticCasimir`, `LieSuperalgebra.quadraticCasimir_mem_center`, `LieSuperalgebra.dualBasis_mem_grading`: the quadratic Casimir element and Kac's centrality theorem.
- `LieSuperalgebra.gl11Grading`, `LieSuperalgebra.gl11Basis`, `LieSuperalgebra.gl11DualBasis`, `LieSuperalgebra.gl11Casimir`, `LieSuperalgebra.gl11Casimir_ne_zero`, `LieSuperalgebra.gl11Casimir_mem_center`, `LieSuperalgebra.gl11ReversedCasimir_not_mem_center`: concrete non-vacuity and factor-order sharpness witnesses over `ℚ` on `End_ℚ(ℚ × ℚ)`.

**Sources**: [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Rozansky & Saleur 1992](https://doi.org/10.1016/0550-3213(92)90118-u), *Quantum field theory for the multi-variable Alexander-Conway polynomial*


### Cartan Space $\mathbb{k}^{n|m}$, Weyl Groupoid of $\mathfrak{gl}(n|m)$, and Sergeev-Veselov

`PaperLib.Algebra.LieSuperalgebra.WeylGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieSuperalgebra/WeylGroupoid.lean) · 76 public theorems · 33 definitions · 1,383 lines

This module formalizes the Cartan space $\mathbb{k}^{n|m}$ equipped with its standard super-bilinear form, the isotropic root groupoid $\mathfrak{T}_{\mathrm{iso}}$, the full Weyl groupoid $\mathfrak{W} = W \amalg (W \ltimes \mathfrak{T}_{\mathrm{iso}})$ of $\mathfrak{gl}(n|m)$ for $W = S_n \times S_m$, and the deformed Sergeev-Veselov groupoid actions at arbitrary parameter $\kappa \in \mathbb{k}$ (and scaled rational parameters $(p, q)$) over any ring or field `𝕜 : Type u`:

1. **Cartan space $\mathbb{k}^{n|m}$ and super-bilinear form**: `SuperVec 𝕜 n m := (Fin n → 𝕜) × (Fin m → 𝕜)`, basis elements `epsVec`, `deltaVec`, isotropic roots `rootVec`, constant supervectors `constSuperVec`, and the super-bilinear form `superForm` with basis orthogonality (`superForm_eps_eps`, `superForm_delta_delta`, `superForm_eps_delta`) and root evaluation `superForm_root_eq`.
2. **Isotropic Weyl groupoid $\mathfrak{T}_{\mathrm{iso}}$ and Weyl groupoid $\mathfrak{W}$**: `IsoRoot n m` indexing $\Delta_{\mathrm{iso}} = \Delta_1^+ \sqcup (-\Delta_1^+)$, its groupoid `instGroupoidIsoRoot` with non-identity morphisms `rhoMor`, the even Weyl group `WeylGroup n m := Equiv.Perm (Fin n) × Equiv.Perm (Fin m)` acting via `weylActVec`, `weylActRoot`, `weylActHom` preserving `superForm` (`superForm_weylActVec`), and the full Weyl groupoid `WeylGroupoidObj n m` with `instGroupoidWeylGroupoid`.
3. **Sergeev-Veselov groupoid actions and scaling equivariance**: the standard-parameter actions `svTIsoAction 𝕜 n m κ` and `svWeylAction 𝕜 n m κ`, the scaled actions `svScaledAction 𝕜 n m p q` and `svScaledWeylAction 𝕜 n m p q`, orbit decomposition `orbitSet_svWeylAction` (`svWeylAction_orbit_finite_iff`, `svScaledWeylAction_orbit_finite_iff`), and scaling equivariant bijections `isEquivariantBijection_svTIso_svScaled` and `isEquivariantBijection_svTIsoWeyl_svScaledWeyl` at $\kappa = -p/q$.

**Main declarations**

- `LieSuperalgebra.SuperVec`, `LieSuperalgebra.epsVec`, `LieSuperalgebra.deltaVec`, `LieSuperalgebra.rootVec`, `LieSuperalgebra.constSuperVec`, `LieSuperalgebra.superForm`, `LieSuperalgebra.superForm_root_eq`.
- `LieSuperalgebra.IsoRoot`, `LieSuperalgebra.IsoRootHom`, `LieSuperalgebra.instGroupoidIsoRoot`, `LieSuperalgebra.rhoMor`.
- `LieSuperalgebra.WeylGroup`, `LieSuperalgebra.weylActVec`, `LieSuperalgebra.weylActRoot`, `LieSuperalgebra.weylActHom`, `LieSuperalgebra.superForm_weylActVec`, `LieSuperalgebra.WeylGroupoidObj`, `LieSuperalgebra.WeylGroupoidHom`, `LieSuperalgebra.instGroupoidWeylGroupoid`.
- `LieSuperalgebra.svTIsoRootVec`, `LieSuperalgebra.svTIsoHyperplane`, `LieSuperalgebra.svTIsoStep`, `LieSuperalgebra.svTIsoAction`, `LieSuperalgebra.svWeylAction`, `LieSuperalgebra.orbitSet_svWeylAction`, `LieSuperalgebra.svWeylAction_orbit_finite_iff`.
- `LieSuperalgebra.svScaledRootVec`, `LieSuperalgebra.svScaledHyperplane`, `LieSuperalgebra.svScaledStep`, `LieSuperalgebra.svScaledAction`, `LieSuperalgebra.svScaledWeylAction`, `LieSuperalgebra.orbitSet_svScaledWeylAction`, `LieSuperalgebra.svScaledWeylAction_orbit_finite_iff`, `LieSuperalgebra.superVecScaleEquiv`, `LieSuperalgebra.isEquivariantBijection_svTIso_svScaled`, `LieSuperalgebra.isEquivariantBijection_svTIsoWeyl_svScaledWeyl`.

**Sources**: [Cheng & Wang 2012](https://doi.org/10.1090/gsm/144), *Dualities and Representations of Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Sergeev & Veselov 2011](https://doi.org/10.4007/annals.2011.173.2.2), *Grothendieck rings of basic classical Lie superalgebras*; [Sergeev & Veselov 2016](https://doi.org/10.1093/imrn/rnw182), *Orbits and Invariants of Super Weyl Groupoid*


