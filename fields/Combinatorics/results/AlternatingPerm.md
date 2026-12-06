# Alternating Perm

Area `PaperLib.Combinatorics.AlternatingPerm` of DeepMind's PaperLib: 4 modules, 77 public theorems, 31 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 10 | Asymptotics of Euler Zigzag Numbers |
| `AsymptoticsExt` | 10 | Asymptotics of Euler Zigzag Numbers via Meromorphic Singularity Transfer |
| `Basic` | 50 | Alternating Permutations, Euler Zigzag Numbers, Descent Words, and Block Standardization |
| `Circular` | 7 | Circular Alternating Permutations and Kreweras's Theorem |

### Asymptotics of Euler Zigzag Numbers

`PaperLib.Combinatorics.AlternatingPerm.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingPerm/Asymptotics.lean) · 10 public theorems · 0 definitions · 524 lines

This module establishes exact analytic representations and the classical asymptotic growth law for the Euler zigzag numbers $E_n = \lvert \mathrm{UD}_n \rvert$ (Stanley, *A Survey of Alternating Permutations*, Contemporary Mathematics 531, 2010):

1. **Odd Euler zigzag numbers (tangent numbers) via $\zeta(2j + 2)$**: combining the Bernoulli identity for $E_{2j+1}$ with Euler's even-zeta formula $\zeta(2j + 2) = (-1)^j 2^{2j+1} \pi^{2j+2} B_{2j+2} / (2j + 2)!$ yields $$E_{2j+1} = 2 (2j + 1)! \left(\frac{2}{\pi}\right)^{2j+2} \bigl(1 - 2^{-(2j+2)}\bigr) \mathrm{Re}\,\zeta(2j + 2),$$ and dominated convergence on $\zeta(2j + 2) = \sum_{n \ge 1} n^{-(2j+2)} \to 1$ implies $E_{2j+1} / \bigl(2 (2j + 1)! (2 / \pi)^{2j+2}\bigr) \to 1$ as $j \to \infty$.
2. **Even Euler zigzag numbers (secant numbers) via Bernoulli polynomials at $1 / 4$**: comparing the formal power series $\cosh(X) \sum_{j \ge 0} (-1)^j E_{2j} X^{2j} / (2j)! = 1$ with $\cosh(X) \mathcal{E}(X) = 1$ gives $E_{2j} = (-1)^j E_{2j}^{\mathrm{Euler}}$, whence $$E_{2j} = (-1)^{j+1} \frac{4^{2j+1}}{2j + 1} B_{2j+1}\!\left(\frac{1}{4}\right) = 2 (2j)! \left(\frac{2}{\pi}\right)^{2j+1} \sum_{n=1}^\infty \frac{\sin(\pi n / 2)}{n^{2j+1}}$$ for $j \ge 1$. Dominated convergence on the Dirichlet beta series gives $E_{2j} / \bigl(2 (2j)! (2 / \pi)^{2j+1}\bigr) \to 1$ as $j \to \infty$.
3. **Combined asymptotic and consecutive ratios**: unifying the even and odd subsequences gives $E_n / \bigl(2 n! (2 / \pi)^{n+1}\bigr) \to 1$ as $n \to \infty$, and therefore $$\frac{E_{n+1}}{E_n \cdot \frac{2(n + 1)}{\pi}} \longrightarrow 1 \qquad\text{and}\qquad \frac{E_{n+2}}{E_n \cdot \frac{4(n + 1)(n + 2)}{\pi^2}} \longrightarrow 1$$ as $n \to \infty$.

**Main declarations**

- `Nat.eulerZigzag_two_mul_add_one_eq_riemannZeta`: exact formula expressing $E_{2j+1}$ in terms of $(2j + 1)!$, $(2 / \pi)^{2j+2}$, $1 - 2^{-(2j+2)}$, and $\mathrm{Re}\,\zeta(2j + 2)$.
- `Complex.tendsto_riemannZeta_two_mul_re_atTop`: limit $\mathrm{Re}\,\zeta(2j + 2) \to 1$ as $j \to \infty$.
- `Nat.tendsto_eulerZigzag_odd_scaled`: asymptotic normalization $E_{2j+1} / \bigl(2 (2j + 1)! (2 / \pi)^{2j+2}\bigr) \to 1$ as $j \to \infty$.
- `Nat.eulerZigzag_two_mul_eq_eulerNumber`, `Nat.eulerZigzag_two_mul_eq_bernoulliFun`, `Nat.eulerZigzag_two_mul_eq_tsum_sin`: exact relation $E_{2j} = (-1)^j E_{2j}^{\mathrm{Euler}}$, evaluation via $B_{2j+1}(1 / 4)$, and Fourier sine series representation for $j \ge 1$.
- `Nat.tendsto_eulerZigzag_even_scaled`: asymptotic normalization $E_{2j} / \bigl(2 (2j)! (2 / \pi)^{2j+1}\bigr) \to 1$ as $j \to \infty$.
- `Nat.tendsto_eulerZigzag_scaled`, `Nat.tendsto_eulerZigzag_ratio`, `Nat.tendsto_eulerZigzag_two_step_ratio`: unified scaling $E_n / \bigl(2 n! (2 / \pi)^{n+1}\bigr) \to 1$, adjacent ratio $E_{n+1} / E_n \sim 2(n + 1) / \pi$, and two-step ratio $E_{n+2} / E_n \sim 4(n + 1)(n + 2) / \pi^2$.

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley 2006](https://doi.org/10.1016/j.jcta.2006.06.008), *Alternating permutations and symmetric functions*; [Flajolet & Odlyzko 1990](https://doi.org/10.1137/0403019), *Singularity Analysis of Generating Functions*; [Donaghey 1975](https://doi.org/10.1016/0097-3165(75)90002-3), *Alternating permutations and binary increasing trees*


### Asymptotics of Euler Zigzag Numbers via Meromorphic Singularity Transfer

`PaperLib.Combinatorics.AlternatingPerm.AsymptoticsExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingPerm/AsymptoticsExt.lean) · 10 public theorems · 7 definitions · 602 lines

