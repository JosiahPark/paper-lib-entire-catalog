# Poisson

Area `PaperLib.Geometry.Poisson` of DeepMind's PaperLib: 8 modules, 424 public theorems, 114 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DelzantSimplexBridge` | 52 | Delzant Moment Map, Toric Action-Angle Simplex, and Poisson-Commuting Bridge |
| `DiracStructure/Linear` | 39 | Linear Dirac Structures |
| `DiracStructure/Manifold` | 45 | Modulated and Unported Dirac Structures on Smooth Manifolds |
| `Metriplectic/Basic` | 104 | Algebraic Symmetric Biderivations, Metriplectic 4-Brackets, and Thermodynamic Laws |
| `Metriplectic/EuclideanOneJet` | 14 | Euclidean Specialization and Dissipative Witness for One-Jet Metriplectic Systems |
| `Metriplectic/FiberDerivative` | 60 | Vector Bundle Fiber Derivatives, Vertical Lifts, and the Cotangent Fiber Metric Pairing |
| `Metriplectic/OneJet` | 69 | One-Jet Metriplectic Structures and Thermodynamic Consistency |
| `PoissonBracket/PoissonAlgebraDarboux` | 41 | Commutative Poisson Algebras, Lie--Poisson Duals, and Constant-Rank Darboux Normal Forms |

### Delzant Moment Map, Toric Action-Angle Simplex, and Poisson-Commuting Bridge

`PaperLib.Geometry.Poisson.DelzantSimplexBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Poisson/DelzantSimplexBridge.lean) · 52 public theorems · 9 definitions · 1,143 lines

Flags: 1 formalization caveat

This module connects the Delzant symplectic toric construction (`TauCeti.Toric`) with the open toric action-angle simplex (`Symplectic.openToricActionSimplex`), the planar half-plane spinor coordinate map (`Symplectic.halfPlaneSpinorMap`), and the canonical Poisson bracket (`TauCeti.SymplecticForm.poissonBracket`) on standard symplectic space `EuclideanSpace ℝ ι × EuclideanSpace ℝ ι`, all proved under standard Lean axioms.

**Main declarations**

- **Standard Delzant $n$-simplex ($\mathbb{C}P^n$)**: `stdSimplexLattice`, `stdSimplexNormals`, `stdSimplexConsts`, `isIntegralLattice_stdSimplexLattice`, `mem_facetPolyhedron_stdSimplex_iff`, `mem_activeSet_stdSimplex_none_iff`, `mem_activeSet_stdSimplex_some_iff`, `isBounded_facetPolyhedron_stdSimplex`, `isSmoothVertex_stdSimplex_of_extremePoints`, `standardSimplex_isDelzant_projectiveSpace`, `surjective_linearCombination_stdSimplex`, `mem_ker_linearCombination_stdSimplex_iff`, `mem_delzantLevel_stdSimplex_iff`, `delzantLevel_stdSimplex_isManifold`, `contMDiff_coe_delzantLevel_stdSimplex`.
- **Action-angle embedding into the Delzant quotient**: `stdSimplexActionAngleLift`, `stdSimplexActionAngleMap`, `reducedMomentMap_openSimplex_actionAngle`, `injOn_stdSimplexActionAngleMap`, `exists_starFold_delzantSimplex_embedding`.
- **Half-plane spinor and Delzant moment norm-squared bridge**: `halfPlaneSpinor_delzantMoment_normSq`, `halfPlaneSpinor_reducedMomentMap_mk`, `halfPlaneSpinor_openSimplex_mem`, `halfPlaneSpinor_starFold_delzantMoment_bound`.
- **Poisson-commuting action-angle and Delzant moment invariants**: `actionCoord`, `angleCoord`, `toricActionObs`, `toricSpinorAngleObs`, `hamiltonianVectorField_actionCoord`, `hamiltonianVectorField_angleCoord`, `hamiltonianVectorField_toricActionObs`, `poissonBracket_actionCoord_actionCoord`, `poissonBracket_angleCoord_angleCoord`, `poissonBracket_actionCoord_angleCoord`, `poissonBracket_delzantMomentMap`, `poissonBracket_toricActionObs_toricActionObs`, `poissonBracket_toricActionObs_toricSpinorAngleObs`, `actionAngle_toricCoord_poissonCommute`.

**Sources**: [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*; [Guillemin 1994](https://doi.org/10.4310/jdg/1214455538), *Kaehler structures on toric varieties*


### Linear Dirac Structures

`PaperLib.Geometry.Poisson.DiracStructure.Linear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Poisson/DiracStructure/Linear.lean) · 39 public theorems · 20 definitions · 624 lines

