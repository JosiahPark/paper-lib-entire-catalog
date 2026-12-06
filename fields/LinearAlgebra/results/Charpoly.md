# Charpoly

Area `PaperLib.LinearAlgebra.Charpoly` of DeepMind's PaperLib: 20 modules, 696 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebraic` | 43 | Algebraic Rescaling, Resultant Spectral Mapping, Exact Sequences, and Minimal-Polynomial Radicals |
| `Anticommuting` | 59 | Anticommuting Endomorphisms, Characteristic-Polynomial Parity, and Odd-Rank Obstructions |
| `Cyclic` | 73 | Prescribed Minimal Polynomials, Companion Coordinates, and Cyclic Similarity |
| `Exact` | 23 | Exact-Sequence Multiplicativity, Direct-Sum Products, and Exterior-Power Trace Expansions |
| `ExteriorPower` | 19 | Triangularization and Characteristic Polynomials of Exterior Powers |
| `FaddeevLeVerrier` | 54 | Faddeev–Le Verrier Resolvent Operators, Jacobi's Derivative Formula, and Polynomial Inverses |
| `Minpoly` | 46 | Radical Divisibility, Prime Divisors, Stabilization Multiplicities, and Squarefree Rigidity |
| `OrthogonalInvariant` | 62 | Invariant-Subspace Minimal Polynomials and Bilinearly Orthogonal Factorizations |
| `PlemeljSmithies` | 41 | Plemelj–Smithies Trace Matrices, Integral Determinant Identity, and Characteristic Polynomials |
| `PrincipalMinor` | 75 | Principal Minor Sums, Column-Substituted Minors, and Faddeev–Le Verrier Column Action |
| `RealFactorization` | 21 | Real and Real-Closed Characteristic-Polynomial Factorization and Invariant Planes |
| `RootProduct` | 3 | Ring-Homomorphism Transfer for Characteristic-Root Determinant Products |
| `RowConstant` | 39 | Row-Constant Matrices, Characteristic Polynomials, and Rank-One Power Iteration |
| `SpectrumPerturbation` | 32 | Simple-Spectrum Matrix Perturbations and Nonreal Spectral Maxima |
| `SylvesterResultant/Kronecker` | 9 | Universal Sylvester Resultant Formulas and Spectral Invariance for Kronecker Matrices |
| `SylvesterResultant/Operator` | 41 | Tensor-Product Endomorphisms, Sylvester Operators, and Integral Separation Witnesses |
| `SylvesterResultant/Perturbation` | 7 | Nilpotent-Perturbed Invertibility and Formal-Neighborhood Sylvester Equivalences |
| `SylvesterResultant/Splits` | 10 | Kronecker Products, Sums, and Differences: Homogenized Reversal and Split Formulas |
| `SymmetricRank` | 14 | Symmetric and Kernel-Equivariant Matrix Rank via Characteristic Polynomials |
| `TausskyZassenhaus` | 25 | Taussky–Zassenhaus Symmetric Intertwiners, Quadratic-Residue Normal Bases, and Companion Symmetry |

### Algebraic Rescaling, Resultant Spectral Mapping, Exact Sequences, and Minimal-Polynomial Radicals

`PaperLib.LinearAlgebra.Charpoly.Algebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/Algebraic.lean) · 43 public theorems · 1 definitions · 832 lines

This module develops coordinate-free algebraic transformation laws for the characteristic polynomial of a linear endomorphism over commutative rings and fields:

1. **Scalar multiplication, affine shifts, and automorphism inversion**: homogeneous root scaling `(c • A).charpoly = A.charpoly.scaleRoots c` and `(c • f).charpoly = f.charpoly.scaleRoots c`, affine shifts `(f + μ • 1).charpoly = f.charpoly.comp (X - C μ)` and `(c • f + μ • 1).charpoly = (f.charpoly.scaleRoots c).comp (X - C μ)`, reversed characteristic polynomial rescaling `projectiveCharpolyRev (c • f) = (projectiveCharpolyRev f).comp (C c * X)` on finite projective modules, and inverse characteristic polynomials `LinearEquiv.charpoly_symm` and `LinearMap.charpoly_of_mul_eq_one`.
2. **Resultant spectral mapping and split eigenvalue formulas**: basis-free resultant expressions `LinearMap.det_aeval_eq_resultant` and `LinearMap.charpoly_aeval_eq_resultant` over arbitrary commutative rings (including the zero ring), invariance of `det (aeval f p)` and `(aeval f p).charpoly` under `f.charpoly = g.charpoly`, and split product and sum spectral mapping formulas for `(aeval f p).charpoly`, `det (aeval f p)`, and `trace K V (aeval f p)` over integral domains and algebraically closed fields.
3. **Indexed products, direct sums, short exact sequences, and intertwiners**: multiplicativity across finite products `LinearMap.charpoly_piMap` (via `Matrix.charpoly_blockDiagonal'` from `PaperLib.FieldTheory.Minpoly.Charpoly`), finite direct sums `DirectSum.charpoly_lmap`, short exact sequences of finite free modules `LinearMap.charpoly_eq_mul_of_exact` (with freeness transfer `Module.Free.of_exact`, `Module.Free.of_ker_range`, and `Module.Free.of_submodule_quotient`), and the intertwining kernel--cokernel identity `A.charpoly * hf.cokerEndo.charpoly = B.charpoly * hf.kerEndo.charpoly`.
4. **Minimal-polynomial power divisibility and shared irreducible factors**: over any field `K`, strong Krylov-subspace induction establishes `f.charpoly ∣ minpoly K f ^ finrank K V`, yielding equality of irreducible divisors `p ∣ f.charpoly ↔ p ∣ minpoly K f` and polynomial coprimality `IsCoprime q f.charpoly ↔ IsCoprime q (minpoly K f)`, complemented by a concrete separation witness on `Fin 3 → K` where `charpoly ≠ minpoly` while `charpoly ∣ minpoly ^ finrank`.

**Main declarations**

- `Matrix.charpoly_smul`, `Matrix.charpolyRev_smul`, `LinearMap.charpoly_smul`, `LinearMap.charpoly_add_smul`, `LinearMap.charpoly_smul_add_smul`, `LinearMap.projectiveCharpolyRev_smul`: root scaling and affine shift formulas for characteristic and reversed characteristic polynomials.
- `LinearEquiv.charpoly_symm`, `LinearMap.isUnit_det_of_mul_eq_one`, `LinearMap.charpoly_of_mul_eq_one`: characteristic polynomial of the inverse of a linear equivalence or unit endomorphism.
- `LinearMap.det_aeval_eq_resultant`, `LinearMap.charpoly_aeval_eq_resultant`, `LinearMap.det_aeval_eq_of_charpoly_eq_of_finrank_eq`, `LinearMap.charpoly_aeval_eq_of_charpoly_eq_of_finrank_eq`, `LinearMap.det_aeval_eq_of_charpoly_eq`, `LinearMap.charpoly_aeval_eq_of_charpoly_eq`: basis-free resultant spectral mapping over arbitrary commutative rings.
- `LinearMap.charpoly_aeval_eq_prod_roots_charpoly_of_splits`, `LinearMap.splits_charpoly_aeval_of_splits`, `LinearMap.det_aeval_eq_prod_roots_charpoly_of_splits`, `LinearMap.trace_aeval_eq_sum_roots_charpoly_of_splits`, `LinearMap.charpoly_pow_eq_prod_roots_charpoly_of_splits`, `LinearMap.charpoly_aeval_eq_prod_roots_charpoly`, `LinearMap.det_aeval_eq_prod_roots_charpoly`, `LinearMap.trace_aeval_eq_sum_roots_charpoly`: split spectral mapping over integral domains and algebraically closed fields.
- `LinearMap.charpoly_piMap`, `DirectSum.charpoly_lmap`, `Module.Free.of_ker_range`, `Module.Finite.of_ker_range`, `LinearMap.charpoly_eq_mul_of_exact`: multiplicativity across products, direct sums, and short exact sequences.
- `LinearMap.IsIntertwining.charpoly_kerEndo_mul_rangeEndo`, `LinearMap.IsIntertwining.charpoly_rangeEndo_mul_cokerEndo`, `LinearMap.IsIntertwining.charpoly_mul_cokerEndo_eq`: subquotient factorizations and kernel--cokernel balance for intertwining linear maps.
- `LinearMap.charpoly_dvd_minpoly_pow`, `LinearMap.dvd_charpoly_iff_dvd_minpoly`, `LinearMap.isCoprime_charpoly_iff`, `LinearMap.isCoprime_charpoly_left_iff`, `LinearMap.isCoprime_charpoly_iff_of_one_le_finrank`, `LinearMap.finThreeNilpotent`, `LinearMap.charpoly_finThreeNilpotent`, `LinearMap.minpoly_finThreeNilpotent`, `LinearMap.exists_fin_three_charpoly_ne_minpoly`: minimal-polynomial power bound, shared irreducible factors, coprimality equivalence, and rank-3 separation witness.

**Literature-linked results**

- *theorem, close match* — 3×3 nilpotent separation witness distinguishing characteristic and minimal polynomials while sharing prime divisors. (1 declaration; Lang 2002)
- *theorem, exact match* — Root scaling, affine translation, inverse-operator formula, resultant spectral mapping over arbitrary commutative rings, and split eigenvalue product/sum formulas for polynomial evaluations. (10 declarations; Lang 2002; Bourbaki 1998; Gantmacher 1984)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*


### Anticommuting Endomorphisms, Characteristic-Polynomial Parity, and Odd-Rank Obstructions

