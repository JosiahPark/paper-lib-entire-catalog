# Arithmetic Hypergeometric

Area `PaperLib.GroupTheory.ArithmeticHypergeometric` of DeepMind's PaperLib: 10 modules, 408 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 53 | Sign-Reciprocal Polynomials, Companion Inversion Duality, and Form-Arithmetic Subgroups |
| `HeckeDichotomy` | 77 | The Arithmetic–Thin Dichotomy in Rank-Two Symplectic Hypergeometric Groups |
| `HeisenbergTransvections` | 32 | Pair-Transvections, Symplectic Basis Completion, and Heisenberg Parabolic Bridges |
| `InvariantForm` | 23 | Levelt Rigidity and the Beukers–Heckman Symplectic–Orthogonal Dichotomy |
| `OrthogonalQuintic` | 55 | Definite Orthogonal Arithmeticity and Quintic Mirror Symplectic Polarization |
| `OrthogonalTransvections` | 9 | Orthogonal Symplectic Transvections and Finite-Index Arithmeticity Criterion |
| `SymplecticCongruence` | 8 | Symplectic Congruence Subgroups, Tits–Mennicke Finite Index, and Rational Conjugation Transfer |
| `SymplecticElementary` | 77 | Elementary Symplectic Root Subgroups, Transvection Powers, and Block Embeddings |
| `TransvectionArithmeticity` | 6 | Symplectic Transvection Arithmeticity and the Singh–Venkataramana Theorems |
| `ZariskiDensity` | 68 | Polynomial Primitivity, Scalar-Shift Conjugacy, and Zariski Density of Hypergeometric Groups |

### Sign-Reciprocal Polynomials, Companion Inversion Duality, and Form-Arithmetic Subgroups