Pointwise (linear) theory of Dirac structures on a real vector space `V` (Courant 1990; Courant--Weinstein 1988; Gualtieri 2011), built on `PaperLib.generalizedPairing` and `PaperLib.linearBFieldGauge` from `PaperLib.Geometry.Complex.GeneralizedComplex.Linear`.

**Main definitions**

- `PaperLib.DiracGeometry.IsLinearIsotropic`: linearly isotropic (power-conserving) subspaces of `V × Module.Dual ℝ V`.
- `PaperLib.DiracGeometry.IsLinearDiracStructure`: predicate for linearly isotropic subspaces of maximal dimension `Module.finrank ℝ V`.
- `PaperLib.DiracGeometry.LinearDiracStructure`: bundled linear Dirac structure with constructions `ofSubmodule`, `ofSkewDual`, `ofSkewPrimal`, `ofAltBilinForm`, `bFieldTransform`, `ofContinuousSkewDual`, and `ofContinuousSkewPrimal`.
- `PaperLib.DiracGeometry.strongDualEquivDual`: canonical linear equivalence between `StrongDual ℝ V` and `Module.Dual ℝ V` in finite dimension.
- Standard `EuclideanSpace ℝ (Fin 2)` examples: `PaperLib.DiracGeometry.stdSymplecticBilinFin2`, `PaperLib.DiracGeometry.stdSymplecticDiracFin2`, `PaperLib.DiracGeometry.stdSymplecticOpFin2`, `PaperLib.DiracGeometry.stdSymplecticContinuousDiracFin2`, `PaperLib.DiracGeometry.stdPoissonOpFin2`, `PaperLib.DiracGeometry.stdPoissonDiracFin2`.

**Main results**