`PaperLib.LinearAlgebra.Charpoly.Anticommuting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/Anticommuting.lean) · 59 public theorems · 4 definitions · 807 lines

This module develops the conjugation, characteristic-polynomial, trace, determinant, and invertibility theory of anticommuting linear endomorphisms ($f \circ g = -(g \circ f)$, equivalently $f * g + g * f = 0$ in $\mathrm{End}_R(M)$).

**Main definitions**

- `LinearMap.anticommReflIntProd`, `LinearMap.anticommSwapIntProd`: concrete even-rank anticommuting $\mathbb{Z}$-linear involutions on $\mathbb{Z} \times \mathbb{Z}$.
- `LinearMap.anticommOddRankEndoRat`, `LinearMap.anticommOddRankAutoRat`: concrete odd-rank nonzero $\mathbb{Q}$-linear endomorphism and anticommuting automorphism on $(\mathbb{Q} \times \mathbb{Q}) \times \mathbb{Q}$.

**Main results**

- `Module.End.comp_eq_neg_comp_iff_mul_add_mul_eq_zero`, `LinearEquiv.comp_comp_symm_eq_neg_of_comp_eq_neg_comp`, `LinearEquiv.symm_comp_comp_eq_neg_of_comp_eq_neg_comp`, `LinearEquiv.conjRingEquiv_eq_neg_of_comp_eq_neg_comp`, `LinearEquiv.symm_conjRingEquiv_eq_neg_of_comp_eq_neg_comp`, `LinearEquiv.conjRingEquiv_pow_of_comp_eq_neg_comp`: bridge between composition negation and additive anticommutation over general rings, together with conjugation negation and iterate sign laws via `LinearEquiv.conjRingEquiv`.
- `LinearEquiv.conj_eq_neg_of_comp_eq_neg_comp`, `LinearEquiv.symm_conj_eq_neg_of_comp_eq_neg_comp`, `LinearEquiv.conj_pow_of_comp_eq_neg_comp`, `LinearEquiv.conj_pow_eq_neg_of_comp_eq_neg_comp_of_odd`, `LinearEquiv.conj_pow_eq_self_of_comp_eq_neg_comp_of_even`: conjugation negation and iterate parity for `LinearEquiv.conj` over commutative rings.
- `Matrix.charpolyRev_neg`, `LinearMap.projectiveCharpolyRev_neg`, `LinearEquiv.projectiveCharpolyRev_conj`, `LinearMap.projectiveCharpolyRev_neg_eq_of_comp_eq_neg_comp`, `LinearMap.projectiveCharpolyRev_comp_neg_X_of_comp_eq_neg_comp`, `LinearMap.two_mul_coeff_projectiveCharpolyRev_eq_zero_of_comp_eq_neg_comp_of_odd`, `LinearMap.isEven_projectiveCharpolyRev_of_comp_eq_neg_comp`, `LinearMap.isEven_projectiveCharpolyRev_of_comp_eq_neg_comp'`: sign reflection and evenness of the reversed characteristic polynomial on finitely generated projective modules.
- `LinearMap.charpoly_neg_eq_of_comp_eq_neg_comp`, `LinearMap.charpoly_comp_neg_X_of_comp_eq_neg_comp`, `LinearMap.eval_charpoly_neg_of_comp_eq_neg_comp`, `LinearMap.two_mul_coeff_charpoly_eq_zero_of_comp_eq_neg_comp`, `LinearMap.coeff_charpoly_eq_zero_of_comp_eq_neg_comp`, `LinearMap.isEven_charpoly_of_comp_eq_neg_comp_of_even_finrank`, `LinearMap.exists_charpoly_eq_comp_X_sq_of_comp_eq_neg_comp_of_even_finrank`, `LinearMap.isOdd_charpoly_of_comp_eq_neg_comp_of_odd_finrank`, `LinearMap.exists_charpoly_eq_X_mul_comp_X_sq_of_comp_eq_neg_comp_of_odd_finrank`: sign reflection, evaluation parity, coefficient torsion/vanishing, and even/odd polynomial parity of `LinearMap.charpoly` on finitely generated free modules.
- `LinearMap.two_mul_trace_pow_odd_eq_zero_of_comp_eq_neg_comp`, `LinearMap.two_mul_trace_eq_zero_of_comp_eq_neg_comp`, `LinearMap.trace_eq_zero_of_comp_eq_neg_comp`, `LinearMap.trace_eq_zero_of_comp_eq_neg_comp'`: universal trace $2$-torsion and trace vanishing for anticommuting endomorphisms.
- `LinearMap.two_mul_det_eq_zero_of_comp_eq_neg_comp_of_odd_finrank`, `LinearMap.det_eq_zero_of_comp_eq_neg_comp_of_odd_finrank`, `LinearMap.det_eq_zero_of_comp_eq_neg_comp_of_odd_finrank'`, `LinearMap.eval_zero_charpoly_eq_zero_of_comp_eq_neg_comp_of_odd_finrank`, `LinearMap.eval_zero_charpoly_eq_zero_of_comp_eq_neg_comp_of_odd_finrank'`, `LinearMap.bot_lt_ker_of_comp_eq_neg_comp_of_odd_finrank`, `Module.End.hasEigenvalue_zero_of_comp_eq_neg_comp_of_odd_finrank`, `LinearMap.not_bijective_of_comp_eq_neg_comp_of_odd_finrank`, `LinearMap.not_bijective_of_comp_eq_neg_comp_of_odd_finrank'`, `LinearMap.not_isUnit_of_comp_eq_neg_comp_of_odd_finrank`, `LinearMap.not_isUnit_of_comp_eq_neg_comp_of_odd_finrank'`: odd-rank determinant, kernel, eigenvalue, non-bijectivity, and non-invertibility obstructions.
- `LinearMap.exists_bijective_anticomm_even_finrank_intProd`, `LinearMap.exists_bijective_isUnit_anticomm_odd_finrank_zmodTwo`, `LinearMap.exists_ne_zero_anticomm_odd_finrank_rat`: concrete sharpness and non-vacuity witnesses in rank $2$ over $\mathbb{Z}$, rank $1$ over $\mathbb{Z}/2\mathbb{Z}$, and odd rank $3$ over $\mathbb{Q}$.

**Literature-linked results**

- *theorem, close match* — Even-rank integral and odd-rank rational anticommuting operator pairs witnessing parity and singularity phenomena. (4 declarations; Horn & Johnson 2013)
- *theorem, exact match* — Sign-negation under anticommuting conjugation and resulting even/odd parity symmetries of reversed and standard characteristic polynomials. (8 declarations; Horn & Johnson 2013; Bourbaki 1998)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*


### Prescribed Minimal Polynomials, Companion Coordinates, and Cyclic Similarity

`PaperLib.LinearAlgebra.Charpoly.Cyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/Cyclic.lean) · 73 public theorems · 7 definitions · 890 lines

Building on the Krylov orbit and cyclic-vector theory in `PaperLib.LinearAlgebra.End.Cyclic` and the Frobenius companion matrix API in `PaperLib.LinearAlgebra.Matrix.CompanionMatrix`, this module develops the theory of $\mathcal{C}(p)$-endomorphisms (`Module.End.IsCyclicWithPoly`) whose minimal polynomial equals a prescribed polynomial $p$, connects canonical quotient presentations $F[X] / (p) \simeq_F V$ to coordinate matrices in Krylov bases, classifies cyclic similarity over fields via characteristic polynomials, and supplies concrete nilpotent shift and zero separation witnesses on $F \times F$:

- **`Module.AEval'` orbit evaluation and chosen cyclic vectors**: `Module.End.aevalOrbitMap` packages $q \mapsto q \cdot x$ as the unique $R[X]$-linear map $R[X] \to_{R[X]} V_u$ sending $1$ to $x$ (`Module.End.aevalOrbitMap_unique`), bridged to `Module.End.krylovEval`, alongside the chosen cyclic vector API `Module.End.IsCyclicEnd.cyclicVector` and conjugation helpers `Module.End.conj_pow_apply`, `Module.End.aeval_conj_apply`, and `Module.End.minpoly_conj`.
- **$\mathcal{C}(p)$-endomorphisms and quotient presentations**: `Module.End.IsCyclicWithPoly u p` ($u$ is cyclic and $\mu_{R, u} = p$) forces $p$ to be monic (and nonzero when $R$ is nontrivial) on finite free modules (`Module.End.IsCyclicWithPoly.monic`, `Module.End.IsCyclicWithPoly.ne_zero`), induces canonical $F$-linear quotient isomorphisms `Module.End.IsCyclicVector.quotientSpanMinpolyEquiv`, `Module.End.IsCyclicEnd.quotientSpanMinpolyEquiv`, and `Module.End.IsCyclicWithPoly.quotientSpanEquiv` intertwining multiplication by $\overline{X}$ with $u$, and in finite dimension characterizes $\mathcal{C}(p)$-endomorphisms by cyclicity plus $\chi_u = p$ (`Module.End.isCyclicWithPoly_iff_isCyclicEnd_and_charpoly_eq`) and characterizes their existence by monicity of degree $\dim_F V$ (`Module.End.exists_isCyclicWithPoly_iff`).
- **Krylov companion coordinates and cyclic similarity**: On any $(d + 1)$-element $R$-basis $b$ where $u(b_j) = b_{j+1}$ for $j < d$ and $p(u)(b_0) = 0$ for monic $p$ of degree $d + 1$, $[u]_b = C_{d+1}(p)$, $b_0$ is cyclic for $u$, and $\chi_u = p$ (`LinearMap.toMatrix_eq_companion_of_krylov`, `Module.End.isCyclicVector_of_krylov_basis`, `LinearMap.charpoly_eq_of_krylov_basis`); conversely $[u]_b = C_{d+1}(p)$ makes $b_0$ cyclic, recovers $\chi_u = p$, and over a field yields $u \in \mathcal{C}(p)$ (`Module.End.isCyclicVector_of_toMatrix_eq_companion`, `LinearMap.charpoly_eq_of_toMatrix_eq_companion`, `Module.End.isCyclicWithPoly_of_toMatrix_eq_companion`). Over a field with $\dim_F V = d + 1$, every cyclic vector's Krylov basis represents $u$ by $C_{d+1}(\mu_{F, u}) = C_{d+1}(\chi_u)$ (`Module.End.IsCyclicVector.toMatrix_krylovBasis_eq_companion_charpoly`), giving the companion basis characterization `Module.End.isCyclicWithPoly_iff_exists_toMatrix_eq_companion` and the cyclic similarity theorem `Module.End.exists_conj_eq_iff_charpoly_eq`.
- **Nilpotent shift and zero witnesses on $R \times R$ / $F \times F$**: `Module.End.prodShift` ($S(a, b) = (0, a)$) satisfies $S^2 = 0$, has cyclic vector $(1, 0)$ while $(0, 1)$ is non-cyclic, and over any field $F$ separates $\mu_{F, S} = \chi_S = X^2$ ($S \in \mathcal{C}(X^2)$, $S \notin \mathcal{C}(X)$) from the non-cyclic zero endomorphism on $F \times F$.

**Main declarations**

- `Module.End.aevalOrbitMap`, `Module.End.aevalOrbitMap_unique`, `Module.End.IsCyclicEnd.cyclicVector`: $R[X]$-linear orbit evaluation into `Module.AEval' u`, its universal uniqueness property, and chosen cyclic vectors.
- `Module.End.conj_pow_apply`, `Module.End.aeval_conj_apply`, `Module.End.minpoly_conj`: conjugation formulas for powers, polynomial evaluation, and minimal polynomials.
- `Module.End.IsCyclicWithPoly`, `Module.End.IsCyclicVector.quotientSpanMinpolyEquiv`, `Module.End.IsCyclicEnd.quotientSpanMinpolyEquiv`, `Module.End.IsCyclicWithPoly.quotientSpanEquiv`, `Module.End.isCyclicWithPoly_iff_isCyclicEnd_and_charpoly_eq`, `Module.End.exists_isCyclicWithPoly_iff`: $\mathcal{C}(p)$-endomorphisms, $F[X]/(p) \simeq_F V$ presentations, and finite-dimensional characteristic polynomial and existence criteria.
- `LinearMap.toMatrix_eq_companion_of_krylov`, `Module.End.isCyclicVector_of_krylov_basis`, `LinearMap.charpoly_eq_of_krylov_basis`, `Module.End.isCyclicVector_of_toMatrix_eq_companion`, `Module.End.IsCyclicVector.toMatrix_krylovBasis_eq_companion_charpoly`, `Module.End.isCyclicWithPoly_iff_exists_toMatrix_eq_companion`, `Module.End.exists_conj_eq_iff_charpoly_eq`: Krylov basis Frobenius companion matrices and cyclic conjugacy classification.
- `Module.End.prodShift`, `Module.End.not_isCyclicEnd_zero_prod`, `Module.End.not_isCyclicVector_prodShift_zero_one`, `Module.End.minpoly_prodShift`, `Module.End.charpoly_prodShift`, `Module.End.isCyclicWithPoly_prodShift`, `Module.End.not_isCyclicWithPoly_prodShift_X`: nilpotent shift and zero witnesses on $F \times F$.

**Literature-linked results**

- *theorem, exact match* — Orbit evaluation homomorphisms, C(p) cyclic-endomorphism predicate, canonical polynomial-quotient linear isomorphisms, and nilpotent shift witness. (7 declarations; Roman 2007; Lang 2002)
- *theorem, exact match* — Universal characterization of Krylov orbit evaluation and monicity/minimal-polynomial properties of cyclic endomorphisms. (6 declarations; Roman 2007; Lang 2002; Gantmacher 1984)

