# Hamiltonian Circle

Area `PaperLib.Geometry.HamiltonianCircle` of DeepMind's PaperLib: 8 modules, 326 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CartanAlgebra` | 59 | Graded Commutative Even Cartan Algebra |
| `CartanCohomology` | 54 | Cartan Model of Circle-Equivariant de Rham Cohomology |
| `FiberIntegration` | 32 | Fixed-Point Restriction, Equivariant Pullback, and Oriented Fiber Integration |
| `IsolatedLocalization` | 25 | Critical Hessian, Morse Perfection, and Isolated Localization for Hamiltonian Circle Actions |
| `IsotropyWeights` | 57 | Symplectic Circle Isotropy Weights, Uniqueness, and Fixed-Point Isolation |
| `MomentMap` | 77 | Hamiltonian Circle Moment Maps, Fixed-Point Criticality, and the Equivariant Symplectic Class |
| `TrivialAction` | 4 | Trivial-Action Cartan Decomposition and Standard Lean axioms Equivariant Formality |
| `Witnesses` | 18 | Base Cases and Hypothesis-Sharpness Witnesses for Hamiltonian Circle Actions |

### Graded Commutative Even Cartan Algebra

`PaperLib.Geometry.HamiltonianCircle.CartanAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HamiltonianCircle/CartanAlgebra.lean) · 59 public theorems · 16 definitions · 1,023 lines

Constructs the exterior Cauchy wedge product on Cartan equivariant cohomology and the graded commutative `ℝ[X]`-algebra $H^{\mathrm{even}}_{S^1,\mathrm{dR}}(M)$ of even-degree Cartan equivariant cohomology classes.

**Main declarations**

- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanWedge`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanConst`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanConstLinear`: bilinear cohomology wedge product and constant degree-zero classes.
- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanEvenSubmodule`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.CartanEvenPiece`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.CartanEvenEquivAlgebra`: even-degree submodule family, homogeneous pieces, and graded commutative `ℝ[X]`-algebra $H^{\mathrm{even}}_{S^1,\mathrm{dR}}(M)$.
- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanEvenOf`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanAlgebraU`: homogeneous even-degree embedding and degree-two Euler generator.

**Literature-linked results**

- *theorem, exact match* — Graded Leibniz rule, associativity, commutativity on even classes, and `ℝ[X]`-algebra axioms for the Cartan model. (59 declarations; Atiyah & Bott 1984; Guillemin, Sternberg & Brüning 1999)

**Sources**: [Guillemin, Sternberg & Brüning 1999](https://doi.org/10.1007/978-3-662-03992-2), *Supersymmetry and Equivariant de Rham Theory*; [Audin 2004](https://doi.org/10.1007/978-3-0348-7960-6), *Torus Actions on Symplectic Manifolds*; [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*


### Cartan Model of Circle-Equivariant de Rham Cohomology

`PaperLib.Geometry.HamiltonianCircle.CartanCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HamiltonianCircle/CartanCohomology.lean) · 54 public theorems · 21 definitions · 1,003 lines

Develops the Cartan cochain complex, square-zero differential, equivariant de Rham cohomology groups, Euler multiplication, fiber restriction, and contravariant equivariant pullback for smooth `Circle`-manifolds.

**Main declarations**

