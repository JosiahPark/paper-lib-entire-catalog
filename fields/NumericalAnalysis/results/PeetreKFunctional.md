# Peetre K Functional

Area `PaperLib.NumericalAnalysis.PeetreKFunctional` of DeepMind's PaperLib: 8 modules, 146 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BivariateHestenes` | 7 | Bivariate Hestenes Boundary Reflection Extension on $[0, 1]^2$ |
| `BivariateModulus` | 41 | Bivariate Moduli of Continuity and Second-Order Smoothness on $[0, 1]^2$ |
| `BivariatePeetre` | 33 | Bivariate $C^2([0, 1]^2)$ Norm, Peetre $K_2$-Functional, and Taylor Remainder Bounds |
| `BivariateSteklov` | 4 | Bivariate Steklov Mollification and Butzer–Berens / DeVore–Lorentz Bounds on $[0, 1]^2$ |
| `DeVoreLorentz` | 9 | Peetre's $K_2$-Functional and the DeVore–Lorentz Equivalence Bound |
| `SecondModulus` | 13 | Second-Order Modulus of Continuity on the Unit Interval |
| `SobolevH2` | 32 | The `(L^2, H^2)` Peetre `K`-Functional |
| `SobolevH2Dyadic` | 7 | Dyadic Multiscale Sobolev Series via the `(L^2, H^2)` Peetre `K`-Functional |

### Bivariate Hestenes Boundary Reflection Extension on $[0, 1]^2$

`PaperLib.NumericalAnalysis.PeetreKFunctional.BivariateHestenes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PeetreKFunctional/BivariateHestenes.lean) · 7 public theorems · 4 definitions · 835 lines

Two-dimensional odd second-difference-preserving Hestenes boundary reflection extending $f \in C([0, 1]^2, \mathbb{R})$ to a globally continuous function $F : \mathbb{R}^2 \to \mathbb{R}$ with bounded second-order differences:

- `ContinuousMap.bivariateHestenesExtension`: bivariate Hestenes reflection extension across all four boundary edges of $[0, 1]^2$.
- `ContinuousMap.bivariateHestenesExtension_of_mem`: agreement with $f$ on $[0, 1]^2$.
- `ContinuousMap.continuous_bivariateHestenesExtension`, `ContinuousMap.abs_bivariateHestenesExtension_le`: continuity and $L^\infty$ bound $|F(x, y)| \le 169\,\|f\|_{C(I^2)}$.
- `ContinuousMap.abs_bivariateHestenesExtension_secondDiff_le`: second-difference control $|F(x + u, y + v) - 2 F(x, y) + F(x - u, y - v)| \le 5548\,\omega_2(f; h)$ near $I^2$.

**Main declarations**

- `ContinuousMap.bivariateHestenesExtension`, `ContinuousMap.bivariateHestenesExtension_of_mem`, `ContinuousMap.continuous_bivariateHestenesExtension`, `ContinuousMap.abs_bivariateHestenesExtension_le`, `ContinuousMap.abs_bivariateHestenesExtension_secondDiff_le`.

**Literature-linked results**

- *theorem, close match* — Proves global continuity, sup-norm control, exact reproduction on [0, 1]^2, and second-order finite-difference bounds for the bivariate Hestenes extension. (6 declarations; Hestenes 1941; DeVore & Lorentz 1993)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Hestenes 1941](https://doi.org/10.1215/s0012-7094-41-00812-8), *Extension of the range of a differentiable function*


### Bivariate Moduli of Continuity and Second-Order Smoothness on $[0, 1]^2$

`PaperLib.NumericalAnalysis.PeetreKFunctional.BivariateModulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PeetreKFunctional/BivariateModulus.lean) · 41 public theorems · 8 definitions · 891 lines

Flags: 5 formalization caveats

Bivariate first- and second-order moduli of continuity for continuous real-valued functions on `unitInterval × unitInterval` ($I^2 = [0, 1]^2$):

