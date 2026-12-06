# Virasoro

Area `PaperLib.Algebra.Virasoro` of DeepMind's PaperLib: 12 modules, 879 public theorems, 228 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 88 | The Virasoro Lie Algebra and Its Triangular Decomposition |
| `CoadjointOrbit` | 86 | Smooth Virasoro Coadjoint Orbits, Gelfand–Fuchs Cocycle, and Third-Order Bol Operator |
| `ConformalBlock` | 97 | Virasoro Verma Modules, Shapovalov Forms, and 4-Point Conformal Blocks |
| `HalfDerivations` | 12 | Half-Derivations and Transposed Poisson Rigidity of the Virasoro Algebra |
| `IntermediateSeries` | 88 | Intermediate Series Modules of the Virasoro Lie Algebra |
| `LoopSemidirect` | 48 | Smooth Matrix Loop Groups, Kac–Moody Coadjoint Orbits, and Virasoro Semidirect Products |
| `MinimalModel` | 43 | Minimal Conformal Field Theories, Kac Table, Modular Data, and Coset Central Charges |
| `MinimalModelExt` | 127 | N = 2 Superconformal Minimal Models |
| `N2Superconformal` | 144 | The $N = 2$ Superconformal Lie Superalgebra, Spectral Flow, and Unitary Primaries |
| `NeveuSchwarz` | 64 | The Neveu–Schwarz Super-Virasoro Algebra |
| `Primary` | 71 | Primary Vectors, Descendants, and Level-One Singular Vectors for the Virasoro Algebra |
| `UnitaryFusionRing` | 11 | Unitary Minimal Model Modular Fusion Rings |

### The Virasoro Lie Algebra and Its Triangular Decomposition

`PaperLib.Algebra.Virasoro.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/Basic.lean) · 88 public theorems · 22 definitions · 963 lines

Constructs `LieAlgebra.Virasoro K` as a `K`-module over any commutative ring `K` and as a Lie algebra over any `ℚ`-algebra `K`, together with its generators, canonical basis, center, perfectness, triangular decomposition, subalgebra bases, and Lie generation.

**Main declarations**

- `LieAlgebra.Virasoro`, `d`, `c`, `L`, `ofFinsuppLinearEquiv`, `basis`, `instModuleFree`, `eq_sum_d_add_smul_c`, `linearMap_ext_d_c`: carrier `(ℤ →₀ K) × K`, generators, and basis.
- `centralCoeff`, `centralCoeff_neg`, `centralCoeff_jacobi`, `instLieRing`, `instLieAlgebra`, `lie_d`, `lie_L`, `mem_center_iff`, `c_mem_center`, `derivedSeries_one_eq_top`: Virasoro 2-cocycle, Lie algebra structure, center, and perfectness.
- `negSubalgebra`, `zeroSubalgebra`, `posSubalgebra`, `borelSubalgebra`, `instIsLieAbelianZeroSubalgebra`, `borelSubalgebra_toSubmodule`, `disjoint_zeroSubalgebra_posSubalgebra`, `isCompl_negSubalgebra_borelSubalgebra`, `bracket_borel_mem_pos`: triangular decomposition.
- `zeroSubalgebraBasis`, `negSubalgebraBasis`, `posSubalgebraBasis`, `borelSubalgebraBasis`, `posSubalgebra_eq_lieSpan_one_two`, `negSubalgebra_eq_lieSpan_neg_one_neg_two`, `zeroSubalgebra_toSubmodule_eq_span`: subalgebra bases, freeness, and generation.

**Literature-linked results**

- *theorem, exact match* — Antisymmetry and Jacobi 2-cocycle identities establishing `instLieAlgebra`, center `K · c` and perfectness `[Vir, Vir] = Vir` over characteristic-zero `ℚ`-algebras, triangular decomposition `Vir = Vir_- ⊕ Vir_0 ⊕ Vir_+`, and finite generation of `Vir_±` by `{L_{±1}, L_{±2}}`. (88 declarations; Kac, Raina & Rozhkovskaya 2013; Iohara & Koga 2010; Feigin & Fuchs 1984)

**Sources**: [Kac 1983](https://doi.org/10.1007/978-1-4757-1382-4), *Infinite Dimensional Lie Algebras*; [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Feigin & Fuchs 1984](https://doi.org/10.1007/bfb0099939), *Verma modules over the Virasoro algebra*


### Smooth Virasoro Coadjoint Orbits, Gelfand–Fuchs Cocycle, and Third-Order Bol Operator

`PaperLib.Algebra.Virasoro.CoadjointOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/CoadjointOrbit.lean) · 86 public theorems · 19 definitions · 1,451 lines

Develops the smooth analytic representation of the Virasoro group and Lie algebra on the circle together with the algebraic linear-central-shift identity:

1. **Shifted algebraic Virasoro 2-cocycle**: general two-parameter central cocycle `generalCocycle c h m n` (`(c m^3 + h m) δ_{m+n,0}`), antisymmetry, Jacobi 2-cocycle identity, and exact coboundary elimination of the linear term `h m` via shifting the zero mode by `h / 2`.
2. **Universal-cover circle diffeomorphism group**: `SmoothCircleDiffeo` ($\widetilde{\mathrm{Diff}}_+(S^1)$) consisting of smooth maps `f : ℝ → ℝ` with `f' > 0` and `f(x + 2π) = f(x) + 2π`, equipped with its full `Group` structure via smooth homeomorphism inversion, the three-jet pointed isotropy subgroup `basedSubgroup` ($\mathrm{Diff}_0(S^1)$), and nontrivial rigid-shift and periodic-perturbation witnesses.
3. **Smooth circle vector fields and Gelfand–Fuchs central extension**: `SmoothCircleVect` ($\mathrm{Vect}(S^1)$) as a real Lie algebra under `⁅ξ, η⁆ = ξ η' - ξ' η`, the Gelfand–Fuchs 2-cocycle `gelfandFuchsCocycle`, integration-by-parts equivalence, antisymmetry, Jacobi 2-cocycle identity, Fourier mode evaluation, and the centrally extended Lie algebra `SmoothVirasoro`.
4. **Smooth dual, finite/infinitesimal coadjoint actions, and third-order Bol operator**: `SmoothVirasoroDual`, the $L^2(S^1)$ pairing `smoothPairing`, active and passive finite diffeomorphism coadjoint actions via `Dynamics.schwarzian`, the Schwarzian chain rule `coadjointAct_mul`, finite adjoint action and exact pairing invariance `smoothPairing_passiveCoadjointAct_adjointAct`, the third-order Bol/isotropy operator `bolOperator3` ($\nabla^{(3)}_{u,q}$), infinitesimal pairing invariance, Kirillov form identity, coadjoint commutator identity, and Korteweg–de Vries specialization.

