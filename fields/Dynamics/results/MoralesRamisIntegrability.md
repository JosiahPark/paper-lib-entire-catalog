# Morales Ramis Integrability

Area `PaperLib.Dynamics.MoralesRamisIntegrability` of DeepMind's PaperLib: 23 modules, 488 public theorems, 132 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicDerivations` | 2 | Derivations on Finitely Generated Extensions and Algebraic Varieties |
| `AnalyticTaylorSeries` | 38 | Complex Phase-Space Equivalence and Analytic Taylor Power Series |
| `Corollaries` | 22 | Extended Morales–Ramis–Simó Obstructions, Special-Degree Spectra, and Transfer Corollaries |
| `DarbouxMonodromy` | 3 | Darboux-Curve Monodromy and Virtual Abelianity of Yoshida's Hypergeometric Group |
| `Defs` | 44 | Complex Homogeneous Natural Hamiltonians, Darboux Points, and Yoshida Coefficients |
| `HamiltonianFlow` | 1 | Local Complex Hamiltonian Flows and First-Integral Transport Along Curves |
| `HamiltonianVectorField` | 25 | Complex Hamiltonian Vector Fields, ODE Primitives, and Meromorphic Transport Helpers |
| `HomogeneousTheorem` | 41 | The Morales–Ramis–Simó Criterion and Non-Integrability Classifications |
| `HypergeometricMonodromy` | 16 | Hypergeometric Monodromy of Yoshida's Normal Variational Equation |
| `IntegrabilityTransfer` | 14 | Domain Restriction, One-DOF Integrability, Shift Invariance, and Homothety Scaling |
| `IsoscelesThreeBody` | 19 | The Complexified Planar Isosceles Three-Body Problem |
| `KimuraTable` | 61 | The Morales–Ramis–Simó Table, Kimura's Hypergeometric Criterion, and Shibayama's Bound |
| `KleinSubgroups` | 15 | $\mathrm{SU}(2)$ Unitarization and Klein Pole-Counting for $\mathrm{SL}_2(\mathbb{C})$ |
| `LinearOdeMonodromy` | 11 | Path Monodromy, Local Holomorphic Fundamental Matrices, and Homotopy Invariance |
| `LinearOdeTransport` | 24 | Linear Matrix ODEs and Fundamental Transport Matrices |
| `LiouvilleIntegrability` | 45 | Complex Phase Space, Poisson Brackets, and Meromorphic Liouville Integrability |
| `MoralesRamisProof` | 1 | Assembly of the Morales–Ramis–Simó Homogeneous Potential Integrability Theorem |
| `Sl2Kimura` | 1 | Kimura Classification for Virtually Abelian $\mathrm{SL}_2(\mathbb{C})$ Monodromy |
| `SymplecticStabilizer` | 22 | Symplectic Rational Stabilizer and Virtual Abelianity |
| `TableStructure` | 36 | Structural Properties, Duality, and Degree Classifications of the Morales–Ramis–Simó Table |
| `YoshidaPotential` | 25 | Yoshida's Homogeneous Quartic Potential |
| `ZiglinLemma` | 1 | Ziglin's Lemma for Complex-Meromorphic Liouville Families |
| `ZiglinReduction` | 21 | Power-Series Algebraic Reduction for Ziglin's Lemma |

### Derivations on Finitely Generated Extensions and Algebraic Varieties

`PaperLib.Dynamics.MoralesRamisIntegrability.AlgebraicDerivations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/AlgebraicDerivations.lean) · 2 public theorems · 2 definitions · 725 lines

Characteristic-zero derivation extension lemmas over $\mathbb{C}$ and their consequence that a polynomial whose differential vanishes on the Zariski tangent space at every point of an irreducible affine variety over $\mathbb{C}$ is constant on that variety.

**Main declarations**

- `Dynamics.exists_derivation_of_algIndep`: over $\mathbb{C}$, any finitely generated field extension admits a $\mathbb{C}$-derivation taking prescribed values on a finite algebraically independent family.
- `Dynamics.aeval_eq_const_of_pderiv_vanish`: a polynomial whose differential vanishes on the Zariski tangent space at every point of the zero locus of a prime ideal $P \subset \mathbb{C}[x_\sigma]$ is constant on the zero locus of $P$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*


### Complex Phase-Space Equivalence and Analytic Taylor Power Series

`PaperLib.Dynamics.MoralesRamisIntegrability.AnalyticTaylorSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/AnalyticTaylorSeries.lean) · 38 public theorems · 8 definitions · 1,177 lines

Flags: 1 formalization caveat

Canonical continuous linear equivalence between complex phase space `(\mathrm{Fin}\, n \to \mathbb{C}) \times (\mathrm{Fin}\, n \to \mathbb{C})` and `(\mathrm{Fin}\, n \oplus \mathrm{Fin}\, n) \to \mathbb{C}`, homogeneous polynomial components of multivariate formal power series, Taylor power series of complex-analytic germs at the origin with ring-homomorphism and partial-derivative compatibilities, and radial leading-term limits under differentiable maps fixing the origin.

**Main declarations**

- `Dynamics.phaseEquiv`, `Dynamics.matToPhaseCLM`, `Dynamics.glToPhaseCLE`: canonical identification of phase space with $\mathbb{C}^{2n}$ and matrix actions as continuous linear maps and equivalences.
- `Dynamics.degFinset`, `Dynamics.homogPoly`, `Dynamics.homogPoly_mul_of_le_order`, `Dynamics.pderiv_homogPoly`: degree-$d$ homogeneous polynomial components of `MvPowerSeries σ ℂ`.
- `Dynamics.taylorSeries`, `Dynamics.aeval_homogPoly_taylorSeries`, `Dynamics.taylorSeries_eq_zero_iff`, `Dynamics.taylorSeries_add`, `Dynamics.taylorSeries_mul`, `Dynamics.taylorSeries_pderiv`: Taylor formal power series of analytic germs at $0$ and algebraic/differential compatibilities.
- `Dynamics.tendsto_radial_comp_homogPoly`: radial leading-term limit under a map fixing $0$ with a given Fréchet derivative at $0$.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Ilyashenko & Yakovenko 2007](https://doi.org/10.1090/gsm/086), *Lectures on Analytic Differential Equations*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Ziglin 1982](https://doi.org/10.1007/bf01081586), *Branching of solutions and nonexistence of first integrals in Hamiltonian mechanics. I*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*


### Extended Morales–Ramis–Simó Obstructions, Special-Degree Spectra, and Transfer Corollaries

`PaperLib.Dynamics.MoralesRamisIntegrability.Corollaries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/Corollaries.lean) · 22 public theorems · 0 definitions · 380 lines

This module derives consequences of the Morales–Ramis–Simó homogeneous potential integrability theorem (`Dynamics.inMoralesRamisTable_of_isMeromorphicallyIntegrable`), combining the table structure of `PaperLib.Dynamics.MoralesRamisIntegrability.TableStructure` with the subdomain transfer laws of `PaperLib.Dynamics.MoralesRamisIntegrability.IntegrabilityTransfer`: Kimura and real-slice contrapositives, rationality and non-real obstructions, strict discriminant positivity, non-square rational discriminant exclusion, strict Shibayama bounds, positive- and negative-degree sign bounds, special-degree ($k \in \{1, 4, -4\}$) and high-degree ($|k| > 5$) spectra, subcone non-integrability transfer, and global Yoshida and isosceles classifications.

**Main declarations**

- `Dynamics.not_isMeromorphicallyIntegrable_of_not_satisfiesKimuraYoshidaTable`, `Dynamics.not_isMeromorphicallyIntegrable_of_not_inRealMoralesRamisTable`
- `Dynamics.exists_rat_of_isMeromorphicallyIntegrable`, `Dynamics.im_eq_zero_of_isMeromorphicallyIntegrable`, `Dynamics.not_isMeromorphicallyIntegrable_of_im_ne_zero`
- `Dynamics.moralesRamisDiscriminant_pos_of_isMeromorphicallyIntegrable`, `Dynamics.not_isMeromorphicallyIntegrable_of_moralesRamisDiscriminant_nonpos`, `Dynamics.not_isMeromorphicallyIntegrable_of_not_exists_rat_sq_discriminant`, `Dynamics.strict_shibayama_bound_of_isMeromorphicallyIntegrable`, `Dynamics.not_isMeromorphicallyIntegrable_of_le_shibayama`
- `Dynamics.yoshida_nonneg_of_isMeromorphicallyIntegrable_of_pos`, `Dynamics.not_isMeromorphicallyIntegrable_of_neg_of_pos`, `Dynamics.yoshida_le_one_of_isMeromorphicallyIntegrable_of_neg`, `Dynamics.not_isMeromorphicallyIntegrable_of_one_lt_of_neg`, `Dynamics.not_isMeromorphicallyIntegrable_of_one_lt_neg_one`
- `Dynamics.exists_int_yoshida_one_of_isMeromorphicallyIntegrable`, `Dynamics.inMoralesRamisTable_four_of_isMeromorphicallyIntegrable`, `Dynamics.inMoralesRamisTable_neg_four_of_isMeromorphicallyIntegrable`, `Dynamics.reducible_or_dihedral_of_isMeromorphicallyIntegrable_of_five_lt_natAbs`
- `Dynamics.not_isMeromorphicallyIntegrable_of_subcone`, `Dynamics.isMeromorphicallyIntegrable_yoshidaQuartic_univ_iff`, `Dynamics.not_isMeromorphicallyIntegrable_isoscelesThreeBody_of_superset`

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*; [Yoshida 1987](https://doi.org/10.1016/0167-2789(87)90050-9), *A criterion for the non-existence of an additional integral in Hamiltonian systems with a homogeneous potential*; [Maciejewski & Przybylska 2005](https://doi.org/10.1063/1.1917311), *Darboux points and integrability of Hamiltonian systems with homogeneous polynomial potential*


### Darboux-Curve Monodromy and Virtual Abelianity of Yoshida's Hypergeometric Group

`PaperLib.Dynamics.MoralesRamisIntegrability.DarbouxMonodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/DarbouxMonodromy.lean) · 3 public theorems · 12 definitions · 1,398 lines

