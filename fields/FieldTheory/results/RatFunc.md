# Rat Func

Area `PaperLib.FieldTheory.RatFunc` of DeepMind's PaperLib: 19 modules, 705 public theorems, 129 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AutomorphismCell` | 13 | Transpose-Möbius Action and Bruhat Cell Decomposition of `Aut(K(X)/K)` |
| `Birational` | 25 | Birational Automorphisms and Regular Point Evaluation on Multivariate Rational Function Fields |
| `BirkhoffGrothendieck` | 29 | Birkhoff–Grothendieck Diagonalization, Riemann–Roch, and Minkowski's Theorem |
| `Derivative` | 25 | Formal Derivative and Logarithmic Derivative Obstruction in `RatFunc` |
| `DiffOp` | 96 | Differential Operator Rings over Differential Algebras, `RatFunc`, and Laurent Series at Infinity |
| `FractionDegree` | 28 | Normalized Fraction Degrees and Constant-Field Descent in `RatFunc` |
| `GeometryOfNumbers` | 38 | Geometry of Numbers for Full-Rank $F[T]$-Lattices in $F((T^{-1}))^d$ |
| `InftyComplex` | 35 | The Complete Algebraically Closed Field $C_\infty$ over a Finite Field |
| `LocalResidue` | 65 | Local Laurent Expansions, Residues on `ℙ¹(ℂ)`, and Analytic Evaluation Calculus |
| `MasonStothers` | 33 | Frobenius Subfields, Wronskians, and Vaserstein–Wheland Mason–Stothers in `RatFunc` |
| `PolarConstantTerm` | 69 | Polar Constant Terms, Iterated-Derivative Numerators, and Ratio Partial Fractions on `RatFunc` |
| `ProjectiveLattice` | 77 | Projective Lattice Pairs and Twisted Global Sections over Rational Function Fields |
| `QuadraticIsotropy` | 26 | Global Quadratic Isotropy in Dimension at Least Five over Function Fields |
| `RealPartialFractions` | 16 | Real Partial Fraction Decomposition and Factorization in `RatFunc` |
| `ReducedBasis` | 37 | Integral Lattice Pairs, Place Bridge, and Hess Reduced Bases |
| `ScrollarInvariants` | 12 | Reduced-Basis Recognition, Scrollar Invariants, Sum Formula, and Maroni Bound |
| `ThreeTermAbelEquation/Basic` | 27 | Three-Term Generalized Abel Differential Equations |
| `UltrametricBall` | 24 | Ultrametric Ball Geometry, Polynomial Counting, and Hausdorff Dimension over $F((T^{-1}))$ |
| `Wronskian` | 30 | Translation Covariance, Order at Infinity, and Multi-Pole Wronskians in `RatFunc` |

### Transpose-Möbius Action and Bruhat Cell Decomposition of `Aut(K(X)/K)`

`PaperLib.FieldTheory.RatFunc.AutomorphismCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/AutomorphismCell.lean) · 13 public theorems · 3 definitions · 417 lines

This module develops two complementary descriptions of the $K$-automorphism group $\mathrm{Aut}_K(K(X))$ of the univariate rational function field $K(X)$ over an arbitrary field $K$, building on the Möbius action on `RatFunc K`:

1. **Transpose-Möbius homomorphism without inversion**: composing `Matrix.GeneralLinearGroup.mobiusAut` with `Matrix.GeneralLinearGroup.transposeMulEquiv` cancels the two contravariant reversals into a covariant surjective group homomorphism `RatFunc.mobiusTransposeAutHom : GL (Fin 2) K →* (RatFunc K ≃ₐ[K] RatFunc K)` with kernel `Subgroup.center (GL (Fin 2) K)`, descending to the group isomorphism `RatFunc.pglTransposeEquivAlgEquiv : PGL(2, K) ≃* (RatFunc K ≃ₐ[K] RatFunc K)`.
2. **Choice-free Bruhat cell decomposition**: reading off the canonical normalized numerator `(σ X).num` and monic denominator `(σ X).denom` produces an explicit bijection `RatFunc.autEquivAffineSumFrac` decomposing $\mathrm{Aut}_K(K(X))$ into the affine cell $\{(a, b) \in K^2 \mid a \ne 0\}$ (automorphisms $X \mapsto a X + b$) and the big fractional cell $\{(a, b, d) \in K^3 \mid a d \ne b\}$ (automorphisms $X \mapsto (a X + b)/(X + d)$), yielding the factored finite-field cardinality $(q + 1) q (q - 1)$, Bruhat cell summation splitting, and explicit evaluations on translations and inversion.

**Main declarations**

- `RatFunc.mobiusTransposeAutHom`, `RatFunc.mobiusTransposeAutHom_def`, `RatFunc.mobiusTransposeAutHom_apply_X`, `RatFunc.ker_mobiusTransposeAutHom`, `RatFunc.mobiusTransposeAutHom_surjective`, `RatFunc.pglTransposeEquivAlgEquiv`, `RatFunc.pglTransposeEquivAlgEquiv_mk`: inversion-free transpose-Möbius homomorphism $\mathrm{GL}_2(K) \to \mathrm{Aut}_K(K(X))$, its kernel and surjectivity, and the induced isomorphism $\mathrm{PGL}_2(K) \xrightarrow{\sim} \mathrm{Aut}_K(K(X))$.
- `RatFunc.autEquivAffineSumFrac`, `RatFunc.autEquivAffineSumFrac_symm_inl_apply_X`, `RatFunc.autEquivAffineSumFrac_symm_inr_apply_X`, `RatFunc.autEquivAffineSumFrac_apply_eq_inl_iff`, `RatFunc.autEquivAffineSumFrac_apply_eq_inr_iff`: explicit choice-free Bruhat cell equivalence between $\mathrm{Aut}_K(K(X))$ and the disjoint union of the affine and fractional cells.
- `RatFunc.card_algEquiv_eq_mul`, `RatFunc.sum_aut_apply_X`: factored finite-field order $(q + 1) q (q - 1)$ and Bruhat cell decomposition of sums over $\mathrm{Aut}_K(K(X))$.
- `RatFunc.autEquivAffineSumFrac_translationAut`, `RatFunc.autEquivAffineSumFrac_branchPointAut_swap_zero_two`: explicit Bruhat cell images of translations $X \mapsto X + b$ and the inversion $X \mapsto X^{-1}$ over an arbitrary field $K$.

**Literature-linked results**

- *theorem, exact match* — Covariant inversion-free transpose-Möbius homomorphism GL_2(K) →* Aut_K(K(X)) with scalar kernel, inducing PGL_2(K) ≃* Aut_K(K(X)). (4 declarations; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*


### Birational Automorphisms and Regular Point Evaluation on Multivariate Rational Function Fields

`PaperLib.FieldTheory.RatFunc.Birational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/Birational.lean) · 25 public theorems · 17 definitions · 840 lines

This module develops general infrastructure for $K$-algebra automorphisms and regular-locus specialization on the multivariate rational function field $K(X_s \mid s \in \sigma) = \mathrm{Frac}(K[X_s \mid s \in \sigma])$ over an arbitrary field $K$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `RatFunc.mvX`: canonical coordinate generator $X_i \in \mathrm{Frac}(K[X_s \mid s \in \sigma])$.
- `RatFunc.mvRenameAlgEquiv`: coordinate relabeling $K$-algebra isomorphism induced by $\sigma \simeq \tau$.
- `RatFunc.mvSingleVarAlgEquiv`: single-variable $K$-algebra automorphism obtained by conjugating an $F_i$-automorphism of $F_i(X_i)$ across `RatFunc.mvRatFuncEquivRatFunc`.
- `RatFunc.mvEvalHom`, `RatFunc.mvRatFuncRingEquiv`, `RatFunc.mvRatFuncAlgEquiv`: polynomial evaluation into $\mathrm{Frac}(K[X_s \mid s \in \sigma])$ and lifting of mutually inverse rational substitutions to ring and $K$-algebra automorphisms.
- `RatFunc.nonvanishingSubmonoid`, `RatFunc.nonvanishingToFractionRing`, `RatFunc.evalAtPoint`: regular-point multiplicative submonoid, its embedding into the fraction field, and the evaluation homomorphism at a point $p : \sigma \to L$.
- `RatFunc.birationalExchangeEquivRat`: concrete cluster-exchange involution on $\mathbb{Q}(X_0, X_1)$.

**Main results**

- `RatFunc.mvX_ne_zero`, `RatFunc.mvX_injective`, `RatFunc.mvRatFunc_algHom_ext`, `RatFunc.mvRatFunc_algEquiv_ext`: nonvanishing, injectivity, and generator-wise extensionality for multivariate rational function fields.
- `RatFunc.mvRenameAlgEquiv_apply_X`, `RatFunc.mvSingleVarAlgEquiv_apply_self`, `RatFunc.mvSingleVarAlgEquiv_apply_ne`: coordinate action formulas for relabeling and single-variable automorphisms.
- `RatFunc.mvEvalHom_injective_of_inv`, `RatFunc.mvRatFuncAlgEquiv_apply_X`, `RatFunc.mvRatFuncAlgEquiv_symm_apply_X`: injectivity of left-invertible rational substitutions and forward/inverse coordinate evaluations.
- `RatFunc.nonvanishingToFractionRing_injective`, `RatFunc.isUnit_of_evalAtPoint_ne_zero`, `RatFunc.nonvanishingToFractionRing_ne_zero_of_evalAtPoint_ne_zero`: injectivity of the regular-locus embedding and specialization criteria for units and nonvanishing.
- `RatFunc.birationalExchangeEquiv_involutive_rat`, `RatFunc.not_exists_algEquiv_sq_eq_X_rat`: positive involution witness and negative non-invertibility sharpness witness over $\mathbb{Q}$.