`PaperLib.GroupTheory.ArithmeticHypergeometric.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/Defs.lean) · 53 public theorems · 3 definitions · 755 lines

This module establishes the polynomial, matrix, and group-theoretic foundations for arithmetic hypergeometric monodromy groups:

- **Sign-reciprocal polynomials** (`Polynomial.IsSignReciprocal`): a polynomial $p \in R[X]$ is $\varepsilon$-reciprocal of formal degree $n$ when $\deg p \le n$ and its degree-$n$ reflection satisfies $p.\mathrm{reflect}(n) = \varepsilon \, p$. We establish its coefficient symmetry, closure under ring maps and polynomial products, leading-coefficient unit and involution laws, root/divisibility obstructions at $\pm 1$, the parity-and-sign rigidity theorem `Polynomial.IsSignReciprocal.eq_one_and_even_of_isCoprime` for coprime polynomials sharing the same sign $\varepsilon$ over fields of characteristic $\ne 2$, canonical sign-reciprocal families ($X^m - 1$, $(X - 1)^n$, $(X + 1)^n$, and cyclotomic polynomials $\Phi_m$ for $m \ge 2$), and concrete positive and negative separation witnesses over $\mathbb{Z}$.
- **Reversal conjugacy of inverse companion matrices**: over any commutative ring $R$, conjugating the explicit inverse companion matrix `Matrix.companionInv d p u` by the order-reversing permutation `Fin.rev` yields `Matrix.companion (d + 1) (C (↑u⁻¹ : R) * p.reflect (d + 1))` (`Matrix.submatrix_companionInv_rev`). Consequently, `(companionInv d p u).charpoly` equals $u^{-1} p.\mathrm{reflect}(d + 1)$ (`Matrix.charpoly_companionInv`) and coincides with $p$ if and only if $p$ is sign-reciprocal of degree $d + 1$ with sign $p(0)$ (`Matrix.charpoly_companionInv_eq_self_iff_isSignReciprocal`).
- **Bilinear form-isometry subgroups and relative form-arithmeticity**: for any Gram matrix $Q \in M_\alpha(R)$, `Matrix.GeneralLinearGroup.formIsometrySubgroup Q` cuts out the subgroup of `GL α R` preserving $Q$ (`gᵀ * Q * g = Q`), bridging to `Matrix.isometryMatrices`, `TauCeti.GLOrthogonal`, `TauCeti.GLSymplecticFin`, `Matrix.SpecialLinearGroup.toGL.range` in symplectic rank $2$, and `Matrix.specialIsometryGroup`. For $Q \in M_\alpha(\mathbb{Z})$, `Matrix.GeneralLinearGroup.IsFormArithmetic Q Γ` expresses that $\Gamma \le \mathrm{Aut}(Q)$ has finite index in $\mathrm{Aut}(Q)$, characterized via commensurability and bridged on `Fin 2` at `TauCeti.JFin 1 ℤ` to `Matrix.GeneralLinearGroup.IsArithmeticSubgroup`, with positive and negative witnesses on `GL (Fin 2) ℤ`.

**Main declarations**

- `Polynomial.IsSignReciprocal`, `Polynomial.isSignReciprocal_iff_coeff`, `Polynomial.IsSignReciprocal.map`, `Polynomial.IsSignReciprocal.mul`: sign-reciprocal polynomial predicate, coefficient symmetry, functoriality, and multiplicativity.
- `Polynomial.IsSignReciprocal.coeff_zero_eq`, `Polynomial.IsSignReciprocal.mul_self_eq_one`, `Polynomial.IsSignReciprocal.isUnit_coeff_zero`, `Polynomial.IsSignReciprocal.eval_one`, `Polynomial.IsSignReciprocal.eval_neg_one`, `Polynomial.IsSignReciprocal.isRoot_one_of_neg_one`, `Polynomial.dvd_of_isSignReciprocal_neg_one`, `Polynomial.IsSignReciprocal.isRoot_neg_one_of_odd`, `Polynomial.dvd_of_isSignReciprocal_one_of_odd`, `Polynomial.IsSignReciprocal.eq_one_and_even_of_isCoprime`: constant-term and sign consequences, evaluation symmetries at $\pm 1$, linear factor obstructions, and the coprime parity-and-sign rigidity theorem.
- `Polynomial.isSignReciprocal_X_pow_sub_one`, `Polynomial.isSignReciprocal_X_sub_one_pow`, `Polynomial.isSignReciprocal_X_add_one_pow`, `Polynomial.isSignReciprocal_cyclotomic`, `Polynomial.isSignReciprocal_X_sq_add_two_mul_X_add_one`, `Polynomial.not_isSignReciprocal_X_sq_add_X_add_two`: canonical sign-reciprocal polynomial families and integer separation witnesses.
- `Matrix.submatrix_companionInv_rev`, `Matrix.permutationGL_revPerm_inv_mul_companionGL_inv_mul`, `Matrix.charpoly_companionInv`, `Matrix.charpoly_companionInv_eq_self_iff_isSignReciprocal`: `Fin.rev` similarity between `Matrix.companionInv` and the reflected companion matrix, inverse companion characteristic polynomial, and sign-reciprocity equivalence.
- `Matrix.GeneralLinearGroup.formIsometrySubgroup`, `Matrix.GeneralLinearGroup.inv_transpose_mul_eq_mul_of_mem_formIsometrySubgroup`, `Matrix.GeneralLinearGroup.transpose_mul_eq_mul_inv_of_mem_formIsometrySubgroup`, `Matrix.GeneralLinearGroup.formIsometrySubgroup_conj`, `Matrix.GeneralLinearGroup.formIsometrySubgroup_one_eq_GLOrthogonal`, `Matrix.GeneralLinearGroup.formIsometrySubgroup_JFin_eq_GLSymplecticFin`, `Matrix.GeneralLinearGroup.formIsometrySubgroup_JFin_one_eq_range_toGL`, `Matrix.GeneralLinearGroup.comap_toGL_formIsometrySubgroup_eq_specialIsometryGroup`: bilinear form-isometry subgroup in `GL α R`, contragredient intertwining identities, congruence conjugation law, and bridges to orthogonal, symplectic, and special isometry groups.
- `Matrix.GeneralLinearGroup.IsFormArithmetic`, `Matrix.GeneralLinearGroup.isFormArithmetic_iff_commensurable`, `Matrix.GeneralLinearGroup.isFormArithmetic_self`, `Matrix.GeneralLinearGroup.IsFormArithmetic.neg`, `Matrix.GeneralLinearGroup.IsFormArithmetic.comap_conj`, `Matrix.GeneralLinearGroup.isFormArithmetic_JFin_one_iff_isArithmeticSubgroup`, `Matrix.GeneralLinearGroup.isFormArithmetic_JFin_one_formIsometrySubgroup`, `Matrix.GeneralLinearGroup.not_isFormArithmetic_JFin_one_bot`: relative form-arithmeticity in `GL α ℤ`, permanence properties, rank-2 symplectic bridge to `IsArithmeticSubgroup`, and `[Nontrivial]` separation witnesses.

**Sources**: [Beukers & Heckman 1989](https://doi.org/10.1007/bf01393900), *Monodromy for the hypergeometric function _nF_{n-1}*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Singh & Venkataramana 2014](https://doi.org/10.1215/00127094-2410655), *Arithmeticity of certain symplectic hypergeometric groups*


### The Arithmetic–Thin Dichotomy in Rank-Two Symplectic Hypergeometric Groups

`PaperLib.GroupTheory.ArithmeticHypergeometric.HeckeDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/HeckeDichotomy.lean) · 77 public theorems · 15 definitions · 1,009 lines