This module bridges complex-meromorphic Liouville integrability of a degree-$k$ homogeneous natural Hamiltonian $H(p, q) = \frac{1}{2}\sum p_i^2 + U(q)$ along a complex Darboux straight-line integral curve $(\psi(t) c, \varphi(t) c)$ to virtual abelianity of the lifted monodromy subgroup `Subgroup.map (yoshidaMonodromyHom hk lam) (liftingSubgroup k)` in $\mathrm{GL}_2(\mathbb{C})$.

**Main declarations**

- `Dynamics.complexGrad_smul_darboux`: scaling law $\nabla U(\zeta c) = \zeta^{k - 1} c$ along a Darboux ray.
- `Dynamics.complexHessian_smul_apply`: scaling law $D^2 U(\zeta c)(v) = \zeta^{k - 2} D^2 U(c)(v)$ for a degree-$k$ complex-homogeneous analytic potential on an open scaling cone.
- `Dynamics.virtuallyAbelian_yoshidaMonodromy_of_isMeromorphicallyIntegrable`: virtual abelianity of the image of `Dynamics.liftingSubgroup k` under `Dynamics.yoshidaMonodromyHom hk lam` for any Yoshida coefficient $\lambda$ at a complex Darboux point of a complex-meromorphically Liouville integrable homogeneous potential.

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*; [Yoshida 1987](https://doi.org/10.1016/0167-2789(87)90050-9), *A criterion for the non-existence of an additional integral in Hamiltonian systems with a homogeneous potential*


### Complex Homogeneous Natural Hamiltonians, Darboux Points, and Yoshida Coefficients

`PaperLib.Dynamics.MoralesRamisIntegrability.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/Defs.lean) · 44 public theorems · 9 definitions · 618 lines

Foundational definitions, complex Euler homogeneity identities, and non-vacuity/separation witnesses for complex homogeneous potentials and natural Hamiltonian systems:

- Open $\mathbb{C}^\times$-scaling cones (`Dynamics.IsOpenScalingCone`) and integer-degree complex homogeneity (`Dynamics.IsComplexHomogeneousOn`) on general $\mathbb{C}$-scaling carriers, with the punctured-space specialization `Dynamics.isOpenScalingCone_ne_zero` on nontrivial normed $\mathbb{C}$-spaces and `Dynamics.isOpenScalingCone_puncturedPlane` on $\mathbb{C}^2$.
- Coordinate complex kinetic energy (`Dynamics.complexKineticEnergy`), natural $n$-degree-of-freedom Hamiltonians (`Dynamics.naturalHamiltonian`), complex coordinate gradient (`Dynamics.complexGrad`), complex Hessian linear endomorphism (`Dynamics.complexHessian`), complex Darboux points (`Dynamics.IsDarbouxPoint`), and Yoshida coefficients (`Dynamics.IsYoshidaCoefficient`).
- Normed-space complex Euler homogeneity identities (`Dynamics.fderiv_apply_self_of_isComplexHomogeneousOn`, `Dynamics.fderiv_smul_apply_of_isComplexHomogeneousOn`, `Dynamics.fderiv_fderiv_apply_self_of_isComplexHomogeneousOn`), coordinate Hessian specializations (`Dynamics.complexHessian_apply_self_of_isComplexHomogeneousOn`, `Dynamics.complexHessian_apply_of_isDarbouxPoint`, `Dynamics.complexHessian_symm_of_analyticAt`), and the unconditional radial Yoshida eigenvalue $k - 1$ at every complex Darboux point (`Dynamics.isYoshidaCoefficient_radial_of_isDarbouxPoint`).
- Domain-authentic positive and negative separation witnesses on $\mathbb{C}^2$ for all four core predicates.

**Main declarations**

- `Dynamics.IsOpenScalingCone`, `Dynamics.isOpenScalingCone_ne_zero`, `Dynamics.isOpenScalingCone_puncturedPlane`: open $\mathbb{C}^\times$-scaling cones and punctured normed-space instances.
- `Dynamics.IsComplexHomogeneousOn`, `Dynamics.complexKineticEnergy`, `Dynamics.naturalHamiltonian`: integer-degree complex homogeneity and natural complex Hamiltonians $H(p, q) = \frac{1}{2}\sum_i p_i^2 + U(q)$.
- `Dynamics.complexGrad`, `Dynamics.complexHessian`, `Dynamics.IsDarbouxPoint`, `Dynamics.IsYoshidaCoefficient`: complex coordinate gradient $\nabla U$, complex Hessian endomorphism $D^2 U(c)$, Darboux points $\nabla U(c) = c$, and Yoshida coefficients.
- `Dynamics.fderiv_apply_self_of_isComplexHomogeneousOn`, `Dynamics.fderiv_smul_apply_of_isComplexHomogeneousOn`, `Dynamics.fderiv_fderiv_apply_self_of_isComplexHomogeneousOn`, `Dynamics.complexHessian_apply_self_of_isComplexHomogeneousOn`, `Dynamics.complexHessian_apply_of_isDarbouxPoint`, `Dynamics.isYoshidaCoefficient_radial_of_isDarbouxPoint`, `Dynamics.complexHessian_symm_of_analyticAt`: complex Euler homogeneity identities, unconditional radial Yoshida coefficient $k - 1$, and complex Hessian symmetry.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Perelomov 1990](https://doi.org/10.1007/978-3-0348-9257-5), *Integrable Systems of Classical Mechanics and Lie Algebras*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Yoshida 1987](https://doi.org/10.1016/0167-2789(87)90050-9), *A criterion for the non-existence of an additional integral in Hamiltonian systems with a homogeneous potential*; [Maciejewski & Przybylska 2005](https://doi.org/10.1063/1.1917311), *Darboux points and integrability of Hamiltonian systems with homogeneous polynomial potential*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*


### Local Complex Hamiltonian Flows and First-Integral Transport Along Curves

`PaperLib.Dynamics.MoralesRamisIntegrability.HamiltonianFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/HamiltonianFlow.lean) · 1 public theorems · 0 definitions · 826 lines

This module proves `Dynamics.exists_hamFlow_along_curve`: along any $C^1$ complex-time reparameterized trajectory $Z : [0, 1] \to \mathbb{C}^n \times \Omega$ of a natural complex Hamiltonian system $H(p, q) = \frac{1}{2}\sum_j p_j^2 + U(q)$, there exist a local holomorphic flow $\Phi_t$ around $Z(0)$ and a symplectic fundamental variational matrix $M(t)$ such that $D\Phi_1(Z(0)) = M(1)$ and $\Phi_1$ locally preserves every complex-meromorphic first integral of $H$ across the singular locus.

**Main declarations**