**Sources**: [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Birkhoff–Grothendieck Diagonalization, Riemann–Roch, and Minkowski's Theorem

`PaperLib.FieldTheory.RatFunc.BirkhoffGrothendieck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/BirkhoffGrothendieck.lean) · 29 public theorems · 3 definitions · 980 lines

Flags: 3 formalization caveats

This module proves the Birkhoff–Grothendieck splitting theorem for full-rank projective lattice pairs over $F(X)$, defines the canonical antitone slope tuple `RatFunc.ProjectiveLatticePair.slopes`, degree `RatFunc.ProjectiveLatticePair.degree`, and sheaf Euler characteristic `RatFunc.ProjectiveLatticePair.eulerChar`, establishes uniqueness of sorted slopes together with functorial, twisting, and scaling identities, proves the exact and asymptotic Riemann–Roch formulas and Minkowski's nonzero global section theorem, and deduces the existence of nonzero isotropic twisted global sections for quadratic forms in dimension at least five over $\mathbb{F}_q(X)$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `RatFunc.ProjectiveLatticePair.slopes`: canonical antitone Birkhoff–Grothendieck slope tuple $k_0 \ge \dots \ge k_{r-1}$ of a projective lattice pair.
- `RatFunc.ProjectiveLatticePair.degree`: degree $\deg(L) = \sum_i k_i$.
- `RatFunc.ProjectiveLatticePair.eulerChar`: sheaf Euler characteristic $\chi(L) = \sum_i (k_i + 1) = \mathrm{rk}(L) + \deg(L)$.

**Main results**

- `RatFunc.ProjectiveLatticePair.IsFullLattice.exists_splitting_basis`: Birkhoff–Grothendieck diagonalization of every full-rank projective lattice pair into $\mathcal{O}_b(k)$ with antitone slopes $k_0 \ge \dots \ge k_{r-1}$.
- `RatFunc.ProjectiveLatticePair.eq_of_antitone_of_sum_max_eq`, `RatFunc.ProjectiveLatticePair.slopes_ofBasis_eq_of_antitone`, `RatFunc.ProjectiveLatticePair.eulerChar_ofBasis`, `RatFunc.ProjectiveLatticePair.eulerChar_trivial`: uniqueness of sorted slopes and diagonal and trivial Euler characteristic formulas.
- `RatFunc.ProjectiveLatticePair.IsFullLattice.finrank_globalSection`, `RatFunc.ProjectiveLatticePair.IsFullLattice.eulerChar_add_rank_mul_le_finrank_globalSection`, `RatFunc.ProjectiveLatticePair.IsFullLattice.finrank_globalSection_eq_of_ge`, `RatFunc.ProjectiveLatticePair.IsFullLattice.exists_finrank_globalSection_eq`, `RatFunc.ProjectiveLatticePair.exists_ne_zero_mem_globalSection_of_finrank_pos`, `RatFunc.ProjectiveLatticePair.IsFullLattice.exists_ne_zero_mem_globalSection`: exact, lower-bound, and asymptotic Riemann–Roch formulas on $\mathbb{P}^1_F$ and Minkowski's nonzero global section theorem.
- `RatFunc.ProjectiveLatticePair.IsFullLattice.slopes_map`, `RatFunc.ProjectiveLatticePair.IsFullLattice.eulerChar_map`, `RatFunc.ProjectiveLatticePair.IsFullLattice.slopes_twist`, `RatFunc.ProjectiveLatticePair.IsFullLattice.eulerChar_twist`, `RatFunc.ProjectiveLatticePair.IsFullLattice.eulerChar_scaleNeg`, `RatFunc.ProjectiveLatticePair.IsFullLattice.eulerChar_scalePos`: behavior of canonical slopes and Euler characteristic under linear isomorphisms, twists, and finite/infinite-place scalings.
- `RatFunc.ProjectiveLatticePair.IsFullLattice.exists_ne_zero_mem_globalSection_and_eq_zero`: existence of a nonzero isotropic twisted global section $0 \ne v \in H^0(L, m)$ with $Q(v) = 0$ whenever $5 \le \dim_{\mathbb{F}_q(X)} V$ over a finite field $\mathbb{F}_q$.

**Literature-linked results**

- *theorem, exact match* — Every full-rank projective lattice pair (L^+, L^-) over F(X) decomposes into a direct sum of line-bundle models O(k_i) with uniquely determined sorted integer slopes k_0 ≥ ⋯ ≥ k_{r-1}. (8 declarations; Grothendieck 1957)
- *theorem, close match* — Matrix-factorization precursor to the Birkhoff–Grothendieck splitting theorem diagonalizing full-rank lattice pairs over F[X] and O_∞. (1 declaration; Birkhoff 1913)
- *theorem, exact match* — Exact and asymptotic Riemann–Roch formulas dim_F H^0(L, m) = ∑ max(k_i + m + 1, 0) ≥ χ(L) + r m, yielding Minkowski's nonzero global section theorem when χ(L) + r m > 0 and isotropic twisted global sections in dimension ≥ 5 over F_q(X). (9 declarations; Hartshorne 1977)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Grothendieck 1957](https://doi.org/10.2307/2372388), *Sur La Classification Des Fibres Holomorphes Sur La Sphere de Riemann*; [Birkhoff 1913](https://doi.org/10.1007/bf01456756), *A theorem on matrices of analytic functions*


### Formal Derivative and Logarithmic Derivative Obstruction in `RatFunc`

`PaperLib.FieldTheory.RatFunc.Derivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/Derivative.lean) · 25 public theorems · 1 definitions · 551 lines

This module defines the formal derivative `RatFunc.deriv` on the univariate rational function field $K(X)$ over an arbitrary field $K$, establishes its full calculus API (quotient rule, linearity, product rule, power rule, and scalar compatibility), characterizes its constant kernel in characteristic zero, and proves the logarithmic derivative obstruction: over a field $K$ of characteristic zero, no rational function $w \in K(X)^\times$ satisfies $w' / w = u'$ for a non-constant $u \in K(X)$.

**Main declarations**

- `RatFunc.deriv`, `RatFunc.deriv_def`, `RatFunc.deriv_div`: formal derivative on $K(X)$ and its unreduced fraction formula for $p / q$.
- `RatFunc.deriv_zero`, `RatFunc.deriv_one`, `RatFunc.deriv_C`, `RatFunc.deriv_X`, `RatFunc.deriv_algebraMap`: derivatives of constants, $X$, and polynomials.
- `RatFunc.deriv_add`, `RatFunc.deriv_neg`, `RatFunc.deriv_sub`, `RatFunc.deriv_smul`, `RatFunc.deriv_mul`, `RatFunc.deriv_div'`, `RatFunc.deriv_inv`, `RatFunc.deriv_nsmul`, `RatFunc.deriv_zsmul`, `RatFunc.deriv_pow`: derivation rules, quotient rule, and power rule on $K(X)$.
- `RatFunc.deriv_eq_zero_iff`, `RatFunc.eq_C_of_deriv_eq_zero`: kernel of `RatFunc.deriv` in characteristic zero.
- `RatFunc.exists_C_of_deriv_div_eq_deriv`, `RatFunc.deriv_div_ne_deriv_of_not_C`: logarithmic derivative obstruction $w' / w \ne u'$ for non-constant $u \in K(X)$ in characteristic zero.
- `RatFunc.deriv_X_div_X_add_one_rat`, `RatFunc.deriv_X_add_one_div_X_div_ne_deriv_X_rat`, `RatFunc.deriv_X_sq_zmod2`, `RatFunc.not_exists_C_X_sq_zmod2`: concrete witnesses over $\mathbb{Q}$ and characteristic-$2$ sharpness witness over $\mathbb{F}_2$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kolchin 2012](https://openalex.org/W1980662086), *Differential Algebra and Algebraic Groups*; [Kaplansky 1957](https://openalex.org/W1591455171), *An introduction to differential algebra*


### Differential Operator Rings over Differential Algebras, `RatFunc`, and Laurent Series at Infinity

`PaperLib.FieldTheory.RatFunc.DiffOp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/DiffOp.lean) · 96 public theorems · 23 definitions · 1,092 lines

This module develops the algebraic theory of linear differential operator rings over differential algebras, specializes it to univariate polynomials $K[X]$ and rational functions $K(X)$, and connects rational differential operators to formal Laurent series at infinity $K((z^{-1}))$ ($X = z^{-1}$) via the coordinate derivation $\partial_z = -X^2 \frac{d}{dX}$.

**Main declarations**

- `toSigmaDeriv`, `DiffOp`, `DiffOp.C`, `DiffOp.CAlgHom`, `DiffOp.D`, `DiffOp.monomial`, `DiffOp.coeff`, `DiffOp.ext`, `DiffOp.C_injective`, `DiffOp.sum_monomial_eq`, `DiffOp.sum_C_mul_D_pow_eq`, `DiffOp.D_mul_C`, `DiffOp.C_mul_D_pow`
- `DiffOp.toEndAlgHom`, `DiffOp.act`, `DiffOp.act_C`, `DiffOp.act_D`, `DiffOp.act_D_pow`, `DiffOp.act_add`, `DiffOp.act_smul`, `DiffOp.act_mul`, `DiffOp.act_one`, `DiffOp.act_zero`, `DiffOp.act_monomial`, `DiffOp.act_eq_sum`
- `DiffOp.mapAlgHom`, `DiffOp.act_mapAlgHom`, `DiffOp.mapAlgHom_injective`
- `DiffOp.adjoint`, `DiffOp.adjoint_def`, `DiffOp.adjoint_zero`, `DiffOp.adjoint_add`, `DiffOp.adjoint_smul`, `DiffOp.adjoint_monomial`, `DiffOp.adjoint_C_mul_D_pow`, `DiffOp.adjoint_C`, `DiffOp.adjoint_one`, `DiffOp.adjoint_D`, `DiffOp.adjoint_mul`, `DiffOp.adjoint_neg`, `DiffOp.adjoint_sub`, `DiffOp.adjoint_adjoint`
- `polyDeriv`, `Polynomial.DiffOp`, `ratFuncDeriv`, `RatFunc.DiffOp`, `Polynomial.DiffOp.toRatFunc`, `Polynomial.DiffOp.toRatFunc_monomial`, `Polynomial.DiffOp.coeff_toRatFunc`, `Polynomial.DiffOp.toRatFunc_injective`, `Polynomial.DiffOp.act_toRatFunc`
- `RatFunc.aeval_single_neg_one_injective`, `RatFunc.toLaurentInf_algebraMap_eq_aeval`, `RatFunc.toLaurentInf_eq_liftAlgHom`, `RatFunc.toLaurentInf_toRingHom_eq_lift`, `LaurentSeries.dzDerivation`, `RatFunc.dzLinearMap_toLaurentInf`, `RatFunc.dzDerivation_toLaurentInf`, `RatFunc.DiffOp.toLaurentInf`, `RatFunc.DiffOp.toLaurentInf_injective`, `RatFunc.DiffOp.actLaurent`, `RatFunc.DiffOp.actLaurent_toLaurentInf`, `Polynomial.DiffOp.toLaurentInf`, `Polynomial.DiffOp.actLaurent`, `Polynomial.DiffOp.actLaurent_eq`, `Polynomial.DiffOp.actLaurent_mem_polarCutoffSubmodule_one`, `Polynomial.DiffOp.toLaurentInf_act_mem_polarCutoffSubmodule_one`
- `Polynomial.DiffOp.D_mul_C_X_ne_rat`, `Polynomial.DiffOp.adjoint_X_mul_D_rat`, `Polynomial.DiffOp.actLaurent_mem_polarCutoffSubmodule_one_witness_rat`, `RatFunc.DiffOp.inv_X_actLaurent_notMem_polarCutoffSubmodule_one`

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*


### Normalized Fraction Degrees and Constant-Field Descent in `RatFunc`

`PaperLib.FieldTheory.RatFunc.FractionDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/FractionDegree.lean) · 28 public theorems · 0 definitions · 510 lines