**Sources**: [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*


### Exact-Sequence Multiplicativity, Direct-Sum Products, and Exterior-Power Trace Expansions

`PaperLib.LinearAlgebra.Charpoly.Exact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/Exact.lean) · 23 public theorems · 0 definitions · 745 lines

This file establishes multiplicativity of characteristic polynomials, reversed characteristic polynomials, and determinants across short exact sequences, intertwining maps, finite products, and external/internal direct sums, together with the exterior-power trace expansion of characteristic polynomial coefficients over arbitrary commutative rings:

1. **Short-exact multiplicativity and Fowler–Guest intertwining identities**:
- Across any short exact sequence `0 → N →[i] M →[π] Q → 0` over a commutative ring `R` with intertwined endomorphisms (`fM ∘ₗ i = i ∘ₗ fN`, `π ∘ₗ fM = fQ ∘ₗ π`), `LinearMap.projectiveDet_eq_mul_of_exact` and `LinearMap.projectiveCharpolyRev_eq_mul_of_exact` on finitely generated projective modules, and `LinearMap.det_eq_mul_of_exact` and `LinearMap.charpoly_eq_mul_of_exact` on finite free modules.
- For any linear map `T : V₁ →ₗ[R] V₂` intertwining `f₁` and `f₂` (`f₂ ∘ₗ T = T ∘ₗ f₁`), the Fowler–Guest characteristic-polynomial balance `f₁.charpoly * coker.charpoly = ker.charpoly * f₂.charpoly` over fields (`LinearMap.charpoly_mul_charpoly_coker_eq_charpoly_ker_mul_charpoly`) and over commutative rings when the subquotients are finite free, plus injectivity/surjectivity divisibility (`LinearMap.charpoly_dvd_of_injective_intertwining`, `LinearMap.charpoly_dvd_of_surjective_intertwining`).
2. **Finite products, external direct sums, and internal decompositions**: `LinearMap.projectiveCharpolyRev_piMap`, `DirectSum.charpoly_lmap`, `DirectSum.projectiveCharpolyRev_lmap`, `DirectSum.projectiveDet_lmap`, `DirectSum.det_lmap`, `LinearMap.charpoly_of_isInternal`, `LinearMap.projectiveCharpolyRev_of_isInternal`, `LinearMap.projectiveDet_of_isInternal`, and `LinearMap.det_of_isInternal`.
3. **Exterior-power trace expansion of `projectiveCharpolyRev` and `charpoly`**: `(f.projectiveCharpolyRev).coeff k = (-1) ^ k * projectiveTrace R (⋀[R]^k M) (exteriorPower.map k f)` on any finitely generated projective `R`-module `M`, polynomial generating expansion when local ranks are bounded by `n`, finite-free `charpoly` coefficient and polynomial trace expansions, and concrete non-split integral short-exact (`2 × 2`) and exterior-power (`3 × 3`) witnesses.

**Main declarations**

- `LinearMap.projectiveDet_prodMap_add_inl_comp_snd`, `LinearMap.projectiveCharpolyRev_prodMap_add_inl_comp_snd`, `LinearMap.projectiveDet_eq_mul_of_exact`, `LinearMap.projectiveCharpolyRev_eq_mul_of_exact`, `LinearMap.det_eq_mul_of_exact`
- `LinearMap.charpoly_mul_charpoly_coker_eq_charpoly_ker_mul_charpoly_of_free`, `LinearMap.charpoly_mul_charpoly_coker_eq_charpoly_ker_mul_charpoly`, `LinearMap.charpoly_dvd_of_injective_intertwining_of_free`, `LinearMap.charpoly_dvd_of_surjective_intertwining_of_free`, `LinearMap.charpoly_dvd_of_injective_intertwining`, `LinearMap.charpoly_dvd_of_surjective_intertwining`
- `LinearMap.projectiveCharpolyRev_piMap`, `DirectSum.projectiveCharpolyRev_lmap`, `DirectSum.projectiveDet_lmap`, `DirectSum.det_lmap`, `LinearMap.charpoly_of_isInternal`, `LinearMap.projectiveCharpolyRev_of_isInternal`, `LinearMap.projectiveDet_of_isInternal`, `LinearMap.det_of_isInternal`
- `LinearMap.coeff_projectiveCharpolyRev_eq_sign_projectiveTrace_exteriorPower`, `LinearMap.projectiveCharpolyRev_eq_sum_projectiveTrace_exteriorPower`, `LinearMap.coeff_charpoly_sub_eq_sign_trace_exteriorPower`, `LinearMap.charpoly_eq_sum_trace_exteriorPower`
- `LinearMap.non_split_shear_short_exact_int_witness`, `LinearMap.exteriorPower_trace_fin_three_int_witness`

**Literature-linked results**

- *theorem, exact match* — Short-exact multiplicativity, intertwining kernel-cokernel characteristic-polynomial identity, direct-sum product formulas, and (-1)^k Tr(⋀^k f) exterior-power coefficient formulas. (11 declarations; Bourbaki 1998; Lang 2002)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Triangularization and Characteristic Polynomials of Exterior Powers

`PaperLib.LinearAlgebra.Charpoly.ExteriorPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/ExteriorPower.lean) · 19 public theorems · 1 definitions · 755 lines

This module establishes upper triangularization of endomorphisms whose characteristic polynomial splits over a field, together with the induced upper-triangularity and characteristic-polynomial factorization on exterior powers, proved under standard Lean axioms:

1. **Upper triangularization under splitting**: over any field `K`, every endomorphism `f : Module.End K V` of a finite-dimensional space `V` whose characteristic polynomial `f.charpoly` splits admits an ordered basis `b : Module.Basis (Fin (Module.finrank K V)) K V` in which `LinearMap.toMatrix b b f` is upper triangular. Over any commutative ring `R`, any finite ordered basis in which `LinearMap.toMatrix b b f` is upper triangular yields `f.charpoly = ∏ i, (X - C (LinearMap.toMatrix b b f i i))`, and over an integral domain `R` identifies `f.charpoly.roots` with the multiset of diagonal entries.
2. **Upper-triangularity and characteristic polynomial of `exteriorPower.map p f`**: ordering `p`-element subsets of `Fin n` by their binary weight `∑ i ∈ s, 2 ^ (i : ℕ)`, any endomorphism `f` whose matrix in a `Fin n`-indexed basis `b` is upper triangular induces an upper-triangular matrix on `⋀[R]^p M` in the exterior-power basis `b.exteriorPower p`, with diagonal entries `∏ i ∈ s, LinearMap.toMatrix b b f i i` and characteristic polynomial `∏ s, (X - C (∏ i ∈ s, LinearMap.toMatrix b b f i i))`.
3. **Base change, splitting, and roots of exterior-power characteristic polynomials**: compatibility with scalar extension, the split-polynomial factorization of `(exteriorPower.map p f).charpoly` into linear factors over `p`-element submultisets of `f.charpoly.roots` over arbitrary integral domains and algebraically closed fields, together with root and eigenvalue characterizations.
4. **Non-vacuity and sharpness witnesses over `ℚ`**: a non-diagonal upper-triangular `3 × 3` matrix on `Fin 3 → ℚ`, a `2 × 2` nilpotent Jordan shear whose second exterior power has characteristic polynomial `X`, and the `2 × 2` quarter-turn rotation witnessing necessity of the splitting hypothesis.

**Main results**

- `LinearMap.exists_basis_isUpperTriangular_of_splits`
- `LinearMap.charpoly_eq_prod_X_sub_diag_of_isUpperTriangular`
- `LinearMap.roots_charpoly_eq_diag_of_isUpperTriangular`
- `LinearMap.toMatrix_exteriorPower_map_eq_zero_of_isUpperTriangular`
- `LinearMap.toMatrix_exteriorPower_map_diag_of_isUpperTriangular`
- `LinearMap.charpoly_exteriorPower_map_of_isUpperTriangular`
- `LinearMap.charpoly_exteriorPower_map_baseChange`
- `LinearMap.charpoly_exteriorPower_map_of_splits`
- `LinearMap.splits_charpoly_exteriorPower_map_of_splits`
- `LinearMap.roots_charpoly_exteriorPower_map_of_splits`
- `LinearMap.charpoly_exteriorPower_map`
- `LinearMap.roots_charpoly_exteriorPower_map`
- `LinearMap.isRoot_charpoly_exteriorPower_map_iff_of_splits`
- `LinearMap.isRoot_charpoly_exteriorPower_map_iff`
- `LinearMap.hasEigenvalue_exteriorPower_map_iff_of_splits`
- `LinearMap.hasEigenvalue_exteriorPower_map_iff`
- `LinearMap.exteriorPower_charpoly_upperTriangular_fin_three_rat_witness`
- `LinearMap.exteriorPower_charpoly_nilpotent_jordan_fin_two_rat_witness`
- `LinearMap.exteriorPower_charpoly_quarterTurn_non_split_rat_witness`

**Literature-linked results**

- *theorem, exact match* — Upper triangularization of split endomorphisms, induced upper triangularity on exterior powers, and p-fold eigenvalue product formula for exterior-power characteristic polynomials. (9 declarations; Bourbaki 1998; Horn & Johnson 2013; Gantmacher 1984)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*


### Faddeev–Le Verrier Resolvent Operators, Jacobi's Derivative Formula, and Polynomial Inverses

`PaperLib.LinearAlgebra.Charpoly.FaddeevLeVerrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/FaddeevLeVerrier.lean) · 54 public theorems · 4 definitions · 963 lines

For a square matrix `A : Matrix ι ι R` over a commutative ring `R`, or an endomorphism `f : Module.End R M` of a finitely generated projective `R`-module `M`, this file develops the Faddeev–Le Verrier / Fredholm resolvent operators, Jacobi's derivative formulas for `charpoly` and `charpolyRev` / `projectiveCharpolyRev`, and the Cayley–Hamilton polynomial inverse and unit subalgebra containment theorems:

1. **Faddeev–Le Verrier resolvent operators** (`Matrix.faddeevMatrix`, `LinearMap.faddeevEnd`): convolutions of `charpolyRev` / `projectiveCharpolyRev` coefficients with operator powers, Horner step recurrences, centralizer commutation, and transpose / ring-map / reindexing / base-change / matrix-representation functoriality.
2. **Adjugate expansions, boundary vanishing, and integral trace recurrences**: identification with the coefficients of `(1 - X • A.map C).adjugate` and `A.charmatrix.adjugate`, top-index identity `faddeevMatrix A m = (-1) ^ m • A.adjugate` (`m + 1 = Fintype.card ι`), vanishing above dimension / local rank, and integral trace recurrences over arbitrary `CommRing`.
3. **Jacobi's derivative formulas**: principal-submatrix sum and classical/reversed adjugate-trace derivative formulas, point evaluation, linear-coefficient identity, and basis-free / projective expansions.
4. **Cayley–Hamilton inverse polynomials and unit subalgebra containment**: explicit inverse polynomials `cayleyHamiltonInvPoly`, subalgebra containment `u⁻¹ ∈ R[u]` for matrix units and finite-projective module automorphisms, `u⁻¹`-invariance of `u`-stable submodules, and concrete `2 × 2` integral unimodular vs non-unimodular witnesses.

**Main declarations**

- `Matrix.faddeevMatrix`, `Matrix.faddeevMatrix_def`, `Matrix.faddeevMatrix_zero`, `Matrix.faddeevMatrix_succ`, `Matrix.faddeevMatrix_succ_right`, `Matrix.commute_faddeevMatrix`, `Matrix.faddeevMatrix_transpose`, `Matrix.faddeevMatrix_map`, `Matrix.faddeevMatrix_reindex`
- `LinearMap.faddeevEnd`, `LinearMap.faddeevEnd_def`, `LinearMap.faddeevEnd_zero`, `LinearMap.faddeevEnd_succ`, `LinearMap.faddeevEnd_succ_right`, `LinearMap.commute_faddeevEnd`, `LinearMap.faddeevEnd_baseChange`, `LinearMap.toMatrix_faddeevEnd`
- `Matrix.coeff_matPolyEquiv_adjugate_one_sub_X_smul`, `Matrix.faddeevMatrix_eq_zero_of_card_le`, `Matrix.coeff_matPolyEquiv_adjugate_charmatrix`, `Matrix.faddeevMatrix_eq_sign_smul_adjugate`, `LinearMap.faddeevEnd_eq_zero_of_finrank_le`, `LinearMap.faddeevEnd_eq_zero_of_rankAtStalk_le`, `Matrix.mul_coeff_charpolyRev_succ_eq_neg_trace_mul_faddeevMatrix`, `LinearMap.mul_coeff_projectiveCharpolyRev_succ_eq_neg_projectiveTrace`
- `Matrix.derivative_charpoly_eq_trace_adjugate_charmatrix`, `Matrix.derivative_charpoly_eq_sum_erase`, `Matrix.eval_derivative_charpoly`, `Matrix.coeff_charpoly_one_of_card_eq_succ`, `Matrix.derivative_charpolyRev_eq_neg_trace_mul_adjugate`, `Matrix.derivative_charpolyRev_eq_neg_sum_trace_faddeevMatrix`, `LinearMap.derivative_projectiveCharpolyRev_eq_neg_sum_projectiveTrace`, `LinearMap.eval_derivative_charpoly`, `LinearMap.coeff_charpoly_one_of_finrank_eq_succ`
- `Matrix.cayleyHamiltonInvPoly`, `Matrix.aeval_cayleyHamiltonInvPoly_mul_self`, `Matrix.mul_aeval_cayleyHamiltonInvPoly`, `Matrix.aeval_cayleyHamiltonInvPoly_eq_smul_adjugate`, `Matrix.units_inv_mem_adjoin`, `LinearMap.cayleyHamiltonInvPoly`, `LinearMap.aeval_cayleyHamiltonInvPoly_mul_self`, `LinearMap.mul_aeval_cayleyHamiltonInvPoly`, `LinearMap.units_inv_mem_adjoin`, `LinearMap.mapsTo_units_inv_of_mapsTo`, `Matrix.unimodular_fin_two_int_witness`, `Matrix.non_unimodular_fin_two_int_witness`

**Literature-linked results**

- *theorem, exact match* — Faddeev-Le Verrier resolvent matrices/operators and explicit Cayley-Hamilton inverse polynomials for invertible matrices and automorphisms. (4 declarations; Gantmacher 1984; Golub & Van Loan 2013)
- *theorem, exact match* — Horner step recurrence, adjugate coefficient identification, top-index adjugate recovery, and Faddeev-Le Verrier trace recurrence over arbitrary commutative rings. (7 declarations; Gantmacher 1984; Horn & Johnson 2013; Bourbaki 1998)

**Sources**: [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Radical Divisibility, Prime Divisors, Stabilization Multiplicities, and Squarefree Rigidity

`PaperLib.LinearAlgebra.Charpoly.Minpoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/Minpoly.lean) · 46 public theorems · 1 definitions · 853 lines