- `Dynamics.exists_hamFlow_along_curve`: existence of the local holomorphic Hamiltonian flow $\Phi_t$, its symplectic variational matrix $M(t)$, and local invariance of every complex-meromorphic first integral.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Ilyashenko & Yakovenko 2007](https://doi.org/10.1090/gsm/086), *Lectures on Analytic Differential Equations*; [Ziglin 1982](https://doi.org/10.1007/bf01081586), *Branching of solutions and nonexistence of first integrals in Hamiltonian mechanics. I*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*


### Complex Hamiltonian Vector Fields, ODE Primitives, and Meromorphic Transport Helpers

`PaperLib.Dynamics.MoralesRamisIntegrability.HamiltonianVectorField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/HamiltonianVectorField.lean) · 25 public theorems · 5 definitions · 1,044 lines

This module defines the complex Hamiltonian vector field $X_H(p, q) = (-\nabla U(q), p)$ and its $2n \times 2n$ linearization matrix, proves infinitesimal symplecticity and the Poisson-bracket directional derivative identity, establishes matrix linear ODE and tube-ODE existence lemmas on $[0, 1]$, and proves the identity-theorem and local-diffeomorphism composition stability lemmas for complex-meromorphic first integrals.

**Main declarations**

- `Dynamics.hamVec`, `Dynamics.hamMatrix`: the Hamiltonian vector field and its $2n \times 2n$ linearization matrix.
- `Dynamics.analyticOnNhd_hamVec`, `Dynamics.hasStrictFDerivAt_hamVec`, `Dynamics.hamMatrix_infinitesimalSymplectic`, `Dynamics.complexPoissonBracket_naturalHamiltonian`: analyticity, Fréchet derivative, infinitesimal symplecticity, and Poisson-bracket identity.
- `Dynamics.exists_mat_linearODE_Icc`, `Dynamics.gronwall_ode_dist`, `Dynamics.exists_tube_ode_steps`: ODE existence and Grönwall comparison lemmas.
- `Dynamics.analytic_ball_zero_of_open_subset`, `Dynamics.meromorphic_poisson_num_eq_zero`, `Dynamics.meromorphic_eq_trans`, `Dynamics.meromorphicFirstIntegral_comp_invariance`: analytic continuation and composition stability of local meromorphic first-integral invariance.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Meyer & Offin 2017](https://doi.org/10.1007/978-3-319-53691-0), *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Ilyashenko & Yakovenko 2007](https://doi.org/10.1090/gsm/086), *Lectures on Analytic Differential Equations*; [Ziglin 1982](https://doi.org/10.1007/bf01081586), *Branching of solutions and nonexistence of first integrals in Hamiltonian mechanics. I*


### The Morales–Ramis–Simó Criterion and Non-Integrability Classifications

`PaperLib.Dynamics.MoralesRamisIntegrability.HomogeneousTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/HomogeneousTheorem.lean) · 41 public theorems · 9 definitions · 964 lines

This module assembles the geometric, symplectic, and hypergeometric machinery of complex homogeneous natural Hamiltonians into the canonical Morales–Ramis–Simó homogeneous potential integrability theorem, its unconditional regimes, general non-integrability criteria, Shibayama's bound, Yoshida's complete quartic integrability dichotomy, and universal non-integrability of the planar isosceles three-body problem:

1. **The Morales–Ramis–Simó Criterion and Canonical Homogeneous Potential Theorem**: `Dynamics.SatisfiesMoralesRamisAt` formulates the pointwise Morales–Ramis–Simó implication at integer degree $k \in \mathbb{Z}$ for a potential $U : \mathbb{C}^n \to \mathbb{C}$ on $\Omega \subseteq \mathbb{C}^n$. The canonical theorem `Dynamics.inMoralesRamisTable_of_isMeromorphicallyIntegrable` (and its pointwise bridge `Dynamics.satisfiesMoralesRamisAt_of_ne_zero`) establishes the Morales–Ramis–Simó homogeneous potential integrability theorem across all $n \ge 1$ and nonzero integer degrees $k \in \mathbb{Z} \setminus \{0\}$.
2. **Unconditional Morales–Ramis–Simó Regimes (under standard Lean axioms)**: In $n = 1$ degree of freedom (`Dynamics.eq_sub_one_of_isDarbouxPoint_fin_one`, `Dynamics.inMoralesRamisTable_of_isDarbouxPoint_fin_one`, `Dynamics.satisfiesMoralesRamisAt_fin_one`) and at the dihedral degrees $k = \pm 2$ in arbitrary dimension (`Dynamics.satisfiesMoralesRamisAt_two`, `Dynamics.satisfiesMoralesRamisAt_neg_two`, `Dynamics.satisfiesMoralesRamisAt_of_eq_two_or_neg_two`), the criterion holds unconditionally.
3. **General Non-Integrability Criteria, Irrationality Obstruction, and Shibayama's Bound**: Both pointwise ((under standard Lean axioms) under `Dynamics.SatisfiesMoralesRamisAt`) and globally (via `Dynamics.inMoralesRamisTable_of_isMeromorphicallyIntegrable`), integrability implies complex and real table membership, Kimura hypergeometric solvability, rational-square discriminants for $k \notin \{0, 2, -2\}$ (ruling out irrational real Yoshida coefficients), Shibayama's bound $-\frac{1}{8}(k + 2)^2 \le (\lambda - 1)k$, and the $k = -1$ bounds $\lambda = -\frac{1}{2}p(p - 3) \le 1 < \frac{9}{8}$.
4. **Complete Yoshida Quartic Dichotomy and Planar Isosceles Non-Integrability**: Yoshida's quartic potential $U_\varepsilon$ on any open scaling cone $\Omega \subseteq \mathbb{C}^2$ containing $\mathbb{C}^2 \setminus \{0\}$ is complex-meromorphically Liouville integrable if and only if $\varepsilon \in \{0, 1, 3\}$, and `Dynamics.isoscelesThreeBodyPotential` is non-integrable on `Dynamics.isoscelesThreeBodyCone` for every positive mass ratio $\alpha > 0$.

**Main declarations**

- `Dynamics.SatisfiesMoralesRamisAt`, `Dynamics.SatisfiesMoralesRamisAt.inMoralesRamisTable`, `Dynamics.inMoralesRamisTable_of_isMeromorphicallyIntegrable`, `Dynamics.satisfiesMoralesRamisAt_of_ne_zero`
- `Dynamics.eq_sub_one_of_isDarbouxPoint_fin_one`, `Dynamics.inMoralesRamisTable_of_isDarbouxPoint_fin_one`, `Dynamics.satisfiesMoralesRamisAt_fin_one`, `Dynamics.satisfiesMoralesRamisAt_two`, `Dynamics.satisfiesMoralesRamisAt_neg_two`, `Dynamics.satisfiesMoralesRamisAt_of_eq_two_or_neg_two`
- `Dynamics.not_integrable_of_satisfiesMoralesRamisAt`, `Dynamics.satisfiesKimuraYoshidaTable_of_isMeromorphicallyIntegrable`, `Dynamics.inRealMoralesRamisTable_of_isMeromorphicallyIntegrable`, `Dynamics.not_isMeromorphicallyIntegrable_of_not_inMoralesRamisTable`, `Dynamics.exists_rat_sq_discriminant_of_isMeromorphicallyIntegrable`, `Dynamics.not_isMeromorphicallyIntegrable_of_irrational`, `Dynamics.shibayama_bound_of_isMeromorphicallyIntegrable`, `Dynamics.not_isMeromorphicallyIntegrable_of_lt_shibayama`, `Dynamics.exists_int_yoshida_neg_one_of_isMeromorphicallyIntegrable`, `Dynamics.yoshida_le_one_of_isMeromorphicallyIntegrable_neg_one`, `Dynamics.yoshida_lt_nine_eighths_of_isMeromorphicallyIntegrable_neg_one`
- `Dynamics.not_isMeromorphicallyIntegrable_yoshidaQuartic_of_ne`, `Dynamics.not_isMeromorphicallyIntegrable_yoshidaQuartic_punctured`, `Dynamics.not_isMeromorphicallyIntegrable_yoshidaQuartic_univ`, `Dynamics.isMeromorphicallyIntegrable_yoshidaQuartic_iff`, `Dynamics.isMeromorphicallyIntegrable_yoshidaQuartic_punctured_iff`, `Dynamics.not_isMeromorphicallyIntegrable_yoshidaQuartic_two`, `Dynamics.not_isMeromorphicallyIntegrable_isoscelesThreeBody`, `Dynamics.not_isMeromorphicallyIntegrable_isoscelesThreeBody_one`
- `Dynamics.exists_nontrivial_satisfiesMoralesRamisAt`, `Dynamics.exists_nontrivial_not_satisfiesMoralesRamisAt`

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*; [Yoshida 1987](https://doi.org/10.1016/0167-2789(87)90050-9), *A criterion for the non-existence of an additional integral in Hamiltonian systems with a homogeneous potential*; [Morales-Ruiz, Ramis & Simó 2007](https://doi.org/10.1016/j.ansens.2007.09.002), *Integrability of Hamiltonian systems and differential Galois groups of higher variational equations*


### Hypergeometric Monodromy of Yoshida's Normal Variational Equation

`PaperLib.Dynamics.MoralesRamisIntegrability.HypergeometricMonodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/HypergeometricMonodromy.lean) · 16 public theorems · 15 definitions · 1,431 lines

Flags: 1 formalization caveat

This module computes the exact monodromy traces and determinants of Yoshida's hypergeometric first-order matrix ODE on $\mathbb{C} \setminus \{0, 1\}$, normalizes the generating monodromy matrices into $\mathrm{SL}_2(\mathbb{C})$ on the finite-index lifting subgroup `Dynamics.liftingSubgroup`, and reduces virtual abelianness of the lifted hypergeometric monodromy to membership in `Dynamics.InMoralesRamisTable` via `Dynamics.kimura_of_sl2_virtuallyAbelian`.

**Main declarations**

- `Dynamics.yoshidaMatrix`: the $2 \times 2$ Fuchsian connection matrix of Yoshida's hypergeometric equation on $\mathbb{C} \setminus \{0, 1\}$.
- `Dynamics.baseLoop0`, `Dynamics.baseLoop1`: standard generating loops at $z_* = 1/2$ encircling $0$ and $1$.
- `Dynamics.yoshidaMonodromy0`, `Dynamics.yoshidaMonodromy1`, `Dynamics.yoshidaMonodromyHom`: the fundamental-group monodromy representation into $\mathrm{GL}_2(\mathbb{C})$.
- `Dynamics.liftingHom`, `Dynamics.liftingSubgroup`: the finite-index kernel subgroup of $F_2$ on which both the $\mathrm{SL}_2(\mathbb{C})$ scalar multipliers and the Darboux curve sheet lifts trivialize.
- `Dynamics.inMoralesRamisTable_of_yoshidaMonodromy_virtuallyAbelian`: virtual abelianness of the image of `Dynamics.liftingSubgroup` under `Dynamics.yoshidaMonodromyHom` forces `Dynamics.InMoralesRamisTable k lam` for all $k \notin \{0, 2, -2\}$.

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Ilyashenko & Yakovenko 2007](https://doi.org/10.1090/gsm/086), *Lectures on Analytic Differential Equations*; [Yoshida 1987](https://doi.org/10.1016/0167-2789(87)90050-9), *A criterion for the non-existence of an additional integral in Hamiltonian systems with a homogeneous potential*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*; [Kimura 1970](https://doi.org/10.24546/0100498821), *On Riemann’s Equations which are Solvable by Quadratures*


### Domain Restriction, One-DOF Integrability, Shift Invariance, and Homothety Scaling

`PaperLib.Dynamics.MoralesRamisIntegrability.IntegrabilityTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/IntegrabilityTransfer.lean) · 14 public theorems · 1 definitions · 401 lines