This module develops normalized fraction formulas, degree bounds and strict degree drops under cancellation, simple-extension degree formulas in $K(X)$, subfield and prime-subfield descent for rational functions via coefficient-field homomorphisms (`RatFunc.num_mapRingHom` and `RatFunc.denom_mapRingHom`), and non-triviality and sharpness witnesses over $\mathbb{Q}$ and $\mathbb{F}_4$.

**Main declarations**

- `RatFunc.natDegree_denom_div_le`, `RatFunc.natDegree_num_div_le`: unconditional degree bounds for reduced denominator and numerator of $g / h$.
- `RatFunc.denom_div_eq_of_isCoprime`, `RatFunc.num_div_eq_of_isCoprime`, `RatFunc.natDegree_denom_div_of_isCoprime`, `RatFunc.natDegree_num_div_of_isCoprime`: exact monic normalization and degrees when $g$ and $h \neq 0$ are coprime.
- `RatFunc.natDegree_denom_div_lt_of_not_isCoprime`, `RatFunc.natDegree_num_div_lt_of_not_isCoprime`: strict degree drops when $g$ and $h$ share a non-unit factor.
- `RatFunc.div_ne_C_of_lt`, `RatFunc.div_ne_C_of_natDegree_ne`, `RatFunc.div_ne_C_of_isCoprime`: non-constancy criteria for rational functions $g / h \in K(X)$.
- `RatFunc.finrank_adjoin_div_eq_max_natDegree`, `RatFunc.finrank_adjoin_div_pos_of_isCoprime`, `RatFunc.finiteDimensional_adjoin_div_of_isCoprime`, `RatFunc.finrank_adjoin_div_le_max_natDegree`, `RatFunc.finrank_adjoin_div_lt_max_natDegree_of_not_isCoprime`, `RatFunc.finrank_adjoin_div_pos_of_lt`, `RatFunc.finrank_adjoin_div_le_natDegree_of_lt`, `RatFunc.finrank_adjoin_div_pos_of_ne_natDegree`: degree $[K(X) : K(g/h)]$ and finiteness theorems.
- `RatFunc.mem_subfield_closure_insert_X_iff`, `RatFunc.mem_subfield_closure_X_iff`, `RatFunc.C_mem_subfield_closure_X_iff`, `RatFunc.image_C_subset_subfield_closure_X_iff`, `RatFunc.algebraMap_map_intCast_mem_subfield_closure_X`: subfield and prime-subfield descent characterizations for $K(X)$ via `RatFunc.num_mapRingHom` and `RatFunc.denom_mapRingHom`.
- `RatFunc.finrank_adjoin_X_add_one_div_X_rat`, `RatFunc.finrank_adjoin_X_sq_sub_one_div_X_sq_sub_X_rat`, `RatFunc.zero_div_X_sharpness_rat`, `RatFunc.exists_C_notMem_subfield_closure_X_galoisField`: non-triviality and hypothesis-sharpness witnesses over $\mathbb{Q}$ and $\mathbb{F}_4$.

**Literature-linked results**

- *theorem, exact match* — Reduced-fraction degree bounds, strict degree drops under common factors, and the classical degree formula [K(X) : K(g/h)] = max(deg g, deg h) for coprime polynomials (fundamental to Lüroth's theorem). (9 declarations; Lüroth 1875)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Lüroth 1875](https://doi.org/10.1007/bf01443371), *Beweis eines Satzes über rationale Curven*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*


### Geometry of Numbers for Full-Rank $F[T]$-Lattices in $F((T^{-1}))^d$

`PaperLib.FieldTheory.RatFunc.GeometryOfNumbers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/GeometryOfNumbers.lean) · 38 public theorems · 9 definitions · 1,290 lines

Flags: 3 formalization caveats

Over a finite field $F$ ($q = |F| \ge 2$), let $K_\infty = F((T^{-1}))$ denote the normed completion `RatFunc.InftyField F` of $F(T)$ at infinity normalized by $\|T\| = q$. Building on the metric and Hausdorff foundations in `PaperLib.FieldTheory.RatFunc.UltrametricBall`, this module develops Mahler's non-archimedean geometry of numbers for full-rank $F[T]$-lattices in $K_\infty^d = \mathrm{Fin}\,d \to \mathrm{InftyField}\,F$:

1. **Ultrametric orthogonality and the Hadamard bound**: `IsOrthogonal`, linear independence of orthogonal nonzero families, orthogonality of the coordinate basis, the ultrametric Hadamard inequality, and exact determinant equality for orthogonal families.
2. **Full-rank $F[T]$-lattices, determinants, and sublattice index**: `IsInftyLattice`, the standard lattice `stdInftyLattice`, finite ball intersections and discrete subspace topology, well-defined covolume determinants `latticeDet` taking values in $q^{\mathbb{Z}}$, and the exact Smith-normal-form sublattice index formula $\det(\Lambda_1) = [\Lambda_2 : \Lambda_1]\det(\Lambda_2)$.
3. **Mahler's reduced orthogonal basis and Minkowski's second theorem**: successive minima `successiveMin`, existence of an ultrametrically orthogonal $F[T]$-basis attaining all successive minima simultaneously, characterization of ordered orthogonal bases, and the exact identity $\prod_{i=1}^d \lambda_i(\Lambda) = \det(\Lambda)$.
4. **Lattice-point counting and inhomogeneous covering**: exact and upper-bound lattice-point counts in closed balls, isometry invariance of `coveringGap`, and exact covering-gap identities for `coveringGap` and `coveringGapVal` on both $\Lambda$ and hyperplane cosets $\Lambda + H'$, along with non-vacuity and sharpness witnesses over $\mathbb{F}_2$.

**Main declarations**

- `RatFunc.InftyField.IsOrthogonal`, `RatFunc.InftyField.isOrthogonal_def`, `RatFunc.InftyField.IsOrthogonal.norm_smul_le`, `RatFunc.InftyField.IsOrthogonal.linearIndependent`, `RatFunc.InftyField.isOrthogonal_basisFun`, `RatFunc.InftyField.norm_det_le_prod_norm`, `RatFunc.InftyField.IsOrthogonal.norm_det_eq_prod_norm`: ultrametric orthogonality and the ultrametric Hadamard bound.
- `RatFunc.InftyField.IsInftyLattice`, `RatFunc.InftyField.isInftyLattice_def`, `RatFunc.InftyField.stdInftyLattice`, `RatFunc.InftyField.mem_stdInftyLattice_iff`, `RatFunc.InftyField.isInftyLattice_std`, `RatFunc.InftyField.IsInftyLattice.finite_inter_closedBall`, `RatFunc.InftyField.IsInftyLattice.discrete`: full-rank $F[X]$-lattices and discreteness.
- `RatFunc.InftyField.latticeDet`, `RatFunc.InftyField.latticeDet_def`, `RatFunc.InftyField.latticeDet_of_polyBasis`, `RatFunc.InftyField.latticeDet_of_basis`, `RatFunc.InftyField.latticeDet_pos`, `RatFunc.InftyField.latticeDet_eq_q_zpow`, `RatFunc.InftyField.latticeDet_std`, `RatFunc.InftyField.latticeDet_sublattice_eq_index_mul`: covolume determinants and the sublattice index formula.
- `RatFunc.InftyField.successiveMin`, `RatFunc.InftyField.successiveMin_def`, `RatFunc.InftyField.IsOrthogonal.norm_eq_successiveMin_of_monotone`, `RatFunc.InftyField.exists_orthogonal_basis_successiveMin`, `RatFunc.InftyField.prod_successiveMin_eq_latticeDet`, `RatFunc.InftyField.successiveMin_pos`, `RatFunc.InftyField.successiveMin_mono`, `RatFunc.InftyField.successiveMin_eq_q_zpow`, `RatFunc.InftyField.successiveMin_zero_eq_min_norm`, `RatFunc.InftyField.successiveMin_std`: Mahler's orthogonal basis theorem and Minkowski's second theorem.
- `RatFunc.InftyField.card_lattice_inter_closedBall_le`, `RatFunc.InftyField.card_lattice_inter_closedBall_zpow`, `RatFunc.InftyField.coveringGap`, `RatFunc.InftyField.coveringGap_def`, `RatFunc.InftyField.coveringGapVal`, `RatFunc.InftyField.coveringGapVal_def`, `RatFunc.InftyField.coveringGap_isometry_invariant`, `RatFunc.InftyField.exists_mem_lattice_norm_sub_le`, `RatFunc.InftyField.natCard_mul_coveringGap_eq_successiveMin_last`, `RatFunc.InftyField.natCard_sq_mul_coveringGapVal_eq_successiveMin_last`, `RatFunc.InftyField.natCard_mul_coveringGap_add_hyperplane`, `RatFunc.InftyField.natCard_sq_mul_coveringGapVal_add_hyperplane`: lattice counting and covering-gap formulas.
- `RatFunc.InftyField.witness_geometryOfNumbers_zmod2`: non-vacuity and sharpness witnesses over $\mathbb{F}_2$.

**Literature-linked results**

- *theorem, exact match* — Mahler's analogue of Minkowski's geometry of numbers over F_q((T^{-1})): existence of an ultrametrically orthogonal F_q[T]-basis realizing all successive minima simultaneously, exact product identity ∏ λ_i(Λ) = det(Λ), exact ball lattice-point counts, and covering radius identity q · μ(Λ) = λ_d(Λ). (9 declarations; Mahler 1941)

**Sources**: [Thakur 2004](https://doi.org/10.1142/5535), *Function Field Arithmetic*; [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Mahler 1941](https://doi.org/10.2307/1968914), *An Analogue to Minkowski's Geometry of Numbers in a Field of Series*


### The Complete Algebraically Closed Field $C_\infty$ over a Finite Field

`PaperLib.FieldTheory.RatFunc.InftyComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/InftyComplex.lean) · 35 public theorems · 9 definitions · 937 lines