Over an arbitrary field $K$ (with no perfection or characteristic assumptions unless stated) and a finite-dimensional $K$-vector space $V$, the minimal polynomial $\mu_{K, f} \in K[X]$ of an endomorphism $f \in \mathrm{End}_K(V)$ divides the characteristic polynomial $\chi_f \in K[X]$ by Cayley–Hamilton (`LinearMap.minpoly_dvd_charpoly`). This module establishes the converse radical divisibility and its structural consequences for prime divisors, extension roots, generalized eigenspace stabilization, cyclicity, and semisimplicity:

1. **Cauchy–Frobenius radical divisibility and sharp Frobenius exponent**: strong induction on $\dim_K V$ along cyclic Krylov subspaces proves unconditionally that $\chi_f \mid \mu_{K, f}^{\dim_K V}$ (`Matrix.charpoly_dvd_minpoly_pow`). Choosing a vector whose Krylov annihilator ideal equals $(\mu_{K, f})$ yields the sharp Frobenius exponent bound $\chi_f \mid \mu_{K, f}^{\dim_K V + 1 - \deg(\mu_{K, f})}$ unconditionally (and $\deg(\mu_{K, f}) \ge 1$ whenever $V$ is nontrivial) (`LinearMap.charpoly_dvd_minpoly_pow_sub_natDegree`, `Matrix.charpoly_dvd_minpoly_pow_sub_natDegree`, `LinearMap.natDegree_minpoly_pos`).
2. **Coincidence of prime divisors and extension roots, irreducible-power rigidity, and generalized-eigenspace stabilization**: coprimality equivalence $(\chi_f, g) = 1 \iff (\mu_{K, f}, g) = 1$, coincidence of irreducible divisors and of roots in any integral-domain $K$-algebra $L$, power-of-irreducible rigidity $\chi_f = p^{\dim_K V / \deg p}$ whenever $\mu_{K, f} \mid p^k$ (giving evenness of $\dim_K V$ and $\chi_f = (X^2 + 1)^{\dim_K V / 2}$ for linear complex structures $f^2 + 1 = 0$ over ordered fields such as $\mathbb{R}$), and exact stabilization of the generalized $\mu$-eigenspace filtration at `rootMultiplicity μ (minpoly K f)`.
3. **Squarefree and separable characteristic polynomial rigidity**: characterization of semisimplicity via `Squarefree (minpoly K f)` over arbitrary fields, 3-way equivalence `Squarefree f.charpoly ↔ (Squarefree (minpoly K f) ∧ minpoly K f = f.charpoly) ↔ (f.IsSemisimple ∧ f.IsCyclicEnd)`, separable-polynomial counterparts, and the bidirectional equivalence `f.charpoly.Separable ↔ f.IsSemisimple ∧ f.IsCyclicEnd` over perfect fields.
4. **Two-dimensional separation witnesses on $\mathbb{Q} \times \mathbb{Q}$**: concrete operators separating semisimplicity, cyclicity, and squarefreeness/separability: homothety $2 \cdot \mathrm{id}$ (semisimple with separable minimal polynomial, yet neither cyclic nor squarefree), nilpotent Jordan shear `Module.End.jordanShear ℚ` (cyclic, yet neither semisimple nor squarefree, with `eigenspace 0 ≠ maxGenEigenspace 0`), and `Module.End.quarterTurn ℚ` (irreducible non-split separable characteristic polynomial $X^2 + 1$, simultaneously semisimple, cyclic, and squarefree).

**Main declarations**

- `Module.End.exists_krylovAnnihilator_eq_span_minpoly`, `LinearMap.charpoly_dvd_minpoly_pow_sub_natDegree`, `Matrix.charpoly_dvd_minpoly_pow`, `Matrix.charpoly_dvd_minpoly_pow_sub_natDegree`: maximal-annihilator vector existence, Cauchy–Frobenius radical divisibility, and sharp Frobenius exponent bounds for endomorphisms and matrices.
- `LinearMap.isCoprime_charpoly_iff_isCoprime_minpoly`, `Matrix.isCoprime_charpoly_iff_isCoprime_minpoly`, `Matrix.dvd_charpoly_iff_dvd_minpoly_of_irreducible`, `LinearMap.aeval_charpoly_eq_zero_iff_aeval_minpoly_eq_zero`, `Matrix.aeval_charpoly_eq_zero_iff_aeval_minpoly_eq_zero`, `LinearMap.mem_aroots_charpoly_iff_mem_aroots_minpoly`, `Matrix.mem_aroots_charpoly_iff_mem_aroots_minpoly`, `LinearMap.isRoot_charpoly_iff_isRoot_minpoly`, `Matrix.isRoot_charpoly_iff_isRoot_minpoly`: coincidence of coprimality, irreducible factors, and roots in arbitrary domain $K$-algebras.
- `LinearMap.dvd_finrank_of_minpoly_dvd_pow`, `LinearMap.charpoly_eq_pow_of_minpoly_dvd_pow`, `LinearMap.charpoly_eq_pow_of_minpoly_eq_of_irreducible`, `LinearMap.even_finrank_of_sq_add_one_eq_zero`, `LinearMap.charpoly_eq_X_sq_add_one_pow_of_sq_add_one_eq_zero`: power-of-irreducible characteristic polynomial rigidity and ordered-field complex structures.
- `LinearMap.rootMultiplicity_minpoly_le_charpoly`, `LinearMap.rootMultiplicity_charpoly_eq_zero_iff`, `Module.End.maxGenEigenspace_eq_genEigenspace_rootMultiplicity_minpoly`, `Module.End.genEigenspace_eq_maxGenEigenspace_iff_rootMultiplicity_minpoly_le`, `Module.End.maxGenEigenspaceIndex_eq_rootMultiplicity_minpoly`, `Module.End.eigenspace_eq_maxGenEigenspace_iff_rootMultiplicity_minpoly_le_one`: exact stabilization multiplicity of generalized eigenspaces.
- `Module.End.isSemisimple_iff_squarefree_minpoly`, `LinearMap.squarefree_charpoly_iff`, `Matrix.squarefree_charpoly_iff`, `Module.End.squarefree_charpoly_tfae`, `Module.End.squarefree_charpoly_iff_isSemisimple_and_isCyclicEnd`, `Module.End.isCyclicEnd_of_squarefree_charpoly`, `Module.End.isSemisimple_of_squarefree_charpoly`, `LinearMap.separable_charpoly_iff`, `Matrix.separable_charpoly_iff`, `Module.End.isSemisimple_and_isCyclicEnd_of_separable_charpoly`, `Module.End.separable_charpoly_iff_isSemisimple_and_isCyclicEnd`: squarefree and separable characteristic polynomial characterizations.
- `Module.End.jordanShear`, `Module.End.two_smul_one_ratProd_witness`, `Module.End.jordanShear_rat_witness`, `Module.End.quarterTurn_rat_witness`: separation witnesses on $\mathbb{Q} \times \mathbb{Q}$.

**Literature-linked results**

- *theorem, close match* — 2×2 nilpotent Jordan shear separating cyclicity from semisimplicity and squarefreeness. (1 declaration; Roman 2007)
- *theorem, exact match* — Sharp Frobenius exponent divisibility χ_f | μ_f^{n + 1 - deg μ_f}, equality of irreducible factors and roots of minimal and characteristic polynomials, even dimension of linear complex structures, and generalized eigenspace stabilization. (9 declarations; Roman 2007; Lang 2002; Gantmacher 1984)