Sharp arithmetic–thin dichotomy for $\mathcal{H}_2\bigl((X - 1)^2, X^2 + (k - 2) X + 1\bigr) \le \mathrm{GL}_2(\mathbb{Z})$ ($k \in \mathbb{Z}$) via $\Gamma_k = \langle U_1, L_k \rangle \le \mathrm{SL}_2(\mathbb{Z})$: universal rank-two symplectic preservation over commutative rings, rational coprimality ($k \ne 0$) and unimodular Hecke conjugacy ($P^{-1} C_2(f)^{-1} P = U_1$, $P^{-1} h_1(f, g_k) P = L_k$, $\Gamma_{-k} = \Gamma_k$), congruence subgroup identifications $\Gamma_{\pm 1} = \mathrm{SL}_2(\mathbb{Z})$, $\Gamma_{\pm 2} = \Gamma_0(2)$, and $\Gamma_{\pm m} = \Gamma_1(m)$ ($m \in \{3, 4\}$), free-group ping-pong ($\lvert k \rvert \ge 4$), strict angular cone-gap thinness ($\lvert k \rvert \ge 5$), and the four-way equivalence `Matrix.heckeHypergeometricGroup_dichotomy_tfae` ($k \ne 0$) with witnesses at $k = 1, 5$.

**Main declarations**

- `Matrix.hypergeometricGroup_le_formIsometrySubgroup_JFin_one`, `Matrix.heckeCuspPoly`, `Matrix.heckeParamPoly`, `Matrix.heckeHypergeometricGroup`, `Matrix.SpecialLinearGroup.heckeLowerGen`, `Matrix.SpecialLinearGroup.heckeParabolicSubgroup`, `Matrix.SpecialLinearGroup.heckeConjSL`, `Matrix.heckeHypergeometricMulEquiv`.
- `Matrix.SpecialLinearGroup.heckeParabolicSubgroup_one`, `Matrix.SpecialLinearGroup.heckeParabolicSubgroup_two`, `Matrix.SpecialLinearGroup.heckeParabolicSubgroup_three`, `Matrix.SpecialLinearGroup.heckeParabolicSubgroup_four`, `Matrix.SpecialLinearGroup.isCongruenceSubgroup_heckeParabolic_of_abs_le_four`.
- `Matrix.SpecialLinearGroup.injective_freeGroup_lift_hecke`, `Matrix.SpecialLinearGroup.freeGroupBoolMulEquivHeckeParabolicSubgroup`, `Matrix.SpecialLinearGroup.heckeConeA`, `Matrix.SpecialLinearGroup.heckeConeB`, `Matrix.SpecialLinearGroup.heckeConeGap`, `Matrix.SpecialLinearGroup.heckeGapMatrix`, `Matrix.SpecialLinearGroup.mulVec_mem_heckeConeA_union_heckeConeB`, `Matrix.SpecialLinearGroup.heckeGapMatrix_pow_mulVec_mem_heckeConeGap`, `Matrix.SpecialLinearGroup.not_finiteIndex_heckeParabolicSubgroup`.
- `Matrix.heckeHypergeometricGroup_dichotomy_tfae`, `Matrix.isFormArithmetic_heckeHypergeometricGroup_iff_abs_le_four`, `Matrix.isArithmeticSubgroup_heckeHypergeometricGroup_iff_abs_le_four`, `Matrix.isCongruenceSubgroup_heckeParabolicSubgroup_iff_abs_le_four`.

