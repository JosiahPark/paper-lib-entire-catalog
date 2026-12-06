# Polynomial

Area `PaperLib.Dynamics.Polynomial` of DeepMind's PaperLib: 33 modules, 1,501 public theorems, 177 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditivePolynomial` | 52 | Additive Polynomials, Linearized Characterization, and Dorey–Whaples Theorem 4 |
| `BakerDeMarco` | 37 | Baker–DeMarco Unlikely Intersections for Common Preperiodic Points |
| `BottcherSeries` | 42 | Formal Laurent Series at Infinity and Local Böttcher Conjugacies |
| `Chebyshev` | 33 | Chebyshev Differential Equations, Critical Points, and Post-Critical Orbits |
| `CommonIterate` | 15 | Ghioca–Tucker–Zieve Common-Iterate Rigidity for Univariate Polynomial Orbits |
| `CommutingDecomposition` | 10 | Ritt–Eremenko–Nguyen Commuting-Polynomial Iterate Decomposition |
| `CommutingRigidity` | 5 | Ramification Rigidity and Ritt's Multiplicative-Dependence Theorem for Commuting Polynomials |
| `CompositionRigidity` | 63 | Linear Polynomials, Polynomial Composition Rigidity, and GTZ Decomposability |
| `CubicModuli` | 56 | Marked Cubic Polynomial Moduli and Preperiodic Curves |
| `Disintegrated` | 63 | Disintegrated Polynomials, Semi-Conjugacy, and Minimal Common Iterates |
| `DynamicalStability` | 22 | Dynamical Stability of Polynomials (Odoni Stability) |
| `Dynatomic` | 42 | Dynatomic Polynomials, Möbius Inversion, and Formal Periodic Points |
| `EigensystemHeight` | 67 | Polynomial Dynamical Eigensystems and Kawaguchi Eigensystem Canonical Heights |
| `EventualStability` | 70 | Eventual Stability of Rational Maps on the Projective Line |
| `HomogeneousResultant` | 49 | Projective Wronskian, Homogeneous Chain Rule, and Resultant Composition |
| `IterateTaylorCongruence` | 68 | Polynomial Iterates, Taylor Congruences, and Quadratic Perturbation Iteration |
| `IteratedDiscriminant` | 21 | Iterated Discriminant Formula for Rational Maps on the Projective Line |
| `LaurentIntertwiner` | 2 | Böttcher GCD Reduction and Rational Parametrization Inverses |
| `LinearIntertwiner` | 59 | Linearly Monomial Polynomials, Depressed Normal Forms, and Linear Intertwiners |
| `MedvedevScanlon` | 22 | Dynamical Pullbacks, Invariant Hypersurfaces, and Medvedev–Scanlon Classification |
| `MordellLang` | 40 | Coordinatewise Polynomial Maps, Affine Krull Dimension, and Dynamical Mordell–Lang |
| `PolynomialLike/Straightening` | 9 | Douady–Hubbard Straightening for Mandelbrot-Like Families and Degree-2 Polynomial-Like Maps |
| `PostcriticalMultiplier` | 17 | Periodic-Point Multipliers of Post-Critically Finite Complex Polynomials |
| `PostcriticallyFinite` | 86 | Polynomial Critical Points, Algebraic Riemann–Hurwitz, Post-Critical Sets, and Linear Conjugacy |
| `ProductMap` | 66 | Coordinatewise Product Maps, Diagonal Relations, and Rational Product Dynamics |
| `ProjectiveEigensystemHeight` | 53 | Kawaguchi Projective Eigensystem Canonical Heights on $\mathbb{P}^1$ |
| `ProjectiveLine` | 98 | Projective Line and Homogeneous Bivariate Polynomial Iterates |
| `RationalIterate` | 101 | Dehomogenized Univariate Rational Iterates on the Projective Line |
| `SIntegerOrbit` | 36 | $S$-Integers of Number Fields and Polynomial Orbit Closure |
| `SIntegralDecomp` | 27 | Ghioca–Tucker–Zieve $S$-Integral Curve Decomposition and Three-Step Rigidity |
| `SequenceHeight` | 120 | Polynomial Sequence Dynamics and Kawaguchi Sequence Canonical Heights |
| `SphericalMetric` | 36 | Nonarchimedean Spherical Metric on the Projective Line |
| `UnicriticalPreperiodic` | 14 | Unicritical Preperiodic Polynomials and Milnor's Quadratic Conjecture |

### Additive Polynomials, Linearized Characterization, and Dorey–Whaples Theorem 4

`PaperLib.Dynamics.Polynomial.AdditivePolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/AdditivePolynomial.lean) · 52 public theorems · 1 definitions · 1,175 lines

This module develops additive polynomials $f \in R[X]$ defined algebraically by the universal identity $f(X_0 + X_1) = f(X_0) + f(X_1)$ in `MvPolynomial (Fin 2) R`:

1. `Polynomial.IsAdditive`, closure under `0`, `X`, `+`, `-`, scalar multiplication, `C a * ·`, composition, `Polynomial.polyIterate`, and pushforward/reflection along ring homomorphisms, together with evaluation and composition additivity (`IsAdditive.aeval_add`, `IsAdditive.eval_add`, `IsAdditive.comp_add`, `IsAdditive.comp_sum`, etc.).
2. Prime-characteristic equivalence `Polynomial.isAdditive_iff_isQLinearized` identifying additive polynomials over a domain of prime characteristic $p$ with $p$-linearized polynomials (`Polynomial.IsQLinearized`), derivative characterization `Polynomial.IsAdditive.derivative_eq_C`, and the binomial expansion and Freshman's dream for iterates of commuting additive polynomials (`IsAdditive.add_polyIterate_eq_sum_choose`, `IsAdditive.add_polyIterate_prime_pow`).
3. Dorey–Whaples Theorem 4 (`Polynomial.isAdditive_sub_coeff_zero_of_isAdditive_comp`, `Polynomial.isAdditive_sub_coeff_zero_of_isAdditive_polyIterate`, `Polynomial.polyIterate_sub_coeff_zero_eq_of_isAdditive_polyIterate`) and translation conjugation to $f + \gamma$ (`Polynomial.exists_translation_conj_eq_add_C` and its `[IsAlgClosed K]` counterparts).
4. Concrete `[Nontrivial]` witnesses over $\mathbb{Z}/2\mathbb{Z}$, including the sharpness witness $(X^2 + 1)^{[2]} = X^4$.

**Main definitions**

- `Polynomial.IsAdditive`: universal bivariate additivity predicate $f(X_0 + X_1) = f(X_0) + f(X_1)$ in `MvPolynomial (Fin 2) R`.

**Main results**

- `Polynomial.isAdditive_def`, `Polynomial.isAdditive_iff`: definitional and simp characterizations of `Polynomial.IsAdditive`.
- `Polynomial.IsAdditive.aeval_add`, `Polynomial.IsAdditive.eval_add`, `Polynomial.IsAdditive.comp_add`, `Polynomial.IsAdditive.comp`, `Polynomial.IsAdditive.polyIterate`, `Polynomial.IsAdditive.map`, `Polynomial.IsAdditive.of_map`: evaluation, composition, iteration, and functoriality properties.
- `Polynomial.isAdditive_of_isQLinearized`, `Polynomial.isAdditive_iff_isQLinearized`, `Polynomial.IsAdditive.derivative_eq_C`: prime-characteristic equivalence with $p$-linearized polynomials and constant formal derivative.
- `Polynomial.IsAdditive.add_polyIterate_eq_sum_choose`, `Polynomial.IsAdditive.add_polyIterate_prime_pow`: binomial expansion and Freshman's dream for iterates of commuting additive polynomials.
- `Polynomial.isAdditive_sub_coeff_zero_of_isAdditive_comp`, `Polynomial.isAdditive_sub_coeff_zero_of_isAdditive_polyIterate`, `Polynomial.polyIterate_sub_coeff_zero_eq_of_isAdditive_polyIterate`, `Polynomial.exists_translation_conj_eq_add_C`: Dorey–Whaples Theorem 4 and translation conjugacy over `AlgebraicClosure K`.
- `Polynomial.isAdditive_X_sq_add_X_zmod_two`, `Polynomial.not_isAdditive_X_sq_add_one_zmod_two`, `Polynomial.isAdditive_polyIterate_two_X_sq_add_one_zmod_two`: concrete $\mathbb{Z}/2\mathbb{Z}$ witnesses and iterate sharpness witness.

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Dorey & Whaples 1974](https://doi.org/10.1016/0021-8693(74)90023-4), *Prime and composite polynomials*


### Baker–DeMarco Unlikely Intersections for Common Preperiodic Points

`PaperLib.Dynamics.Polynomial.BakerDeMarco` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/BakerDeMarco.lean) · 37 public theorems · 3 definitions · 835 lines

Flags: 1 formalization caveat

This module develops the polynomial-to-projective rational map preperiodic bridge over arbitrary fields, proves the preimage cardinality bound and infinitude of polynomial preperiodic loci in degree $\ge 2$ over algebraically closed fields of characteristic zero via the algebraic Riemann–Hurwitz formula, proves escape-radius boundedness and nonzero translation incompatibility of preperiodic loci over $\mathbb{C}$ under standard Lean axioms, defines the canonical Baker–DeMarco common preperiodic finiteness property (`Dynamics.RatMap.BakerDeMarcoCommonPreperiodic`), derives its (under standard Lean axioms) polynomial and shifted-family consequences, and establishes (Lean with standard axioms) base-case, finite-intersection, and degree-sharpness witnesses.

**Main declarations**

- `Dynamics.RatMap.ofPoly`, `Dynamics.RatMap.evalP1_ofPoly_finite`, `Dynamics.RatMap.evalP1_ofPoly_infty`, `Dynamics.RatMap.singlePreperiodicSet_ofPoly`, `Dynamics.RatMap.singlePreperiodicSet_ofPoly_eq_iff`: embedding of nonconstant polynomials into $\mathrm{Rat}_{\deg f}(K)$ and exact projective preperiodic locus decomposition.
- `Polynomial.natDegree_mul_card_le_card_preimageFinsetOfFinset_add`, `Polynomial.exists_isFixedPt_eval_of_two_le_natDegree`, `Polynomial.infinite_singlePreperiodicSet`: preimage cardinality bound and infinitude of $\mathrm{Prep}(f)$ for $\deg f \ge 2$ over algebraically closed fields of characteristic zero.
- `Polynomial.polyEscapeRadius`, `Polynomial.two_mul_norm_le_norm_eval_of_escapeRadius`, `Polynomial.notMem_singlePreperiodicSet_of_escapeRadius`, `Polynomial.isBounded_singlePreperiodicSet_complex`, `Polynomial.singlePreperiodicSet_ne_add_C_complex`, `Polynomial.singlePreperiodicSet_add_C_ne_of_ne_complex`: escape-radius boundedness and shift-incompatibility of complex polynomial preperiodic loci.
- `Dynamics.RatMap.BakerDeMarcoCommonPreperiodic`, `Dynamics.RatMap.bakerDeMarcoCommonPreperiodic_def`, `Dynamics.RatMap.bakerDeMarcoCommonPreperiodic_iff`: canonical Baker–DeMarco common preperiodic finiteness property on $\mathbb{P}^1(K)$.
- `Dynamics.RatMap.singlePreperiodicSet_eq_of_infinite_inter`, `Polynomial.finite_inter_singlePreperiodicSet_of_ne`, `Polynomial.singlePreperiodicSet_eq_of_infinite_inter`, `Polynomial.infinite_inter_singlePreperiodicSet_iff_eq`, `Polynomial.finite_inter_singlePreperiodicSet_add_C_complex`, `Polynomial.finite_inter_singlePreperiodicSet_add_C_of_ne_complex`, `Polynomial.finite_biInter_singlePreperiodicSet_add_C_complex`: consequences in Lean with standard axioms under `BakerDeMarcoCommonPreperiodic`.
- `Polynomial.mem_singlePreperiodicSet_pow_iff`, `Polynomial.singlePreperiodicSet_X_pow_eq`, `Polynomial.infinite_inter_singlePreperiodicSet_X_sq_X_cube_complex`, `Polynomial.inter_singlePreperiodicSet_X_sq_X_sq_add_four_complex_eq_empty`, `Polynomial.finite_inter_singlePreperiodicSet_X_sq_X_sq_add_four_complex`, `Polynomial.singlePreperiodicSet_neg_X`, `Polynomial.two_notMem_singlePreperiodicSet_X_sq_complex`, `Polynomial.bakerDeMarco_degree_sharpness_neg_X_and_X_sq_complex`: proved in Lean with standard axioms, monomial base-case, disjoint quadratic shift, and degree-$1$ hypothesis-sharpness witnesses.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Baker & Rumely 2010](https://doi.org/10.1090/surv/159), *Potential Theory and Dynamics on the Berkovich Projective Line*; [Baker & DeMarco 2011](https://doi.org/10.1215/00127094-1384773), *Preperiodic points and unlikely intersections*; [Baker & DeMarco 2013](https://doi.org/10.1017/fmp.2013.2), *Special curves and postcritically finite polynomials*


### Formal Laurent Series at Infinity and Local Böttcher Conjugacies

`PaperLib.Dynamics.Polynomial.BottcherSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/BottcherSeries.lean) · 42 public theorems · 16 definitions · 1,435 lines

Flags: 1 formalization caveat

This module develops formal Laurent series at infinity in $1/t$ over commutative rings and fields (modeled via `LaurentSeries R` with indeterminate $t = \mathrm{single}\,(-1)\,1$), monomial substitutions $t \mapsto c t^m$, existence and uniqueness of monic local Böttcher conjugacies $\psi_f(t^d) = f(\psi_f(t))$ over fields of characteristic zero, the Böttcher characterization and right-divisibility theorem for polynomials commuting with iterates, and transfer of disintegratedness across shared local conjugacies.