**Sources**: [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*


### Invariant-Subspace Minimal Polynomials and Bilinearly Orthogonal Factorizations

`PaperLib.LinearAlgebra.Charpoly.OrthogonalInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/OrthogonalInvariant.lean) · 62 public theorems · 5 definitions · 865 lines

Over an arbitrary field $K$ and finite index type $n$, this module develops the minimal-polynomial and characteristic-polynomial theory of $A$-invariant subspaces, single-, multi-generator, and left-Krylov subspaces, and dot-product orthogonal left and right invariant subspaces. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.Matrix.invtMinpoly`, `PaperLib.Matrix.invtMinpoly_monic`, `PaperLib.Matrix.aeval_invtMinpoly_mulVec`, `PaperLib.Matrix.invtMinpoly_dvd_iff`, `PaperLib.Matrix.existsUnique_invtMinpoly`, `PaperLib.Matrix.invtMinpoly_dvd_charpoly`, `PaperLib.Matrix.invtMinpoly_dvd_minpoly`, `PaperLib.Matrix.exists_eigenvector_mem_of_isRoot_invtMinpoly`, `PaperLib.Matrix.hasEigenvalue_of_isRoot_invtMinpoly`, `PaperLib.Matrix.natDegree_invtMinpoly_le_finrank`.
- `PaperLib.Matrix.invtMinpoly_krylovSubmodule_dvd_iff`, `PaperLib.Matrix.natDegree_invtMinpoly_krylovSubmodule`, `PaperLib.Matrix.krylovSubmodule_eq_span_fin_card`, `PaperLib.Matrix.multiKrylovSubmodule`, `PaperLib.Matrix.multiKrylovSubmodule_eq_span_fin_card`, `PaperLib.Matrix.invtMinpoly_multiKrylovSubmodule_dvd_iff`, `PaperLib.Matrix.invtMinpoly_transpose_krylovSubmodule_dvd_iff`, `PaperLib.Matrix.existsUnique_vecMul_aeval_eq_zero`.
- `PaperLib.Matrix.dotOrthogonal`, `PaperLib.Matrix.AreDotOrthogonal`, `PaperLib.Matrix.dotOrthogonalEquivDualQuot`, `PaperLib.Matrix.finrank_add_finrank_dotOrthogonal`, `PaperLib.Matrix.finrank_add_finrank_le_card_of_dotOrthogonal`, `PaperLib.Matrix.charpoly_restrict_mul_charpoly_restrict_dotOrthogonal`, `PaperLib.Matrix.charpoly_restrict_mul_charpoly_restrict_transpose_dvd_charpoly`, `PaperLib.Matrix.invtMinpoly_mul_invtMinpoly_transpose_dvd_charpoly`.
- `PaperLib.Matrix.exists_invtMinpoly_mul_not_dvd_minpoly`, `PaperLib.Matrix.exists_areDotOrthogonal_and_not_areDotOrthogonal`.

**Literature-linked results**

- *theorem, close match* — Minimal annihilating polynomial of an A-invariant subspace, multi-generator Krylov submodule, coordinate dot-product orthogonal complement, and dual-quotient isomorphism. (5 declarations; Gantmacher 1984; Roman 2007)
- *theorem, exact match* — Uniqueness, degree bound, eigenvalue transfer, and divisibility properties of invariant-subspace minimal and characteristic polynomials. (8 declarations; Gantmacher 1984; Horn & Johnson 2013; Roman 2007)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*


### Plemelj–Smithies Trace Matrices, Integral Determinant Identity, and Characteristic Polynomials

`PaperLib.LinearAlgebra.Charpoly.PlemeljSmithies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/PlemeljSmithies.lean) · 41 public theorems · 2 definitions · 577 lines

For a square matrix `A : Matrix n n R` over a commutative ring (or semiring) `R` on a finite index type `n`, this module develops the `m × m` lower-Hessenberg Toeplitz Plemelj–Smithies trace matrix `Matrix.plemeljMatrix A m`, proves the unconditional integral determinant formula `(A.plemeljMatrix m).det = (m.factorial : R) * ((-1) ^ m * A.charpolyRev.coeff m)` over arbitrary commutative rings, and derives the divided Plemelj–Smithies characteristic-polynomial and pencil determinant expansions over commutative `ℚ`-algebras:

1. **Plemelj–Smithies trace matrix (`Matrix.plemeljMatrix`)**: entrywise piecewise definition with `(A ^ (i - j + 1)).trace` on and below the main diagonal (`j ≤ i`), `m - 1 - i` on the superdiagonal (`j = i + 1`), and `0` strictly above the superdiagonal (`i + 1 < j`); low-order specializations (`m = 0, 1, 2`); naturality along ring homomorphisms; and invariance under simultaneous row–column reindexing, transposition, and unit conjugation.
2. **Order-reversal Hessenberg bridge and integral determinant identity**: conjugating rows and columns of `A.plemeljMatrix m` by `Fin.revPerm` produces `Matrix.hessenbergColMatrix (fun j i ↦ (A ^ (j - i + 1)).trace) (fun j ↦ -((j + 1 : ℕ) : R)) m` (`Matrix.submatrix_revPerm_plemeljMatrix`). Combining `det_hessenbergColMatrix_eq_of_rec_one` with Newton's integral trace recurrence (`Matrix.mul_coeff_charpolyRev_eq_neg_sum`) proves `Matrix.det_plemeljMatrix` in every characteristic, yielding vanishing for `Fintype.card n < m`, degree-`(Fintype.card n - m)` coefficient formulas for `A.charpoly` and `(-A).charpoly`, and `(A.plemeljMatrix (Fintype.card n)).det = ((Fintype.card n).factorial : R) * A.det`.
3. **Divided Plemelj–Smithies coefficients (`Matrix.plemeljCoeff`) over `ℚ`-algebras**: dividing `(A.plemeljMatrix m).det` by `m!` recovers `(-1) ^ m * A.charpolyRev.coeff m`, with explicit values at `m = 0, 1, 2, Fintype.card n`, vanishing above `Fintype.card n`, `ℚ`-algebra functoriality, and the Plemelj–Smithies expansions for `(-A).charpoly`, `A.charpoly`, `(z • 1 + A).det`, and `(z • 1 - A).det`.

**Main definitions**

- `Matrix.plemeljMatrix`: `m × m` lower-Hessenberg Toeplitz Plemelj–Smithies trace matrix of `A`.
- `Matrix.plemeljCoeff`: `m`-th divided Plemelj–Smithies coefficient `(m!)⁻¹ • (A.plemeljMatrix m).det` over a commutative `ℚ`-algebra.

**Main results**

- `Matrix.plemeljMatrix_def`, `Matrix.plemeljMatrix_apply`, `Matrix.plemeljMatrix_apply_of_le`, `Matrix.plemeljMatrix_apply_diag`, `Matrix.plemeljMatrix_apply_succ`, `Matrix.plemeljMatrix_castSucc_succ`, `Matrix.plemeljMatrix_apply_of_lt`, `Matrix.plemeljMatrix_zero`, `Matrix.plemeljMatrix_one`: entrywise evaluations and low-order specializations.
- `Matrix.plemeljMatrix_map`, `Matrix.plemeljMatrix_reindex`, `Matrix.plemeljMatrix_submatrix_equiv`, `Matrix.plemeljMatrix_transpose`, `Matrix.plemeljMatrix_conj_units`: functoriality and similarity invariances.
- `Matrix.det_plemeljMatrix_zero`, `Matrix.det_plemeljMatrix_one`, `Matrix.det_plemeljMatrix_two`, `Matrix.submatrix_revPerm_plemeljMatrix`, `Matrix.det_plemeljMatrix`, `Matrix.det_plemeljMatrix_eq_zero_of_card_lt`, `Matrix.det_plemeljMatrix_of_le_card`, `Matrix.det_plemeljMatrix_eq_mul_coeff_charpoly_neg`, `Matrix.det_plemeljMatrix_card`: order-reversal Hessenberg reduction and unconditional integral determinant identities.
- `Matrix.plemeljCoeff_def`, `Matrix.plemeljCoeff_eq_sign_coeff_charpolyRev`, `Matrix.plemeljCoeff_zero`, `Matrix.plemeljCoeff_one`, `Matrix.plemeljCoeff_two`, `Matrix.plemeljCoeff_eq_zero_of_card_lt`, `Matrix.plemeljCoeff_card`, `Matrix.plemeljCoeff_of_le_card`, `Matrix.plemeljCoeff_eq_sign_coeff_charpoly`, `Matrix.plemeljCoeff_map`, `Matrix.plemeljCoeff_reindex`, `Matrix.plemeljCoeff_submatrix_equiv`, `Matrix.plemeljCoeff_transpose`, `Matrix.plemeljCoeff_conj_units`, `Matrix.charpoly_neg_eq_sum_plemeljCoeff`, `Matrix.charpoly_eq_sum_plemeljCoeff`, `Matrix.det_smul_one_add_eq_sum_plemeljCoeff`, `Matrix.det_smul_one_sub_eq_sum_plemeljCoeff`: divided Plemelj–Smithies coefficients and characteristic-polynomial / determinant expansions.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Principal Minor Sums, Column-Substituted Minors, and Faddeev–Le Verrier Column Action

`PaperLib.LinearAlgebra.Charpoly.PrincipalMinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/PrincipalMinor.lean) · 75 public theorems · 8 definitions · 963 lines

For a finite square matrix `A : Matrix ι ι R` over a commutative ring `R`, this module develops order-`k` principal minor sums, Gantmacher's characteristic-polynomial bridge and similarity invariance, scalar and module-valued column-substituted principal minor sums, the principal minor column recurrence, and the Faddeev–Le Verrier column action:

1. **Principal minor sums and Gantmacher bridge**: `Matrix.principalMinorSum` and `Matrix.principalMinorSumWith`, values at `0`, `1`, `Fintype.card ι`, and `> Fintype.card ι`, transpose / ring-map / reindexing invariance, Gantmacher's coefficient identities for `charpolyRev` and `charpoly`, and `GL`-conjugation invariance (`Matrix.charpolyRev_units_conj`, `Matrix.principalMinorSum_units_conj`, `Matrix.faddeevMatrix_units_conj`).
2. **Scalar and module-valued column-substituted principal minor sums**: `Matrix.principalMinorSumCol`, `Matrix.principalMinorVecCol`, `Matrix.principalMinorModuleCol`, `Matrix.principalMinorSumModuleCol`, and `Matrix.principalMinorVecModuleCol`, including multilinearity, boundary values at `0`, `1`, and `Fintype.card ι` (adjugate action), Leibniz permutation expansion, `M = R` compatibility, and `R`-linear equivariance.
3. **Principal minor column recurrence and Faddeev–Le Verrier column action**: column-expansion identities on arbitrary finite `[Fintype ι] [DecidableEq ι]` prove `A.principalMinorSumCol k i (A.mulVec v) + A.principalMinorSumCol (k + 1) i v = A.principalMinorSum k * v i` (scalar, vector, and module-valued forms), yielding `(A.faddeevMatrix k).mulVec v = (-1 : R) ^ k • A.principalMinorVecCol (k + 1) v`, its entrywise formula, module-valued action, and a concrete `2 × 2` integral witness.

**Main declarations**

- `Matrix.principalMinorSum`, `Matrix.principalMinorSum_def`, `Matrix.principalMinorSumWith`, `Matrix.principalMinorSumWith_def`, `Matrix.principalMinorSum_zero`, `Matrix.principalMinorSum_one`, `Matrix.principalMinorSum_card`, `Matrix.principalMinorSum_eq_zero_of_card_lt`, `Matrix.principalMinorSum_transpose`, `Matrix.principalMinorSum_map`, `Matrix.principalMinorSum_reindex`
- `Matrix.coeff_charpolyRev_eq_neg_one_pow_mul_principalMinorSum`, `Matrix.coeff_charpoly_sub_eq_neg_one_pow_mul_principalMinorSum`, `Matrix.charpolyRev_units_conj`, `Matrix.principalMinorSum_units_conj`, `Matrix.faddeevMatrix_units_conj`
- `Matrix.principalMinorSumCol`, `Matrix.principalMinorVecCol`, `Matrix.principalMinorModuleCol`, `Matrix.principalMinorSumModuleCol`, `Matrix.principalMinorVecModuleCol`, `Matrix.principalMinorSumModuleCol_eq_sum_principalMinorModuleCol`, `Matrix.principalMinorModuleCol_eq_sum_perm`, `Matrix.principalMinorSumModuleCol_card`, `Matrix.map_principalMinorSumModuleCol`
- `Matrix.principalMinorSumCol_mulVec_add_succ`, `Matrix.principalMinorVecCol_mulVec_add_succ`, `Matrix.principalMinorSumModuleCol_mulVec_add_succ`, `Matrix.faddeevMatrix_mulVec`, `Matrix.faddeevMatrix_apply_eq_neg_one_pow_mul_principalMinorSumCol`, `Matrix.faddeevMatrix_action_eq_neg_one_pow_smul_principalMinorSumModuleCol`, `Matrix.principalMinor_faddeevMatrix_fin_two_int_witness`

**Literature-linked results**

- *theorem, close match* — Order-k principal minor sums and scalar/module-valued column-substituted principal minor operators. (7 declarations; Gantmacher 1984; Horn & Johnson 2013)
- *theorem, exact match* — Trace/determinant boundary values, Gantmacher's identity expressing characteristic-polynomial coefficients as signed principal minor sums, and GL-conjugation invariance. (8 declarations; Gantmacher 1984; Horn & Johnson 2013; Bourbaki 1998)

