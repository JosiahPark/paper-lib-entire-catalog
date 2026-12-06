# Algebraic

Area `PaperLib.Dynamics.Algebraic` of DeepMind's PaperLib: 8 modules, 312 public theorems, 75 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineRigidityPillars` | 10 | Affine Rigidity Pillars for Connected Compact Abelian Dynamical Systems |
| `AlgebraicDCC` | 53 | Algebraic Descending Chain Condition and Group-Affine Maps |
| `Expansive` | 58 | Expansive Dynamics, Periodic Points, $\mathbb{Z}^d$ Topological Entropy, and Counterexamples |
| `HaarMixing` | 32 | Haar Probability Measure and Strong Mixing for Algebraic Dynamical Systems |
| `LaurentL2Annihilation` | 23 | Laurent Module Annihilation and $L^2$ Rigidity on Mixing Torus Duals |
| `LaurentPolynomial` | 54 | Integer Multivariate Laurent Polynomials and Mahler Measure Lower Bounds |
| `MahlerEntropy` | 22 | Principal Algebraic Subshifts and Standard Lean axioms Topological Entropy Cases |
| `Surjunctivity` | 60 | Surjunctivity, Closed-Manifold Incompressibility, and Residually Finite Shifts |

### Affine Rigidity Pillars for Connected Compact Abelian Dynamical Systems

`PaperLib.Dynamics.Algebraic.AffineRigidityPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Algebraic/AffineRigidityPillars.lean) · 10 public theorems · 4 definitions · 604 lines

Unconditional proofs (under standard Lean axioms) and base-case and hypothesis-sharpness witnesses for affine rigidity of continuous equivariant self-maps of compact connected Hausdorff abelian groups:

1. **Bhattacharya's affine rigidity theorem** (Bhattacharya 2000, Corollary 1): let $X$ be a connected compact Hausdorff abelian topological group equipped with a continuous uniformly expansive action of a group $G$ by continuous group automorphisms. Then every continuous $G$-equivariant self-map $\tau : X \to X$ is group-affine: $\tau(x) = \alpha(x) b$ for a continuous endomorphism $\alpha : X \to X$ and $b \in X$.
2. **Bhattacharya–Ward affine rigidity theorem** (Bhattacharya–Ward 2005, Theorem 1.1): for any $d \in \mathbb{N}$ and any connected compact Hausdorff abelian topological group $X$ equipped with a continuous $\mathbb{Z}^d$-action by group automorphisms that is strongly mixing with respect to Haar probability measure and has finite $\mathbb{Z}^d$ topological entropy, every continuous $\mathbb{Z}^d$-equivariant self-map $\tau : X \to X$ is group-affine.

**Main declarations**

- `Dynamics.isGroupAffineMap_of_isUniformlyExpansive_connected`, `Dynamics.isAddGroupAffineMap_of_isUniformlyExpansive_connected`: Bhattacharya's affine rigidity theorem and additive form.
- `Dynamics.isGroupAffineMap_zd_of_connected_mixing_finiteEntropy`, `Dynamics.isAddGroupAffineMap_zd_of_connected_addMixing_finiteEntropy`, `Dynamics.isSurjunctive_zd_of_connected_mixing_aDCC_finiteEntropy`, `Dynamics.isSurjunctive_zd_of_connected_addMixing_addADCC_finiteEntropy`: Bhattacharya–Ward affine rigidity theorem for all $d \in \mathbb{N}$, additive form, and surjunctivity corollaries.
- `Dynamics.isGroupAffineMap_of_subsingleton`, `Dynamics.isGroupAffineMap_zd_zero_of_connected_finiteEntropy`, `Dynamics.exists_continuous_equivariant_injective_not_isAddGroupAffineMap_torus_trivial`, `Dynamics.exists_continuous_equivariant_injective_not_isAddGroupAffineMap_zmod4_shift`: base-case and hypothesis-sharpness witnesses.

**Sources**: [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Bhattacharya 2000](https://doi.org/10.1007/s006050050008), *Orbit equivalence and topological conjugacy of affine actions on compact abelian groups*; [Bhattacharya & Ward 2005](https://doi.org/10.1017/s0143385704000501), *Finite entropy characterizes topological rigidity on connected groups*


### Algebraic Descending Chain Condition and Group-Affine Maps

`PaperLib.Dynamics.Algebraic.AlgebraicDCC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Algebraic/AlgebraicDCC.lean) · 53 public theorems · 8 definitions · 629 lines