- `PaperLib.DiracGeometry.isLinearIsotropic_iff_generalizedPairing`, `PaperLib.DiracGeometry.isLinearIsotropic_iff_le_orthogonal`, `PaperLib.DiracGeometry.finrank_le_of_isLinearIsotropic`: polarization and dimension bound for linearly isotropic subspaces.
- `PaperLib.DiracGeometry.isLinearDiracStructure_iff_eq_orthogonal`, `PaperLib.DiracGeometry.LinearDiracStructure.eq_orthogonal`, `PaperLib.DiracGeometry.LinearDiracStructure.pairing_eq_zero`: maximal-isotropy characterization.
- `PaperLib.DiracGeometry.LinearDiracStructure.bFieldTransform_zero`, `PaperLib.DiracGeometry.LinearDiracStructure.bFieldTransform_bFieldTransform`, `PaperLib.DiracGeometry.LinearDiracStructure.bFieldTransform_ofAltBilinForm`: $B$-field gauge group action on linear Dirac structures.
- `PaperLib.DiracGeometry.not_isLinearDiracStructure_bot`, `PaperLib.DiracGeometry.not_isLinearDiracStructure_oneDimIsotropic`, `PaperLib.DiracGeometry.not_isLinearDiracStructure_nonIsotropic`: sharpness non-examples on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Courant 1990](https://doi.org/10.1090/s0002-9947-1990-0998124-1), *Dirac Manifolds*; [Gualtieri 2011](https://doi.org/10.4007/annals.2011.174.1.3), *Generalized complex geometry*


### Modulated and Unported Dirac Structures on Smooth Manifolds

`PaperLib.Geometry.Poisson.DiracStructure.Manifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Poisson/DiracStructure/Manifold.lean) · 45 public theorems · 28 definitions · 934 lines

Manifold-level theory of modulated and unported Dirac structures (Courant 1990; Courant--Weinstein 1988; van der Schaft--Jeltsema 2014), built on `PaperLib.DiracGeometry.LinearDiracStructure` and `PaperLib.DiracGeometry.IsLinearDiracStructure` from `PaperLib.Geometry.Poisson.DiracStructure.Linear`.

**Main definitions**

- `PaperLib.DiracGeometry.continuousDualEquivDual`, `PaperLib.DiracGeometry.LinearDiracStructure.ofTVSSkewDual`, `PaperLib.DiracGeometry.LinearDiracStructure.ofTVSSkewPrimal`, `PaperLib.DiracGeometry.LinearDiracStructure.prodPUnit`.
- `PaperLib.DiracGeometry.IsModulatedDiracStructure`, `PaperLib.DiracGeometry.ModulatedDiracStructure` (`atPoint`, `ofSubmoduleFamily`, `ofContinuousSkewDual`, `ofContinuousSkewPrimal`, `ofAltBilinForm`, `bFieldTransform`).
- `PaperLib.DiracGeometry.IsDiracStructure`, `PaperLib.DiracGeometry.DiracStructure` (`atPoint`, `ofSubmoduleFamily`, `toModulatedDiracStructure`, `ofContinuousSkewDual`, `ofContinuousSkewPrimal`, `ofAltBilinForm`, `ofSmoothTwoForm`, `bFieldTransform`).
- `PaperLib.DiracGeometry.prodDualContinuousEquiv`: split duality equivalence for products of topological vector spaces.
- Circle constructions on `AddCircle p`: `PaperLib.DiracGeometry.circleTangentEquiv`, `PaperLib.DiracGeometry.addCircleModulatedSkewOp`, `PaperLib.DiracGeometry.addCircleModulatedDirac`, `PaperLib.DiracGeometry.addCircleTangentDirac`, `PaperLib.DiracGeometry.addCircleCotangentDirac`.

**Main results**

- `PaperLib.DiracGeometry.ModulatedDiracStructure.power_conserving`, `PaperLib.DiracGeometry.ModulatedDiracStructure.pairing_eq_zero`, `PaperLib.DiracGeometry.ModulatedDiracStructure.bFieldTransform_bFieldTransform`.
- `PaperLib.DiracGeometry.DiracStructure.power_conserving`, `PaperLib.DiracGeometry.DiracStructure.pairing_eq_zero`, `PaperLib.DiracGeometry.DiracStructure.bFieldTransform_bFieldTransform`.
- `PaperLib.DiracGeometry.hasDerivWithinAt_comp_curve_of_modulatedDirac_within`, `PaperLib.DiracGeometry.hasDerivWithinAt_comp_curve_of_modulatedDirac`, `PaperLib.DiracGeometry.hasDerivWithinAt_comp_curve_of_dirac`: curve power-balance and energy conservation identities.
- `PaperLib.DiracGeometry.isModulatedDiracStructure_addCircleModulatedDirac`.

**Sources**: [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Courant 1990](https://doi.org/10.1090/s0002-9947-1990-0998124-1), *Dirac Manifolds*; [van der Schaft & Maschke 2013](https://doi.org/10.1137/110840091), *Port-Hamiltonian Systems on Graphs*; [Gualtieri 2011](https://doi.org/10.4007/annals.2011.174.1.3), *Generalized complex geometry*


### Algebraic Symmetric Biderivations, Metriplectic 4-Brackets, and Thermodynamic Laws

`PaperLib.Geometry.Poisson.Metriplectic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Poisson/Metriplectic/Basic.lean) · 104 public theorems · 17 definitions · 1,451 lines

This module develops the foundational algebraic and manifold-level theory of metriplectic brackets and metriplectic dynamical systems:

1. **Algebraic symmetric biderivations**: `PaperLib.Metriplectic.IsSymmBiderivation` over any commutative `R`-algebra `P`, with right/left Leibniz rules, vanishing on scalars, rank-one and symmetric rank-two constructors `PaperLib.Metriplectic.lineMulBiderivation` and `PaperLib.Metriplectic.symmMulBiderivation`, and closure under `0`, `+`, `-`, and `R`- and `P`-scalar multiplication.
2. **Algebraic metriplectic 4-brackets**: `PaperLib.Metriplectic.IsMetriplecticFourBracket` capturing the curvature-type algebraic symmetries (antisymmetry in each pair, pair exchange, first Bianchi identity) together with the first-slot Leibniz rule; axiom redundancy theorems showing that `(antisymm_first, swap_pairs, bianchi, leibniz_first)` implies the full axioms over any commutative ring while `(antisymm_first, antisymm_second, bianchi, leibniz_first)` implies the full axioms under `[Module ℚ R]` or `[Invertible (2 : R)]`; characteristic-free diagonal vanishing `M₄ f f g n = 0`; and `PaperLib.Metriplectic.IsNonnegMetriplecticFourBracket`.
3. **Covariant Kulkarni–Nomizu product of biderivations**: `PaperLib.Metriplectic.kulkarniNomizuBiderivation`, its metriplectic 4-bracket theorem from symmetric biderivations, pointwise comparison with `LinearMap.BilinForm.kulkarniNomizu`, general nonnegativity under positive semidefiniteness and Cauchy–Schwarz, and 3-dimensional Euclidean sharpness witnesses separating symmetrized nonnegativity (`+83 > 0`) from the unsymmetrized cross-pairing (`-35 < 0`) and indefinite factors (`-2 < 0`).
4. **Smooth metriplectic vector fields and thermodynamic laws**: `PaperLib.Metriplectic.metriplecticDerivation`, `PaperLib.Metriplectic.metriplecticVectorField`, the First Law (energy conservation along integral curves), the Second Law (monotone entropy production for Casimirs along integral curves), and an explicit nondegenerate Euclidean 3-space metriplectic flow witness.

