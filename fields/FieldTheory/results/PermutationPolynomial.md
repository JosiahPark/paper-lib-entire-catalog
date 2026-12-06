# Permutation Polynomial

Area `PaperLib.FieldTheory.PermutationPolynomial` of DeepMind's PaperLib: 3 modules, 109 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompositionalInverse` | 38 | Compositional Inverses of Permutation Polynomials |
| `Equivalence` | 36 | Linear Equivalence, Quasi-Multiplicative Equivalence, and Additive Radicals |
| `LocalMethod` | 35 | Wu–Yuan's Local-Method Permutation Criterion and Compositional Inverse |

### Compositional Inverses of Permutation Polynomials

`PaperLib.FieldTheory.PermutationPolynomial.CompositionalInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PermutationPolynomial/CompositionalInverse.lean) · 38 public theorems · 3 definitions · 584 lines

This module develops the theory of compositional inverses of univariate permutation polynomials over general semirings, finite semirings, and finite fields, together with iterated polynomial composition and $q$-linearized inversion:

1. **Pointwise compositional inverses (`FiniteField.IsCompositionalInverse`)**: the relation $\forall x \in R,\, g(f(x)) = x$ over any semiring $R$, and over any finite semiring $R$ the deduction that both $f$ and $g$ are permutation polynomials together with left–right symmetry `IsCompositionalInverse f g ↔ IsCompositionalInverse g f`.
2. **Modular characterizations and canonical reduced inverse (`Polynomial.IsPermutation.compInv`)**: equivalence of `IsCompositionalInverse f g` over a finite field $K$ ($|K| = q$) with $(g \circ f) \bmod (X^q - X) = X$ and with $(X^q - X) \mid (g \circ f - X)$; construction of the canonical reduced compositional inverse `hf.compInv` of natural degree $< |K|$ by lifting `hf.toEquiv.symm` across `FiniteField.quotientXPowCardSubXAlgEquiv`; two-sided evaluation, uniqueness modulo $X^{|K|} - X$, involutivity of `compInv`, and concrete positive and negative witnesses over `ZMod 5`.
3. **Iterated composition and $q$-linearized compositional inverses (`Polynomial.iterComp`)**: recursive $k$-fold composition $f^{\langle k \rangle}$, compatibility with functional iteration, closure of `IsPermutation` and `IsQLinearized`, and proof that every $q$-linearized permutation polynomial over a finite commutative ring/semiring (with Frobenius-additive $q$-th powers) admits a $q$-linearized two-sided compositional inverse given by `iterComp f (orderOf hf.toEquiv - 1)`.

**Main declarations**

- `FiniteField.IsCompositionalInverse`, `FiniteField.IsCompositionalInverse.isPermutation_left`, `FiniteField.IsCompositionalInverse.isPermutation_right`, `FiniteField.IsCompositionalInverse.symm`, `FiniteField.isCompositionalInverse_comm`: compositional inverse predicate, finite-carrier permutation closure, and symmetry.
- `FiniteField.isCompositionalInverse_iff_modByMonic_eq_X`, `FiniteField.isCompositionalInverse_iff_X_pow_card_sub_X_dvd`: congruence and divisibility characterizations modulo $X^{|K|} - X$.
- `Polynomial.IsPermutation.compInv`, `Polynomial.IsPermutation.natDegree_compInv_lt`, `Polynomial.IsPermutation.eval_compInv`, `Polynomial.IsPermutation.eval_compInv_right`, `Polynomial.IsPermutation.isCompositionalInverse_compInv`, `Polynomial.IsPermutation.isPermutation_compInv`, `Polynomial.IsPermutation.modByMonic_eq_compInv_of_isCompositionalInverse`, `Polynomial.IsPermutation.eq_compInv_of_isCompositionalInverse_of_natDegree_lt`, `Polynomial.IsPermutation.compInv_compInv`: canonical reduced compositional inverse over a finite field, degree bound, uniqueness, and involutivity.
- `Polynomial.iterComp`, `Polynomial.eval_iterComp`, `Polynomial.IsPermutation.iterComp`, `Polynomial.IsQLinearized.iterComp`, `Polynomial.IsQLinearized.exists_isQLinearized_compositionalInverse`, `Polynomial.IsQLinearized.exists_isQLinearized_natCard_compositionalInverse`: iterated polynomial composition and $q$-linearized compositional inversion via finite-group order.
- `FiniteField.isCompositionalInverse_X_pow_three_zmod_five`, `FiniteField.not_exists_isCompositionalInverse_X_sq_zmod_five`: concrete positive and negative witnesses on `ZMod 5`.

**Literature-linked results**

- *theorem, close match* — Closure of q-linearized permutation polynomials under iterated composition and existence of q-linearized compositional inverses over finite fields. (5 declarations; Wu & Liu 2013)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Wu & Liu 2013](https://doi.org/10.1016/j.ffa.2013.03.003), *Linearized polynomials over finite fields revisited*; [Hou 2014](https://doi.org/10.1016/j.ffa.2014.10.001), *Permutation polynomials over finite fields — A survey of recent advances*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*


### Linear Equivalence, Quasi-Multiplicative Equivalence, and Additive Radicals

`PaperLib.FieldTheory.PermutationPolynomial.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PermutationPolynomial/Equivalence.lean) · 36 public theorems · 4 definitions · 856 lines

