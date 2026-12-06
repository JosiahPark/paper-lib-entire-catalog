# Spin

Area `PaperLib.RepresentationTheory.Spin` of DeepMind's PaperLib: 8 modules, 347 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChevalleyForm` | 85 | Chevalley Spinor Bilinear Forms, Periodicity, and Contragredient Duality |
| `ChiralCharacter` | 43 | Type-D Chiral Characters, Weyl Product Formulas, and Vector-Weight Disjointness |
| `ChiralPurity` | 15 | Rank-Four Chiral Impurity vs. Low-Rank Automatic Chiral Purity |
| `PinRepresentation` | 55 | Pin Group Representations: Parity Characters, Chiral Doublets, and Volume Twists |
| `PureSpinor` | 45 | Cartan–Chevalley Pure Spinors and Maximal Totally Isotropic Annihilators |
| `SecantFieldAction` | 36 | Reversed Spin Representations, Stabilizers, and Quadratic Field Actions |
| `SecantPlane` | 24 | Rational Bivector-Exponential Secant Planes in Even Half-Spin Spaces |
| `SpinDet` | 44 | Orthogonal Torus Determinants, Positivity, and the Chiral Spin Determinant Formula |

### Chevalley Spinor Bilinear Forms, Periodicity, and Contragredient Duality

`PaperLib.RepresentationTheory.Spin.ChevalleyForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Spin/ChevalleyForm.lean) · 85 public theorems · 12 definitions · 1,043 lines

For a commutative ring `K`, polarized quadratic `K`-module `(V, Q)` (`P : SpinPolarizationData Q`), and finite linearly ordered basis `b : Module.Basis ι K P.W`, `ExteriorAlgebra K P.W` carries Chevalley's forms `chevalleyRevForm` and `chevalleyStarForm`, satisfying contraction Leibniz rules, top-degree signs, Clifford transposition, unimodular `IsPerfPair` nondegeneracy over `CommRing K`, modulo-`4` periodicity, `Pin`/`Spin` invariance, and general-rank full and chiral duality.

**Main declarations**

- `ExteriorAlgebra.contractLeft_star_mul`, `ExteriorAlgebra.contractLeft_reverse_mul`, `Module.Basis.topIntegral_contractLeft`, `Module.Basis.topIntegral_reverse`, `Module.Basis.topIntegral_star`
- `TauCeti.SpinPolarizationData.chevalleyRevForm`, `TauCeti.SpinPolarizationData.chevalleyStarForm`, `TauCeti.SpinPolarizationData.isPerfPair_chevalleyRevForm`, `TauCeti.SpinPolarizationData.isPerfPair_chevalleyStarForm`, `TauCeti.SpinPolarizationData.nonempty_spinRep_equiv_dual`
- `TauCeti.SpinPolarizationData.spinPlusSubrepEquivDualOfEven`, `TauCeti.SpinPolarizationData.spinMinusSubrepEquivDualOfEven`, `TauCeti.SpinPolarizationData.spinMinusSubrepEquivDualOfOdd`, `TauCeti.SpinPolarizationData.spinPlusSubrepEquivDualOfOdd`, `TauCeti.SpinPolarizationData.isEmpty_spinPlusSubrep_equiv_dual_of_odd`, `TauCeti.SpinPolarizationData.isEmpty_spinMinusSubrep_equiv_dual_of_odd`

**Sources**: [Chevalley 1954](https://doi.org/10.7312/chev93056), *The Algebraic Theory of Spinors*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*; [Chevalley 1996](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*


### Type-D Chiral Characters, Weyl Product Formulas, and Vector-Weight Disjointness

`PaperLib.RepresentationTheory.Spin.ChiralCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Spin/ChiralCharacter.lean) · 43 public theorems · 7 definitions · 865 lines