**Main declarations**

- `LieAlgebra.Virasoro.generalCocycle`, `LieAlgebra.Virasoro.generalCocycle_neg`, `LieAlgebra.Virasoro.generalCocycle_jacobi`, `LieAlgebra.Virasoro.shiftZero`, `LieAlgebra.Virasoro.generalCocycle_eq_cubic_add_coboundary`.
- `LieAlgebra.Virasoro.SmoothCircleDiffeo`, `LieAlgebra.Virasoro.SmoothCircleDiffeo.instGroup`, `LieAlgebra.Virasoro.SmoothCircleDiffeo.basedSubgroup`, `LieAlgebra.Virasoro.SmoothCircleDiffeo.circleShift`, `LieAlgebra.Virasoro.SmoothCircleDiffeo.basedPerturb`, `LieAlgebra.Virasoro.SmoothCircleDiffeo.basedPerturb_mem_basedSubgroup`, `LieAlgebra.Virasoro.SmoothCircleDiffeo.basedPerturb_ne_one`.
- `LieAlgebra.Virasoro.SmoothCircleVect`, `LieAlgebra.Virasoro.gelfandFuchsCocycle`, `LieAlgebra.Virasoro.gelfandFuchsCocycle_eq_integral_deriv_mul_iteratedDeriv_two`, `LieAlgebra.Virasoro.gelfandFuchsCocycle_eq_skew_integral`, `LieAlgebra.Virasoro.gelfandFuchsCocycle_swap`, `LieAlgebra.Virasoro.gelfandFuchsCocycle_jacobi`, `LieAlgebra.Virasoro.SmoothVirasoro`.
- `LieAlgebra.Virasoro.SmoothVirasoroDual`, `LieAlgebra.Virasoro.smoothPairing`, `LieAlgebra.Virasoro.coadjointAct`, `LieAlgebra.Virasoro.coadjointAct_mul`, `LieAlgebra.Virasoro.passiveCoadjointAct`, `LieAlgebra.Virasoro.adjointAct`, `LieAlgebra.Virasoro.smoothPairing_passiveCoadjointAct_adjointAct`, `LieAlgebra.Virasoro.bolOperator3`, `LieAlgebra.Virasoro.infinitesimalCoadjoint`, `LieAlgebra.Virasoro.smoothPairing_infinitesimalCoadjoint`, `LieAlgebra.Virasoro.kirillov_eq_skew_bolOperator3`, `LieAlgebra.Virasoro.bolOperator3_commutator`, `LieAlgebra.Virasoro.bolOperator3_self`.

**Literature-linked results**