This module develops the equivalence relations and structural invariants used to classify and separate families of permutation polynomials over finite fields:

1. **Linear equivalence (`FiniteField.IsLinearlyEquivalent`)**: two polynomials $f, g \in K[X]$ over a field $K$ are linearly equivalent if $f(x) = A_2(g(A_1(x)))$ for all $x \in K$ for some $\mathrm{char}(K)$-linearized permutation polynomials $A_1, A_2 \in K[X]$. We establish reflexivity, transitivity, preservation of `Polynomial.IsPermutation`, symmetry and `Equivalence` over finite fields via iterated composition in `Equiv.Perm K`, single-class collapse of $\mathrm{char}(K)$-linearized permutation polynomials, and reduction of characteristic-power monomial scalings $a \cdot g(b x^{p^k})$ to linear equivalence.
2. **Quasi-multiplicative equivalence (`FiniteField.IsQMEquivalent`)**: over a field $K$ of finite cardinality $q = |K|$, $f, g \in K[X]$ are quasi-multiplicatively (QM) equivalent if $f(x) = a \cdot g(b x^d)$ for all $x \in K$ for some $1 \le d \le q - 2$ with $\gcd(d, q - 1) = 1$ and $a, b \in K^\times$. We establish reflexivity (for $q \ge 3$), symmetry, transitivity, `Equivalence` (for $q \ge 3$), and preservation of `Polynomial.IsPermutation`.
3. **Additive radical (`FiniteField.additiveRadical`) and inequivalence engines**: for a polynomial $f \in R[X]$ over a ring $R$, the additive radical $\mathrm{Rad}_+(f) = \{x \in R \mid \forall y \in R,\, f(x + y) = f(x) + f(y)\}$ measures the directions along which $f$ acts additively. Over finite fields, $|\mathrm{Rad}_+(f)|$ is an invariant of linear equivalence; $\mathrm{Rad}_+(L) = K$ for $\mathrm{char}(K)$-linearized $L$; for $f(x) = L(x) + \Phi(x)^s$ with surjective $F$-linear $\Phi : E \to F$ and non-additive $s$-th power on $F$, $\mathrm{Rad}_+(f) = \ker(\Phi)$; and for non-additive binomial perturbations $c X^s + L$ ($c \neq 0$), $\mathrm{Rad}_+(c X^s + L) = \{0\}$.
4. **Two-character subfield-homogeneity separation and witnesses**: cyclic-generator character separation on $F^\times$ (`FiniteField.exists_ne_zero_pow_ne_self_of_not_dvd`, `FiniteField.subfield_homogeneity_dichotomy`, `FiniteField.subfield_homogeneity_eq`) for proving QM-inequivalence of subspace-power perturbation families, together with concrete witnesses on `ZMod 5` separating linear equivalence from QM-equivalence.

**Main declarations**