- `ContinuousMap.bivariateCompleteModulus`, `ContinuousMap.bivariateEuclideanModulus`: complete box and Euclidean moduli of continuity $\omega(f; \delta_1, \delta_2)$ and $\omega(f; \delta)$ on $I^2$, with monotonicity and dilation bounds.
- `ContinuousMap.partialModulusFst`, `ContinuousMap.partialModulusSnd`: partial moduli of continuity $\omega^1(f; \delta_1)$ and $\omega^2(f; \delta_2)$ on $I^2$, with linear-distance bounds.
- `ContinuousMap.bivariateSecondModulus`: second-order modulus of smoothness $\omega_2(f; \delta)$ on $I^2$, with affine invariance, coordinate reflections, and quadratic scale dilation $\omega_2(f; \lambda \delta) \le (1 + \lambda)^2 \omega_2(f; \delta)$.

**Main declarations**

- `ContinuousMap.bivariateCompleteModulus`, `ContinuousMap.bivariateCompleteModulus_mul_le`, `ContinuousMap.abs_sub_le_mul_bivariateCompleteModulus`.
- `ContinuousMap.bivariateEuclideanModulus`, `ContinuousMap.abs_sub_le_bivariateEuclideanModulus`.
- `ContinuousMap.partialModulusFst`, `ContinuousMap.partialModulusSnd`, `ContinuousMap.abs_sub_fst_le_mul_partialModulusFst`, `ContinuousMap.abs_sub_snd_le_mul_partialModulusSnd`.
- `ContinuousMap.bivariateSecondModulus`, `ContinuousMap.bivariateSecondModulus_sub_affine`, `ContinuousMap.bivariateSecondModulus_nat_mul_le`, `ContinuousMap.bivariateSecondModulus_mul_le`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, subadditivity/dilation scaling, affine-perturbation invariance, and uniform norm bounds for bivariate moduli of continuity. (6 declarations; DeVore & Lorentz 1993; Butzer & Berens 1967)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Butzer & Berens 1967](https://doi.org/10.1007/978-3-642-46066-1), *Semi-Groups of Operators and Approximation*


### Bivariate $C^2([0, 1]^2)$ Norm, Peetre $K_2$-Functional, and Taylor Remainder Bounds

`PaperLib.NumericalAnalysis.PeetreKFunctional.BivariatePeetre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PeetreKFunctional/BivariatePeetre.lean) · 33 public theorems · 9 definitions · 893 lines

Bivariate $C^2([0, 1]^2)$ partial derivatives and norm, Peetre's second-order $K$-functional $K_2(f, \delta)$ on `C(unitInterval × unitInterval, ℝ)`, and bivariate quadratic Taylor remainder estimates (global $C^2$ and local Peano remainder):

- `ContinuousMap.unitSquare`, `ContinuousMap.restrictUnitSquare`: canonical unit square $I^2 = [0, 1] \times [0, 1] \subseteq \mathbb{R}^2$ and continuous restriction.
- `ContinuousMap.bivariatePartialX`, `ContinuousMap.bivariatePartialY`, `ContinuousMap.bivariatePartialXX`, `ContinuousMap.bivariatePartialXY`, `ContinuousMap.bivariatePartialYY`, `ContinuousMap.bivariateC2Norm`, `ContinuousMap.bivariatePeetreK2Functional`: partial derivatives within $I^2$, full $C^2(I^2)$ norm, and Peetre $K_2$-functional.
- `ContinuousMap.abs_sub_bivariateTaylor_le`, `ContinuousMap.abs_sub_bivariateTaylor_peano_le`: bivariate quadratic Taylor remainder bounds on $I^2$.

**Main declarations**

- `ContinuousMap.unitSquare`, `ContinuousMap.restrictUnitSquare`, `ContinuousMap.bivariatePartialX`, `ContinuousMap.bivariatePartialY`, `ContinuousMap.bivariatePartialXX`, `ContinuousMap.bivariatePartialXY`, `ContinuousMap.bivariatePartialYY`, `ContinuousMap.bivariateC2Norm`, `ContinuousMap.bivariatePeetreK2Functional`.
- `ContinuousMap.abs_sub_bivariateTaylor_le`, `ContinuousMap.abs_sub_bivariateTaylor_peano_le`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity and C^2 upper bounds for the bivariate Peetre K_2-functional together with quadratic Taylor and Peano remainder estimates. (5 declarations; Bergh & Löfström 1976; DeVore & Lorentz 1993)

**Sources**: [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*


### Bivariate Steklov Mollification and Butzer–Berens / DeVore–Lorentz Bounds on $[0, 1]^2$

`PaperLib.NumericalAnalysis.PeetreKFunctional.BivariateSteklov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PeetreKFunctional/BivariateSteklov.lean) · 4 public theorems · 4 definitions · 1,490 lines