- `PaperLib.Geometry.Symplectic.HamiltonianCircle.circleIntegralGenerator`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.circleIntegralVectorField`, and `closedOneParameterSubgroup_circleIntegralGenerator`: period-$1$ Lie algebra generator $\xi_{\mathbb{Z}} = 2\pi \xi_{\mathrm{unit}}$ of `Circle` and its smooth fundamental vector field.
- `TauCeti.SmoothForm.lieDeriv_interior_self`, `TauCeti.SmoothForm.lieDeriv_wedge`: dimension-free Cartan calculus identities $\mathcal{L}_X(\iota_X \varphi) = \iota_X(\mathcal{L}_X \varphi)$ and Leibniz rule $\mathcal{L}_X(\varphi \wedge \psi) = (\mathcal{L}_X \varphi) \wedge \psi + \varphi \wedge (\mathcal{L}_X \psi)$.
- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanCochains`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanDiff`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanDiff_comp_cartanDiff`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanCocycles`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanCoboundaries`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanEquivCohomology`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanEquivCohomology.mk`: Cartan cochains, differential $d_{S^1}$ with $d_{S^1}^2 = 0$, and Cartan equivariant de Rham cohomology $H^k_{S^1,\mathrm{dR}}(M)$.
- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanMulU`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanFiberRestrict`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanMapCartanCohomology`: Euler multiplication $L_u$, fiber restriction $f^*$, and contravariant equivariant pullback.

**Literature-linked results**

- *theorem, exact match* — Square-zero identity `d_{S¹}² = 0` on invariant forms, contravariant functoriality, and fiber-restriction compatibility. (54 declarations; Atiyah & Bott 1984; Guillemin, Sternberg & Brüning 1999)

**Sources**: [Guillemin, Sternberg & Brüning 1999](https://doi.org/10.1007/978-3-662-03992-2), *Supersymmetry and Equivariant de Rham Theory*; [Audin 2004](https://doi.org/10.1007/978-3-0348-7960-6), *Torus Actions on Symplectic Manifolds*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*


### Fixed-Point Restriction, Equivariant Pullback, and Oriented Fiber Integration

`PaperLib.Geometry.HamiltonianCircle.FiberIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HamiltonianCircle/FiberIntegration.lean) · 32 public theorems · 13 definitions · 570 lines

Develops fixed-point `ℝ[X]`-algebra evaluation $r_p : H^{\mathrm{even}}_{S^1,\mathrm{dR}}(M) \to \mathbb{R}[X]$ at $p \in M^{S^1}$, contravariant `ℝ[X]`-algebra functoriality along smooth `Circle`-equivariant maps, oriented `ℝ[X]`-linear fiber integration $\pi_* : H^{\mathrm{even}}_{S^1,\mathrm{dR}}(M) \to \mathbb{R}[X]$ on compact Hausdorff boundaryless $2n$-manifolds, and its localized `RatFunc ℝ`-linear base-change extension.

**Main declarations**

- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanFixedPtEval`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanFixedPtRestrict`: fixed-point evaluation and `ℝ[X]`-algebra fixed-point restriction.
- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanEvenMap`: contravariant `ℝ[X]`-algebra pullback along smooth `Circle`-equivariant maps.
- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanFiberIntegralGen`, `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanFiberIntegral`: scalar top-component equivariant integrals on compact oriented boundaryless manifolds.
- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanFiberIntegralAlg`: oriented `ℝ[X]`-linear fiber integration on compact boundaryless $2n$-manifolds.
- `PaperLib.Geometry.Symplectic.HamiltonianCircle.cartanLocalizedFiberIntegral`: `RatFunc ℝ`-linear localized fiber integration on `RatFunc ℝ ⊗[ℝ[X]] CartanEvenEquivAlgebra I M`.

**Literature-linked results**

- *theorem, exact match* — `ℝ[X]`-algebra homomorphism laws, equivariant Stokes theorem, and projection formula for fiber integration. (32 declarations; Atiyah & Bott 1984; Guillemin, Sternberg & Brüning 1999)

**Sources**: [Guillemin, Sternberg & Brüning 1999](https://doi.org/10.1007/978-3-662-03992-2), *Supersymmetry and Equivariant de Rham Theory*; [Audin 2004](https://doi.org/10.1007/978-3-0348-7960-6), *Torus Actions on Symplectic Manifolds*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*


### Critical Hessian, Morse Perfection, and Isolated Localization for Hamiltonian Circle Actions

`PaperLib.Geometry.HamiltonianCircle.IsolatedLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HamiltonianCircle/IsolatedLocalization.lean) · 25 public theorems · 0 definitions · 835 lines

For a smooth ($C^\infty$) boundaryless manifold `M` equipped with a smooth `Circle`-action, a symplectic (or fiberwise nondegenerate) two-form `σ : SmoothTwoForm I M`, and a Hamiltonian circle moment map `μ : M → ℝ`, this module establishes the local Hessian/Morse-index formulas at fixed points and the global standard Lean axioms consequences when all fixed points are isolated:

1. **Critical Hessian and Morse index at fixed points**: at every $p \in M^{S^1}$, $$\mathrm{Hess}_p(\mu)(v, w) = -\sigma_p\bigl(L_p(\xi_{\mathbb{Z}}) v, w\bigr) = 2\pi \, \mathrm{circleIsotropyBilinForm}_p(v, w),$$ whose quadratic form in any equivariant Darboux basis `(b, w)` is $2\pi \sum_{j=0}^{n-1} w_j (v_{q_j}^2 + v_{p_j}^2)$. Consequently, the Morse index of `μ` at `p` is $2 \cdot \#\{j \mid w_j < 0\}$ (always even), and that of `-μ` is $2 \cdot \#\{j \mid 0 < w_j\}$.
2. **Morse perfection and Betti numbers for isolated fixed points**: when `M` is Hausdorff and $M^{S^1}$ carries the discrete topology (equivalently, all isotropy weights are nonzero), both `μ` and `-μ` are Morse functions; when `M` is also compact, the lacunary principle makes both `μ` and `-μ` perfect Morse functions over every division ring `k` of coefficients, yielding $b_{2i}(M; k) = \#\{p \in M^{S^1} \mid \mathrm{ind}_\mu(p) = 2i\}$, $b_{2i+1}(M; k) = 0$, and $b_{2(n-i)}(M; k) = b_{2i}(M; k)$ for $i \le n$.
3. **Isolated Atiyah–Bott–Berline–Vergne localization (under standard Lean axioms)**: on compact Hausdorff boundaryless $2n$-dimensional symplectic manifolds with discrete $M^{S^1}$, every Cartan cocycle truncates to an equivariantly closed even differential form, so `TauCeti.berlineVergne_equivariant_localization` yields both the scalar top-degree formula (`TauCeti.cartanFiberIntegral_isolated`) and the full rational-function localization identity (`TauCeti.cartanFiberIntegralAlg_isolated`) in `RatFunc ℝ` for all elements of `CartanEvenEquivAlgebra I M`.

**Main declarations**

- `TauCeti.criticalHessian_circleMomentMap_eq_neg_eval₂`, `TauCeti.criticalHessian_circleMomentMap_apply`, `TauCeti.criticalHessian_circleMomentMap_eq_two_pi_bilinForm`, `TauCeti.IsEquivariantDarbouxWeights.criticalHessian_self`: critical Hessian formulas at `Circle`-fixed points.
- `TauCeti.IsEquivariantDarbouxWeights.manifoldMorseIndex_eq`, `TauCeti.IsEquivariantDarbouxWeights.manifoldMorseIndex_neg_eq`, `TauCeti.manifoldMorseIndex_circleMomentMap_eq`, `TauCeti.manifoldMorseIndex_neg_circleMomentMap_eq`, `TauCeti.even_manifoldMorseIndex_circleMomentMap`: Morse index formulas and parity at fixed points.
- `TauCeti.IsEquivariantDarbouxWeights.isManifoldNondegenerateCriticalPoint`, `TauCeti.isManifoldNondegenerateCriticalPoint_circleMomentMap`, `TauCeti.isMorse_circleMomentMap`, `TauCeti.isMorse_neg_circleMomentMap`, `TauCeti.isPerfectMorse_circleMomentMap`, `TauCeti.isPerfectMorse_neg_circleMomentMap`: Morse nondegeneracy and perfection over arbitrary division rings.
- `TauCeti.bettiNumber_even_eq_card_fixedPoints`, `TauCeti.bettiNumber_even_eq_card_fixedPoints_fintype`, `TauCeti.bettiNumber_odd_eq_zero`, `TauCeti.bettiNumber_even_symm`: singular Betti number formulas and Poincaré-type symmetry in even degrees.
- `TauCeti.isEquivariantlyClosedEvenForm_of_cartanCocycle`, `TauCeti.cartanFiberIntegral_isolated`, `TauCeti.cartanFiberIntegral_isolated_fintype`, `TauCeti.prod_circleIsotropyWeights_ratFunc_ne_zero`, `TauCeti.cartanFiberIntegralAlg_isolated`, `TauCeti.cartanFiberIntegralAlg_isolated_fintype`: standard Lean axioms isolated ABBV localization in `ℝ` and `RatFunc ℝ`.