This module proves the classical asymptotic formula for the Euler zigzag numbers `Nat.eulerZigzag n` ($E_n = \lvert \mathrm{UD}_n \rvert$) and their exponential generating series `PaperLib.PowerSeries.eulerZigzagSeries ℝ` by isolating the dominant simple pole of $\sec z + \tan z = (1 + \sin z) / \cos z$ at $z = \pi / 2$ inside $\lvert z \rvert < 4$ (avoiding the conjugate singularity at $z = -\pi / 2$, where $1 + \sin(-\pi/2) = 0$, and the next cosine zeros at $\pm 3\pi / 2$):

**Main declarations**

- `PowerSeries.exists_onOpenDisc_three_eulerZigzagSeries_sub`: decomposition of `coeff n (eulerZigzagSeries ℝ)` into `(4 / Real.pi) * (2 / Real.pi) ^ n` plus a remainder series `h : ℝ⟦X⟧` satisfying `h.OnOpenDisc 3`.
- `PowerSeries.isLittleO_coeff_eulerZigzagSeries_sub`: super-exponential remainder decay `(coeff n (eulerZigzagSeries ℝ) - 2 * (2 / Real.pi) ^ (n + 1))` `=o[atTop] ((n : ℝ) ^ β * (2 / Real.pi) ^ n)` for every real `β`.
- `PowerSeries.isEquivalent_coeff_eulerZigzagSeries`, `Nat.isEquivalent_eulerZigzag_div_factorial`, `Nat.isEquivalent_eulerZigzag`: $E_n / n! \sim 2 (2 / \pi)^{n + 1}$ and $E_n \sim 2 (2 / \pi)^{n + 1} n!$.
- `Nat.tendsto_eulerZigzag_div_mul_pred`, `Nat.tendsto_mul_eulerZigzag_pred_div`, `Nat.tendsto_mul_eulerZigzag_sub_two_div`: ratio limits $E_n / (n E_{n - 1}) \to 2 / \pi$, $n E_{n - 1} / E_n \to \pi / 2$, and $n (n - 1) E_{n - 2} / E_n \to (\pi / 2)^2$.
- `Nat.eulerZigzag_div_factorial_zero_ne`, `Nat.exists_eulerZigzag_ratio_witness`: sharpness and non-vacuity witnesses.

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet & Odlyzko 1990](https://doi.org/10.1137/0403019), *Singularity Analysis of Generating Functions*; [Stanley 2006](https://doi.org/10.1016/j.jcta.2006.06.008), *Alternating permutations and symmetric functions*; [Bender 1974](https://doi.org/10.1137/1016082), *Asymptotic Methods in Enumeration*


### Alternating Permutations, Euler Zigzag Numbers, Descent Words, and Block Standardization

`PaperLib.Combinatorics.AlternatingPerm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingPerm/Basic.lean) · 50 public theorems · 19 definitions · 903 lines

This module develops foundational combinatorics of zigzag sequences, alternating (up-down and down-up) permutations, Euler zigzag numbers, binary descent words and their maximal constant runs, permutation standardization, and exact factorization counting for consecutive blocks of a permutation.

**Main declarations**

- `IsZigzag`, `isZigzag_def`, `isZigzag_iff_mul_lt_zero`: zigzag (strictly alternating) finite sequences over a strict order and their product-of-differences sign characterization over a strictly ordered ring.
- `Equiv.Perm.IsUpDown`, `Equiv.Perm.IsDownUp`, `Equiv.Perm.IsAlternatingPerm`, `Equiv.Perm.upDownPerms`, `Equiv.Perm.downUpPerms`, `Equiv.Perm.alternatingPerms`, `Equiv.Perm.isAlternatingPerm_iff_isZigzag`, `Equiv.Perm.isUpDown_iff_isDownUp_revPerm_mul`, `Equiv.Perm.disjoint_upDownPerms_downUpPerms`, `Equiv.Perm.card_downUpPerms_eq_card_upDownPerms`: up-down, down-up, and alternating permutations on `Fin n`, order-reversal duality, and disjointness for $n \ge 2$.
- `Nat.eulerZigzag`, `Equiv.Perm.card_alternatingPerms_eq_two_mul_eulerZigzag`, `Nat.eulerZigzag_zero`, `Nat.eulerZigzag_one`, `Nat.eulerZigzag_two`, `Nat.eulerZigzag_three`, `Nat.eulerZigzag_four`: Euler zigzag numbers $E_n$, the factor-of-$2$ count of alternating permutations for $n \ge 2$, and initial evaluations $E_0 = E_1 = E_2 = 1$, $E_3 = 2$, $E_4 = 5$.
- `Equiv.Perm.descentWord`, `Equiv.Perm.descentWord_eq_true_iff`, `Equiv.Perm.descentWord_eq_false_iff`, `Equiv.Perm.descentWord_eq_false_iff_isDescentAt`: boolean ascent/descent words of permutations and their bridge to `Equiv.Perm.IsDescentAt`.
- `IsWordRun`, `IsInteriorWordRun`, `IsInteriorWordRun.shift_of_slice`: maximal constant runs and interior runs of finite words, and shift invariance under contiguous subword slices.
- `Equiv.Perm.standardize`, `Equiv.Perm.isOrderIsomorphic_standardize`, `Equiv.Perm.standardize_lt_iff`, `Equiv.Perm.val_standardize_eq_card_lt`, `Equiv.Perm.val_standardize_add_one_eq_card_le`, `Equiv.Perm.standardize_eq_of_isOrderIsomorphic`, `Equiv.Perm.blockStandardize`, `Equiv.Perm.blockStandardize_lt_iff`, `Equiv.Perm.descentWord_blockStandardize`: standardization of injective tuples and contiguous blocks of permutations.
- `Equiv.Perm.card_filter_blockStandardize_two`, `Equiv.Perm.card_filter_blockStandardize_blocks`: exact two-block and uniform $m$-block factorization counting identities.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 2006](https://doi.org/10.1016/j.jcta.2006.06.008), *Alternating permutations and symmetric functions*; [Donaghey 1975](https://doi.org/10.1016/0097-3165(75)90002-3), *Alternating permutations and binary increasing trees*; [Kuznetsov, Pak & Postnikov 1994](https://doi.org/10.1070/rm1994v049n06abeh002448), *Increasing trees and alternating permutations*; [Lewis 2011](https://doi.org/10.1016/j.jcta.2010.12.010), *Pattern avoidance for alternating permutations and Young tableaux*


### Circular Alternating Permutations and Kreweras's Theorem

`PaperLib.Combinatorics.AlternatingPerm.Circular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AlternatingPerm/Circular.lean) · 7 public theorems · 5 definitions · 459 lines