**Main declarations**

- `PaperLib.Polynomial.Bottcher.laurentVar`, `PaperLib.Polynomial.Bottcher.coeffAtInf`, `PaperLib.Polynomial.Bottcher.degAtInf`, `PaperLib.Polynomial.Bottcher.evalAtInf`: the indeterminate $t$, $t^n$-coefficients, degree at infinity, and polynomial evaluation in `LaurentSeries R`.
- `PaperLib.Polynomial.Bottcher.expandAtInf`, `PaperLib.Polynomial.Bottcher.rescaleAtInf`, `PaperLib.Polynomial.Bottcher.substPow`: monomial expansion $L(t^d)$, rescaling $L(c t)$, and combined monomial substitution $L(c t^d)$.
- `PaperLib.Polynomial.Bottcher.IsLocalConj`, `PaperLib.Polynomial.Bottcher.monicConj`, `PaperLib.Polynomial.Bottcher.isLocalConj_monicConj`, `PaperLib.Polynomial.Bottcher.eq_of_expandAtInf_eq_evalAtInf`: local conjugacies, recursive construction of the canonical monic local conjugacy, and uniqueness of formal Laurent solutions to $L(t^d) = f(L(t))$ with prescribed degree and leading coefficient at infinity.
- `PaperLib.Polynomial.Bottcher.evalAtInf_eq_substPow_of_comm`, `PaperLib.Polynomial.Bottcher.comm_polyIterate_of_evalAtInf_eq_substPow`, `PaperLib.Polynomial.Bottcher.exists_comp_of_dvd_natDegree`: Böttcher characterization and right-divisibility for polynomials commuting with positive iterates.
- `PaperLib.Polynomial.Bottcher.evalAtInf_chebyshev_C`, `PaperLib.Polynomial.Bottcher.isDisintegrated_of_evalAtInf_eq_substPow`: Joukowsky identity for monic Chebyshev polynomials and transfer of `PaperLib.Polynomial.IsDisintegrated` from a monic centered polynomial $f$ to any nonlinear $Q$ with $Q(\psi_f(t)) = \psi_f(\zeta t^{\deg Q})$.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Ritt 1923](https://doi.org/10.1090/s0002-9947-1923-1501252-3), *Permutable Rational Functions*


### Chebyshev Differential Equations, Critical Points, and Post-Critical Orbits

`PaperLib.Dynamics.Polynomial.Chebyshev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/Chebyshev.lean) · 33 public theorems · 0 definitions · 522 lines

This module develops the differential, affine-conjugacy, ramification, and post-critical structure of the Chebyshev polynomials $T_n, U_n \in R[X]$ of the first and second kinds:

1. The Chebyshev Pell identity $T_n^2 + (1 - X^2) U_{n-1}^2 = 1$, the first-order polynomial differential identity $n^2 (1 - T_n^2) = (1 - X^2) (T_n')^2$, parity under $X \mapsto -X$, forward invariance of $\{-1, 1\}$, affine-linear conjugacies $T_d \sim -T_d$ (for even $d$) and $T_n \sim C_n$, and uniqueness of low-degree solutions to the second-order Chebyshev ODE $(1 - X^2) Q'' = X Q' - d^2 Q$.
2. Over integral domains of characteristic zero, the fiber dichotomy $T_d^{-1}(\{-1, 1\}) = \{-1, 1\} \cup \mathrm{Crit}(T_d)$, post-critical finiteness $P_{T_d} \subseteq \{-1, 1\}$, simplicity of every critical point ($\mathrm{ord}_{T_d}(c) = 2$), and explicit evaluation of $\mathrm{Crit}(T_2)$, $T_2(\mathrm{Crit}(T_2))$, and $P_{T_2}$.
3. Over algebraically closed fields of characteristic zero, the exact critical-point count $\#\mathcal{C}(T_d) = d - 1$, critical-value locus $T_d(\mathrm{Crit}(T_d)) = \{-1, 1\}$ for $d \ge 3$ (bridged to `Polynomial.criticalValues`), and post-critical set $P_{T_d} = \{-1, 1\}$ for all $d \ge 2$.

**Main declarations**

- `Polynomial.Chebyshev.T_sq_add_one_sub_X_sq_mul_U_sq`, `Polynomial.Chebyshev.sq_mul_one_sub_T_sq_eq`: Pell and first-order differential equations for $T_n$ and $U_{n-1}$.
- `Polynomial.second_order_ode_of_differential_eq`, `Polynomial.eq_zero_of_chebyshev_ode_of_natDegree_lt`: derivation and low-degree vanishing for the second-order Chebyshev ODE $(1 - X^2) f'' = X f' - d^2 f$.
- `Polynomial.Chebyshev.isPostcriticallyFinite_T`, `Polynomial.Chebyshev.localDegree_T_of_mem_criticalPoints`: post-critical finiteness and local degree $2$ at every critical point of $T_d$.
- `Polynomial.Chebyshev.card_criticalPointsFinset_T`, `Polynomial.Chebyshev.image_criticalPoints_T`, `Polynomial.Chebyshev.criticalValues_T`, `Polynomial.Chebyshev.postCriticalSet_T`: critical-point cardinality, critical values, and post-critical set $P_{T_d} = \{-1, 1\}$ over algebraically closed fields of characteristic zero.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Ritt 1923](https://doi.org/10.1090/s0002-9947-1923-1501252-3), *Permutable Rational Functions*


### Ghioca–Tucker–Zieve Common-Iterate Rigidity for Univariate Polynomial Orbits

`PaperLib.Dynamics.Polynomial.CommonIterate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/CommonIterate.lean) · 15 public theorems · 1 definitions · 368 lines

Flags: 4 results depend on megatheorems

Formalization of the Ghioca–Tucker–Zieve single-map common-iterate theorem (`PaperLib.Polynomial.ghiocaTuckerZieve_commonIterate`, Ghioca–Tucker–Zieve 2012, *Duke Math. J.* **161**(7), 1379–1410, Theorem 1.1; equal-degree case in Ghioca–Tucker–Zieve 2008, *Invent. Math.* **171**(2), 463–483, Theorem 1.1) over fields of characteristic zero, together with under standard Lean axioms field-embedding descent, equal-degree and synchronized-orbit reductions, and positive base-case and degree-sharpness witnesses over $\mathbb{Q}$.

**Main declarations**

- `PaperLib.Polynomial.GhiocaTuckerZieveCommonIterate`, `PaperLib.Polynomial.ghiocaTuckerZieveCommonIterate_def`, `PaperLib.Polynomial.ghiocaTuckerZieveCommonIterate_iff`: specification of the single-map Ghioca–Tucker–Zieve common-iterate property for a field $K$.
- `PaperLib.Polynomial.seqIter_const_map`, `PaperLib.Polynomial.GhiocaTuckerZieveCommonIterate.of_ringHom`, `PaperLib.Polynomial.GhiocaTuckerZieveCommonIterate.exists_seqIter_eq_of_natDegree_eq`, `PaperLib.Polynomial.GhiocaTuckerZieveCommonIterate.exists_seqIter_eq_of_infinite_sync`: functorial descent along field embeddings, equal-degree exponent matching, and synchronized-orbit reduction proved under standard Lean axioms.
- `PaperLib.Polynomial.ghiocaTuckerZieve_commonIterate`, `PaperLib.Polynomial.ghiocaTuckerZieveCommonIterate_rat`, `PaperLib.Polynomial.exists_seqIter_eq_of_infinite_inter_seqOrbit`, `PaperLib.Polynomial.exists_seqIter_eq_of_natDegree_eq_of_infinite_inter_seqOrbit`, `PaperLib.Polynomial.exists_seqIter_eq_of_infinite_sync`: canonical Ghioca–Tucker–Zieve common-iterate megatheorem over characteristic-zero fields and `@[megatheorem_corollary]` consequences.
- `PaperLib.Polynomial.infinite_inter_seqOrbit_X_sq_X_pow_four_rat`, `PaperLib.Polynomial.infinite_inter_seqOrbit_neg_X_cube_X_cube_rat`, `PaperLib.Polynomial.infinite_inter_seqOrbit_X_sq_add_one_rat`, `PaperLib.Polynomial.not_exists_seqIter_eq_two_mul_X_and_X_add_one_rat`, `PaperLib.Polynomial.not_exists_seqIter_eq_two_mul_X_and_X_sq_rat`: positive base-case witnesses (unequal-degree monomials, distinct equal-degree signed monomials, and quadratic polynomials) and degree-$1$ hypothesis-sharpness counterexamples over $\mathbb{Q}$ under standard Lean axioms.

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Ghioca, Tucker & Zieve 2012](https://doi.org/10.1215/00127094-1598098), *Linear relations between polynomial orbits*; [Ghioca, Tucker & Zieve 2008](https://doi.org/10.1007/s00222-007-0087-5), *Intersections of polynomial orbits, and a dynamical Mordell–Lang conjecture*


### Ritt–Eremenko–Nguyen Commuting-Polynomial Iterate Decomposition

`PaperLib.Dynamics.Polynomial.CommutingDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/CommutingDecomposition.lean) · 10 public theorems · 0 definitions · 1,459 lines

This module proves the canonical Ritt–Eremenko–Nguyen commuting-polynomial iterate decomposition theorem (`PaperLib.Polynomial.exists_commuting_iterate_decomposition`) over algebraically closed fields of characteristic zero under standard Lean axioms, derives its consequences (minimal common-iterate realization, degree-power laws for commuting polynomials, Ritt's commuting polynomials theorem `PaperLib.Polynomial.hasCommonIterate_of_comm`, and preservation of disintegratedness under positive iterates and minimal common-iterate representatives), and proves the standard Lean axioms twist sharpness counterexample `PaperLib.Polynomial.exists_disintegrated_comm_polyIterate_not_polyIterate_two` constructing $Q(X) = X^7 + X^3$ and $f(X) = i Q^{[2]}(X)$ where $f^{[4]} = Q^{[8]}$ and $Q$ commutes with $f^{[4]}$, yet $f$ is not a $k$-th iterate $g^{[k]}$ for any $g \in K[X]$ and $k \ge 2$.

**Main declarations**

- `PaperLib.Polynomial.exists_commuting_iterate_decomposition`: Ritt–Eremenko–Nguyen theorem decomposing every non-constant $Q \in K[X]$ commuting with a positive iterate of a disintegrated polynomial $f$ as $\tilde{f}^{[m]} \circ (a X + b)$ for a disintegrated common-iterate representative $\tilde{f}$ of $f$.
- `PaperLib.Polynomial.exists_isMinimalCommonIterate_commuting_decomposition`, `PaperLib.Polynomial.exists_natDegree_eq_minCommonIterateDeg_pow`, `PaperLib.Polynomial.exists_pos_pow_minCommonIterateDeg_eq_natDegree`, `PaperLib.Polynomial.hasCommonIterate_of_comm`, `PaperLib.Polynomial.IsDisintegrated.polyIterate`, `PaperLib.Polynomial.IsMinimalCommonIterate.isDisintegrated`: minimal common-iterate realization, degree-power laws, Ritt's commuting polynomials theorem, and iterate preservation of disintegratedness.
- `PaperLib.Polynomial.minCommonIterateDeg_X_sq_add_one`, `PaperLib.Polynomial.comm_neg_X_cube_add_X_polyIterate_two`, `PaperLib.Polynomial.exists_disintegrated_comm_polyIterate_not_polyIterate_two`: base-case and twist sharpness theorems showing that $\tilde{f}$ in `PaperLib.Polynomial.exists_commuting_iterate_decomposition` must range over common-iterate representatives (`PaperLib.Polynomial.HasCommonIterate`) rather than iterate-roots ($g^{[k]} = f$).

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Ritt 1923](https://doi.org/10.1090/s0002-9947-1923-1501252-3), *Permutable Rational Functions*; [Medvedev & Scanlon 2014](https://doi.org/10.4007/annals.2014.179.1.2), *Invariant varieties for polynomial dynamical systems*


### Ramification Rigidity and Ritt's Multiplicative-Dependence Theorem for Commuting Polynomials

`PaperLib.Dynamics.Polynomial.CommutingRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/CommutingRigidity.lean) · 5 public theorems · 1 definitions · 1,484 lines

This module proves Ritt's multiplicative-dependence theorem for commuting polynomials over algebraically closed fields of characteristic zero via algebraic local degrees, post-critical orbit growth, Böttcher Laurent factorizations of fiber-product curves, formal-power-series smooth fiber injectivity, and Chebyshev differential equations.

**Main declarations**

- `PaperLib.Polynomial.localDegree_comp`, `PaperLib.Polynomial.localDegree_polyIterate`: chain rule for local degrees.
- `PaperLib.Polynomial.isPostcriticallyFinite_of_comm_of_pow_ne`: post-critical finiteness and shared post-critical locus of commuting polynomials with multiplicatively independent degrees.
- `PaperLib.Polynomial.not_isDisintegrated_of_comm_of_pow_ne`, `PaperLib.Polynomial.exists_pow_natDegree_eq_of_comm_of_isDisintegrated`: Ritt's theorem that commuting polynomials with multiplicatively independent degrees cannot be disintegrated.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Ritt 1923](https://doi.org/10.1090/s0002-9947-1923-1501252-3), *Permutable Rational Functions*


### Linear Polynomials, Polynomial Composition Rigidity, and GTZ Decomposability