Under standard Lean axioms, structural transfer laws for complex-meromorphic functions, first integrals, Liouville families, meromorphic Liouville integrability, Darboux points, and Yoshida coefficients:

- **Open-Subdomain Restriction**: `Dynamics.IsComplexMeromorphicOn.mono`, `Dynamics.IsComplexMeromorphicFirstIntegral.mono`, `Dynamics.IsMeromorphicLiouvilleFamily.mono`, `Dynamics.IsMeromorphicallyIntegrable.mono`, and `Dynamics.not_isMeromorphicallyIntegrable_of_subset` restrict meromorphicity, first integrals, Liouville families, and meromorphic integrability to open subdomains (contrapositively lifting non-integrability from open subdomains).
- **Unconditional One-Degree-of-Freedom Integrability**: `Dynamics.isMeromorphicallyIntegrable_fin_one` proves that every complex-analytic potential on an open subset $\Omega \subseteq \mathbb{C}^1$ is unconditionally complex-meromorphically Liouville integrable on $\Omega$.
- **Constant Potential Shift Invariance**: `Dynamics.complexGrad_add_const`, `Dynamics.complexHessian_add_const`, `Dynamics.isDarbouxPoint_add_const_iff`, `Dynamics.isYoshidaCoefficient_add_const_iff`, and `Dynamics.isMeromorphicallyIntegrable_add_const_iff` establish invariance of gradients, Hessians, Darboux points, Yoshida coefficients, and meromorphic Liouville integrability under adding a complex constant $a \in \mathbb{C}$ to the potential.
- **Homothety Scaling**: `Dynamics.complexHessian_smul_of_isComplexHomogeneousOn`, `Dynamics.IsDarbouxPoint.smul_of_zpow_eq_one`, and `Dynamics.isYoshidaCoefficient_smul_iff_of_zpow_eq_one` establish the degree-$(k - 2)$ scaling law for the complex Hessian along nonzero rays in an open scaling cone and the invariance of Darboux points and Yoshida spectra under scaling by $(k - 2)$-th roots of unity.

**Main declarations**

- `Dynamics.IsComplexMeromorphicOn.mono`, `Dynamics.IsComplexMeromorphicFirstIntegral.mono`, `Dynamics.IsMeromorphicLiouvilleFamily.mono`, `Dynamics.IsMeromorphicallyIntegrable.mono`, `Dynamics.not_isMeromorphicallyIntegrable_of_subset`: open-subdomain restriction and non-integrability lifting.
- `Dynamics.isMeromorphicallyIntegrable_fin_one`: unconditional one-degree-of-freedom meromorphic Liouville integrability.
- `Dynamics.complexGrad_add_const`, `Dynamics.complexHessian_add_const`, `Dynamics.isDarbouxPoint_add_const_iff`, `Dynamics.isYoshidaCoefficient_add_const_iff`, `Dynamics.isMeromorphicallyIntegrable_add_const_iff`: constant potential shift invariance.
- `Dynamics.complexHessian_smul_of_isComplexHomogeneousOn`, `Dynamics.IsDarbouxPoint.smul_of_zpow_eq_one`, `Dynamics.isYoshidaCoefficient_smul_iff_of_zpow_eq_one`: homothety scaling of complex Hessians, Darboux points, and Yoshida coefficients.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a4), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*; [Maciejewski & Przybylska 2005](https://doi.org/10.1063/1.1917311), *Darboux points and integrability of Hamiltonian systems with homogeneous polynomial potential*


### The Complexified Planar Isosceles Three-Body Problem

`PaperLib.Dynamics.MoralesRamisIntegrability.IsoscelesThreeBody` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/IsoscelesThreeBody.lean) · 19 public theorems · 3 definitions · 561 lines

Flags: 2 formalization caveats

This module develops the complex-analytic geometry, Euler collinear Darboux point, transverse Yoshida coefficient, and arithmetic Morales–Ramis–Simó table exclusion for the planar Newtonian isosceles three-body problem with real mass-ratio parameter $\alpha = m_3 / m$:

1. **Complexified Aspect Ratio, Scaling Cone, and Potential**: the dimensionless aspect-ratio expression $w_\alpha(q_0, q_1) = \frac{\alpha q_0^2 + (\alpha + 2) q_1^2}{\alpha q_0^2}$ (`Dynamics.isoscelesAspectTerm`), the slit-plane configuration cone $\Omega_\alpha \subseteq \mathbb{C}^2$ (`Dynamics.isoscelesThreeBodyCone`), and the single-valued principal-branch potential $U_\alpha^{\mathrm{iso}}(q_0, q_1) = -q_0^{-1} - 4\alpha q_0^{-1} w_\alpha(q_0, q_1)^{-1/2}$ (`Dynamics.isoscelesThreeBodyPotential`).
2. **Scaling Cone, Homogeneity, Analyticity, and Physical Real-Slice Agreement**: for nonzero mass ratio $\alpha \ne 0$, $\Omega_\alpha$ is an open $\mathbb{C}^\times$-scaling cone (`Dynamics.isOpenScalingCone_isoscelesThreeBodyCone`) on which $U_\alpha^{\mathrm{iso}}$ is complex-analytic (`Dynamics.analyticOnNhd_isoscelesThreeBodyPotential`) and complex-homogeneous of degree $-1$ (`Dynamics.isComplexHomogeneousOn_isoscelesThreeBodyPotential`); on $(0, \infty) \times \mathbb{R}$ for $\alpha > 0$, $(q_0, q_1) \in \Omega_\alpha$ (`Dynamics.ofReal_mem_isoscelesThreeBodyCone`) and $U_\alpha^{\mathrm{iso}}$ agrees with $-q_0^{-1} - 4\alpha^{3/2} / \sqrt{\alpha q_0^2 + (\alpha + 2) q_1^2}$ (`Dynamics.isoscelesThreeBodyPotential_real_eq`).
3. **Euler Collinear Darboux Point and Arithmetic Exclusion**: for every $\alpha > 0$, $U_\alpha^{\mathrm{iso}}$ admits a collinear complex Darboux point $c = (c_0, 0) \in \Omega_\alpha$ satisfying $c_0^3 = 1 + 4\alpha$ with transverse eigenvector $e_1 = (0, 1)$ and Yoshida coefficient $\frac{8 + 4\alpha}{1 + 4\alpha} > 1$ (`Dynamics.exists_collinear_isDarbouxPoint_isoscelesThreeBody`, `Dynamics.exists_isDarbouxPoint_isoscelesThreeBody`), excluded from the real and complex Morales–Ramis–Simó tables at degree $k = -1$ (`Dynamics.not_inRealMoralesRamisTable_isoscelesThreeBody`, `Dynamics.not_inMoralesRamisTable_isoscelesThreeBody`).