**Main declarations**

- `PaperLib.Metriplectic.IsSymmBiderivation`, `PaperLib.Metriplectic.isSymmBiderivation_iff`, `PaperLib.Metriplectic.lineMulBiderivation`, `PaperLib.Metriplectic.isSymmBiderivation_lineMulBiderivation`, `PaperLib.Metriplectic.symmMulBiderivation`, `PaperLib.Metriplectic.isSymmBiderivation_symmMulBiderivation`.
- `PaperLib.Metriplectic.IsMetriplecticFourBracket`, `PaperLib.Metriplectic.isMetriplecticFourBracket_iff`, `PaperLib.Metriplectic.isMetriplecticFourBracket_of_antisymm_first_swap_pairs`, `PaperLib.Metriplectic.isMetriplecticFourBracket_of_antisymm_first_antisymm_second`, `PaperLib.Metriplectic.IsNonnegMetriplecticFourBracket`, `PaperLib.Metriplectic.IsPointwiseNonnegMetriplecticFourBracket`.
- `PaperLib.Metriplectic.kulkarniNomizuBiderivation`, `PaperLib.Metriplectic.kulkarniNomizuBiderivation_comm`, `PaperLib.Metriplectic.IsSymmBiderivation.isMetriplecticFourBracket_kulkarniNomizuBiderivation`, `PaperLib.Metriplectic.BilinForm.kulkarniNomizu_eq_neg_biderivationForm`, `PaperLib.Metriplectic.IsSymmBiderivation` `.isNonnegMetriplecticFourBracket_kulkarniNomizuBiderivation_self`, `PaperLib.Metriplectic.IsSymmBiderivation` `.isNonnegMetriplecticFourBracket_kulkarniNomizuBiderivation`, `PaperLib.Metriplectic.IsSymmBiderivation.isPointwiseNonneg_kulkarniNomizuBiderivation` (and `.nonneg`).
- `PaperLib.Metriplectic.metriplecticDerivation`, `PaperLib.Metriplectic.metriplecticVectorField`, `PaperLib.Metriplectic.mvfderiv_metriplecticVectorField`, `PaperLib.Metriplectic.mvfderiv_self_metriplecticVectorField`, `PaperLib.Metriplectic.apply_eq_of_isMIntegralCurveOn_metriplecticVectorField`, `PaperLib.Metriplectic.mvfderiv_casimir_metriplecticVectorField`, `PaperLib.Metriplectic.monotoneOn_casimir_of_isMIntegralCurveOn_metriplecticVectorField`.
- `PaperLib.Metriplectic.Euclidean.coordDeriv3`, `PaperLib.Metriplectic.Euclidean.coordFun3`, `PaperLib.Metriplectic.Euclidean.coordDeriv3_coordFun3`, `PaperLib.Metriplectic.Euclidean.coordDeriv3_coordFun3_apply`, `PaperLib.Metriplectic.Euclidean.sharpWitnessBiderivA`, `PaperLib.Metriplectic.Euclidean.sharpWitnessBiderivB`, `PaperLib.Metriplectic.Euclidean.kulkarniNomizuBiderivation_sharpWitness_apply`, `PaperLib.Metriplectic.Euclidean.unsymmetrizedCross_sharpWitness_lt_zero`, `PaperLib.Metriplectic.Euclidean.exists_isMetriplecticFourBracket_not_isNonneg`, `PaperLib.Metriplectic.Euclidean.darbouxMetriplecticVectorField`.