Reusable theory of $\Gamma$-invariant closed subgroups, the algebraic descending chain condition (a.d.c.c.), group-affine self-maps of compact topological groups, automatic equivariance of linear parts, and surjectivity of injective equivariant affine maps under a.d.c.c.

**Main declarations**

- `Dynamics.IsInvariantClosedSubgroup`, `Dynamics.IsInvariantClosedAddSubgroup`, `Dynamics.HasAlgebraicDCC`, `Dynamics.HasAddAlgebraicDCC`, `Dynamics.monoidHomIterate`, `Dynamics.addMonoidHomIterate`, `Dynamics.HasAlgebraicDCC.surjective_of_injective_endomorphism`, `Dynamics.HasAddAlgebraicDCC.surjective_of_injective_endomorphism`: $\Gamma$-invariant closed subgroups, a.d.c.c., isomorphism transfer, and surjectivity of injective equivariant endomorphisms.
- `Dynamics.IsGroupAffineMap`, `Dynamics.IsAddGroupAffineMap`, `Dynamics.injective_mul_right_iff`, `Dynamics.injective_add_right_iff`, `Dynamics.surjective_mul_right_iff`, `Dynamics.surjective_add_right_iff`, `Dynamics.isEquivariant_of_groupAffine`, `Dynamics.isEquivariant_of_addGroupAffine`, `Dynamics.HasAlgebraicDCC.surjective_affine_of_injective`, `Dynamics.HasAddAlgebraicDCC.surjective_affine_of_injective`: group-affine maps, automatic $\Gamma$-equivariance of linear parts, and surjectivity of injective equivariant affine maps.
- Positive and negative witnesses for `HasAlgebraicDCC`, `HasAddAlgebraicDCC`, `IsGroupAffineMap`, `IsAddGroupAffineMap`, and `HasFiniteTopologicalEntropy`.