This module formalizes the Type-D vector weight lattice, elementary formal character factors for split even and odd orthogonal diagonal Cartan subalgebras, parity-homogeneous exterior bases and Cartan weight-space decompositions of the chiral half-spin representations, exact chiral formal characters and Weyl product factorizations in the dual Cartan group ring, and characteristic-zero disjointness of full and chiral spin representations from modules with vector weights.

**Main declarations**

- `TauCeti.typeDVectorWeightLattice`, `TauCeti.mem_typeDVectorWeightLattice_iff`, `TauCeti.lie_typeDDiagonalCartan_single`, `TauCeti.exists_mem_typeDVectorWeightLattice_standard`
- `TauCeti.typeDSpinCharFactorPlus`, `TauCeti.typeDSpinCharFactorMinus`, `TauCeti.typeBSpinCharFactorPlus`
- `TauCeti.SpinPolarizationData.evenExteriorBasis`, `TauCeti.SpinPolarizationData.oddExteriorBasis`
- `TauCeti.SpinPolarizationData.weightSpace_typeDSpinLieRep_eq_spinWeightSpace`, `TauCeti.SpinPolarizationData.genWeightSpace_typeDSpinLieRep_eq_spinWeightSpace`, `TauCeti.SpinPolarizationData.genWeightSpace_typeDSpinPlusLieRep_spinWeight`, `TauCeti.SpinPolarizationData.genWeightSpace_typeDSpinMinusLieRep_spinWeight`
- `TauCeti.SpinPolarizationData.formalCharacter_typeDSpinPlusLieRep`, `TauCeti.SpinPolarizationData.formalCharacter_typeDSpinMinusLieRep`, `TauCeti.SpinPolarizationData.formalCharacter_typeDSpinLieRep_eq_prod`, `TauCeti.SpinPolarizationData.formalCharacter_typeDSpinPlus_sub_spinMinus_eq_prod`, `TauCeti.SpinPolarizationData.formalCharacter_typeDSpinPlus_sub_spinMinus_eq_sign_smul_prod`, `TauCeti.SpinPolarizationData.formalCharacter_typeBSpinLieRep_eq_prod`
- `TauCeti.typeDWeightEquiv_spinWeight_notMem_typeDVectorWeightLattice`, `TauCeti.SpinPolarizationData.typeDSpinLieRep_lieModuleHom_eq_zero`, `TauCeti.SpinPolarizationData.typeDSpinPlusLieRep_lieModuleHom_eq_zero`, `TauCeti.SpinPolarizationData.typeDSpinMinusLieRep_lieModuleHom_eq_zero`, `TauCeti.SpinPolarizationData.isEmpty_lieModuleEquiv_typeDSpinLieRep`, `TauCeti.SpinPolarizationData.isEmpty_lieModuleEquiv_typeDSpinPlusLieRep`, `TauCeti.SpinPolarizationData.isEmpty_lieModuleEquiv_typeDSpinMinusLieRep`

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Chevalley 1954](https://doi.org/10.7312/chev93056), *The Algebraic Theory of Spinors*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Atiyah, Bott & Shapiro 1964](https://doi.org/10.1016/0040-9383(64)90003-5), *Clifford modules*


### Rank-Four Chiral Impurity vs. Low-Rank Automatic Chiral Purity

`PaperLib.RepresentationTheory.Spin.ChiralPurity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Spin/ChiralPurity.lean) · 15 public theorems · 2 definitions · 775 lines

For a commutative ring `K` and a polarized quadratic `K`-module `(V, Q)` with polarization `P : TauCeti.SpinPolarizationData Q`, this module establishes the sharp rank-four Cartan–Chevalley separation between pure spinors and general chiral half-spinors:

1. **Rank-four chiral impurity (`Spin(8)`)**: the even half-spinor `rankFourImpureSpinor P b = 1 + b.ExteriorAlgebra Finset.univ` (`b : Module.Basis (Fin 4) K P.W`) belongs to `spinPlus Q P` (bundled as `rankFourImpureSpinorPlus P b : spinPlus Q P`), is nonzero over every nontrivial ring `K`, has trivial spinor null space `P.spinorNullSpace (rankFourImpureSpinor P b) = ⊥` when `P.line = ⊥`, and has Chevalley self-pairing `2` under both `P.chevalleyRevForm b` and `P.chevalleyStarForm b`; hence over any field `K` it is **not** a pure spinor.
2. **Characteristic-free automatic chiral purity in ranks `r ≤ 3`**: over an arbitrary field `K` (including characteristic `2`), whenever `P.line = ⊥` and `finrank K P.W ≤ 3` (equivalently `Fintype.card ι ≤ 3` for a basis `b : Module.Basis ι K P.W`), every nonzero homogeneous chiral half-spinor `s ∈ spinPlus Q P ∨ s ∈ spinMinus Q P` (`s ≠ 0`) — as well as every nonzero element `s : spinPlus Q P` or `s : spinMinus Q P` — is automatically a pure spinor.
3. **Concrete non-vacuity and separation witnesses**: explicit witnesses over `ℚ` on `splitEvenPolarization ℚ 4` (`Spin(8)`) and `splitEvenPolarization ℚ 3` (`Spin(6)`).

**Main declarations**

- `SpinPolarizationData.rankFourImpureSpinor`, `SpinPolarizationData.rankFourImpureSpinor_mem_spinPlus`, `SpinPolarizationData.rankFourImpureSpinor_ne_zero`, `SpinPolarizationData.spinorNullSpace_rankFourImpureSpinor`, `SpinPolarizationData.chevalleyRevForm_rankFourImpureSpinor_self`, `SpinPolarizationData.chevalleyStarForm_rankFourImpureSpinor_self`, `SpinPolarizationData.not_isPureSpinor_rankFourImpureSpinor`
- `SpinPolarizationData.rankFourImpureSpinorPlus`, `SpinPolarizationData.coe_rankFourImpureSpinorPlus`, `SpinPolarizationData.rankFourImpureSpinorPlus_ne_zero`
- `SpinPolarizationData.isPureSpinor_of_mem_spinPlus_or_spinMinus_of_finrank_le_three`, `SpinPolarizationData.isPureSpinor_of_mem_spinPlus_or_spinMinus_of_card_le_three`, `SpinPolarizationData.isPureSpinor_coe_spinPlus_of_finrank_le_three`, `SpinPolarizationData.isPureSpinor_coe_spinMinus_of_finrank_le_three`
- `SpinPolarizationData.splitEvenPolarization_four_pure_and_impure_witness`, `SpinPolarizationData.splitEvenPolarization_three_nonmonomial_pure_witness`

**Sources**: [Chevalley 1954](https://doi.org/10.7312/chev93056), *The Algebraic Theory of Spinors*; [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Chevalley 1996](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*


### Pin Group Representations: Parity Characters, Chiral Doublets, and Volume Twists

`PaperLib.RepresentationTheory.Spin.PinRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Spin/PinRepresentation.lean) · 55 public theorems · 11 definitions · 876 lines