- `Polynomial.IsQLinearized.comp_ringChar`: closure of $\mathrm{char}(K)$-linearized polynomials in $K[X]$ under polynomial composition over any field $K$.
- `FiniteField.IsLinearlyEquivalent`, `FiniteField.IsLinearlyEquivalent.refl`, `FiniteField.IsLinearlyEquivalent.symm`, `FiniteField.IsLinearlyEquivalent.trans`, `FiniteField.equivalence_isLinearlyEquivalent`, `FiniteField.IsLinearlyEquivalent.isPermutation_iff`, `FiniteField.isLinearlyEquivalent_of_isQLinearized_ringChar`, `FiniteField.isLinearlyEquivalent_of_eval_eq_mul_pow_ringChar`: linear equivalence of polynomials, equivalence-relation laws, permutation invariance, and linearized/Frobenius-monomial criteria.
- `FiniteField.IsQMEquivalent`, `FiniteField.IsQMEquivalent.refl`, `FiniteField.IsQMEquivalent.symm`, `FiniteField.IsQMEquivalent.trans`, `FiniteField.equivalence_isQMEquivalent`, `FiniteField.IsQMEquivalent.isPermutation_iff`: quasi-multiplicative equivalence, equivalence-relation laws, and permutation invariance.
- `FiniteField.additiveRadical`, `FiniteField.eval_add_of_isQLinearized_ringChar`, `FiniteField.additiveRadical_of_isQLinearized_ringChar`, `FiniteField.natCard_additiveRadical_eq_of_isLinearlyEquivalent`, `FiniteField.ker_subset_additiveRadical_of_add`, `FiniteField.additiveRadical_eq_ker_of_surjective_of_not_add_pow`, `FiniteField.additiveRadical_C_mul_X_pow_add_eq_singleton_zero`, `FiniteField.additiveRadical_X_pow_add_eq_singleton_zero`: additive radical, cardinality invariance under linear equivalence, and exact kernel/singleton evaluations.
- `FiniteField.exists_ne_zero_pow_ne_self_of_not_dvd`, `FiniteField.subfield_homogeneity_dichotomy`, `FiniteField.subfield_homogeneity_eq`: two-character subfield-homogeneity dichotomy and coefficient identification over finite base fields.
- `FiniteField.isQMEquivalent_X_pow_three_X_zmod_five`, `FiniteField.not_isLinearlyEquivalent_X_pow_three_X_zmod_five`, `FiniteField.isLinearlyEquivalent_two_mul_X_pow_five_X_zmod_five`, `FiniteField.not_isQMEquivalent_X_add_one_X_zmod_five`: concrete positive and negative equivalence witnesses over `ZMod 5`.