`PaperLib.Dynamics.Polynomial.CompositionRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/CompositionRigidity.lean) · 63 public theorems · 4 definitions · 853 lines

Flags: 2 formalization caveats

This module develops linear polynomials, formal linear compositional inverses, polynomial composition linear rigidity over fields of characteristic zero, and Ghioca–Tucker–Zieve algebraic curve decomposability over field extensions:

1. Linear polynomials (`Polynomial.IsLinear`), invertible affine composition identities over commutative rings (`Polynomial.linear_comp_linear`, `Polynomial.inv_linear_comp_linear`, `Polynomial.linear_comp_inv_linear`), formal linear compositional inverses over fields (`Polynomial.linearInv`), and right-cancellation of polynomial composition by nonconstant polynomials (`Polynomial.eq_of_comp_eq_of_natDegree_pos`).
2. Subleading-coefficient formulas for differences of monic polynomial compositions (`Polynomial.coeff_comp_sub_comp_of_monic_eq_natDegree`, `Polynomial.eq_of_monic_comp_eq_comp`) and explicit choice-free polynomial composition linear rigidity (`Polynomial.rigidityLinear`, `Polynomial.rigidityLinear_comp_eq`, `Polynomial.comp_rigidityLinear_eq`, `Polynomial.eq_comp_linearInv_rigidityLinear`, `Polynomial.exists_linear_of_comp_eq_comp`) built on `TauCeti`'s `Polynomial.eq_C_mul_add_C_of_comp_eq_comp`.
3. Ghioca–Tucker–Zieve curve decomposability (`Polynomial.IsGTZDecomposableWith`) together with its degree equality, symmetry, linear inner-factor invariance, algebraic composition-rigidity reductions (`Polynomial.isGTZDecomposableWith_of_map_comp_eq`, `Polynomial.isGTZDecomposableWith_of_map_comp_eq_of_inner_comp_eq`), and affine parameter evaluation (`Polynomial.eval_linearInv_eq_of_comp_eq`).

**Main declarations**

- `Polynomial.IsLinear`: predicate asserting $\mathrm{natDegree}(p) = 1$.
- `Polynomial.linearInv`: formal linear compositional inverse $\mathrm{leadingCoeff}(l)^{-1}(X - \mathrm{coeff}(l, 0))$ over a field.
- `Polynomial.rigidityLinear`: explicit affine intertwining polynomial relating equal-degree nonconstant right composition factors over a characteristic-zero field.
- `Polynomial.IsGTZDecomposableWith`: Ghioca–Tucker–Zieve curve decomposability of $(F, G)$ with inner factor $H$ over an extension field $L / K$.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Ritt 1922](https://doi.org/10.1090/s0002-9947-1922-1501189-9), *Prime and Composite Polynomials*; [Ghioca, Tucker & Zieve 2008](https://doi.org/10.1007/s00222-007-0087-5), *Intersections of polynomial orbits, and a dynamical Mordell–Lang conjecture*


### Marked Cubic Polynomial Moduli and Preperiodic Curves

`PaperLib.Dynamics.Polynomial.CubicModuli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/CubicModuli.lean) · 56 public theorems · 16 definitions · 761 lines

This module develops the algebraic and Zariski-topological carriers for preperiodic critical-orbit curves in the moduli space of cubic polynomials with a marked finite critical point under standard Lean axioms, culminating in Milnor's cubic preperiodic curve conjecture.

**Main declarations**

- `Function.IsStrictlyPeriodicPt`, `Function.IsPreperiodicPt`, `Function.IsStrictlyPreperiodicPt`, `Function.iterate_add_gcd_eq_of_iterate_eq`, `Function.isStrictlyPreperiodicPt_iff_dvd`.
- `Polynomial.MarkedCubic`, `Polynomial.MarkedCubic.AreLinearlyConjugate`, `Polynomial.markedCubicSetoid`, `Polynomial.brannerHubbard`, `Polynomial.markedBrannerHubbard`, `Polynomial.exists_areLinearlyConjugate_markedBrannerHubbard`, `Polynomial.areLinearlyConjugate_markedBrannerHubbard_iff`.
- `Polynomial.veroneseQuad`, `Polynomial.cubicModuliSpace`, `Polynomial.markedCubicQuotEquiv`, `Polynomial.cubicStrictlyPreperiodicSet`, `Polynomial.cubicPreperiodicCurve`, `Polynomial.MilnorCubicPreperiodicConjectureFor`, `Polynomial.MilnorCubicPreperiodicConjecture`.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Branner & Hubbard 1988](https://doi.org/10.1007/bf02392275), *The iteration of cubic polynomials Part I: The global topology of parameter space*; [Bonifant, Kiwi & Milnor 2010](https://doi.org/10.1090/s1088-4173-10-00204-3), *Cubic polynomial maps with periodic critical orbit, Part II: Escape regions*


### Disintegrated Polynomials, Semi-Conjugacy, and Minimal Common Iterates

`PaperLib.Dynamics.Polynomial.Disintegrated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/Disintegrated.lean) · 63 public theorems · 8 definitions · 974 lines

Flags: 1 formalization caveat

This module develops disintegrated polynomials (`PaperLib.Polynomial.IsDisintegrated`) and positive iterates of disintegrated polynomials (`PaperLib.Polynomial.IsIterateOfDisintegrated`), polynomial semi-conjugacy (`PaperLib.Polynomial.IsSemiConjugate`), common iterates (`PaperLib.Polynomial.HasCommonIterate`) and common semi-conjugacy of iterates (`PaperLib.Polynomial.IteratesSemiConjugateToCommon`), and minimal common-iterate representatives and degrees (`PaperLib.Polynomial.minCommonIterateDeg`, `PaperLib.Polynomial.IsMinimalCommonIterate`), together with standard Lean axioms positive and negative benchmark witnesses (including $X^2 + 1$, $X^3 + X$, $-X^3 - X$, $X^7 + X^3$, non-semi-conjugacy of $X^2$ and $X^2 + 1$, and commuting monomials $X^2, X^3$ sharing no iterate).

**Main declarations**

- `PaperLib.Polynomial.polyIterate_X`, `PaperLib.Polynomial.comp_polyIterate_comm`, `PaperLib.Polynomial.polyIterate_comp_comm`, `PaperLib.Polynomial.leadingCoeff_polyIterate`, `PaperLib.Polynomial.polyIterate_X_pow`, `PaperLib.Polynomial.polyIterate_chebyshev_C`, `PaperLib.Polynomial.monic_chebyshev_C`, `PaperLib.Polynomial.natDegree_chebyshev_C`, `PaperLib.Polynomial.leadingCoeff_chebyshev_C`, `PaperLib.Polynomial.chebyshev_C_comp_neg_X`: iterates of monomials and monic Chebyshev polynomials $C_d$, monicity, natural degree, and parity.
- `PaperLib.Polynomial.IsDisintegrated`, `PaperLib.Polynomial.IsIterateOfDisintegrated`: disintegrated polynomials ($\deg f \ge 2$ and not linearly conjugate to $X^d$ or $\pm C_d$), linear-conjugacy invariance, descent from positive iterates, and explicit positive/negative witnesses.
- `PaperLib.Polynomial.IsSemiConjugate`, `PaperLib.Polynomial.HasCommonIterate`, `PaperLib.Polynomial.IteratesSemiConjugateToCommon`: semi-conjugacy, common iterates, and common semi-conjugacy of positive iterates, with non-semi-conjugacy witness $X^2$ vs $X^2 + 1$ and non-disintegrated Ritt sharpness witness `PaperLib.Polynomial.not_hasCommonIterate_X_sq_X_cube`.
- `PaperLib.Polynomial.minCommonIterateDeg`, `PaperLib.Polynomial.IsMinimalCommonIterate`, `PaperLib.Polynomial.exists_isMinimalCommonIterate`: minimal degree $\delta(f) \ge 2$ among nonlinear polynomials sharing a common iterate with $f$.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Medvedev & Scanlon 2014](https://doi.org/10.4007/annals.2014.179.1.2), *Invariant varieties for polynomial dynamical systems*; [Ritt 1923](https://doi.org/10.1090/s0002-9947-1923-1501252-3), *Permutable Rational Functions*


### Dynamical Stability of Polynomials (Odoni Stability)

`PaperLib.Dynamics.Polynomial.DynamicalStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/DynamicalStability.lean) · 22 public theorems · 2 definitions · 417 lines

This module develops the general theory of dynamically stable univariate polynomials in the sense of Odoni (1985): a polynomial $f \in R[X]$ is *dynamically stable* (`Polynomial.IsDynamicallyStable`) if every composition iterate $f^{[n]}$ (`Polynomial.polyIterate`) is irreducible in $R[X]$.

**Main definitions**

- `Polynomial.IsDynamicallyStable`: Odoni dynamical stability predicate for univariate polynomials $f \in R[X]$, asserting that every composition iterate $f^{[n]}$ is irreducible in $R[X]$.

**Main results**

- `Polynomial.isDynamicallyStable_def`, `Polynomial.isDynamicallyStable_iff`, `Polynomial.isDynamicallyStable_iff_forall_one_le`, `Polynomial.IsDynamicallyStable.irreducible_polyIterate`, `Polynomial.IsDynamicallyStable.irreducible`, `Polynomial.IsDynamicallyStable.ne_zero`, `Polynomial.IsDynamicallyStable.polyIterate`, `Polynomial.IsDynamicallyStable.one_le_natDegree`: characterizations and core algebraic closure properties of dynamical stability.
- `Polynomial.irreducible_of_irreducible_map`, `Polynomial.IsDynamicallyStable.of_map`: descent of irreducibility and dynamical stability from $L[X]$ to $K[X]$ along any field extension $K \to L$.
- `Polynomial.irreducible_affine_comp_iff`, `Polynomial.irreducible_C_inv_mul_comp_C_mul_X_iff`, `Polynomial.polyIterate_C_inv_mul_comp_C_mul_X`, `Polynomial.isDynamicallyStable_C_inv_mul_comp_C_mul_X_iff`: invariance of irreducibility and dynamical stability under invertible affine substitution and linear conjugation over a field.
- `Polynomial.IsDynamicallyStable.irredFactorCount_polyIterate_eq_one`, `Polynomial.IsDynamicallyStable.isEventuallyStablePair_zero`: every dynamically stable polynomial over a field has `irredFactorCount = 1` on all iterates and satisfies eventual stability at $0$.
- `Polynomial.IsEisensteinAt.polyIterate`, `Polynomial.IsEisensteinAt.irreducible_polyIterate_of_monic`, `Polynomial.IsEisensteinAt.isDynamicallyStable_map_fractionRing`: Odoni's theorem that every positive iterate of a monic Eisenstein polynomial of degree at least $2$ is again Eisenstein, yielding irreducible iterates over prime-ideal domains and dynamical stability over fraction fields of integrally closed domains.
- `Polynomial.isDynamicallyStable_C_mul_X_add_C`, `Polynomial.isDynamicallyStable_X`, `Polynomial.not_isDynamicallyStable_X_pow`: affine-linear and monomial benchmarks.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Dynatomic Polynomials, Möbius Inversion, and Formal Periodic Points

`PaperLib.Dynamics.Polynomial.Dynatomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/Dynatomic.lean) · 42 public theorems · 4 definitions · 1,123 lines

Flags: 1 formalization caveat

This module develops formal periodic polynomials $P^{[d]}(X) - X$, dynatomic rational functions $\Phi_{n, P}^*(X) = \prod_{d \mid n} (P^{[d]}(X) - X)^{\mu(n/d)}$ (`PaperLib.Polynomial.dynatomicRatFunc`), dynatomic polynomial lifts $\Phi_{n, P}(X)$ (`PaperLib.Polynomial.dynatomic`), explicit evaluations on the quadratic family $X^2 + c$, the Morton–Silverman theorem on polynomiality, degree, base change, minimal-period roots, and integral descent for monic $\mathbb{Z}[X]$ polynomials in characteristic zero, and explicit quadratic normal-form conjugation in characteristic $\ne 2$ together with hyperbolic and parabolic dynatomic root benchmarks. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Polynomial.dynatomicRatFunc`: the $n$-th dynatomic rational function $\Phi_{n, P}^* \in \mathrm{RatFunc}(R)$.
- `PaperLib.Polynomial.dynatomic`: the $n$-th dynatomic polynomial lift $\Phi_{n, P} \in R[X]$.

**Main results**

- `PaperLib.Polynomial.natDegree_polyIterate_sub_X`, `PaperLib.Polynomial.polyIterate_sub_X_ne_zero`, `PaperLib.Polynomial.monic_polyIterate_sub_X`, `PaperLib.Polynomial.isRoot_polyIterate_sub_X`: degree, nonvanishing, monicity, and periodic-point root characterization of $P^{[d]}(X) - X$.
- `PaperLib.Polynomial.dynatomicRatFunc_prime_pow`, `PaperLib.Polynomial.dynatomicRatFunc_ne_zero`, `PaperLib.Polynomial.prod_dynatomicRatFunc_eq`: prime-power formula, nonvanishing, and multiplicative Möbius inversion for $\Phi_{n, P}^*$.
- `PaperLib.Polynomial.eq_dynatomic_of_algebraMap_eq`, `PaperLib.Polynomial.dynatomic_one_X_sq_add_C`, `PaperLib.Polynomial.dynatomic_two_X_sq_add_C`, `PaperLib.Polynomial.dynatomic_three_X_sq_add_C`: uniqueness of polynomial lifts and explicit quadratic formulas for $n = 1, 2, 3$ over any integral domain.
- `PaperLib.Polynomial.nonneg_sum_moebius_rootMultiplicity_polyIterate_sub_X`, `PaperLib.Polynomial.one_le_sum_moebius_rootMultiplicity_of_minimalPeriod`, `PaperLib.Polynomial.exists_algebraMap_eq_dynatomicRatFunc`, `PaperLib.Polynomial.algebraMap_dynatomic_eq`, `PaperLib.Polynomial.prod_dynatomic_eq_polyIterate_sub_X`, `PaperLib.Polynomial.dynatomic_dvd_polyIterate_sub_X`, `PaperLib.Polynomial.monic_dynatomic`, `PaperLib.Polynomial.natDegree_dynatomic_eq_sum_moebius`, `PaperLib.Polynomial.map_dynatomic`, `PaperLib.Polynomial.isRoot_dynatomic_of_minimalPeriod`: the Morton–Silverman theorem in characteristic zero.
- `PaperLib.Polynomial.algebraMap_dynatomic_int_eq`, `PaperLib.Polynomial.monic_dynatomic_int`, `PaperLib.Polynomial.prod_dynatomic_int_eq_polyIterate_sub_X`, `PaperLib.Polynomial.map_int_rat_dynatomic`: integral descent for monic polynomials in $\mathbb{Z}[X]$.
- `PaperLib.Polynomial.comp_quadratic_normal_form_eq_X_sq_add_C`, `PaperLib.Polynomial.isLinearConjugacy_quadratic_X_sq_add_C`, `PaperLib.Polynomial.not_isRoot_dynatomic_two_X_sq_sub_two`, `PaperLib.Polynomial.isRoot_dynatomic_two_X_sq_sub_three_quarters`: quadratic normal-form conjugation for $2 \ne 0$ and dynatomic root benchmarks.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*