This module develops the representation theory of $\mathrm{Pin}(Q)$ for a quadratic module $(V, Q)$ over a commutative ring $K$ and its polarized Fock spinor representations:

1. **Parity and sign characters**: when $\mathrm{Cl}(V, Q)$ is nontrivial, each $g \in \mathrm{Pin}(Q)$ has a unique parity $\varpi_Q(g) \in \mathbb{Z}/2\mathbb{Z}$ with kernel $\mathrm{Spin}(Q)$ and sign $\varepsilon_Q(g) = (-1)^{\varpi_Q(g)}$ satisfying $J(g) = \varepsilon_Q(g) g$.
2. **Parity-twist comparison**: the grade involution $J$ of $S = \bigwedge^\bullet_K W$ intertwines $\rho_{\mathrm{Pin}, P^-}$ with $\varepsilon_Q \otimes \rho_{\mathrm{Pin}, P}$, giving a self-intertwiner when $L = 0$.
3. **Even-dimensional half-spin exchange and Pin irreducibility**: when $L = 0$, odd Pin elements exchange $S^+$ and $S^-$ and intertwine $\rho_{\mathrm{Spin}}^+$ with conjugated $\rho_{\mathrm{Spin}}^-$, making $\rho_{\mathrm{Pin}, P}$ irreducible when $\rho_{\mathrm{Spin}}^\pm$ are irreducible and inequivalent (and for every even polarization over a separably closed field with $2 \neq 0$).
4. **Odd-dimensional Pin doublets**: irreducibility of $\rho_{\mathrm{Spin}, P}$ implies that of $\rho_{\mathrm{Pin}, P}$ and $\rho_{\mathrm{Pin}, P^-}$, while the central odd volume element of an orthogonal spanning norm-$-1$ list annihilates all intertwiners between them.

