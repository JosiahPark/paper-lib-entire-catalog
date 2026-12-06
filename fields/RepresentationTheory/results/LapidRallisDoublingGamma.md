# Lapid Rallis Doubling Gamma

Area `PaperLib.RepresentationTheory.LapidRallisDoublingGamma` of DeepMind's PaperLib: 5 modules, 262 public theorems, 72 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DoubledHermitianSpace` | 63 | Doubled Hermitian Spaces, Siegel Parabolics, and Hermitian Adjoints |
| `DoublingFunctionalEq` | 68 | Local Doubling Zeta Integrals, Functional Equations, and Meromorphic Continuation |
| `LocalFieldHaar` | 59 | Local Field Haar Measure, Additive Conductors, and Tate Euler Factors |
| `LocalTateFactor` | 36 | Local Tate Gauss Sums, Epsilon Factors, and Gamma Factors |
| `SiegelIntertwiningOperator` | 36 | Normalized Siegel Intertwining Operators and Gindikin--Karpelevich Factors |

### Doubled Hermitian Spaces, Siegel Parabolics, and Hermitian Adjoints

`PaperLib.RepresentationTheory.LapidRallisDoublingGamma.DoubledHermitianSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LapidRallisDoublingGamma/DoubledHermitianSpace.lean) · 63 public theorems · 22 definitions · 1,206 lines

Establishes the algebraic geometry of the unitary doubling space $(W^\square, H^\square) = (W, H) \oplus (W, -H)$ over a commutative ring or field $E$ with involution $\sigma$: complete Lagrangian polarization $W^\square = W^\Delta \oplus W^\nabla$, the doubling embedding $\iota : U(W) \times U(W) \hookrightarrow U(W^\square)$, the Siegel parabolic subgroup $P(W^\square) = M(W^\square) \ltimes N(W^\square)$, intersection theorems $P(W^\square) \cap \iota(U(W) \times U(W)) = \iota(\Delta U(W))$, the Siegel Weyl involution $w_0 = \iota(1, -1)$, finite-dimensional Hermitian adjoints $a^*$, Levi conjugation on the Siegel unipotent radical, and the determinant norm identities $\det(a^*) = \sigma(\det a)$ and $\det(g)\sigma(\det g) = 1$, proved strictly under standard Lean axioms.

**Main declarations**

- `UnitaryDoubling.UnitaryGroup`, `UnitaryDoubling.IsNondegenerateHermitian`, `UnitaryDoubling.doubledHermitianForm`, `UnitaryDoubling.diagLagrangian`, `UnitaryDoubling.antiDiagLagrangian`, `UnitaryDoubling.polarizationEquiv`, `UnitaryDoubling.isCompl_diag_antiDiag`.
- `UnitaryDoubling.doublingEmbed`, `UnitaryDoubling.doublingLeftEmbed`, `UnitaryDoubling.doublingDiagEmbed`, `UnitaryDoubling.siegelParabolic`, `UnitaryDoubling.doublingEmbed_mem_siegelParabolic_iff`, `UnitaryDoubling.siegelLeviProj`, `UnitaryDoubling.siegelUnipotent`, `UnitaryDoubling.siegelLevi`, `UnitaryDoubling.unitaryNegOne`, `UnitaryDoubling.siegelWeylElem`, `UnitaryDoubling.siegelUnipotentEmbed`.
- `UnitaryDoubling.hermitianAdjoint`, `UnitaryDoubling.det_hermitianAdjoint`, `UnitaryDoubling.det_unitary_mul_sigma_eq_one`, `UnitaryDoubling.siegelLeviEmbed`, `UnitaryDoubling.det_conjInv_eq`.

**Sources**: [Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078126), *L-functions for the classical groups*; Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Lapid & Rallis 2005](https://doi.org/10.1515/9783110892703.309), *On the local factors of representations of classical groups*; [Harris, Kudla & Sweet 1996](https://doi.org/10.1090/s0894-0347-96-00198-1), *Theta dichotomy for unitary groups*


### Local Doubling Zeta Integrals, Functional Equations, and Meromorphic Continuation

`PaperLib.RepresentationTheory.LapidRallisDoublingGamma.DoublingFunctionalEq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LapidRallisDoublingGamma/DoublingFunctionalEq.lean) · 68 public theorems · 12 definitions · 1,470 lines

Establishes the local doubling zeta integral formalism of Piatetski-Shapiro--Rallis and Lapid--Rallis for unitary groups $U(W, H)$:

- matrix coefficients, contragredient representations, and central scalar action of $-1 \in U(W)$;
- the local doubling zeta integral $Z(s, f, \varphi)$ and its exact $(U(W) \times U(W))$- and diagonal $U(W)$-equivariance;
- explicit open-orbit good sections in $I(s, \chi)$ whose doubling zeta integrals are nonzero constants independent of $s \in \mathbb{C}$;
- $(U(W) \times U(W))$-equivariance preservation under the normalized Siegel intertwining operator $M^*(s, \chi, \psi)$ via $(\chi^c)^{-1}(\det h) = \chi(\det h)$ for $h \in U(W)$, multiplicity-one proportionality, extraction of the local doubling gamma factor, and the functional equation $\gamma_2 \gamma_1 = 1$ from involutivity of $M^*$;
- rationality in $q^{-s}$, uniqueness of meromorphic continuation from a right half-plane, meromorphicity on $\mathbb{C}$, and concrete non-vacuity witnesses over $\mathbb{Q}_3$, proved strictly under standard Lean axioms.