**Sources**: [Öttinger 2005](https://doi.org/10.1002/0471727903), *Beyond Equilibrium Thermodynamics*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Morrison 1986](https://doi.org/10.1016/0167-2789(86)90209-5), *A paradigm for joined Hamiltonian and dissipative systems*; [Grmela 1984](https://doi.org/10.1016/0375-9601(84)90297-4), *Bracket formulation of dissipative fluid mechanics equations*; [Guha 2006](https://doi.org/10.1016/j.jmaa.2006.02.023), *Metriplectic structure, Leibniz dynamics and dissipative systems*


### Euclidean Specialization and Dissipative Witness for One-Jet Metriplectic Systems

`PaperLib.Geometry.Poisson.Metriplectic.EuclideanOneJet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Poisson/Metriplectic/EuclideanOneJet.lean) · 14 public theorems · 6 definitions · 831 lines

On `J¹(EuclideanSpace ℝ (Fin n)) = CotangentBundle 𝓘(ℝ, EuclideanSpace ℝ (Fin n))` `(EuclideanSpace ℝ (Fin n)) × ℝ`, this module specializes the canonical one-jet metriplectic equations of `PaperLib.Geometry.Poisson.Metriplectic.OneJet` to canonical Euclidean coordinates `(q^i, p_k, z)` and exhibits a concrete nontrivial dissipative witness on `Fin 1` with Hamiltonian `H(q, p, z) = p^2 / 2 + z`:

1. **Euclidean coordinate equations**: `PaperLib.Metriplectic.Euclidean.oneJetCoordQ`, `PaperLib.Metriplectic.Euclidean.oneJetCoordP`, `PaperLib.Metriplectic.Euclidean.oneJetDualCovector`, `PaperLib.Metriplectic.Euclidean.oneJetBaseShift`, and the equations of motion `PaperLib.Metriplectic.Euclidean.mvfderiv_oneJetCoordQ_oneJetMetriplecticVectorField`, `PaperLib.Metriplectic.Euclidean.mvfderiv_oneJetCoordP_oneJetMetriplecticVectorField`, and `PaperLib.Metriplectic.Euclidean.mvfderiv_oneJetCoordZ_oneJetMetriplecticVectorField_euclidean`.
2. **Concrete `Fin 1` dissipative witness**: `PaperLib.Metriplectic.Euclidean.oneJetDissipativeHamiltonian`, `PaperLib.Metriplectic.Euclidean.oneJetDissipativeCurve` (`γ(t) = (1 - e^{-t}, e^{-t}, (1 - e^{-2t}) / 2)`), and `PaperLib.Metriplectic.Euclidean.exists_nontrivial_oneJetMetriplecticVectorField`.

**Public declarations** (extracted from source; the module docstring lists none)

`oneJetCoordQ`, `oneJetCoordQ_apply`, `oneJetCoordP`, `oneJetCoordP_apply`, `oneJetDualCovector`, `oneJetDualCovector_apply`, `oneJetBaseShift`, `oneJetBaseShift_def`, `oneJetBaseShift_proj`, `oneJetBaseShift_zero`, `oneJetCoordP_oneJetBaseShift`, `mvfderiv_oneJetCoordQ_oneJetMetriplecticVectorField`, `mvfderiv_oneJetCoordP_oneJetMetriplecticVectorField`, `mvfderiv_oneJetCoordZ_oneJetMetriplecticVectorField_euclidean`, `oneJetDissipativeHamiltonian`, `oneJetDissipativeHamiltonian_def`, `oneJetDissipativeHamiltonian_apply`, `oneJetDissipativeCurve`, `oneJetDissipativeCurve_def`, `exists_nontrivial_oneJetMetriplecticVectorField`

**Sources**: [Öttinger 2005](https://doi.org/10.1002/0471727903), *Beyond Equilibrium Thermodynamics*; [Saunders 1989](https://doi.org/10.1017/cbo9780511526411), *The Geometry of Jet Bundles*; [Morrison 1986](https://doi.org/10.1016/0167-2789(86)90209-5), *A paradigm for joined Hamiltonian and dissipative systems*; [Grmela 1985](https://doi.org/10.1016/0375-9601(85)90797-2), *Bracket formulation of dissipative time evolution equations*; [Guha 2006](https://doi.org/10.1016/j.jmaa.2006.02.023), *Metriplectic structure, Leibniz dynamics and dissipative systems*


### Vector Bundle Fiber Derivatives, Vertical Lifts, and the Cotangent Fiber Metric Pairing

`PaperLib.Geometry.Poisson.Metriplectic.FiberDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Poisson/Metriplectic/FiberDerivative.lean) · 60 public theorems · 5 definitions · 1,106 lines