**Main declarations**

- `Dynamics.isoscelesAspectTerm`, `Dynamics.isoscelesThreeBodyCone`, `Dynamics.isoscelesThreeBodyPotential`: complexified aspect-ratio expression $w_\alpha$, slit-plane configuration cone $\Omega_\alpha$, and degree-$-1$ potential $U_\alpha^{\mathrm{iso}}$.
- `Dynamics.isOpenScalingCone_isoscelesThreeBodyCone`, `Dynamics.isComplexHomogeneousOn_isoscelesThreeBodyPotential`, `Dynamics.analyticOnNhd_isoscelesThreeBodyPotential`: open $\mathbb{C}^\times$-cone structure, degree-$-1$ complex homogeneity, and complex analyticity on $\Omega_\alpha$.
- `Dynamics.ofReal_mem_isoscelesThreeBodyCone`, `Dynamics.isoscelesThreeBodyPotential_real_eq`: inclusion of $(0, \infty) \times \mathbb{R}$ in $\Omega_\alpha$ and exact agreement with the real planar isosceles gravitational potential for $\alpha > 0$.
- `Dynamics.exists_collinear_isDarbouxPoint_isoscelesThreeBody`, `Dynamics.exists_isDarbouxPoint_isoscelesThreeBody`, `Dynamics.not_inRealMoralesRamisTable_isoscelesThreeBody`, `Dynamics.not_inMoralesRamisTable_isoscelesThreeBody`: Euler collinear Darboux point with Yoshida coefficient $\frac{8 + 4\alpha}{1 + 4\alpha}$ and exclusion from `InRealMoralesRamisTable (-1)` and `InMoralesRamisTable (-1)`.

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Moeckel 1984](https://doi.org/10.1137/0515065), *Heteroclinic Phenomena in the Isosceles Three-Body Problem*; [Simó & Martínez 1987](https://doi.org/10.1007/bf01238762), *Qualitative study of the planar isosceles three-body problem*; [Tsygvintsev 2001](https://doi.org/10.1515/crll.2001.061), *The meromorphic non-integrability of the three-body problem*; [Maciejewski & Przybylska 2011](https://doi.org/10.1007/s10569-010-9333-z), *Non-integrability of the three-body problem*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*


### The Morales–Ramis–Simó Table, Kimura's Hypergeometric Criterion, and Shibayama's Bound

`PaperLib.Dynamics.MoralesRamisIntegrability.KimuraTable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/KimuraTable.lean) · 61 public theorems · 9 definitions · 992 lines

This module develops the algebraic and arithmetic theory linking Kimura's classification of Gauss hypergeometric equations with virtually abelian $\mathrm{SL}_2(\mathbb{C})$ differential Galois group to the 18-family Morales–Ramis–Simó table of integrable Yoshida coefficients:

1. **The 18-Family Morales–Ramis–Simó Table**: `Dynamics.InMoralesRamisFieldTable` over any characteristic-zero field $K$, its complex (`Dynamics.InMoralesRamisTable`) and real (`Dynamics.InRealMoralesRamisTable`) specializations, real-coercion compatibility (`Dynamics.inMoralesRamisTable_ofReal_iff`), universal inclusion of $\lambda = k - 1$ (`Dynamics.inMoralesRamisFieldTable_sub_one`, `Dynamics.inMoralesRamisTable_sub_one`), and unrestricted inclusion at $k = \pm 2$ (`Dynamics.inMoralesRamisFieldTable_two`, `Dynamics.inMoralesRamisFieldTable_neg_two`).
2. **Yoshida Discriminant & Sign-Symmetric Kimura Conditions**: the normalized discriminant $\Delta_{\mathrm{MR}}(k, \lambda) = (k + 2)^2 + 8k(\lambda - 1)$ (`Dynamics.moralesRamisDiscriminant`), Yoshida's exponent equation (`Dynamics.SatisfiesYoshidaExponentEq`), and Kimura's reducible, dihedral, and Schwarz finite-group conditions in `Dynamics.SatisfiesKimuraYoshidaTable`, with the signed odd-integer sum characterization (`Dynamics.isKimuraReducibleExponent_iff_odd_sum`).
3. **Table Equivalence, Discriminant Squares, and Shibayama's Bound**: the exact equivalence `Dynamics.satisfiesKimuraYoshidaTable_iff_inMoralesRamisTable`, rational-square discriminants for $k \notin \{0, 2, -2\}$ (`Dynamics.exists_rat_and_sq_discriminant_of_inMoralesRamisTable`), Shibayama's inequality (`Dynamics.shibayama_bound_of_inRealMoralesRamisTable`), and explicit characteristic-zero, real, and complex classifications at $k = -1$ and $k = 4$ (`Dynamics.inMoralesRamisFieldTable_neg_one_iff`, `Dynamics.inMoralesRamisFieldTable_four_iff`).

**Main declarations**

- `Dynamics.InMoralesRamisFieldTable`, `Dynamics.InMoralesRamisTable`, `Dynamics.InRealMoralesRamisTable`: 18-family Morales–Ramis–Simó table over characteristic-zero fields, $\mathbb{C}$, and $\mathbb{R}$.
- `Dynamics.moralesRamisDiscriminant`, `Dynamics.SatisfiesYoshidaExponentEq`, `Dynamics.IsKimuraReducibleExponent`, `Dynamics.IsKimuraDihedralExponent`, `Dynamics.IsKimuraFiniteGroupExponent`, `Dynamics.SatisfiesKimuraYoshidaTable`: Yoshida discriminant and sign-symmetric Kimura solvability predicates.
- `Dynamics.isKimuraReducibleExponent_iff_odd_sum`, `Dynamics.satisfiesKimuraYoshidaTable_iff_inMoralesRamisTable`: odd-integer sum criterion and exact equivalence with the 18-family Morales–Ramis–Simó table.
- `Dynamics.exists_rat_and_sq_discriminant_of_inMoralesRamisTable`, `Dynamics.shibayama_bound_of_inRealMoralesRamisTable`, `Dynamics.inMoralesRamisFieldTable_neg_one_iff`, `Dynamics.inMoralesRamisFieldTable_four_iff`: rational-square discriminants, Shibayama's bound, and $k \in \{-1, 4\}$ classifications.

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*; [Kimura 1970](https://doi.org/10.24546/0100498821), *On Riemann’s Equations which are Solvable by Quadratures*; [Yoshida 1987](https://doi.org/10.1016/0167-2789(87)90050-9), *A criterion for the non-existence of an additional integral in Hamiltonian systems with a homogeneous potential*; [Duval & Maciejewski 2009](https://doi.org/10.5802/aif.2510), *Jordan obstruction to the integrability of Hamiltonian systems with homogeneous potentials*


### $\mathrm{SU}(2)$ Unitarization and Klein Pole-Counting for $\mathrm{SL}_2(\mathbb{C})$

`PaperLib.Dynamics.MoralesRamisIntegrability.KleinSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/KleinSubgroups.lean) · 15 public theorems · 7 definitions · 1,459 lines

This module provides the $2 \times 2$ linear-algebraic helpers, explicit Cholesky unitarization into $\mathrm{SU}(2)$, the $\mathrm{SU}(2)$ trace-angle bound, and Klein's pole-counting classification of finite primitive subgroups of $\mathrm{PSU}(2)$ acting on traceless Hermitian involutions.

**Main declarations**

- `Dynamics.Sl2HasCommonEigenvector`, `Dynamics.Sl2PreservesLinePair`: reducibility and imprimitive dihedral predicates on subgroups of $\mathrm{SL}_2(\mathbb{C})$.
- `Dynamics.IsSU2Matrix`, `Dynamics.sl2CenterSubgroup`: $\mathrm{SU}(2)$ membership and the central $\{\pm I\}$ subgroup of a subgroup of $\mathrm{SL}_2(\mathbb{C})$.
- `Dynamics.mat2_cayley_hamilton`, `Dynamics.exists_ne_zero_mulVec`, `Dynamics.exists_eigenvector_of_det_zero`, `Dynamics.vec_basis_det_ne_zero_of_eigenvectors`, `Dynamics.mem_span_of_mulVec_eq_smul_unique`, `Dynamics.exists_roots_charpoly_sl2`, `Dynamics.trace_eq_sum_of_eigenvectors`: elementary $2 \times 2$ complex matrix lemmas.
- `Dynamics.su2_entries`, `Dynamics.su2_unitarize`, `Dynamics.su2_angle_bound`, `Dynamics.pole_counting_orders`: Cholesky unitarization, strict angle bound, and Klein element-order restriction to the tetrahedral, octahedral, and icosahedral triples.