This module constructs the normed completion $K_\infty = F((T^{-1}))$ of $F(T)$ at infinity over a finite field $F$ ($q = |F| \ge 2$), normalized by $\|T\| = q$, together with its algebraic closure $\overline{K_\infty}$ under the spectral norm and its completion $C_\infty = \widehat{\overline{K_\infty}}$. In positive characteristic $p = \mathrm{char}(F) > 0$, we prove under standard Lean axioms that $C_\infty$ is perfect (lifting $p$-th roots along the Frobenius map on $\overline{K_\infty}$) and algebraically closed via Krasner's lemma, determine the rational value group $q^{\mathbb{Q}} \cup \{0\}$, and establish the valuation subring $\mathcal{O}_{C_\infty}$, residue reduction, canonical $\overline{F}$-lift, and unique decomposition $z = \bar{z} + x$ ($\|x\| < 1$).

**Main declarations**

- `RatFunc.inftyAbs`: nonarchimedean real absolute value on $F(T)$ with $\|X\|_\infty = |F|$.
- `RatFunc.InftyField`: complete ultrametric field $K_\infty = F((T^{-1}))$ with value group $q^{\mathbb{Z}} \cup \{0\}$ and unique decomposition $K_\infty = F[T] \oplus \mathfrak{m}_\infty$.
- `RatFunc.InftyAlgCl`: algebraic closure $\overline{K_\infty}$ with the spectral norm.
- `RatFunc.InftyComplex`, `RatFunc.inftyComplexInt`: complete algebraically closed field $C_\infty$ with `PerfectField`, `IsAlgClosed`, `CharP`, value group $q^{\mathbb{Q}} \cup \{0\}$, valuation subring, residue reduction `InftyComplex.residueMap`, lift `InftyComplex.algClosureLift`, and unique decomposition $z = \bar{z} + x$ ($\|x\| < 1$).
- `RatFunc.witness_zmod2`, `RatFunc.witness_zmod3`: non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves that C_∞ is perfect and algebraically closed in positive characteristic (using Frobenius lifting and Krasner's lemma), has value group q^Q ∪ {0}, and has residue field isomorphic to F̄_q with unique decomposition z = z̄ + x (‖x‖ &lt; 1). (5 declarations; Robert 2000)

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Thakur 2004](https://doi.org/10.1142/5535), *Function Field Arithmetic*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*


### Local Laurent Expansions, Residues on `ℙ¹(ℂ)`, and Analytic Evaluation Calculus

`PaperLib.FieldTheory.RatFunc.LocalResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/LocalResidue.lean) · 65 public theorems · 5 definitions · 931 lines

Flags: 1 formalization caveat

This module develops the local Laurent series theory, residue calculus on the complex projective line $\mathbb{P}^1(\mathbb{C})$, and pointwise analytic differentiation for univariate rational functions in `RatFunc ℂ`.

**Main declarations**

- `RatFunc.laurentAtFinite`, `RatFunc.laurentAtFinite_C`, `RatFunc.laurentAtFinite_X`, `RatFunc.laurentAtFinite_X_sub_C`, `RatFunc.laurentAtFinite_algebraMap`, `RatFunc.laurentAtFinite_injective`, `RatFunc.zero_le_orderTop_laurentAtFinite_of_eval_ne_zero`, `RatFunc.laurentAtFinite_coeff_zero_of_eval_ne_zero`: local Laurent series expansion homomorphism at any finite point $\sigma \in \mathbb{C}$, valuation bounds at regular points, and constant-term evaluation.
- `RatFunc.laurentAtInfty`, `RatFunc.laurentAtInfty_C`, `RatFunc.laurentAtInfty_X`, `RatFunc.laurentAtInfty_algebraMap`, `RatFunc.laurentAtInfty_injective`, `RatFunc.orderTop_laurentAtInfty_algebraMap`, `RatFunc.order_laurentAtInfty_algebraMap`, `RatFunc.orderTop_laurentAtInfty_eq_neg_intDegree`, `RatFunc.order_laurentAtInfty_eq_neg_intDegree`: local Laurent series expansion homomorphism at $\infty$ in the uniformizer $t = 1/X$, and exact valuation correspondence with `-RatFunc.intDegree`.
- `RatFunc.laurentAtFinite_deriv`, `RatFunc.laurentAtInfty_deriv`: intertwining of `RatFunc.deriv` with `LaurentSeries.derivative` at finite points and at $\infty$.
- `RatFunc.resFinite`, `RatFunc.resInfty`, `RatFunc.resFinite_sum`, `RatFunc.resInfty_sum`, `RatFunc.resFinite_inv_X_sub_C_pow`, `RatFunc.resInfty_inv_X_sub_C_pow`, `RatFunc.sum_resFinite_add_resInfty_eq_zero`: local residues at finite points and at $\infty$, exact residue formulas for principal parts $(X - a)^{-k}$, and the Residue Sum Theorem on $\mathbb{P}^1(\mathbb{C})$.
- `RatFunc.evalFun`, `RatFunc.evalFun_eq_eval`, `RatFunc.denom_add_eval_ne_zero`, `RatFunc.denom_mul_eval_ne_zero`, `RatFunc.denom_neg_eval_ne_zero`, `RatFunc.denom_sub_eval_ne_zero`, `RatFunc.denom_deriv_eval_ne_zero`, `RatFunc.evalFun_add`, `RatFunc.evalFun_mul`, `RatFunc.evalFun_neg`, `RatFunc.evalFun_sub`, `RatFunc.hasDerivAt_evalFun`, `RatFunc.deriv_evalFun`, `RatFunc.hasDerivAt_eval`, `RatFunc.deriv_eval`: pointwise evaluation as a function `K → K`, denominator non-vanishing under rational operations and differentiation, and analytic differentiation matching `RatFunc.deriv`.
- `RatFunc.resFinite_zero_one_div_X`, `RatFunc.resInfty_one_div_X`, `RatFunc.resFinite_zero_one_div_X_sq`, `RatFunc.hasDerivAt_evalFun_one_div_X`: concrete non-vacuity witnesses.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Residue theorem ∑_{σ ∈ C} Res_σ(f dX) + Res_∞(f dX) = 0 for rational differentials on P^1(C), together with coincidence of formal and analytic derivatives away from poles. (8 declarations; Conway 1978)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Serre 1988](https://doi.org/10.1007/978-1-4612-1035-1), *Algebraic Groups and Class Fields*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*


### Frobenius Subfields, Wronskians, and Vaserstein–Wheland Mason–Stothers in `RatFunc`

`PaperLib.FieldTheory.RatFunc.MasonStothers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/MasonStothers.lean) · 33 public theorems · 7 definitions · 966 lines