- *theorem, close match* — Coboundary elimination of the linear cocycle term `h m`, group axioms on `SmoothCircleDiffeo`, integration-by-parts antisymmetry and Jacobi identity of `gelfandFuchsCocycle`, Schwarzian finite coadjoint action, and infinitesimal coadjoint kernel identification with the third-order Bol operator. (86 declarations; Khesin & Wendt 2009; Segal & Wilson 1985; Gel'fand & Fuks 1970)

**Sources**: [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Khesin & Wendt 2009](https://doi.org/10.1007/978-3-540-77263-7), *The Geometry of Infinite-Dimensional Groups*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*; [Gel'fand & Fuks 1970](https://doi.org/10.1007/bf01075238), *Cohomologies of Lie algebra of vector fields with nontrivial coefficients*


### Virasoro Verma Modules, Shapovalov Forms, and 4-Point Conformal Blocks

`PaperLib.Algebra.Virasoro.ConformalBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/ConformalBlock.lean) · 97 public theorems · 32 definitions · 1,237 lines

Flags: 1 formalization caveat

Constructs descending positive integer partitions `DescPart` and their levelwise equivalence with `Nat.Partition N`, the Virasoro Verma module `Verma K c Δ` over any commutative `ℚ`-algebra `K`, the Kac--Shapovalov contravariant bilinear form and Gram matrix (at levels `0`, `1`, `2`), and the 4-point Virasoro conformal block formal power series `conformalBlockSeries`.

**Public declarations** (extracted from source; the module docstring lists none)

`DescPart`, `empty`, `empty_parts`, `weight`, `weight_def`, `weight_empty`, `length`, `length_def`, `length_empty`, `cons`, `cons_parts`, `weight_cons`, `length_cons`, `singleton`, `singleton_def`, `singleton_parts`, `weight_singleton`, `tail`, `tail_parts`, `tail_cons`, `weight_eq_zero_iff`, `eq_empty_or_cons`, `descPartLevelEquiv`, `descPartLevelEquiv_apply_parts`, `descPartLevelEquiv_symm_coe_parts`, `descPartEquivSigma`, `descPartEquivSigma_apply_fst`, `partitionTwoIndiscrete`, `partitionTwoOnes`, `partitionTwoIndiscrete_parts`, `partitionTwoOnes_parts`, `Verma`, `zero_toFinsupp`, `add_toFinsupp`, `neg_toFinsupp`, `sub_toFinsupp`, `smul_toFinsupp`, `nsmul_toFinsupp`, `zsmul_toFinsupp`, `ofDescPartFinsupp` …

**Literature-linked results**

- *theorem, close match* — Bijection between `DescPart` of weight `N` and `Nat.Partition N`, Lie-module structure on `Verma K c Δ`, symmetry and weight-orthogonality of `shapovalovPairing`, closed-form Kac determinants at levels `0`, `1`, and `2` (`c + 2h(8h - 5) + 4h^2` factor), and low-order conformal block coefficients. (97 declarations; Belavin, Polyakov & Zamolodchikov 1984; Iohara & Koga 2010; Feigin & Fuchs 1984)

**Sources**: [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Belavin, Polyakov & Zamolodchikov 1984](https://doi.org/10.1016/0550-3213(84)90052-x), *Infinite conformal symmetry in two-dimensional quantum field theory*; [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Feigin & Fuchs 1984](https://doi.org/10.1007/bfb0099939), *Verma modules over the Virasoro algebra*


### Half-Derivations and Transposed Poisson Rigidity of the Virasoro Algebra

`PaperLib.Algebra.Virasoro.HalfDerivations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/HalfDerivations.lean) · 12 public theorems · 5 definitions · 640 lines

This module equips `LieAlgebra.Virasoro K` with its canonical $\mathbb{Z}$-grading, proves finite generation by `{d (-2), d (-1), d 1, d 2}`, and establishes the rigidity of $\frac{1}{2}$-derivations and transposed Poisson structures on `LieAlgebra.Virasoro K` over any field `K` of characteristic zero:

1. **$\mathbb{Z}$-grading and finite generation**: `LieAlgebra.Virasoro.grading K` places `d K n` in degree `n` (with `c K` in degree `0`), forming a `GradedLieAlgebra` generated by `{d K (-2), d K (-1), d K 1, d K 2}`.
2. **Homogeneous $\frac{1}{2}$-derivations**: every homogeneous `(2 : K)⁻¹`-derivation of degree `j ≠ 0` vanishes (`eq_zero_of_isHomogeneousDeltaDerivation_ne_zero`), and every homogeneous `(2 : K)⁻¹`-derivation of degree `0` is a scalar multiple of `LinearMap.id` (`exists_eq_smul_id_of_isHomogeneousDeltaDerivation_zero`).
3. **Full rigidity**: combining finite generation with the graded decomposition yields that every `(2 : K)⁻¹`-derivation on `LieAlgebra.Virasoro K` is a scalar multiple of `LinearMap.id` (`exists_eq_smul_id_of_isDeltaDerivation_inv_two`), so `LieAlgebra.Virasoro K` admits no nontrivial transposed Poisson algebra structure (`not_isTransposedPoissonAlgebra`).

**Main declarations**

- `LieAlgebra.Virasoro.grading`, `LieAlgebra.Virasoro.instGradedLieAlgebraGrading`, `LieAlgebra.Virasoro.lieSpan_pos_neg_eq_top`.
- `LieAlgebra.Virasoro.eq_zero_of_isHomogeneousDeltaDerivation_ne_zero`, `LieAlgebra.Virasoro.exists_eq_smul_id_of_isHomogeneousDeltaDerivation_zero`.
- `LieAlgebra.Virasoro.exists_eq_smul_id_of_isDeltaDerivation_inv_two`, `LieAlgebra.Virasoro.deltaDerivationSubmodule_inv_two_eq_span_id`, `LieAlgebra.Virasoro.not_isTransposedPoissonAlgebra`.

**Literature-linked results**

- *theorem, exact match* — Finite generation of `LieAlgebra.Virasoro K` by `{d(-2), d(-1), d(1), d(2)}`, vanishing of nonzero-degree homogeneous `(1/2)`-derivations, scalar-identity rigidity of all `(1/2)`-derivations, and absence of nontrivial transposed Poisson structures on the Virasoro algebra. (12 declarations; Ferreira, Kaygorodov & Lopatkin 2021; Bai, Bai, Guo & Wu 2023)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Ferreira, Kaygorodov & Lopatkin 2021](https://doi.org/10.1007/s13398-021-01088-2), *1/2-derivations of Lie algebras and transposed Poisson algebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Intermediate Series Modules of the Virasoro Lie Algebra

`PaperLib.Algebra.Virasoro.IntermediateSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/IntermediateSeries.lean) · 88 public theorems · 32 definitions · 1,258 lines

Flags: 1 formalization caveat

Weight-space splitting lemma for invariant subspaces over any field, intermediate series modules `V_{α, β}` over `LieAlgebra.Virasoro K`, Kac--Raina classification over a characteristic-zero field `K`, and canonical irreducible subquotients `V'_{α, β}` with shift and duality isomorphisms.

**Main declarations**

- `Submodule.mem_of_sum_mem_eigenspace_of_invariant`, `Submodule.inf_iSup_eigenspace`, `Submodule.mem_of_finsupp_sum_mem_eigenspace_of_invariant`, `Submodule.eq_iSup_inf_eigenspace_of_iSup_eigenspace_eq_top`: weight-space splitting.
- `LieAlgebra.Virasoro.IntermediateSeries`, `IntermediateSeries.ofFinsupp`, `IntermediateSeries.v`, `IntermediateSeries.basis`, `IntermediateSeries.instLieRingModule`, `IntermediateSeries.instLieModule`, `IntermediateSeries.lie_d_v`, `IntermediateSeries.lie_c`, `IntermediateSeries.lie_d_zero_v`, `IntermediateSeries.eigenspace_d_zero`, `IntermediateSeries.eigenspace_d_zero_of_notMem`, `IntermediateSeries.iSup_eigenspace_d_zero_eq_top`, `IntermediateSeries.v_mem_of_mem_support`, `IntermediateSeries.mem_iff_support_subset`, `IntermediateSeries.toSubmodule_eq_span_v`, `IntermediateSeries.submoduleOfSupport`: `V_{α, β}`, weights, and support characterization.
- `IntermediateSeries.shiftEquiv`, `IntermediateSeries.isIrreducible_iff`, `IntermediateSeries.zeroLine`, `IntermediateSeries.eq_zeroLine_of_ne_bot_of_ne_top`, `IntermediateSeries.isIrreducible_quotient_zeroLine`, `IntermediateSeries.codimOneSubmodule`, `IntermediateSeries.eq_codimOneSubmodule_of_ne_bot_of_ne_top`, `IntermediateSeries.isIrreducible_codimOneSubmodule`: Kac--Raina classification.
- `IntermediateSeries.topSubmodule`, `IntermediateSeries.botSubmodule`, `IntermediateSeries.dualityHom`, `LieAlgebra.Virasoro.IrreducibleIntermediate`, `IrreducibleIntermediate.v`, `IrreducibleIntermediate.basis`, `IrreducibleIntermediate.lie_c`, `IrreducibleIntermediate.lie_d_v`, `IrreducibleIntermediate.lie_d_v_of_ne_one`, `IrreducibleIntermediate.lie_d_zero_v`, `IrreducibleIntermediate.eigenspace_d_zero`, `IrreducibleIntermediate.isIrreducible`, `IrreducibleIntermediate.equivIntermediateSeries`, `IrreducibleIntermediate.equivQuotientZeroLine`, `IrreducibleIntermediate.equivCodimOneSubmodule`, `IrreducibleIntermediate.shiftEquiv`, `IrreducibleIntermediate.zeroEquivOne`: `V'_{α, β}`.

**Literature-linked results**

- *theorem, exact match* — Weight-space splitting for `d_0`-invariant subspaces, support characterization of submodules, Kac–Raina irreducibility theorem (`V_{α, β}` reducible iff `(β = 0 ∨ β = 1) ∧ ∃ k : ℤ, α + k = 0`), and shift/duality equivalences among `V'_{α, β}`. (88 declarations; Kac, Raina & Rozhkovskaya 2013; Iohara & Koga 2010; Feigin & Fuchs 1982)

**Sources**: [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Feigin & Fuchs 1982](https://doi.org/10.1007/bf01081626), *Invariant skew-symmetric differential operators on the line and Verma modules over the Virasoro algebra*


### Smooth Matrix Loop Groups, Kac–Moody Coadjoint Orbits, and Virasoro Semidirect Products

`PaperLib.Algebra.Virasoro.LoopSemidirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/LoopSemidirect.lean) · 48 public theorems · 16 definitions · 1,156 lines

Flags: 1 formalization caveat

Develops the smooth circle realization of matrix loop groups $L\,\mathrm{GL}_m(\mathbb{R})$, untwisted matrix Kac–Moody central extensions $\widehat{L}\mathfrak{gl}_m(\mathbb{R})$, their gauge coadjoint representations, and the circle-diffeomorphism semidirect product $L\mathfrak{gl}_m(\mathbb{R}) \rtimes \mathrm{Vect}(S^1)$ together with the classical Sugawara quadratic shift decoupling the gauge anomaly:

1. **Smooth matrix loop Lie algebra and group on $S^1$**:
- `SmoothMatrixLoop m`: smooth $2\pi$-periodic maps $\mathbb{R} \to M_m(\mathbb{R})$ equipped with `AddCommGroup`, `Module ℝ`, `LieRing`, and `LieAlgebra ℝ` under pointwise matrix commutators, plus spatial differentiation `SmoothMatrixLoop.derivLoop`.
- `SmoothMatrixLoopGroup m`: smooth $2\pi$-periodic invertible matrix loops $\mathbb{R} \to \mathrm{GL}_m(\mathbb{R})$ equipped with its full `Group` structure via Cramer's adjugate formula, together with the left Maurer–Cartan current `SmoothMatrixLoopGroup.leftMaurerCartan` ($g' g^{-1}$) and its 1-cocycle multiplication law.
2. **Untwisted Kac–Moody central extension and gauge coadjoint action**:
- `loopTraceCocycle`: $\omega_{\mathrm{KM}}(\Lambda_1, \Lambda_2) = \frac{1}{2\pi}\int_0^{2\pi} \mathrm{Tr}(\Lambda_1(\theta)\Lambda'_2(\theta))\,d\theta$, antisymmetry, 2-cocycle Jacobi identity, non-vanishing harmonic witness, and the centrally extended Lie algebra `SmoothKacMoody m`.
- `SmoothKacMoodyDual m`, `kacMoodyPairing`, finite gauge coadjoint action `kacMoodyCoadjointAct` ($A_g = g A g^{-1} - a g' g^{-1}$), finite adjoint action `kacMoodyAdjointAct`, exact finite pairing invariance, and infinitesimal coadjoint pairing invariance.
3. **Semidirect derivation action and classical Sugawara quadratic shift**:
- `circleVectToLoopDerivation m`: Lie algebra homomorphism $\mathrm{Vect}(S^1) \to \mathrm{Der}_{\mathbb{R}}(L\mathfrak{gl}_m(\mathbb{R}))$ sending $\xi \mapsto (\Lambda \mapsto \xi \Lambda')$, realizing the semidirect sum `SmoothMatrixLoop m ⋊⁅circleVectToLoopDerivation m⁆ SmoothCircleVect`.
- `sugawaraShiftedPotential`: quadratic shift $\tilde{D}(\theta) = D(\theta) - \frac{1}{2\kappa}\mathrm{Tr}(A(\theta)^2)$ eliminating the pure gauge variation and intertwining the coupled semidirect coadjoint variation into the pure Virasoro third-order Bol operator `bolOperator3`.

**Main declarations**

- `LieAlgebra.Virasoro.SmoothMatrixLoop`, `LieAlgebra.Virasoro.SmoothMatrixLoop.derivLoop`, `LieAlgebra.Virasoro.SmoothMatrixLoopGroup`, `LieAlgebra.Virasoro.SmoothMatrixLoopGroup.instGroup`, `LieAlgebra.Virasoro.SmoothMatrixLoopGroup.leftMaurerCartan`, `LieAlgebra.Virasoro.SmoothMatrixLoopGroup.leftMaurerCartan_mul`.
- `LieAlgebra.Virasoro.loopTraceCocycle`, `LieAlgebra.Virasoro.loopTraceCocycle_swap`, `LieAlgebra.Virasoro.loopTraceCocycle_jacobi`, `LieAlgebra.Virasoro.loopTraceCocycle_so2_ne_zero`, `LieAlgebra.Virasoro.SmoothKacMoody`.
- `LieAlgebra.Virasoro.SmoothKacMoodyDual`, `LieAlgebra.Virasoro.kacMoodyPairing`, `LieAlgebra.Virasoro.kacMoodyCoadjointAct`, `LieAlgebra.Virasoro.kacMoodyCoadjointAct_mul`, `LieAlgebra.Virasoro.kacMoodyAdjointAct`, `LieAlgebra.Virasoro.kacMoodyPairing_coadjointAct_adjointAct`, `LieAlgebra.Virasoro.kacMoodyInfinitesimalCoadjoint`, `LieAlgebra.Virasoro.kacMoodyPairing_infinitesimalCoadjoint`.
- `LieAlgebra.Virasoro.circleVectToLoopDerivation`, `LieAlgebra.Virasoro.sugawaraShiftedPotential`, `LieAlgebra.Virasoro.sugawaraShiftedPotential_coadjoint_decoupling`.

**Literature-linked results**

- *theorem, close match* — Maurer–Cartan 1-cocycle law, antisymmetry and Jacobi identity of `loopTraceCocycle`, affine gauge coadjoint transformation `g A g⁻¹ + κ g' g⁻¹`, semidirect-product Lie algebra axioms, and Sugawara shift `D - (2κ)⁻¹ Tr(A^2)` decoupling the gauge anomaly. (48 declarations; Khesin & Wendt 2009; Segal & Wilson 1985; Goddard, Kent & Olive 1986)

**Sources**: [Kac 1983](https://doi.org/10.1007/978-1-4757-1382-4), *Infinite Dimensional Lie Algebras*; [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Khesin & Wendt 2009](https://doi.org/10.1007/978-3-540-77263-7), *The Geometry of Infinite-Dimensional Groups*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*; [Goddard, Kent & Olive 1986](https://doi.org/10.1007/bf01464283), *Unitary representations of the Virasoro and super-Virasoro algebras*


### Minimal Conformal Field Theories, Kac Table, Modular Data, and Coset Central Charges

`PaperLib.Algebra.Virasoro.MinimalModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/MinimalModel.lean) · 43 public theorems · 20 definitions · 1,106 lines

Flags: 5 formalization caveats

Constructs the Belavin--Polyakov--Zamolodchikov (BPZ) minimal model parameters for coprime integers `p, q ≥ 2`: central charge `c(p, q)`, Kac table labels `KacLabel p q`, conformal weights `conformalWeight`, modular `S` and `T` matrices, normalized `S`-matrix ratios `sMatrixRatio`, and the GKO and Blumenhagen--Flohr--Kliem coset central-charge identities.

**Main declarations**

- `LieAlgebra.Virasoro.MinimalModel.centralCharge`, `centralCharge_comm`, `centralCharge_succ`: minimal model central charge `1 - 6 (q - p)^2 / (p q)`.
- `KacIndex`, `KacIndex.flip`, `kacSetoid`, `KacLabel`, `KacLabel.mk`, `KacLabel.vacuum`, `KacLabel.card_kacLabel`: Kac grid `1 ≤ r < p`, `1 ≤ s < q` modulo `(r, s) ~ (p - r, q - s)`.
- `conformalWeight`, `bulkScalingDim`, `conformalWeight_nonneg_unitary`: BPZ conformal weights and bulk scaling dimensions `2 h`.
- `sMatrix`, `sMatrix_symm`, `sMatrix_orthog`, `sMatrix_vacuum_ne_zero`, `tMatrix`, `sMatrixRatio`, `sMatrixRatio_one_two`: modular `S` and `T` matrices, exact unitarity `S^2 = I`, and character eigenvalue ratios `S_{α, a} / S_{I, a}`.
- `wzwSuNCentralCharge`, `gkoCosetCentralCharge_eq_centralCharge`, `bfkCosetCentralCharge_eq_centralCharge`: GKO and Blumenhagen--Flohr--Kliem coset central-charge identities.

**Literature-linked results**

- *theorem, exact match* — Cardinality `(p-1)(q-1)/2` of `KacLabel p q`, unitary weight nonnegativity on `M(m, m+1)`, symmetry and exact involutive orthogonality `S^2 = I` of the minimal-model modular `S`-matrix, vacuum positivity, and GKO / coset central-charge identities. (43 declarations; Belavin, Polyakov & Zamolodchikov 1984; Goddard, Kent & Olive 1986; Verlinde 1988)

**Sources**: [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Belavin, Polyakov & Zamolodchikov 1984](https://doi.org/10.1016/0550-3213(84)90052-x), *Infinite conformal symmetry in two-dimensional quantum field theory*; [Goddard, Kent & Olive 1986](https://doi.org/10.1007/bf01464283), *Unitary representations of the Virasoro and super-Virasoro algebras*; [Verlinde 1988](https://doi.org/10.1016/0550-3213(88)90603-7), *Fusion rules and modular transformations in 2D conformal field theory*


### N = 2 Superconformal Minimal Models

`PaperLib.Algebra.Virasoro.MinimalModelExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/MinimalModelExt.lean) · 127 public theorems · 16 definitions · 894 lines

Formalizes the discrete algebraic data of the unitary `N = 2` superconformal minimal models at integer level `k : ℕ`: central charges, primary field labels `(l, q, s)`, conformal weights and `U(1)` charges, Neveu–Schwarz and Ramond parity sectors, the fundamental range, chiral and anti-chiral primaries, spectral flow and Ramond ground states, field identification and charge conjugation symmetries, and tensor products reaching critical Calabi–Yau central charges.

**Main declarations**

- `Superconformal.n2MinimalCentralCharge`: level-`k` central charge `c_k = 3k / (k + 2)`, with `n2MinimalCentralCharge_pos`, `n2MinimalCentralCharge_lt_three`, `n2MinimalCentralCharge_strictMono`, and `n2MinimalCentralCharge_add_inv`.
- `Superconformal.N2MinimalModelLabel`: primary field labels `(l, q, s)` with `l ≤ k` and `Even (l + q + s)`, `weight`, `charge`, `IsNS`, `IsR`, `sModFour`, and `InFundamentalRange`.
- `Superconformal.N2MinimalModelLabel.chiral`, `antiChiral`, `weight_ge_abs_charge_div_two`, `weight_eq_charge_div_two_iff`, `weight_eq_neg_charge_div_two_iff`: Neveu–Schwarz unitarity bound and chiral/anti-chiral characterization.
- `Superconformal.N2MinimalModelLabel.spectralFlow`, `ramondGroundPos`, `ramondGroundNeg`, `weight_ge_centralCharge_div_twentyFour`, `weight_eq_centralCharge_div_twentyFour_iff`, `weight_of_l_eq_zero_of_abs_q_eq_one_of_abs_s_eq_one`: spectral flow and Ramond ground states.
- `Superconformal.N2MinimalModelLabel.fieldIdent`, `charge_fieldIdent`, `weight_fieldIdent_sub`, `weight_fieldIdent_mod_int`, `conj`, `weight_conj`, `charge_conj`: minimal-model symmetries.
- `Superconformal.totalN2CentralCharge`, `totalN2CentralCharge_eq`, `sum_inv_level_add_two_eq_one_iff`, `totalN2CentralCharge_eq_nine_iff_sum_inv`, `sum_field_weight_ge_half_sum_charge`: tensor-product central charge and BPS bounds.

**Literature-linked results**

- *theorem, close match* — Strict monotonicity and `< 3` bound on `c_k`, NS unitarity bound `h ≥ |q| / 2` with equality iff chiral/anti-chiral, Ramond ground-state bound `h ≥ c_k / 24`, Gepner field-identification `(l, q, s) ↦ (k - l, q + k + 2, s + 2)` weight/charge laws, and Calabi–Yau `c = 3d` tensor witnesses. (127 declarations; Boucher, Friedan & Kent 1986; Schwimmer & Seiberg 1987; Eguchi, Ooguri, Taormina & Yang 1989)

**Sources**: [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Xu 1998](https://doi.org/10.1007/978-94-015-9097-6), *Introduction to Vertex Operator Superalgebras and Their Modules*; [Boucher, Friedan & Kent 1986](https://doi.org/10.1016/0370-2693(86)90260-1), *Determinant formulae and unitarity for the N = 2 superconformal algebras in two dimensions*; [Schwimmer & Seiberg 1987](https://doi.org/10.1016/0370-2693(87)90566-1), *Comments on the N = 2,3,4 superconformal algebras in two dimensions*; [Eguchi, Ooguri, Taormina & Yang 1989](https://doi.org/10.1016/0550-3213(89)90454-9), *Superconformal algebras and string compactification on manifolds with SU(n) holonomy*


### The $N = 2$ Superconformal Lie Superalgebra, Spectral Flow, and Unitary Primaries

`PaperLib.Algebra.Virasoro.N2Superconformal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/N2Superconformal.lean) · 144 public theorems · 27 definitions · 1,347 lines

Constructs the twisted $N = 2$ superconformal Lie superalgebra `LieSuperalgebra.N2Superconformal` over a commutative `ℚ`-algebra `K` (`ν = 1 / 2` Neveu--Schwarz, `ν = 0` Ramond), its `ZMod 2`-grading, Virasoro embedding, Schwimmer--Seiberg spectral flow, and NS unitarity theory.

**Public declarations** (extracted from source; the module docstring lists none)

`N2Superconformal`, `zero_lMode`, `zero_jMode`, `zero_gPlusMode`, `zero_gMinusMode`, `zero_central`, `add_lMode`, `add_jMode`, `add_gPlusMode`, `add_gMinusMode`, `add_central`, `neg_lMode`, `neg_jMode`, `neg_gPlusMode`, `neg_gMinusMode`, `neg_central`, `sub_lMode`, `sub_jMode`, `sub_gPlusMode`, `sub_gMinusMode`, `sub_central`, `smul_lMode`, `smul_jMode`, `smul_gPlusMode`, `smul_gMinusMode`, `smul_central`, `L`, `L_def`, `L_lMode`, `L_jMode`, `L_gPlusMode`, `L_gMinusMode`, `L_central`, `J`, `J_def`, `J_lMode`, `J_jMode`, `J_gPlusMode`, `J_gMinusMode`, `J_central` …

**Literature-linked results**

- *theorem, exact match* — Graded skew-symmetry and graded Jacobi identities establishing `instLieSuperalgebra`, injective Virasoro embedding, Schwimmer–Seiberg spectral-flow bracket compatibility and additive group law, and NS unitarity bound `|q|/2 ≤ h` with chiral/anti-chiral characterization `G^∓_{-1/2} v = 0`. (144 declarations; Schwimmer & Seiberg 1987; Boucher, Friedan & Kent 1986; Eguchi, Ooguri, Taormina & Yang 1989)

**Sources**: [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Xu 1998](https://doi.org/10.1007/978-94-015-9097-6), *Introduction to Vertex Operator Superalgebras and Their Modules*; [Schwimmer & Seiberg 1987](https://doi.org/10.1016/0370-2693(87)90566-1), *Comments on the N = 2,3,4 superconformal algebras in two dimensions*; [Boucher, Friedan & Kent 1986](https://doi.org/10.1016/0370-2693(86)90260-1), *Determinant formulae and unitarity for the N = 2 superconformal algebras in two dimensions*; [Eguchi, Ooguri, Taormina & Yang 1989](https://doi.org/10.1016/0550-3213(89)90454-9), *Superconformal algebras and string compactification on manifolds with SU(n) holonomy*


### The Neveu–Schwarz Super-Virasoro Algebra

`PaperLib.Algebra.Virasoro.NeveuSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/NeveuSchwarz.lean) · 64 public theorems · 17 definitions · 1,286 lines

Constructs the Neveu–Schwarz (antiperiodic) super-Virasoro carrier `LieAlgebra.Virasoro.NeveuSchwarz` over any commutative ring `K`, its canonical `ZMod 2`-grading, and its three-parameter family of superbrackets `deformedNSBracket K αL κL κC` over any `ℚ`-algebra `K`, proving the sharp graded Jacobi criterion `κC = 2 * αL * κL`, the canonical Friedan–Martinec–Shenker `LieSuperalgebra` instance, and closure of the 5-dimensional centerless `osp(1|2)` graded subalgebra.

**Main declarations**

- `LieAlgebra.Virasoro.NeveuSchwarz`, `nsL`, `nsG`, `nsC`, `neveuSchwarzGrading`, `instDecompositionNeveuSchwarzGrading`, `linearMap_ext_ns`: Neveu–Schwarz superspace carrier, generators, `ZMod 2`-grading, and linear-map extensionality.
- `LieAlgebra.Virasoro.halfIntVal`, `nsLGWeight`, `nsGModeCocycle`, `deformedNSBracket`, `deformedNSBracket_mem_grading`, `deformedNSBracket_skew`, `deformedNSBracket_jacobi_nsL_nsG_nsG`, `deformedNSBracket_jacobi_iff`, `lieSuperalgebraOfJacobi`, `instLieSuperalgebraNeveuSchwarz`, `osp12Submodule`, `deformedNSBracket_mem_osp12Submodule`: three-parameter superbracket, sharp graded Jacobi theorem (`κC = 2 * αL * κL`), canonical Lie superalgebra instance, and `osp(1|2)` subalgebra.

**Literature-linked results**

- *theorem, exact match* — Graded skew-symmetry and sharp graded Jacobi characterization `κC = 2 * αL * κL` for `deformedNSBracket`, specialization to the Friedan–Martinec–Shenker `N = 1` Neveu–Schwarz Lie superalgebra, and bracket closure of the global `osp(1|2)` subalgebra `{L_{-1}, L_0, L_1, G_{-1/2}, G_{1/2}}`. (64 declarations; Friedan, Martinec & Shenker 1986; Goddard, Kent & Olive 1986)

**Sources**: [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Friedan, Martinec & Shenker 1986](https://doi.org/10.1016/0550-3213(86)90356-1), *Conformal invariance, supersymmetry and string theory*; [Goddard, Kent & Olive 1986](https://doi.org/10.1007/bf01464283), *Unitary representations of the Virasoro and super-Virasoro algebras*


### Primary Vectors, Descendants, and Level-One Singular Vectors for the Virasoro Algebra

`PaperLib.Algebra.Virasoro.Primary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/Primary.lean) · 71 public theorems · 13 definitions · 800 lines

Develops conformal weight vectors, quasi-primary vectors, primary (highest-weight) vectors, and creation-mode descendant operators for arbitrary modules over `LieAlgebra.Virasoro K` (`K` any commutative `ℚ`-algebra), proves the two-generator criterion (`L_1` and `L_2` suffice for primarity) and Kac's level-one singular-vector theorem at conformal weight `h = 0` together with its sharpness for `h • v ≠ 0`, bridges conformal vectors in formal vertex algebras to `LieAlgebra.Virasoro` representations, and constructs Virasoro Verma modules `M(c₀, h₀)` as non-degenerate witnesses. All results hold under standard Lean axioms.

**Main declarations**

- `LieAlgebra.Virasoro.lie_L_of_add_ne_zero`, `LieAlgebra.Virasoro.lie_L_neg`, `LieAlgebra.Virasoro.lie_L_zero_L`, `LieAlgebra.Virasoro.lie_L_c`, `LieAlgebra.Virasoro.lie_c_L`: physics-generator commutation identities.
- `LieAlgebra.Virasoro.HasWeight`, `LieAlgebra.Virasoro.IsQuasiPrimary`, `LieAlgebra.Virasoro.IsPrimary`, `LieAlgebra.Virasoro.weightSubmodule`, `LieAlgebra.Virasoro.quasiPrimarySubmodule`, `LieAlgebra.Virasoro.primarySubmodule`: conformal weight, quasi-primary, and primary vectors and their `K`-submodules.
- `LieAlgebra.Virasoro.isPrimary_iff_one_two`, `LieAlgebra.Virasoro.isPrimary_iff_posSubalgebra`: reduction of primarity to `L_1` and `L_2` and equivalence with annihilation by `posSubalgebra K`.
- `LieAlgebra.Virasoro.descendant`, `LieAlgebra.Virasoro.HasWeight.lie_L`, `LieAlgebra.Virasoro.HasWeight.descendant`: creation-mode descendant operators `L_{-m₁} ⋯ L_{-mᵣ}` and conformal weight shift.
- `LieAlgebra.Virasoro.lie_L_lie_L_neg_one`, `LieAlgebra.Virasoro.IsPrimary.lie_L_one_neg_one`, `LieAlgebra.Virasoro.IsPrimary.lie_L_ge_two_neg_one`, `LieAlgebra.Virasoro.IsPrimary.lie_L_neg_one_of_zero`, `LieAlgebra.Virasoro.IsPrimary.descendant_singleton_one_of_zero`, `LieAlgebra.Virasoro.IsPrimary.not_isPrimary_lie_L_neg_one`, `LieAlgebra.Virasoro.IsPrimary.not_isPrimary_lie_L_neg_one_of_ne_zero`: Kac level-one singular vector theorem at weight `h = 0` and sharpness.
- `LieAlgebra.Virasoro.conformalAction`, `LieAlgebra.Virasoro.conformalAction_lie`, `LieAlgebra.Virasoro.ConformalVertexModule`, `LieAlgebra.Virasoro.isPrimary_translation_of_zero`, `LieAlgebra.Virasoro.isPrimary_intermediateSeries_v_zero`, `LieAlgebra.Virasoro.borelLinearForm`, `LieAlgebra.Virasoro.vermaIdeal`, `LieAlgebra.Virasoro.VermaModule`, `LieAlgebra.Virasoro.vermaVacuum`: conformal vertex algebra bridge, intermediate-series witness, and Virasoro Verma module witnesses.

**Literature-linked results**

- *theorem, exact match* — Two-generator primarity criterion (`L_1 v = 0 ∧ L_2 v = 0 ↔ Vir_+ · v = 0`), descendant weight shifts, Kac's level-1 singular-vector theorem (`L_{-1} v` is primary of weight `1` iff `h = 0`, with sharpness in Verma modules for `h ≠ 0`), and VOA-to-Virasoro module functoriality. (71 declarations; Kac, Raina & Rozhkovskaya 2013; Iohara & Koga 2010; Feigin & Fuchs 1984; Belavin, Polyakov & Zamolodchikov 1984)

**Sources**: [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Belavin, Polyakov & Zamolodchikov 1984](https://doi.org/10.1016/0550-3213(84)90052-x), *Infinite conformal symmetry in two-dimensional quantum field theory*; [Feigin & Fuchs 1984](https://doi.org/10.1007/bfb0099939), *Verma modules over the Virasoro algebra*


### Unitary Minimal Model Modular Fusion Rings

`PaperLib.Algebra.Virasoro.UnitaryFusionRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Virasoro/UnitaryFusionRing.lean) · 11 public theorems · 9 definitions · 1,211 lines

Constructs the modular Verlinde fusion ring `unitaryMinimalFusionRing p hp` of the unitary BPZ minimal model `M(p, p + 1)` (`p ≥ 3`) on `KacLabel p (p + 1)`, proves the truncated `su(2)` fusion rule for the fundamental generator `|1, 2|`, and proves the fusion-ring / `S`-matrix / quantum-dimension isomorphism between the tricritical Ising model `M(4, 5)` and `M(3, 4) ⊠ Fib`.

**Main declarations**

- `LieAlgebra.Virasoro.MinimalModel.unitaryMinimalFusionRing`: modular Verlinde fusion ring of `M(p, p + 1)` (`p ≥ 3`) realized as the even-parity sector of `sl2ModularFusionRing (p - 2) ⊠ (sl2ModularFusionRing (p - 1)).rev`.
- `LieAlgebra.Virasoro.MinimalModel.unitaryMinimalFusionRing_unit`: unit is `|1, 1|`.
- `LieAlgebra.Virasoro.MinimalModel.unitaryMinimalFusionRing_twist_eq_exp`: twists equal `exp(2 π i h_a)`.
- `LieAlgebra.Virasoro.MinimalModel.unitaryMinimalFusionRing_sMatrix_eq`: `S`-matrix agrees with normalized BPZ `S`-matrix `sMatrix a b / sMatrix |1, 1| |1, 1|`.
- `LieAlgebra.Virasoro.MinimalModel.unitaryMinimalFusionRing_fusion_one_two_one`: truncated Chebyshev fusion rule `|1, 2| ⊗ |1, s| = |1, s - 1| ⊕ |1, s + 1|`.
- `LieAlgebra.Virasoro.MinimalModel.fourEquivIsingProdFib`, `LieAlgebra.Virasoro.MinimalModel.unitaryMinimalFusionRing_four_equiv_ising_deligneProd_fib`: explicit fusion-ring, quantum-dimension, and `S`-matrix isomorphism between `M(4, 5)` and `M(3, 4) ⊠ Fib`.

**Literature-linked results**

- *theorem, close match* — Agreement of twists `exp(2π i h_a)` and normalized BPZ modular `S`-matrices on `unitaryMinimalFusionRing`, truncated `su(2)` Chebyshev fusion rule `|1, 2| ⊗ |1, s| = |1, s - 1| ⊕ |1, s + 1|`, and modular fusion-ring isomorphism `M(4, 5) ≃ M(3, 4) ⊠ Fib` between tricritical Ising and Ising-times-Fibonacci. (11 declarations; Verlinde 1988; Moore & Seiberg 1989; Belavin, Polyakov & Zamolodchikov 1984; Goddard, Kent & Olive 1986)

**Sources**: [Di Francesco, Mathieu & Sénéchal 1997](https://doi.org/10.1007/978-1-4612-2256-9), *Conformal Field Theory*; [Bakalov & Kirillov 2001](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*; [Verlinde 1988](https://doi.org/10.1016/0550-3213(88)90603-7), *Fusion rules and modular transformations in 2D conformal field theory*; [Moore & Seiberg 1989](https://doi.org/10.1007/bf01238857), *Classical and quantum conformal field theory*; [Belavin, Polyakov & Zamolodchikov 1984](https://doi.org/10.1016/0550-3213(84)90052-x), *Infinite conformal symmetry in two-dimensional quantum field theory*; [Goddard, Kent & Olive 1986](https://doi.org/10.1007/bf01464283), *Unitary representations of the Virasoro and super-Virasoro algebras*