On the total space `TotalSpace F V` of a real vector bundle `V → B`, restricting a function `f` to the fiber over `z.proj` defines its **fiber derivative** `PaperLib.Metriplectic.fiberDeriv f z` as a continuous linear functional on `V z.proj`, without needing a choice of norm on the fibers `V b`. Dually, every fiber vector `η : V z.proj` embeds into `TangentSpace (IB.prod 𝓘(ℝ, F)) z` via `PaperLib.Metriplectic.verticalLift z η`, yielding `mvfderiv (IB.prod 𝓘(ℝ, F)) f z (verticalLift z η) = fiberDeriv f z η` and vanishing projection differential.

**Main declarations**

- `PaperLib.Metriplectic.fiberDeriv`, `PaperLib.Metriplectic.fiberDeriv_def`, `PaperLib.Metriplectic.fiberDeriv_eq_fderiv`, `PaperLib.Metriplectic.fiberDeriv_apply_eq_deriv`, `PaperLib.Metriplectic.fiberDeriv_const`, `PaperLib.Metriplectic.fiberDeriv_comp_proj`, `PaperLib.Metriplectic.fiberDeriv_add`, `PaperLib.Metriplectic.fiberDeriv_const_smul`, `PaperLib.Metriplectic.fiberDeriv_mul`, `PaperLib.Metriplectic.contMDiff_fiberDeriv`.
- `PaperLib.Metriplectic.verticalLift`, `PaperLib.Metriplectic.verticalLift_apply`, `PaperLib.Metriplectic.hasMFDerivAt_totalSpaceMk_add_smul_eq_verticalLift`, `PaperLib.Metriplectic.mvfderiv_verticalLift_eq_fiberDeriv`, `PaperLib.Metriplectic.mfderiv_proj_verticalLift`, `PaperLib.Metriplectic.contMDiff_verticalLift_section`, `PaperLib.Metriplectic.contMDiff_verticalLift_comp`.
- `PaperLib.Metriplectic.fiberDerivVec`, `PaperLib.Metriplectic.apply_fiberDerivVec`, `PaperLib.Metriplectic.eq_fiberDerivVec_iff`, `PaperLib.Metriplectic.fiberDerivVec_const`, `PaperLib.Metriplectic.fiberDerivVec_comp_proj`, `PaperLib.Metriplectic.fiberDerivVec_add`, `PaperLib.Metriplectic.fiberDerivVec_const_smul`, `PaperLib.Metriplectic.fiberDerivVec_mul`, `PaperLib.Metriplectic.contMDiff_fiberDerivVec`.
- `PaperLib.Metriplectic.fiberMetricPairing`, `PaperLib.Metriplectic.fiberMetricPairing_def`, `PaperLib.Metriplectic.fiberMetricPairing_symm`, `PaperLib.Metriplectic.fiberMetricPairing_self_nonneg`, `PaperLib.Metriplectic.fiberMetricPairing_self_eq_zero_iff`, `PaperLib.Metriplectic.fiberMetricPairing_add_left`, `PaperLib.Metriplectic.fiberMetricPairing_add_right`, `PaperLib.Metriplectic.fiberMetricPairing_const_smul_left`, `PaperLib.Metriplectic.fiberMetricPairing_const_smul_right`, `PaperLib.Metriplectic.fiberMetricPairing_mul_left`, `PaperLib.Metriplectic.fiberMetricPairing_mul_right`, `PaperLib.Metriplectic.fiberMetricPairing_sq_le`, `PaperLib.Metriplectic.mvfderiv_verticalLift_innerSL_fiberDerivVec`, `PaperLib.Metriplectic.contMDiff_fiberDerivVec_innerSL`, `PaperLib.Metriplectic.contMDiff_fiberMetricPairing`.
- `PaperLib.Metriplectic.chartDualCovector`, `PaperLib.Metriplectic.fiberDerivVec_eq_sum_chartLocalFrame`, `PaperLib.Metriplectic.fiberMetricPairing_eq_chartGramMatrix`, `PaperLib.Metriplectic.fiberMetricPairing_euclidean`, `PaperLib.Metriplectic.fiberMetricPairing_euclidean_eq_sum_deriv`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Saunders 1989](https://doi.org/10.1017/cbo9780511526411), *The Geometry of Jet Bundles*; [Morrison 1986](https://doi.org/10.1016/0167-2789(86)90209-5), *A paradigm for joined Hamiltonian and dissipative systems*; [Guha 2006](https://doi.org/10.1016/j.jmaa.2006.02.023), *Metriplectic structure, Leibniz dynamics and dissipative systems*


### One-Jet Metriplectic Structures and Thermodynamic Consistency

`PaperLib.Geometry.Poisson.Metriplectic.OneJet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Poisson/Metriplectic/OneJet.lean) · 69 public theorems · 9 definitions · 1,217 lines

On the scalar one-jet bundle `J¹N = CotangentBundle I N × ℝ` of a smooth Riemannian manifold `(N, g)`, this module constructs the canonical coordinate-free metriplectic system whose entropy is the vertical contact coordinate `z`:

1. `PaperLib.Metriplectic.oneJetCoordZ` and `PaperLib.Metriplectic.oneJetSlice`.
2. `PaperLib.Metriplectic.oneJetVerticalVec`, `PaperLib.Metriplectic.reebVectorField_contactization_liouvilleForm`, and `PaperLib.Metriplectic.oneJetZDeriv`.
3. `PaperLib.Metriplectic.oneJetPoissonBracket`, `PaperLib.Metriplectic.isPoissonBracket_oneJetPoissonBracket`, and `PaperLib.Metriplectic.oneJetCoordZ_mem_poissonCenter`.
4. `PaperLib.Metriplectic.oneJetReebBideriv` (`∂_z ⊗ ∂_z`) and `PaperLib.Metriplectic.oneJetFiberMetricBideriv` (`σ_g`).
5. `PaperLib.Metriplectic.oneJetMetriplecticFourBracket` (`σ_g ⊙ μ`), `PaperLib.Metriplectic.oneJetMetriplecticVectorField`, the splitting `PaperLib.Metriplectic.oneJetMetriplecticVectorField_apply`, First and Second Laws along integral curves (including strict derivative positivity off `d^{fib} H = 0`), and general Darboux-chart equations of motion. (Euclidean `Fin n` specialization and the `Fin 1` witness live in `PaperLib.Geometry.Poisson.Metriplectic.EuclideanOneJet`.)

**Public declarations** (extracted from source; the module docstring lists none)

`oneJetCoordZ`, `oneJetCoordZ_def`, `oneJetCoordZ_apply`, `oneJetSlice`, `oneJetSlice_def`, `oneJetSlice_apply`, `oneJetSlice_oneJetCoordZ`, `oneJetSlice_add`, `oneJetSlice_neg`, `oneJetSlice_sub`, `oneJetSlice_const_smul`, `oneJetSlice_mul`, `oneJetSlice_algebraMap`, `oneJetSlice_comp_fst`, `oneJetVerticalVec`, `oneJetVerticalVec_def`, `oneJetVerticalVec_fst`, `oneJetVerticalVec_snd`, `contMDiff_oneJetVerticalVec`, `reebVectorField_contactization_liouvilleForm`, `oneJetZDeriv`, `oneJetZDeriv_def`, `oneJetZDeriv_apply_apply`, `oneJetZDeriv_apply_eq_deriv`, `oneJetZDeriv_oneJetCoordZ`, `oneJetZDeriv_comp_fst`, `contMDiff_oneJetPoissonBracket`, `oneJetPoissonBracket`, `oneJetPoissonBracket_def`, `oneJetPoissonBracket_apply`, `oneJetSlice_oneJetPoissonBracket`, `isPoissonBracket_oneJetPoissonBracket`, `oneJetCoordZ_mem_poissonCenter`, `oneJetReebBideriv`, `oneJetReebBideriv_def`, `oneJetReebBideriv_apply`, `isSymmBiderivation_oneJetReebBideriv`, `oneJetReebBideriv_self_nonneg`, `oneJetReebBideriv_sq_le`, `oneJetReebBideriv_oneJetCoordZ_left` …

**Sources**: [Saunders 1989](https://doi.org/10.1017/cbo9780511526411), *The Geometry of Jet Bundles*; [Öttinger 2005](https://doi.org/10.1002/0471727903), *Beyond Equilibrium Thermodynamics*; [Morrison 1986](https://doi.org/10.1016/0167-2789(86)90209-5), *A paradigm for joined Hamiltonian and dissipative systems*; [Grmela 1984](https://doi.org/10.1016/0375-9601(84)90297-4), *Bracket formulation of dissipative fluid mechanics equations*; [Guha 2006](https://doi.org/10.1016/j.jmaa.2006.02.023), *Metriplectic structure, Leibniz dynamics and dissipative systems*


### Commutative Poisson Algebras, Lie--Poisson Duals, and Constant-Rank Darboux Normal Forms

`PaperLib.Geometry.Poisson.PoissonBracket.PoissonAlgebraDarboux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Poisson/PoissonBracket/PoissonAlgebraDarboux.lean) · 41 public theorems · 20 definitions · 1,250 lines