This module develops the Frobenius power subfield $K(X^p) \subseteq K(X)$, characterizes the kernel of `RatFunc.deriv` in prime characteristic, establishes the Wronskian linear-independence criterion over $K(X^p)$, proves the Vaserstein–Wheland characteristic-$p$ generalization of the Mason–Stothers inequality (`Polynomial.vaserstein_wheland_mason_stothers`), and records standard Lean axioms non-vacuity and sharpness witnesses over $\mathbb{F}_5$ and $\mathbb{F}_3$.

**Main declarations**

- `RatFunc.powSubstAlgHom`, `RatFunc.powSubstAlgHom_def`, `RatFunc.powSubstAlgHom_X`, `RatFunc.powSubstAlgHom_C`, `RatFunc.powSubstAlgHom_algebraMap`, `RatFunc.powSubstAlgHom_div`, `RatFunc.powSubstAlgHom_injective`: the $K$-algebra endomorphism $X \mapsto X^p$ of $K(X)$.
- `RatFunc.powSubfield`, `RatFunc.powSubfield_def`, `RatFunc.mem_powSubfield_iff`, `RatFunc.powSubfield_eq_adjoin_X_pow`, `RatFunc.finrank_powSubfield`, `RatFunc.span_pow_lt_eq_top`, `RatFunc.le_of_linearIndependent_powSubfield`: the Frobenius subfield $K(X^p) \subseteq K(X)$, its spanning set $\{1, X, \dots, X^{p-1}\}$, and $m \le p$.
- `RatFunc.deriv_eq_zero_iff_mem_powSubfield`: kernel characterization $\mathrm{deriv}\,f = 0 \iff f \in K(X^p)$ in characteristic $p$.
- `RatFunc.wronskianMatrix`, `RatFunc.wronskianMatrix_def`, `RatFunc.wronskianMatrix_apply`, `RatFunc.wronskianMatrix_det_ne_zero_of_linearIndependent`, `RatFunc.wronskianMatrix_det_ne_zero_iff`: rational-function Wronskian matrix and $K(X^p)$-linear-independence criterion.
- `Polynomial.wronskianMatrix`, `Polynomial.wronskianMatrix_def`, `Polynomial.wronskianMatrix_apply`, `Polynomial.map_wronskianMatrix`, `Polynomial.algebraMap_ratFunc_wronskianMatrix`: polynomial Wronskian matrix and covariance.
- `Polynomial.distinctRootsNotDvdFinset`, `Polynomial.distinctRootsNotDvdFinset_def`, `Polynomial.mem_distinctRootsNotDvdFinset`, `Polynomial.distinctRootsNotDvdCard`, `Polynomial.distinctRootsNotDvdCard_def`, `Polynomial.distinctRootsNotDvdCard_zero`, `Polynomial.distinctRootsNotDvdCard_C`, `Polynomial.distinctRootsNotDvdCard_C_mul`, `Polynomial.distinctRootsNotDvdCard_C_mul_prod_X_sub_le`, `Polynomial.distinctRootsNotDvdCard_C_mul_X_sub_C_pow`: distinct roots in $\overline{K}$ with multiplicity not divisible by $p$.
- `Polynomial.vaserstein_wheland_mason_stothers`: Vaserstein–Wheland generalized Mason–Stothers inequality in prime characteristic $p$.
- `Polynomial.vaserstein_wheland_witness_zmod5`, `Polynomial.vaserstein_wheland_sharpness_zmod3`, `RatFunc.X_notMem_powSubfield_zmod3`: standard Lean axioms positive witness over $\mathbb{F}_5$, $K(X^3)$-linear-independence sharpness witness over $\mathbb{F}_3$, and non-membership witness.

**Literature-linked results**

- *theorem, exact match* — 2012 reprint of Kolchin's 1973 monograph: elements of K(X) are linearly independent over the constant field K(X^p) iff their Wronskian determinant is nonzero. (4 declarations; Kolchin 2012)
- *theorem, exact match* — Vaserstein–Wheland (2003) sharp characteristic-p generalization of the Mason–Stothers inequality (Stothers, 1981; Mason, 1984) for sums of polynomials linearly independent over K(X^p), omitting roots of multiplicity divisible by p. (5 declarations; Vaserstein & Wheland 2003)
- *theorem, broader than source* — Vaserstein–Wheland generalizes the classical two-term Stothers (1981) / Mason (1984) inequality to m-term sums in prime characteristic. (1 declaration; Stothers 1981)

**Sources**: [Mason 1984](https://doi.org/10.1017/cbo9780511752490), *Diophantine Equations over Function Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kolchin 2012](https://openalex.org/W1980662086), *Differential Algebra and Algebraic Groups*; [Vaserstein & Wheland 2003](https://doi.org/10.1081/agb-120017341), *Vanishing Polynomial Sums*; [Stothers 1981](https://doi.org/10.1093/qmath/32.3.349), *Polynomial Identities and Hauptmoduln*


### Polar Constant Terms, Iterated-Derivative Numerators, and Ratio Partial Fractions on `RatFunc`

`PaperLib.FieldTheory.RatFunc.PolarConstantTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/PolarConstantTerm.lean) · 69 public theorems · 17 definitions · 1,461 lines

Flags: 1 formalization caveat

This module develops the formal derivation on `RatFunc K`, localization into `LaurentSeries K` around a nonzero pole $a \in K^\times$ in the parameter $T = 1 - a^{-1} X$, the $K$-linear polar constant term operator `RatFunc.polarConstTerm`, partial-fraction characterization of nonzero poles modulo Laurent polynomials, inversion antisymmetry under $X \mapsto X^{-1}$, characteristic-zero iterated-derivative formulas, multivariate variable-splitting for `FractionRing (MvPolynomial σ K)`, and the universal three-factor algebraic partial-fraction identity.

**Main declarations**

- `RatFunc.derivation`, `RatFunc.derivation_algebraMap`, `RatFunc.derivation_div`, `RatFunc.derivation_inv`, `RatFunc.derivation_pow`: canonical $K$-derivation on `RatFunc K` extending `Polynomial.derivative'`.
- `RatFunc.poleLaurentHom`, `RatFunc.polarConstTerm`, `RatFunc.polarConstTerm_one_sub_zpow`, `RatFunc.polarConstTerm_eq_sum_neg_coeff`, `RatFunc.polarConstTerm_div_one_sub_pow_of_deg_lt`, `RatFunc.polarConstTerm_div_one_sub`: localization at $a \ne 0$ and polar constant term API.
- `RatFunc.existsUnique_pfd_nonzero_poles`, `RatFunc.polarConstTerm_eq_eval_zero_of_pfd`: partial-fraction existence, uniqueness, and constant-term extraction at nonzero poles.
- `RatFunc.invXAlgEquiv`, `RatFunc.polarConstTerm_invX`, `RatFunc.polarConstTerm_invX_one`: characteristic-free inversion antisymmetry under $X \mapsto X^{-1}$.
- `RatFunc.scaleAlgHom`, `RatFunc.evalAt`, `RatFunc.polarConstTerm_div_one_sub_pow_eq_deriv`, `RatFunc.pfd_num_eq_sum_iteratedDeriv`: regular-point evaluation and characteristic-zero iterated-derivative formulas for higher-order polar constant terms and PFD numerators.
- `RatFunc.mvRatFuncEquivRatFunc`, `RatFunc.pfdThreeLeft`, `RatFunc.pfdThreeRight`, `RatFunc.inv_mul_three_one_sub_div_eq_add`, `RatFunc.exists_adjoin_three_factor_pfd`: multivariate rational function variable-splitting isomorphism and three-factor ratio PFD.
- `RatFunc.polarConstTerm_one_inv_one_sub_X_rat`, `RatFunc.polarConstTerm_one_one_rat`, `RatFunc.polarConstTerm_two_inv_one_sub_half_X_rat`, `RatFunc.polarConstTerm_invX_witness_rat`, `RatFunc.not_exists_adjoin_three_factor_pfd_zero_zero_one_rat`: concrete witnesses over `ℚ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Projective Lattice Pairs and Twisted Global Sections over Rational Function Fields

`PaperLib.FieldTheory.RatFunc.ProjectiveLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/ProjectiveLattice.lean) · 77 public theorems · 12 definitions · 1,037 lines

Projective lattice pairs $(L^+, L^-)$ in vector spaces $V$ over $F(X)$, consisting of an $F[X]$-submodule $L^+$ at finite places and an $\mathcal{O}_\infty$-submodule $L^-$ at infinity, together with twisted global section spaces $H^0(L, m)$, diagonal models $\mathcal{O}_b(k)$, free local lattice bases, and finiteness and vanishing of $H^0(L, m)$.

**Main declarations**

- `RatFunc.instAlgebraFieldInftyValuationSubring`, `RatFunc.exists_eq_polynomial_add_X_inv_mul_inftyValuationSubring`: $F$-algebra structure on $\mathcal{O}_\infty$ and Euclidean decomposition $F(X) = F[X] + X^{-1}\mathcal{O}_\infty$.
- `RatFunc.ProjectiveLatticePair`, `RatFunc.ProjectiveLatticePair.IsFullLattice`, `RatFunc.ProjectiveLatticePair.ofBasis`, `RatFunc.ProjectiveLatticePair.trivial`: projective lattice pairs, full-rank predicate, and diagonal and trivial model pairs.
- `RatFunc.ProjectiveLatticePair.globalSection`, `RatFunc.ProjectiveLatticePair.map`, `RatFunc.ProjectiveLatticePair.twist`, `RatFunc.ProjectiveLatticePair.scalePos`, `RatFunc.ProjectiveLatticePair.scaleNeg`: twisted global sections $H^0(L, m)$ and functorial, twisting, and scalar transformations.
- `RatFunc.ProjectiveLatticePair.ofBasisGlobalSectionEquiv`, `RatFunc.ProjectiveLatticePair.finrank_globalSection_ofBasis`, `RatFunc.ProjectiveLatticePair.finrank_globalSection_trivial`, `RatFunc.ProjectiveLatticePair.IsFullLattice.exists_basis_pos`, `RatFunc.ProjectiveLatticePair.IsFullLattice.exists_basis_neg`, `RatFunc.ProjectiveLatticePair.IsFullLattice.exists_ofBasis_le_and_le`, `RatFunc.ProjectiveLatticePair.IsFullLattice.finiteDimensional_globalSection`, `RatFunc.ProjectiveLatticePair.IsFullLattice.exists_globalSection_eq_bot`: diagonal section isomorphism and dimension formulas, free local bases, constant-slope diagonal bounds, and finiteness and vanishing of $H^0(L, m)$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*


