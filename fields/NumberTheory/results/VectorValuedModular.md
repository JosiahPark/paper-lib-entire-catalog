# Vector Valued Modular

Area `PaperLib.NumberTheory.VectorValuedModular` of DeepMind's PaperLib: 3 modules, 170 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 102 | Vector-Valued Modular and Cusp Forms for $\mathrm{SL}_2(\mathbb{Z})$ |
| `DimensionFormula` | 36 | The Skoruppa–Borcherds–Freitag Dimension Formula for Vector-Valued Modular Forms |
| `SpectralAlpha` | 32 | Spectral Phase Invariant $\alpha(M)$ of Finite-Order Complex Endomorphisms |

### Vector-Valued Modular and Cusp Forms for $\mathrm{SL}_2(\mathbb{Z})$

`PaperLib.NumberTheory.VectorValuedModular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/VectorValuedModular/Basic.lean) · 102 public theorems · 22 definitions · 1,041 lines

For a complex vector space $V$ and representation $\rho : \mathrm{SL}_2(\mathbb{Z}) \to \mathrm{End}_{\mathbb{C}}(V)$, a holomorphic vector-valued modular form of weight $k \in \mathbb{Z}$ is a map $F : \mathbb{H} \to V$ satisfying $F(M \cdot \tau) = (c\tau + d)^k \rho(M)(F(\tau))$ for all $M \in \mathrm{SL}_2(\mathbb{Z})$ and $\tau \in \mathbb{H}$ such that every scalar pairing $\tau \mapsto \ell(F(\tau))$ ($\ell \in V^*$) is holomorphic on $\mathbb{H}$ and bounded as $\mathrm{Im}(\tau) \to \infty$ (or vanishes as $\mathrm{Im}(\tau) \to \infty$ for cusp forms). Slashing $\ell \circ F$ by $M$ pulls $\ell$ back along $\rho(M)$, so growth at $\infty$ controls every cusp, yielding equivariant functoriality, level-one scalar equivalences, descent to $\ker \rho$, finite-dimensionality for finite-image $\rho$ on finite-dimensional $V$, low-weight classification ($M_k(\rho) = 0$ for $k < 0$, $M_0(\rho) \simeq_{\mathbb{C}} V^\rho$, $S_0(\rho) = 0$), and central parity reduction onto $\ker(\rho(-I) - (-1)^k \mathrm{id}_V)$.

**Main declarations**

- `ModularForm.VectorValuedModularForm`, `ModularForm.VectorValuedCuspForm`, `ModularForm.VectorValuedCuspForm.toModularFormₗ`, `ModularForm.forall_dual_mdiff_iff`, `ModularForm.forall_dual_isBoundedAtImInfty_iff`, `ModularForm.forall_dual_isZeroAtImInfty_iff`, `ModularForm.VectorValuedModularForm.ofPi`, `ModularForm.VectorValuedCuspForm.ofPi`.
- `ModularForm.VectorValuedModularForm.mapₗ`, `ModularForm.VectorValuedCuspForm.mapₗ`, `ModularForm.VectorValuedModularForm.mapLinearEquiv`, `ModularForm.VectorValuedCuspForm.mapLinearEquiv`, `ModularForm.vectorValuedModularFormOneEquiv`, `ModularForm.vectorValuedCuspFormOneEquiv`, `ModularForm.finiteIndex_ker_of_finite_range`, `ModularForm.VectorValuedModularForm.dualComponent`, `ModularForm.VectorValuedCuspForm.dualComponent`, `ModularForm.finiteDimensional_vectorValuedModularForm`, `ModularForm.finiteDimensional_vectorValuedCuspForm`.
- `ModularForm.eq_zero_of_forall_dual_eq_zero`, `ModularForm.subsingleton_vectorValuedModularForm_of_neg`, `ModularForm.vectorValuedModularFormZeroEquiv`, `ModularForm.subsingleton_vectorValuedCuspForm_zero`, `ModularForm.VectorValuedModularForm.central_parity`, `ModularForm.centralParitySubmodule`, `ModularForm.centralParityRep`, `ModularForm.centralParityModularFormEquiv`, `ModularForm.centralParityCuspFormEquiv`, `ModularForm.subsingleton_vectorValuedModularForm_of_neg_central`.

**Literature-linked results**

- *theorem, exact match* — Vector-valued cusp forms, vanishing at infinity, and modular linear equivalences (45 declarations; Knopp & Mason 2003; Marks & Mason 2010)
- *theorem, exact match* — Vector-valued modular forms for SL(2, Z) representations, finite-dimensionality, and central parity submodules (57 declarations; Candelori & Franc 2017; Borcherds 2000; Knopp & Mason 2003)

**Sources**: [Knopp & Mason 2003](https://doi.org/10.4064/aa110-2-2), *On vector-valued modular forms and their Fourier coefficients*; [Marks & Mason 2010](https://doi.org/10.1112/jlms/jdq020), *Structure of the module of vector-valued modular forms*; [Candelori & Franc 2017](https://doi.org/10.1142/s179304211750004x), *Vector-valued modular forms and the modular orbifold of elliptic curves*; [Borcherds 2000](https://doi.org/10.1215/s0012-7094-00-10424-3), *Reflection groups of Lorentzian lattices*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*


### The Skoruppa–Borcherds–Freitag Dimension Formula for Vector-Valued Modular Forms

`PaperLib.NumberTheory.VectorValuedModular.DimensionFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/VectorValuedModular/DimensionFormula.lean) · 36 public theorems · 6 definitions · 975 lines