Twice-iterated tensor-product Steklov mollifiers on $\mathbb{R}^2$, exact second-derivative finite-difference representations, vanishing $K_2(f, 0) = 0$, the Butzer–Berens upper bound $K_2(f, \delta) \le C\,(\omega_2(f; \sqrt{\delta}) + \min(1, \delta)\|f\|_{C(I^2)})$, and the affine-subtracted DeVore–Lorentz bound on `C(unitInterval × unitInterval, ℝ)`:

- `ContinuousMap.steklov1D`, `ContinuousMap.steklovX`, `ContinuousMap.steklovY`, `ContinuousMap.steklov2D`: one-dimensional and tensor-product bivariate Steklov operators.
- `ContinuousMap.contDiff_two_steklov2D`: $C^2$ regularity and exact second-derivative finite-difference representations of `steklov2D F h`.
- `ContinuousMap.bivariatePeetreK2Functional_zero`: $K_2(f, 0) = 0$.
- `ContinuousMap.bivariatePeetreK2Functional_le_butzerBerens`: $K_2(f, \delta) \le 58254 \, (\omega_2(f; \sqrt{\delta}) + \min(1, \delta)\,\|f\|_{C(I^2)})$.
- `ContinuousMap.exists_affine_bivariatePeetreK2Functional_le`: affine-subtracted DeVore–Lorentz upper bound eliminating $\|f\|_{C(I^2)}$.
- `ContinuousMap.exists_nontrivial_bivariateModulus_witness`: nontrivial positivity and vanishing witnesses on $C([0, 1]^2, \mathbb{R})$.

**Main declarations**

- `ContinuousMap.steklov1D`, `ContinuousMap.steklovX`, `ContinuousMap.steklovY`, `ContinuousMap.steklov2D`, `ContinuousMap.contDiff_two_steklov2D`, `ContinuousMap.bivariatePeetreK2Functional_zero`, `ContinuousMap.bivariatePeetreK2Functional_le_butzerBerens`, `ContinuousMap.exists_affine_bivariatePeetreK2Functional_le`, `ContinuousMap.exists_nontrivial_bivariateModulus_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes the bivariate Butzer-Berens and affine-subtracted DeVore-Lorentz upper bounds for K_2(f, delta) via twice-iterated tensor-product Steklov mollification. (4 declarations; Butzer & Berens 1967; DeVore & Lorentz 1993)

**Sources**: [Butzer & Berens 1967](https://doi.org/10.1007/978-3-642-46066-1), *Semi-Groups of Operators and Approximation*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*


### Peetre's $K_2$-Functional and the DeVore–Lorentz Equivalence Bound

`PaperLib.NumericalAnalysis.PeetreKFunctional.DeVoreLorentz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PeetreKFunctional/DeVoreLorentz.lean) · 9 public theorems · 5 definitions · 733 lines