**Sources**: [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Kitchens & Schmidt 1989](https://doi.org/10.1017/s0143385700005290), *Automorphisms of compact groups*


### Expansive Dynamics, Periodic Points, $\mathbb{Z}^d$ Topological Entropy, and Counterexamples

`PaperLib.Dynamics.Algebraic.Expansive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Algebraic/Expansive.lean) · 58 public theorems · 14 definitions · 895 lines

Uniform and metric expansivity of group actions, $\Gamma$-periodic points, surjunctivity from expansivity and dense periodic points, Bowen–Dinaburg $\mathbb{Z}^d$ topological entropy (across all dimensions $d \in \mathbb{N}$), and base-case and hypothesis-sharpness (under standard Lean axioms) counterexamples ($d = 0$ periodic density and $S_3^{\mathbb{Z}}$ non-abelian disconnectedness sharpness for Lam's commutativity theorem).

**Main declarations**

- `Dynamics.IsExpansive`, `Dynamics.IsUniformlyExpansive`, `Dynamics.isExpansive_iff_of_compact`, `Dynamics.ShiftSpace.isUniformlyExpansive_iff_finite`, `Dynamics.ShiftSpace.isExpansive_iff_finite`: metric and uniform expansivity and finiteness characterizations for full shifts.
- `Dynamics.IsPeriodicPt`, `Dynamics.periodicPts`, `Dynamics.fixedBySubgroup`, `Dynamics.IsSurjunctive.of_isUniformlyExpansive_of_dense_periodicPts`, `Dynamics.ShiftSpace.dense_periodicPts_zd`, `Dynamics.ShiftSpace.isSurjunctive_zd_of_finite`: $\Gamma$-periodic points, surjunctivity from expansivity with dense periodic points, and periodic density on $\mathbb{Z}^d$-shifts.
- `Dynamics.zdCube`, `Dynamics.zdDynEntourage`, `Dynamics.IsZdDynCoverOf`, `Dynamics.zdCoverMincard`, `Dynamics.zdCoverEntropyEntourage`, `Dynamics.zdTopologicalEntropy`, `Dynamics.HasFiniteTopologicalEntropy`, `Dynamics.HasFiniteTopologicalEntropy.of_finite`, `Dynamics.hasFiniteTopologicalEntropy_zero_iff`, `Dynamics.zdTopologicalEntropy_shiftSpace_unitAddCircle`: Bowen–Dinaburg $\mathbb{Z}^d$ topological entropy, dimension-$0$ finiteness equivalence, and infinite entropy of $(\mathbb{T}^{\mathbb{Z}^d}, \mathbb{Z}^d)$.
- `Dynamics.periodicPts_zd_zero_eq_univ`, `Dynamics.dense_periodicPts_zd_zero`, `Dynamics.not_mul_comm_shiftSpace_perm_fin3`: standard Lean axioms $d = 0$ periodic-density base case and disconnectedness sharpness counterexample $S_3^{\mathbb{Z}}$ for Lam's theorem.

**Sources**: [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Bowen 1973](https://doi.org/10.1090/s0002-9947-1973-0338317-x), *Topological entropy for noncompact sets*; [Adler, Konheim & McAndrew 1965](https://doi.org/10.1090/s0002-9947-1965-0175106-9), *Topological entropy*; [Lam 1970](https://doi.org/10.1090/s0002-9947-1970-0263056-0), *On expansive transformation groups*


### Haar Probability Measure and Strong Mixing for Algebraic Dynamical Systems

`PaperLib.Dynamics.Algebraic.HaarMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Algebraic/HaarMixing.lean) · 32 public theorems · 5 definitions · 744 lines

Normalized Haar probability measure invariance under continuous group automorphisms, strong mixing along the cofinite filter for measure-preserving and algebraic dynamical systems, isomorphism invariance, and unconditional strong mixing of full shift spaces over compact second-countable Borel groups.

**Main declarations**

- `Dynamics.haarProbMeasure`, `Dynamics.addHaarProbMeasure`, `Dynamics.haarProbMeasure_unique`, `Dynamics.addHaarProbMeasure_unique`: normalized Haar probability measure on a compact topological (additive) group and uniqueness in the Hausdorff case.
- `Dynamics.haarProbMeasure_map_continuousMulEquiv`, `Dynamics.addHaarProbMeasure_map_continuousAddEquiv`, `Dynamics.haarProbMeasure_preimage_smul`, `Dynamics.haarProbMeasure_image_smul`, `Dynamics.addHaarProbMeasure_preimage_smul`, `Dynamics.addHaarProbMeasure_image_smul`: invariance of Haar probability measure under continuous group isomorphisms and algebraic dynamical actions.
- `Dynamics.IsMeasureMixing`, `Dynamics.IsMixing`, `Dynamics.IsAddMixing`, `Dynamics.IsMixing.of_equivariant_continuousMulEquiv`, `Dynamics.IsAddMixing.of_equivariant_continuousAddEquiv`, `Dynamics.isMixing_iff_of_equivariant_continuousMulEquiv`, `Dynamics.isAddMixing_iff_of_equivariant_continuousAddEquiv`: strong mixing along the cofinite filter on $\Gamma$ and invariance under equivariant continuous group isomorphisms.
- `Dynamics.ShiftSpace.productMeasure`, `Dynamics.haarProbMeasure_shiftSpace_eq_infinitePi`, `Dynamics.addHaarProbMeasure_shiftSpace_eq_infinitePi`, `Dynamics.isMeasureMixing_shiftSpace_productMeasure`, `Dynamics.isMixing_shiftSpace`, `Dynamics.isAddMixing_shiftSpace`: identification of the Haar probability measure on `ShiftSpace Γ S` with `Measure.infinitePi` and unconditional strong mixing of full $\Gamma$-shifts.
- `Dynamics.not_isMeasureMixing_of_trivial_smul`, `Dynamics.not_isMixing_of_trivial_smul`, `Dynamics.not_isAddMixing_of_trivial_smul`, `Dynamics.isAddMixing_shiftSpace_int_zmod2`, `Dynamics.isMixing_shiftSpace_int_circle`, `Dynamics.not_isAddMixing_zmod2_trivial`: nontrivial positive and negative witnesses for strong mixing.