**Sources**: [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Real and Real-Closed Characteristic-Polynomial Factorization and Invariant Planes

`PaperLib.LinearAlgebra.Charpoly.RealFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/RealFactorization.lean) · 21 public theorems · 0 definitions · 445 lines

This module connects univariate polynomial factorization over real closed fields (and in particular `ℝ`) to characteristic polynomials, odd-dimensional eigenvalues, and `1`- or `2`-dimensional invariant subspaces of linear endomorphisms:

1. **Monic quadratic degree and negative-discriminant irreducibility**: over any semiring `R`, every quadratic `X ^ 2 + C b * X + C c` is monic (`Polynomial.monic_quadratic_add`) and, when `R` is nontrivial, has natural degree `2` (`Polynomial.natDegree_quadratic_add`). Over a strictly ordered commutative ring, negative discriminant `b ^ 2 - 4 * c < 0` forces strict positivity everywhere on `R` (`Polynomial.eval_pos_of_discriminant_neg`), hence irreducibility over any strictly ordered field (`Polynomial.irreducible_quadratic_of_discriminant_neg`); over an ordered real closed field (including `ℝ`), irreducibility of `X ^ 2 + C b * X + C c` is equivalent to `b ^ 2 - 4 * c < 0` (`Polynomial.irreducible_quadratic_iff_discriminant_neg`).
2. **Complex conjugate quadratics and splitting off a linear or quadratic factor**: for any `z : ℂ`, the conjugate-pair quadratic `X ^ 2 - C (2 * z.re) * X + C (‖z‖ ^ 2)` is monic of degree `2` (`Polynomial.monic_quadratic_of_complex`, `Polynomial.natDegree_quadratic_of_complex`), is irreducible when `z.im ≠ 0` (`Polynomial.irreducible_quadratic_of_complex`), and splits off from any nonzero `P : ℝ[X]` vanishing at `z` with a nonzero cofactor of strictly smaller degree (`Polynomial.exists_eq_quadratic_mul_of_aeval_eq_zero`). More generally, over any ordered real closed field `R`, every polynomial `P : R[X]` with `1 ≤ P.natDegree` splits off either a linear factor `X - C c` or an irreducible monic quadratic `X ^ 2 + C b * X + C c` with `b ^ 2 - 4 * c < 0` (`Polynomial.exists_eq_linear_or_quadratic_mul_of_natDegree_pos`).
3. **Characteristic-polynomial factorizations, odd-rank eigenvalues, and invariant planes**: every odd-degree real polynomial has a root in `ℝ` (`Polynomial.exists_isRoot_of_odd_natDegree_real`). Over an ordered real closed field `R`, the characteristic polynomial `f.charpoly` of any endomorphism on a positive-dimensional space splits off a linear or negative-discriminant irreducible quadratic factor (`LinearMap.exists_charpoly_eq_linear_or_quadratic_mul`). Over any real closed field `R` (without fixing an order), `f.charpoly` factors uniquely into linear root factors and monic irreducible degree-`2` factors (`LinearMap.existsUnique_charpoly_eq_prod_linear_mul_quadratics`), `finrank R V - f.charpoly.roots.card` is even (`LinearMap.even_finrank_sub_card_roots_charpoly`), every endomorphism in odd finite dimension admits an eigenvalue and eigenvector (`Module.End.exists_hasEigenvalue_of_odd_finrank`, `Module.End.exists_hasEigenvector_of_odd_finrank`), and every endomorphism on a space with `1 ≤ finrank R V` admits an `f`-invariant subspace `W` with `1 ≤ finrank R W ≤ 2` (`Module.End.exists_invtSubmodule_finrank_le_two`). On `R × R`, `Module.End.quarterTurn R` has no eigenvalue (`Module.End.not_hasEigenvalue_quarterTurn`) and no `1`-dimensional invariant subspace (`Module.End.finrank_ne_one_of_mem_invtSubmodule_quarterTurn`), witnessing sharpness of the upper bound `2` (`Module.End.quarterTurn_invtSubmodule_sharp`).

**Main declarations**

- `Polynomial.monic_quadratic_add`, `Polynomial.natDegree_quadratic_add`
- `Polynomial.eval_pos_of_discriminant_neg`, `Polynomial.irreducible_quadratic_of_discriminant_neg`, `Polynomial.irreducible_quadratic_iff_discriminant_neg`
- `Polynomial.monic_quadratic_of_complex`, `Polynomial.natDegree_quadratic_of_complex`, `Polynomial.irreducible_quadratic_of_complex`, `Polynomial.exists_eq_quadratic_mul_of_aeval_eq_zero`
- `Polynomial.exists_eq_linear_or_quadratic_mul_of_natDegree_pos`, `Polynomial.exists_isRoot_of_odd_natDegree_real`
- `LinearMap.exists_charpoly_eq_linear_or_quadratic_mul`, `LinearMap.exists_charpoly_eq_prod_linear_mul_quadratics`, `LinearMap.existsUnique_charpoly_eq_prod_linear_mul_quadratics`, `LinearMap.even_finrank_sub_card_roots_charpoly`
- `Module.End.exists_hasEigenvalue_of_odd_finrank`, `Module.End.exists_hasEigenvector_of_odd_finrank`, `Module.End.exists_invtSubmodule_finrank_le_two`
- `Module.End.not_hasEigenvalue_quarterTurn`, `Module.End.finrank_ne_one_of_mem_invtSubmodule_quarterTurn`, `Module.End.quarterTurn_invtSubmodule_sharp`

**Literature-linked results**

- *theorem, exact match* — Irreducibility of negative-discriminant quadratics, unique linear-times-irreducible-quadratic factorization over real closed fields, odd-dimensional real eigenvector theorem, and invariant line/plane existence. (10 declarations; Axler 2024; Horn & Johnson 2013; Lang 2002)

**Sources**: [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Ring-Homomorphism Transfer for Characteristic-Root Determinant Products

`PaperLib.LinearAlgebra.Charpoly.RootProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/RootProduct.lean) · 3 public theorems · 0 definitions · 150 lines

This module builds on the split-domain and algebraically closed characteristic-root product formula (`Matrix.det_aeval_eq_prod_roots_charpoly_of_splits` and `Matrix.det_aeval_eq_prod_roots_charpoly` in `TauCeti.LinearAlgebra.Matrix.Charpoly.Roots`) to establish universe-polymorphic ring-homomorphism transfer identities expressing `φ (det (q(A)))` as the product of `(q.map φ).eval z` over the roots `z` of `A.charpoly.map φ` (counted with algebraic multiplicity), together with the integer-to-complex specialization, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Matrix.det_aeval_map_eq_prod_roots_of_splits`: ring-homomorphism transfer `φ : R →+* K` into an integral domain `K` in which `A.charpoly.map φ` splits.
- `PaperLib.Matrix.det_aeval_map_eq_prod_roots`: ring-homomorphism transfer `φ : R →+* K` into an algebraically closed field `K`.
- `PaperLib.Matrix.intCast_det_aeval_eq_prod_roots`: specialization to integer matrices `A : Matrix n n ℤ` and polynomials `q : Polynomial ℤ` evaluated in `ℂ`.

**Literature-linked results**

- *theorem, exact match* — Ring-homomorphism transfer of det(q(A)) = ∏_{z ∈ roots(χ_A)} q(z) for split and algebraically closed targets and integer-to-complex specialization. (3 declarations; Horn & Johnson 2013; Lang 2002)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Row-Constant Matrices, Characteristic Polynomials, and Rank-One Power Iteration

`PaperLib.LinearAlgebra.Charpoly.RowConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/RowConstant.lean) · 39 public theorems · 1 definitions · 409 lines

This module develops the algebraic, spectral, and power-iteration theory of square row-constant matrices `Matrix.rowConstant m`, whose `(i, j)`-entry equals `m i` for all `i, j`:

1. **Definition and algebraic closure**: `Matrix.rowConstant m` equals the rank-at-most-one outer product `Matrix.vecMulVec m (fun _ ↦ 1)` (`Matrix.rowConstant_eq_vecMulVec`) and Mathlib's `Matrix.replicateCol n m` (`Matrix.rowConstant_eq_replicateCol`). Left multiplication by any matrix `A` preserves the row-constant family via `A * rowConstant b = rowConstant (A *ᵥ b)` (`Matrix.mul_rowConstant`), yielding explicit formulas for matrix-vector action (`Matrix.rowConstant_mulVec`), products (`Matrix.rowConstant_mul_rowConstant`), powers (`Matrix.rowConstant_sq`, `Matrix.rowConstant_pow`, `Matrix.mul_rowConstant_pow`), and traces (`Matrix.trace_rowConstant`).
2. **Characteristic polynomial and determinant**: over any commutative ring, the characteristic polynomial satisfies `(rowConstant m).charpoly = X ^ card n - C (∑ i, m i) * X ^ (card n - 1)` (`Matrix.charpoly_rowConstant_eq_sub`), factoring as `X ^ (card n - 1) * (X - C (∑ i, m i))` whenever `n` is nonempty (`Matrix.charpoly_rowConstant`), with explicit evaluation (`Matrix.eval_charpoly_rowConstant`) and determinant formula `det (z • 1 - rowConstant m) = z ^ card n - (∑ i, m i) * z ^ (card n - 1)` (`Matrix.det_smul_one_sub_rowConstant`).
3. **Left-multiplied and inverted rank-one matrices**: explicit double-sum trace formulas for `A * rowConstant b` (`Matrix.trace_mul_rowConstant`) and `A⁻¹ * rowConstant b` (`Matrix.trace_inv_mul_rowConstant`), together with exact column-cancellation identities when `IsUnit A.det`: `A⁻¹ * rowConstant (fun i ↦ A i j) = rowConstant (Pi.single j 1)` (`Matrix.inv_mul_rowConstant_col`), eigenvector fixation (`Matrix.inv_mul_rowConstant_col_mulVec_single`), and unit trace (`Matrix.trace_inv_mul_rowConstant_col_eq_one`).
4. **Nilpotency and real power-iteration convergence**: vanishing trace implies square-zero nilpotency (`Matrix.rowConstant_sq_eq_zero_of_sum_eq_zero`, `Matrix.isNilpotent_rowConstant_of_sum_eq_zero`), which is an exact characterization over integral domains (`Matrix.isNilpotent_rowConstant_iff`). Over `ℝ`, power-iteration convergence `(rowConstant m ^ k) *ᵥ v → 0` for all `v` is equivalent to `|∑ i, m i| < 1` (`Matrix.tendsto_rowConstant_pow_mulVec_iff`), extending directly to `A * rowConstant b` (`Matrix.tendsto_mul_rowConstant_pow_mulVec_iff`) and `A⁻¹ * rowConstant b` (`Matrix.tendsto_inv_mul_rowConstant_pow_mulVec_iff`), illustrated by concrete `Fin 2` witnesses for converging nonzero-trace, nilpotent nonzero, and diverging matrices.

**Main declarations**

- `Matrix.rowConstant`, `Matrix.rowConstant_def`, `Matrix.rowConstant_apply`, `Matrix.rowConstant_eq_replicateCol`, `Matrix.rowConstant_eq_vecMulVec`, `Matrix.rowConstant_zero`, `Matrix.rowConstant_add`, `Matrix.rowConstant_neg`, `Matrix.rowConstant_sub`, `Matrix.rowConstant_smul`, `Matrix.rowConstant_injective`, `Matrix.rowConstant_inj`, `Matrix.rowConstant_eq_zero_iff`
- `Matrix.rowConstant_mulVec`, `Matrix.mul_rowConstant`, `Matrix.rowConstant_mul_rowConstant`, `Matrix.rowConstant_sq`, `Matrix.rowConstant_pow`, `Matrix.trace_rowConstant`, `Matrix.mul_rowConstant_pow`
- `Matrix.charpoly_rowConstant_eq_sub`, `Matrix.charpoly_rowConstant`, `Matrix.eval_charpoly_rowConstant`, `Matrix.det_smul_one_sub_rowConstant`, `Matrix.det_rowConstant`, `Matrix.charpoly_mul_rowConstant`
- `Matrix.trace_mul_rowConstant`, `Matrix.trace_inv_mul_rowConstant`, `Matrix.inv_mul_rowConstant_col`, `Matrix.inv_mul_rowConstant_col_mulVec_single`, `Matrix.trace_inv_mul_rowConstant_col_eq_one`
- `Matrix.rowConstant_sq_eq_zero_of_sum_eq_zero`, `Matrix.isNilpotent_rowConstant_of_sum_eq_zero`, `Matrix.isNilpotent_rowConstant_iff`, `Matrix.tendsto_rowConstant_pow_mulVec_iff`, `Matrix.tendsto_mul_rowConstant_pow_mulVec_iff`, `Matrix.tendsto_inv_mul_rowConstant_pow_mulVec_iff`
- `Matrix.rowConstant_converging_witness`, `Matrix.rowConstant_nilpotent_witness`, `Matrix.rowConstant_diverging_witness`

**Literature-linked results**