### Polynomial Dynamical Eigensystems and Kawaguchi Eigensystem Canonical Heights

`PaperLib.Dynamics.Polynomial.EigensystemHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/EigensystemHeight.lean) · 67 public theorems · 7 definitions · 1,286 lines

Flags: 1 formalization caveat

This module develops finite-family polynomial word iterates (`Polynomial.wordIter`) and their bridge to endomorphism word semigroups (`Dynamics.evalWord`, `Dynamics.semigroupOrbit`), degree sums (`Polynomial.eigensystemDegSum`), and the Kawaguchi dynamical eigensystem canonical height (`NumberField.eigensystemCanonicalHeight`) for a finite polynomial family $f : \iota \to K[X]$ over a number field $K$ satisfying $\#\iota < \sum_{i \in \iota} \deg(f_i)$.

**Main declarations**

- `Polynomial.wordIter`, `Polynomial.wordIter_zero`, `Polynomial.wordIter_succ`, `Polynomial.wordIter_one`, `Polynomial.wordIter_snoc`, `Polynomial.aeval_wordIter_eq_evalWord_ofFn`, `Polynomial.eval_wordIter_eq_evalWord_ofFn`, `Polynomial.aeval_wordIter_mem_semigroupOrbit`, `Polynomial.semigroupOrbit_eq_iUnion_wordIter`, `Polynomial.sum_fin_succ_wordIter_aeval`, `Polynomial.sum_fin_succ_wordIter_aeval_snoc`: finite-family polynomial word iterates, semigroup orbit bridge, and word-sum splitting laws.
- `Polynomial.eigensystemDegSum`, `Polynomial.eigensystemDegSum_pos_of_card_lt`, `Polynomial.one_le_eigensystemDegSum_of_card_lt`, `Polynomial.two_le_eigensystemDegSum_of_card_lt`: total degree sum of a finite polynomial family.
- `NumberField.eigensystemHeightConst`, `NumberField.abs_sum_absLogHeight₁_aeval_sub_le`, `NumberField.eigensystemHeightOp`, `NumberField.eigensystemHeightOp_iterate_eq_sum`, `NumberField.eigensystemHeightApprox`, `NumberField.eigensystemCanonicalHeight`: uniform eigensystem distortion constant, averaging operator, approximants, and canonical height.
- `NumberField.abs_eigensystemHeightApprox_succ_sub_le`, `NumberField.cauchySeq_eigensystemHeightApprox`, `NumberField.tendsto_eigensystemHeightApprox`, `NumberField.abs_eigensystemCanonicalHeight_sub_absLogHeight₁_le`, `NumberField.eigensystemCanonicalHeight_nonneg`, `NumberField.sum_eigensystemCanonicalHeight_aeval`, `NumberField.sum_eigensystemCanonicalHeight_wordIter`, `NumberField.abs_sum_absLogHeight₁_wordIter_sub_le`, `NumberField.eq_eigensystemCanonicalHeight_of_sum_eq_and_bdd`: Kawaguchi eigensystem canonical height existence, uniform naive-height bound, eigenfunction sum identities, and uniqueness.
- `NumberField.eigensystemCanonicalHeight_eq_zero_iff`, `NumberField.eigensystemCanonicalHeight_pos_iff`, `NumberField.sum_eigensystemCanonicalHeight_eval`, `NumberField.sum_eigensystemCanonicalHeight_wordIter_eval`, `NumberField.abs_sum_absLogHeight₁_wordIter_eval_sub_le`, `NumberField.eigensystemCanonicalHeight_eq_zero_iff_eval`, `NumberField.eigensystemCanonicalHeight_pos_iff_eval`: semigroup-orbit finiteness characterization and `Polynomial.eval` specializations over $K$.
- `NumberField.tendsto_eigensystemHeightApprox_of_isAlgebraic`, `NumberField.exists_abs_eigensystemCanonicalHeight_sub_le`, `NumberField.sum_eigensystemCanonicalHeight_aeval_of_isAlgebraic`, `NumberField.eq_eigensystemCanonicalHeight_of_sum_eq_and_bdd_of_isAlgebraic`, `NumberField.eigensystemCanonicalHeight_eq_zero_iff_of_isAlgebraic`: Kawaguchi eigensystem canonical height over any characteristic-zero `ℚ`-algebraic base field `K` (including `ℚ̄`).
- `NumberField.pairEigensystemCanonicalHeight`, `NumberField.exists_abs_pairEigensystemCanonicalHeight_sub_le`, `NumberField.sum_pairEigensystemCanonicalHeight_aeval`, `NumberField.eq_pairEigensystemCanonicalHeight_of_sum_eq_and_bdd`, `NumberField.pairEigensystemCanonicalHeight_eq_zero_iff`: planar eigensystem canonical height on `L × L`.
- `NumberField.eigensystemCanonicalHeight_sq_witness`, `NumberField.eigensystemHeightApprox_shift_diverges`, `NumberField.not_exists_eigensystemCanonicalHeight_shift`: `[Nontrivial]` non-vacuity and sharpness witnesses on $\mathbb{Q}$ indexed by `Fin 2`.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Baker & Rumely 2010](https://doi.org/10.1090/surv/159), *Potential Theory and Dynamics on the Berkovich Projective Line*


### Eventual Stability of Rational Maps on the Projective Line

`PaperLib.Dynamics.Polynomial.EventualStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/EventualStability.lean) · 70 public theorems · 10 definitions · 872 lines

This module develops irreducible factor counting with multiplicity for univariate polynomials over unique factorization domains (`Polynomial.irredFactorCount`), iterated preimage polynomials and eventual stability for rational map pairs $(p, q)$ on $\mathbb{P}^1(K)$ (`Polynomial.iteratedPreimagePoly`, `Polynomial.IsEventuallyStablePair`), affine conjugation invariance for polynomials, the canonical `RatFunc K` degree and projective evaluation interface (`RatFunc.natDegree`, `RatFunc.evalP1`, `RatFunc.iteratedPreimagePoly`, `RatFunc.IsEventuallyStable`), coprime fraction invariance matching the textbook formulation $\phi^n = f_n / g_n$, and the canonical statement of the Jones–Levy Eventual Stability Conjecture (`RatFunc.JonesLevyConjectureFor`, `RatFunc.JonesLevyConjecture`) together with concrete `[Nontrivial]` witnesses over $\mathbb{Q}$.

**Main declarations**

- `Polynomial.irredFactorCount`: number of irreducible factors of $f \in R[X]$ counted with multiplicity via `UniqueFactorizationMonoid.factors`, with multiplicativity, power, product, `normalizedFactors`, affine change-of-variables invariance, and degree upper bound lemmas.
- `Polynomial.iteratedPreimagePoly`, `Polynomial.IsEventuallyStablePair`: depth-$n$ preimage polynomials $p_n - \alpha q_n$ (for $\alpha \in K$) and $q_n$ (for $\alpha = \infty$), their root bridge to `Polynomial.evalP1`, nonvanishing for formal degree $d \ge 1$, boundedness characterizations, and affine polynomial conjugation invariance.
- `RatFunc.natDegree`, `RatFunc.evalP1`, `RatFunc.iteratedPreimagePoly`, `RatFunc.IsEventuallyStable`: canonical degree $\max(\deg \phi.\mathrm{num}, \deg \phi.\mathrm{denom})$, projective evaluation on $\mathbb{P}^1(L)$, iterated preimage polynomials, eventual stability, and independence from the choice of coprime fraction representation $\phi^n = f_n / g_n$.
- `RatFunc.JonesLevyConjectureFor`, `RatFunc.JonesLevyConjecture`: canonical open conjecture predicate and global statement over number fields, with concrete positive and negative degree-$2$ witnesses for $z \mapsto z^2$ over $\mathbb{Q}$ at $\alpha = -1$ and $\alpha = 0$.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Jones & Levy 2017](https://doi.org/10.1142/s1793042117501263), *Eventually stable rational functions*; [Jones 2013](https://doi.org/10.5802/pmb.a-154), *Galois representations from pre-image trees: an arboreal survey*


### Projective Wronskian, Homogeneous Chain Rule, and Resultant Composition

`PaperLib.Dynamics.Polynomial.HomogeneousResultant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/HomogeneousResultant.lean) · 49 public theorems · 1 definitions · 822 lines

This module develops the algebraic theory of root multiplicity via Taylor-shifted polynomials, associativity of homogenized univariate composition (`Polynomial.homComp_assoc`), polynomial reflection identities, preservation of coprime rational map pairs under coordinate reflection (`Polynomial.IsRationalMapPair.reflect_swap`), Euler's reflection derivative identity, the sharp degree bound $2d - 2$ and reflection symmetry for `Polynomial.wronskian`, the homogeneous chain rule, the Wronskian composition law, Euclidean division and Bézout resultant certificates, and resultant multiplicativity under homogenized composition.

**Main declarations**

- `Polynomial.coeff_taylor_eq_zero_of_lt_rootMultiplicity`, `Polynomial.coeff_taylor_rootMultiplicity_ne_zero`, `Polynomial.exists_taylor_eq_X_pow_mul`, `Polynomial.rootMultiplicity_le_natDegree`: Taylor-shift vanishing, root-multiplicity factorization, and degree bound over commutative rings.
- `Polynomial.homComp_assoc`: associativity of `Polynomial.homComp`.
- `Polynomial.IsRationalMapPair.reflect_swap`, `Polynomial.X_mul_derivative_reflect_add_reflect_derivative`, `Polynomial.natDegree_wronskian_le`, `Polynomial.wronskian_reflect`: preservation of coprime rational map pairs under coordinate reflection, Euler's reflection derivative identity, degree bound $2d - 2$, and reflection symmetry of `Polynomial.wronskian`.
- `Polynomial.mul_derivative_homComp_sub`, `Polynomial.mul_derivative_homComp_sub_eq_neg`, `Polynomial.wronskian_homComp`, `Polynomial.wronskian_homComp_eq_neg`, `Polynomial.homCompQuot`, `Polynomial.homComp_eq_C_eval_mul_pow_add_mul_homCompQuot`, `Polynomial.exists_bezout_common_factor_certificate`: the homogeneous chain rule, Wronskian composition law, division certificate by $p - a q$, and Bézout resultant certificate.
- `Polynomial.resultant_sub_C_mul_homComp`, `Polynomial.resultant_homComp_left`, `Polynomial.resultant_homComp_homComp`, `Polynomial.resultant_homComp_derivative`: resultant composition identities for homogenized univariate compositions.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*


### Polynomial Iterates, Taylor Congruences, and Quadratic Perturbation Iteration

`PaperLib.Dynamics.Polynomial.IterateTaylorCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/IterateTaylorCongruence.lean) · 68 public theorems · 4 definitions · 973 lines

This module formalizes polynomial composition iterates $P^{[k]}$, first- and second-order Taylor expansions of polynomials over semirings and commutative rings via Hasse derivatives, chain rules for first and second formal derivatives of polynomial compositions and iterates, affine step iteration and geometric-sum congruences modulo $\pi$ and $\pi^2$, the Desjardins–Zieve quadratic perturbation iteration formula modulo $\pi^3$, and the sum-of-squares identity and prime divisibility criteria needed for $p$-adic polynomial dynamics.

**Main declarations**