**Main declarations**

- `CliffordAlgebra.nontrivial_cliffordAlgebra_of_spinPolarizationData`, `CliffordAlgebra.pinParityHom`, `CliffordAlgebra.pinSignChar`, `CliffordAlgebra.ker_pinParityHom`, `CliffordAlgebra.ker_pinSignChar_of_neg_one_ne_one`, `CliffordAlgebra.ker_pinSignChar`, `TauCeti.conjSpinByPin`, `TauCeti.conjSpinByPinMulEquiv`.
- `TauCeti.SpinPolarizationData.negLineCoordinate_eq_self_of_line_eq_bot`, `TauCeti.SpinPolarizationData.pinRepEquivCharTwistNegLineCoordinate`, `TauCeti.SpinPolarizationData.pinRepEquivCharTwist`, `TauCeti.SpinPolarizationData.oddPinHalfSpinEquiv`, `TauCeti.SpinPolarizationData.oddPinHalfSpinEquiv_spinPlusSubrep_apply`, `TauCeti.SpinPolarizationData.oddPinHalfSpinSubrepEquiv`, `TauCeti.SpinPolarizationData.isIrreducible_pinRep_of_halfSpin`, `TauCeti.SpinPolarizationData.isIrreducible_pinRep_of_line_eq_bot`.
- `TauCeti.SpinPolarizationData.isIrreducible_pinRep_of_isIrreducible_spinRep`, `TauCeti.SpinPolarizationData.isIrreducible_pinRep_negLineCoordinate_of_isIrreducible_spinRep`, `TauCeti.SpinPolarizationData.isIrreducible_pinRep_of_odd`, `TauCeti.SpinPolarizationData.isIrreducible_pinRep_negLineCoordinate_of_odd`, `TauCeti.SpinPolarizationData.intertwiningMap_pinRep_negLineCoordinate_eq_zero_of_list`, `TauCeti.SpinPolarizationData.subsingleton_intertwiningMap_pinRep_negLineCoordinate_of_odd`, `TauCeti.SpinPolarizationData.isEmpty_equiv_pinRep_negLineCoordinate_of_odd`, `TauCeti.SpinPolarizationData.isEmpty_equiv_pinRep_charTwist_of_odd`.