**Sources**: [Beukers & Heckman 1989](https://doi.org/10.1007/bf01393900), *Monodromy for the hypergeometric function _nF_{n-1}*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Singh & Venkataramana 2014](https://doi.org/10.1215/00127094-2410655), *Arithmeticity of certain symplectic hypergeometric groups*; [Brav & Thomas 2014](https://doi.org/10.1112/s0010437x13007550), *Thin monodromy in Sp(4)*


### Pair-Transvections, Symplectic Basis Completion, and Heisenberg Parabolic Bridges

`PaperLib.GroupTheory.ArithmeticHypergeometric.HeisenbergTransvections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/HeisenbergTransvections.lean) · 32 public theorems · 1 definitions · 638 lines

Under standard Lean axioms, infrastructure on top of `SymplecticCongruence` and `ZariskiDensity` for isotropic-plane pair-transvections in the Heisenberg unipotent radical $U(e_0)$, symplectic basis completion over arbitrary fields, isotropic-pair transitivity of $\mathrm{Sp}(Q)$, and transport of level-$N$ opposite Heisenberg parabolic subgroups along rational symplectic congruences.

**Main declarations**

- **Alternating-form & pair-transvection API**: `Matrix.dotProduct_mulVec_self_of_isAlt`, `Matrix.dotProduct_mulVec_antisymm_of_isAlt`, `Matrix.dotProduct_mulVec_eq_zero_symm_of_isAlt`, `Matrix.formTransvectionGL_zpow`, `Matrix.formPairTransv` (`_def`, `_zero_right`, `_zero_left`, `_zero_mid`, `_mem_formIsometrySubgroup`, `coe_formPairTransv`, `_mulVec`, `_comm`, `_smul_left`, `_smul_right`, `_mul_same_left`, `_add`, `_inv`, `_zpow`), `Matrix.conj_formPairTransv_of_mem_formIsometrySubgroup`, `Matrix.commute_formPairTransv_formTransvectionGL`, `Matrix.commutator_formPairTransv_mul_same_left`, `Matrix.commutator_formTransvectionGL_formPairTransv_mul`.
- **Symplectic basis completion & isotropic-pair transitivity**: `Matrix.exists_gl_symplecticBasis_pair`, `Matrix.exists_gl_symplecticBasis_isotropic_pair`, `Matrix.mul_inv_mem_formIsometrySubgroup_of_congr`, `Matrix.exists_mem_formIsometrySubgroup_mulVec_pair`.
- **Opposite Heisenberg parabolic bridges**: `Matrix.dotProduct_mulVec_single_eq_zero_of_congr_JFin`, `Matrix.JFin_inlIdx_inlIdx`, `Matrix.JFin_inrIdx_inrIdx`, `Matrix.JFin_inlIdx_inrIdx`, `Matrix.posHeisenbergPowerSubgroup_le_comap_of_mem`, `Matrix.negHeisenbergPowerSubgroup_le_comap_of_mem`.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Singh & Venkataramana 2014](https://doi.org/10.1215/00127094-2410655), *Arithmeticity of certain symplectic hypergeometric groups*


### Levelt Rigidity and the Beukers–Heckman Symplectic–Orthogonal Dichotomy

`PaperLib.GroupTheory.ArithmeticHypergeometric.InvariantForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/InvariantForm.lean) · 23 public theorems · 2 definitions · 928 lines

Joint centralizer rigidity, Levelt conjugacy rigidity, invariant bilinear form existence and projective uniqueness, and the symplectic–orthogonal sign dichotomy with integral polarization for hypergeometric monodromy groups $\mathcal{H}_{d+1}(f, g) \le \mathrm{GL}_{d+1}(R)$.

**Main declarations**

- `Matrix.eq_last_smul_one_of_commute_companion`, `Matrix.existsUnique_smul_one_of_commute_companion`
- `Matrix.leveltObservabilityMatrix`, `Matrix.leveltObservabilityMatrix_apply`, `Matrix.leveltObservabilityMatrix_mulVec`, `Matrix.ne_zero_and_isUnit_leveltObservabilityMatrix`, `Matrix.leveltObservabilityGL`, `Matrix.existsUnique_conj_companion_of_sub_eq_vecMulVec`
- `Matrix.hypergeometricGroup_le_formIsometrySubgroup_iff`, `Matrix.isUnit_of_hypergeometricGroup_le_formIsometrySubgroup`, `Matrix.det_ne_zero_of_hypergeometricGroup_le_formIsometrySubgroup`, `Matrix.existsUnique_smul_of_hypergeometricGroup_le_formIsometrySubgroup`, `Matrix.exists_ne_zero_hypergeometricGroup_le_formIsometrySubgroup_iff`
- `Matrix.coeff_zero_eq_or_eq_neg_of_hypergeometricGroup_le_formIsometrySubgroup`, `Matrix.coeff_zero_eq_one_or_neg_one_of_hypergeometricGroup_le_formIsometrySubgroup`, `Matrix.transpose_eq_neg_of_hypergeometricGroup_le_formIsometrySubgroup`, `Matrix.alternating_and_even_of_hypergeometricGroup_le_formIsometrySubgroup`, `Matrix.transpose_eq_self_of_hypergeometricGroup_le_formIsometrySubgroup`, `Matrix.isUnit_coeff_zero_of_monic_of_isSignReciprocal`, `Matrix.exists_int_form_of_isCoprime_rat_of_isSignReciprocal`
- `Matrix.exists_ne_zero_invariant_form_quinticMirror_rat`, `Matrix.not_exists_ne_zero_invariant_form_nonReciprocal_rat`