**Sources**: [Hou 2014](https://doi.org/10.1016/j.ffa.2014.10.001), *Permutation polynomials over finite fields — A survey of recent advances*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*


### Wu–Yuan's Local-Method Permutation Criterion and Compositional Inverse

`PaperLib.FieldTheory.PermutationPolynomial.LocalMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/PermutationPolynomial/LocalMethod.lean) · 35 public theorems · 7 definitions · 955 lines

This module formalizes Wu and Yuan's local-method criterion and explicit compositional inverse formula (Wu–Yuan, *Des. Codes Cryptogr.*, 2023, Theorem 3) for univariate polynomials over a degree-$n$ finite field extension $E / F$ ($q = |F|$, $n = [E : F]$) built as linear combinations of powers of norm-one twisted trace polynomials:

1. **Local-method polynomials and structure matrices (`FiniteField.localTraceCoeff`, `FiniteField.localTracePoly`, `FiniteField.localMethodPoly`, `FiniteField.localMethodD1`, `FiniteField.localMethodD2`)**: over any commutative ring $R$, the twisted trace coefficients $c_0(a) = 1$ and $c_{j + 1}(a) = a^{1 + \sum_{t = 0}^{j - 1} q^{n - 1 - t}}$, the $q$-linearized polynomial $A_a(X) = \sum_{j = 0}^{n - 1} c_j(a) X^{q^{n - 1 - j}}$, the local-method polynomial $f(X) = A_{a_0}(X)^{m_0} + \sum_{i = 1}^{n - 1} u_i A_{a_i}(X)^{m_i}$, and the $n \times n$ structure matrices $D_1$ and $D_2$.
2. **Frobenius covariance and matrix-vector evaluation (`FiniteField.eval_localTracePoly_pow_card`, `FiniteField.eval_localTracePoly_pow_mul_pow_card_pow`, `FiniteField.localMethodD2_mulVec_pow`, `FiniteField.localMethodD1_mulVec_eval_localTracePoly_pow`)**: when $a \in E$ has relative norm $a^{\sum_{k = 0}^{n - 1} q^k} = 1$, evaluating $A_a(x)$ satisfies $A_a(x)^q = a^q A_a(x)$, its $m$-th power satisfies $(A_a(x)^m)^{q^r} = a^{m \sum_{j = 1}^r q^j} A_a(x)^m$, and the Frobenius orbits of $x$ and $f(x)$ satisfy $D_2 (x^{q^{n - 1 - j}})_j = (A_{a_i}(x))_i$ and $D_1 (A_{a_i}(x)^{m_i})_i = (f(x)^{q^r})_r$.
3. **Wu–Yuan's permutation criterion (`FiniteField.isPermutation_localMethodPoly_iff`)**: for $1 < n$, norm-one parameters $a_i$, and positive exponents $m_i > 0$, $f$ permutes $E$ if and only if $\gcd(\prod_i m_i, q - 1) = 1$ and $\det(D_1 D_2) \neq 0$, proved by decomposing $x \mapsto f(x)$ through the cardinality-$q$ Frobenius eigenspaces $S_i = \{z \in E : z^q = a_i^q z\}$ and $T_i = \{w \in E : w^q = a_i^{m_i q} w\}$ via Hilbert's Theorem 90.
4. **Wu–Yuan's explicit compositional inverse (`FiniteField.exists_pos_localMethodInvExp`, `FiniteField.localMethodInvPoly`, `FiniteField.eval_localMethodInvPoly_eval`, `FiniteField.eval_localMethodPoly_eval_inv`)**: existence of positive integer exponents $r_i, s_i > 0$ solving $m_i r_i \equiv 1 + s_i (q - 1) \pmod{q^n - 1}$, and proof that `localMethodInvPoly` is the two-sided evaluation inverse of `localMethodPoly` on $E$, together with concrete positive and negative witnesses on `GaloisField 2 2` over `ZMod 2`.

**Main declarations**

- `FiniteField.localTraceCoeff`, `FiniteField.localTracePoly`, `FiniteField.localMethodPoly`, `FiniteField.localMethodD1`, `FiniteField.localMethodD2`: twisted trace polynomials, local-method polynomials, and structure matrices $D_1, D_2$.
- `FiniteField.isQLinearized_localTracePoly`, `FiniteField.localTracePoly_one_eq`, `FiniteField.localTracePoly_three`: $q$-linearized structure, untwisted trace specialization, and explicit cubic expansion.
- `FiniteField.eval_localTracePoly_pow_card`, `FiniteField.eval_localTracePoly_pow_mul_pow_card_pow`, `FiniteField.localMethodD2_mulVec_pow`, `FiniteField.localMethodD1_mulVec_eval_localTracePoly_pow`: Frobenius covariance and matrix-vector evaluation identities.
- `FiniteField.isPermutation_localMethodPoly_iff`, `FiniteField.isPermutation_localMethodPoly_iff_of_eq`: Wu–Yuan's permutation criterion.
- `FiniteField.exists_pos_localMethodInvExp`, `FiniteField.localMethodInvPoly`, `FiniteField.eval_localMethodInvPoly_eval`, `FiniteField.eval_localMethodPoly_eval_inv`: compositional inverse exponents, polynomial, and two-sided inverse theorems.
- `FiniteField.exists_isPermutation_localMethodPoly_galoisField_two_two`, `FiniteField.exists_not_isPermutation_localMethodPoly_galoisField_two_two`: concrete positive and negative witnesses on `GaloisField 2 2` over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Wu–Yuan's local-method permutation criterion and explicit compositional inverse formula for univariate polynomials built from powers of norm-one twisted trace q-linearized polynomials via structure matrices D₁ and D₂. (11 declarations; Wu & Yuan 2023)

**Sources**: [Wu & Yuan 2023](https://doi.org/10.1007/s10623-023-01308-3), *Permutation polynomials and their compositional inverses over finite fields by a local method*; [Hou 2014](https://doi.org/10.1016/j.ffa.2014.10.001), *Permutation polynomials over finite fields — A survey of recent advances*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