- `Polynomial.polyIterate`: the $k$-th polynomial composition iterate $P^{[k]} = (Q \mapsto P \circ Q)^{[k]}(X)$, with evaluation bridges `Polynomial.eval_polyIterate`, `Polynomial.aeval_polyIterate`, and degree formula `Polynomial.natDegree_polyIterate`.
- `Polynomial.exists_eval_add_eq_taylor_one`, `Polynomial.exists_eval_add_eq_taylor_two`, `Polynomial.eval_add_mul_sub_mem_span_sq`, `Polynomial.eval_add_mul_sub_hasseDeriv_two_mem_span_cube`, `Polynomial.two_mul_eval_add_mul_sub_mem_span_cube`: first- and second-order polynomial Taylor expansions via `Polynomial.hasseDeriv` and congruences modulo $(\pi^2)$ and $(\pi^3)$.
- `Polynomial.eval_derivative_polyIterate`, `Polynomial.derivative_derivative_comp`, `Polynomial.eval_derivative_derivative_comp`: chain rules for first and second derivatives of polynomial compositions and iterates.
- `Polynomial.affineStep`, `Polynomial.quadPerturbSum`, `Polynomial.HasQuadraticPerturbation`: affine step iteration, the Desjardins–Zieve quadratic perturbation sum $Q_i(\alpha)$, and the quadratic perturbation congruence modulo $(\pi^3)$.
- `Polynomial.HasQuadraticPerturbation.iterate_zero_sub_quadPerturbSum_mem_span_cube`, `Polynomial.HasQuadraticPerturbation.iterate_prime_zero_sub_mem_span_cube_of_ge_five`, `Polynomial.HasQuadraticPerturbation.iterate_three_zero_sub_three_sq_mul_sub_mem_span_cube`: Desjardins–Zieve iteration formulas modulo $(\pi^3)$ and prime-order reductions for $p \ge 5$ and $p = 3$.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Baker & Rumely 2010](https://doi.org/10.1090/surv/159), *Potential Theory and Dynamics on the Berkovich Projective Line*


### Iterated Discriminant Formula for Rational Maps on the Projective Line

`PaperLib.Dynamics.Polynomial.IteratedDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/IteratedDiscriminant.lean) · 21 public theorems · 0 definitions · 531 lines

This module establishes the Jones–Manes discriminant formula for homogenized univariate polynomial compositions and dehomogenized rational iterates on the projective line $\mathbb{P}^1$ (under explicit degree, top-coefficient, and projective orbit hypotheses at $\infty$, as well as unconditionally over algebraically closed extension fields), together with its specialization to the quadratic rational family $\phi(x) = (x^2 + a)/x^2$ and explicit rational iterates at $a = 1$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Dynamics.Polynomial.resultant_eq_sign_mul_leadingCoeff_pow_mul_resultant`, `PaperLib.Dynamics.Polynomial.resultant_ne_zero_of_isCoprime`, `PaperLib.Dynamics.Polynomial.resultant_wronskian_right_of_splits`, `PaperLib.Dynamics.Polynomial.resultant_homComp_chain_rule`: resultant padding, coprimality nonvanishing, Wronskian splitting resultant, and homogenized composition resultant chain rule.
- `PaperLib.Dynamics.Polynomial.discr_homComp_of_splits`: the Jones–Manes discriminant formula for homogenized univariate compositions $\Phi_{\deg g}(g; p, q)$.
- `PaperLib.Dynamics.Polynomial.discr_iterateP_of_natDegree_eq`, `PaperLib.Dynamics.Polynomial.discr_iterateP_of_coeff_ne_zero`, `PaperLib.Dynamics.Polynomial.discr_iterateP_of_splits`, `PaperLib.Dynamics.Polynomial.discr_iterateP_map_algClosed_of_natDegree_eq`, `PaperLib.Dynamics.Polynomial.discr_iterateP_map_algClosed`: iterated discriminant formulas for rational map pairs on $\mathbb{P}^1$.
- `PaperLib.Dynamics.Polynomial.eval_zero_homComp_X_sq_add_C_X_sq`, `PaperLib.Dynamics.Polynomial.eval_zero_iterateP_X_sq_add_C_X_sq`, `PaperLib.Dynamics.Polynomial.wronskian_X_sq_add_C_X_sq`, `PaperLib.Dynamics.Polynomial.resultant_X_sq_X_sq_add_C`, `PaperLib.Dynamics.Polynomial.discr_iterateP_X_sq_add_C_X_sq`, `PaperLib.Dynamics.Polynomial.discr_iterateP_X_sq_add_C_X_sq_leadingCoeff`, `PaperLib.Dynamics.Polynomial.iterateP_one_X_sq_add_one_X_sq`, `PaperLib.Dynamics.Polynomial.natDegree_iterateP_one_X_sq_add_one_X_sq`, `PaperLib.Dynamics.Polynomial.iterateP_two_X_sq_add_one_X_sq`, `PaperLib.Dynamics.Polynomial.natDegree_iterateP_two_X_sq_add_one_X_sq`, `PaperLib.Dynamics.Polynomial.exists_discr_iterateP_two_X_sq_add_one_X_sq`: quadratic iterated discriminant formulas and explicit rational iterates for $\phi(x) = (x^2 + a)/x^2$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*


### Böttcher GCD Reduction and Rational Parametrization Inverses

`PaperLib.Dynamics.Polynomial.LaurentIntertwiner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/LaurentIntertwiner.lean) · 2 public theorems · 5 definitions · 1,462 lines

This module develops the Laurent-series common right compositional factor reduction for commuting polynomials over algebraically closed fields of characteristic zero:

1. Multiplicative-independence growth (`PaperLib.Polynomial.exists_large_coprime_quotients_of_pow_ne`): if $d, e \ge 2$ satisfy $d^u \ne e^v$ for all $u, v > 0$, then there exist arbitrarily large coprime quotients $m = d^u / \gcd(d^u, e^v)$ and $n = e^v / \gcd(d^u, e^v)$.
2. Two-stage Böttcher GCD reduction and rational inverse (`PaperLib.Polynomial.exists_coprime_intertwiner_with_rat_inv`): factoring out the greatest common right compositional divisors $R$ and $R_2$ of $(F^{[u]}, Q^{[v]})$ and $(R \circ A_1, R \circ B_1)$ via roots-of-unity splittings in `LaurentSeries K` yields coprime-degree polynomials $A_1, B_1, A_2, B_2 \in K[X]$ satisfying $A_1 \circ B_2 = B_1 \circ A_2$ such that $X$ lies in the rational function field $K(B_2(X), A_2(X))$.

**Main declarations**

- `PaperLib.Polynomial.exists_large_coprime_quotients_of_pow_ne`: simultaneously large coprime quotients $d^u / \gcd(d^u, e^v)$ and $e^v / \gcd(d^u, e^v)$ from multiplicative independence.
- `PaperLib.Polynomial.exists_coprime_intertwiner_with_rat_inv`: two-stage Böttcher right-factor elimination producing $A_1 \circ B_2 = B_1 \circ A_2$ together with a bivariate rational inverse for $(B_2, A_2)$.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Ritt 1923](https://doi.org/10.1090/s0002-9947-1923-1501252-3), *Permutable Rational Functions*; [Ritt 1922](https://doi.org/10.1090/s0002-9947-1922-1501189-9), *Prime and Composite Polynomials*


### Linearly Monomial Polynomials, Depressed Normal Forms, and Linear Intertwiners

`PaperLib.Dynamics.Polynomial.LinearIntertwiner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/LinearIntertwiner.lean) · 59 public theorems · 9 definitions · 713 lines

Flags: 1 formalization caveat

Monomial and linearly monomial polynomials, Tschirnhaus depressed normal forms over characteristic zero fields, field-extension invariance, and finiteness of linear intertwiners $a \circ F = G \circ b$:

1. `Polynomial.IsMonomialPoly`, `Polynomial.IsMonicMonomialPoly`, `Polynomial.IsLinearlyMonomial`.
2. `Polynomial.depressShift`, `Polynomial.depressConst`, `Polynomial.depressNorm`, `Polynomial.isLinearlyMonomial_tfae`, `Polynomial.isLinearlyMonomial_map_iff`.
3. Finiteness of linear intertwiners (`Polynomial.finite_linear_intertwiners*`).
4. `[Nontrivial]` witnesses and sharpness counterexample on $\mathbb{Q}[X]$.

**Main declarations**

- `Polynomial.IsMonomialPoly`, `Polynomial.IsMonicMonomialPoly`, `Polynomial.IsLinearlyMonomial`
- `Polynomial.depressShift`, `Polynomial.depressConst`, `Polynomial.depressNorm`
- `Polynomial.isLinearlyMonomial_tfae`, `Polynomial.not_isLinearlyMonomial_iff_exists_coeff_depressNorm_ne_zero`, `Polynomial.isLinearlyMonomial_map_iff`
- `Polynomial.finite_linear_intertwiners`, `Polynomial.finite_linear_intertwiners_right`, `Polynomial.finite_linear_intertwiners_left`, `Polynomial.finite_linear_intertwiners_finsets`, `Polynomial.finite_linear_intertwiners_finset`, `Polynomial.finite_linear_intertwiners_family`
- `Polynomial.isLinearlyMonomial_X_sq`, `Polynomial.isLinearlyMonomial_X_add_one_sq`, `Polynomial.not_isLinearlyMonomial_X_cube_add_X`, `Polynomial.infinite_linear_intertwiners_X_sq`

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Ritt 1922](https://doi.org/10.1090/s0002-9947-1922-1501189-9), *Prime and Composite Polynomials*


### Dynamical Pullbacks, Invariant Hypersurfaces, and Medvedev–Scanlon Classification

`PaperLib.Dynamics.Polynomial.MedvedevScanlon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/MedvedevScanlon.lean) · 22 public theorems · 2 definitions · 1,137 lines

Flags: **1 megatheorem** (stated, not proved) · 5 results depend on megatheorems

This module develops coordinatewise dynamical pullbacks (`PaperLib.MvPolynomial.dynPullback`) and irreducible invariant hypersurfaces (`PaperLib.MvPolynomial.IsInvariantHypersurface`) for split polynomial self-maps $(f_0, g_1, \dots, g_n) : \mathbb{A}^{n+1} \to \mathbb{A}^{n+1}$, states the unified Medvedev–Scanlon–Pakovich polynomial-parametrization megatheorem for invariant hypersurfaces over algebraically closed fields of characteristic zero (`PaperLib.MvPolynomial.medvedevScanlon_invariantHypersurface_param`), derives both the general semi-conjugacy theorem (`PaperLib.MvPolynomial.medvedevScanlon_invariantHypersurface`) and the diagonal graph classification (`PaperLib.MvPolynomial.medvedevScanlon_diagonal_invariantHypersurface`) as `@[megatheorem_corollary]` theorems (the latter via an elementary char-0 polynomial semiconjugacy factorization argument and multivariate division), derives further disintegrated family and pair specializations, and establishes geometric invariance, base-case witnesses, and hypothesis-sharpness counterexamples under standard Lean axioms (`propext`, `Classical.choice`, (`Quot.sound`) demonstrating that `PaperLib.Polynomial.IsIterateOfDisintegrated` is strictly indispensable.

**Megatheorems (literature results taken as axioms)**

- `medvedevScanlon_invariantHypersurface_param` — Medvedev–Scanlon–Pakovich Invariant Hypersurface Parametrization Theorem [Medvedev & Scanlon 2014]

**Main definitions**

- `PaperLib.MvPolynomial.dynPullback`: the $R$-algebra endomorphism $P(X_0, X_1, \dots, X_n) \mapsto P(f_0(X_0), g_1(X_1), \dots, g_n(X_n))$ on `MvPolynomial (Fin (n + 1)) R`.
- `PaperLib.MvPolynomial.IsInvariantHypersurface`: predicate that $P \in R[X_0, \dots, X_n]$ is irreducible and divides its dynamical pullback `dynPullback f₀ g P`.

**Main results**

- `PaperLib.MvPolynomial.aeval_dynPullback`, `PaperLib.MvPolynomial.eval_dynPullback`: evaluation laws for dynamical pullbacks.
- `PaperLib.MvPolynomial.IsInvariantHypersurface.aeval_eq_zero_of_aeval_eq_zero`, `PaperLib.MvPolynomial.IsInvariantHypersurface.eval_eq_zero_of_eval_eq_zero`, `PaperLib.MvPolynomial.isInvariantHypersurface_X_one_sub_X_two`, `PaperLib.MvPolynomial.not_isInvariantHypersurface_one`, `PaperLib.MvPolynomial.not_isInvariantHypersurface_X_one_sub_X_two_sub_one`, `PaperLib.MvPolynomial.not_isInvariantHypersurface_X_one_sub_X_two_add_one`: geometric forward-pullback invariance and positive/negative witnesses under standard Lean axioms.
- `PaperLib.MvPolynomial.medvedevScanlon_invariantHypersurface_param`: unified Medvedev–Scanlon– Pakovich polynomial-parametrization megatheorem for irreducible invariant hypersurfaces of $(X^d, g_1, \dots, g_n)$ with each $g_i$ a positive iterate of a disintegrated polynomial.
- `PaperLib.MvPolynomial.medvedevScanlon_invariantHypersurface`: Medvedev–Scanlon invariant-hypersurface semi-conjugacy theorem, proved as a `@[megatheorem_corollary]` from `medvedevScanlon_invariantHypersurface_param`.
- `PaperLib.MvPolynomial.medvedevScanlon_diagonal_invariantHypersurface`: Medvedev–Scanlon diagonal invariant-hypersurface graph classification for $(X^d, g, \dots, g)$, proved as a `@[megatheorem_corollary]` from `medvedevScanlon_invariantHypersurface_param`.
- `PaperLib.MvPolynomial.exists_isSemiConjugate_of_isInvariantHypersurface_disintegrated`, `PaperLib.MvPolynomial.exists_isSemiConjugate_pair_of_isInvariantHypersurface`, `PaperLib.MvPolynomial.exists_comm_of_isInvariantHypersurface_diagonal_disintegrated`: `@[megatheorem_corollary]` ergonomic specializations.
- `PaperLib.MvPolynomial.isInvariantHypersurface_X_zero_sub_X_one_X_sq`, `PaperLib.MvPolynomial.isInvariantHypersurface_X_one_sq_sub_X_two_cube`, `PaperLib.MvPolynomial.not_exists_graph_eq_X_one_sq_sub_X_two_cube`: hypothesis-sharpness theorems under standard Lean axioms showing that omitting `PaperLib.Polynomial.IsIterateOfDisintegrated` falsifies the Medvedev–Scanlon classification theorems.

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Medvedev & Scanlon 2014](https://doi.org/10.4007/annals.2014.179.1.2), *Invariant varieties for polynomial dynamical systems*


### Coordinatewise Polynomial Maps, Affine Krull Dimension, and Dynamical Mordell–Lang

`PaperLib.Dynamics.Polynomial.MordellLang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/MordellLang.lean) · 40 public theorems · 6 definitions · 650 lines

