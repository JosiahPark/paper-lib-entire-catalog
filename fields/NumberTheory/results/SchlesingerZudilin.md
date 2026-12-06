# Schlesinger Zudilin

Area `PaperLib.NumberTheory.SchlesingerZudilin` of DeepMind's PaperLib: 3 modules, 187 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 115 | Algebraic Foundations for Schlesinger–Zudilin Multiple $q$-Zeta Values |
| `Series` | 41 | Schlesinger–Zudilin Formal $q$-Zeta Series, Partition Coefficients, and Duality Invariance |
| `StuffleHomomorphism` | 31 | Schlesinger–Zudilin Flat Chain Equivalence, Stuffle Homomorphism, and Bachmann's Conjectures |

### Algebraic Foundations for Schlesinger–Zudilin Multiple $q$-Zeta Values

`PaperLib.NumberTheory.SchlesingerZudilin.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SchlesingerZudilin/Algebra.lean) · 115 public theorems · 33 definitions · 1,465 lines

Flags: 1 formalization caveat

This module develops the noncommutative and stuffle-algebraic infrastructure for Schlesinger–Zudilin multiple $q$-zeta values over the countable alphabet $\mathcal{U} = \{u_0, u_1, u_2, \dots\}$ indexed by $\mathbb{N}$. Unlike classical Hoffman words on a two-letter alphabet where harmonic stuffle acts only on positive integer indices, the Schlesinger–Zudilin stuffle product acts directly on all nonnegative letter indices $j \ge 0$ (including $u_0$), turning $\mathbb{Q}\langle \mathcal{U} \rangle$ into a commutative $\mathbb{Q}$-algebra and restricting to the admissible subalgebra $\mathbb{Q}\langle \mathcal{U} \rangle^\circ$ spanned by words not beginning with $u_0$.

**Main declarations**

- `SchlesingerZudilin.SZWord`, `SchlesingerZudilin.szLetter`, `SchlesingerZudilin.wordLen`, `SchlesingerZudilin.wordDepth`, `SchlesingerZudilin.SZWordAlgebra`, `SchlesingerZudilin.szLetterAlg`: words over $\mathbb{N}$, letters $u_j$, word length and depth (count of positive letters), and the concatenation algebra $\mathbb{Q}\langle \mathcal{U} \rangle$.
- `SchlesingerZudilin.listStuffle`, `SchlesingerZudilin.wordStuffle`, `SchlesingerZudilin.stuffleMult`, `SchlesingerZudilin.szStuffle`: the Schlesinger–Zudilin stuffle product on lists, words, multiplicity counts, and $\mathbb{Q}$-bilinear lift to `SZWordAlgebra`, together with front and reverse letter recursions (`szStuffle_letter_mul`, `szStuffle_mul_letter`), commutativity (`szStuffle_comm`), and associativity (`szStuffle_assoc`).
- `SchlesingerZudilin.SZStuffleAlgebra`: type wrapper equipping `SZWordAlgebra` with its commutative $\mathbb{Q}$-algebra structure under `szStuffle`.
- `SchlesingerZudilin.IsAdmissibleSZWord`, `SchlesingerZudilin.szWordOfBlocks`, `SchlesingerZudilin.szBlockEquiv`, `SchlesingerZudilin.szSnoc`: admissible words $\mathcal{U}^{\ast,\circ}$ (not starting with $u_0$), exact block bijection with `List (ℕ+ × ℕ)`, canonical right-block peeling (`admissibleInit`, `admissibleLastPos`, `admissibleTrailingZeros`), and the admissible stuffle subalgebra `SchlesingerZudilin.AdmissibleSZAlgebra`.
- `SchlesingerZudilin.szDualBlocks`, `SchlesingerZudilin.szDualWord`, `SchlesingerZudilin.szDualSubmodule`, `SchlesingerZudilin.szDualAlg`: the Schlesinger–Zudilin duality involution $\tau$ on blocks, admissible words, and the admissible algebra, together with explicit action on low-weight generators and non-multiplicativity under the stuffle product.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Hoffman 1997](https://doi.org/10.1006/jabr.1997.7127), *The Algebra of Multiple Harmonic Series*; [Bradley 2004](https://doi.org/10.1016/j.jalgebra.2004.09.017), *Multiple q-zeta values*; [Bachmann & Kühn 2015](https://doi.org/10.1007/s11139-015-9707-7), *The algebra of generating functions for multiple divisor sums and applications to multiple zeta values*; [Zudilin 2003](https://doi.org/10.1070/rm2003v058n01abeh000592), *Algebraic relations for multiple zeta values*


### Schlesinger–Zudilin Formal $q$-Zeta Series, Partition Coefficients, and Duality Invariance

`PaperLib.NumberTheory.SchlesingerZudilin.Series` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SchlesingerZudilin/Series.lean) · 41 public theorems · 13 definitions · 854 lines

Flags: 2 formalization caveats

This module formalizes the formal power series evaluation of Schlesinger–Zudilin multiple $q$-zeta values in $\mathbb{Q}\llbracket q \rrbracket$, their finite partition-block coefficient formulas, and Zhao's duality invariance theorem.

**Main declarations**

- `SchlesingerZudilin.qGeomFactor`, `SchlesingerZudilin.StrictDecChain`, `SchlesingerZudilin.chainNext`, `SchlesingerZudilin.boundedChainFinset`, `SchlesingerZudilin.szBlockTerm`, `SchlesingerZudilin.szSeriesBlocks`, `SchlesingerZudilin.szZetaWord`, `SchlesingerZudilin.szZetaLinear`: Lambert-type factors, strictly decreasing positive integer chains, formal summability in the product topology, and $\zeta_q^{\mathrm{SZ}}$.
- `SchlesingerZudilin.szCoeffNat`, `SchlesingerZudilin.szPsi`, `SchlesingerZudilin.szPsi_admissibleWordAlg_eq_szCoeffNat`, `SchlesingerZudilin.szCoeffNat_szDualBlocks`, `SchlesingerZudilin.szZetaLinear_szDualAlg`, `SchlesingerZudilin.szPsi_szDualAlg`: degree-$N$ coefficient functional $\psi_N$, finite partition-block formula, and Zhao's duality invariance theorem.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Bradley 2004](https://doi.org/10.1016/j.jalgebra.2004.09.017), *Multiple q-zeta values*; [Bachmann & Kühn 2015](https://doi.org/10.1007/s11139-015-9707-7), *The algebra of generating functions for multiple divisor sums and applications to multiple zeta values*; [Zagier 1994](https://doi.org/10.1007/978-3-0348-9112-7_23), *Values of Zeta Functions and Their Applications*


### Schlesinger–Zudilin Flat Chain Equivalence, Stuffle Homomorphism, and Bachmann's Conjectures

`PaperLib.NumberTheory.SchlesingerZudilin.StuffleHomomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SchlesingerZudilin/StuffleHomomorphism.lean) · 31 public theorems · 11 definitions · 733 lines