This module develops foundational structures and theorems in Poisson geometry over commutative algebras, finite-dimensional Lie algebra duals, skew-symmetric bivectors, and constant-rank symplectic foliations:

1. **Commutative Poisson algebras, Hamiltonian derivations, and Casimir centers**: `PoissonAlgebra`, Poisson algebra morphisms (`PoissonAlgebra.Hom`), Poisson ideals and quotients, the Hamiltonian derivation map `hamiltonianDerivation : P →ₗ[R] Derivation R P P`, its Lie algebra homomorphism `hamiltonianDerivationLieHom : A.LieCarrier →ₗ⁅R⁆ Derivation R P P` induced by `[X_f, X_g] = X_{{f, g}}`, and the Casimir center subalgebra `casimirSubalgebra A` characterized by `f ∈ casimirSubalgebra A ↔ hamiltonianDerivation A f = 0`.
2. **Canonical Kirillov--Kostant--Souriau (Lie--Poisson) brackets on `𝔤*`**: the smooth Lie--Poisson algebra `liePoissonAlgebra L` on `C^∞(𝔤*, ℝ)`, the algebraic symmetric-algebra Lie--Poisson structure `symmetricLiePoissonAlgebra R L`, and `liePoissonBracket_dualLieAlgebra`, packaging pointwise equality with the Kirillov bilinear form, the Lie algebra embedding `L →ₗ⁅ℝ⁆ (liePoissonAlgebra L).LieCarrier` on linear coordinates, uniqueness on linear coordinates, characterization of central linear Casimirs, and nondegeneracy of the Kirillov--Kostant--Souriau symplectic form on `𝔤 / 𝔤^μ`.
3. **Skew-symmetric bivectors, characteristic foliation charts, and full-rank Darboux charts**: polynomial bivector Poisson algebras, algebraic block-Darboux decomposition of finite-dimensional alternating forms and skew-symmetric matrices into `fromBlocks (Matrix.J (Fin r) K) 0 0 0` via `TauCeti`'s symplectic basis theorem on a complement of the kernel, `regularPoisson_characteristicFoliation_chart` (even constant rank, pointwise cotangent block-Darboux basis, and Frobenius foliation chart flattening `characteristicDist` onto `W`), and `fullRank_poisson_darbouxChart` giving local Darboux charts in the full-rank symplectic case (`P.rankAt x₀ = Module.finrank ℝ E`).
4. **Non-degenerate positive and negative witnesses**: explicit constant-rank-`2` product Poisson manifold `ℝ² × ℝ` admitting nonconstant Casimirs (directly instantiating `regularPoisson_characteristicFoliation_chart`) vs. the non-regular `𝔰𝔬(3)*` Lie--Poisson manifold whose rank jumps between `0` and `2`.