**Sources**: [Beukers & Heckman 1989](https://doi.org/10.1007/bf01393900), *Monodromy for the hypergeometric function _nF_{n-1}*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Levelt 1961](https://doi.org/10.1016/s1385-7258(61)50037-6), *Hypergeometric functions. I*


### Definite Orthogonal Arithmeticity and Quintic Mirror Symplectic Polarization

`PaperLib.GroupTheory.ArithmeticHypergeometric.OrthogonalQuintic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/OrthogonalQuintic.lean) · 55 public theorems · 7 definitions · 874 lines

Finiteness, automatic form-arithmeticity, and Minkowski torsion divisibility for definite integral orthogonal groups; the rank-`2` hexagonal reflection hypergeometric witness; and the unimodular symplectic polarization, Darboux isomorphism to `Sp_4(ℤ)`, and mod-`5` cyclic collapse of the Dwork quintic mirror fourfold monodromy group:

- **Definite integral quadratic forms**: on finite `α`, `Q : Matrix α α ℤ` is positive definite iff `Q.map (Int.cast : ℤ → ℝ)` is (`Matrix.posDef_map_intCast_real_iff`); when `Q.PosDef`, every `Matrix.quadraticSublevelSet Q C` is finite (`Matrix.PosDef.finite_quadraticSublevelSet`, separated by `Matrix.infinite_quadraticSublevelSet_JFin_one_zero`), `formIsometrySubgroup Q` is finite, and every `Γ ≤ formIsometrySubgroup Q` is finite, form-arithmetic, and has cardinality dividing `Nat.card (GL α (ZMod m))` for `m ≥ 3`.
- **Hexagonal witness**: for `f = Polynomial.cyclotomic 3 ℤ` and `g = X ^ 2 - 1`, `(f, g)` is coprime over `ℚ` with opposite reciprocity signs (`±1`), preserving `Matrix.hexagonalCartanForm = CartanMatrix.A 2`; `leveltOne` is a reflection of determinant `-1`, and `hypergeometricGroup 1 f g` is the `A_2` Weyl group of order `6` (index `2` in `formIsometrySubgroup hexagonalCartanForm` of order `12`), form-arithmetic yet non-arithmetic.
- **Quintic mirror polarization**: for `f = (X - 1 : ℤ[X]) ^ 4` and `g = cyclotomic 5 ℤ`, `hypergeometricGroup 3 f g` preserves `Matrix.quinticMirrorForm` (unique up to `ℚ`-scalars), `Matrix.quinticDarbouxGL⁻¹` conjugates `formIsometrySubgroup quinticMirrorForm` onto `TauCeti.GLSymplecticFin 2 ℤ`, and mod `5` `hypergeometricGroup 3 f g` is cyclic of order `5`.

**Main declarations**

- `Matrix.posDef_map_intCast_real_iff`, `Matrix.quadraticSublevelSet`, `Matrix.PosDef.finite_quadraticSublevelSet`, `Matrix.infinite_quadraticSublevelSet_JFin_one_zero`, `Matrix.PosDef.finite_formIsometrySubgroup`, `Matrix.PosDef.finite_of_le_formIsometrySubgroup`, `Matrix.PosDef.isFormArithmetic_of_le_formIsometrySubgroup`, `Matrix.PosDef.card_dvd_card_zmod_of_le_formIsometrySubgroup`.
- `Matrix.hexagonalCartanForm`, `Matrix.hexagonalCartanForm_eq_cartanMatrix_A_two`, `Matrix.posDef_hexagonalCartanForm`, `Matrix.isCoprime_hexagonal_rat`, `Matrix.hypergeometricGroup_hexagonal_le_formIsometrySubgroup`, `Matrix.coe_leveltOne_hexagonal`, `Matrix.det_leveltOne_hexagonal`, `Matrix.leveltOne_hexagonal_sq`, `Matrix.finite_hypergeometricGroup_hexagonal`, `Matrix.isFormArithmetic_hypergeometricGroup_hexagonal`, `Matrix.natCard_formIsometrySubgroup_hexagonalCartanForm`, `Matrix.natCard_hypergeometricGroup_hexagonal`, `Matrix.index_hypergeometricGroup_hexagonal_subgroupOf`, `Matrix.neg_one_notMem_hypergeometricGroup_hexagonal`, `Matrix.not_isArithmeticSubgroup_hypergeometricGroup_hexagonal`.
- `Matrix.quinticMirrorForm`, `Matrix.quinticDarbouxGL`, `Matrix.quinticMirrorFormIsometryMulEquiv`, `Matrix.hypergeometricGroup_quinticMirror_le_formIsometrySubgroup`, `Matrix.existsUnique_quinticMirrorForm_rat`, `Matrix.transpose_quinticDarbouxGL_mul_quinticMirrorForm_mul`, `Matrix.map_conj_quinticDarbouxGL_inv_formIsometrySubgroup`, `Matrix.map_conj_quinticDarbouxGL_inv_hypergeometricGroup_quinticMirror_le`, `Matrix.coe_leveltOne_quinticMirror`, `Matrix.leveltOne_quinticMirror_mem_principalCongruenceSubgroupZMod`, `Matrix.map_zmod_five_leveltOne_quinticMirror`, `Matrix.map_zmod_five_companionGL_quinticMirror_eq`, `Matrix.map_zmod_five_hypergeometricGroup_quinticMirror_eq_zpowers`, `Matrix.isCyclic_map_zmod_five_hypergeometricGroup_quinticMirror`, `Matrix.orderOf_map_zmod_five_companionGL_cyclotomic_five`, `Matrix.natCard_map_zmod_five_hypergeometricGroup_quinticMirror`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Beukers & Heckman 1989](https://doi.org/10.1007/bf01393900), *Monodromy for the hypergeometric function _nF_{n-1}*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Brav & Thomas 2014](https://doi.org/10.1112/s0010437x13007550), *Thin monodromy in Sp(4)*; [Singh & Venkataramana 2014](https://doi.org/10.1215/00127094-2410655), *Arithmeticity of certain symplectic hypergeometric groups*; [Fuchs, Meiri & Sarnak 2014](https://doi.org/10.4171/jems/471), *Hyperbolic monodromy groups for the hypergeometric equation and Cartan involutions*


### Orthogonal Symplectic Transvections and Finite-Index Arithmeticity Criterion

`PaperLib.GroupTheory.ArithmeticHypergeometric.OrthogonalTransvections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/OrthogonalTransvections.lean) · 9 public theorems · 2 definitions · 995 lines