### Global Quadratic Isotropy in Dimension at Least Five over Function Fields

`PaperLib.FieldTheory.RatFunc.QuadraticIsotropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/QuadraticIsotropy.lean) · 26 public theorems · 1 definitions · 712 lines

This module proves the Lang–Tsen and Chevalley–Warning global quadratic isotropy theorem in dimension at least five over finite extensions $K$ of the rational function field $\mathbb{F}_q(X)$ over a finite field $\mathbb{F}_q$ (in arbitrary characteristic, including characteristic $2$, and without nondegeneracy or separability assumptions). As consequences, we deduce common nontrivial zeros of systems of $d$ quadratic forms over $\mathbb{F}_q[X]$ and $\mathbb{F}_q(X)$ in $N > 4 d$ variables, global isotropy for general and diagonal quadratic forms (`QuadraticMap.weightedSumSquares`) over function fields (`FunctionField`), denominator-clearing for rational function coordinates, and sharpness via an explicit anisotropic four-dimensional diagonal quadratic form over $\mathbb{F}_3(X)$.

**Main declarations**

- `QuadraticMap.apply_eq_sum_toBilin`: characteristic-free upper-triangular coordinate expansion of any quadratic form on $\mathrm{Fin}\,n \to R$.
- `RatFunc.exists_algebraMap_mul_eq_of_denom_dvd`: clearing the denominator of a rational function $r \in F(X)$ after multiplying by any polynomial multiple of $r.\mathrm{denom}$.
- `Polynomial.exists_ne_zero_forall_sum_mul_eq_zero`, `RatFunc.exists_ne_zero_forall_quadraticForm_eq_zero`: nontrivial common zero of any $d$ quadratic forms over $\mathbb{F}_q[X]$ or $\mathbb{F}_q(X)$ in $N > 4 d$ variables via the Chevalley–Warning theorem.
- `QuadraticMap.exists_ne_zero_eq_zero_fin_five`, `QuadraticMap.exists_ne_zero_eq_zero_of_rank_ge_five`, `QuadraticMap.not_anisotropic_of_rank_ge_five`, `QuadraticMap.exists_ne_zero_eq_zero_of_finrank_ge_five`, `QuadraticMap.not_anisotropic_of_finrank_ge_five`: global isotropy of every quadratic form of rank or dimension at least $5$ over any finite extension $K$ of $\mathbb{F}_q(X)$.
- `QuadraticMap.exists_ne_zero_eq_zero_pi_of_card_ge_five`, `QuadraticMap.not_anisotropic_pi_of_card_ge_five`, `QuadraticMap.exists_ne_zero_weightedSumSquares_eq_zero`, `QuadraticMap.not_anisotropic_weightedSumSquares`, `QuadraticMap.exists_ne_zero_weightedSumSquares_fin_eq_zero`, `FunctionField.exists_ne_zero_quadraticForm_eq_zero_of_rank_ge_five`, `FunctionField.not_anisotropic_quadraticForm_of_rank_ge_five`, `FunctionField.exists_ne_zero_quadraticForm_eq_zero`, `FunctionField.not_anisotropic_quadraticForm`: coordinate-space, diagonal (`QuadraticMap.weightedSumSquares`), and `FunctionField` specializations.
- `RatFunc.zmod3FourQuadWeights`, `RatFunc.zmod3FourQuadWeights_def`, `RatFunc.zmod3FourQuadWeights_apply`, `RatFunc.zmod3FourQuadWeights_zero`, `RatFunc.zmod3FourQuadWeights_one`, `RatFunc.zmod3FourQuadWeights_two`, `RatFunc.zmod3FourQuadWeights_three`, `RatFunc.anisotropic_weightedSumSquares_zmod3FourQuadWeights`, `RatFunc.exists_anisotropic_quadraticForm_fin_four`: sharpness of the bound $\dim \ge 5$ via an explicit anisotropic four-dimensional diagonal quadratic form over $\mathbb{F}_3(X)$.

**Literature-linked results**

- *theorem, close match* — Via the Chevalley–Warning theorem (Chevalley, 1935; Warning, 1935) applied to bounded-degree polynomial coefficients, any d quadratic forms over F_q[X] or F_q(X) in N > 4d variables admit a common nontrivial zero. (2 declarations; Chevalley 1935)
- *theorem, broader than source* — Warning's companion result extending Chevalley's theorem to systems of polynomial equations over F_q, yielding common zeros of d quadratic forms in N > 4d variables over F_q(X). (2 declarations; Warning 1935)
- *theorem, exact match* — Lang's theorem that every finite extension of F_q(X) is a C_2-field (in all characteristics, including 2), hence every quadratic form of dimension ≥ 5 is isotropic. (10 declarations; Lang 1952)

**Sources**: [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Pfister 1995](https://doi.org/10.1017/cbo9780511526077), *Quadratic Forms with Applications to Algebraic Geometry and Topology*; [Chevalley 1935](https://doi.org/10.1007/bf02940714), *Démonstration d’une hypothèse de M. Artin*; [Warning 1935](https://doi.org/10.1007/bf02940715), *Bemerkung zur vorstehenden Arbeit von Herrn Chevalley*; [Lang 1952](https://doi.org/10.2307/1969785), *On Quasi Algebraic Closure*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*


### Real Partial Fraction Decomposition and Factorization in `RatFunc`

`PaperLib.FieldTheory.RatFunc.RealPartialFractions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/RealPartialFractions.lean) · 16 public theorems · 1 definitions · 1,066 lines

This module develops the real partial fraction decomposition and canonical rational-function factorization over an arbitrary ordered real closed field `R`, building on the real fundamental theorem of algebra (`PaperLib.FieldTheory.IsRealClosed.Polynomial`) and the algebraic partial fraction theorem (`Mathlib.Algebra.Polynomial.PartialFractions`):

1. **Monic irreducible quadratics and pairwise coprimality**: characterizes monic irreducible quadratic polynomials over an ordered real closed field `R` as `X ^ 2 + C a * X + C b` with negative discriminant `a ^ 2 - 4 * b < 0` (and hence `0 < b`) via `Polynomial.monic_irreducible_quadratic_iff` and `Polynomial.coeff_zero_pos_of_monic_irreducible_quadratic`, and establishes pairwise coprimality for distinct linear factors `X - C r`, distinct monic irreducibles, and linear versus degree-`2` irreducible factors.
2. **Real polynomial factorization**: groups repeated linear and quadratic factors in the real fundamental theorem of algebra to factor every nonzero `p : R[X]` into powers of distinct linear and monic irreducible quadratic polynomials (`Polynomial.exists_realFactors`), and specializes to squarefree polynomials with all exponents equal to `1` (`Polynomial.exists_realFactors_of_squarefree`).
3. **General, squarefree, and unique real partial fractions in `RatFunc R`**: decomposes every `f : RatFunc R` into a polynomial quotient `P : R[X]` (with sharp degree bounds relative to `f.num` and `f.denom`), a sum over distinct real poles `d i` of powers `(X - C (d i)) ^ (r + 1)` with constant numerators `D i r`, and a sum over distinct irreducible quadratics `X ^ 2 + C (a l) * X + C (b l)` (`a l ^ 2 - 4 * b l < 0`) with linear numerators `A l r * X + B l r` (`RatFunc.exists_realPartialFraction`), specializes to squarefree denominators (`RatFunc.exists_realPartialFraction_of_squarefree`), and proves uniqueness for fixed denominator factors (`RatFunc.realPartialFraction_unique`).
4. **Canonical rational factorization and witnesses**: factors any nonzero `f : RatFunc R` into its nonzero leading scalar and disjoint powers of distinct linear and irreducible quadratic polynomials in numerator and denominator (`RatFunc.exists_realFactorization`), accompanied by concrete computations over `ℝ` and a separating witness over `ℚ` showing `IsRealClosed` cannot be dropped.

**Main results**

- `Polynomial.isCoprime_X_sub_C_of_ne`, `Polynomial.isCoprime_of_monic_irreducible_of_ne`, `Polynomial.isCoprime_X_sub_C_of_irreducible_natDegree_two`: field-level coprimality of linear and irreducible factors.
- `Polynomial.monic_irreducible_quadratic_iff`, `Polynomial.coeff_zero_pos_of_monic_irreducible_quadratic`, `Polynomial.isCoprime_quadratic_of_ne`, `Polynomial.isCoprime_X_sub_C_quadratic`: negative-discriminant characterization and coprimality of monic irreducible quadratics over ordered real closed fields.
- `Polynomial.exists_realFactors`, `Polynomial.exists_realFactors_of_squarefree`: grouped real polynomial factorization for general nonzero and squarefree polynomials.
- `RatFunc.exists_realPartialFraction`, `RatFunc.exists_realPartialFraction_of_squarefree`, `RatFunc.realPartialFraction_unique`: general, squarefree-denominator, and unique real partial fraction decompositions in `RatFunc R`.
- `RatFunc.exists_realFactorization`: canonical reduced factorization of nonzero rational functions over `R`.
- `RatFunc.partialFraction_inv_X_sq_sub_one_real`, `RatFunc.partialFraction_X_div_sq_mul_quad_real`, `RatFunc.not_exists_realPartialFraction_rat_witness`: concrete decompositions over `ℝ` and separating counterexample over `ℚ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*


### Integral Lattice Pairs, Place Bridge, and Hess Reduced Bases

`PaperLib.FieldTheory.RatFunc.ReducedBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/ReducedBasis.lean) · 37 public theorems · 5 definitions · 1,032 lines