**Sources**: [Guillemin, Sternberg & Brüning 1999](https://doi.org/10.1007/978-3-662-03992-2), *Supersymmetry and Equivariant de Rham Theory*; [Audin 2004](https://doi.org/10.1007/978-3-0348-7960-6), *Torus Actions on Symplectic Manifolds*; [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*; [Kirwan 1985](https://doi.org/10.1515/9780691214566), *Cohomology of Quotients in Symplectic and Algebraic Geometry. (MN-31), Volume 31*


### Symplectic Circle Isotropy Weights, Uniqueness, and Fixed-Point Isolation

`PaperLib.Geometry.HamiltonianCircle.IsotropyWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HamiltonianCircle/IsotropyWeights.lean) · 57 public theorems · 6 definitions · 1,257 lines

Develops equivariant Darboux weight decompositions and canonical sorted isotropy weight tuples $w(p) \in \mathbb{Z}^n$ at `Circle`-fixed points of smooth symplectic `Circle`-manifolds, their infinitesimal generator formulas and Sylvester-inertia multiset uniqueness, their compatibility with symplectic orientation and `TauCeti.HasOrientedRotationWeights`, and the Bochner-linearization equivalence between isolated fixed points and nonvanishing isotropy weights.

**Main declarations**

- `TauCeti.circleTangentRepresentation`, `TauCeti.IsEquivariantDarbouxWeights`, `TauCeti.circleIsotropyWeights`, `TauCeti.monotone_circleIsotropyWeights`, `TauCeti.exists_isEquivariantDarbouxWeights_circleIsotropyWeights`: `Circle` isotropy representation on `T_p M`, equivariant Darboux bases, and canonical sorted weights $w(p)$.
- `TauCeti.IsEquivariantDarbouxWeights.isotropyInfinitesimalEndo_unit_fst`, `TauCeti.IsEquivariantDarbouxWeights.isotropyInfinitesimalEndo_unit_snd`, `TauCeti.circleIsotropyBilinForm`, `TauCeti.circleIsotropyGenEigenspace`, `TauCeti.multiset_eq_of_isEquivariantDarbouxWeights`, `TauCeti.eq_circleIsotropyWeights_of_isEquivariantDarbouxWeights`: action of `isotropyInfinitesimalEndo`, Sylvester-inertia multiplicities, and multiset/sorted uniqueness.
- `TauCeti.hasOrientedRotationWeights_of_isEquivariantDarbouxWeights_unit`, `TauCeti.hasOrientedRotationWeights_of_isEquivariantDarbouxWeights_integral`, `TauCeti.hasOrientedRotationWeights_circleIsotropyWeights_unit`, `TauCeti.hasOrientedRotationWeights_circleIsotropyWeights_integral`: symplectic orientation of equivariant Darboux bases and `HasOrientedRotationWeights` for unit and integral generators.
- `TauCeti.isolated_fixedPoint_iff_circleIsotropyWeights_ne_zero`, `TauCeti.discreteTopology_fixedPoints_iff_circleIsotropyWeights_ne_zero`, `TauCeti.isClosed_fixedPoints_circle`, `TauCeti.finite_fixedPoints_of_discreteTopology`: Bochner-linearization equivalences for isolated fixed points and finiteness on compact manifolds.

**Sources**: [Guillemin, Sternberg & Brüning 1999](https://doi.org/10.1007/978-3-662-03992-2), *Supersymmetry and Equivariant de Rham Theory*; [Audin 2004](https://doi.org/10.1007/978-3-0348-7960-6), *Torus Actions on Symplectic Manifolds*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*; [Guillemin & Sternberg 1982](https://doi.org/10.1007/bf01398933), *Convexity properties of the moment mapping*


### Hamiltonian Circle Moment Maps, Fixed-Point Criticality, and the Equivariant Symplectic Class

`PaperLib.Geometry.HamiltonianCircle.MomentMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HamiltonianCircle/MomentMap.lean) · 77 public theorems · 12 definitions · 1,440 lines

For a smooth ($C^\infty$) manifold `M` equipped with a smooth `Circle`-action and a smooth two-form `σ : SmoothTwoForm I M`, this module develops the moment-map and Cartan-cohomology foundations for Hamiltonian circle actions in the integral-generator normalization `circleIntegralVectorField I M` ($X_{\mathbb{Z}} = 2\pi X_{\mathrm{unit}}$):