Peetre's second-order $K$-functional $K_2(f, \delta)$ on `C(unitInterval, ℝ)`, quadratic Taylor remainder estimates on $C^2([0, 1])$, and the DeVore–Lorentz equivalence upper bound $K_2(f, \delta) \le 27\,\omega_2(f, \sqrt{\delta})$ via Hestenes boundary reflection and twice-iterated Steklov mollification:

- `ContinuousMap.restrictUnitInterval`, `ContinuousMap.peetreK2Functional`: Peetre's functional $K_2(f, \delta) = \inf \{\|f - g\|_{C([0, 1])} + \delta \|g''\|_{C([0, 1])} : g \in C^2([0, 1])\}$.
- `ContinuousMap.abs_sub_taylor_one_le_secondDeriv_norm`: quadratic Taylor remainder bound on $[0, 1]$.
- `ContinuousMap.peetreK2Functional_zero`, `ContinuousMap.peetreK2Functional_le_twentySeven_mul_secondModulus`: $K_2(f, 0) = 0$ and $K_2(f, \delta) \le 27\,\omega_2(f, \sqrt{\delta})$ for all $\delta \ge 0$.

**Main declarations**

- `ContinuousMap.restrictUnitInterval`, `ContinuousMap.peetreK2Functional`, `ContinuousMap.peetreK2Functional_nonneg`, `ContinuousMap.peetreK2Functional_mono`, `ContinuousMap.peetreK2Functional_zero`.
- `ContinuousMap.abs_sub_taylor_one_le_secondDeriv_norm`.
- `ContinuousMap.peetreK2Functional_le_twentySeven_mul_secondModulus`.

**Literature-linked results**

- *theorem, exact match* — Proves the DeVore-Lorentz upper bound K_2(f, delta) &lt;= 27 * omega_2(f, sqrt(delta)) on [0, 1] via Hestenes reflection and iterated Steklov smoothing. (6 declarations; DeVore & Lorentz 1993; Hestenes 1941)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Hestenes 1941](https://doi.org/10.1215/s0012-7094-41-00812-8), *Extension of the range of a differentiable function*


### Second-Order Modulus of Continuity on the Unit Interval

`PaperLib.NumericalAnalysis.PeetreKFunctional.SecondModulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PeetreKFunctional/SecondModulus.lean) · 13 public theorems · 2 definitions · 295 lines

Flags: 1 formalization caveat

Second-order modulus of continuity $\omega_2(f, \delta)$ for continuous real-valued functions on `unitInterval` (`[0, 1]`), uniform-continuity vanishing as $\delta \to 0$, reflection symmetry, invariance under affine perturbations, and `[Nontrivial]` witnesses:

- `ContinuousMap.secondModulusOfContinuity`: supremum of $|f(x + 2h) - 2 f(x + h) + f(x)|$ over admissible triples $x, x + h, x + 2h \in [0, 1]$ with $0 < h \le \delta$.
- `ContinuousMap.tendsto_secondModulusOfContinuity_zero`: $\lim_{\delta \to 0} \omega_2(f, \delta) = 0$.
- `ContinuousMap.reflectUnitInterval`, `ContinuousMap.secondModulusOfContinuity_reflect`, `ContinuousMap.secondModulusOfContinuity_sub_affine`: reflection and affine invariance.

**Main declarations**

- `ContinuousMap.secondModulusOfContinuity`, `ContinuousMap.secondModulusOfContinuity_nonneg`, `ContinuousMap.secondModulusOfContinuity_le_four_mul_norm`, `ContinuousMap.secondModulusOfContinuity_mono`, `ContinuousMap.tendsto_secondModulusOfContinuity_zero`.
- `ContinuousMap.reflectUnitInterval`, `ContinuousMap.secondModulusOfContinuity_reflect`, `ContinuousMap.secondModulusOfContinuity_sub_affine`, `ContinuousMap.exists_nontrivial_secondModulusOfContinuity_zero_and_pos`.

**Literature-linked results**

- *theorem, exact match* — Proves monotonicity, vanishing as delta -> 0, reflection invariance, and affine-perturbation invariance of omega_2(f, delta). (6 declarations; DeVore & Lorentz 1993; Butzer & Berens 1967)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Butzer & Berens 1967](https://doi.org/10.1007/978-3-642-46066-1), *Semi-Groups of Operators and Approximation*


### The `(L^2, H^2)` Peetre `K`-Functional

`PaperLib.NumericalAnalysis.PeetreKFunctional.SobolevH2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PeetreKFunctional/SobolevH2.lean) · 32 public theorems · 7 definitions · 672 lines