**Public declarations** (extracted from source; the module docstring lists none)

`PoissonAlgebra`, `ofIsPoissonBracket`, `bracket_ofIsPoissonBracket`, `zero`, `zero_bracket`, `bracket_self`, `bracket_skew`, `bracket_jacobi`, `bracket_jacobi_leibniz`, `bracket_mul_right`, `bracket_mul_left`, `bracket_one_right`, `bracket_one_left`, `bracket_algebraMap_right`, `bracket_algebraMap_left`, `LieCarrier`, `lieCarrierEquiv`, `lieCarrierEquiv_lie`, `lie_lieCarrierEquiv_symm`, `Hom`, `map_bracket`, `Hom.id`, `Hom.id_apply`, `Hom.comp`, `Hom.comp_apply`, `Hom.toLieHom`, `IsPoissonIdeal`, `isPoissonIdeal_def`, `isPoissonIdeal_iff`, `quotient`, `quotient_bracket_mk`, `quotientMkHom`, `hamiltonianDerivation`, `hamiltonianDerivation_def`, `hamiltonianDerivation_apply`, `commutator_hamiltonianDerivation`, `hamiltonianDerivationLieHom`, `hamiltonianDerivationLieHom_apply`, `hamiltonianDerivation_lieHom`, `hamiltonianDerivation_bracket` …

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Weinstein 1983](https://doi.org/10.4310/jdg/1214437787), *The local structure of Poisson manifolds*