**Main declarations**

- `UnitaryDoubling.matrixCoeff`, `UnitaryDoubling.HasCentralChar`, `UnitaryDoubling.HasUnitaryNegOneScalar`, `UnitaryDoubling.hasUnitaryNegOneScalar_sq_eq_one`.
- `UnitaryDoubling.doublingZetaIntegral`, `UnitaryDoubling.doublingZetaIntegral_equivariant`, `UnitaryDoubling.doublingZetaIntegral_diag_equivariant`, `UnitaryDoubling.openOrbitSection`, `UnitaryDoubling.exists_siegelIndSection_doublingZeta_ne_zero`.
- `UnitaryDoubling.conjInvChar_det_unitary_eq`, `UnitaryDoubling.DoublingBilinearSpace`, `UnitaryDoubling.existsUnique_proportionality_of_finrank_le_one`, `UnitaryDoubling.doublingPairing_comp_intertwining`, `UnitaryDoubling.local_doubling_functional_eq`, `UnitaryDoubling.doublingGamma_mul_inv_of_involutive`.
- `UnitaryDoubling.IsRationalInQPow`, `UnitaryDoubling.isRationalInQPow_tateGammaFactor`, `UnitaryDoubling.eq_of_isRationalInQPow_eq_on_halfPlane`, `UnitaryDoubling.isRationalInQPow_doublingGamma`, `UnitaryDoubling.meromorphicOn_of_isRationalInQPow`.
- `UnitaryDoubling.openOrbitSection_rat_nonvanishing_witness`, `UnitaryDoubling.tateGamma_rational_continuation_witness`.

**Sources**: [Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078126), *L-functions for the classical groups*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Lapid & Rallis 2005](https://doi.org/10.1515/9783110892703.309), *On the local factors of representations of classical groups*


### Local Field Haar Measure, Additive Conductors, and Tate Euler Factors

`PaperLib.RepresentationTheory.LapidRallisDoublingGamma.LocalFieldHaar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LapidRallisDoublingGamma/LocalFieldHaar.lean) · 59 public theorems · 11 definitions · 633 lines

Flags: 2 formalization caveats

Self-contained local harmonic analysis foundations directly on `Mathlib` and `TauCeti` for arbitrary non-archimedean local fields $F$: valuation balls and spheres, normalized additive Haar measure `localFieldAddHaar`, smooth unitary additive characters and conductors `addCharCond`, multiplicative character conductors `charConductor`, Frobenius eigenvalues `frobEigenval`, and local Tate Euler factors `tateEulerFactor`. Built directly on `Mathlib` and `TauCeti` so the `LapidRallisDoublingGamma` module pack remains independently buildable without relying on upstream `PaperLib.NumberTheory.LocalField.TateIntegral` (which currently fails to compile against the pinned `TauCeti` API). All results are proved strictly under standard Lean axioms.

**Main declarations**

- `UnitaryDoubling.valBall`, `UnitaryDoubling.valSphere`, `UnitaryDoubling.localFieldAddHaar`, `UnitaryDoubling.localFieldAddHaar_valBall`, `UnitaryDoubling.localFieldAddHaar_valSphere`.
- `UnitaryDoubling.scaleAddChar`, `UnitaryDoubling.IsSmoothAddChar`, `UnitaryDoubling.addCharCond`, `UnitaryDoubling.addCharCond_scaleAddChar`, `UnitaryDoubling.addCharCond_inv`.
- `UnitaryDoubling.IsUnramifiedChar`, `UnitaryDoubling.frobEigenval`, `UnitaryDoubling.charConductor`, `UnitaryDoubling.tateEulerFactor`, `UnitaryDoubling.tateEulerFactor_ne_zero_of_re_pos`, `UnitaryDoubling.tateEulerFactor_conj`.

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*


### Local Tate Gauss Sums, Epsilon Factors, and Gamma Factors

`PaperLib.RepresentationTheory.LapidRallisDoublingGamma.LocalTateFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LapidRallisDoublingGamma/LocalTateFactor.lean) · 36 public theorems · 14 definitions · 1,270 lines

Flags: 1 formalization caveat