This module develops the general commutator and commutation calculus for symplectic transvections along $\Omega$-orthogonal vectors, proves the Bajpai–Dona–Nitsche finite-index criterion for Zariski-dense subgroups of integral symplectic groups containing two transvections along linearly independent $\Omega$-orthogonal directions, and supplies non-vacuity and low-rank sharpness witnesses:

- **Parameterized transvection commutators and range**: `Matrix.commutator_formTransvectionGL_param`, `Matrix.commute_formTransvectionGL_of_orth`, and `Matrix.range_formTransvection_sub_one_mulVecLin`.
- **Two-transvection arithmeticity criterion (Bajpai–Dona–Nitsche, Lemma 1)**: `Matrix.isFormArithmetic_of_two_orthogonal_transvections`, `Matrix.exists_two_orthogonal_transvections_of_isFormArithmetic`, and `Matrix.isFormArithmetic_iff_exists_two_orthogonal_transvections`.
- **Non-vacuity and rank-one sharpness witnesses**: `Matrix.isZariskiDenseIn_formIsometrySubgroup_JFin_rat`, `Matrix.isFormArithmetic_JFin_two_two_orthogonal_transvections`, and `Matrix.not_exists_two_orthogonal_vectors_fin_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`commutator_formTransvectionGL_param`, `commute_formTransvectionGL_of_orth`, `range_formTransvection_sub_one_mulVecLin`, `isFormArithmetic_of_two_orthogonal_transvections`, `exists_two_orthogonal_transvections_of_isFormArithmetic`, `isFormArithmetic_iff_exists_two_orthogonal_transvections`, `isZariskiDenseIn_formIsometrySubgroup_JFin_rat`, `isFormArithmetic_JFin_two_two_orthogonal_transvections`, `not_exists_two_orthogonal_vectors_fin_two`

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Singh & Venkataramana 2014](https://doi.org/10.1215/00127094-2410655), *Arithmeticity of certain symplectic hypergeometric groups*; [Mennicke 1965](https://doi.org/10.1007/bf01360285), *Zur Theorie der Siegelschen Modulgruppe*; [Tits 1976](https://openalex.org/W774757406), *Systèmes générateurs de groupes de congruence*


### Symplectic Congruence Subgroups, Tits–Mennicke Finite Index, and Rational Conjugation Transfer

`PaperLib.GroupTheory.ArithmeticHypergeometric.SymplecticCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/SymplecticCongruence.lean) · 8 public theorems · 3 definitions · 1,278 lines