**Sources**: [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*


### Laurent Module Annihilation and $L^2$ Rigidity on Mixing Torus Duals

`PaperLib.Dynamics.Algebraic.LaurentL2Annihilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Algebraic/LaurentL2Annihilation.lean) · 23 public theorems · 4 definitions · 930 lines

Harmonic-analytic and Pontryagin-dual tools underpinning Bhattacharya–Ward's affine rigidity theorem for mixing finite-entropy $\mathbb{Z}^d$-actions on compact connected abelian groups:

1. **Dual Laurent polynomial multiplication**: `PontryaginDual.laurentDualMul`, the left action $(f, \chi) \mapsto \prod_{m \in \mathrm{supp}(f)} (m \cdot \chi)^{f_m}$ of $R_d = \mathbb{Z}[u_1^{\pm 1}, \dots, u_d^{\pm 1}]$ on `PontryaginDual X` (packaged without extra global `Module` instances so downstream files may declare their own).
2. **Finite entropy forces $R_d$-torsion**: if $(X, \mathbb{Z}^d)$ has finite topological entropy, every character $\chi \in \widehat{X}$ has a nonzero annihilator $f \in R_d \setminus \{0\}$ with `laurentDualMul f χ = 1` (else $X$ admits a continuous equivariant surjection onto $\mathbb{T}^{\mathbb{Z}^d}$, contradicting finite entropy).
3. **Strong mixing forces trivial character stabilizers**: if $(X, \mathbb{Z}^d)$ is mixing and $\psi \in \widehat{X} \setminus \{1\}$, then $\gamma \cdot \psi = \psi$ implies $\gamma = 1$.
4. **Nullity of nonzero Laurent zero-loci**: for $f \in R_d \setminus \{0\}$, the trigonometric polynomial $\sum_m f_m e_m$ vanishes only on a `volume`-null subset of $\mathbb{T}^d$.
5. **$\ell^2(\mathbb{Z}^d)$ Laurent convolution annihilation**: any continuous function $\varphi \in C(X, \mathbb{C})$ satisfying $\varphi(1) = 0$ and annihilated by a nonzero $f \in R_d$ along $\mathbb{Z}^d$-translates under a mixing action is identically zero.

**Main declarations**

- `PontryaginDual.laurentDualMul`: explicit $R_d$-action on `PontryaginDual X`.
- `Dynamics.exists_ne_zero_laurentDualMul_eq_one_of_hasFiniteTopologicalEntropy`: finite topological entropy implies every character is $R_d$-torsion.
- `Dynamics.eq_one_of_precompSMul_eq_of_isMixing`: strong mixing implies trivial stabilizer in $\mathbb{Z}^d$ for nontrivial characters.
- `Dynamics.evalUnitAddTorus`, `Dynamics.volume_evalUnitAddTorus_eq_zero`: trigonometric evaluation of $f \in R_d$ on `UnitAddTorus (Fin d)` and `volume`-nullity of its zero locus for $f \ne 0$.
- `Dynamics.eq_zero_of_laurent_annihilated_of_isMixing`: vanishing of Laurent-annihilated continuous functions normalized at $1$ under strong mixing.
- Positive and sharpness witnesses `Dynamics.eq_zero_of_laurent_annihilated_shift_circle`, `Dynamics.not_eq_one_of_precompSMul_eq_trivial_circle`, and `Dynamics.not_eq_zero_of_laurent_annihilated_without_one_vanishing`.

**Sources**: [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Bhattacharya & Ward 2005](https://doi.org/10.1017/s0143385704000501), *Finite entropy characterizes topological rigidity on connected groups*


### Integer Multivariate Laurent Polynomials and Mahler Measure Lower Bounds

`PaperLib.Dynamics.Algebraic.LaurentPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Algebraic/LaurentPolynomial.lean) · 54 public theorems · 17 definitions · 726 lines