**Sources**: [Klein 2003](https://openalex.org/W2797775843), *Lectures on the Icosahedron*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Kovacic 1986](https://doi.org/10.1016/s0747-7171(86)80010-4), *An algorithm for solving second order linear homogeneous differential equations*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*


### Path Monodromy, Local Holomorphic Fundamental Matrices, and Homotopy Invariance

`PaperLib.Dynamics.MoralesRamisIntegrability.LinearOdeMonodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/LinearOdeMonodromy.lean) · 11 public theorems · 4 definitions · 1,056 lines

This module develops path monodromy transport for holomorphic $n \times n$ complex linear matrix connections $Y'(z) = F(z) Y(z)$ on an open set $U \subset \mathbb{C}$ for arbitrary dimension $n \in \mathbb{N}$ (including $n = 0$), constructs local holomorphic fundamental matrices via Cauchy's existence theorem, proves the holomorphic/complex-$C^1$ gauge law, establishes fixed-endpoint and free closed-loop homotopy invariance (including concatenated piecewise-$C^1$ loops), and evaluates the exponential monodromy around the unit circle for Fuchsian simple-pole connections.

**Main definitions**

- `Dynamics.pathMonodromy`: monodromy transport matrix along a $C^1$ curve $\gamma$ on $[a, b]$.
- `Dynamics.segMonodromy`: monodromy transport matrix along the straight segment from $z_1$ to $z_2$.

**Main results**

- `Dynamics.pathMonodromy_def`, `Dynamics.segMonodromy_def`, `Dynamics.segMonodromy_self`: definitional characterizations and self-segment identity.
- `Dynamics.pathMonodromy_cocycle`, `Dynamics.pathMonodromy_reparam`: concatenation cocycle and endpoint-fixing reparametrization invariance.
- `Dynamics.pathMonodromy_gauge`: complex-$C^1$ / holomorphic gauge transformation law.
- `Dynamics.exists_local_holomorphic_fundMat`: existence of an invertible local holomorphic fundamental matrix $\Phi$ on a disk around any point $w \in U$, yielding local path independence.
- `Dynamics.pathMonodromy_eq_of_homotopy_fixed`: fixed-endpoint homotopy invariance.
- `Dynamics.pathMonodromy_conj_of_free_homotopy`: free closed-loop homotopy conjugacy invariance.
- `Dynamics.pathMonodromy_conj_of_free_homotopy_concat`: free closed-loop homotopy conjugacy invariance when the bottom loop is a concatenation of two $C^1$ loops.
- `Dynamics.pathMonodromy_unit_loop_exp_smul`: unit-circle monodromy `NormedSpace.exp ((2πi) • A)` for a Fuchsian simple-pole connection $F(z) = z^{-1} A$.

**Literature-linked results**

- *theorem, exact match* — Theorems and lemmas for path monodromy cocycle, reparametrization, gauge invariance, local holomorphic fundamental matrices, homotopy invariance (including concatenated loops), and Fuchsian unit-loop exponential monodromy. (11 declarations; van der Put & Singer 2003; Morales-Ruiz & Ramis 2001; Forster 1981; Strodt 1954)

**Sources**: [Ilyashenko & Yakovenko 2007](https://doi.org/10.1090/gsm/086), *Lectures on Analytic Differential Equations*; [Hsieh & Sibuya 1999](https://doi.org/10.1007/978-1-4612-1506-6), *Basic Theory of Ordinary Differential Equations*; [Arnold 1988](https://doi.org/10.1007/978-1-4612-1037-5), *Geometrical Methods in the Theory of Ordinary Differential Equations*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Strodt 1954](https://doi.org/10.1090/memo/0013), *Contributions to the asymptotic theory of ordinary differential equations in the complex domain*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*


### Linear Matrix ODEs and Fundamental Transport Matrices

`PaperLib.Dynamics.MoralesRamisIntegrability.LinearOdeTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/LinearOdeTransport.lean) · 24 public theorems · 5 definitions · 841 lines

Flags: 1 formalization caveat

This module develops global existence, uniqueness, and fundamental transport matrices for linear $n \times n$ complex matrix differential equations $Y'(t) = A(t) Y(t)$ on compact intervals $[a, b] \subset \mathbb{R}$ for arbitrary dimension $n \in \mathbb{N}$ (including $n = 0$), completely avoiding matrix-norm typeclass diamonds in public signatures by stating all hypotheses entrywise in $\mathbb{C}$.

**Main definitions**

- `Dynamics.fundMatSol`: canonical fundamental matrix solution $t \mapsto Y(t)$ on $[a, b]$ with $Y(a) = I_n$ (defaulting to $1$ outside the continuity/interval domain).
- `Dynamics.fundMat`: fundamental monodromy transport matrix $Y(b)$ of $Y'(t) = A(t) Y(t)$ from $a$ to $b$.

**Main results**

- `Dynamics.hasDerivWithinAt_matN_mul`, `Dynamics.hasDerivWithinAt_mat_mul_const`, `Dynamics.hasDerivWithinAt_mat_const_mul`: entrywise product rules for $n \times n$ matrix paths on subsets of $\mathbb{R}$, together with `Fin 2` specializations `Dynamics.hasDerivWithinAt_mat2_mul`, `Dynamics.hasDerivWithinAt_mat2_mul_const`, and `Dynamics.hasDerivWithinAt_mat2_const_mul`.
- `Dynamics.exists_linearODE_mat_Icc`, `Dynamics.linearODE_mat_unique`: global existence (via `TauCeti.dysonSeriesLeft`) and Grönwall uniqueness of $n \times n$ complex fundamental matrix solutions on any compact interval $[a, b]$, with `Fin 2` compatibility wrappers `Dynamics.exists_linearODE_mat2_Icc` and `Dynamics.linearODE_mat2_unique`.
- `Dynamics.fundMatSol_initial`, `Dynamics.fundMatSol_hasDerivWithinAt`, `Dynamics.fundMatSol_eq_of_hasDerivWithinAt`, `Dynamics.fundMat_eq_of_hasDerivWithinAt`, `Dynamics.fundMat_self`, `Dynamics.fundMat_congr`, `Dynamics.fundMat_cocycle`, `Dynamics.fundMat_reparam`, `Dynamics.fundMat_reverse_mul`, `Dynamics.fundMat_mul_reverse`, `Dynamics.isUnit_fundMat`, `Dynamics.fundMat_gauge`, `Dynamics.fundMat_dist_le`: structural transport identities, gauge transformation law, and Grönwall perturbation bound.
- `Dynamics.fundMat_const_trace_det`: exact trace and determinant of the fundamental transport matrix for constant-coefficient $2 \times 2$ complex linear ODEs.

**Sources**: [Hsieh & Sibuya 1999](https://doi.org/10.1007/978-1-4612-1506-6), *Basic Theory of Ordinary Differential Equations*; [Hubbard & West 1991](https://doi.org/10.1007/978-1-4612-0937-9), *Differential Equations: A Dynamical Systems Approach*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Ilyashenko & Yakovenko 2007](https://doi.org/10.1090/gsm/086), *Lectures on Analytic Differential Equations*


### Complex Phase Space, Poisson Brackets, and Meromorphic Liouville Integrability

`PaperLib.Dynamics.MoralesRamisIntegrability.LiouvilleIntegrability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/LiouvilleIntegrability.lean) · 45 public theorems · 10 definitions · 897 lines

Complex symplectic phase-space infrastructure, multivariable complex-meromorphic functions on normed $\mathbb{C}$-spaces, guarded complex-meromorphic first integrals, and complex-meromorphic Liouville integrability for $n$-degree-of-freedom natural Hamiltonian systems ($n \ge 1$), with domain-authentic positive and negative separation witnesses on $\mathbb{C}^2 \times \mathbb{C}^2$.

**Main declarations**

- `Dynamics.complexPhaseDomain`, `Dynamics.complexPoissonBracket`, `Dynamics.complexPoissonBracket_self`, `Dynamics.complexPoissonBracket_anticomm`: complex phase domains $\mathbb{C}^n \times \Omega$ and the canonical complex Poisson bracket $\{F, G\}$.
- `Dynamics.IsComplexMeromorphicOn`, `Dynamics.isComplexMeromorphicOn_of_analyticOnNhd`, `Dynamics.not_isComplexMeromorphicOn_empty`, `Dynamics.IsComplexMeromorphicFirstIntegral`, `Dynamics.IsComplexMeromorphicFirstIntegral.symm`: multivariable complex-meromorphic observables and guarded complex-meromorphic first integrals.
- `Dynamics.IsMeromorphicLiouvilleFamily`, `Dynamics.IsMeromorphicLiouvilleFamily.firstIntegral`, `Dynamics.IsMeromorphicallyIntegrable`, `Dynamics.isMeromorphicallyIntegrable_of_analyticOnNhd_fin_two`, `Dynamics.isMeromorphicallyIntegrable_of_momentumJacobian_ne_zero`: complex-meromorphic Liouville families and meromorphic Liouville integrability.

**Sources**: [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Perelomov 1990](https://doi.org/10.1007/978-3-0348-9257-5), *Integrable Systems of Classical Mechanics and Lie Algebras*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*; [Ziglin 1982](https://doi.org/10.1007/bf01081586), *Branching of solutions and nonexistence of first integrals in Hamiltonian mechanics. I*


### Assembly of the Morales–Ramis–Simó Homogeneous Potential Integrability Theorem

`PaperLib.Dynamics.MoralesRamisIntegrability.MoralesRamisProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/MoralesRamisProof.lean) · 1 public theorems · 0 definitions · 52 lines