For a finite-dimensional complex vector space $V$, a finite-image representation $\rho : \mathrm{SL}_2(\mathbb{Z}) \to \mathrm{End}_{\mathbb{C}}(V)$, and an integer weight $k \ge 2$ satisfying $\rho(-1) = (-1)^k \cdot 1$, this module proves the Skoruppa–Borcherds–Freitag dimension formula for `ModularForm.VectorValuedModularForm` and `ModularForm.VectorValuedCuspForm`, derives its trace-form, weight-$2$, Eisenstein-codimension, and parity-unrestricted corollaries, and proves unconditional base cases (under standard Lean axioms) and hypothesis-sharpness counterexamples.

**Main declarations**

- `ModularForm.sq_exp_quarter_smul_map_S`, `ModularForm.cube_exp_neg_sixth_smul_map_ST_inv`, `ModularForm.sq_exp_neg_sixth_smul_map_ST_inv`, `ModularForm.exists_pos_pow_map_T_eq_one`, `ModularForm.isOfFinOrder_map_T`, `ModularForm.modularDimensionRhs`, `ModularForm.cuspDimensionRhs`, `ModularForm.modularDimensionRhs_eq_alphaOrder`, `ModularForm.cuspDimensionRhs_eq_alphaOrder`, `ModularForm.invariantsCentralParityTwoEquiv`, `ModularForm.finrank_centralParitySubmodule`: monodromy orders and standard Lean axioms trace reductions.
- `ModularForm.finrank_vectorValuedModularForm_and_cuspForm`: canonical Skoruppa–Borcherds–Freitag dimension theorem for $M_k(\rho)$ and $S_k(\rho)$ ($k \ge 2$).
- `ModularForm.finrank_vectorValuedModularForm`, `ModularForm.finrank_vectorValuedCuspForm`, `ModularForm.finrank_vectorValuedCuspForm_two`, `ModularForm.finrank_vectorValuedCuspForm_two_eq_alphaOrder`, `ModularForm.finrank_vectorValuedModularForm_sub_cuspForm`, `ModularForm.finrank_vectorValuedModularForm_unrestricted`, `ModularForm.finrank_vectorValuedCuspForm_unrestricted`: dimension corollaries.
- `ModularForm.finrank_vectorValuedModularForm_one_of_even`, `ModularForm.finrank_vectorValuedModularForm_one_eq_rhs`, `ModularForm.finrank_vectorValuedCuspForm_one_eq_rhs`, `ModularForm.subsingleton_cuspForm_gamma_two_of_le_five`, `ModularForm.subsingleton_vectorValuedCuspForm_two_of_gamma_le_ker`, `ModularForm.finrank_vectorValuedCuspForm_two_eq_zero_of_gamma_le_ker`: base cases (under standard Lean axioms).
- `ModularForm.finrank_vectorValuedModularForm_one_thirteen_ne_rhs`, `ModularForm.finrank_vectorValuedModularForm_one_neg_twentyFour_ne_rhs`, `ModularForm.symSqRep`, `ModularForm.not_isOfFinOrder_symSqRep_T`, `ModularForm.not_finite_range_symSqRep`, `ModularForm.subsingleton_vectorValuedModularForm_symSqRep`, `ModularForm.subsingleton_vectorValuedCuspForm_symSqRep`, `ModularForm.finrank_vectorValuedModularForm_symSqRep_twelve_ne_rhs`: sharpness (under standard Lean axioms).

**Literature-linked results**

- *theorem, exact match* — Skoruppa-Borcherds-Freitag dimension formula for vector-valued modular and cusp forms M_k(rho) and S_k(rho) of finite-image SL(2, Z) representations (1 declaration; Eholzer & Skoruppa 1995; Borcherds 2000; Skoruppa & Zagier 1988)
- *theorem, close match* — Symmetric-square counterexamples for infinite-image SL(2, Z) representations (7 declarations; Eholzer & Skoruppa 1995; Marks & Mason 2010)
- *theorem, exact match* — Riemann-Roch dimension formulas, low-weight restrictions, and boundary cases for vector-valued modular forms (28 declarations; Eholzer & Skoruppa 1995; Borcherds 2000; Skoruppa & Zagier 1988)