This module develops coordinatewise univariate polynomial maps on affine spaces $\mathbb{A}^\iota(R) = (\iota \to R)$ and bridges their discrete iterates to endomorphism word semigroups (`Dynamics.evalWord`, `Dynamics.semigroupOrbit`), proves (under standard Lean axioms) Krull-dimension characterizations of `MvPolynomial.zeroLocus` and the unconditional zero-dimensional Dynamical Mordell–Lang theorem, and formalizes the canonical open Dynamical Mordell–Lang Conjecture (`Dynamics.DynamicalMordellLangConjecture`) with its diagonal specialization and `[Nontrivial]` non-vacuity and sharpness witnesses.

**Main declarations**

- `Polynomial.coordEval`, `Polynomial.coordComp`, `Polynomial.coordEval_comp`, `Polynomial.iterate_coordEval_eq_evalWord`, `Polynomial.range_iterate_coordEval_eq_semigroupOrbit`, `Polynomial.isPreperiodic_unit_coordEval_iff_finite_range`: coordinatewise polynomial maps, composition, and semigroup-orbit bridges.
- `MvPolynomial.finite_zeroLocus_of_ringKrullDim_le_zero`, `MvPolynomial.finite_zeroLocus_iff_ringKrullDim_le_zero`, `MvPolynomial.infinite_zeroLocus_iff_pos_ringKrullDim`: Krull-dimension finiteness and infinitude characterizations for `MvPolynomial.zeroLocus`.
- `Dynamics.finite_zeroLocus_inter_orbit_of_ringKrullDim_le_zero`, `Dynamics.finite_zeroLocus_inter_semigroupOrbit_of_ringKrullDim_le_zero`, `Dynamics.dynamicalMordellLangConjecture_of_finite`: unconditional zero-dimensional and finite-field Dynamical Mordell–Lang results.
- `Dynamics.HasNoPosDimPeriodicSubvariety`, `Dynamics.DynamicalMordellLangConjecture`, `MvPolynomial.diagonalIdeal`, `MvPolynomial.mem_zeroLocus_diagonalIdeal_iff`, `Dynamics.dynamicalMordellLangConjecture_diagonal_spec`: canonical open conjecture and diagonal specialization.
- `MvPolynomial.infinite_zeroLocus_diagonalIdeal`, `MvPolynomial.pos_ringKrullDim_diagonalIdeal`, `MvPolynomial.ringKrullDim_quotient_span_range_X`, `Dynamics.hasNoPosDimPeriodicSubvariety_diagonal_X_add_one`, `Dynamics.not_hasNoPosDimPeriodicSubvariety_diagonal_same`, `Dynamics.infinite_zeroLocus_diagonalIdeal_inter_orbit_X_sq`: `[Nontrivial]` non-vacuity and sharpness witnesses.

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Ghioca, Tucker & Zieve 2008](https://doi.org/10.1007/s00222-007-0087-5), *Intersections of polynomial orbits, and a dynamical Mordell–Lang conjecture*


### Douady–Hubbard Straightening for Mandelbrot-Like Families and Degree-2 Polynomial-Like Maps

`PaperLib.Dynamics.Polynomial.PolynomialLike.Straightening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/PolynomialLike/Straightening.lean) · 9 public theorems · 0 definitions · 1,467 lines

Flags: **1 megatheorem** (stated, not proved) · 5 results depend on megatheorems

This module states the single canonical missing-pillar megatheorem of Douady–Hubbard renormalization theory in degree $2$ — the **Douady–Hubbard Straightening Theorem for Mandelbrot-Like Families** (Douady–Hubbard 1985, Theorem 4 & Ch. IV) — and derives from it both the baby-Mandelbrot homeomorphism theorem and the individual degree-$2$ straightening theorem (Douady–Hubbard 1985, Theorem 1), together with ergonomic `@[megatheorem_corollary]` consequences and unmarked theorems under standard Lean axioms verifying canonical base cases and hypothesis sharpness:

1. **Canonical missing-pillar megatheorem**:
- `PaperLib.Dynamics.douadyHubbard_straightening_mandelbrotLike` (Douady–Hubbard 1985, Theorem 4 & Ch. IV): every Mandelbrot-like analytic family of degree $2$ admits a straightening map $\chi \colon \Lambda \to \mathbb{C}$ conjugating each fiber $F_\lambda$ on $K(F_\lambda, U'_\lambda)$ to $q_{\chi(\lambda)}(z) = z^2 + \chi(\lambda)$ and restricting to a homeomorphism $M(F) \simeq_t \mathcal{M}$.
2. **Proved `@[megatheorem_corollary]` theorems**:
- `PaperLib.Dynamics.douadyHubbard_mandelbrotLike_homeomorph`: extracts the baby-Mandelbrot homeomorphism $M(F) \simeq_t \mathcal{M}$.
- `PaperLib.Dynamics.douadyHubbard_straightening_degTwo`: proved from `PaperLib.Dynamics.douadyHubbard_straightening_mandelbrotLike` by Riemann-map normalization of the codomain, holomorphic $n$-th root factorization of the conjugated degree-$2$ map, shrinking to analytic Jordan domains, and embedding into an explicit exponential-quadratic Mandelbrot-like analytic family at $\lambda = 0$.
- `PaperLib.Dynamics.IsPolynomialLikeDegTwo.exists_filledJulia_homeomorph`, `PaperLib.Dynamics.IsMandelbrotLikeFamily.nonempty_homeomorph_mandelbrotSet_critVal`, `PaperLib.Dynamics.IsMandelbrotLikeFamily.exists_babyMandelbrot_subset`: ergonomic corollaries.
3. **Unmarked base cases and hypothesis-sharpness witnesses (under standard Lean axioms)**:
- `PaperLib.Dynamics.isPolynomialLikeDegTwo_sq_ball`: $z \mapsto z^2$ on $B(0, 2) \to B(0, 4)$.
- `PaperLib.Dynamics.isMandelbrotLikeFamily_quadraticMap`: canonical quadratic family $F_\lambda(z) = z^2 + \lambda$ with $M(F) = \mathcal{M}$, plus an unmarked example verifying the full coupled conclusion of `PaperLib.Dynamics.douadyHubbard_straightening_mandelbrotLike` with $\chi = \mathrm{id}$.
- `PaperLib.Dynamics.not_exists_filledJulia_homeomorph_of_degOne_dilation`, `PaperLib.Dynamics.not_nonempty_homeomorph_mandelbrotSet_of_const_family`: sharpness counterexamples.

**Megatheorems (literature results taken as axioms)**

- `douadyHubbard_straightening_mandelbrotLike` — Douady–Hubbard Straightening Theorem for Mandelbrot-Like Families [Douady & Hubbard 1985]

**Main results**

- `PaperLib.Dynamics.douadyHubbard_straightening_mandelbrotLike`
- `PaperLib.Dynamics.douadyHubbard_straightening_degTwo`, `PaperLib.Dynamics.douadyHubbard_mandelbrotLike_homeomorph`
- `PaperLib.Dynamics.IsPolynomialLikeDegTwo.exists_filledJulia_homeomorph`, `PaperLib.Dynamics.IsMandelbrotLikeFamily.nonempty_homeomorph_mandelbrotSet_critVal`, `PaperLib.Dynamics.IsMandelbrotLikeFamily.exists_babyMandelbrot_subset`
- `PaperLib.Dynamics.isPolynomialLikeDegTwo_sq_ball`, `PaperLib.Dynamics.isMandelbrotLikeFamily_quadraticMap`, `PaperLib.Dynamics.not_exists_filledJulia_homeomorph_of_degOne_dilation`, `PaperLib.Dynamics.not_nonempty_homeomorph_mandelbrotSet_of_const_family`

**Literature-linked results**

- *theorem, exact match* — Axiomatized statement of the Douady–Hubbard straightening theorem for Mandelbrot-like families (Theorem 4 & Ch. IV, pp. 324–326, and Theorem 1, p. 296, of Douady–Hubbard 1985): existence of a straightening map χ conjugating every fiber F_λ to q_{χ(λ)} on its filled Julia set and restricting to a homeomorphism M(F) ≃ₜ ℳ. (1 declaration; Douady & Hubbard 1985)
- *theorem, exact match* — Proved corollaries of the unified Mandelbrot-like straightening theorem (Theorem 1 and Theorem 4 of Douady–Hubbard 1985): degree-2 polynomial-like straightening via Riemann-map normalization, square-root factorization, shrinking, and Mandelbrot-like embedding, and baby Mandelbrot homeomorphism. (2 declarations; Douady & Hubbard 1985)
- *theorem, exact match* — Corollaries of Douady–Hubbard straightening (filled Julia homeomorphism, baby Mandelbrot embedding) and quadratic/dilation/constant-family witnesses. (7 declarations; Douady & Hubbard 1985; McMullen 1994; Milnor 2006)

**Sources**: Milnor 2006, *Dynamics in One Complex Variable*; [McMullen 1994](https://openalex.org/W1601948230), *Complex Dynamics and Renormalization*; [Douady & Hubbard 1985](https://doi.org/10.24033/asens.1491), *On the dynamics of polynomial-like mappings*


### Periodic-Point Multipliers of Post-Critically Finite Complex Polynomials

`PaperLib.Dynamics.Polynomial.PostcriticalMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/PostcriticalMultiplier.lean) · 17 public theorems · 0 definitions · 902 lines

This module proves the periodic-point multiplier dichotomy for post-critically finite complex polynomials of degree at least $2$ (J. Milnor, *Dynamics in One Complex Variable*, 3rd ed., Princeton University Press, 2006, Corollary 14.5 / Theorem 19.6) under standard Lean axioms: every $m$-periodic point $z_0 \in \mathbb{C}$ ($m \ge 1$) of a post-critically finite polynomial $P \in \mathbb{C}[X]$ with $\mathrm{natDegree}(P) \ge 2$ is either superattracting or repelling.

**Main declarations**

- `Polynomial.mem_criticalPoints_polyIterate_iff`, `Polynomial.postCriticalSet_polyIterate_subset`, `Polynomial.IsPostcriticallyFinite.polyIterate`
- `Polynomial.exists_analyticOnNhd_comp_eval_eq`, `Polynomial.exists_analyticOnNhd_rightInvOn`, `Polynomial.IsPostcriticallyFinite.exists_analyticOnNhd_iterate_inv`
- `Polynomial.IsPostcriticallyFinite.one_lt_norm_fixedPtMultiplier_of_ne_zero`, `Polynomial.IsPostcriticallyFinite.isSuperattractingFixedPt_or_isRepellingFixedPt`, `Polynomial.IsPostcriticallyFinite.one_lt_norm_periodicMultiplier_of_ne_zero`, `Polynomial.IsPostcriticallyFinite.isSuperattractingPeriodicPt_or_isRepellingPeriodicPt`, `Polynomial.IsPostcriticallyFinite.not_isIndifferentPeriodicPt`, `Polynomial.IsPostcriticallyFinite.not_isParabolicPeriodicPt`, `Polynomial.IsPostcriticallyFinite.isSuperattractingPeriodicPt_of_isAttractingPeriodicPt`
- `Polynomial.isPostcriticallyFinite_X_sq_sub_two`, `Polynomial.isRepellingFixedPt_X_sq_sub_two`, `Polynomial.not_isPostcriticallyFinite_half_smul_X_add_X_sq`, `Polynomial.exists_isPostcriticallyFinite_periodicPt_witnesses`

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*


### Polynomial Critical Points, Algebraic Riemann–Hurwitz, Post-Critical Sets, and Linear Conjugacy

`PaperLib.Dynamics.Polynomial.PostcriticallyFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/PostcriticallyFinite.lean) · 86 public theorems · 10 definitions · 976 lines

This module develops critical loci, local degrees, the fiber degree identity and genus-zero algebraic Riemann–Hurwitz formula, post-critical sets and post-critically finite polynomials, and affine-linear polynomial conjugacy over commutative rings, integral domains, and fields, together with bridges to `TauCeti`'s `Polynomial.criticalValues` and `Polynomial.IsLinear`.

**Main declarations**

- `Polynomial.criticalPoints`, `Polynomial.localDegree`, `Polynomial.criticalPointsFinset`, `Polynomial.preimageFinset`, `Polynomial.preimageFinsetOfFinset`, `Polynomial.criticalPreimageFinset`: critical points, local degrees, and fiber/critical finsets.
- `Polynomial.image_criticalPoints_eq_criticalValues`, `Polynomial.criticalValues_subset_postCriticalSet`: bridges to `Polynomial.criticalValues`.
- `Polynomial.sum_localDegree_preimage_eq_natDegree`, `Polynomial.sum_localDegree_sub_one_criticalPoints_eq_natDegree_sub_one`: fiber degree identity and algebraic Riemann–Hurwitz formula.
- `Polynomial.postCriticalSet`, `Polynomial.IsPostcriticallyFinite`: post-critical locus $P_f$ and post-critically finite polynomials.
- `Polynomial.IsLinearConjugacy`, `Polynomial.IsLinearlyConjugate`: affine-linear polynomial conjugacy, dynamical invariants, bridges to `Polynomial.IsLinear`, and quadratic normal-form uniqueness `Polynomial.existsUnique_isLinearlyConjugate_X_sq_add_C`.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Poirier 2009](https://doi.org/10.4064/fm203-2-2), *Critical portraits for postcritically finite polynomials*; [Baker & DeMarco 2013](https://doi.org/10.1017/fmp.2013.2), *Special curves and postcritically finite polynomials*


### Coordinatewise Product Maps, Diagonal Relations, and Rational Product Dynamics

`PaperLib.Dynamics.Polynomial.ProductMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/ProductMap.lean) · 66 public theorems · 6 definitions · 723 lines