This module proves the Tits (1976) / Mennicke (1965) finite-index theorem for elementary symplectic root subgroups in $\mathrm{Sp}_{2m}(\mathbb{Z})$ (`TauCeti.GLSymplecticFin m ℤ`) for all ranks $m \ge 2$ and levels $N \ge 1$, together with the opposite Heisenberg parabolic radical finite-index criterion and rational symplectic conjugation transfer to relative form-arithmeticity `Matrix.GeneralLinearGroup.IsFormArithmetic`.

**Main declarations**

- `TauCeti.GLSymplecticFin.finiteIndex_transvectionPowerSubgroup`, `TauCeti.GLSymplecticFin.finiteIndex_elementarySymplecticSubgroup`, `TauCeti.GLSymplecticFin.not_finiteIndex_elementarySymplecticSubgroup_zero`: finite index of $T_{2m}(M)$ and $E_{2m}(N)$ ($m \ge 2$, $M, N \ge 1$) and sharpness at $N = 0$.
- `TauCeti.GLSymplecticFin.posHeisenbergPowerSubgroup`, `TauCeti.GLSymplecticFin.negHeisenbergPowerSubgroup`, `TauCeti.GLSymplecticFin.elementarySymplecticSubgroup_le_sup_heisenbergPowerSubgroup`, `TauCeti.GLSymplecticFin.finiteIndex_sup_heisenbergPowerSubgroup`: opposite Heisenberg parabolic radical subgroups at level $N$ and finite index of their join.
- `Matrix.GeneralLinearGroup.isFormArithmetic_of_rat_conj_finiteIndex`: rational symplectic conjugation transfer of finite index to `IsFormArithmetic Q Γ`.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Bass, Milnor & Serre 1967](https://doi.org/10.1007/bf02684586), *Solution of the congruence subgroup problem for SL_n (n >= 3) and Sp_{2n} (n >= 2)*; [Mennicke 1965](https://doi.org/10.1007/bf01360285), *Zur Theorie der Siegelschen Modulgruppe*; [Tits 1976](https://openalex.org/W774757406), *Systèmes générateurs de groupes de congruence*; [Singh & Venkataramana 2014](https://doi.org/10.1215/00127094-2410655), *Arithmeticity of certain symplectic hypergeometric groups*


### Elementary Symplectic Root Subgroups, Transvection Powers, and Block Embeddings

`PaperLib.GroupTheory.ArithmeticHypergeometric.SymplecticElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/SymplecticElementary.lean) · 77 public theorems · 16 definitions · 1,102 lines

This module defines the level-$N$ elementary symplectic root subgroup $E_{2m}(N)$, the normal transvection-power subgroup $T_{2m}(M)$, and the principal congruence subgroup $\Gamma_{2m}(M)$ of $\mathrm{Sp}_{2m}(\mathbb{Z})$ (`TauCeti.GLSymplecticFin m ℤ`), proves the two-sided level inclusions $E_{2m}(M) \le T_{2m}(M)$ and $T_{2m}(2 N^2) \le E_{2m}(N)$ ($m \ge 2$) via orthogonal rank-two unipotent operators, and constructs the canonical symplectic block embeddings `TauCeti.GLSymplecticFin.embedFin` and `TauCeti.GLSymplecticFin.embedH`.

**Main declarations**

- `TauCeti.GLSymplecticFin.elementarySymplecticSubgroup`, `TauCeti.GLSymplecticFin.transvectionPowerSubgroup`, `TauCeti.GLSymplecticFin.symplecticCongruenceSubgroup`: level-$N$ elementary root-power, normal transvection-power, and principal congruence subgroups.
- `TauCeti.GLSymplecticFin.elementarySymplecticSubgroup_le_transvectionPowerSubgroup`, `TauCeti.GLSymplecticFin.transvectionPowerSubgroup_le_elementarySymplecticSubgroup`: level inclusions $E_{2m}(M) \le T_{2m}(M)$ and $T_{2m}(2 N^2) \le E_{2m}(N)$ ($m \ge 2$).
- `TauCeti.GLSymplecticFin.embedFin`, `TauCeti.GLSymplecticFin.coe_embedFin_apply_inl_inl`, `TauCeti.GLSymplecticFin.embedH`: canonical symplectic block embeddings.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Bass, Milnor & Serre 1967](https://doi.org/10.1007/bf02684586), *Solution of the congruence subgroup problem for SL_n (n >= 3) and Sp_{2n} (n >= 2)*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Mennicke 1965](https://doi.org/10.1007/bf01360285), *Zur Theorie der Siegelschen Modulgruppe*; [Tits 1976](https://openalex.org/W774757406), *Systèmes générateurs de groupes de congruence*


### Symplectic Transvection Arithmeticity and the Singh–Venkataramana Theorems

`PaperLib.GroupTheory.ArithmeticHypergeometric.TransvectionArithmeticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/TransvectionArithmeticity.lean) · 6 public theorems · 1 definitions · 1,279 lines