- *theorem, close match* — Square row-constant matrix with (i, j) entry equal to m i. (1 declaration; Horn & Johnson 2013)
- *theorem, close match* — Rank-one outer-product representation, left-ideal multiplication law A * rowConstant b = rowConstant (A *ᵥ b), power formula, and zero-trace nilpotency. (8 declarations; Horn & Johnson 2013; Golub & Van Loan 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*


### Simple-Spectrum Matrix Perturbations and Nonreal Spectral Maxima

`PaperLib.LinearAlgebra.Charpoly.SpectrumPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/SpectrumPerturbation.lean) · 32 public theorems · 4 definitions · 1,453 lines

Flags: 1 formalization caveat

This module develops quantitative nonarchimedean simple-spectrum matrix diagonalization, Archimedean openness of simple-spectrum and separated block-diagonal conjugations over `ℂ`, and persistence of nonreal maximum-modulus roots for real polynomials together with transcendental phase rotations:

1. **Polynomial coefficient sup norm and ultrametric characteristic-polynomial perturbation**: over any seminormed ring `R`, `Polynomial.coeffSupNorm f` is `max_{0 ≤ i ≤ deg f} ‖f.coeff i‖`. Over an ultrametric normed commutative ring with `‖1‖ = 1`, `coeffSupNorm` is submultiplicative and ultrametric, yielding `Matrix.coeffSupNorm_charpoly_sub_le_of_one_le_norm` and `Matrix.one_le_norm_of_det_eq_one_ultrametric`.
2. **Quantitative nonarchimedean simple-spectrum diagonalization**: for an injective tuple `a : ι → K` (`2 ≤ Fintype.card ι`, `1 ≤ ‖Matrix.diagonal a‖`) over a complete ultrametric nontrivially normed field `K` (and any nonarchimedean local field via `TauCeti.normalizedNormedField K`), every matrix `C'` within `Matrix.diagPerturbRadius ε (Matrix.diagonal a)` of `Matrix.diagonal a` is conjugate over `K` to `Matrix.diagonal a'` with `‖w - 1‖ < ε`, `‖w⁻¹ - 1‖ < ε`, and `‖a' j - a j‖ < ε` (`Matrix.exists_conj_diagonal_of_norm_sub_lt_ultrametric`, `Matrix.exists_conj_diagonal_of_norm_sub_lt_nonarchimedean`).
3. **Archimedean simple-spectrum and block-diagonal conjugation openness (`ℂ`)**: via the inverse function theorem on exponential conjugation, every simple-spectrum diagonal matrix over `ℂ` has a neighborhood of nearby conjugates (`Matrix.isOpen_simpleSpectrum_conj_nhds`), and every separated block-diagonal matrix `fromBlocks (of fun _ _ ↦ μ₀) 0 0 Θ` with `IsUnit (Θ - μ₀ • 1)` has a `δ`-ball of nearby block-diagonal conjugates (`Matrix.exists_conj_fromBlocks_of_norm_sub_lt`).
4. **Nonreal maximum-modulus roots and transcendental rotations**: if every maximum-modulus complex root of a monic real polynomial `P` of degree `d ≥ 2` is nonreal, then the same holds on an open `coeffSupNorm`-ball of monic degree-`d` real polynomials (`Polynomial.exists_ball_forall_maxModulus_root_not_real`), yielding at least two distinct maximum-modulus complex roots (`Polynomial.exists_two_maxModulus_roots_of_forall_im_ne_zero`). Moreover, there exists `ξ > 0` avoiding integer multiples of `π` on nonzero integer polynomials without constant term (`Real.exists_pos_transcendental_over_rat_pi`), forcing nonreal unit exponentials for odd-weight phases (`Complex.exp_I_sum_im_ne_zero_of_transcendental`).

**Main declarations**

- `Polynomial.coeffSupNorm`, `Polynomial.coeffSupNorm_def`, `Polynomial.coeffSupNorm_nonneg`, `Polynomial.norm_coeff_le_coeffSupNorm`, `Polynomial.coeffSupNorm_le_iff`, `Polynomial.coeffSupNorm_zero`, `Polynomial.coeffSupNorm_C`, `Polynomial.coeffSupNorm_neg`, `Polynomial.coeffSupNorm_add_le_max`, `Polynomial.coeffSupNorm_sub_le_max`, `Polynomial.coeffSupNorm_mul_le`, `Polynomial.norm_eval_le_coeffSupNorm_mul_pow`
- `Matrix.minOffDiagSep`, `Matrix.minOffDiagSep_def`, `Matrix.minOffDiagSep_nonneg`, `Matrix.minOffDiagSep_of_subsingleton`, `Matrix.minOffDiagSep_le`, `Matrix.le_minOffDiagSep_iff`, `Matrix.minOffDiagSep_pos_iff`
- `Matrix.diagPerturbRadius`, `Matrix.diagPerturbRadius_def`, `Matrix.diagPerturbRadius_pos`
- `Matrix.coeffSupNorm_charpoly_sub_le_of_one_le_norm`, `Matrix.one_le_norm_of_det_eq_one_ultrametric`
- `Matrix.exists_conj_diagonal_of_norm_sub_lt_ultrametric`, `Matrix.exists_conj_diagonal_of_norm_sub_lt_nonarchimedean`
- `Matrix.isOpen_simpleSpectrum_conj_nhds`, `Matrix.exists_conj_fromBlocks_of_norm_sub_lt`
- `Polynomial.exists_ball_forall_maxModulus_root_not_real`, `Polynomial.exists_two_maxModulus_roots_of_forall_im_ne_zero`
- `Real.exists_pos_transcendental_over_rat_pi`, `Complex.exp_I_sum_im_ne_zero_of_transcendental`

**Literature-linked results**

- *theorem, close match* — Polynomial coefficient supremum norm, minimum off-diagonal eigenvalue separation, and quantitative simple-spectrum diagonalization radius. (3 declarations; Kato 1995; Horn & Johnson 2013)
- *theorem, close match* — Ultrametric submultiplicativity of coeffSupNorm, Lipschitz perturbation of characteristic polynomials, and quantitative ultrametric simple-spectrum diagonalization. (7 declarations; Kato 1995; Horn & Johnson 2013)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Universal Sylvester Resultant Formulas and Spectral Invariance for Kronecker Matrices

`PaperLib.LinearAlgebra.Charpoly.SylvesterResultant.Kronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/SylvesterResultant/Kronecker.lean) · 9 public theorems · 4 definitions · 440 lines

Characteristic-free Sylvester resultant identities for determinants, characteristic polynomials, and reversed characteristic polynomials of Kronecker products `A ⊗ₖ B`, Kronecker sums `A.kroneckerSum B`, and Kronecker differences `A ⊗ₖ 1 - 1 ⊗ₖ B` over arbitrary commutative rings, established by specialization from generic matrices over `ℤ[X_{i,j}, Y_{k,l}]`, together with consequent spectral-invariance theorems.

**Main declarations**

- `Matrix.det_kronecker_sub_eq_resultant`, `Matrix.det_kroneckerSum_eq_resultant`: universal Sylvester resultant formulas for `det (A ⊗ₖ 1 - 1 ⊗ₖ B)` and `det (A.kroneckerSum B)`.
- `Matrix.charpoly_kroneckerSum_eq_resultant`, `Matrix.charpoly_kronecker_sub_eq_resultant`, `Matrix.charpoly_kronecker_eq_resultant`, `Matrix.charpolyRev_kronecker_eq_resultant`: universal resultant formulas for the characteristic and reversed characteristic polynomials of Kronecker sums, differences, and products over arbitrary commutative rings.
- `Matrix.charpoly_kronecker_eq_of_charpoly_eq`, `Matrix.charpoly_kroneckerSum_eq_of_charpoly_eq`, `Matrix.charpoly_kronecker_sub_eq_of_charpoly_eq`: spectral invariance of Kronecker products, sums, and differences over arbitrary commutative rings.

**Literature-linked results**

- *theorem, exact match* — Sylvester resultant formulas for det(A ⊗ I - I ⊗ B), Kronecker sums, and Kronecker products over arbitrary commutative rings, and invariance under shared characteristic polynomials. (9 declarations; Horn & Johnson 1991; Brewer 1978; Lang 2002)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Brewer 1978](https://doi.org/10.1109/tcs.1978.1084534), *Kronecker products and matrix calculus in system theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Tensor-Product Endomorphisms, Sylvester Operators, and Integral Separation Witnesses

`PaperLib.LinearAlgebra.Charpoly.SylvesterResultant.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/SylvesterResultant/Operator.lean) · 41 public theorems · 2 definitions · 590 lines

Matrix and basis-free Sylvester operator determinants, characteristic polynomials, and unconditional bidirectional Sylvester–Rosenblum coprimality criteria over arbitrary commutative rings, tensor-product and Kronecker-sum endomorphism resultant and split formulas on finite free modules, and `2 × 2` integral vs. rational Sylvester invertibility separation and unimodular witnesses.

**Main declarations**

- `Matrix.det_sylvesterMap_eq_resultant`, `Matrix.det_sylvesterMap_eq_resultant_of_nontrivial`, `Matrix.charpoly_sylvesterMap_eq_resultant`, `Matrix.bijective_sylvesterMap_iff_isCoprime_charpoly`, `Matrix.isUnit_sylvesterMap_iff_isCoprime_charpoly`, `Matrix.surjective_sylvesterMap_iff_isCoprime_charpoly`, `Matrix.isUnit_resultant_charpoly_iff_isCoprime`: universal resultant formulas and unconditional coprimality criteria for `Matrix.sylvesterMap`.
- `LinearMap.toMatrix_tensorProduct_map`, `LinearMap.toMatrix_rTensor`, `LinearMap.toMatrix_lTensor`, `LinearMap.charpoly_tensorProduct_map_eq_resultant`, `LinearMap.reverse_charpoly_tensorProduct_map_eq_resultant`, `LinearMap.det_rTensor_add_lTensor_eq_resultant`, `LinearMap.det_rTensor_sub_lTensor_eq_resultant`, `LinearMap.charpoly_rTensor_add_lTensor_eq_resultant`, `LinearMap.charpoly_rTensor_sub_lTensor_eq_resultant`, `LinearMap.charpoly_tensorProduct_map_of_splits`, `LinearMap.charpoly_rTensor_add_lTensor_of_splits`, `LinearMap.charpoly_rTensor_sub_lTensor_of_splits`: basis-free tensor-product and Kronecker-sum characteristic polynomials and determinants on finite free modules.
- `LinearMap.homSylvester`, `LinearMap.homSylvester_def`, `LinearMap.homSylvester_apply`, `LinearMap.homSylvester_zero_zero`, `LinearMap.conj_toMatrix_homSylvester`, `LinearMap.det_homSylvester_eq_resultant`, `LinearMap.det_homSylvester_eq_resultant_of_nontrivial`, `LinearMap.charpoly_homSylvester_eq_resultant`, `LinearMap.bijective_homSylvester_iff_isCoprime_charpoly`, `LinearMap.isUnit_homSylvester_iff_isCoprime_charpoly`, `LinearMap.surjective_homSylvester_iff_isCoprime_charpoly`: basis-free homomorphism-space Sylvester operator and its resultant and coprimality equivalences.
- `Matrix.unimodularSylvesterInt`, `Matrix.unimodularSylvesterInt_def`, `Matrix.unimodularSylvesterInt_apply`, `Matrix.det_sylvesterMap_two_smul_one_zero_fin_two`, `Matrix.injective_sylvesterMap_two_smul_one_zero_fin_two`, `Matrix.bijective_sylvesterMap_two_smul_one_zero_rat_fin_two`, `Matrix.not_isCoprime_charpoly_two_smul_one_zero_fin_two`, `Matrix.not_surjective_sylvesterMap_two_smul_one_zero_fin_two`, `Matrix.charpoly_unimodularSylvesterInt`, `Matrix.isCoprime_charpoly_unimodularSylvesterInt_zero`, `Matrix.det_sylvesterMap_unimodularSylvesterInt_zero`, `Matrix.bijective_sylvesterMap_unimodularSylvesterInt_zero`, `Matrix.exists_sylvesterMap_int_rat_separation_witnesses`: `2 × 2` integral vs. rational Sylvester invertibility separation and unimodular witnesses.

**Literature-linked results**

- *theorem, exact match* — Basis-free Sylvester commutator operator X ↦ g ∘ X - X ∘ f on Hom_R(M, N) and integral unimodular Sylvester witness. (2 declarations; Horn & Johnson 1991; Brewer 1978)
- *theorem, exact match* — Sylvester resultant determinant and characteristic-polynomial identities and equivalence between Sylvester-operator invertibility and coprimality of characteristic polynomials over commutative rings. (8 declarations; Horn & Johnson 1991; Gantmacher 1984; Brewer 1978)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Brewer 1978](https://doi.org/10.1109/tcs.1978.1084534), *Kronecker products and matrix calculus in system theory*


### Nilpotent-Perturbed Invertibility and Formal-Neighborhood Sylvester Equivalences

`PaperLib.LinearAlgebra.Charpoly.SylvesterResultant.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/SylvesterResultant/Perturbation.lean) · 7 public theorems · 6 definitions · 370 lines

Reusable Layer 3 extension of `PaperLib.LinearAlgebra.Charpoly.SylvesterResultant.Operator` establishing explicit finite Neumann-series invertibility under nilpotent perturbations and formal-neighborhood invertibility for Sylvester commutator operators:

1. **Neumann series invertibility**:
- `LinearEquiv.addNilpotentPerturbation` for any `R`-linear equivalence `L₀ : M ≃ₗ[R] M` and perturbation `Δ : M →ₗ[R] M` with `(L₀⁻¹ ∘ₗ Δ) ^ N = 0`, together with explicit evaluation and Neumann-series inverse formulas.
- `LinearEquiv.addNilpotentIdealPerturbation` specializing to perturbations taking values in `I • ⊤` for a nilpotent ideal `I ^ N = ⊥`.
2. **Formal-neighborhood Sylvester equivalences**:
- `LinearMap.homSylvesterLinearEquiv` for endomorphisms with coprime characteristic polynomials on finite free `R`-modules.
- `LinearMap.homSylvesterAddNilpotent` and `LinearMap.homSylvesterBaseChangeAddNilpotent` for `I`-valued nilpotent perturbations and base changes to commutative `k`-algebras.
3. **`[Nontrivial]` `2 × 2` witnesses over `ℚ`**:
- `LinearMap.exists_sylvester_coprime_and_shared_eigenvalue_witnesses` contrasting coprime spectrum invertibility (`diag(0, 0)`, `diag(1, 1)`) against shared-eigenvalue non-bijectivity (`diag(0, 1)`, `diag(0, 2)`).

**Main declarations**

- `LinearEquiv.addNilpotentPerturbation`, `LinearEquiv.addNilpotentPerturbation_apply`, `LinearEquiv.addNilpotentPerturbation_symm_apply`, `LinearEquiv.addNilpotentIdealPerturbation`, `LinearEquiv.addNilpotentIdealPerturbation_apply`.
- `LinearMap.homSylvesterLinearEquiv`, `LinearMap.homSylvesterLinearEquiv_apply`, `LinearMap.homSylvesterAddNilpotent`, `LinearMap.homSylvesterAddNilpotent_apply`, `LinearMap.homSylvesterBaseChangeAddNilpotent`, `LinearMap.homSylvesterBaseChangeAddNilpotent_apply`, `LinearMap.exists_sylvester_coprime_and_shared_eigenvalue_witnesses`.

**Literature-linked results**

- *theorem, close match* — Explicit finite Neumann-series linear equivalences under nilpotent perturbations and coprime-charpoly Sylvester equivalences with nilpotent-ideal deformations. (5 declarations; Horn & Johnson 1991; Lam 1999)
- *theorem, close match* — Neumann-series inverse formulas and contrast between coprime-spectrum invertibility and shared-eigenvalue singularity for Sylvester operators. (5 declarations; Horn & Johnson 1991; Lam 1999)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Kronecker Products, Sums, and Differences: Homogenized Reversal and Split Formulas

`PaperLib.LinearAlgebra.Charpoly.SylvesterResultant.Splits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/SylvesterResultant/Splits.lean) · 10 public theorems · 6 definitions · 481 lines