This module develops coordinatewise product self-maps `Dynamics.prodEval` and fiber powers `Dynamics.fiberPowerEval` on arbitrary function spaces $\iota \to V$, characterizes their preperiodic loci `Dynamics.singlePreperiodicSet` over finite index types, establishes diagonal periodicity and preperiodicity criteria for pair evaluations `Dynamics.pairEval` on $V \times V$, proves the pigeonhole compositional-relation engine (`Dynamics.pigeonholeSeq`, `Dynamics.comp_rel_right_mul`, `Dynamics.exists_common_comp_rel`, `Dynamics.exists_comp_rel_of_tag_relation`), specializes these results to coordinatewise tuples of rational maps `Dynamics.RatMap.prodEval` on $(\mathbb{P}^1(K))^\iota$ (including surjectivity of `Dynamics.RatMap.evalP1` over algebraically closed fields), and provides `[Nontrivial]` positive and negative witnesses over $\mathbb{Q}$.

**Main declarations**

- `Dynamics.prodEval`, `Dynamics.prodEval_iterate`, `Dynamics.mem_singlePreperiodicSet_prodEval_iff`, `Dynamics.singlePreperiodicSet_prodEval`, `Dynamics.mapsTo_proj_singlePreperiodicSet_prodEval`, `Dynamics.singlePreperiodicSet_prodEval_iterate`: coordinatewise product self-maps, preperiodic product loci, coordinate projections, and positive-iterate invariance.
- `Dynamics.fiberPowerEval`, `Dynamics.fiberPowerEval_iterate`, `Dynamics.singlePreperiodicSet_fiberPowerEval`: $m$-th fiber powers and their preperiodic loci.
- `Dynamics.diagSet`, `Dynamics.pairEval`, `Dynamics.pairEval_iterate`, `Dynamics.diagSet_periodic_iff_iterate_eq`, `Dynamics.diagSet_preperiodic_of_comp_rel`: diagonal periodicity and preperiodicity characterizations for pair maps.
- `Dynamics.comp_rel_right_mul`, `Dynamics.comp_rel_mul`, `Dynamics.exists_common_comp_rel`, `Dynamics.pigeonholeSeq`, `Dynamics.pigeonhole_comp_rel_step`, `Dynamics.exists_comp_rel_of_tag_relation`: multiplicative closure of one-sided compositional relations and the pigeonhole extraction engine.
- `Dynamics.RatMap.prodEval`, `Dynamics.RatMap.singlePreperiodicSet_prodEval`, `Dynamics.RatMap.surjective_evalP1`, `Dynamics.RatMap.diagSet_periodic_iff`, `Dynamics.RatMap.diagSet_preperiodic_of_comp_rel`: specialization to rational maps on $\mathbb{P}^1(K)$.
- `Dynamics.mem_singlePreperiodicSet_prodEval_ratMapSq_ratMapSqAddOne`, `Dynamics.notMem_singlePreperiodicSet_prodEval_ratMapSq_ratMapSqAddOne_zero`, `Dynamics.diagSet_periodic_neg_id_two`, `Dynamics.diagSet_not_periodic_neg_id_one`: concrete `[Nontrivial]` witnesses over $\mathbb{Q}$.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Medvedev & Scanlon 2014](https://doi.org/10.4007/annals.2014.179.1.2), *Invariant varieties for polynomial dynamical systems*


### Kawaguchi Projective Eigensystem Canonical Heights on $\mathbb{P}^1$

`PaperLib.Dynamics.Polynomial.ProjectiveEigensystemHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/ProjectiveEigensystemHeight.lean) · 53 public theorems · 8 definitions · 1,176 lines

Flags: 1 formalization caveat

This module develops the naive logarithmic Weil height `P1.absLogHeight` on the projective line $\mathbb{P}^1(L)$, extension-valued projective evaluation `Dynamics.RatMap.evalP1Ext` of rational morphisms $g_i \in \mathrm{Rat}_{d_i}(K)$, bivariate homogeneous Nullstellensatz cofactors for coprime rational map pairs (`Polynomial.IsRationalMapPair.exists_homogenize_cofactor`), and Kawaguchi's dynamical eigensystem canonical height (`NumberField.projEigensystemCanonicalHeight`) for finite families of rational maps $g : \forall i : \iota,\, \mathrm{Rat}_{d_i}(K)$ of degrees $d_i \ge 1$ with $\#\iota < \sum_{i \in \iota} d_i$ over any characteristic-zero $\mathbb{Q}$-algebraic field $K$ (including number fields and $\overline{\mathbb{Q}}$).

**Main declarations**

- `P1.IsAlgebraic`, `P1.absLogHeight`, `P1.absLogHeight_finite`, `P1.absLogHeight_infty`, `P1.absLogHeight_mkHom`: $\mathbb{Q}$-algebraicity and naive logarithmic Weil height on $\mathbb{P}^1(L)$.
- `Dynamics.RatMap.evalP1Ext`, `Dynamics.RatMap.map`, `Dynamics.projWordEval`: extension-valued projective evaluation, field-homomorphism base change on `Dynamics.RatMap`, and projective semigroup word evaluation.
- `Polynomial.IsRationalMapPair.exists_homogenize_cofactor`, `NumberField.exists_abs_absLogHeight_evalP1Ext_sub_le`: bivariate homogeneous Nullstellensatz cofactors and uniform projective Weil height quasi-scaling for rational morphisms of degree $d \ge 1$.
- `NumberField.projEigensystemHeightOp`, `NumberField.projEigensystemHeightApprox`, `NumberField.projEigensystemCanonicalHeight`: projective eigensystem averaging operator, approximants, and canonical height on $\mathbb{P}^1(L)$.
- `NumberField.tendsto_projEigensystemHeightApprox`, `NumberField.exists_abs_projEigensystemCanonicalHeight_sub_le`, `NumberField.projEigensystemCanonicalHeight_nonneg`, `NumberField.sum_projEigensystemCanonicalHeight_evalP1Ext`, `NumberField.sum_projEigensystemCanonicalHeight_projWordEval`, `NumberField.eq_projEigensystemCanonicalHeight_of_sum_eq_and_bdd`, `NumberField.existsUnique_projEigensystemCanonicalHeight`, `NumberField.projEigensystemCanonicalHeight_eq_zero_iff`, `NumberField.projEigensystemCanonicalHeight_pos_iff`: Kawaguchi's projective eigensystem canonical height theorem over any characteristic-zero $\mathbb{Q}$-algebraic base field $K$ (including $\overline{\mathbb{Q}}$).
- `NumberField.projEigensystemCanonicalHeight_ofPoly_finite`, `NumberField.projEigensystemCanonicalHeight_ofPoly_infty`, `NumberField.projEigensystemCanonicalHeight_sq_invSq_eq`, `NumberField.projEigensystemCanonicalHeight_quadRat_pos_infty`: compatibility with polynomial eigensystem canonical heights via `Dynamics.RatMap.ofPoly` and concrete non-polynomial rational witnesses on $\mathbb{P}^1(\mathbb{Q})$ (including $(X^2 + 1) / X^2$ at $\infty$).

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Baker & Rumely 2010](https://doi.org/10.1090/surv/159), *Potential Theory and Dynamics on the Berkovich Projective Line*; [Kawaguchi 2006](https://doi.org/10.1515/crelle.2006.065), *Canonical heights, invariant currents, and dynamical eigensystems of morphisms for line bundles*


### Projective Line and Homogeneous Bivariate Polynomial Iterates

`PaperLib.Dynamics.Polynomial.ProjectiveLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/ProjectiveLine.lean) · 98 public theorems · 15 definitions · 1,010 lines

Flags: 1 formalization caveat

This module formalizes the projective line $\mathbb{P}^1(K) = K \sqcup \{\infty\}$ and its canonical equivalence with the projectivization $\mathbb{P}(K^2)$, the geometric scaling exponent $\sum_{i=0}^{n-1} d^i$, homogeneous bivariate polynomial composition and iteration $(P_n, Q_n)$ of degree-$d$ homogeneous pairs $(P, Q)$, preservation of homogeneity, absence of common projective roots, and total degree $d^n$ under iteration, compatibility of the induced self-maps on $\mathbb{P}^1(L)$ and $\mathbb{P}(L^2)$ with composition, iteration, and `P1.equivProjectivization`, and surjectivity over algebraically closed fields.

**Main declarations**

- `P1`, `P1.IsFinite`, `P1.map`, `P1.toVec`, `P1.mkHom`, `P1.equivProjectivization`: the projective line $\mathbb{P}^1(K) = K \sqcup \{\infty\}$, homogeneous coordinate vectors and constructors, and the canonical equivalence $\mathbb{P}^1(K) \simeq \mathbb{P}(K^2)$.
- `Nat.geomSumExp`: the geometric scaling exponent $\sum_{i=0}^{n-1} d^i$.
- `MvPolynomial.mvComp`, `MvPolynomial.homIteratePair`, `MvPolynomial.homIterateP`, `MvPolynomial.homIterateQ`: bivariate polynomial substitution $P(A, B)$ and homogeneous iterate pairs $(P_n, Q_n)$.
- `MvPolynomial.HasNoCommonProjRoot`, `MvPolynomial.homEvalP1`, `MvPolynomial.homEvalProjectivization`, `MvPolynomial.equivProjectivization_homEvalP1`: absence of common projective roots, induced self-maps on $\mathbb{P}^1(L)$ and $\mathbb{P}(L^2)$, and conjugacy across `P1.equivProjectivization`.
- `MvPolynomial.HasNoCommonProjRoot.homIterate`, `MvPolynomial.homEvalP1_homIterate`, `MvPolynomial.surjective_homEvalP1`: preservation of root-disjointness under iteration, functoriality of projective evaluation, and surjectivity over algebraically closed fields.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*


### Dehomogenized Univariate Rational Iterates on the Projective Line

`PaperLib.Dynamics.Polynomial.RationalIterate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/RationalIterate.lean) · 101 public theorems · 9 definitions · 980 lines

This module formalizes degree-$d$ homogenized univariate polynomial composition $\Phi_d(p; A, B)$ (`Polynomial.homComp`) and its bridge to `Polynomial.homogenize` and `MvPolynomial.mvComp`, dehomogenized univariate iterate polynomial pairs $(p_n, q_n)$ of formal degree $d$ (`Polynomial.iteratePair`, `Polynomial.iterateP`, `Polynomial.iterateQ`), coprime rational map pairs (`Polynomial.IsRationalMapPair`), preservation of coprimality and formal degree $d^n$ under iteration, compatibility of projective evaluation (`Polynomial.evalP1`) with iteration, `Polynomial.polyIterate` at $q = 1$, and `P1.equivProjectivization`, degree criteria at $\infty$, and iterated projective and affine preimage fibers (`Polynomial.iteratedPreimageP1`, `Polynomial.iteratedPreimageParentP1`, `Polynomial.iteratedPreimage`).

**Main declarations**

- `Polynomial.homComp`, `Polynomial.aeval_homogenize_eq_homComp`, `Polynomial.homogenize_homComp`, `Polynomial.homComp_one_right`: degree-$d$ homogenized univariate polynomial composition $\Phi_d(p; A, B)$, its homogenization bridge, and specialization at $B = 1$ to `Polynomial.comp`.
- `Polynomial.iteratePair`, `Polynomial.iterateP`, `Polynomial.iterateQ`: dehomogenized iterate polynomial pairs $(p_n, q_n)$ of formal degree $d$.
- `Polynomial.IsRationalMapPair`, `Polynomial.isRationalMapPair_iff_hasNoCommonProjRoot`, `Polynomial.IsRationalMapPair.hasNoCommonProjRoot`, `Polynomial.IsRationalMapPair.iterate`: coprime rational map pairs of formal degree $d$, projective root characterization, and preservation of coprimality and formal degree $d^n$ under iteration.
- `Polynomial.evalP1`, `Polynomial.evalP1_iterate`, `Polynomial.iterateP_one_right`, `Polynomial.evalP1_iterate_one_right_finite`, `Polynomial.equivProjectivization_evalP1`: induced rational maps on $\mathbb{P}^1(L)$, compatibility with iteration, specialization at $q = 1$ to `Polynomial.polyIterate`, and conjugacy across `P1.equivProjectivization`.
- `Polynomial.iteratedPreimageP1`, `Polynomial.iteratedPreimageParentP1`, `Polynomial.iteratedPreimage`: projective and affine $n$-th iterated preimage fibers and the preimage-tree parent map.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*


### $S$-Integers of Number Fields and Polynomial Orbit Closure

`PaperLib.Dynamics.Polynomial.SIntegerOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/SIntegerOrbit.lean) · 36 public theorems · 4 definitions · 481 lines

This module develops the $\mathcal{O}_K$-subalgebra and subring of $S$-integers (`NumberField.sIntegerSubalgebra`, `NumberField.sIntegerSubring`) of a number field $K$ with respect to a finite set $S$ of nonarchimedean places via Mathlib's Dedekind-domain `Set.integer` and `TauCeti`'s `IsDedekindDomain` theorem (`NumberField.instIsDedekindDomainSIntegerSubalgebra`, `NumberField.instIsDedekindDomainSIntegerSubring`), finiteness of polar loci (`NumberField.polarPlaces`, `NumberField.enclosingPlaces`), closure of subrings and $S$-integers under polynomial evaluation, composition, and iterated word evaluation, and $S$-integral affine-inverse parameterizations for Ghioca–Tucker–Zieve curve decompositions.

**Main declarations**