Flags: 1 formalization caveat

Algebraic and harmonic-analytic theory of integer multivariate Laurent polynomials $R_d = \mathbb{Z}[u_1^{\pm 1}, \dots, u_d^{\pm 1}] = \mathrm{AddMonoidAlgebra}\ \mathbb{Z}\ (\mathrm{Fin}\ d \to \mathbb{Z})$, unit-torus logarithmic integrability, and the universal standard Lean axioms lower bound $1 \le M(f)$ for nonzero $f \in R_d$.

**Main declarations**

- `LaurentPolynomialZ`, `LaurentPolynomialZ.monomialZ`, `LaurentPolynomialZ.uMonomial`, `LaurentPolynomialZ.isDomain`, `LaurentPolynomialZ.isNoetherianRing`, `LaurentPolynomialZ.uniqueFactorizationMonoid`, `LaurentPolynomialZ.isUnit_iff`, `LaurentPolynomialZ.dvd_int_iff`: ring $R_d$, units, Noetherianity, and UFD structure.
- `LaurentPolynomialZ.evalComplex`, `LaurentPolynomialZ.complexVariety`, `LaurentPolynomialZ.unitTorus`, `LaurentPolynomialZ.unitCubeMeasure`, `LaurentPolynomialZ.unitTorusParam`, `LaurentPolynomialZ.mahlerMeasure`: complex evaluation, unit torus, probability Haar parameterization, and Mahler measure on $R_d$.
- `LaurentPolynomialZ.integrable_log_norm_evalComplex_unitTorusParam`, `LaurentPolynomialZ.one_le_mahlerMeasure`, `LaurentPolynomialZ.mahlerMeasure_le_l1Norm`, `LaurentPolynomialZ.abs_log_mahlerMeasure_eq_log`: torus log-integrability, the universal standard Lean axioms lower bound $1 \le M(f)$ for $f \ne 0$, and the $L^1$ upper bound.