**Sources**: [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*; [Chevalley 1996](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Atiyah, Bott & Shapiro 1964](https://doi.org/10.1016/0040-9383(64)90003-5), *Clifford modules*


### Cartan–Chevalley Pure Spinors and Maximal Totally Isotropic Annihilators

`PaperLib.RepresentationTheory.Spin.PureSpinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Spin/PureSpinor.lean) · 45 public theorems · 2 definitions · 778 lines

For a commutative ring `K` and a polarized quadratic `K`-module `(V, Q)` with polarization `P : SpinPolarizationData Q`, each spinor `s : ExteriorAlgebra K P.W` determines its Clifford annihilator (spinor null space) `P.spinorNullSpace s ≤ V`. Over a field `K`, `P.IsPureSpinor s` asserts `s ≠ 0`, `FiniteDimensional K P.W`, and `finrank K (P.spinorNullSpace s) = finrank K P.W`.

**Main declarations**

- `TauCeti.SpinPolarizationData.spinorNullSpace`, `TauCeti.SpinPolarizationData.IsPureSpinor`
- `TauCeti.SpinPolarizationData.quadraticForm_smul_eq_zero_of_mem_spinorNullSpace`, `TauCeti.SpinPolarizationData.polar_smul_eq_zero_of_mem_spinorNullSpace`, `TauCeti.SpinPolarizationData.isTotallyIsotropic_spinorNullSpace`, `TauCeti.SpinPolarizationData.spinorNullSpace_pinRep_apply`, `TauCeti.SpinPolarizationData.spinorNullSpace_spinRep_apply`, `TauCeti.SpinPolarizationData.finrank_spinorNullSpace_le_finrank_W`, `TauCeti.SpinPolarizationData.IsPureSpinor.pinRep`, `TauCeti.SpinPolarizationData.IsPureSpinor.spinRep`
- `TauCeti.SpinPolarizationData.mem_spinorNullSpace_exteriorAlgebra_iff`, `TauCeti.SpinPolarizationData.spinorNullSpace_exteriorAlgebra`, `TauCeti.SpinPolarizationData.spinorNullSpace_one`, `TauCeti.SpinPolarizationData.spinorNullSpace_exteriorAlgebra_univ`, `TauCeti.SpinPolarizationData.isPureSpinor_exteriorAlgebra`, `TauCeti.SpinPolarizationData.finrank_spinorNullSpace_exteriorAlgebra_inf_W`
- `TauCeti.SpinPolarizationData.chevalleyRevForm_eq_zero_of_mem_spinorNullSpace`, `TauCeti.SpinPolarizationData.chevalleyStarForm_eq_zero_of_mem_spinorNullSpace`, `TauCeti.SpinPolarizationData.chevalleyRevForm_self_eq_zero_of_spinorNullSpace_ne_bot`, `TauCeti.SpinPolarizationData.chevalleyStarForm_self_eq_zero_of_spinorNullSpace_ne_bot`, `TauCeti.SpinPolarizationData.IsPureSpinor.chevalleyRevForm_self_eq_zero`, `TauCeti.SpinPolarizationData.IsPureSpinor.chevalleyStarForm_self_eq_zero`

**Sources**: [Chevalley 1954](https://doi.org/10.7312/chev93056), *The Algebraic Theory of Spinors*; [Chevalley 1996](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*


### Reversed Spin Representations, Stabilizers, and Quadratic Field Actions

`PaperLib.RepresentationTheory.Spin.SecantFieldAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Spin/SecantFieldAction.lean) · 36 public theorems · 8 definitions · 734 lines

This module develops two algebraic constructions extending the Cartan–Chevalley pure-spinor framework:

1. **Reversed spin representation** (`TauCeti.SpinPolarizationData.spinRepDagger`): conjugating `spinRep Q P` by exterior reversal `CliffordAlgebra.reverse` yields the dual/reversed spin representation preserving both half-spin summands when `P.line = ⊥`.
2. **Spinor-subspace stabilizers** (`TauCeti.SpinPolarizationData.spinSubspaceStabilizer`): the subgroup of `spinGroup Q` fixing a spinor subspace `S` pointwise preserves the null spaces of all spinors in `S` and leaves every reversed tensor square `s₁ ⊗ₜ reverse s₂` (`s₁, s₂ ∈ S`) invariant under `spinRep ⊗ spinRepDagger`.
3. **Quadratic-conjugate isotropic decompositions and similarity field actions** (`QuadraticMap.baseChangeConj`, `QuadraticMap.secantActionK`, `QuadraticMap.secantFieldAction`): given a field extension `F → K` with an order-`2` `F`-automorphism `σ` whose fixed field is `F`, and complementary `σ`-conjugate totally isotropic subspaces `W₁, W₂ ≤ K ⊗[F] V`, the `K`-linear operator acting by `k` on `W₁` and `σ k` on `W₂` descends to an `F`-algebra homomorphism `K →ₐ[F] Module.End F V` acting by similarities with multiplier `involutionNorm` and commuting with every endomorphism whose base change preserves `W₁` and `W₂`.

**Main declarations**

- `TauCeti.SpinPolarizationData.spinRepDagger`, `TauCeti.SpinPolarizationData.spinRepDagger_reverse`, `TauCeti.SpinPolarizationData.spinRepDagger_mem_spinPlus`, `TauCeti.SpinPolarizationData.spinRepDagger_mem_spinMinus`
- `TauCeti.SpinPolarizationData.spinSubspaceStabilizer`, `TauCeti.SpinPolarizationData.spinorNullSpace_map_eq_of_mem_spinSubspaceStabilizer`, `TauCeti.SpinPolarizationData.tensorMap_spinRep_spinRepDagger_of_mem_spinSubspaceStabilizer`
- `QuadraticMap.baseChangeConj`, `QuadraticMap.involutionNorm`, `QuadraticMap.secantActionK`, `QuadraticMap.secantFieldAction`, `QuadraticMap.secantFieldAction_baseChange_eq`, `QuadraticMap.secantFieldAction_injective`, `QuadraticMap.polarBilin_secantFieldAction`, `QuadraticMap.secantFieldAction_quadraticForm`, `QuadraticMap.commute_secantFieldAction_of_map_le`

**Sources**: [Chevalley 1954](https://doi.org/10.7312/chev93056), *The Algebraic Theory of Spinors*; [Chevalley 1996](https://doi.org/10.1007/978-3-642-60934-3), *The Algebraic Theory of Spinors and Clifford Algebras*; [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*


### Rational Bivector-Exponential Secant Planes in Even Half-Spin Spaces

`PaperLib.RepresentationTheory.Spin.SecantPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Spin/SecantPlane.lean) · 24 public theorems · 10 definitions · 1,138 lines

This module constructs rational bivector-exponential secant planes in even half-spin spaces and instantiates the quadratic similarity field action on split-even spinor polarizations:

1. **Rational bivector-exponential secant planes** (`ExteriorAlgebra.bivectorCos`, `ExteriorAlgebra.bivectorSin`, `TauCeti.SpinPolarizationData.bivectorSecantPlane`): over a characteristic-zero field `F`, the truncated even and odd power series of a bivector `Θ : ⋀[F]^2 W` span a `2`-dimensional even subspace whose base change over `K` with `α ^ 2 = algebraMap F K (-d)` contains the conjugate pure spinors `bivectorExp (±α • Θ)`.
2. **Concrete split-even witness** (`TauCeti.SpinPolarizationData.splitEvenPolarization_two_secantPlane_witness`): instantiates the entire pipeline on `splitEvenPolarization ℚ 2` over `QuadraticAlgebra ℚ (-1) 0`.

**Main declarations**

- `ExteriorAlgebra.bivectorCos`, `ExteriorAlgebra.bivectorSin`, `ExteriorAlgebra.bivectorExp_eq_sum_pow`, `ExteriorAlgebra.exteriorBaseChangeAlgHom`, `ExteriorAlgebra.baseChangeBivector`, `ExteriorAlgebra.bivectorExp_smul_baseChangeBivector`, `ExteriorAlgebra.bivectorExp_neg_smul_baseChangeBivector`, `ExteriorAlgebra.linearIndependent_bivectorCos_bivectorSin`
- `TauCeti.SpinPolarizationData.bivectorSecantPlane`, `TauCeti.SpinPolarizationData.finrank_bivectorSecantPlane`, `TauCeti.SpinPolarizationData.bivectorSecantPlane_le_spinPlus`, `TauCeti.SpinPolarizationData.splitEvenPolarization_two_secantPlane_witness`

**Sources**: [Chevalley 1954](https://doi.org/10.7312/chev93056), *The Algebraic Theory of Spinors*; [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Orthogonal Torus Determinants, Positivity, and the Chiral Spin Determinant Formula

`PaperLib.RepresentationTheory.Spin.SpinDet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Spin/SpinDet.lean) · 44 public theorems · 12 definitions · 742 lines

This module establishes the positivity of `det(id - A)` for linear isometries `A : V ≃ₗᵢ[ℝ] V` on finite-dimensional real inner product spaces, computes the block-diagonal torus determinant `det(id - b.orthogonalTorusEnd θ) = ∏ j, 4 sin²(θ_j / 2)`, defines the integrated torus action and traces `chiralSpinPlusTrace θ`, `chiralSpinMinusTrace θ` on the chiral half-spin modules `S⁺(m)` and `S⁻(m)` of the standard split polarization (connected to `NormedSpace.exp` of the Type-D half-spin Lie representations), and proves the spin determinant identity `det(id - b.orthogonalTorusEnd θ) = (-1)^m * (chiralSpinPlusTrace θ - chiralSpinMinusTrace θ)^2`.

**Main declarations**

- `Matrix.planeRotation`, `Matrix.det_one_sub_planeRotation`, `Matrix.det_one_sub_planeRotation_eq_four_mul_sin_sq`, `Matrix.four_mul_sin_half_sq_coe_complex`: `2 × 2` rotation block and complex half-angle formula.
- `LinearIsometryEquiv.det_id_sub_nonneg`: nonnegativity `0 ≤ det(id - A)` for every linear isometric equivalence `A : V ≃ₗᵢ[ℝ] V` on a finite-dimensional real inner product space `V`.
- `OrthonormalBasis.orthogonalTorusEnd`, `OrthonormalBasis.det_id_sub_orthogonalTorusEnd`, `OrthonormalBasis.det_id_sub_orthogonalTorusEnd_nonneg`, `OrthonormalBasis.det_id_sub_orthogonalTorusEnd_pos_iff`: block-diagonal orthogonal torus action on `OrthonormalBasis (Fin m ⊕ Fin m) ℝ V` and its determinant product formula.
- `SpinRepresentation.chiralSpinPlusSpace`, `SpinRepresentation.chiralSpinMinusSpace`, `SpinRepresentation.chiralSpinEigenvalue`, `SpinRepresentation.chiralCartanElem`, `SpinRepresentation.chiralSpinPlusTorusEnd`, `SpinRepresentation.chiralSpinMinusTorusEnd`, `SpinRepresentation.toMatrix_chiralSpinPlusTorusEnd_eq_exp`, `SpinRepresentation.toMatrix_chiralSpinMinusTorusEnd_eq_exp`: chiral half-spin torus endomorphisms and their matrix-exponential bridge to `typeDSpinPlusLieRep` and `typeDSpinMinusLieRep`.
- `SpinRepresentation.chiralSpinPlusTrace`, `SpinRepresentation.chiralSpinMinusTrace`, `SpinRepresentation.chiralSpinPlusTrace_sub_chiralSpinMinusTrace`, `SpinRepresentation.det_id_sub_orthogonalTorusEnd_eq_chiralSpinTrace_sq`: Weyl product formula for the half-spin character difference and the spin determinant identity.
- `SpinRepresentation.finrank_chiralSpinPlusSpace`, `SpinRepresentation.finrank_chiralSpinMinusSpace`, `SpinRepresentation.chiralSpinPlusTrace_zero_sub_chiralSpinMinusTrace_zero`, `SpinRepresentation.det_id_sub_orthogonalTorusEnd_two_pi_div_three`: half-spin dimension formulas and positive/edge-case witnesses.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Lawson & Michelsohn 1989](https://zbmath.org/?q=an:0688.57001), *Spin geometry*; [Chevalley 1954](https://doi.org/10.7312/chev93056), *The Algebraic Theory of Spinors*; [Atiyah, Bott & Shapiro 1964](https://doi.org/10.1016/0040-9383(64)90003-5), *Clifford modules*