Self-contained local Tate epsilon and gamma factor package on non-archimedean local fields $F$: finite-group local Tate Gauss sums $W(\psi, \chi)$ (unit-modulus for every conductor $f(\chi) \ge 1$), local epsilon factors $\varepsilon_F(s, \chi, \psi)$, local gamma factors $\gamma_F(s, \chi, \psi)$, functional equation, additive-character scaling, critical-line unitarity, self-dual root-number sign theorem, and concrete $p$-adic ramified root-number witnesses ($+1$ and $-1$ over $\mathbb{Q}_5$). All results are proved strictly under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`UnitQuot`, `tateGaussSumRaw`, `tateGaussSumRaw_eq_sum_lift`, `tateGaussSumRaw_eq_of_isUniformizer`, `tateGaussSumRaw_scaleAddChar`, `tateGaussSumRaw_conj`, `norm_tateGaussSumRaw`, `tateGaussSumRaw_mul_inv`, `tateGaussSum`, `tateGaussSum_eq_raw`, `norm_tateGaussSum`, `tateGaussSum_mul_inv`, `tateGaussSum_scaleAddChar`, `tateEpsilonFactor`, `tateEpsilonFactor_of_isUnramified`, `tateEpsilonFactor_of_isUnramified_cond_zero`, `tateEpsilonFactor_of_ramified`, `tateEpsilonFactor_mul_inv`, `tateEpsilonFactor_ne_zero`, `tateEpsilonFactor_scaleAddChar`, `tateEpsilonFactor_inv_addChar`, `norm_tateEpsilonFactor_critical`, `tateEpsilonFactor_half_sq_eq_one_of_selfDual`, `tateEpsilonFactor_half_eq_one_or_neg_one_of_selfDual`, `tateGammaFactor`, `tateGammaFactor_def`, `tateGammaFactor_of_isUnramified_cond_zero`, `tateGammaFactor_mul_inv`, `tateGammaFactor_scaleAddChar`, `tateGammaFactor_inv_addChar`, `padicStdAddChar`, `padicStdAddChar_of_mem_integer`, `padicStdAddChar_div_prime`, `isSmoothAddChar_padicStdAddChar`, `addCharCond_padicStdAddChar`, `padicPrimeUnit`, `padicQuadRamChar`, `padicQuadRamChar_apply_prime`, `padicQuadRamChar_sq_eq_one`, `padicQuadRamChar_inv` …

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*; [Deligne 2009](https://doi.org/10.1007/978-3-540-37855-6_7), *Les Constantes des Equations Fonctionnelles des Fonctions L*


### Normalized Siegel Intertwining Operators and Gindikin--Karpelevich Factors

`PaperLib.RepresentationTheory.LapidRallisDoublingGamma.SiegelIntertwiningOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LapidRallisDoublingGamma/SiegelIntertwiningOperator.lean) · 36 public theorems · 13 definitions · 1,190 lines

Flags: 3 formalization caveats

Establishes the local-analytic theory of the unitary doubling degenerate principal series $I(s, \chi) = \mathrm{Ind}_{P(W^\square)}^{U(W^\square)}(\chi \circ \det \cdot |\det|_E^s)$, the standard Siegel intertwining integral $M(s, \chi)$ and its exact Levi/unipotent/right equivariance into $I(-s, (\chi^c)^{-1})$, the Gindikin--Karpelevich root-product telescoping theorem for all ranks $n \in \mathbb{N}$, the exact normalizing factor $c_n(s, \chi, \psi)$, involutivity of the normalized operator $M^*(s, \chi, \psi)$, and direct Bochner-integral evaluation for rank-one $U(1, 1)$ over arbitrary non-archimedean local fields, proved strictly under standard Lean axioms.

**Main declarations**

- `UnitaryDoubling.conjChar`, `UnitaryDoubling.conjInvChar`, `UnitaryDoubling.linearEquivDetUnit`, `UnitaryDoubling.siegelParabolicChar`, `UnitaryDoubling.normalizedAbsoluteValue_det_unitary_eq_one`, `UnitaryDoubling.SiegelIndSection`, `UnitaryDoubling.siegelIndRep`, `UnitaryDoubling.siegelIntertwiningIntegral`, `UnitaryDoubling.siegelIntertwiningIntegral_mul_levi`.
- `UnitaryDoubling.siegelEulerNumer`, `UnitaryDoubling.siegelEulerDenom`, `UnitaryDoubling.siegelNormalizingFactor`, `UnitaryDoubling.gindikinKarpelevich_root_product_general`, `UnitaryDoubling.gindikinKarpelevich_root_product_eq_div`, `UnitaryDoubling.unramified_normalized_eigenvalue_eq_b_ratio`, `UnitaryDoubling.unramifiedNormalizedEigenvalue`, `UnitaryDoubling.unramifiedNormalizedEigenvalue_mul_inv`, `UnitaryDoubling.normalizedIntertwiningOp`, `UnitaryDoubling.normalizedIntertwiningOp_comp_id`.
- `UnitaryDoubling.u11SphericalKernel`, `UnitaryDoubling.u11_intertwining_spherical_integral_eq_euler_ratio`, `UnitaryDoubling.u11_normalized_intertwining_involutive`, `UnitaryDoubling.u11_spherical_integral_padic_three_witness`, `UnitaryDoubling.doubled_hermitian_polarization_rat_witness`.

**Sources**: [Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078126), *L-functions for the classical groups*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Lapid & Rallis 2005](https://doi.org/10.1515/9783110892703.309), *On the local factors of representations of classical groups*; [Casselman 1980](https://openalex.org/W274049302), *The unramified principal series of p-adic groups. I. The spherical function*