- `Polynomial.eval_mem_subring`, `Polynomial.coeff_comp_mem_subring`, `Polynomial.eval_foldr_comp_mem_subring`: subring closure under polynomial evaluation, composition, and semigroup word evaluation.
- `NumberField.sIntegerSubalgebra`, `NumberField.sIntegerSubring`, `NumberField.instIsDedekindDomainSIntegerSubalgebra`, `NumberField.instIsDedekindDomainSIntegerSubring`: Dedekind-domain $\mathcal{O}_K$-subalgebra and subring of $S$-integers of a number field.
- `NumberField.polarPlaces`, `NumberField.enclosingPlaces`: polar place loci and choice-free enclosing finite sets of nonarchimedean places.
- `NumberField.eval_mem_sIntegerSubring`, `NumberField.foldr_eval_mem_sIntegerSubring`, `NumberField.eval_linearInv_mem_sIntegerSubring_left`, `NumberField.eval_linearInv_mem_sIntegerSubring_right`, `NumberField.eval_linearInv_eq_and_mem_sIntegerSubring`: $S$-integral closure under polynomial iterates and Ghioca–Tucker–Zieve affine-linear inverse parameterizations.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Ghioca, Tucker & Zieve 2008](https://doi.org/10.1007/s00222-007-0087-5), *Intersections of polynomial orbits, and a dynamical Mordell–Lang conjecture*


### Ghioca–Tucker–Zieve $S$-Integral Curve Decomposition and Three-Step Rigidity

`PaperLib.Dynamics.Polynomial.SIntegralDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/SIntegralDecomp.lean) · 27 public theorems · 1 definitions · 628 lines

Flags: 5 results depend on megatheorems

Formalization of the Ghioca–Tucker–Zieve $S$-integral polynomial curve decomposition theorem (`PaperLib.NumberField.ghiocaTuckerZieve_sIntegralDecomp`) over algebraic closures and arbitrary algebraically closed extensions of number fields, together with $K$-algebra pushforward functoriality, three-step polynomial composition rigidity reductions, finite-set pigeonhole sequence extractions, and positive and hypothesis-sharpness witnesses over $\mathbb{Q}$ under standard Lean axioms.

**Main declarations**

- In `PaperLib.NumberField`: `GhiocaTuckerZieveSIntegralDecomp`, `ghiocaTuckerZieveSIntegralDecomp_def`, `ghiocaTuckerZieveSIntegralDecomp_iff`, `GhiocaTuckerZieveSIntegralDecomp.of_algHom`, `GhiocaTuckerZieveSIntegralDecomp.exists_finset_one_le_natDegree`, `GhiocaTuckerZieveSIntegralDecomp.exists_infinite_isGTZDecomposableWith_of_seq`, `GhiocaTuckerZieveSIntegralDecomp.exists_infinite_linear_comp_eq_of_seq`: GTZ $S$-integral curve decomposition specification, functoriality, and conditional sequence extractions under standard Lean axioms.
- `PaperLib.NumberField.ghiocaTuckerZieve_sIntegralDecomp`, `PaperLib.NumberField.ghiocaTuckerZieveSIntegralDecomp_rat`, `PaperLib.NumberField.ghiocaTuckerZieveSIntegralDecomp_of_isAlgClosed`, `PaperLib.NumberField.exists_finset_one_le_natDegree_isGTZDecomposableWith`, `PaperLib.NumberField.exists_infinite_isGTZDecomposableWith_of_seq`, `PaperLib.NumberField.exists_infinite_linear_comp_eq_of_seq`: canonical Ghioca–Tucker–Zieve $S$-integral curve decomposition megatheorem and `@[megatheorem_corollary]` consequences over arbitrary algebraically closed extensions.
- `PaperLib.Polynomial.IsGTZDecomposableWith.map_algHom`, `PaperLib.Polynomial.exists_linear_comp_eq_of_isGTZDecomposableWith_pair`, `PaperLib.Polynomial.exists_comp_linear_eq_of_isGTZDecomposableWith_pair`, `PaperLib.Polynomial.exists_linear_comp_eq_of_isGTZDecomposableWith_seq`, `PaperLib.Polynomial.exists_infinite_isGTZDecomposableWith_of_finset`, `PaperLib.Polynomial.exists_infinite_linear_comp_eq_of_finset`: pushforward, three-step rigidity, and pigeonhole reductions under standard Lean axioms.
- `PaperLib.NumberField.infinite_sIntegral_solutions_X_sq_add_X_sq_rat`, `PaperLib.Polynomial.isGTZDecomposableWith_X_sq_add_X_sq_rat`, `PaperLib.NumberField.exists_infinite_sIntegral_solutions_and_gtzDecomp_rat`, `PaperLib.NumberField.infinite_sIntegral_solutions_X_sq_X_cube_rat`, `PaperLib.Polynomial.not_isGTZDecomposableWith_X_sq_X_cube_forall`, `PaperLib.NumberField.exists_infinite_sIntegral_solutions_not_gtzDecomp_rat`, `PaperLib.NumberField.exists_infinite_sIntegral_solutions_natDegree_one_two_rat`, `PaperLib.Polynomial.isGTZDecomposableWith_X_of_natDegree_eq_one`, `PaperLib.Polynomial.isGTZDecomposableWith_one`, `PaperLib.Polynomial.not_exists_linear_comp_eq_X_sq_X_cube_one`: base-case and sharpness witnesses under standard Lean axioms.

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Ghioca, Tucker & Zieve 2008](https://doi.org/10.1007/s00222-007-0087-5), *Intersections of polynomial orbits, and a dynamical Mordell–Lang conjecture*; [Bilu & Tichy 2000](https://doi.org/10.4064/aa-95-3-261-288), *The Diophantine equation f(x) = g(y)*


### Polynomial Sequence Dynamics and Kawaguchi Sequence Canonical Heights

`PaperLib.Dynamics.Polynomial.SequenceHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/SequenceHeight.lean) · 120 public theorems · 14 definitions · 1,476 lines

Flags: 1 formalization caveat

This file develops non-autonomous polynomial sequence dynamics (forward sequence iterates, coherent iterates, shift and prefix-reversal operators, sequence orbits, and sequence preperiodicity) and constructs Kawaguchi's canonical height function associated to sequences of univariate polynomials of degree at least `2` over a number field `K`, across arbitrary characteristic-zero field extensions `L / K` and `ℚ`-algebraic points.

**Main declarations**

- `Polynomial.seqShift`, `Polynomial.revPrefix`, `Polynomial.seqIter`, `Polynomial.coherentIter`: sequence shift/reversal operators, forward iterates, and coherent (reversed-order) iterates.
- `Polynomial.seqOrbit`, `Polynomial.coherentOrbit`, `Polynomial.IsSeqPreperiodic`, `Polynomial.pairSeqOrbit`, `Polynomial.IsPairSeqPreperiodic`: sequence orbits and preperiodicity.
- `NumberField.seqDegProd`, `NumberField.seqHeightApprox`, `NumberField.seqCanonicalHeight`, `NumberField.pairSeqCanonicalHeight`: degree products and Kawaguchi sequence canonical heights.
- `NumberField.tendsto_seqHeightApprox`, `NumberField.abs_seqCanonicalHeight_sub_absLogHeight₁_le`, `NumberField.seqCanonicalHeight_seqShift_aeval`, `NumberField.seqCanonicalHeight_eq_zero_iff`, `NumberField.eq_seqCanonicalHeight_of_bdd`: convergence, naive-height comparison, shift laws, Northcott preperiodic vanishing, and uniqueness.
- `NumberField.pairSeqCanonicalHeight_seqShift_aeval_eq_add`, `NumberField.pairSeqCanonicalHeight_seqShift_aeval`, `NumberField.eq_pairSeqCanonicalHeight_of_bdd`, `NumberField.tendsto_seqHeightApprox_of_isAlgebraic`, `NumberField.pairSeqCanonicalHeight_seqShift_aeval_eq_add_of_isAlgebraic`, `NumberField.pairSeqCanonicalHeight_eq_zero_iff_of_isAlgebraic`: unequal/equal-degree planar shift equations, planar uniqueness, and `ℚ`-algebraic base-field theorems (including `ℚ̄`).
- `NumberField.seqCanonicalHeight_const_eq_dynamicalHeight`, `NumberField.rat_seqCanonicalHeight_sq_witness`, `NumberField.rat_seqHeightApprox_add_one_tendsto_atTop`: Call–Silverman bridge and `ℚ` witnesses.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Baker & Rumely 2010](https://doi.org/10.1090/surv/159), *Potential Theory and Dynamics on the Berkovich Projective Line*


### Nonarchimedean Spherical Metric on the Projective Line

`PaperLib.Dynamics.Polynomial.SphericalMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/SphericalMetric.lean) · 36 public theorems · 5 definitions · 710 lines

This module equips the projective line $\mathbb{P}^1(K)$ (`P1 K`) over an ultrametric normed field $K$ with the nonarchimedean spherical ultrametric $$\rho([x_1 : y_1], [x_2 : y_2]) = \frac{\lVert x_1 y_2 - x_2 y_1 \rVert}{\max(\lVert x_1 \rVert, \lVert y_1 \rVert) \max(\lVert x_2 \rVert, \lVert y_2 \rVert)},$$ constructed via canonical coordinate vectors `P1.toVec` and scoped as a `MetricSpace (P1 K)` and `IsUltrametricDist (P1 K)` in `P1.Spherical`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `P1.sphericalDist`: the nonarchimedean spherical distance function on `P1 K`.
- `P1.invMap`: coordinate inversion $z \mapsto 1/z$ on `P1 K`.
- `P1.sphericalMetricSpace`, `P1.instIsUltrametricDistSpherical`: scoped metric and ultrametric typeclass structures on `P1 K` in `P1.Spherical`.

**Main results**

- `P1.sphericalDist_mkHom`, `P1.sphericalDist_finite_finite`, `P1.sphericalDist_finite_finite_of_norm_le_one`, `P1.sphericalDist_finite_infty`, `P1.sphericalDist_triangle_max`: homogeneous and coordinate formulas, unit-ball isometry, and ultrametric triangle inequality.
- `P1.sphericalDist_invMap`, `P1.isometry_invMap`, `P1.continuous_invMap`: spherical isometry and continuity of coordinate inversion `P1.invMap`.
- `P1.lipschitzWith_finite`, `P1.isOpenEmbedding_finite`, `P1.continuousAt_mkHom`: open `1`-Lipschitz embedding of $K$ into $\mathbb{P}^1(K)$ and joint continuity of `P1.mkHom` away from $(0, 0)$.
- `MvPolynomial.continuous_homEvalP1`, `Polynomial.continuous_evalP1`, `RatFunc.continuous_evalP1`: continuity of homogeneous polynomial and rational self-maps on $\mathbb{P}^1(L)$.
- `P1.compactSpace_of_isCompact_closedBall`: compactness of $\mathbb{P}^1(K)$ whenever the closed unit ball of $K$ is compact.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*


### Unicritical Preperiodic Polynomials and Milnor's Quadratic Conjecture

`PaperLib.Dynamics.Polynomial.UnicriticalPreperiodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Polynomial/UnicriticalPreperiodic.lean) · 14 public theorems · 5 definitions · 512 lines

For integers $d \ge 2$, $k \ge 0$, and $n > 0$, this module constructs the monic primitive $(k, n)$-preperiodic polynomial `PaperLib.Polynomial.unicriticalPrimPreperPoly d k n` ($h_{d,k,n}^{\mathrm{uni}}$) in $\mathbb{Z}[X]$ governing the parameters $b$ for which the critical point $0$ is strictly $(k, n)$-preperiodic under the monic reduced unicritical polynomial $f_b(z) = z^d + b$, proves its exact root locus over any characteristic-zero field, the $(k, n) = (0, 1)$ base identity `unicriticalPrimPreperPoly d 0 1 = X`, and the $k = 1$ coalescence identity `unicriticalPrimPreperPoly d 1 n = 1`, and states Milnor's quadratic preperiodic irreducibility conjecture (`PaperLib.Polynomial.MilnorUnicriticalPreperiodicConjecture`) for $d = 2$ ($z \mapsto z^2 + c$). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Polynomial.unicriticalIterPoly`: the $m$-th critical-orbit iterate of $0$ under $z \mapsto z^d + X$ in $\mathbb{Z}[X]$.
- `PaperLib.Polynomial.unicriticalPreperPoly`: the raw $(k, n)$-preperiodic polynomial $F_{d, k, n}(X) = u_{d, k + n}(X) - u_{d, k}(X) \in \mathbb{Z}[X]$.
- `PaperLib.Polynomial.unicriticalPrimPreperPoly`: the canonical monic primitive $(k, n)$-preperiodic polynomial $h_{d, k, n}^{\mathrm{uni}} \in \mathbb{Z}[X]$.
- `PaperLib.Polynomial.MilnorUnicriticalPreperiodicConjecture`: Milnor's preperiodic irreducibility conjecture for the quadratic family $z \mapsto z^2 + c$ ($d = 2$).

**Main results**

- `PaperLib.Polynomial.aeval_unicriticalIterPoly`, `PaperLib.Polynomial.aeval_unicriticalPreperPoly`, `PaperLib.Polynomial.monic_and_natDegree_unicriticalPreperPoly`: specialization at $b \in R$ and monicity with exact degree $d^{k + n - 1}$ for $d \ge 2$ and $n > 0$.
- `PaperLib.Polynomial.unicriticalPrimPreperPoly_spec`: UFD cofactor factorization and coprimality with all strictly lower preperiodic polynomials.
- `PaperLib.Polynomial.aeval_unicriticalPrimPreperPoly_eq_zero_iff`: exact strict $(k, n)$-preperiodic root locus over any field of characteristic zero.
- `PaperLib.Polynomial.unicriticalPrimPreperPoly_zero_one`: base identity `unicriticalPrimPreperPoly d 0 1 = X` for $d \ge 2$.
- `PaperLib.Polynomial.unicriticalPrimPreperPoly_one_left`: $k = 1$ coalescence identity `unicriticalPrimPreperPoly d 1 n = 1` for $d \ge 2$ and $n > 0$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