This module combines the Darboux-curve monodromy virtual-abelianity theorem (`Dynamics.virtuallyAbelian_yoshidaMonodromy_of_isMeromorphicallyIntegrable`), the hypergeometric Kimura reduction (`Dynamics.inMoralesRamisTable_of_yoshidaMonodromy_virtuallyAbelian`), and the unconditional dihedral regimes $k = \pm 2$ (`Dynamics.inMoralesRamisTable_two`, `Dynamics.inMoralesRamisTable_neg_two`) into a complete proof under standard Lean axioms of the Morales–Ramis–Simó homogeneous potential integrability theorem.

**Main declarations**

- `Dynamics.inMoralesRamisTable_of_isMeromorphicallyIntegrable_proof`: complete proof in Lean with standard axioms of the Morales–Ramis–Simó homogeneous potential integrability theorem for all $n \ge 1$ and nonzero integer degrees $k \in \mathbb{Z} \setminus \{0\}$.

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*; [Morales-Ruiz, Ramis & Simó 2007](https://doi.org/10.1016/j.ansens.2007.09.002), *Integrability of Hamiltonian systems and differential Galois groups of higher variational equations*


### Kimura Classification for Virtually Abelian $\mathrm{SL}_2(\mathbb{C})$ Monodromy

`PaperLib.Dynamics.MoralesRamisIntegrability.Sl2Kimura` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/Sl2Kimura.lean) · 1 public theorems · 2 definitions · 1,246 lines

This module proves the algebraic heart of Kimura's hypergeometric solvability theorem for two-generator subgroups of $\mathrm{SL}_2(\mathbb{C})$ arising from Yoshida's normal variational equation at degree $k \in \mathbb{Z} \setminus \{0, 2, -2\}$.

**Main declarations**

- `Dynamics.kimura_of_sl2_virtuallyAbelian`: virtually abelian two-generator $\mathrm{SL}_2(\mathbb{C})$ monodromy with traces $(2\cos(\pi/k), 0, 2\cos(\pi\nu))$ forces $(k, \nu)$ into Kimura's reducible, dihedral, or finite-group table.

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Kimura 1970](https://doi.org/10.24546/0100498821), *On Riemann’s Equations which are Solvable by Quadratures*; [Kovacic 1986](https://doi.org/10.1016/s0747-7171(86)80010-4), *An algorithm for solving second order linear homogeneous differential equations*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*


### Symplectic Rational Stabilizer and Virtual Abelianity

`PaperLib.Dynamics.MoralesRamisIntegrability.SymplecticStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/SymplecticStabilizer.lean) · 22 public theorems · 21 definitions · 1,443 lines

Algebraic-group proof that the symplectic stabilizer of $n$ Poisson-commuting rational functions on $\mathbb{C}^{2n}$ whose differentials are linearly independent at some point is virtually abelian (contains an abelian subgroup of finite index).

**Main declarations**

- `Dynamics.symplecticJ`, `Dynamics.IsSymplecticMatrix`, `Dynamics.polyPoissonBracket`, `Dynamics.polyRationalBracket`, `Dynamics.polyRationalGrad`, `Dynamics.symplecticRationalStabilizer`: symplectic form, rational Poisson brackets and gradients, and the symplectic stabilizer subgroup in $\mathrm{GL}_{2n}(\mathbb{C})$.
- `Dynamics.virtuallyAbelian_symplecticRationalStabilizer`, `Dynamics.virtuallyAbelian_of_le_symplecticRationalStabilizer`: virtual abelianity of the symplectic stabilizer and of every subgroup contained in it.

**Sources**: [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Ziglin 1982](https://doi.org/10.1007/bf01081586), *Branching of solutions and nonexistence of first integrals in Hamiltonian mechanics. I*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*


### Structural Properties, Duality, and Degree Classifications of the Morales–Ramis–Simó Table

`PaperLib.Dynamics.MoralesRamisIntegrability.TableStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/TableStructure.lean) · 36 public theorems · 0 definitions · 552 lines

This module develops (under standard Lean axioms) structural properties of the 18-family Morales–Ramis–Simó arithmetic table defined in `PaperLib.Dynamics.MoralesRamisIntegrability.KimuraTable`:

1. **Degree-Zero Exclusion and Universal Memberships**: exclusion of degree $k = 0$ (`Dynamics.not_inMoralesRamisFieldTable_zero`, `Dynamics.not_inMoralesRamisTable_zero`, `Dynamics.not_inRealMoralesRamisTable_zero`) and universal membership of $\lambda = 0$ and $\lambda = 1$ for every nonzero integer degree $k \ne 0$ (`Dynamics.inMoralesRamisFieldTable_zero_val`, `Dynamics.inMoralesRamisFieldTable_one_val`, and their real and complex specializations).
2. **Degree-Negation Duality and Discriminant Invariance**: invariance of the normalized Yoshida–Morales–Ramis discriminant $\Delta_{\mathrm{MR}}(k, \lambda) = (k + 2)^2 + 8k(\lambda - 1)$ under $(k, \lambda) \mapsto (-k, 1 - \lambda)$ (`Dynamics.moralesRamisDiscriminant_neg_one_sub`) and exact table duality (`Dynamics.inMoralesRamisFieldTable_neg_iff`, `Dynamics.inMoralesRamisTable_neg_iff`, `Dynamics.inRealMoralesRamisTable_neg_iff`).
3. **Imaginary-Part Exclusion, Sign Bounds, and Strict Shibayama Bounds**: vanishing imaginary part for $k \ne \pm 2$ (`Dynamics.im_eq_zero_of_inMoralesRamisTable`, `Dynamics.not_inMoralesRamisTable_of_im_ne_zero`), sharp sign bounds $\lambda \ge 0$ for $k > 0, k \ne 2$ (`Dynamics.nonneg_of_inRealMoralesRamisTable_of_pos`) and $\lambda \le 1$ for $k < 0, k \ne -2$ (`Dynamics.le_one_of_inRealMoralesRamisTable_of_neg`), strict positivity of the real discriminant (`Dynamics.moralesRamisDiscriminant_real_pos`), and the strict Shibayama inequality $-\frac{1}{8}(k + 2)^2 < (\lambda - 1)k$ (`Dynamics.strict_shibayama_bound_of_inRealMoralesRamisTable`) with contrapositive exclusions.
4. **Explicit Special-Degree and General $|k| \ge 6$ Table Characterizations**: explicit classifications for $k = 1$, $k = \pm 3$, $k = -4$, $k = \pm 5$, and all integers $|k| > 5$ (`Dynamics.inMoralesRamisFieldTable_one_iff`, `Dynamics.inMoralesRamisFieldTable_three_iff`, `Dynamics.inMoralesRamisFieldTable_neg_three_iff`, `Dynamics.inMoralesRamisFieldTable_neg_four_iff`, `Dynamics.inMoralesRamisFieldTable_five_iff`, `Dynamics.inMoralesRamisFieldTable_neg_five_iff`, `Dynamics.inMoralesRamisFieldTable_iff_of_five_lt_natAbs`, and real/complex specializations).

**Main declarations**