Pure-formalization under standard Lean axioms of Singh–Venkataramana (2014) on top of `HeisenbergTransvections`, `SymplecticCongruence`, `ZariskiDensity`, `HeckeDichotomy`, and `InvariantForm`:

- **Singh–Venkataramana Theorem 1.2**: `Matrix.isFormArithmetic_of_three_transvections_and_unipotent_radical` — three symplectic transvections generating a nontrivial element of the Heisenberg radical $N_W$ inside a Zariski-dense integral symplectic subgroup force relative form-arithmeticity.
- **Singh–Venkataramana Proposition 1**: `Matrix.isFormArithmetic_hypergeometricGroup_of_transvection_witness` — general even-degree arithmeticity from an explicit group element witness $\gamma$ with $|(\gamma v)_d| \in \{1, 2\}$ and linearly independent $v, \gamma v, \gamma^{-1} v$.
- **Singh–Venkataramana Lemma 4.2, Theorem 1.1, and degree-$4$ witness**: `Matrix.exists_pow_witness_of_isSignReciprocal`, `Matrix.isFormArithmetic_hypergeometricGroup_of_leadingCoeff_sub_le_two`, and `Matrix.exists_isFormArithmetic_hypergeometricGroup_phi3sq_phi4sq`.

**Public declarations** (extracted from source; the module docstring lists none)

`isFormArithmetic_of_three_transvections_and_unipotent_radical`, `isFormArithmetic_hypergeometricGroup_of_transvection_witness`, `exists_pow_witness_of_isSignReciprocal`, `isFormArithmetic_hypergeometricGroup_of_leadingCoeff_sub_le_two`, `exists_isFormArithmetic_hypergeometricGroup_phi3sq_phi4sq`

**Sources**: [Beukers & Heckman 1989](https://doi.org/10.1007/bf01393900), *Monodromy for the hypergeometric function _nF_{n-1}*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Singh & Venkataramana 2014](https://doi.org/10.1215/00127094-2410655), *Arithmeticity of certain symplectic hypergeometric groups*


### Polynomial Primitivity, Scalar-Shift Conjugacy, and Zariski Density of Hypergeometric Groups

`PaperLib.GroupTheory.ArithmeticHypergeometric.ZariskiDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ArithmeticHypergeometric/ZariskiDensity.lean) · 68 public theorems · 17 definitions · 1,449 lines

Polynomial primitivity, diagonal scalar-shift conjugation, matrix Zariski closure for bilinear form-isometry groups, and **Beukers–Heckman Theorem 6.5** under standard Lean axioms: every primitive symplectic hypergeometric monodromy group over a characteristic-zero field is Zariski-dense in its ambient symplectic group.

**Main declarations**

- Primitivity: `Polynomial.IsPrimitivePair`, `Polynomial.exists_comp_X_pow_iff_coeff_eq_zero`, `Polynomial.isPrimitivePair_iff_exists_coeff_ne_zero`.
- Scalar shift: `Matrix.scalarShiftDiag`, `Matrix.scalarShiftDiag_neg_one_conj_neg_companionGL`, `Matrix.isFormArithmetic_hypergeometricGroup_comp_neg_X_iff`.
- Zariski closure: `Matrix.IsZariskiDenseIn`, `Matrix.zariskiClosure`, `Matrix.GeneralLinearGroup.formZariskiClosure`, `Matrix.exists_mem_eval_ne_zero_of_isZariskiDenseIn`.
- Symplectic transvections: `Matrix.formTransvection`, `Matrix.formTransvectionGL`, `Matrix.exists_formTransvectionGL_eq_leveltOne`, `Matrix.GeneralLinearGroup.formTransvectionGL_mem_formZariskiClosure_of_ne_zero`.
- Beukers–Heckman Theorem 6.5: `Matrix.commutator_formTransvectionGL_eq`, `Matrix.formZariskiClosure_hypergeometricGroup_eq_formIsometrySubgroup`, `Matrix.isZariskiDenseIn_formIsometrySubgroup_of_isPrimitivePair`, `Matrix.isZariskiDenseIn_formIsometrySubgroup_rat_of_int`.

**Sources**: [Beukers & Heckman 1989](https://doi.org/10.1007/bf01393900), *Monodromy for the hypergeometric function _nF_{n-1}*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*