Frobenius/Hilbert–Schmidt `H^2` seminorm and squared `(L^2, H^2)` Peetre `K`-functional on open subsets of `ℝ^d`, together with `1`-Lipschitz continuity, constant-shift invariance, subdomain monotonicity, and homothety/dilation scaling under standard Lean axioms.

**Main declarations**

- `MeasureTheory.sobolevH2SeminormSq`, `MeasureTheory.sobolevH2Seminorm`, `MeasureTheory.norm_iteratedGradient_le_sobolevH2Seminorm`, `MeasureTheory.sobolevH2Seminorm_le_sqrt_mul_norm_iteratedGradient`, `MeasureTheory.sobolevH2Seminorm_const_eq_zero`, `MeasureTheory.exists_wkp_value_eq_const_of_isBounded`.
- `MeasureTheory.sobolevH2KFunctionalSq`, `MeasureTheory.sobolevH2KFunctional`, `MeasureTheory.sobolevH2KFunctionalSq_le`, `MeasureTheory.le_sobolevH2KFunctionalSq_iff`, `MeasureTheory.abs_sobolevH2KFunctional_sub_le`, `MeasureTheory.sobolevH2KFunctionalSq_sub_const`, `MeasureTheory.sobolevH2KFunctionalSq_restrict_le`, `MeasureTheory.sobolevH2KFunctionalSq_dilate`.

**Literature-linked results**

- *theorem, close match* — Proves 1-Lipschitz continuity, t-monotonicity, constant-shift invariance, subdomain monotonicity, and dilation scaling of the (L^2, H^2) Peetre K-functional. (6 declarations; Bergh & Löfström 1976; DeVore & Lorentz 1993)

**Sources**: [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*


### Dyadic Multiscale Sobolev Series via the `(L^2, H^2)` Peetre `K`-Functional

`PaperLib.NumericalAnalysis.PeetreKFunctional.SobolevH2Dyadic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PeetreKFunctional/SobolevH2Dyadic.lean) · 7 public theorems · 5 definitions · 1,237 lines

Plancherel Fourier multiplier formula for `sobolevH2KFunctionalSq ⊤`, summable dyadic `H^1` multiscale series estimates on `ℝ^d` and on bounded connected Lipschitz domains, and strict positivity characterization on `L^2(ℝ^d)` (`d ≥ 1`) under standard Lean axioms.

**Main declarations**

- `MeasureTheory.sobolevH2KFunctionalSq_top_eq_fourier_integral`, `MeasureTheory.summable_dyadic_sobolevH2KFunctionalSq_top`, `MeasureTheory.sobolevH2KFunctionalSq_dyadic_tsum_le`, `MeasureTheory.sobolevH2KFunctionalSq_dyadic_tsum_lipschitz_le`.
- `MeasureTheory.sobolevH2KFunctionalSq_top_eq_zero_iff`, `MeasureTheory.sobolevH2KFunctionalSq_pos_of_ne_zero`, `MeasureTheory.exists_w1p_top_sobolevH2KFunctionalSq_pos`.

**Literature-linked results**

- *theorem, close match* — Establishes the exact Plancherel Fourier-multiplier formula for K(t, w; L^2(R^d), H^2(R^d))^2 and summable dyadic H^1 multiscale bounds on R^d and bounded Lipschitz domains. (5 declarations; Bergh & Löfström 1976; DeVore & Lorentz 1993)

**Sources**: [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*