This module develops circular down-up permutations on `Fin n`, proves Kreweras's enumeration theorem `(circularDownUpPerms (2 * m)).card = m * Nat.eulerZigzag (2 * m - 1)` for `1 ≤ m` via an explicit cyclic-shift bijection from `(Finset.univ : Finset (Fin m)) ×ˢ upDownPerms (2 * m - 1)`, evaluates the fifth and sixth Euler zigzag numbers $E_5 = 16$ and $E_6 = 61$ from André's recurrence, and records concrete examples on `Perm (Fin 4)` and emptiness on `Perm (Fin 1)`.

**Main declarations**

- `Equiv.Perm.IsCircularDownUp`, `Equiv.Perm.isCircularDownUp_iff`, `Equiv.Perm.instDecidablePredIsCircularDownUp`, `Equiv.Perm.circularDownUpPerms`, `Equiv.Perm.circularDownUpPerms_def`, `Equiv.Perm.mem_circularDownUpPerms_iff`, `Equiv.Perm.IsCircularDownUp.isDownUp`: circular down-up permutations on `Fin n`, computable decidability, and the finset `circularDownUpPerms n`.
- `Equiv.Perm.card_circularDownUpPerms_two_mul`: Kreweras's theorem equating `(circularDownUpPerms (2 * m)).card` with `m * Nat.eulerZigzag (2 * m - 1)` for `1 ≤ m`.
- `Nat.eulerZigzag_five`, `Nat.eulerZigzag_six`: exact evaluations $E_5 = 16$ and $E_6 = 61$.
- `Equiv.Perm.exists_isCircularDownUp`, `Equiv.Perm.exists_not_isCircularDownUp`, `Equiv.Perm.not_isCircularDownUp_fin_one`, `Equiv.Perm.circularDownUpPerms_one`: concrete examples on `Perm (Fin 4)` and emptiness on `Perm (Fin 1)`.

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley 2006](https://doi.org/10.1016/j.jcta.2006.06.008), *Alternating permutations and symmetric functions*; [Donaghey 1975](https://doi.org/10.1016/0097-3165(75)90002-3), *Alternating permutations and binary increasing trees*; [Mansour 2003](https://doi.org/10.1007/s00026-003-0182-2), *Restricted 132-Alternating Permutations and Chebyshev Polynomials*