Integral projective lattice pairs $(\mathcal{O}_L, \mathcal{O}_{L,\infty})$ and subspace restrictions on finite separable extensions $L / k(X)$, bridging `ProjectiveLatticePair` (`BirkhoffGrothendieck`) with `TauCeti`'s function-field Riemann–Roch spaces (`riemannRochSpace`, `Divisor.conorm`), together with Hess reduced bases and subspace scrollar invariants.

**Main declarations**

- `RatFunc.integralLatticePair`, `RatFunc.subspaceIntegralLatticePair`, `RatFunc.isFullLattice_integralLatticePair`, `RatFunc.isFullLattice_subspaceIntegralLatticePair`: integral lattice pairs $(\mathcal{O}_L, \mathcal{O}_{L,\infty})$ and subspace restrictions.
- `RatFunc.globalSection_integralLatticePair_eq_riemannRochSpace`, `RatFunc.span_zpow_smul_basis_eq_neg_iff`: bridge to $L(m \cdot \mathrm{Con}(P_\infty))$ and equivalence of $\mathcal{O}_\infty$-bases and $k[X^{-1}]$-bases.
- `RatFunc.IsReducedBasis`, `RatFunc.subspaceScrollarTuple`, `RatFunc.subspaceScrollarInvariants`, `RatFunc.monotone_subspaceScrollarTuple`, `RatFunc.exists_isReducedBasis`, `RatFunc.IsReducedBasis.eq_subspaceScrollarTuple_of_monotone`, `RatFunc.IsReducedBasis.map_val_eq_subspaceScrollarInvariants`: Hess reduced bases and subspace scrollar invariants.
- `RatFunc.finrank_globalSection_subspaceIntegralLatticePair`, `RatFunc.finrank_globalSection_sub_prev_eq_card_le`, `RatFunc.IsReducedBasis.span_ratFunc_globalSection_eq`, `RatFunc.le_of_span_globalSection_eq_top`, `RatFunc.le_of_span_eq_of_mem_integralLatticePair`, `RatFunc.subspaceScrollarInvariants_iSup_of_proj`: filtration jumps, spanning upper bounds, and direct-sum additivity.

**Literature-linked results**

- *theorem, exact match* — Existence of a Hess reduced basis for every k(X)-subspace of a finite separable extension L/k(X), uniqueness of sorted scrollar exponents, and exact first-difference jump formula dim H^0(m) - dim H^0(m - 1) = #{i | e_i ≤ m}. (10 declarations; Hess 2002)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Hess 2002](https://doi.org/10.1006/jsco.2001.0513), *Computing Riemann–Roch Spaces in Algebraic Function Fields and Related Topics*


### Reduced-Basis Recognition, Scrollar Invariants, Sum Formula, and Maroni Bound

`PaperLib.FieldTheory.RatFunc.ScrollarInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/ScrollarInvariants.lean) · 12 public theorems · 2 definitions · 624 lines

Recognition criteria for Hess reduced bases, function-field scrollar invariants for finite separable extensions $L / k(X)$ over an exact constant field, the Riemann–Roch sum formula $\sum e_i = g + d - 1$, Maroni's bound $d \cdot e_i \le 2 g + 2 d - 2$, and non-vacuity and non-tautology witnesses on $k(X) / k(X)$.

**Main declarations**

- `RatFunc.isReducedBasis_of_sum_eq_neg_degree`, `RatFunc.isReducedBasis_of_linearIndependent_mod_invX`: recognition criteria for Hess reduced bases via degree sums and modulo-$X^{-1}$ linear independence.
- `RatFunc.scrollarInvariants`, `RatFunc.scrollarInvariants_def`, `RatFunc.count_zero_subspaceScrollarInvariants_top`, `RatFunc.cons_zero_scrollarInvariants`, `RatFunc.card_scrollarInvariants`, `RatFunc.one_le_of_mem_scrollarInvariants`: function-field scrollar invariants over an exact constant field and positivity.
- `RatFunc.exists_isReducedBasis_top_apply_zero_eq_one`, `RatFunc.sum_scrollarInvariants`, `RatFunc.maroni_bound`: normalized Hess reduced basis with first vector $1$, Riemann–Roch sum formula $\sum e_i = g + d - 1$, and Maroni's bound $d \cdot e_i \le 2 g + 2 d - 2$.
- `RatFunc.exists_isReducedBasis_ratFunc_self`, `RatFunc.exists_not_isReducedBasis_ratFunc_self`: positive non-vacuity and negative non-tautology witnesses on $k(X) / k(X)$.

**Literature-linked results**

- *theorem, exact match* — Defines the multiset of d - 1 positive scrollar invariants of L/k(X) (over an exact constant field k), proves ∑ e_i = g + d - 1 via Riemann–Roch, and establishes Maroni's bound d · e_i ≤ 2g + 2d - 2. (7 declarations; Schreyer 1986)

**Sources**: [Schreyer 1986](https://doi.org/10.1007/bf01458587), *Syzygies of canonical curves and special linear series*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Hess 2002](https://doi.org/10.1006/jsco.2001.0513), *Computing Riemann–Roch Spaces in Algebraic Function Fields and Related Topics*


### Three-Term Generalized Abel Differential Equations

`PaperLib.FieldTheory.RatFunc.ThreeTermAbelEquation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/ThreeTermAbelEquation/Basic.lean) · 27 public theorems · 10 definitions · 644 lines

This module develops the algebraic theory of three-term generalized Abel differential equations $$x' = A_3(t) x^{n_3} + A_2(t) x^{n_2} + A_1(t) x^{n_1}$$ over an arbitrary base field $k$, where $1 < n_1 < n_2 < n_3$ are integers and $A_1, A_2, A_3 \in k[t]$ are nonzero polynomials. Solutions are studied in the rational function field `RatFunc k` with respect to the formal derivation `RatFunc.deriv`.

**Main definitions**

- `PaperLib.RatFunc.ThreeTermAbelEquation`: equation data $(n_1, n_2, n_3, A_1, A_2, A_3)$ with $1 < n_1 < n_2 < n_3$ and nonzero polynomial coefficients $A_1, A_2, A_3 \in k[t]$.
- `PaperLib.RatFunc.ThreeTermAbelEquation.a₁`, `a₂`, `a₃`, `α₁`, `α₂`, `α₃`: degrees and leading coefficients of $A_1, A_2, A_3$.
- `PaperLib.RatFunc.ThreeTermAbelEquation.IsRatSol`, `IsNonconstRatSol`, `IsDenomSolPoly`: rational solutions, nonconstant rational solutions, and denominator solution polynomials.

**Main results**

- `PaperLib.RatFunc.ThreeTermAbelEquation.isRatSol_div_iff_poly`: polynomial clearing identity for rational solutions $x = q / p$.
- `PaperLib.RatFunc.ThreeTermAbelEquation.isRatSol_div_iff`: in characteristic zero, coprime rational solutions $x = q / p$ with monic $q$ satisfy $q = 1$ and `IsDenomSolPoly`.
- `PaperLib.RatFunc.ThreeTermAbelEquation.isRatSol_inv_iff`, `isRatSol_inv_iff_A₃_eq`: characterizations of reciprocal polynomial solutions $x = 1 / p$.
- `PaperLib.RatFunc.ThreeTermAbelEquation.pow_dvd_A₃_of_isRatSol_inv`, `natDegree_mul_le_a₃`: divisibility $p^{n_3 - n_2} \mid A_3$ and degree bound $(n_3 - n_2) \deg p \le a_3$.
- `PaperLib.RatFunc.ThreeTermAbelEquation.existsUnique_denom_of_isNonconstRatSol`, `exists_denom_of_isNonconstRatSol`: unique reciprocal polynomial form of nonconstant rational solutions in characteristic zero.
- `PaperLib.RatFunc.ThreeTermAbelEquation.scaled_isRatSol_iff`: scaling criterion for a nonzero scalar multiple $\alpha / p$ of a reciprocal solution $1 / p$.
- `PaperLib.RatFunc.ThreeTermAbelEquation.finite_isNonconstRatSol`, `finite_isRatSol`: finiteness of the sets of nonconstant and all rational solutions in characteristic zero.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*


### Ultrametric Ball Geometry, Polynomial Counting, and Hausdorff Dimension over $F((T^{-1}))$