Flags: states conjecture(s)

This module establishes the flat strictly decreasing chain representation of Schlesinger–Zudilin multiple $q$-zeta series, proves the Hoffman–Ihara stuffle algebra homomorphism theorem, studies the stuffle–duality kernel ideal, and formalizes Bachmann's stuffle–duality and positive-index spanning conjectures.

**Main declarations**

- `SchlesingerZudilin.flatChainTerm`, `SchlesingerZudilin.summable_flatChainTerm`, `SchlesingerZudilin.truncChainWord`, `SchlesingerZudilin.truncChainWord_szLetter_mul`, `SchlesingerZudilin.truncChainWord_szWordOfBlocks`, `SchlesingerZudilin.szZetaWord_eq_tsum_flatChain`, `SchlesingerZudilin.hasSum_flatChainTerm`: flat strictly decreasing chain representation for arbitrary admissible words.
- `SchlesingerZudilin.truncChainSeries`, `SchlesingerZudilin.truncChainSeries_szStuffle`, `SchlesingerZudilin.szZetaLinear_mul`, `SchlesingerZudilin.szZetaAlgHom`, `SchlesingerZudilin.szQMZVSubalgebra`: the Hoffman–Ihara stuffle algebra homomorphism $\zeta_q^{\mathrm{SZ}}$ and the $q$-MZV subalgebra $\mathcal{Z}_q$.
- `SchlesingerZudilin.szStuffleDualityIdeal`, `SchlesingerZudilin.szStuffleDualityIdeal_eq_span_mul_dual_sub`, `SchlesingerZudilin.szStuffleDualityIdeal_le_ker`, `SchlesingerZudilin.szWeightTwoRel`, `SchlesingerZudilin.u2_sub_u1u0_mem_ker_szZetaAlgHom`: the stuffle–duality ideal $I_{\ast,\tau} \subseteq \ker(\zeta_q^{\mathrm{SZ}})$ and explicit weight-$2$ witness.
- `SchlesingerZudilin.BachmannStuffleDualityConjecture`, `SchlesingerZudilin.szQuotEquivOfBachmann`, `SchlesingerZudilin.IsPositiveSZWord`, `SchlesingerZudilin.BachmannPositiveSpanConjecture`, `SchlesingerZudilin.positiveSpan_le_szQMZVSubalgebra`: Bachmann's open conjectures.

**Literature-linked results**

- *conjecture, exact match* — States Bachmann's conjecture that the kernel of the Schlesinger–Zudilin q-zeta algebra homomorphism is generated by stuffle-duality relations. (1 declaration; Bachmann & Kühn 2015; Zudilin 2003)
- *conjecture, exact match* — States Bachmann's positive-word spanning conjecture for Schlesinger–Zudilin multiple q-zeta values. (1 declaration; Bachmann & Kühn 2015; Bradley 2004)

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Bachmann & Kühn 2015](https://doi.org/10.1007/s11139-015-9707-7), *The algebra of generating functions for multiple divisor sums and applications to multiple zeta values*; [Zudilin 2003](https://doi.org/10.1070/rm2003v058n01abeh000592), *Algebraic relations for multiple zeta values*; [Bradley 2004](https://doi.org/10.1016/j.jalgebra.2004.09.017), *Multiple q-zeta values*; [Hoffman 1997](https://doi.org/10.1006/jabr.1997.7127), *The Algebra of Multiple Harmonic Series*