Bivariate homogenized reversal polynomials (`Polynomial.homogenizeRev`) and split-spectrum root-product factorizations for the characteristic polynomials of Kronecker products `A ⊗ₖ B`, Kronecker sums `A.kroneckerSum B`, and Kronecker differences `A ⊗ₖ 1 - 1 ⊗ₖ B` over integral domains, proved via upper triangularization over the algebraic closure of the fraction field.

**Main declarations**

- `Polynomial.homogenizeRev`, `Polynomial.homogenizeRev_def`, `Polynomial.coeff_homogenizeRev`, `Polynomial.homogenizeRev_zero`, `Polynomial.natDegree_homogenizeRev_le`, `Polynomial.map_homogenizeRev`, `Polynomial.eval_C_homogenizeRev`, `Polynomial.eval_C_homogenizeRev_reflect`: bivariate homogenized reversal polynomial in `R[X][X]` and its evaluation and functoriality API.
- `Matrix.charpoly_kronecker_of_splits`, `Matrix.charpoly_kroneckerSum_of_splits`, `Matrix.charpoly_kronecker_sub_of_splits`: split root-product factorizations for Kronecker products, Kronecker sums, and Kronecker differences over arbitrary integral domains.

**Literature-linked results**

- *theorem, close match* — Bivariate homogenized reversal polynomial in R[X][Y] underlying resultant factorizations of Kronecker products. (1 declaration; Lang 2002)
- *theorem, exact match* — Factorization of χ_{A ⊗ B}, χ_{A ⊕ B}, and χ_{A ⊗ I - I ⊗ B} into pairwise products, sums, and differences of eigenvalues when χ_A and χ_B split. (5 declarations; Horn & Johnson 1991; Brewer 1978)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Brewer 1978](https://doi.org/10.1109/tcs.1978.1084534), *Kronecker products and matrix calculus in system theory*


### Symmetric and Kernel-Equivariant Matrix Rank via Characteristic Polynomials

`PaperLib.LinearAlgebra.Charpoly.SymmetricRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/SymmetricRank.lean) · 14 public theorems · 2 definitions · 653 lines

Over an arbitrary field `K`, this module develops Mulmuley's (1987) characterization of matrix rank via the root multiplicity of `0` in the characteristic polynomial of `diag(1, X, ..., X ^ (m - 1)) * M` over `K[X]`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) whenever `M` and `Mᵀ` share the same right kernel (`∀ v, M *ᵥ v = 0 ↔ Mᵀ *ᵥ v = 0`) and specialized to symmetric matrices and rectangular symmetric block lifts:

1. **Nonzero rank-size principal minor**: `PaperLib.Matrix.exists_principalMinor_ne_zero_of_mulVec_eq_zero_iff` and `PaperLib.Matrix.exists_principalMinor_ne_zero_of_isSymm` construct a principal submatrix of size `M.rank` with nonzero determinant.
2. **Unique minimum-index-sum rank-size principal minor**: `PaperLib.Matrix.exists_unique_min_sum_principalMinor_ne_zero_of_mulVec_eq_zero_iff` and `PaperLib.Matrix.isSymm_exists_unique_min_sum_principalMinor_ne_zero` show that the greedy row-pivot subset `s` of size `M.rank` satisfies `M.principalMinor s ≠ 0` and strictly minimizes `∑ i ∈ t, (i : ℕ)` among all `t` of cardinality `M.rank` with `M.principalMinor t ≠ 0`.
3. **Mulmuley's characteristic-polynomial rank theorem and rectangular block lift**: `PaperLib.Matrix.rootMultiplicity_zero_charpoly_diagonal_pow_mul_map_C_of_mulVec_eq_zero_iff`, `PaperLib.Matrix.rootMultiplicity_zero_charpoly_diagonal_pow_mul_map_C_of_isSymm`, `PaperLib.Matrix.natDegree_eq_rank_of_charpoly_diagonal_pow_mul_map_C_of_mulVec_eq_zero_iff`, `PaperLib.Matrix.natDegree_eq_rank_of_charpoly_diagonal_pow_mul_map_C_of_isSymm`, and `PaperLib.Matrix.natDegree_eq_two_mul_rank_of_charpoly_diagonal_pow_mul_blockSymm`.
4. **Boundary cases and sharpness**: `PaperLib.Matrix.rootMultiplicity_zero_charpoly_diagonal_pow_mul_zero`, `PaperLib.Matrix.rootMultiplicity_zero_charpoly_diagonal_pow_mul_one`, and `PaperLib.Matrix.exists_not_isSymm_charpoly_diagonal_pow_mul_ne`.

**Main results**

- `PaperLib.Matrix.exists_principalMinor_ne_zero_of_mulVec_eq_zero_iff`, `PaperLib.Matrix.exists_principalMinor_ne_zero_of_isSymm`: existence of a nonzero principal minor of cardinality `M.rank` under right-kernel symmetry (`M *ᵥ v = 0 ↔ Mᵀ *ᵥ v = 0`) and for symmetric matrices.
- `PaperLib.Matrix.exists_unique_min_sum_principalMinor_ne_zero_of_mulVec_eq_zero_iff`, `PaperLib.Matrix.isSymm_exists_unique_min_sum_principalMinor_ne_zero`: the greedy row-pivot subset uniquely minimizes the index sum among nonzero `M.rank × M.rank` principal minors.
- `PaperLib.Matrix.rootMultiplicity_zero_charpoly_diagonal_pow_mul_map_C_of_mulVec_eq_zero_iff`, `PaperLib.Matrix.rootMultiplicity_zero_charpoly_diagonal_pow_mul_map_C_of_isSymm`, `PaperLib.Matrix.natDegree_eq_rank_of_charpoly_diagonal_pow_mul_map_C_of_mulVec_eq_zero_iff`, `PaperLib.Matrix.natDegree_eq_rank_of_charpoly_diagonal_pow_mul_map_C_of_isSymm`: Mulmuley's characteristic-polynomial rank theorem for kernel-symmetric and symmetric square matrices.
- `PaperLib.Matrix.isSymm_reindex_fromBlocks_zero_transpose`, `PaperLib.Matrix.rank_reindex_fromBlocks_zero_transpose`, `PaperLib.Matrix.natDegree_eq_two_mul_rank_of_charpoly_diagonal_pow_mul_blockSymm`: symmetric block lift for rectangular matrices `F` of rank `rank F` via `(0, F; Fᵀ, 0)`.
- `PaperLib.Matrix.rootMultiplicity_zero_charpoly_diagonal_pow_mul_zero`, `PaperLib.Matrix.rootMultiplicity_zero_charpoly_diagonal_pow_mul_one`, `PaperLib.Matrix.exists_not_isSymm_charpoly_diagonal_pow_mul_ne`: boundary specializations at `0` and `1` and non-symmetric sharpness counterexample on `Fin 2` over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Unique minimum-weight nonsingular principal minor theorem and Mulmuley's characteristic-polynomial rank identity for symmetric and rectangular block-lifted matrices over arbitrary fields. (7 declarations; Mulmuley 1987)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*; [Mulmuley 1987](https://doi.org/10.1007/bf02579205), *A fast parallel algorithm to compute the rank of a matrix over an arbitrary field*


### Taussky–Zassenhaus Symmetric Intertwiners, Quadratic-Residue Normal Bases, and Companion Symmetry

`PaperLib.LinearAlgebra.Charpoly.TausskyZassenhaus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Charpoly/TausskyZassenhaus.lean) · 25 public theorems · 3 definitions · 869 lines

Over any field $K$, a monic $p \in K[X]$ of degree $s$ assigns to each functional $\varphi : K[X]/(p) \to_K K$ on `AdjoinRoot p` the symmetric Hankel matrix `Matrix.companionIntertwiner s p φ` with $(i, j)$-entry $\varphi(\alpha^{i + j})$ ($\alpha = \mathrm{AdjoinRoot.root}\,p$). This module develops:

- classification and automatic symmetry of companion transpose intertwiners, invertibility for irreducible $p$, and Taussky–Zassenhaus with $s - 1$ linear constraints;
- quadratic-residue Frobenius normal bases for finite fields with $|F| \equiv 3 \pmod 4$;
- shift and Frobenius bilinear symmetries for companion matrices ($\mathbb{N}$-powers and `Matrix.companionGL` $\mathbb{Z}$-powers) plus concrete witnesses over $\mathbb{Q}$ and $\mathbb{F}_3$.

**Main declarations**

- `Matrix.companionIntertwiner`, `Matrix.companionIntertwinerLinearMap`, `Matrix.isSymm_companionIntertwiner`, `Matrix.companionIntertwiner_mul_companion`, `Matrix.injective_companionIntertwinerLinearMap`, `Matrix.ker_companionIntertwinerLinearMap`, `Matrix.isSymm_of_mul_companion_eq_transpose_mul`, `Matrix.exists_companionIntertwiner_of_mul_companion_eq`, `Matrix.mul_companion_eq_transpose_mul_iff_exists_companionIntertwiner`: Hankel intertwiners and classification.
- `Matrix.isUnit_det_companionIntertwiner_of_irreducible`, `Matrix.exists_isSymm_isUnit_det_intertwine_companion_of_constraints`, `Matrix.exists_isSymm_isUnit_det_intertwine_of_similar_companion`: invertibility and Taussky–Zassenhaus with $s - 1$ constraints.
- `FiniteField.exists_basis_frobenius_quadraticResidues`, `FiniteField.exists_normalBasis_quadraticResidues`: quadratic-residue Frobenius normal bases.
- `Matrix.dotProduct_pow_mulVec_shift`, `Matrix.dotProduct_companion_pow_shift`, `Matrix.dotProduct_zpow_mulVec_shift`, `Matrix.dotProduct_companionGL_zpow_shift`, `Matrix.dotProduct_companion_pow_frobenius_of_constraints`, `Matrix.exists_taussky_symm_shift_frobenius`: companion shift and Frobenius symmetries.
- `Matrix.companionIntertwiner_rat_sq_add_one_witness`, `Matrix.exists_nonzero_singular_companionIntertwiner_X_sq`, `Matrix.taussky_zmod_three_witness`: positive, sharpness, and finite-field witnesses.

**Literature-linked results**

- *theorem, exact match* — Symmetric Hankel matrix S_{i,j} = φ(α^{i+j}) intertwining the Frobenius companion matrix C(p) with its transpose. (2 declarations; Taussky & Zassenhaus 1959; Horn & Johnson 2013)
- *theorem, exact match* — Automatic symmetry and Hankel classification of companion transpose intertwiners, nonsingularity for nonzero functionals when p is irreducible, and quadratic-residue normal bases over finite fields. (8 declarations; Taussky & Zassenhaus 1959; Horn & Johnson 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gantmacher 1984](https://openalex.org/W2128978199), *The Theory of Matrices*; [Taussky & Zassenhaus 1959](https://doi.org/10.2140/pjm.1959.9.893), *On the similarity transformation between a matrix and its transpose*