**Sources**: [Eholzer & Skoruppa 1995](https://doi.org/10.1007/bf02099466), *Modular invariance and uniqueness of conformal characters*; [Borcherds 2000](https://doi.org/10.1215/s0012-7094-00-10424-3), *Reflection groups of Lorentzian lattices*; [Skoruppa & Zagier 1988](https://doi.org/10.1007/bf01394347), *Jacobi forms and a certain space of modular forms*; [Marks & Mason 2010](https://doi.org/10.1112/jlms/jdq020), *Structure of the module of vector-valued modular forms*; [Bruinier 2002](https://doi.org/10.1007/b83278), *Borcherds Products on O(2, l) and Chern Classes of Heegner Divisors*; [Freitag 1990](https://doi.org/10.1007/978-3-662-02638-0), *Hilbert Modular Forms*


### Spectral Phase Invariant $\alpha(M)$ of Finite-Order Complex Endomorphisms

`PaperLib.NumberTheory.VectorValuedModular.SpectralAlpha` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/VectorValuedModular/SpectralAlpha.lean) · 32 public theorems · 8 definitions · 897 lines

Flags: 1 formalization caveat

This module formalizes the intrinsic spectral phase invariant $\alpha(M) = \sum_{j=0}^{m-1} (j / m) \dim_{\mathbb{C}} \ker(M - e^{2\pi i j / m} \cdot 1)$ attached to $M \in \mathrm{End}_{\mathbb{C}}(V)$ at $m = \mathrm{ord}(M)$ ($\alpha(M) = 0$ when $M$ is not of finite order), proves its exponent-independence across all positive multiples of $\mathrm{ord}(M)$ together with conjugation invariance and product additivity, and establishes closed-form trace formulas for $M^2 = 1$ and $M^3 = 1$ via Lagrange spectral idempotents.

**Main declarations**

- `LinearMap.spectralAlpha`, `LinearMap.spectralAlpha_def`: intrinsic spectral phase invariant.
- `LinearMap.spectralAlpha_eq_sum_of_pow_eq_one`, `LinearMap.spectralAlpha_one`, `LinearMap.spectralAlpha_of_not_isOfFinOrder`, `LinearMap.spectralAlpha_of_subsingleton`, `LinearMap.spectralAlpha_conj`, `LinearMap.spectralAlpha_prodMap`, `LinearMap.spectralAlpha_exp_smul_one`, `LinearMap.spectralAlpha_neg_one`: exponent-independence, conjugation invariance, direct-sum additivity, and scalar-operator evaluation.
- `LinearMap.alphaOrderTwo`, `LinearMap.alphaOrderTwo_def`, `LinearMap.alphaOrderTwo_zero`, `LinearMap.alphaOrderTwo_add`, `LinearMap.alphaOrderTwo_sum`, `LinearMap.alphaOrderTwo_neg_one`, `LinearMap.alphaOrderThree`, `LinearMap.alphaOrderThree_def`, `LinearMap.alphaOrderThree_zero`, `LinearMap.alphaOrderThree_add`, `LinearMap.alphaOrderThree_sum`, `LinearMap.alphaOrderThree_exp_two_pi_I_div_three`: closed-form order-$2$ and order-$3$ functions.
- `LinearMap.spectralAlpha_eq_finrank_ker_add_one_div_two`, `LinearMap.isCompl_ker_sub_one_ker_add_one`, `LinearMap.finrank_eq_finrank_ker_sub_one_add_ker_add_one`, `LinearMap.trace_eq_finrank_sub_of_pow_two_eq_one`, `LinearMap.spectralAlpha_of_pow_two_eq_one`, `LinearMap.spectralAlpha_eq_of_pow_three_eq_one`, `LinearMap.isInternal_eigenspaces_of_pow_three_eq_one`, `LinearMap.finrank_eq_sum_eigenspaces_of_pow_three_eq_one`, `LinearMap.trace_eq_of_pow_three_eq_one`, `LinearMap.trace_sq_eq_of_pow_three_eq_one`, `LinearMap.spectralAlpha_of_pow_three_eq_one`: eigenspace and trace formulas for $M^2 = 1$ and $M^3 = 1$.
- `LinearMap.exists_order_two_spectralAlpha_witness`, `LinearMap.exists_order_three_spectralAlpha_witness`: non-scalar witnesses on `Fin 2 → ℂ`.

**Literature-linked results**

- *theorem, exact match* — Closed-form trace formulas for the spectral phase invariant at elliptic orders 2 and 3 (10 declarations; Borcherds 2000; Eholzer & Skoruppa 1995)
- *theorem, exact match* — Spectral phase invariant alpha(M) for finite-order complex endomorphisms (22 declarations; Borcherds 2000; Bruinier 2002)

**Sources**: [Borcherds 2000](https://doi.org/10.1215/s0012-7094-00-10424-3), *Reflection groups of Lorentzian lattices*; [Eholzer & Skoruppa 1995](https://doi.org/10.1007/bf02099466), *Modular invariance and uniqueness of conformal characters*; [Bruinier 2002](https://doi.org/10.1007/b83278), *Borcherds Products on O(2, l) and Chern Classes of Heegner Divisors*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