`PaperLib.FieldTheory.RatFunc.UltrametricBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/UltrametricBall.lean) · 24 public theorems · 2 definitions · 1,033 lines

Over a finite field $F$ ($q = |F| \ge 2$), let $K_\infty = F((T^{-1}))$ denote the normed completion `RatFunc.InftyField F` of $F(T)$ at infinity normalized by $\|T\| = q$. This module develops the metric, measure-theoretic, and Hausdorff-dimension foundations of the supremum-normed spaces $K_\infty^d = \mathrm{Fin}\,d \to \mathrm{InftyField}\,F$:

1. **Bounded-norm polynomial counting**: exact cardinalities of polynomial balls and spheres in $F[T]$ at powers $q^k$ and integer powers $q^m$, upper bound $\lceil q r \rceil$ for arbitrary real thresholds $r > 0$, finiteness of bounded-norm polynomial sets, and unit-ball gap bounds.
2. **Properness and ultrametric ball geometry**: compactness of closed balls (`ProperSpace` for `InftyField F` and hence `Fin d → InftyField F`), the $q^{\mathbb{Z}}$ value group and ultrametric maximum law on `Fin d → InftyField F`, closed-ball diameters, and the closed-ball distance dichotomy in `ℝ` and `ℝ≥0∞`.
3. **Hausdorff dimension**: exact Hausdorff dimension $d$ for the closed unit ball $\overline{B}(0, 1)$ and ambient space $K_\infty^d$, dimension $d - 1$ for affine hyperplanes, upper bound $d - 1$ for the $F[T]$-affinely dependent locus, and the product bound $\dim_{\mathrm{H}}(\overline{B}(0, 1) \times S) \le m + \dim_{\mathrm{H}}(S)$.

**Main declarations**

- `RatFunc.InftyField.card_poly_norm_le`, `RatFunc.InftyField.card_poly_norm_lt`, `RatFunc.InftyField.card_poly_norm_eq_zpow`, `RatFunc.InftyField.card_poly_norm_le_real`, `RatFunc.InftyField.card_poly_norm_le_zpow`, `RatFunc.InftyField.finite_poly_norm_le`, `RatFunc.InftyField.one_le_norm_poly`, `RatFunc.InftyField.norm_le_inv_q_of_norm_lt_one`, `RatFunc.InftyField.algebraMap_poly_injective`: exact and real-threshold polynomial counts, finiteness, and norm bounds in $F[T]$.
- `RatFunc.InftyField.instProperSpace`, `RatFunc.InftyField.isNonarchimedean_pi`, `RatFunc.InftyField.norm_add_eq_max_of_ne_pi`, `RatFunc.InftyField.norm_eq_q_zpow_pi`, `RatFunc.InftyField.diam_closedBall_le`, `RatFunc.InftyField.diam_closedBall_zpow`, `RatFunc.InftyField.exists_mem_closedBall_dist_le_iff`, `RatFunc.InftyField.sInf_dist_closedBall_closedBall`, `RatFunc.InftyField.infEdist_closedBall_closedBall`: properness and ultrametric ball geometry.
- `RatFunc.InftyField.dimH_closedBall_pi_eq`, `RatFunc.InftyField.dimH_univ_pi_eq`, `RatFunc.InftyField.dimH_affine_hyperplane_eq`, `RatFunc.InftyField.dimH_affine_hyperplane_le`, `RatFunc.InftyField.dimH_ratFunc_linearlyDependent_le`, `RatFunc.InftyField.dimH_prod_closedBall_le`: Hausdorff dimensions in $K_\infty^d$.
- `RatFunc.InftyField.witness_ultrametricBall_zmod2`: non-vacuity and sharpness witnesses over $\mathbb{F}_2$.

**Literature-linked results**

- *theorem, close match* — With |T| = q, proves dim_H(B̄(0, 1)) = dim_H(K_∞^d) = d, dim_H = d - 1 for affine hyperplanes, upper bound d - 1 for the F_q(T)-linearly dependent locus, and product bound dim_H(B̄(0, 1) × S) ≤ m + dim_H(S). (6 declarations; Mattila 1995)

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*


### Translation Covariance, Order at Infinity, and Multi-Pole Wronskians in `RatFunc`

`PaperLib.FieldTheory.RatFunc.Wronskian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RatFunc/Wronskian.lean) · 30 public theorems · 2 definitions · 828 lines

This module develops the differential-algebraic theory of Wronskians on the univariate rational function field $K(X)$ over a field $K$:

1. **Translation covariance (`RatFunc.translationAut_derivation`, `RatFunc.wronskian_comp_translationAut`, `RatFunc.wronskian_comp_translationAut_of_eq_C`)**: for every $b \in K$, the translation automorphism $X \mapsto X + b$ commutes with `RatFunc.derivation K` and therefore preserves Wronskians (and constant Wronskians).
2. **Differential covariance of the Laurent polynomial embedding (`RatFunc.derivation_laurentPolyAlgHom`, `RatFunc.wronskian_comp_laurentPolyAlgHom`)**: the canonical $K$-algebra embedding `PaperLib.RatFunc.laurentPolyAlgHom K : K[T; T⁻¹] →ₐ[K] K(X)` intertwines `LaurentPolynomial.derivative' K` with `RatFunc.derivation K` and preserves Wronskians.
3. **Order at infinity and bounded-at-infinity obstruction (`RatFunc.inftyOrder`, `RatFunc.inftyOrder_wronskian_add_choose_le`, `RatFunc.wronskian_ne_C_of_natDegree_le`, `RatFunc.wronskian_ne_C_of_natDegree_le_of_linearIndependent`)**: the $\mathrm{WithBot}\,\mathbb{Z}$-valued order at $\infty$ satisfies $\mathrm{inftyOrder}(W(f)) + \binom{n}{2} \le \sum_{j=0}^{n-1} \mathrm{inftyOrder}(f_j)$. Consequently, for $n \ge 2$, any $n$-tuple of rational functions bounded at $\infty$ ($\deg f_j.\mathrm{num} \le \deg f_j.\mathrm{denom}$) cannot have a nonzero constant Wronskian, and in characteristic zero no linearly independent tuple bounded at $\infty$ can have any constant Wronskian $C(c)$ ($c \in K$).
4. **Constructive multi-pole constant-Wronskian families (`RatFunc.exists_wronskian_eq_one_two_poles`)**: over any characteristic-zero field $K$ and for every $n \ge 2$, an explicit $K$-linearly independent $n$-tuple $p_0, \dots, p_{n-1} \in K(X)$ whose denominators all vanish at both $0$ and $1$ and whose Wronskian equals $1$.
5. **Explicit witnesses (`RatFunc.wronskian_two_poles_counterexample_pair`, `RatFunc.wronskian_proper_pair_rat`, `RatFunc.wronskian_proper_pair_zmod2`)**: explicit $n = 2$ two-pole constant-Wronskian pair $f_1 = X^2 - X - 1 + X^{-1}$, $f_2 = -X^2 + X + 1 + (X - 1)^{-1}$ with $W(f_1, f_2) = C(-6)$, proper rational function witness over $\mathbb{Q}$, and characteristic-$2$ sharpness witness over $\mathbb{F}_2$.

**Main declarations**

- `RatFunc.translationAut_C`, `RatFunc.translationAut_derivation`, `RatFunc.wronskian_comp_translationAut`, `RatFunc.wronskian_comp_translationAut_of_eq_C`: translation covariance of `RatFunc.derivation` and Wronskians.
- `RatFunc.derivation_laurentPolyAlgHom`, `RatFunc.wronskian_comp_laurentPolyAlgHom`: differential and Wronskian covariance of the canonical Laurent polynomial embedding `PaperLib.RatFunc.laurentPolyAlgHom`.
- `RatFunc.inftyOrder`, `RatFunc.inftyOrder_def`, `RatFunc.inftyOrder_zero`, `RatFunc.inftyOrder_eq_bot_iff`, `RatFunc.inftyOrder_of_ne_zero`, `RatFunc.inftyOrder_C`, `RatFunc.inftyOrder_one`, `RatFunc.inftyOrder_X`, `RatFunc.inftyOrder_neg`, `RatFunc.inftyOrder_div`, `RatFunc.inftyOrder_add_le`, `RatFunc.inftyOrder_mul`, `RatFunc.inftyOrder_mul_le`, `RatFunc.inftyOrder_derivation_le`, `RatFunc.inftyOrder_iterate_derivation_le`, `RatFunc.inftyOrder_wronskian_add_choose_le`: order at infinity and Wronskian degree bound.
- `RatFunc.wronskian_ne_C_of_natDegree_le`, `RatFunc.exists_C_eq_of_derivation_eq_zero`, `RatFunc.wronskian_ne_zero_iff`, `RatFunc.wronskian_ne_C_of_natDegree_le_of_linearIndependent`: impossibility of constant Wronskians for rational functions bounded at infinity.
- `RatFunc.exists_wronskian_eq_one_two_poles`: constructive existence of $K$-linearly independent $n$-tuples ($n \ge 2$) with poles at $0$ and $1$ and Wronskian $1$ in characteristic zero.
- `RatFunc.wronskian_two_poles_counterexample_pair`, `RatFunc.wronskian_proper_pair`, `RatFunc.wronskian_proper_pair_rat`, `RatFunc.wronskian_proper_pair_zmod2`: explicit $n = 2$ witnesses and sharpness examples.

**Literature-linked results**

- *theorem, exact match* — Covariance of rational-function Wronskians under translations X ↦ X + b and the Laurent polynomial embedding K[T, T^{-1}] ↪ K(X), together with the classical criterion W(f) ≠ 0 iff f is K-linearly independent in characteristic zero. (6 declarations; Kolchin 2012)
- *theorem, close match* — Order-at-infinity inequality inftyOrder(W(f)) + C(n, 2) ≤ ∑ inftyOrder(f_j), ruling out constant Wronskians for n ≥ 2 linearly independent rational functions bounded at ∞, contrasted with explicit two-pole tuples having Wronskian 1. (6 declarations; van der Put & Singer 2003)

**Sources**: [Kolchin 2012](https://openalex.org/W1980662086), *Differential Algebra and Algebraic Groups*; [Kaplansky 1957](https://openalex.org/W1591455171), *An introduction to differential algebra*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*