1. **Hamiltonian circle moment maps (`TauCeti.IsCircleMomentMap`)**: smooth functions `μ : M → ℝ` satisfying Hamilton's equation $\iota_{X_{\mathbb{Z}}} \sigma = -d\mu$, equivalent to `σ.IsHamiltonianVectorField (-μ) (circleIntegralVectorField I M)`. We establish pointwise and form-level identities ($\iota_{X_{\mathbb{Z}}} \sigma = -d\mu$, $d\mu(X_{\mathbb{Z}}) = 0$), infinitesimal invariance ($\mathcal{L}_{X_{\mathbb{Z}}} \mu = 0$ and, when `σ` is closed, $\mathcal{L}_{X_{\mathbb{Z}}} \sigma = 0$), global `Circle`-invariance of `μ` and (on boundaryless manifolds) of `σ`, functoriality under constant shifts, scalar rescaling, equivariant pullbacks, diagonal products, trivial-action constancy, and uniqueness up to additive constants on preconnected manifolds.
2. **Fixed-point / critical-point identification**: on boundaryless Hausdorff manifolds with fiberwise nondegenerate `σ`, `criticalPoints I μ = MulAction.fixedPoints Circle M` (`TauCeti.IsCircleMomentMap.criticalPoints_eq_fixedPoints`), together with local constancy and preconnected constancy of `μ` along smooth maps into $M^{S^1}$.
3. **Equivariant symplectic cochain and class**: the degree-two Cartan cocycle $\widetilde{\sigma}_\mu = \sigma - \mu\, u$ (`TauCeti.IsCircleMomentMap.cartanSymplecticCocycle`), its cohomology class $[\widetilde{\sigma}_\mu] \in H^2_{S^1,\mathrm{dR}}(M)$ (`TauCeti.IsCircleMomentMap.cartanSymplecticClass`), its even-algebra element (`TauCeti.IsCircleMomentMap.cartanSymplecticEven`), fiber restriction $f^*([\widetilde{\sigma}_\mu]) = [\sigma]_{\mathrm{dR}}$, fixed-point restriction $r_p([\widetilde{\sigma}_\mu]) = -\mu(p)\, u$, fixed-submanifold pullback decomposition, and constant-shift law $[\widetilde{\sigma}_{\mu + c}] = [\widetilde{\sigma}_\mu] - c\, u$.
4. **Non-compact sharpness witness (`Circle × ℝ`) (under standard Lean axioms)**: free left `Circle`-translation on the symplectic cylinder `(Circle × ℝ, dθ ∧ dp)` with moment map `x ↦ -2π x.2`, empty fixed and critical loci, and nonzero constant equivariant class `cartanConst _ (Circle × ℝ) 1 ≠ 0`.

**Main declarations**

- `TauCeti.IsCircleMomentMap`, `TauCeti.isCircleMomentMap_iff`
- `TauCeti.IsCircleMomentMap.interior_eq_neg_mextDeriv`, `TauCeti.IsCircleMomentMap.lieDeriv_ofFunction_eq_zero`, `TauCeti.IsCircleMomentMap.lieDeriv_symplectic_eq_zero`
- `TauCeti.IsCircleMomentMap.smul_eq`, `TauCeti.IsCircleMomentMap.mpullback_smul_eq_self`
- `TauCeti.IsCircleMomentMap.add_const`, `TauCeti.IsCircleMomentMap.sub_const`, `TauCeti.IsCircleMomentMap.smul`, `TauCeti.IsCircleMomentMap.mpullback`, `TauCeti.IsCircleMomentMap.prod`, `TauCeti.isCircleMomentMap_const_of_trivial`, `TauCeti.IsCircleMomentMap.isCircleMomentMap_iff_exists_eq_add`
- `TauCeti.mem_fixedPoints_circle_iff_circleIntegralVectorField_eq_zero`, `TauCeti.IsCircleMomentMap.criticalPoints_eq_fixedPoints`, `TauCeti.IsCircleMomentMap.comp_apply_eq_of_mapsTo_fixedPoints`
- `TauCeti.IsCircleMomentMap.cartanSymplecticRaw`, `TauCeti.IsCircleMomentMap.cartanSymplecticCochain`, `TauCeti.IsCircleMomentMap.cartanSymplecticCocycle`, `TauCeti.IsCircleMomentMap.cartanSymplecticClass`, `TauCeti.IsCircleMomentMap.cartanSymplecticEven`
- `TauCeti.IsCircleMomentMap.cartanFiberRestrict_cartanSymplecticClass`, `TauCeti.IsCircleMomentMap.cartanFixedPtEval_cartanSymplecticClass`, `TauCeti.IsCircleMomentMap.cartanFixedPtRestrict_cartanSymplecticEven`, `TauCeti.equivariant_of_trivial_of_mapsTo_fixedPoints`, `TauCeti.IsCircleMomentMap.cartanTrivialEquiv_cartanMap_cartanSymplecticClass_zero`, `TauCeti.IsCircleMomentMap.cartanTrivialEquiv_cartanMap_cartanSymplecticClass_one`, `TauCeti.IsCircleMomentMap.cartanSymplecticClass_add_const`, `TauCeti.IsCircleMomentMap.cartanSymplecticEven_add_const`
- `TauCeti.cartanConst_ne_zero`, `TauCeti.not_compactSpace_cylinder`, `TauCeti.cylinderSymplecticForm`, `TauCeti.cylinderMomentMap`, `TauCeti.isSymplectic_cylinderSymplecticForm`, `TauCeti.isCircleMomentMap_cylinderMomentMap`, `TauCeti.fixedPoints_circle_cylinder_eq_empty`, `TauCeti.criticalPoints_cylinderMomentMap_eq_empty`, `TauCeti.cartanConst_one_cylinder_ne_zero`