- `Dynamics.not_inMoralesRamisFieldTable_zero`, `Dynamics.inMoralesRamisFieldTable_zero_val`, `Dynamics.inMoralesRamisFieldTable_one_val`: degree-zero exclusion and universal memberships $\lambda \in \{0, 1\}$.
- `Dynamics.moralesRamisDiscriminant_neg_one_sub`, `Dynamics.inMoralesRamisFieldTable_neg_iff`, `Dynamics.inMoralesRamisTable_neg_iff`, `Dynamics.inRealMoralesRamisTable_neg_iff`: degree-negation duality $(k, \lambda) \mapsto (-k, 1 - \lambda)$ and discriminant invariance.
- `Dynamics.im_eq_zero_of_inMoralesRamisTable`, `Dynamics.nonneg_of_inRealMoralesRamisTable_of_pos`, `Dynamics.le_one_of_inRealMoralesRamisTable_of_neg`, `Dynamics.moralesRamisDiscriminant_real_pos`, `Dynamics.strict_shibayama_bound_of_inRealMoralesRamisTable`: imaginary-part exclusion, sign bounds, strict discriminant positivity, and strict Shibayama bound for $k \ne \pm 2$.
- `Dynamics.inMoralesRamisFieldTable_one_iff`, `Dynamics.inMoralesRamisFieldTable_three_iff`, `Dynamics.inMoralesRamisFieldTable_neg_three_iff`, `Dynamics.inMoralesRamisFieldTable_neg_four_iff`, `Dynamics.inMoralesRamisFieldTable_five_iff`, `Dynamics.inMoralesRamisFieldTable_neg_five_iff`, `Dynamics.inMoralesRamisFieldTable_iff_of_five_lt_natAbs`: explicit classifications at $k \in \{1, \pm 3, -4, \pm 5\}$ and $|k| > 5$.

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*; [Yoshida 1987](https://doi.org/10.1016/0167-2789(87)90050-9), *A criterion for the non-existence of an additional integral in Hamiltonian systems with a homogeneous potential*; [Duval & Maciejewski 2009](https://doi.org/10.5802/aif.2510), *Jordan obstruction to the integrability of Hamiltonian systems with homogeneous potentials*


### Yoshida's Homogeneous Quartic Potential

`PaperLib.Dynamics.MoralesRamisIntegrability.YoshidaPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/YoshidaPotential.lean) · 25 public theorems · 5 definitions · 637 lines

Darboux-point geometry, two-ray Yoshida-coefficient arithmetic exclusion, and exceptional complex-meromorphic Liouville integrability for Yoshida's coupled homogeneous quartic potential $U_\varepsilon(q_0, q_1) = \frac{1}{4}(q_0^4 + q_1^4) + \frac{\varepsilon}{2} q_0^2 q_1^2$ ($\varepsilon \in \mathbb{C}$):

1. **Potential, Gradient, and Hessian**: `Dynamics.yoshidaQuarticPotential`, its natural Hamiltonian, degree-$4$ complex homogeneity, global complex analyticity, and coordinate formulas for $\nabla U_\varepsilon$ and $D^2 U_\varepsilon$.
2. **Coordinate-Axis and Diagonal Darboux Rays & Arithmetic Exclusion**: the coordinate-axis Darboux point $e_0 = (1, 0)$ with Yoshida coefficient $\varepsilon$, the diagonal Darboux point $(a, a)$ ($a^2 = (1 + \varepsilon)^{-1}$ for $1 + \varepsilon \ne 0$) with Yoshida coefficient $\frac{3 - \varepsilon}{1 + \varepsilon}$, and complete $k = 4$ Morales–Ramis–Simó table exclusion for $\varepsilon \in \mathbb{C} \setminus \{0, 1, 3\}$.
3. **Unconditional Liouville Integrability at $\varepsilon \in \{0, 1, 3\}$**: explicit complex-meromorphic Liouville families and integrability on every open $\Omega \subseteq \mathbb{C}^2$ at $\varepsilon = 0$, $\varepsilon = 1$, and $\varepsilon = 3$.

**Main declarations**

- `Dynamics.yoshidaQuarticPotential`, `Dynamics.naturalHamiltonian_yoshidaQuarticPotential_apply`
- `Dynamics.isComplexHomogeneousOn_yoshidaQuarticPotential`, `Dynamics.analyticOnNhd_yoshidaQuarticPotential`, `Dynamics.complexGrad_yoshidaQuarticPotential_apply_zero`, `Dynamics.complexGrad_yoshidaQuarticPotential_apply_one`, `Dynamics.complexHessian_yoshidaQuarticPotential_apply_zero`, `Dynamics.complexHessian_yoshidaQuarticPotential_apply_one`
- `Dynamics.isDarbouxPoint_yoshidaQuartic_axis`, `Dynamics.hasEigenvector_complexHessian_yoshidaQuartic_axis`, `Dynamics.isYoshidaCoefficient_yoshidaQuartic_axis`, `Dynamics.exists_sq_inv_isDarbouxPoint_yoshidaQuartic_diag`, `Dynamics.exists_isDarbouxPoint_yoshidaQuartic_diag`
- `Dynamics.not_inMoralesRamisTable_yoshidaQuartic_of_ne`
- `Dynamics.exists_isMeromorphicLiouvilleFamily_yoshidaQuartic_zero`, `Dynamics.isMeromorphicallyIntegrable_yoshidaQuartic_zero`, `Dynamics.exists_isMeromorphicLiouvilleFamily_yoshidaQuartic_one`, `Dynamics.isMeromorphicallyIntegrable_yoshidaQuartic_one`, `Dynamics.exists_isMeromorphicLiouvilleFamily_yoshidaQuartic_three`, `Dynamics.isMeromorphicallyIntegrable_yoshidaQuartic_three`, `Dynamics.isMeromorphicallyIntegrable_yoshidaQuartic_of_eq`

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Perelomov 1990](https://doi.org/10.1007/978-3-0348-9257-5), *Integrable Systems of Classical Mechanics and Lie Algebras*; [Yoshida 1987](https://doi.org/10.1016/0167-2789(87)90050-9), *A criterion for the non-existence of an additional integral in Hamiltonian systems with a homogeneous potential*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a5), *A note on the non-integrability of some Hamiltonian systems with a homogeneous potential*; [Ziglin 1983](https://doi.org/10.1007/bf01083174), *Branching of solutions and the nonexistence of first integrals in Hamiltonian mechanics. II*


### Ziglin's Lemma for Complex-Meromorphic Liouville Families

`PaperLib.Dynamics.MoralesRamisIntegrability.ZiglinLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/ZiglinLemma.lean) · 1 public theorems · 0 definitions · 1,157 lines

Given a complex-meromorphic Liouville family $F_0, \dots, F_{n-1}$ on a complex phase domain $D$ with regular locus $R$ and independence locus $W$, together with a family of local diffeomorphisms $\Psi_w$ fixing a basepoint $z_0 \in D$ with symplectic linearizations $M_w \in \mathrm{Sp}_{2n}(\mathbb{C})$ preserving each $F_i$ on $R$, Ziglin's leading-homogeneous-part reduction produces $n$ algebraically independent, Poisson-commuting rational functions on $\mathbb{C}^{2n}$ stabilized by every $M_w$, and therefore proves that the generated monodromy subgroup $\langle M_w \rangle \le \mathrm{Sp}_{2n}(\mathbb{C})$ is virtually abelian.

**Main declarations**

- `Dynamics.virtuallyAbelian_of_meromorphicLiouville_monodromy`: virtual commutativity of the symplectic monodromy group preserving a complex-meromorphic Liouville family around a basepoint $z_0 \in D$.

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Ziglin 1982](https://doi.org/10.1007/bf01081586), *Branching of solutions and nonexistence of first integrals in Hamiltonian mechanics. I*; [Ziglin 1983](https://doi.org/10.1007/bf01083174), *Branching of solutions and the nonexistence of first integrals in Hamiltonian mechanics. II*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*


### Power-Series Algebraic Reduction for Ziglin's Lemma

`PaperLib.Dynamics.MoralesRamisIntegrability.ZiglinReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/MoralesRamisIntegrability/ZiglinReduction.lean) · 21 public theorems · 5 definitions · 1,164 lines

Algebraic and formal power-series ingredients for Ziglin's leading-homogeneous-part reduction:

1. From $n$ algebraically independent rational functions $p_i/q_i$ on $\mathbb{C}^{2n}$, existence of a point $y_0 \in \mathbb{C}^{2n}$ where the cleared-denominator gradients $q_i \nabla p_i - p_i \nabla q_i$ are $\mathbb{C}$-linearly independent.
2. Existence of a minimal-total-degree weight-homogeneous annihilating polynomial $H$ for a dependent tuple of ratios of homogeneous polynomials $p_i/q_i$, with some nonvanishing partial derivative $\partial_j H(p/q) \neq 0$.
3. Order bounds, leading homogeneous parts, and Jacobian/Poisson-bracket update identities for cleared-denominator rational gradients of multivariate formal power series.

**Main declarations**

- `Dynamics.exists_linearIndependent_polyRationalGrad`
- `Dynamics.exists_min_weightHomog_annihilator`
- `Dynamics.serRationalGrad`, `Dynamics.serRationalBracket`, `Dynamics.jacMinor`
- `Dynamics.homogPoly_serRationalGrad`, `Dynamics.serRationalGrad_linear_comb`
- `Dynamics.jacMinor_update_eq_mul`, `Dynamics.serRationalBracket_update_zero`

**Sources**: [Morales-Ruiz 1999](https://doi.org/10.1007/978-3-0348-0723-4), *Differential Galois Theory and Non-Integrability of Hamiltonian Systems*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Ziglin 1982](https://doi.org/10.1007/bf01081586), *Branching of solutions and nonexistence of first integrals in Hamiltonian mechanics. I*; [Morales-Ruiz & Ramis 2001](https://doi.org/10.4310/maa.2001.v8.n1.a3), *Galoisian obstructions to integrability of Hamiltonian systems*