**Sources**: [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Lind, Schmidt & Ward 1990](https://doi.org/10.1007/bf01231517), *Mahler measure and entropy for commuting automorphisms of compact groups*


### Principal Algebraic Subshifts and Standard Lean axioms Topological Entropy Cases

`PaperLib.Dynamics.Algebraic.MahlerEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Algebraic/MahlerEntropy.lean) · 22 public theorems · 6 definitions · 562 lines

Principal algebraic $\mathbb{Z}^d$-subshifts $X_f \subset \mathbb{T}^{\mathbb{Z}^d}$ associated to integer Laurent polynomials $f \in R_d = \mathbb{Z}[u_1^{\pm 1}, \dots, u_d^{\pm 1}]$, topological group conjugacy $X_{k u^m} \simeq (\mathbb{Z}/|k|\mathbb{Z})^{\mathbb{Z}^d}$ for nonzero monomials, exact standard Lean axioms Bowen–Dinaburg topological entropy of finite-alphabet $\mathbb{Z}^d$-shifts and monomial principal subshifts, dimension $d = 0$ principal subshifts, and the $f = 0$ sharpness counterexample to the Mahler-measure entropy formula.

**Main declarations**

- `Dynamics.principalEval`, `Dynamics.PrincipalSubgroup`, `Dynamics.PrincipalSubshift`: principal algebraic $\mathbb{Z}^d$-subshifts $X_f \subset \mathbb{T}^{\mathbb{Z}^d}$ and their compact metrizable second-countable Borel topological group structure.
- `Dynamics.TorusTorsionSubgroup`, `Dynamics.principalMonomialContinuousAddEquivZMod`, `Dynamics.isEquivariant_principalMonomialContinuousAddEquivZMod`: $\mathbb{Z}^d$-equivariant topological group isomorphism $X_{k u^m} \simeq (\mathbb{Z}/|k|\mathbb{Z})^{\mathbb{Z}^d}$ for $k \ne 0$.
- `Dynamics.zdTopologicalEntropy_shiftSpace_finite`: exact standard Lean axioms Bowen–Dinaburg entropy $h_{\mathrm{top}}(S^{\mathbb{Z}^d}, \mathbb{Z}^d) = \log |S|$ for finite discrete uniform $S$.
- `Dynamics.zdTopologicalEntropy_principalSubshift_monomialZ`: verification (under standard Lean axioms) of $h_{\mathrm{top}}(X_{k u^m}, \mathbb{Z}^d) = \log M(k u^m) = \log |k|$ for $k \ne 0$.
- `Dynamics.zdTopologicalEntropy_principalSubshift_zero_dim`: verification (under standard Lean axioms) of $h_{\mathrm{top}}(X_f, \mathbb{Z}^0) = \log M(f)$ for nonzero $f \in R_0 \cong \mathbb{Z}$.
- `Dynamics.zdTopologicalEntropy_principalSubshift_zero_poly_ne`: sharpness witness showing $h_{\mathrm{top}}(X_0, \mathbb{Z}^d) = \top \ne \log M(0)$ for $1 \le d$.

**Sources**: [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Lind, Schmidt & Ward 1990](https://doi.org/10.1007/bf01231517), *Mahler measure and entropy for commuting automorphisms of compact groups*


### Surjunctivity, Closed-Manifold Incompressibility, and Residually Finite Shifts

`PaperLib.Dynamics.Algebraic.Surjunctivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Algebraic/Surjunctivity.lean) · 60 public theorems · 17 definitions · 767 lines

Foundational theory of equivariant maps, surjunctive dynamical systems, topological incompressibility, closed topological manifold incompressibility, full shift spaces $S^\Gamma$, and surjunctivity of residually finite shifts over finite-power-incompressible and closed-manifold alphabets.

**Main declarations**

- `Dynamics.IsEquivariant`, `Dynamics.IsSurjunctive`, `Dynamics.IsSurjunctive.isHomeomorph`, `Dynamics.IsSurjunctive.toHomeomorph`: equivariance, surjunctivity, and compact Hausdorff homeomorphism upgrades.
- `Topology.IsIncompressible`, `Topology.not_isIncompressible_Icc`, `Topology.not_isIncompressible_cantorSet`, `Topology.IsIncompressible.of_compact_locallyConnected_isOpenMap`, `Topology.IsIncompressible.of_compact_manifold`: incompressibility, compressible witnesses, and closed topological manifold incompressibility via `ChartedSpace.isOpenMap_of_continuous_injective`.
- `Dynamics.ShiftSpace`, `Dynamics.ShiftSpace.isSurjunctive_of_residuallyFinite_of_isIncompressible_pi`, `Dynamics.ShiftSpace.isSurjunctive_of_residuallyFinite_of_compact_manifold`: full shift spaces $S^\Gamma$ and surjunctivity for residually finite groups over finite-power-incompressible and closed-manifold alphabets.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; Munkres 2000, *Topology*; [Gottschalk 1973](https://doi.org/10.1007/bfb0061728), *Some general dynamical notions*