**Literature-linked results**

- *theorem, exact match* — Equivalence of fixed points with critical points of `H` and Cartan closedness of the equivariant symplectic class. (77 declarations; Atiyah & Bott 1984; Guillemin & Sternberg 1982; Cannas da Silva 2008)

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Audin 2004](https://doi.org/10.1007/978-3-0348-7960-6), *Torus Actions on Symplectic Manifolds*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*; [Guillemin & Sternberg 1982](https://doi.org/10.1007/bf01398933), *Convexity properties of the moment mapping*


### Trivial-Action Cartan Decomposition and Standard Lean axioms Equivariant Formality

`PaperLib.Geometry.HamiltonianCircle.TrivialAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HamiltonianCircle/TrivialAction.lean) · 4 public theorems · 2 definitions · 346 lines

Establishes the canonical `ℝ`-linear decomposition $H^k_{S^1,\mathrm{dR}}(F) \simeq \prod_{j=0}^{\lfloor k/2 \rfloor} H^{k-2j}_{\mathrm{dR}}(F)$ and standard Lean axioms equivariant formality for any smooth manifold `F` equipped with a trivial `Circle` action.

**Main declarations**

- `TauCeti.cartanTrivialFwd`, `TauCeti.cartanTrivialEquiv`: canonical `ℝ`-linear decomposition of $H^k_{S^1,\mathrm{dR}}(F)$ into ordinary de Rham cohomology summands when `Circle` acts trivially on `F`.
- `TauCeti.isEquivariantlyFormal_of_trivialAction`: standard Lean axioms equivariant formality of `(cartanMulU I F, cartanFiberRestrict I F)` for trivial `Circle`-actions.

**Sources**: [Guillemin, Sternberg & Brüning 1999](https://doi.org/10.1007/978-3-662-03992-2), *Supersymmetry and Equivariant de Rham Theory*; [Audin 2004](https://doi.org/10.1007/978-3-0348-7960-6), *Torus Actions on Symplectic Manifolds*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*


### Base Cases and Hypothesis-Sharpness Witnesses for Hamiltonian Circle Actions

`PaperLib.Geometry.HamiltonianCircle.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HamiltonianCircle/Witnesses.lean) · 18 public theorems · 9 definitions · 941 lines

Establishes unconditional base cases and sharpness counterexamples (under standard Lean axioms) for de Rham comparison (also in `PaperLib.Geometry.Symplectic.HamiltonianCircle.DeRhamPoincare`), Kirwan equivariant formality, Kirwan injectivity, and general Atiyah–Bott–Berline–Vergne localization, without using any `megatheorem`:

1. **De Rham comparison base cases and non-compact sharpness**:
- On the empty manifold `Empty` and on the unit two-sphere $S^2 \subset \mathbb{R}^3$, $\dim_{\mathbb{R}} H^k_{\mathrm{dR}} = b_k$ holds unconditionally in every degree $k$.
- On the non-compact countable discrete $0$-manifold `ℕ`, $H^0_{\mathrm{dR}}(\mathbb{N})$ is infinite-dimensional over $\mathbb{R}$, showing compactness cannot be dropped.
2. **Trivial-action base cases (under standard Lean axioms)**:
- On any compact Hausdorff boundaryless symplectic manifold `(M, σ)` with trivial `Circle`-action, Kirwan equivariant formality, Kirwan injectivity, and (when $M$ is connected and nonempty, modeled on $\mathbb{R}^{2n}$) the Atiyah–Bott–Berline–Vergne localization formula with a single component $F_0 = M$, $i_0 = \mathrm{id}_M$, $e_0 = 1$ all hold unconditionally in standard Lean axioms.
3. **Compact non-Hamiltonian symplectic two-torus sharpness counterexample**:
- On $T^2 = S^1 \times S^1$ (`HamiltonianCircle.FreeCircleTorus`) equipped with the symplectic area form $\omega_{T^2} = \mathrm{pr}_1^*(d\theta) \wedge \mathrm{pr}_2^*(d\theta)$ and the free first-factor `Circle`-translation $g \cdot (z_1, z_2) = (g z_1, z_2)$:
- $\omega_{T^2}$ is symplectic and globally `Circle`-invariant;
- $M^{S^1} = \emptyset$, so no circle moment map exists;
- $[1] \ne 0 \in H^0_{S^1,\mathrm{dR}}(T^2)$ (refuting Kirwan injectivity without a moment map);
- $L_u([1]) = 0 \in H^2_{S^1,\mathrm{dR}}(T^2)$, hence Cartan equivariant formality fails;
- $\int_{(T^2, o_{\omega_{T^2}})} \omega_{T^2} > 0$, while any localization sum over $M^{S^1} = \emptyset$ vanishes.

**Main declarations**

- `HamiltonianCircle.finrank_deRhamCohomology_empty_eq_bettiNumber`, `HamiltonianCircle.finrank_deRhamCohomology_sphereTwo_eq_bettiNumber`, `HamiltonianCircle.not_finite_deRhamCohomology_zero_nat`.
- `HamiltonianCircle.kirwan_equivariant_formality_of_trivialAction`, `HamiltonianCircle.kirwan_injectivity_of_trivialAction`, `HamiltonianCircle.atiyahBott_berlineVergne_localization_of_trivialAction`.
- `HamiltonianCircle.FreeCircleTorus`, `HamiltonianCircle.FreeCircleTorus.toProd`, `HamiltonianCircle.FreeCircleTorus.fst`, `HamiltonianCircle.FreeCircleTorus.snd`, `HamiltonianCircle.contMDiff_freeCircleTorus_fst`, `HamiltonianCircle.contMDiff_freeCircleTorus_snd`, `HamiltonianCircle.instMulActionFreeCircleTorus`, `HamiltonianCircle.freeCircleTorus_smul_def`, `HamiltonianCircle.instContMDiffSMulFreeCircleTorus`, `HamiltonianCircle.torusAngularOneFormFst`, `HamiltonianCircle.torusAngularOneFormSnd`, `HamiltonianCircle.torusSymplecticForm`, `HamiltonianCircle.torusSymplecticForm_def`, `HamiltonianCircle.isSymplectic_torusSymplecticForm`, `HamiltonianCircle.mpullback_smul_torusSymplecticForm`, `HamiltonianCircle.fixedPoints_freeCircleTorus_eq_empty`, `HamiltonianCircle.not_exists_isCircleMomentMap_freeCircleTorus`, `HamiltonianCircle.cartanConst_one_freeCircleTorus_ne_zero`, `HamiltonianCircle.cartanMulU_cartanConst_one_freeCircleTorus_eq_zero`, `HamiltonianCircle.not_isEquivariantlyFormal_freeCircleTorus`, `HamiltonianCircle.integralTopForm_torusSymplecticForm_pos`.

**Sources**: [Guillemin, Sternberg & Brüning 1999](https://doi.org/10.1007/978-3-662-03992-2), *Supersymmetry and Equivariant de Rham Theory*; [Kirwan 1985](https://doi.org/10.1515/9780691214566), *Cohomology of Quotients in Symplectic and Algebraic Geometry. (MN-31), Volume 31*; [Audin 2004](https://doi.org/10.1007/978-3-0348-7960-6), *Torus Actions on Symplectic Manifolds*; [Atiyah & Bott 1984](https://doi.org/10.1016/0040-9383(84)90021-1), *The moment map and equivariant cohomology*


