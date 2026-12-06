# Steenrod Algebra

Area `PaperLib.AlgebraicTopology.SteenrodAlgebra` of DeepMind's PaperLib: 28 modules, 1,114 public theorems, 347 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcyclicModels` | 18 | Equivariant Acyclic Models for Cartan and Adem Relations |
| `AdemExtension/Basic` | 56 | Recursive Adem Generation and Uniqueness on $\mathcal{A}(2)$ and $\mathcal{B}(2)$ |
| `AdemExtension/Existence` | 28 | Explicit Boorman–Epstein and BBBCX Left $\mathcal{A}$-Module Extensions |
| `AdemExtraction` | 2 | Algebraic Extraction of Graded Mod-$2$ Adem Relations from Bullett–Macdonald Symmetry |
| `AdemHomotopy` | 17 | Explicit $V_4$-Equivariant Chain Homotopy for the Adem Relations |
| `AdmissibleMonomial` | 16 | Kameko's Monomial Order, Lower `τ`-Subspaces, and Admissible Monomial Bases |
| `CartanSteenrod` | 51 | Cohen–Lada–May Additive Cartan–Steenrod Algebras and Polynomial Realizations |
| `CupI` | 67 | Explicit Mod-$2$ Steenrod Higher Diagonals ($\Delta_i$) on Simplicial Sets |
| `Defs` | 97 | Steenrod Algebras, Cartan–Serre Admissible Multi-Indices, and Reduced Power Operations |
| `DualSteenrod` | 60 | Downward Dual Steenrod Homology Operations and Nishida Diagonal Relations |
| `DyerLashof/QSZeroHomology` | 46 | Steenrod Operations and the Dyer–Lashof–Nishida Algebra $H_*(QS^0; \mathbb{Z}/2\mathbb{Z})$ |
| `KamekoSquaring` | 29 | Dyadic Exponent Matrices and Kameko's Squaring Isomorphism |
| `MargolisDuality` | 59 | Connected Hopf Algebra Self-Duality, Hit Actions, and Suspended Duals |
| `MilnorAction` | 23 | Mod-$p$ Steenrod--Milnor Operations on Exterior--Polynomial Algebras |
| `MilnorBasis` | 49 | Milnor Basis Block Calculus and Lookup Tables on $\mathcal{A}(2)$ and $\mathcal{B}(2)$ |
| `MilnorDuality` | 29 | Linear Milnor Antipode, Coproduct, and $Q_2$-Duality on $\mathcal{A}(2)$ and $\mathcal{B}(2)$ |
| `MilnorEquivariance` | 10 | $\mathrm{GL}_n$-Equivariance of Mod-$p$ Steenrod--Milnor Operations on $P_n$ |
| `MilnorPolynomialAction` | 20 | Pure-Polynomial Mod-$p$ Milnor Operations and $\mathrm{GL}_n$-Equivariance |
| `MinimalSpike` | 12 | Minimal Spikes, Singer's Theorem, and Cross-Rank Hit Conjectures |
| `PolynomialHit` | 44 | Multivariate Polynomial Steenrod Hit Submodules, Indecomposables, and Direct-Sum Splittings |
| `QuadChains` | 88 | Four-Fold Simplicial Chain Complex and Tensor Cone Homotopy over $\mathbb{Z}/2\mathbb{Z}$ |
| `SSetSteenrod` | 34 | Mod-$2$ Steenrod Squares on Simplicial Sets |
| `SerreCartanBasis` | 62 | Serre–Cartan Basis, Degree Grading, Sub-Hopf Algebras, and Excess Filtrations of $\mathcal{A}$ |
| `SingularSteenrod` | 5 | Natural Mod-$2$ Steenrod Operations on Singular Cohomology and Homology |
| `StrictlyInadmissible` | 10 | Strictly Inadmissible Binary Matrices and Kameko's Block Inadmissibility Theorem |
| `ThomAntipode` | 69 | Thom's Antipode Recursion, Graded Dual Steenrod Modules, and Opposite Adem Relations |
| `TruncatedMilnor` | 84 | Truncated Milnor Polynomial Hopf Duals, Frobenius Nilpotence, and Non-Cocommutativity |
| `WoodHitTheorem` | 29 | Conjugate Steenrod Squares, the Dyadic `β`-Invariant, and Wood's Hit Theorem |

### Equivariant Acyclic Models for Cartan and Adem Relations

`PaperLib.AlgebraicTopology.SteenrodAlgebra.AcyclicModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/AcyclicModels.lean) · 18 public theorems · 18 definitions · 1,182 lines

Using the $4$-fold simplicial chain complex `Chain₄ K` and its contracting cone homotopy `coneQuad` from `PaperLib.AlgebraicTopology.SteenrodAlgebra.QuadChains`, this module proves the $\Sigma_2$- and $V_4$-equivariant acyclic-models homotopy existence theorems and applies them to establish the chain-level Cartan diagonal homotopy for Steenrod's higher diagonals `steenrodDiag`.

**Main definitions and results**

- `topSimplex`, `evalFaceSum`: canonical top simplex of `Δ[m]` and evaluation on alternating faces.
- `exists_sigma2_homotopy`: $\Sigma_2$-equivariant acyclic-models homotopy theorem.
- `exists_v4_homotopy`: $V_4$-equivariant acyclic-models homotopy theorem.
- `iterDiag`, `iterDiag_boundary`: $4$-fold iterated Steenrod diagonal and universal boundary.
- `cartanF`, `cartanG`, `exists_cartan_homotopy`: explicit Cartan diagonal families and natural $\Sigma_2$-homotopy connecting them.

**Literature-linked results**

- *theorem, exact match* — Main proved theorems for Acyclic Models for Fourfold Diagonal Homotopies in PaperLib.AlgebraicTopology.SteenrodAlgebra.AcyclicModels, proved unconditionally under standard Lean axioms. (6 declarations; Steenrod & Epstein 1962; Adem 1952)

**Sources**: [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*


### Recursive Adem Generation and Uniqueness on $\mathcal{A}(2)$ and $\mathcal{B}(2)$

`PaperLib.AlgebraicTopology.SteenrodAlgebra.AdemExtension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/AdemExtension/Basic.lean) · 56 public theorems · 7 definitions · 701 lines

This module formalizes the definition, dyadic Lucas-theorem Adem coefficient evaluations, recursive $8$-operator block generation, and uniqueness of left $\mathcal{A}$-module extensions on the $64$-dimensional sub-Hopf algebra $\mathcal{A}(2) = \langle \mathrm{Sq}^1, \mathrm{Sq}^2, \mathrm{Sq}^4 \rangle$ of the mod-$2$ Steenrod algebra $\mathcal{A}$ and its $32$-dimensional quotient coalgebra $\mathcal{B}(2) = \mathcal{A}(2)//E[Q_2]$. Using Lucas's theorem modulo $2$, the Adem relations for $\mathrm{Sq}^1 \mathrm{Sq}^{2n}$, $\mathrm{Sq}^2 \mathrm{Sq}^{4n}$, and $\mathrm{Sq}^4 \mathrm{Sq}^{8n}$ recursively generate each $8$-operator block $\mathrm{Sq}^{8n}, \dots, \mathrm{Sq}^{8n+7}$ ($n \ge 1$) from $\mathrm{Sq}^{8n}$ and $\mathrm{Sq}^1, \mathrm{Sq}^2, \mathrm{Sq}^4$, proving that any left $\mathcal{A}$-module extension on $\mathcal{A}(2)$ or $\mathcal{B}(2)$ is uniquely determined by $\mathrm{Sq}^8$ and $\mathrm{Sq}^{16}$, alongside zero-action non-tautology witnesses.

**Main declarations**

- `AlgebraicTopology.IsAdemExtensionA2`, `AlgebraicTopology.IsAdemExtensionA2.sq_maps_subspaceA2`, `AlgebraicTopology.isAdemExtensionA2_iff_maps_subspaceA2`, `AlgebraicTopology.IsAdemExtensionB2`, `AlgebraicTopology.IsAdemExtensionB2.sq_maps_subspaceB2`, `AlgebraicTopology.isAdemExtensionB2_iff_maps_subspaceB2`: `Prop`-valued mixin classes and homogeneous degree-shift characterizations for left $\mathcal{A}$-module extensions of the Milnor action of $\mathcal{A}(2)$ on $\mathcal{A}(2)$ and $\mathcal{B}(2)$.
- `AlgebraicTopology.ademCoeff_one_two_mul`, `AlgebraicTopology.ademCoeff_two_four_mul_zero`, `AlgebraicTopology.ademCoeff_two_four_mul_one`, `AlgebraicTopology.ademCoeff_four_eight_mul_zero`, `AlgebraicTopology.ademCoeff_four_eight_mul_one`, `AlgebraicTopology.ademCoeff_four_eight_mul_two`: mod-$2$ dyadic Adem binomial evaluations.
- `AlgebraicTopology.ademBlockSq`, `AlgebraicTopology.ademBlockSqA2`, `AlgebraicTopology.ademGenerateSqA2`, `AlgebraicTopology.ademBlockSqB2`, `AlgebraicTopology.ademGenerateSqB2`, `AlgebraicTopology.IsAdemExtensionA2.eq_ademGenerateSqA2`, `AlgebraicTopology.IsAdemExtensionA2.ext_sq8_sq16`, `AlgebraicTopology.IsAdemExtensionB2.eq_ademGenerateSqB2`, `AlgebraicTopology.IsAdemExtensionB2.ext_sq8_sq16`, `AlgebraicTopology.IsAdemExtensionB2.ext_sq8_sq16_unit_top`: recursive Adem generation of $\mathrm{Sq}^0, \dots, \mathrm{Sq}^{23}$, uniqueness from $(\mathrm{Sq}^8, \mathrm{Sq}^{16})$, and scalar determination of $\mathrm{Sq}^{16}$ on $\mathcal{B}(2)$.
- `AlgebraicTopology.not_isAdemExtensionA2_zero`, `AlgebraicTopology.exists_not_isAdemExtensionA2`, `AlgebraicTopology.not_isAdemExtensionB2_zero`, `AlgebraicTopology.exists_not_isAdemExtensionB2`: non-tautology witnesses.

**Literature-linked results**

- *theorem, narrower than source* — Adem extension predicates on the finite sub-Hopf algebras A(2) and B(2) together with recursive 8-operator block generation. (7 declarations; Margolis 1983; Adem 1952)
- *theorem, narrower than source* — Adem coefficient parity identities and uniqueness of extended Steenrod square actions on A(2) and B(2) determined by Sq^8 and Sq^16. (15 declarations; Adem 1952; Margolis 1983)

**Sources**: [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Margolis 1983](https://doi.org/10.1016/s0924-6509(08)x7026-6), *Spectra and the Steenrod Algebra: Modules over the Steenrod Algebra and the Stable Homotopy Category*


### Explicit Boorman–Epstein and BBBCX Left $\mathcal{A}$-Module Extensions

`PaperLib.AlgebraicTopology.SteenrodAlgebra.AdemExtension.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/AdemExtension/Existence.lean) · 28 public theorems · 11 definitions · 738 lines

This module constructs explicit left $\mathcal{A}$-module extensions of the Milnor action of $\mathcal{A}(2)$ on the $32$-dimensional quotient coalgebra $\mathcal{B}(2) = \mathcal{A}(2)//E[Q_2]$ (via the Boorman–Epstein transition table `PaperLib.AlgebraicTopology.beSqB2`) and on the $64$-dimensional sub-Hopf algebra $\mathcal{A}(2)$ (via the lower-triangular BBBCX block action `PaperLib.AlgebraicTopology.bbbcxSqA2`), proving `PaperLib.AlgebraicTopology.exists_isAdemExtensionB2` and `PaperLib.AlgebraicTopology.exists_isAdemExtensionA2`. All constructions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.ademRhsTerms`: Adem right-hand-side transition list associated to a graded transition list family.
- `PaperLib.AlgebraicTopology.bePairsB2`, `PaperLib.AlgebraicTopology.beTermsB2`, `PaperLib.AlgebraicTopology.beAdemRhsB2`, `PaperLib.AlgebraicTopology.beSqB2`: explicit Boorman–Epstein $(0, 0, 0, 0, 0)$ transition tables and $\mathbb{F}_2$-linear Steenrod square operator family on $\mathcal{B}(2)$.
- `PaperLib.AlgebraicTopology.bbbcxOffDiagPairsB2`, `PaperLib.AlgebraicTopology.bbbcxOffTermsB2`, `PaperLib.AlgebraicTopology.bbbcxOffSqB2`, `PaperLib.AlgebraicTopology.bbbcxSqA2`, `PaperLib.AlgebraicTopology.bbbcxOffCompB2`, `PaperLib.AlgebraicTopology.bbbcxOffAdemRhsB2`: lower-triangular BBBCX off-diagonal block tables and $\mathbb{F}_2$-linear Steenrod square operator family on $\mathcal{A}(2)$.

**Main results**

- `PaperLib.AlgebraicTopology.sum_ademCoeff_linearMapOfList`: list-transition collapse for mod-$2$ Adem relation sums.
- `PaperLib.AlgebraicTopology.deg_of_mem_beTermsB2`, `PaperLib.AlgebraicTopology.beTermsB2_flatMap_eq_nil_of_ge_seventeen`, `PaperLib.AlgebraicTopology.beAdemRhsB2_eq_nil_of_ge_seventeen`, `PaperLib.AlgebraicTopology.sum_ademCoeff_beSqB2_eq_linearMapOfList`, `PaperLib.AlgebraicTopology.instIsAdemExtensionB2BeSqB2`, `PaperLib.AlgebraicTopology.exists_isAdemExtensionB2`, `PaperLib.AlgebraicTopology.beSqB2_ne_zero`: degree-shift laws, Adem collapse, left $\mathcal{A}$-module extension instance, existence, and non-vanishing on $\mathcal{B}(2)$.
- `PaperLib.AlgebraicTopology.deg_of_mem_bbbcxOffTermsB2`, `PaperLib.AlgebraicTopology.bbbcxOffCompB2_eq_nil_of_ge_twenty_four`, `PaperLib.AlgebraicTopology.bbbcxOffAdemRhsB2_eq_nil_of_ge_twenty_four`, `PaperLib.AlgebraicTopology.sum_ademCoeff_bbbcxOffCompB2_eq_linearMapOfList`, `PaperLib.AlgebraicTopology.coeffQ2_comp_milnorSqA2_comp_embedB2`, `PaperLib.AlgebraicTopology.instIsAdemExtensionA2BbbcxSqA2`, `PaperLib.AlgebraicTopology.exists_isAdemExtensionA2`, `PaperLib.AlgebraicTopology.bbbcxSqA2_ne_zero`: off-diagonal degree shifts, $Q_2$-component agreement for $k \le 7$, Adem collapse, left $\mathcal{A}$-module extension instance, existence, and non-vanishing on $\mathcal{A}(2)$.

**Sources**: Hatcher 2002, *Algebraic topology*


### Algebraic Extraction of Graded Mod-$2$ Adem Relations from Bullett–Macdonald Symmetry

`PaperLib.AlgebraicTopology.SteenrodAlgebra.AdemExtraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/AdemExtraction.lean) · 2 public theorems · 1 definitions · 358 lines

This module bridges the symmetric diagonal sum `ademSymmSum` produced by evaluating Steenrod's chain-level $V_4$-homotopy (`exists_adem_homotopy`) on a cohomology class to the graded mod-$2$ Adem relations `AlgebraicTopology.GradedSqModule.SatisfiesGradedAdem`.

**Main definitions and results**

- `ademSymmSum`: the symmetric diagonal sum $\sum_{r=0}^n \binom{n-r}{2(n-r)-p} \mathrm{Sq}^{d-r}(\mathrm{Sq}^r x)$ arising from evaluating `ademPsi` on a degree-$n$ cocycle.
- `satisfiesGradedAdem_of_ademSymmSum_symm`: any unstable `GradedSqModule` with $\mathrm{Sq}^0 = \mathrm{id}$ whose `ademSymmSum` is invariant under $(p, q) \mapsto (q, p)$ for $p + q = 3n - d$ satisfies `SatisfiesGradedAdem`.

**Literature-linked results**

- *theorem, exact match* — Main proved theorems for Combinatorial Extraction of the Graded Mod-$2$ Adem Relations in PaperLib.AlgebraicTopology.SteenrodAlgebra.AdemExtraction, proved unconditionally under standard Lean axioms. (2 declarations; Adem 1952; Serre 1953; Steenrod & Epstein 1962)

**Sources**: [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Serre 1953](https://doi.org/10.1007/bf02564562), *Cohomologie modulo 2 des complexes d’Eilenberg-MacLane*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Explicit $V_4$-Equivariant Chain Homotopy for the Adem Relations

`PaperLib.AlgebraicTopology.SteenrodAlgebra.AdemHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/AdemHomotopy.lean) · 17 public theorems · 3 definitions · 838 lines

We construct the explicit closed-form $V_4$-equivariant chain family `ademPsi` on `Chain₄ K` using Steenrod's iterated higher diagonals `iterDiag` and binomial coefficient operators `ademCoeffOp` in the group algebra $(\mathbb{Z}/2\mathbb{Z})[\tau_1, \tau_2]$, verify its $V_4$ boundary identity term-by-term via Pascal's identity, and apply `exists_v4_homotopy` to obtain a natural $V_4$-homotopy connecting `ademPsi` to its transposed family `ademPsi' = τ_{23} ∘ ademPsi`.

**Main definitions and results**

- `ademCoeffOp`: binomial operator in $(\mathbb{Z}/2\mathbb{Z})[\tau_1, \tau_2]$ governing the iterated Steenrod diagonal expansion.
- `ademPsi`, `ademPsi'`: the explicit $V_4$-equivariant families on `Chain₄ K`.
- `ademPsi_boundary`: term-by-term proof of the $V_4$ boundary identity for `ademPsi`.
- `exists_adem_homotopy`: natural $V_4$-homotopy between `ademPsi` and `ademPsi'`.
- `evalQuad_ademCoeffOp_diag`: collapse of `ademCoeffOp` to `Nat.choose a r * Nat.choose b r` on `evalQuad u u u u`.

**Literature-linked results**

- *theorem, exact match* — Main proved theorems for The $V_4$-Equivariant Adem Chain Homotopy in PaperLib.AlgebraicTopology.SteenrodAlgebra.AdemHomotopy, proved unconditionally under standard Lean axioms. (6 declarations; Adem 1952; Steenrod & Epstein 1962)

**Sources**: [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Kameko's Monomial Order, Lower `τ`-Subspaces, and Admissible Monomial Bases

`PaperLib.AlgebraicTopology.SteenrodAlgebra.AdmissibleMonomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/AdmissibleMonomial.lean) · 16 public theorems · 8 definitions · 687 lines

This module develops Kameko's total monomial order `<` on `Fin k →₀ ℕ`, the lower `τ`-filtered subspaces `ℒ_k(n, τ)` together with their `𝔖_k`-invariance and minimal-spike hit inclusion, and inadmissible and admissible monomials together with the admissible monomial `(ZMod 2)`-bases of `MvHitIndecomposables (Fin k) n` and `MvPosExpHitIndecomposables (Fin k) n`.

**Main declarations**

- `AlgebraicTopology.finTupleLexLT`, `AlgebraicTopology.kamekoMonomialLT`, `AlgebraicTopology.monomialsOfDegree`, `AlgebraicTopology.tauLtSubmodule`: Kameko's monomial order, finite degree-`n` monomial sets, and lower `τ`-subspaces `ℒ_k(n, τ)`.
- `AlgebraicTopology.IsInadmissibleMonomial`, `AlgebraicTopology.IsAdmissibleMonomial`, `AlgebraicTopology.admissibleMonomialBasis`, `AlgebraicTopology.finrank_mvHitIndecomposables_eq_card_admissible`, `AlgebraicTopology.admissiblePosExpMonomialBasis`, `AlgebraicTopology.finrank_mvPosExpHitIndecomposables_eq_card_admissible`: admissibility and admissible monomial bases of `Q^{\mathrm{hit}}_{k,n}` and `(R_k)_n / (H_k ∩ (R_k)_n)`.

**Literature-linked results**

- *theorem, exact match* — Kameko's monomial order, lower tau-filtered subspaces, admissible and inadmissible monomial predicates, and admissible monomial bases for polynomial cohit spaces. (6 declarations; Walker & Wood 2017)
- *theorem, exact match* — Trichotomy of Kameko's order, symmetric-group invariance of tau-subspaces, and equality of cohit dimension with the count of admissible monomials. (6 declarations; Walker & Wood 2017)

**Sources**: [Walker & Wood 2017](https://doi.org/10.1017/9781108333368), *Polynomials and the mod 2 Steenrod Algebra*; [Wood 1989](https://doi.org/10.1017/s0305004100067797), *Steenrod squares of polynomials and the Peterson conjecture*


### Cohen–Lada–May Additive Cartan–Steenrod Algebras and Polynomial Realizations

`PaperLib.AlgebraicTopology.SteenrodAlgebra.CartanSteenrod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/CartanSteenrod.lean) · 51 public theorems · 9 definitions · 880 lines

This module formalizes the Cohen–Lada–May additive Cartan–Steenrod relation $Q^s(1) \cdot x = Q^s(x) + \sum_{0 < i < d} Q^{s+i}(P_i x)$ on associative unital $R$-algebras equipped with downward dual Steenrod homology operations (`AlgebraicTopology.DualSteenrodOps`), proves the strong-induction decomposition of $Q^s(x)$ and its vanishing modulo squares $I^2$ under any multiplicative $R$-linear projection, and constructs positive-degree and degree-zero realizations on `Polynomial R` and $\mathbb{N} \to_0 R$:

1. Additive Dyer–Lashof operator and homogeneous submodule families (`PaperLib.AlgebraicTopology.SteenrodAlgebra.AdditiveCartanSteenrodOps`) together with the `Prop`-valued mixin class `PaperLib.AlgebraicTopology.SteenrodAlgebra.IsAdditiveCartanSteenrodAlgebra` encoding downward Steenrod grading and the Cohen–Lada–May relation in positive degrees.
2. Triangular double-sum reindexing (`PaperLib.AlgebraicTopology.SteenrodAlgebra.sum_Ioo_sub_reindex`), the inductive Cohen–Lada–May decomposition (`PaperLib.AlgebraicTopology.SteenrodAlgebra.exists_addQ_eq_mul_sum`), and vanishing modulo $I^2$ both along multiplicative $R$-linear projections (`PaperLib.AlgebraicTopology.SteenrodAlgebra.indecProj_addQ_mem_sq`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.quotient_indecProj_addQ_eq_zero`) and intrinsically on commutative $R$-algebras (`PaperLib.AlgebraicTopology.SteenrodAlgebra.addQ_mem_sq_of_mem_cartanHomogeneous`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.quotient_addQ_eq_zero_of_mem_cartanHomogeneous`).
3. Canonical recursive Dyer–Lashof operations on `Polynomial R` (`PaperLib.AlgebraicTopology.SteenrodAlgebra.polyCLMBasisQ`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.polyCLMAddQ`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.instIsAdditiveCartanSteenrodAlgebraPolynomial`) and $\mathbb{N} \to_0 R$ (`PaperLib.AlgebraicTopology.SteenrodAlgebra.finsuppCMul`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.finsuppCLMBasisQ`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.finsuppCLMAddQ`) intertwined by `AlgebraicTopology.finsuppToPoly`, together with positive-degree non-vacuity on $(X) \subseteq R[X]$ and $(\mathbb{Z}/2\mathbb{Z})[X]$, the degree-zero model (`PaperLib.AlgebraicTopology.SteenrodAlgebra.degreeZeroAdditiveCartanSteenrodOps`), and non-tautology witnesses (`PaperLib.AlgebraicTopology.SteenrodAlgebra.invalidPolyAdditiveCartanSteenrodOps`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.exists_isAdditiveCartanSteenrodAlgebra`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.exists_not_isAdditiveCartanSteenrodAlgebra`).

**Main definitions**

- `PaperLib.AlgebraicTopology.SteenrodAlgebra.AdditiveCartanSteenrodOps`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.IsAdditiveCartanSteenrodAlgebra`: additive Dyer–Lashof operations $Q^s : A \to A$, homogeneous $R$-submodules $A_d \subseteq A$, and the `Prop`-valued mixin class encoding downward Steenrod grading and the Cohen–Lada–May relation.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.finsuppCMul`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.finsuppCLMBasisQ`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.finsuppCLMAddQ`: divided-basis convolution product and recursive Dyer–Lashof operations on $\mathbb{N} \to_0 R$.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.polyCLMBasisQ`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.polyCLMAddQ`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.instAdditiveCartanSteenrodOpsPolynomial`: canonical positive-degree polynomial Cartan–Steenrod operations on `Polynomial R`.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.degreeZeroAdditiveCartanSteenrodOps`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.invalidPolyAdditiveCartanSteenrodOps`: degree-zero and invalid polynomial additive Cartan–Steenrod operation families.

**Main results**

- `PaperLib.AlgebraicTopology.SteenrodAlgebra.sum_Ioo_sub_reindex`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.exists_addQ_eq_mul_sum`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.indecProj_addQ_mem_sq`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.quotient_indecProj_addQ_eq_zero`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.addQ_mem_sq_of_mem_cartanHomogeneous`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.quotient_addQ_eq_zero_of_mem_cartanHomogeneous`: inductive decomposition of $Q^s(x)$ and vanishing modulo $I^2$ in indecomposable quotients.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.instIsAdditiveCartanSteenrodAlgebraPolynomial`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.finsuppToPoly_finsuppCMul`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.finsuppToPoly_finsuppCLMAddQ`: verification of the polynomial Cartan–Steenrod algebra and basis intertwining via `AlgebraicTopology.finsuppToPoly`.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.isAdditiveCartanSteenrodAlgebra_degreeZero`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.not_isAdditiveCartanSteenrodAlgebra_invalidPoly`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.exists_isAdditiveCartanSteenrodAlgebra`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.exists_not_isAdditiveCartanSteenrodAlgebra`: degree-zero model properties and positive and negative witnesses for `PaperLib.AlgebraicTopology.SteenrodAlgebra.IsAdditiveCartanSteenrodAlgebra`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Explicit Mod-$2$ Steenrod Higher Diagonals ($\Delta_i$) on Simplicial Sets

`PaperLib.AlgebraicTopology.SteenrodAlgebra.CupI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/CupI.lean) · 67 public theorems · 25 definitions · 1,486 lines

This module constructs Steenrod's explicit combinatorial higher diagonals $\Delta_i \colon C_*(K; \mathbb{Z}/2\mathbb{Z}) \to (C_*(K; \mathbb{Z}/2\mathbb{Z}))^{\otimes 2}$ on arbitrary simplicial sets $K \in \mathsf{SSet}$, proves their fundamental $\Sigma_2$-equivariant homotopy boundary relation \[ d \circ \Delta_i + \Delta_i \circ d = (1 + T) \circ \Delta_{i - 1} \qquad (i \ge 1) \] and chain-map property $d \circ \Delta_0 + \Delta_0 \circ d = 0$ via a unified finite telescoping identity on subsets of $\mathrm{Fin}(m + 1)$, and verifies naturality, degree vanishing for $i > m$, top-degree diagonal normalization $\Delta_m(\sigma) = \sigma \otimes \sigma$, and exact agreement of $\Delta_0$ with the Alexander–Whitney diagonal.

**Main declarations**

- `SimplexPair`, `Chain₁`, `Chain₂`, `faceSum`, `dChain₁`, `dLeft`, `dRight`, `dPair`, `swap₂`, `map_delta_apply`, `mapChain₁`, `mapPair`: concrete mod-$2$ simplicial chains and two-fold tensor chains with face naturality, boundary, factor swap, and functorial pushforward.
- `dPair_dPair`, `dPair_swap₂`, `mapPair_dPair`, `mapPair_swap₂`: differential and symmetry laws.
- `evalOne`, `evalPair`, `dCochain`, `evalPair_dPair_of_cocycles`: evaluation of cochain functions on `Chain₂` and vanishing on boundaries of cocycle pairs.
- `rankIn`, `leftSubset`, `rightSubset`, `subsetHomCard`, `pairOfSubsets`, `pairOfSubsetsOpt`, `steenrodDiag`, `steenrodDiagChain`: Steenrod's explicit higher diagonals $\Delta_i$.
- `steenrodDiag_naturality`, `steenrodDiag_of_gt`, `steenrodDiag_self`, `steenrodDiag_zero`, `steenrodDiag_boundary_zero`, `steenrodDiag_boundary_succ`: all structural identities for $\Delta_i$.

**Literature-linked results**

- *theorem, exact match* — Main proved theorems for Simplicial Cup-$i$ Diagonal Approximations in PaperLib.AlgebraicTopology.SteenrodAlgebra.CupI, proved unconditionally under standard Lean axioms. (6 declarations; Steenrod 1947; Steenrod & Epstein 1962)

**Sources**: [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Steenrod Algebras, Cartan–Serre Admissible Multi-Indices, and Reduced Power Operations

`PaperLib.AlgebraicTopology.SteenrodAlgebra.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/Defs.lean) · 97 public theorems · 21 definitions · 996 lines

Flags: 2 formalization caveats

This module develops the foundational definitions, exactness duality, combinatorial multi-index invariants, and graded algebraic interfaces for Steenrod square algebras and general-prime Steenrod reduced power algebras, extending `PaperLib.AlgebraicTopology.CharacteristicClass.SteenrodSquare`:

1. Short exact sequences of linear maps (`AlgebraicTopology.IsShortExactLinear`), their bridge to `PaperLib.AlgebraicTopology.IsShortExactAddHom`, and contravariant exactness of `LinearMap.dualMap` over fields (`AlgebraicTopology.IsShortExactLinear.dual_transpose`).
2. Mod-$2$ Adem binomial coefficients (`AlgebraicTopology.ademCoeff`), graded Steenrod square operations (`AlgebraicTopology.SteenrodSquares`), Steenrod square algebras (`AlgebraicTopology.IsSteenrodAlgebra`), and univariate homogeneous polynomial models (`Polynomial.monomialSubmodule`, `Polynomial.monomialLinearEquiv`) re-exported from `CharacteristicClass.SteenrodSquare`, complemented by `AlgebraicTopology.ademCoeff_one_one_zero` and the zero-operation non-tautology witness (`AlgebraicTopology.zeroSteenrodSquares`, `AlgebraicTopology.not_isSteenrodAlgebra_zero`).
3. Cartan–Serre $p$-admissible multi-indices (`AlgebraicTopology.IsAdmissibleMultiIndex`), integer and natural excess invariants (`AlgebraicTopology.multiIndexExcess`, `AlgebraicTopology.natExcess`), Euclidean reduced power indices and Bockstein remainders, and unstable/stable Eilenberg–Mac Lane cohomology generator predicates with high-degree stabilization and suspension monotonicity.
4. General-parameter Steenrod reduced power and Bockstein operation families (`AlgebraicTopology.ReducedPowerOps`), iterated graded cup powers (`AlgebraicTopology.gCupPow`), guarded Cartan terms (`AlgebraicTopology.gCartanTerm`), and Steenrod reduced power algebras (`AlgebraicTopology.IsReducedPowerAlgebra`) on graded non-unital semirings.

**Main declarations**

- `AlgebraicTopology.IsShortExactLinear`, `AlgebraicTopology.IsShortExactLinear.dual_transpose`: short exact sequences of module homomorphisms and dualization over fields.
- `AlgebraicTopology.ademCoeff_one_one_zero`, `AlgebraicTopology.zeroSteenrodSquares`, `AlgebraicTopology.not_isSteenrodAlgebra_zero` (together with `AlgebraicTopology.ademCoeff`, `AlgebraicTopology.SteenrodSquares`, `AlgebraicTopology.IsSteenrodAlgebra`, `Polynomial.monomialSubmodule`, `Polynomial.monomialLinearEquiv`, `Polynomial.instSteenrodSquaresMonomialSubmodule`, and `Polynomial.instIsSteenrodAlgebraMonomialSubmodule` re-exported from `PaperLib.AlgebraicTopology.CharacteristicClass.SteenrodSquare`): mod-$2$ Adem coefficients, Steenrod square algebras, homogeneous polynomial models, and zero-operation witnesses.
- `AlgebraicTopology.IsAdmissibleMultiIndex`, `AlgebraicTopology.multiIndexExcess`, `AlgebraicTopology.natExcess`, `AlgebraicTopology.bocksteinEpsilon`, `AlgebraicTopology.reducedPowerIndex`, `AlgebraicTopology.reducedPowerMultiIndex`: Cartan–Serre $p$-admissibility, excess invariants, and Euclidean degree decomposition.
- `AlgebraicTopology.IsCartanSerreIntegralGenerator`, `AlgebraicTopology.IsCartanSerreModGenerator`, `AlgebraicTopology.IsStableCartanSerreIntegralGenerator`, `AlgebraicTopology.IsStableCartanSerreModGenerator`, `AlgebraicTopology.eventually_isCartanSerreIntegralGenerator_iff`, `AlgebraicTopology.eventually_isCartanSerreModGenerator_iff`: unstable and stable Cartan–Serre cohomology generators, suspension monotonicity, and high-degree stabilization.
- `AlgebraicTopology.ReducedPowerOps`, `AlgebraicTopology.gCupPow`, `AlgebraicTopology.gCartanTerm`, `AlgebraicTopology.gCartanSummand`, `AlgebraicTopology.IsReducedPowerAlgebra`: Steenrod reduced power and Bockstein operations and the `Prop`-valued mixin characterizing Steenrod reduced power algebras.

**Literature-linked results**

- *theorem, exact match* — Cartan-Serre admissible multi-indices, excess invariants, integral/mod generators, and reduced power algebra axioms. (9 declarations; Steenrod & Epstein 1962; Cartan 1955)
- *theorem, exact match* — Bockstein parity indicator epsilon_k = k mod 2 and reduced power index r_k = (k - eps) / 2 in Cartan-Serre notation. (2 declarations; Cartan 1955; Steenrod & Epstein 1962)
- *theorem, exact match* — Linear transpose exactness duality, specialization of Cartan-Serre admissibility to p = 2, and unitality/degree laws in reduced power algebras. (5 declarations; Steenrod & Epstein 1962; Serre 1953)

**Sources**: [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; [Serre 1953](https://doi.org/10.1007/bf02564562), *Cohomologie modulo 2 des complexes d’Eilenberg-MacLane*; [Cartan 1955](https://zbmath.org/?q=an%3A0064.17201), *Sur l'itération des opérations de Steenrod*


### Downward Dual Steenrod Homology Operations and Nishida Diagonal Relations

`PaperLib.AlgebraicTopology.SteenrodAlgebra.DualSteenrod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/DualSteenrod.lean) · 60 public theorems · 12 definitions · 816 lines

This module formalizes downward-acting dual Steenrod homology operations $P_j = \mathcal{P}_*^j$ on modules over a commutative semiring $R$, the `Prop`-valued mixin class `AlgebraicTopology.IsDualSteenrodModule` requiring degree-$0$ normalization $P_0 = \mathrm{id}$ and local finiteness (unstability), the Steenrod annihilation predicate (`AlgebraicTopology.IsSteenrodAnnihilated`) and its closure under linear combinations and Cartan products, concrete canonical realizations on both the divided-polynomial module $\mathbb{N} \to_0 R$ (modeling $H_{2*}(\mathbb{CP}^\infty; R)$ and $H_*(B\Sigma_2; R)$) and the polynomial algebra $R[X]$, trivial and zero operator models, truncation-free mod-$2$ generalized integer binomial coefficient representatives $\binom{s-r}{k} \bmod 2$ (`AlgebraicTopology.modTwoGenChoose`), Nishida binomial coefficients (`AlgebraicTopology.nishidaCoeff`), guarded $\mathbb{N}$-indexed Nishida summands (`AlgebraicTopology.nishidaSummand`), the $R$-linear Nishida–Steenrod–Epstein diagonal homomorphism $M \otimes_R (\mathbb{N} \to_0 R) \to N$ (`AlgebraicTopology.nishidaDiagonalMapFinsupp`), and the collapse of both the Nishida diagonal and the guarded Nishida sum on Steenrod-annihilated classes.

**Main declarations**

- `AlgebraicTopology.DualSteenrodOps`, `AlgebraicTopology.IsDualSteenrodModule`: $R$-linear downward dual Steenrod operations $P_j : M \to M$ and `Prop`-valued mixin class requiring $P_0 = \mathrm{id}$ and local finiteness.
- `AlgebraicTopology.IsSteenrodAnnihilated`: predicate stating that $P_j x = 0$ for all $j > 0$, together with closure under linear operations and Cartan products.
- `AlgebraicTopology.finsuppSteenrodP`, `AlgebraicTopology.instDualSteenrodOpsFinsupp`, `AlgebraicTopology.instIsDualSteenrodModuleFinsupp`: canonical divided-polynomial dual Steenrod operations $P_j(\beta_n) = \binom{n-j}{j} \beta_{n-j}$ on $\mathbb{N} \to_0 R$.
- `AlgebraicTopology.polySteenrodP`, `AlgebraicTopology.instDualSteenrodOpsPolynomial`, `AlgebraicTopology.instIsDualSteenrodModulePolynomial`, `AlgebraicTopology.finsuppToPoly`: polynomial dual Steenrod operations on $R[X]$ compatible with the divided-polynomial projection $\beta_n \mapsto X^n$.
- `AlgebraicTopology.trivialDualSteenrodOps`, `AlgebraicTopology.isDualSteenrodModule_trivial`, `AlgebraicTopology.zeroDualSteenrodOps`, `AlgebraicTopology.not_isDualSteenrodModule_zero`: trivial and zero dual Steenrod operations on any $R$-module $M$.
- `AlgebraicTopology.modTwoGenChoose`, `AlgebraicTopology.natCast_modTwoGenChoose_succ_left`: truncation-free mod-$2$ generalized binomial coefficient representative for $\binom{s-r}{k}$ and its Pascal recurrence over $\mathbb{Z}/2\mathbb{Z}$ across positive, zero, and negative upper indices.
- `AlgebraicTopology.nishidaCoeff`, `AlgebraicTopology.nishidaCoeff_five_four_two`: Nishida binomial coefficients $\binom{s-r}{r-2i} \bmod 2$ and negative-codimension non-truncation witness.
- `AlgebraicTopology.nishidaSummand`, `AlgebraicTopology.nishidaDiagonalMapFinsupp`, `AlgebraicTopology.nishidaDiagonalMapFinsupp_tmul_single_of_isSteenrodAnnihilated`, `AlgebraicTopology.sum_nishidaCoeff_of_isSteenrodAnnihilated`, `AlgebraicTopology.sum_nishidaCoeff_of_isSteenrodAnnihilated_of_le`, `AlgebraicTopology.sum_nishidaCoeff_of_isSteenrodAnnihilated_of_lt`: guarded $\mathbb{N}$-indexed Nishida summands, the $R$-linear Nishida–Steenrod–Epstein diagonal map $M \otimes_R (\mathbb{N} \to_0 R) \to N$, and their collapse on Steenrod-annihilated classes.

**Literature-linked results**

- *theorem, exact match* — Downward dual Steenrod operations P_j, Nishida binomial coefficients, and the Nishida diagonal map on polynomial/finsupp modules. (5 declarations; Nishida 1968)
- *theorem, exact match* — Evaluation of dual Steenrod operations on polynomial powers and Nishida diagonal sum identities on Steenrod-annihilated generators. (5 declarations; Nishida 1968)

**Sources**: [Nishida 1968](https://doi.org/10.3792/pja/1195521291), *Cohomology operations in iterated loop spaces*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*


### Steenrod Operations and the Dyer–Lashof–Nishida Algebra $H_*(QS^0; \mathbb{Z}/2\mathbb{Z})$

`PaperLib.AlgebraicTopology.SteenrodAlgebra.DyerLashof.QSZeroHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/DyerLashof/QSZeroHomology.lean) · 46 public theorems · 10 definitions · 939 lines

Flags: **1 megatheorem** (stated, not proved) · 24 results depend on megatheorems

This module develops the universal evaluation interface for May's free unstable Dyer–Lashof algebra $\mathbb{P}_0$, constructs natural mod-$2$ Steenrod operations on singular cohomology and homology under standard Lean axioms, packages the Dyer–Lashof–Nishida structure of $H_*(QS^0; \mathbb{Z}/2\mathbb{Z})$, and derives their standard algebraic and homological consequences.

**Megatheorems (literature results taken as axioms)**

- `qsZero_modTwoHomology_dyerLashof_structure` — Dyer–Lashof–Nishida and Barratt–Priddy–Quillen homology theorem for $QS^0$ [Araki & Kudo 1956; Dyer & Lashof 1962; Nishida 1968; Barratt & Priddy 1972]

**Main definitions**

- `PaperLib.AlgebraicTopology.ZMod2CommAlgebraStruct`: commutative associative $\mathbb{Z}/2\mathbb{Z}$-bilinear multiplication with identity on an existing `AddCommGroup` and `Module (ZMod 2)`, promoting it to `CommRing` and `Algebra (ZMod 2)` without typeclass diamonds.
- `PaperLib.AlgebraicTopology.mayFreeEvalAt`: unique $\mathbb{Z}/2\mathbb{Z}$-algebra homomorphism $\iota_{x_0} \colon \mathbb{P}_0 \to A$ sending each strictly allowable generator $X_J$ to $Q^J(x_0)$.
- `PaperLib.TopCat.modTwoCohomologyMap`: contravariant pullback $f^*$ on mod-$2$ singular cohomology.
- `PaperLib.TopCat.IsNaturalModTwoSteenrodSystem`: predicate characterizing a natural system of mod-$2$ cohomological Steenrod squares $\mathrm{Sq}^r_n$ and Kronecker-dual downward homological Steenrod operations $P_r$ on `TopCat.{0}`.
- `PaperLib.AlgebraicTopology.IsQSZeroDyerLashofStructure`: predicate characterizing the Pontryagin loop product, inverse component class $[-1]$, unstable Kudo–Araki and Cartan–Nishida Dyer–Lashof operations $Q^s$, and group-completion localization $\mathbb{P}_0[X_{[]}^{-1}] \cong H_*(QS^0; \mathbb{Z}/2\mathbb{Z})$.

**Main results**

- Under standard Lean axioms:
- `PaperLib.AlgebraicTopology.mayFreeEvalAt_mayToFreeUnstableLinear` and `PaperLib.AlgebraicTopology.mayFreeEvalAt_mayToFreeUnstableLinear_mayWord`: universal intertwining between May's linear transport $\Psi \colon \mathcal{R} \to \mathbb{P}_0$ and $\iota_{x_0}$ for any degree-$0$ class $x_0$ in an unstable graded Kudo–Araki Dyer–Lashof algebra.
- `PaperLib.AlgebraicTopology.linearIndependent_dyerLashofWord_of_injective_mayFreeEvalAt`: linear independence of $\{Q^I(x_0) \mid I \in \mathcal{B}_{\mathcal{R}}\}$ whenever $\iota_{x_0}$ is injective.
- `PaperLib.AlgebraicTopology.bijective_mayFreeEvalAt_mayFreeBasepoint`: base case on $\mathbb{P}_0$ at $x_0 = X_{[]}$.
- `PaperLib.AlgebraicTopology.not_isUnit_mayFreeBasepoint` and `PaperLib.AlgebraicTopology.not_injective_mayFreeEvalAt_gen_two`: hypothesis-sharpness counterexamples (non-invertibility of $X_{[]}$ prior to group completion, and failure of injectivity when $\deg(x_0) > 0$).
- `PaperLib.TopCat.modTwoCohomology_steenrod_existence`: existence of natural mod-$2$ Steenrod squares and Kronecker-dual downward homological Steenrod operations on all `X : TopCat.{0}`, proved directly from `PaperLib.AlgebraicTopology.SteenrodAlgebra.SingularSteenrod`, inducing the right $\mathcal{A}$-module structure `PaperLib.TopCat.instModuleModTwoSteenrodAlgebraOpModTwoHomology` and the annihilation criterion `PaperLib.TopCat.isModTwoSteenrodAnnihilated_iff_isSteenrodAnnihilated`.
- Published literature pillars (`megatheorem`) and `@[megatheorem_corollary]` consequences:
- `PaperLib.AlgebraicTopology.qsZero_modTwoHomology_dyerLashof_structure`: Pontryagin algebra, Dyer–Lashof–Nishida structure, and group-completion localization on `QSZero.ModTwoHomology`, yielding `PaperLib.AlgebraicTopology.linearIndependent_dyerLashofWord_qsZeroClassOne` and `PaperLib.AlgebraicTopology.algebraicIndependent_qsZeroTranslatedGen`.

**Literature-linked results**

- *theorem, exact match* — Proved under standard Lean axioms via simplicial cup-i Steenrod squares, acyclic models, and finite-support Kronecker duality: existence of natural mod-2 Steenrod squares Sq^r_n on singular cohomology H*(X; 𝔽_2) and Kronecker-dual downward Steenrod operations P_r on H_*(X; 𝔽_2) satisfying unitality, instability, squaring on top degree, Cartan formula, graded Adem relations, and naturality (Steenrod–Epstein 1962, Chapters I, VII, and VIII). (1 declaration; Steenrod 1947; Adem 1952; Serre 1953; Steenrod & Epstein 1962)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem: Dyer–Lashof–Nishida and Barratt–Priddy–Quillen structure theorem on H_*(QS^0; 𝔽_2) giving a commutative Pontryagin loop-product ring structure with identity [0] and inverse component [-1], unstable Kudo–Araki and Nishida relations, injective evaluation of the free unstable Dyer–Lashof algebra on [1], and localization at [-1] (Cohen–Lada–May 1976, LNM 533, Part I, Theorems 1.1 and 4.2). (1 declaration; Araki & Kudo 1956; Dyer & Lashof 1962; Nishida 1968; Barratt & Priddy 1972)
- *theorem, exact match* — Intertwining of May's linear transport with universal evaluation, injectivity of May's free unstable algebra map into H_*(QS^0; 𝔽_2), linear independence of allowable Dyer–Lashof words on [1], and algebraic independence of the translated polynomial generators Q^J([1]) * [-1]^{2^{ℓ(J)}} in H_*(Q_0 S^0; 𝔽_2). (4 declarations; Dyer & Lashof 1962; Cohen, Lada & May 1976)

**Sources**: [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Adams 1978](https://doi.org/10.1515/9781400821259), *Infinite Loop Spaces*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Serre 1953](https://doi.org/10.1007/bf02564562), *Cohomologie modulo 2 des complexes d’Eilenberg-MacLane*; [Araki & Kudo 1956](https://doi.org/10.2206/kyushumfs.10.85), *Topology of Hn-spaces and H-squaring operations*; [Dyer & Lashof 1962](https://doi.org/10.2307/2372804), *Homology of Iterated Loop Spaces*; [Nishida 1968](https://doi.org/10.3792/pja/1195521291), *Cohomology operations in iterated loop spaces*; …


### Dyadic Exponent Matrices and Kameko's Squaring Isomorphism

`PaperLib.AlgebraicTopology.SteenrodAlgebra.KamekoSquaring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/KamekoSquaring.lean) · 29 public theorems · 10 definitions · 953 lines

This module develops Kameko's dyadic bit-matrix and row-weight (`τ`-sequence) calculus on multivariate polynomial algebras `MvPolynomial σ (ZMod 2)`, proves the squarefree Steenrod square expansion and Wood-assisted hitness of `x_S * (Sq^t Q)^2` at `|S| ≤ β(|S| + 2e)`, and constructs Kameko's up-shift `ϕ` and down-shift squaring operator `Sq⁰_*` together with Kameko's squaring isomorphism theorem when `steenrodBeta n = Fintype.card σ`.

**Main declarations**

- `AlgebraicTopology.monomialBit`, `AlgebraicTopology.monomialTau`, `AlgebraicTopology.monomialSigma`, `AlgebraicTopology.natSeqLexLT`: dyadic bit entries, row weights, exponent profiles, and sequence lexicographic strict order.
- `AlgebraicTopology.mvSteenrodSq_prod_X_mem_span`, `AlgebraicTopology.sqfree_mul_sq_mvSteenrodSq_mem_mvHitSubmodule`: action of Steenrod squares on squarefree monomials and Wood-assisted hitness of `x_S * (Sq^t Q)^2` at `|S| ≤ β(|S| + 2e)`.
- `AlgebraicTopology.kamekoPhi`, `AlgebraicTopology.kamekoSqZeroBar`, `AlgebraicTopology.kamekoSqZeroStar`, `AlgebraicTopology.kamekoPhiIndecomposables`, `AlgebraicTopology.kamekoSqZeroStarEquiv`: Kameko's squaring operators and graded vector-space isomorphism at `steenrodBeta n = Fintype.card σ`.

**Literature-linked results**

- *theorem, exact match* — Dyadic exponent bit-matrices, tau/sigma invariants, Kameko's phi doubling map, and Kameko's down-squaring isomorphism Sq_0*. (8 declarations; Walker & Wood 2017)
- *theorem, exact match* — Kameko splitting Sq_0Bar o phi = id, interaction of Sq_0 with Steenrod squares, and Kameko's hitness theorem below beta. (6 declarations; Walker & Wood 2017; Wood 1989)

**Sources**: [Walker & Wood 2017](https://doi.org/10.1017/9781108333368), *Polynomials and the mod 2 Steenrod Algebra*; [Wood 1989](https://doi.org/10.1017/s0305004100067797), *Steenrod squares of polynomials and the Peterson conjecture*


### Connected Hopf Algebra Self-Duality, Hit Actions, and Suspended Duals

`PaperLib.AlgebraicTopology.SteenrodAlgebra.MargolisDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/MargolisDuality.lean) · 59 public theorems · 12 definitions · 769 lines

This module develops operator and representation transport across self-duality isomorphisms (`AlgebraicTopology.transportDualOp` and `AlgebraicTopology.transportDualAct`), antipode-twisted hit-action identities on linear duals of algebras via `Algebra.dualLeftHit` and `Algebra.dualRightHit`, truncation-free suspended duals `AlgebraicTopology.SuspendedDual` and short exact functoriality, and Margolis self-duality of connected finite-dimensional graded Hopf algebras with a one-dimensional top socle (`AlgebraicTopology.IsConnectedHopfSocle`), together with the Frobenius functional bridge (`AlgebraicTopology.IsConnectedHopfSocle.isFrobeniusFunctional_socleDual`).

**Main declarations**

- `AlgebraicTopology.transportDualOp`, `AlgebraicTopology.transportDualAct`: operator and representation transport across $\theta : M \simeq_R M^*$.
- `AlgebraicTopology.SuspendedDual`, `AlgebraicTopology.IsShortExactLinear.suspendedDual`: truncation-free $N$-suspended duals $(\Sigma^N DV)_k$ and short exact functoriality.
- `AlgebraicTopology.IsConnectedHopfSocle`, `AlgebraicTopology.margolisThetaLinearEquiv`, `AlgebraicTopology.margolisThetaRightLinearEquiv`, `AlgebraicTopology.IsConnectedHopfSocle.isFrobeniusFunctional_socleDual`: connected Hopf socle predicate, Margolis self-duality equivalences, Frobenius functional bridge, `HopfAlgebra` specialization, and the exterior model $E(1)$.

**Literature-linked results**

- *theorem, exact match* — Connected Hopf-socle axiomatization, suspended duals, and the Margolis theta self-duality bilinear/linear pairings. (6 declarations; Margolis 1983)
- *theorem, exact match* — Frobenius functional duality of connected Hopf socles, nondegeneracy and injectivity of margolisTheta, and antipode hit-action identities. (5 declarations; Margolis 1983)

**Sources**: [Margolis 1983](https://doi.org/10.1016/s0924-6509(08)x7026-6), *Spectra and the Steenrod Algebra: Modules over the Steenrod Algebra and the Stable Homotopy Category*


### Mod-$p$ Steenrod--Milnor Operations on Exterior--Polynomial Algebras

`PaperLib.AlgebraicTopology.SteenrodAlgebra.MilnorAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/MilnorAction.lean) · 23 public theorems · 24 definitions · 1,370 lines

For a parameter $p \in \mathbb{N}$ and an arbitrary variable index type $\iota$, let \[ P_\iota := E_{\mathbb{Z}/p\mathbb{Z}}(x_k : k \in \iota) \otimes_{\mathbb{Z}/p\mathbb{Z}} (\mathbb{Z}/p\mathbb{Z})[y_k : k \in \iota] \] be the tensor product of the exterior algebra on $(x_k)_{k \in \iota}$ and the multivariate polynomial ring on $(y_k)_{k \in \iota}$. Viewing the Milnor dual Steenrod algebra $\mathcal{A}_p^* = E(\tau_0, \tau_1, \dots) \otimes (\mathbb{Z}/p\mathbb{Z})[\xi_1, \xi_2, \dots]$ as acting via the graded coaction sending \[ x_k \longmapsto 1 \otimes x_k + \sum_{s \ge 0} \tau_s \otimes y_k^{p^s}, \qquad y_k \longmapsto 1 \otimes y_k + \sum_{i \ge 1} \xi_i \otimes y_k^{p^i}, \] extracting the coefficient of the dual Milnor monomial $\tau_S \xi^R$ defines the $(\mathbb{Z}/p\mathbb{Z})$-linear Steenrod--Milnor operation $\mathrm{St}^{S, R} : P_\iota \to P_\iota$ for every finite subset $S \subset \mathbb{N}$ and finitely supported sequence $R : \mathbb{N}_+ \to_0 \mathbb{N}$.

**Main declarations**

- `AlgebraicTopology.PolynomialExteriorAlgebra`, `AlgebraicTopology.extGen`, `AlgebraicTopology.polyGen`: the algebra $P_\iota$ and its exterior and polynomial generators $x_k, y_k$.
- `AlgebraicTopology.milnorOp`: the full Steenrod--Milnor operations $\mathrm{St}^{S, R}$ on $P_\iota$, extending `AlgebraicTopology.milnorPolyOp`.
- `AlgebraicTopology.milnorOp_empty_mul`, `AlgebraicTopology.milnorOp_mul_of_mem_exteriorPower`, `AlgebraicTopology.milnorOp_eq_zero_of_exteriorPower_lt`, `AlgebraicTopology.milnorOp_eq_zero_of_totalDegree_lt`, `AlgebraicTopology.milnorOp_singleton_extGen_mul_witness`: the sign-free Cartan formula for $S = \emptyset$, the graded Koszul Cartan formula for arbitrary $(S, R)$, exterior and polynomial stability, and the explicit odd-characteristic Koszul sign witness on $x_j x_k$.

**Literature-linked results**

- *theorem, exact match* — Graded exterior-polynomial algebra E(x_k) tensor F_p[y_k] and the Milnor basis action milnorOp. (4 declarations; Milnor 1958)
- *theorem, exact match* — Evaluation of Milnor basis operations Q_E P^R on exterior and polynomial generators together with degree vanishing bounds. (5 declarations; Milnor 1958)

**Sources**: [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Milnor Basis Block Calculus and Lookup Tables on $\mathcal{A}(2)$ and $\mathcal{B}(2)$

`PaperLib.AlgebraicTopology.SteenrodAlgebra.MilnorBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/MilnorBasis.lean) · 49 public theorems · 6 definitions · 591 lines

This module extends `PaperLib.AlgebraicTopology.CharacteristicClass.MilnorBasis` with top-degree and zero-degree Milnor index characterizations, basis extensionality and homogeneous degree-bound lemmas on `AlgebraicTopology.SteenrodA2` and `AlgebraicTopology.SteenrodB2`, finite pair-lookup and Adem-range combinators for list-parity operators over $\mathbb{F}_2$, lower-triangular $Q_2$-block endomorphisms (`AlgebraicTopology.blockLinearMapA2`), and the direct $k < 8$ Milnor product transition table (`AlgebraicTopology.milnorSqTermsB2Direct`) and its parity equivalence with `AlgebraicTopology.milnorSqB2`.

**Main declarations**

- `AlgebraicTopology.MilnorBasisB2.deg_eq_zero_iff`, `AlgebraicTopology.MilnorBasisB2.deg_eq_sixteen_iff`, `AlgebraicTopology.MilnorBasisA2.deg_eq_zero_iff`, `AlgebraicTopology.MilnorBasisA2.deg_eq_twenty_three_iff`, `AlgebraicTopology.MilnorBasisA2.deg_toB2_add` (building on `MilnorBasisB2`, `MilnorBasisA2`, `SteenrodB2`, `SteenrodA2`, `basisVec`, `basisB2`, `basisA2`, `subspaceB2`, and `subspaceA2` re-exported from `CharacteristicClass.MilnorBasis`): unit and top-degree characterizations and truncation degree decomposition.
- `AlgebraicTopology.linearMap_ext_basisVec`, `AlgebraicTopology.subspaceA2_eq_bot_of_gt`, `AlgebraicTopology.basisA2_mem_subspaceA2`, `AlgebraicTopology.subspaceB2_eq_bot_of_gt`, `AlgebraicTopology.basisB2_mem_subspaceB2`, `AlgebraicTopology.embedB2_basisB2`: basis extensionality and homogeneous subspace membership and vanishing bounds.
- `AlgebraicTopology.vecOfList_apply_eq_zero_of_not_mem`, `AlgebraicTopology.linearMapOfList_zero`, `AlgebraicTopology.linearMapOfList_smul_nat`, `AlgebraicTopology.linearMapOfList_eq_iff`, `AlgebraicTopology.lookupPairsB2`, `AlgebraicTopology.allMilnorBasisB2`, `AlgebraicTopology.ademPairs`, `AlgebraicTopology.listOddCount`, `AlgebraicTopology.vecOfList_apply_eq_cond_listOddCount`, `AlgebraicTopology.vecOfList_eq_of_oddCount_all`: list-parity extensionality, Boolean parity fold, and finite table-lookup combinators on $\mathcal{B}(2)$.
- `AlgebraicTopology.coeffQ2_basisA2_zero`, `AlgebraicTopology.coeffQ2_basisA2_one`, `AlgebraicTopology.projB2_vecOfList`, `AlgebraicTopology.coeffQ2_vecOfList`, `AlgebraicTopology.iotaQ2_vecOfList`, `AlgebraicTopology.blockLinearMapA2`, `AlgebraicTopology.blockLinearMapA2_comp`, `AlgebraicTopology.blockLinearMapA2_add`, `AlgebraicTopology.blockLinearMapA2_smul`, `AlgebraicTopology.blockLinearMapA2_nsmul`, `AlgebraicTopology.blockLinearMapA2_sum`: list-parity $Q_2$-projections and lower-triangular block endomorphism calculus on $\mathcal{A}(2) \cong \mathcal{B}(2) \oplus \Sigma^7 \mathcal{B}(2)$.
- `AlgebraicTopology.milnorSqTermsB2Direct`, `AlgebraicTopology.deg_of_mem_milnorSqTermsB2Direct`, `AlgebraicTopology.vecOfList_milnorSqTermsB2_eq_direct`, `AlgebraicTopology.linearMapOfList_milnorSqTermsB2_eq_direct`: degree-shift law for the direct $k < 8$ Milnor product transition list and parity agreement with `milnorSqTermsB2` on $\mathcal{B}(2)$.

**Literature-linked results**

- *theorem, narrower than source* — Milnor basis lookup tables and block linear operator decompositions on A(2) and B(2). (4 declarations; Milnor 1958; Monks 1994)
- *theorem, narrower than source* — Top-degree characterizations of A(2) (deg 23) and B(2) (deg 16) and Milnor basis agreement with Sq^n tables. (5 declarations; Milnor 1958; Kraines 1971)

**Sources**: [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*; [Monks 1994](https://doi.org/10.1090/s0002-9939-1994-1207540-3), *Polynomial Modules Over the Steenrod Algebra and Conjugation in the Milnor Basis*; [Kraines 1971](https://doi.org/10.1112/blms/3.3.363), *On Excess in the Milnor Basis*


### Linear Milnor Antipode, Coproduct, and $Q_2$-Duality on $\mathcal{A}(2)$ and $\mathcal{B}(2)$

`PaperLib.AlgebraicTopology.SteenrodAlgebra.MilnorDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/MilnorDuality.lean) · 29 public theorems · 6 definitions · 452 lines

This module transports the truncated Milnor polynomial antipode, coproduct, top-degree complement involutions, and $Q_2$-extension short exact duality directly onto the finite $\mathbb{F}_2$-linear Milnor basis coordinate spaces `AlgebraicTopology.SteenrodA2` and `AlgebraicTopology.SteenrodB2` of $\mathcal{A}(2)^* \cong P(3, 2, 1)$ and $\mathcal{B}(2)^* \cong P(3, 2)$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.SteenrodAlgebra.compMilnorA2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.compMilnorB2`: top-degree complement involutions $(r_1, r_2, r_3) \mapsto (7 - r_1, 3 - r_2, 1 - r_3)$ and $(r_1, r_2) \mapsto (7 - r_1, 3 - r_2)$ reversing topological degree on $I_{\mathcal{A}(2)}$ and $I_{\mathcal{B}(2)}$.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.chiMilnorA2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.chiMilnorB2`: $\mathbb{F}_2$-linear Milnor antipodes on `AlgebraicTopology.SteenrodA2` and `AlgebraicTopology.SteenrodB2`.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.psiMilnorA2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.psiMilnorB2`: $\mathbb{F}_2$-linear Milnor coproducts on `AlgebraicTopology.SteenrodA2` and `AlgebraicTopology.SteenrodB2`.

**Main results**

- `PaperLib.AlgebraicTopology.SteenrodAlgebra.chiMonB_zero_third`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.chiMonZMod_zero_third`: vanishing of the Milnor antipode on $P(3, 2)$ at positive $\xi_3$-exponents.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.compMilnorA2_compMilnorA2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.deg_compMilnorA2_add`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.compMilnorA2_unit`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.compMilnorA2_top`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.compMilnorB2_compMilnorB2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.deg_compMilnorB2_add`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.compMilnorB2_unit`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.compMilnorB2_top`: involutivity, degree-sum duality, and unit/top swapping for the complement involutions.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.chiMilnorA2_basisA2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.chiMilnorB2_basisB2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.chiMilnorA2_basisA2_top`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.chiMilnorB2_basisB2_top`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.chiMilnorA2_comp_embedB2`: basis evaluation, top-class invariance, and compatibility with `AlgebraicTopology.embedB2`.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.psiMilnorA2_basisA2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.psiMilnorB2_basisB2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.psiMilnorA2_top_eq_left`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.psiMilnorA2_top_eq_right`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.psiMilnorB2_top_eq_left`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.psiMilnorB2_top_eq_right`: basis evaluation and top-class conjugate coproduct identities on `SteenrodA2` and `SteenrodB2`.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.isShortExactLinear_iotaQ2_projB2`, `PaperLib.AlgebraicTopology.SteenrodAlgebra.isShortExactLinear_dualMap_projB2_iotaQ2`: short exactness of the $Q_2$-extension $0 \to \Sigma^7 \mathcal{B}(2) \xrightarrow{\iota_{Q_2}} \mathcal{A}(2) \xrightarrow{\pi_{\mathcal{B}(2)}} \mathcal{B}(2) \to 0$ and its $\mathbb{F}_2$-linear dual.

**Sources**: [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*; Hatcher 2002, *Algebraic topology*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### $\mathrm{GL}_n$-Equivariance of Mod-$p$ Steenrod--Milnor Operations on $P_n$

`PaperLib.AlgebraicTopology.SteenrodAlgebra.MilnorEquivariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/MilnorEquivariance.lean) · 10 public theorems · 3 definitions · 365 lines

For a natural number $p$, an integer $n$, and $\sigma \in \mathrm{GL}_n(\mathbb{Z}/p\mathbb{Z})$, linear column substitution acts on the exterior--polynomial algebra $P_n = E_{\mathbb{Z}/p\mathbb{Z}}(x_0, \dots, x_{n-1}) \otimes_{\mathbb{Z}/p\mathbb{Z}} (\mathbb{Z}/p\mathbb{Z})[y_0, \dots, y_{n-1}]$ by the $(\mathbb{Z}/p\mathbb{Z})$-algebra automorphism sending \[ x_j \longmapsto \sum_{k=0}^{n-1} \sigma_{k, j} x_k, \qquad y_j \longmapsto \sum_{k=0}^{n-1} \sigma_{k, j} y_k. \] When $p$ is prime, every Steenrod--Milnor operation $\mathrm{St}^{S, R}$ on $P_n$ commutes with this action of $\mathrm{GL}_n(\mathbb{F}_p)$ (and hence $\mathrm{SL}_n(\mathbb{F}_p)$).

**Main declarations**

- `AlgebraicTopology.generalLinearExtPolyAlgHom`, `AlgebraicTopology.specialLinearExtPolyAlgHom`: the $\mathrm{GL}_n(\mathbb{Z}/p\mathbb{Z})$ and $\mathrm{SL}_n(\mathbb{Z}/p\mathbb{Z})$ linear substitution automorphisms on `PolynomialExteriorAlgebra p (Fin n)`.
- `AlgebraicTopology.generalLinearExtPolyAlgHom_extGen`, `AlgebraicTopology.generalLinearExtPolyAlgHom_polyGen`, `AlgebraicTopology.generalLinearExtPolyAlgHom_includeRight`, `AlgebraicTopology.generalLinearExtPolyAlgHom_one`, `AlgebraicTopology.generalLinearExtPolyAlgHom_mul`, `AlgebraicTopology.generalLinearExtPolyAlgHom_bijective`: generator evaluation, group functoriality, and bijectivity.
- `AlgebraicTopology.generalLinearExtPolyAlgHom_milnorOp`, `AlgebraicTopology.specialLinearExtPolyAlgHom_milnorOp`: $\mathrm{GL}_n(\mathbb{F}_p)$ and $\mathrm{SL}_n(\mathbb{F}_p)$ equivariance of every Steenrod--Milnor operation `AlgebraicTopology.milnorOp`.

**Literature-linked results**

- *theorem, exact match* — Canonical algebra automorphisms of E(x) tensor F_p[y] induced by GL_n(Z/pZ) and SL_n(Z/pZ). (2 declarations; Milnor 1958)
- *theorem, exact match* — GL_n(Z/pZ)- and SL_n(Z/pZ)-equivariance of all mod-p Steenrod-Milnor basis operations on P_n. (3 declarations; Milnor 1958; Steenrod & Epstein 1962)

**Sources**: [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Pure-Polynomial Mod-$p$ Milnor Operations and $\mathrm{GL}_n$-Equivariance

`PaperLib.AlgebraicTopology.SteenrodAlgebra.MilnorPolynomialAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/MilnorPolynomialAction.lean) · 20 public theorems · 3 definitions · 686 lines

For a parameter $p \in \mathbb{N}$ and an arbitrary variable index type $\iota$, the polynomial algebra $(\mathbb{Z}/p\mathbb{Z})[y_k : k \in \iota]$ carries the Milnor coaction \[ \Psi(y_k) = y_k + \sum_{i \ge 1} y_k^{p^i} \xi_i \in (\mathbb{Z}/p\mathbb{Z})[y_\iota][\xi_1, \xi_2, \dots]. \] Extracting the coefficient of the Milnor dual monomial $\xi^R$ for any finitely supported exponent sequence $R : \mathbb{N}_+ \to_0 \mathbb{N}$ yields the $(\mathbb{Z}/p\mathbb{Z})$-linear operation $\mathrm{St}^{\emptyset, R}$ on $(\mathbb{Z}/p\mathbb{Z})[y_\iota]$.

**Main declarations**

- `AlgebraicTopology.totalMilnorPolyTrunc`, `AlgebraicTopology.milnorPolyOp`: the truncated polynomial Milnor coaction and the operation $\mathrm{St}^{\emptyset, R}$ on `MvPolynomial ι (ZMod p)`.
- `AlgebraicTopology.milnorPolyOp_zero_apply`, `AlgebraicTopology.milnorPolyOp_one`, `AlgebraicTopology.milnorPolyOp_C`, `AlgebraicTopology.milnorPolyOp_zero_X`, `AlgebraicTopology.milnorPolyOp_single_X`, `AlgebraicTopology.milnorPolyOp_X_of_ne`, `AlgebraicTopology.milnorPolyOp_mul`: evaluation on constants and coordinate variables together with the Cartan product formula.
- `AlgebraicTopology.milnorPolyOp_eq_zero_of_totalDegree_lt`, `AlgebraicTopology.milnorPolyOp_isHomogeneous`: total-degree stability and homogeneity degree shift.
- `AlgebraicTopology.totalMilnorPolyTrunc_X_pow_prime_pow`, `AlgebraicTopology.milnorPolyOp_single_X_pow_prime_pow`, `AlgebraicTopology.milnorPolyOp_X_pow_prime_pow_of_ne`: Frobenius-power formulas when $p$ is prime.
- `AlgebraicTopology.generalLinearGroup_smul_milnorPolyOp`, `AlgebraicTopology.specialLinearGroup_smul_milnorPolyOp`, `AlgebraicTopology.milnorPolyOp_mem_generalLinear_fixedPoints`, `AlgebraicTopology.milnorPolyOp_mem_specialLinear_fixedPoints`: $\mathrm{GL}_n(\mathbb{F}_p)$ and $\mathrm{SL}_n(\mathbb{F}_p)$ equivariance and preservation of invariant subalgebras.

**Literature-linked results**

- *theorem, exact match* — Truncated total Milnor coaction algebra homomorphism and coefficient extraction defining milnorPolyOp on MvPolynomial. (2 declarations; Milnor 1958)
- *theorem, exact match* — GL_n/SL_n-equivariance, Dickson-invariant preservation, and homogeneity of pure-polynomial Milnor operations. (6 declarations; Milnor 1958)

**Sources**: [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*


### Minimal Spikes, Singer's Theorem, and Cross-Rank Hit Conjectures

`PaperLib.AlgebraicTopology.SteenrodAlgebra.MinimalSpike` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/MinimalSpike.lean) · 12 public theorems · 7 definitions · 917 lines

This module introduces spikes and minimal spikes in `MvPolynomial (Fin k) (ZMod 2)`, proves their existence and uniqueness whenever Peterson's condition `(n + k).popcount ≤ k` holds together with Singer's minimal spike hit theorem, and formulates Kameko's hit dimension conjecture and Sum's generic spike conjecture along with complete unconditional rank-`0` and rank-`1` dimension formulas.

**Main declarations**

- `AlgebraicTopology.spikeMonomial`, `AlgebraicTopology.IsSpikeMonomial`, `AlgebraicTopology.IsMinimalSpikeExponents`, `AlgebraicTopology.IsMinimalSpikeMonomial`: spikes and minimal spikes in `MvPolynomial (Fin k) (ZMod 2)`.
- `AlgebraicTopology.minimalSpike_length_eq_steenrodBeta`, `AlgebraicTopology.exists_unique_minimalSpikeMonomial`, `AlgebraicTopology.singer_minimal_spike_mem_mvHitSubmodule`: length identity `τ₀(z) = β(n)`, existence and uniqueness of minimal spikes, and Singer's minimal spike theorem.
- `AlgebraicTopology.KamekoHitDimensionConjecture`, `AlgebraicTopology.sumGenericSpikeDegree`, `AlgebraicTopology.SumGenericSpikeConjecture`, `AlgebraicTopology.finrank_mvHitIndecomposables_zero`, `AlgebraicTopology.finrank_mvHitIndecomposables_fin_one`, `AlgebraicTopology.kamekoHitDimensionConjecture_zero`, `AlgebraicTopology.kamekoHitDimensionConjecture_one`, `AlgebraicTopology.sumGenericSpikeConjecture_one`: cross-rank conjectures and rank-`0`/`1` solutions.

**Literature-linked results**

- *theorem, exact match* — Spike monomials and minimal spike exponents for the Peterson hit problem in k variables. (5 declarations; Singer 1991; Sum 2015)
- *theorem, exact match* — Kameko's conjecture bounding the dimension of the mod-2 polynomial cohit space (later disproved in general at k ≥ 5). (1 declaration; Walker & Wood 2017)
- *theorem, narrower than source* — Sum's generic-spike hit-dimension bound conjecture across ranks. (1 declaration; Sum 2015)
- *theorem, exact match* — Existence and uniqueness of minimal spikes, Singer's theorem on minimal spikes, and base-case verification of the Kameko and Sum conjectures. (6 declarations; Singer 1991; Walker & Wood 2017)

**Sources**: [Singer 1991](https://doi.org/10.1090/s0002-9939-1991-1045150-9), *On the Action of Steenrod Squares on Polynomial Algebras*; [Sum 2015](https://doi.org/10.1016/j.aim.2015.01.010), *On the Peterson hit problem*; [Walker & Wood 2017](https://doi.org/10.1017/9781108333368), *Polynomials and the mod 2 Steenrod Algebra*


### Multivariate Polynomial Steenrod Hit Submodules, Indecomposables, and Direct-Sum Splittings

`PaperLib.AlgebraicTopology.SteenrodAlgebra.PolynomialHit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/PolynomialHit.lean) · 44 public theorems · 25 definitions · 1,164 lines

For any variable indexing type `σ`, the polynomial algebra `MvPolynomial σ (ZMod 2)` carries the unstable mod-`2` Steenrod algebra action `AlgebraicTopology.mvSteenrodSq`. A polynomial is *hit* if it belongs to the `(ZMod 2)`-submodule `mvHitSubmodule σ` generated by all positive-degree Steenrod squares `mvSteenrodSq a P` (`a ≥ 1`).

**Main declarations**

- `AlgebraicTopology.mvLiftMonomial`, `AlgebraicTopology.mvLiftMonomial_monomial`: `(ZMod 2)`-linear extension from exponent tuples `σ →₀ ℕ` to `MvPolynomial σ (ZMod 2)`.
- `AlgebraicTopology.mvSteenrodSq_mem_homogeneousSubmodule`, `AlgebraicTopology.mvSteenrodSq_eq_zero_of_lt`, `AlgebraicTopology.mvSteenrodSq_self_eq_sq`, `AlgebraicTopology.mvSteenrodSq_sq`, `AlgebraicTopology.homogeneousComponent_mvSteenrodSq`: grading, instability, top-degree squaring, and homogeneous-component laws for `mvSteenrodSq`.
- `AlgebraicTopology.mvHitSubmodule`, `AlgebraicTopology.mvHitSubmodule_eq_span_word`, `AlgebraicTopology.mvHomogeneousHitSubmodule`, `AlgebraicTopology.MvFullHitIndecomposables`, `AlgebraicTopology.MvHitIndecomposables`, `AlgebraicTopology.mvHitIndecomposablesEmbed`, `AlgebraicTopology.mvHitIndecomposablesProj`: hit submodules and indecomposable quotients.
- `AlgebraicTopology.mvSteenrodSq_aeval_of_mem_homogeneous_one`, `AlgebraicTopology.mvHitLinearMap`, `AlgebraicTopology.mvHitIndecomposablesMap`: commutation of Steenrod squares with degree-`1` linear substitutions and induced maps on indecomposables.
- `AlgebraicTopology.mvZeroExpProj`, `AlgebraicTopology.mvPosExpProj`, `AlgebraicTopology.mvZeroExpSubmodule`, `AlgebraicTopology.mvPosExpSubmodule`, `AlgebraicTopology.MvZeroExpHitIndecomposables`, `AlgebraicTopology.MvPosExpHitIndecomposables`, `AlgebraicTopology.mvFullHitIndecomposablesSplitEquiv`, `AlgebraicTopology.mvHitIndecomposablesSplitEquiv`: Steenrod-equivariant `Q_σ ⊕ R_σ` splitting.

**Literature-linked results**

- *theorem, exact match* — Hit submodules, homogeneous cohit indecomposables, and direct-sum splitting into zero-exponent and positive-exponent components. (6 declarations; Walker & Wood 2017)
- *theorem, exact match* — Unstable squaring axiom on homogeneous polynomials and A-module commutation with zero/positive-exponent projections. (5 declarations; Walker & Wood 2017; Wood 1989)

**Sources**: [Wood 1989](https://doi.org/10.1017/s0305004100067797), *Steenrod squares of polynomials and the Peterson conjecture*; [Walker & Wood 2017](https://doi.org/10.1017/9781108333368), *Polynomials and the mod 2 Steenrod Algebra*


### Four-Fold Simplicial Chain Complex and Tensor Cone Homotopy over $\mathbb{Z}/2\mathbb{Z}$

`PaperLib.AlgebraicTopology.SteenrodAlgebra.QuadChains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/QuadChains.lean) · 88 public theorems · 32 definitions · 1,466 lines

This module constructs the $4$-fold simplicial chain complex `Chain₄ K` over `ZMod 2`, its coordinate permutation operators (`tau₁`, `tau₂`, `tau₂₃`, `alpha₄`, `beta₄`), bilinear tensor products `tensor₂₂` and `pairApply`, $4$-fold cochain evaluation `evalQuad`, and the contracting $4$-fold tensor cone homotopy `coneQuad` on standard simplices `Δ[n]`.

**Main definitions and results**

- `SimplexQuad`, `Chain₄`, `dQuad`, `dQuad_dQuad`: $4$-fold simplicial chain complex over `ZMod 2`.
- `SupportedInDeg`, `SupportedInDeg₂`: total-degree grading on pair and $4$-fold chains.
- `tau₁`, `tau₂`, `tau₂₃`, `alpha₄`, `beta₄` (with group-relation API `tau₁_tau₂`, `tau₂_tau₁`, `tau₁_alpha₄`, `tau₂_alpha₄`, `beta₄_tau₁`, `beta₄_tau₂`, `beta₄_alpha₄`, `tau₂₃_alpha₄`, `tau₂₃_beta₄`): coordinate permutations generating the $\Sigma_4$ action used in Cartan and Adem homotopies.
- `tensor₂₂`, `pairApply`, `evalQuad`: tensor product of pair chains, application of two `Chain₁ → Chain₂` operators to a pair chain, and $4$-fold cochain evaluation.
- `coneQuad`, `dQuad_coneQuad_add_coneQuad_dQuad`, `dQuad_coneQuad_of_cycle`: $4$-fold contracting cone homotopy on `Δ[n]`.

**Literature-linked results**

- *theorem, exact match* — Main proved theorems for the four-fold simplicial chain complex, coordinate permutations, bilinear tensor operations, four-fold cochain evaluation, and contracting tensor cone homotopy over ZMod 2 in PaperLib.AlgebraicTopology.SteenrodAlgebra.QuadChains, proved unconditionally under standard Lean axioms. (12 declarations; Steenrod & Epstein 1962; Adem 1952)

**Sources**: [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*


### Mod-$2$ Steenrod Squares on Simplicial Sets

`PaperLib.AlgebraicTopology.SteenrodAlgebra.SSetSteenrod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/SSetSteenrod.lean) · 34 public theorems · 11 definitions · 1,313 lines

This module constructs mod-$2$ Steenrod squares $\mathrm{Sq}^r_n$ on the mod-$2$ cohomology of any simplicial set `K : SSet.{0}` directly from Steenrod's higher diagonal `steenrodDiag`, proves their additivity, coboundary invariance, degree-$0$ normalization, unstability, naturality along arbitrary simplicial maps, the cochain-level Cartan formula (via `exists_cartan_homotopy`), and the graded mod-$2$ Adem relations (via `exists_adem_homotopy` and `satisfiesGradedAdem_of_ademSymmSum_symm`).

**Main definitions and results**

- `ssetModTwoCochainComplex`, `ssetModTwoCohomology`, `ssetModTwoCohomologyMap`: mod-$2$ cochain complex, cohomology, and contravariant pullback for any `K : SSet.{0}`.
- `cochainClass`: cohomology class of a mod-$2$ simplicial cocycle `u : K _⦋n⦌ → ZMod 2`.
- `sqCochain`, `sqSSet`: the cochain-level and cohomology-level mod-$2$ Steenrod squares.
- `sqSSet_zero`, `sqSSet_of_gt`, `sqSSet_naturality`: degree-$0$ normalization, unstability, and contravariant naturality for all morphisms `f : K ⟶ L` in `SSet.{0}`.
- `cochainClass_sqCochain_cupCochain`: cochain-level Cartan formula up to coboundary.
- `ssetGradedSqModule`, `ssetGradedSqModule_satisfiesGradedAdem`: graded mod-$2$ Adem relations on any simplicial set `K : SSet.{0}`.

**Literature-linked results**

- *theorem, exact match* — Main proved theorems for Simplicial Mod-$2$ Steenrod Squares, Cartan Formula, and Adem Relations in PaperLib.AlgebraicTopology.SteenrodAlgebra.SSetSteenrod, proved unconditionally under standard Lean axioms. (6 declarations; Steenrod 1947; Adem 1952; Serre 1953; Steenrod & Epstein 1962)

**Sources**: [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Serre 1953](https://doi.org/10.1007/bf02564562), *Cohomologie modulo 2 des complexes d’Eilenberg-MacLane*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Serre–Cartan Basis, Degree Grading, Sub-Hopf Algebras, and Excess Filtrations of $\mathcal{A}$

`PaperLib.AlgebraicTopology.SteenrodAlgebra.SerreCartanBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/SerreCartanBasis.lean) · 62 public theorems · 22 definitions · 1,240 lines

Constructs the Cartan–Serre admissible basis (`PaperLib.AlgebraicTopology.serreCartanBasis`) of the mod-$2$ Steenrod algebra `AlgebraicTopology.ModTwoSteenrodAlgebra` over $\mathbb{Z}/2\mathbb{Z}$, establishes its internal $\mathbb{N}$-grading by `PaperLib.AlgebraicTopology.steenrodDegSubmodule`, defines the finite sub-Hopf algebras $\mathcal{A}_n$ (`PaperLib.AlgebraicTopology.steenrodSubalgAn`), the exterior subalgebra $E_1 = \langle Q_0, Q_1 \rangle$ (`PaperLib.AlgebraicTopology.steenrodSubalgE1`), Hopf quotients $\mathcal{A}//B$ (`PaperLib.AlgebraicTopology.SteenrodHopfQuotient`), and the head-bounded and excess-bounded Cartan–Serre filtrations $T_b$ (`PaperLib.AlgebraicTopology.steenrodHeadLeSubmodule`) and $E_r$ (`PaperLib.AlgebraicTopology.steenrodExcessLeSubmodule`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.AdmissibleSqIndex`, `PaperLib.AlgebraicTopology.steenrodWord`: $2$-admissible multi-indices and iterated Steenrod words $\mathrm{Sq}^I$ in `ModTwoSteenrodAlgebra`.
- `PaperLib.AlgebraicTopology.mvSteenrodActionHom`: canonical $\mathbb{Z}/2\mathbb{Z}$-algebra representation of `ModTwoSteenrodAlgebra` on multivariate polynomials over $\mathbb{Z}/2\mathbb{Z}$.
- `PaperLib.AlgebraicTopology.steenrodDegSubmodule`, `PaperLib.AlgebraicTopology.serreCartanBasis`: homogeneous degree-$d$ submodules and the Cartan–Serre admissible basis of `ModTwoSteenrodAlgebra`.
- `PaperLib.AlgebraicTopology.steenrodSubalgAn`, `PaperLib.AlgebraicTopology.steenrodQ0`, `PaperLib.AlgebraicTopology.steenrodQ1`, `PaperLib.AlgebraicTopology.steenrodSubalgE1`: finite sub-Hopf algebras $\mathcal{A}_n$, Milnor primitives $Q_0, Q_1$, and the exterior subalgebra $E_1$.
- `PaperLib.AlgebraicTopology.steenrodLeftAugIdeal`, `PaperLib.AlgebraicTopology.SteenrodHopfQuotient`, `PaperLib.AlgebraicTopology.steenrodHopfQuotMap`, `PaperLib.AlgebraicTopology.steenrodHopfQuotAug`, `PaperLib.AlgebraicTopology.steenrodHopfQuotDescend`: left augmentation ideals $\mathcal{A} \cdot \overline{B}$, Hopf quotients $\mathcal{A}//B$, augmentation descent, and universal property.
- `PaperLib.AlgebraicTopology.steenrodHeadLeSubmodule`, `PaperLib.AlgebraicTopology.steenrodExcessLeSubmodule`, `PaperLib.AlgebraicTopology.sqWord`: head-bounded filtration $T_b$, excess-bounded filtration $E_r$, and iterated Steenrod word evaluation on graded Steenrod algebras.

**Main results**

- `PaperLib.AlgebraicTopology.satisfiesAdemRelations_mvSteenrodSq`: multivariate Steenrod squares satisfy the mod-$2$ Adem relations.
- `PaperLib.AlgebraicTopology.span_admissibleSqIndex_steenrodWord_eq_top`, `PaperLib.AlgebraicTopology.linearIndependent_steenrodWord_admissibleSqIndex`: spanning and linear independence of admissible Steenrod words in `ModTwoSteenrodAlgebra`.
- `PaperLib.AlgebraicTopology.isInternal_steenrodDegSubmodule`: internal direct-sum decomposition $\mathcal{A} = \bigoplus_{d \in \mathbb{N}} \mathcal{A}_d$.
- `PaperLib.AlgebraicTopology.steenrodQ0_mul_self`, `PaperLib.AlgebraicTopology.steenrodQ1_mul_self`, `PaperLib.AlgebraicTopology.steenrodQ0_mul_Q1`, `PaperLib.AlgebraicTopology.steenrodSubalgE1_le_an_one`: exterior algebra relations in $E_1$ and the inclusion $E_1 \le \mathcal{A}_1$.
- `PaperLib.AlgebraicTopology.steenrodLeftAugIdeal_adjoin_eq_span`, `PaperLib.AlgebraicTopology.ker_steenrodHopfQuotMap`: generator descriptions of $\mathcal{A}\cdot\overline{B}$ and kernel of the Hopf quotient projection.
- `PaperLib.AlgebraicTopology.mem_steenrodDegSubmodule_iff`, `PaperLib.AlgebraicTopology.mem_steenrodHeadLeSubmodule_iff`, `PaperLib.AlgebraicTopology.mem_steenrodExcessLeSubmodule_iff`, `PaperLib.AlgebraicTopology.sqWord_eq_zero_of_excess_gt`: Serre–Cartan coordinate characterizations of the degree, head, and excess filtrations and unstability vanishing above excess.

**Literature-linked results**

- *theorem, exact match* — Cartan-Serre admissible basis of ModTwoSteenrodAlgebra, sub-Hopf algebras A(n) and E_1, Hopf quotients, and excess filtrations. (7 declarations; Serre 1953; Margolis 1983)
- *theorem, exact match* — Spanning and linear independence of admissible Sq^I monomials, Hopf quotient kernel characterization, and excess vanishing on unstable modules. (7 declarations; Serre 1953; Steenrod & Epstein 1962)

**Sources**: [Serre 1953](https://doi.org/10.1007/bf02564562), *Cohomologie modulo 2 des complexes d’Eilenberg-MacLane*; [Margolis 1983](https://doi.org/10.1016/s0924-6509(08)x7026-6), *Spectra and the Steenrod Algebra: Modules over the Steenrod Algebra and the Stable Homotopy Category*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Natural Mod-$2$ Steenrod Operations on Singular Cohomology and Homology

`PaperLib.AlgebraicTopology.SteenrodAlgebra.SingularSteenrod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/SingularSteenrod.lean) · 5 public theorems · 10 definitions · 632 lines

This module specializes the simplicial mod-$2$ Steenrod squares of `PaperLib.AlgebraicTopology.SteenrodAlgebra.SSetSteenrod` along the singular simplicial set functor `TopCat.toSSet` to construct a complete, natural system of cohomological Steenrod squares and Kronecker-dual homological downward Steenrod operations on `TopCat.{0}` entirely under standard Lean axioms.

**Main Definitions and Results**

- `PaperLib.AlgebraicTopology.SteenrodAlgebra.singularSteenrodSquares`: the canonical `AlgebraicTopology.SteenrodSquares X.modTwoCohomology` structure on every `X : TopCat.{0}`.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.isSteenrodAlgebra_singularSteenrodSquares`: verification of all four Steenrod algebra axioms (`Sq^0 = id`, `Sq^p_p(x) = x ⌣ x`, unstability `Sq^i_p = 0` for `i > p`, and the Cartan formula for the Alexander–Whitney cup product).
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.satisfiesGradedAdem_singularSteenrodSquares`: all graded mod-$2$ Adem relations on `X.modTwoCohomology`.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.singularSteenrodSquares_naturality`: contravariant pullback naturality `f^*(Sq^r_n α) = Sq^r_n (f^* α)`.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.singularDualSteenrodOps`: Kronecker-dual downward Steenrod operations `P_r` on `X.ModTwoHomology`, constructed via finite-support simplicial subsets, finite-dimensional double-dual reflexivity over `ZMod 2`, and universal-coefficient Kronecker duality.
- `PaperLib.AlgebraicTopology.SteenrodAlgebra.isKroneckerDualSteenrod_singular` and `PaperLib.AlgebraicTopology.SteenrodAlgebra.singularDualSteenrodOps_naturality`: Kronecker adjointness and covariant pushforward naturality `f_*(P_r z) = P_r (f_* z)`.

**Literature-linked results**

- *theorem, exact match* — Main proved theorems for Natural Mod-$2$ Steenrod Operations on Singular Cohomology and Homology in PaperLib.AlgebraicTopology.SteenrodAlgebra.SingularSteenrod, proved unconditionally under standard Lean axioms. (5 declarations; Steenrod 1947; Adem 1952; Serre 1953; Steenrod & Epstein 1962)

**Sources**: [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*; [Adem 1952](https://doi.org/10.1073/pnas.38.8.720), *The Iteration of the Steenrod Squares in Algebraic Topology*; [Serre 1953](https://doi.org/10.1007/bf02564562), *Cohomologie modulo 2 des complexes d’Eilenberg-MacLane*; [Steenrod & Epstein 1962](https://doi.org/10.1515/9781400881673), *Cohomology Operations*


### Strictly Inadmissible Binary Matrices and Kameko's Block Inadmissibility Theorem

`PaperLib.AlgebraicTopology.SteenrodAlgebra.StrictlyInadmissible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/StrictlyInadmissible.lean) · 10 public theorems · 5 definitions · 931 lines

This module develops binary `s × k` dyadic matrices and their associated monomials, strictly inadmissible matrices and the block submatrix relation `Δ ▷ x`, Kameko's block inadmissibility theorem (`Δ ▷ x` implies `x` inadmissible), and the two-row strict inadmissibility criteria and `τ`-sequence persistence laws for admissible monomials. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AlgebraicTopology.IsBinaryMatrix`, `AlgebraicTopology.monomialOfMatrix`: binary `s × k` dyadic matrices and their associated exponent vectors `x(M)`.
- `AlgebraicTopology.IsStrictlyInadmissibleMatrix`, `AlgebraicTopology.IsBlockSubmatrix`: strictly inadmissible binary matrices and the block submatrix relation `Δ ▷ x`.

**Main results**

- `AlgebraicTopology.monomialOfMatrix_apply`, `AlgebraicTopology.monomialBit_monomialOfMatrix`, `AlgebraicTopology.monomialTau_monomialOfMatrix`: entry, dyadic-bit, and row-weight formulas for `monomialOfMatrix`.
- `AlgebraicTopology.isStrictlyInadmissibleMatrix_of_mod_tauLt`: modulo-`ℒ_k` criterion for strict inadmissibility.
- `AlgebraicTopology.isInadmissibleMonomial_mul_sq`, `AlgebraicTopology.kameko_block_inadmissible`: upward dyadic shift and Kameko's block inadmissibility theorem (`Δ ▷ x` implies `x` inadmissible).
- `AlgebraicTopology.strictlyInadmissible_two_rows_zero_pos`, `AlgebraicTopology.strictlyInadmissible_two_rows_lt_full`: two-row strict inadmissibility criteria.
- `AlgebraicTopology.admissible_monomialTau_eq_zero_of_lt`, `AlgebraicTopology.admissible_monomialTau_lt_card_of_lt`: row-weight persistence bounds for admissible monomials.

**Literature-linked results**

- *theorem, exact match* — Dyadic binary matrices, strictly inadmissible matrices, and block submatrix dominance relation. (4 declarations; Walker & Wood 2017)
- *theorem, exact match* — Kameko's block inadmissibility theorem and row-weight tau bounds for admissible monomials. (4 declarations; Walker & Wood 2017)

**Sources**: [Walker & Wood 2017](https://doi.org/10.1017/9781108333368), *Polynomials and the mod 2 Steenrod Algebra*


### Thom's Antipode Recursion, Graded Dual Steenrod Modules, and Opposite Adem Relations

`PaperLib.AlgebraicTopology.SteenrodAlgebra.ThomAntipode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/ThomAntipode.lean) · 69 public theorems · 17 definitions · 862 lines

This module develops Thom's recursive antipode formula $\chi(\mathrm{Sq}^a)$, graded Steenrod square modules (`AlgebraicTopology.GradedSqModule`) and their graded Adem and opposite-Adem predicates, conjugate Steenrod operations and truncation-free suspended dual Steenrod modules, the exterior model $E(\tau_0)$, word reversal under linear duality, opposite mod-$2$ Adem relations under additive anti-homomorphisms, non-commutativity of $\mathcal{A}(2)$ witnessed on $\widetilde{H}^*(\mathbb{RP}^4; \mathbb{F}_2)$, and double-duality involutivity of the normalized antipode sequence.

**Main declarations**

- `AlgebraicTopology.thomChi`, `AlgebraicTopology.sum_mul_thomChi_eq_zero`: Thom's recursive antipode sequence $\chi_s : \mathbb{N} \to A$ and its defining characteristic-$2$ identity $\sum_{i=0}^{a+1} s_{a+1-i}\,\chi_s(i) = 0$.
- `AlgebraicTopology.GradedSqModule`, `AlgebraicTopology.GradedSqModule.SatisfiesGradedAdem`, `AlgebraicTopology.GradedSqModule.SatisfiesOppositeGradedAdem`, `AlgebraicTopology.GradedSqModule.chiSq`, `AlgebraicTopology.GradedSqModule.untwistedDualModule`, `AlgebraicTopology.GradedSqModule.suspendedDualModule`, `AlgebraicTopology.GradedSqModule.exteriorSq1Module`: graded Steenrod modules over $\mathbb{F}_2$, graded Adem reversal under untwisted suspended duality, Thom-twisted suspended dual modules, and the exterior model $E(\tau_0)$.
- `AlgebraicTopology.SteenrodWord.evalWord`, `AlgebraicTopology.SatisfiesAdemRelations`, `AlgebraicTopology.SatisfiesOppositeAdemRelations`, `AlgebraicTopology.satisfiesOppositeAdemRelations_of_antiHom`, `AlgebraicTopology.rp4SqEnd`, `AlgebraicTopology.rp4SqEnd_one_mul_two_ne_two_mul_one`: word evaluation and reversal under `LinearMap.dualMap`, transfer of Adem relations to opposite Adem relations along additive anti-homomorphisms, low-degree Adem identities, and the $\widetilde{H}^*(\mathbb{RP}^4; \mathbb{F}_2)$ non-commutativity witness.
- `AlgebraicTopology.antipodeSq`, `AlgebraicTopology.thomChi_transportDualOp_antipodeSq`, `AlgebraicTopology.transportDualOp_antipodeSq_involutive`: normalized antipode sequence on $\mathrm{End}_R(M)$ and double-duality involutivity across symmetric $\theta : M \simeq_R M^*$.

**Literature-linked results**

- *theorem, exact match* — Thom's recursive antipode formula chi(Sq^a), graded Adem / opposite-Adem predicates, and dualized Steenrod actions. (7 declarations; Thom 1952; Milnor 1958)
- *theorem, exact match* — Hopf antipode identity sum Sq^i chi(Sq^{n-i}) = 0, involutivity of chi, opposite Adem relations on linear duals, and H*(RP^4) separation. (6 declarations; Thom 1952; Milnor 1958; Margolis 1983)

**Sources**: [Thom 1952](https://doi.org/10.24033/asens.998), *Espaces fibrés en sphères et carrés de Steenrod*; [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*; [Margolis 1983](https://doi.org/10.1016/s0924-6509(08)x7026-6), *Spectra and the Steenrod Algebra: Modules over the Steenrod Algebra and the Stable Homotopy Category*


### Truncated Milnor Polynomial Hopf Duals, Frobenius Nilpotence, and Non-Cocommutativity

`PaperLib.AlgebraicTopology.SteenrodAlgebra.TruncatedMilnor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/TruncatedMilnor.lean) · 84 public theorems · 26 definitions · 1,113 lines

This module formalizes the three-variable polynomial and six-variable tensor-square coefficient models for the truncated Milnor polynomial Hopf algebra quotients $P(3, 2, 1) = \mathbb{F}_2[\xi_1, \xi_2, \xi_3]/(\xi_1^8, \xi_2^4, \xi_3^2)$ and $P(3, 2) = \mathbb{F}_2[\xi_1, \xi_2]/(\xi_1^8, \xi_2^4)$ alongside the non-Hopf quotient $\mathbb{F}_2[\xi_1, \xi_3]/(\xi_1^8, \xi_3^2)$, proving the algebraic Frobenius power formulas $(\psi(\xi_i))^{2^k} = \psi(\xi_i^{2^k})$ for iterated multiplication on the tensor square, nilpotence $\psi(\xi_1)^8 = 0$, $\psi(\xi_2)^4 = 0$, $\psi(\xi_3)^2 = 0$ modulo $(\xi_1^8, \xi_2^4, \xi_3^2)$, cocommutativity of $\psi(\xi_1)$ and non-cocommutativity of $\psi(\xi_2)$ and $\psi(\xi_3)$, and the top-class coproduct identities and counterexamples over both `Bool` and $\mathbb{Z}/2\mathbb{Z}$.

**Main declarations**

- `AlgebraicTopology.boolToZMod2`, `AlgebraicTopology.shiftPB`, `AlgebraicTopology.onePB`, `AlgebraicTopology.mulChi1B`, `AlgebraicTopology.mulChi2B`, `AlgebraicTopology.mulChi3B`, `AlgebraicTopology.chiMonB`, `AlgebraicTopology.chiMonZMod`, `AlgebraicTopology.TensorB`, `AlgebraicTopology.addTB`, `AlgebraicTopology.shiftTB`, `AlgebraicTopology.oneTB`, `AlgebraicTopology.mulPsi1Pow2B`, `AlgebraicTopology.mulPsi2Pow2B`, `AlgebraicTopology.mulPsi3Pow2B`, `AlgebraicTopology.mulPsi1B`, `AlgebraicTopology.mulPsi2B`, `AlgebraicTopology.mulPsi3B`, `AlgebraicTopology.psiMonB`, `AlgebraicTopology.psiMonZMod`, `AlgebraicTopology.VanishesOn321`, `AlgebraicTopology.psi1TopB`, `AlgebraicTopology.rhsLeftB`, `AlgebraicTopology.rhsRightB`, `AlgebraicTopology.rhsLeftZMod`, `AlgebraicTopology.rhsRightZMod`: polynomial and tensor-square coefficient models over `Bool` and `ZMod 2`, conjugate monomial operators, truncation predicate, and iterated Milnor coproduct evaluation on $\xi_1^{r_1} \xi_2^{r_2} \xi_3^{r_3}$.
- `AlgebraicTopology.mulPsi1B_iterate_two_pow`, `AlgebraicTopology.mulPsi2B_iterate_two_pow`, `AlgebraicTopology.mulPsi3B_iterate_two_pow`, `AlgebraicTopology.mulPsi1B_pow_eight`, `AlgebraicTopology.mulPsi2B_pow_four`, `AlgebraicTopology.mulPsi3B_pow_two`, `AlgebraicTopology.psiMonB_eq_false_of_ge`, `AlgebraicTopology.psiMonZMod_eq_zero_of_ge`, `AlgebraicTopology.psiMonB_100_eq_swap`, `AlgebraicTopology.psiMonB_010_ne_swap`, `AlgebraicTopology.psiMonB_001_ne_swap`, `AlgebraicTopology.psiMonZMod_010_ne_swap`, `AlgebraicTopology.psiMonZMod_001_ne_swap`: Frobenius power identities for iterated multiplication, nilpotence modulo $(\xi_1^8, \xi_2^4, \xi_3^2)$, cocommutativity of $\psi(\xi_1)$, and non-cocommutativity of $\psi(\xi_2)$ and $\psi(\xi_3)$.
- `AlgebraicTopology.top_coproduct_left_321`, `AlgebraicTopology.top_coproduct_right_321`, `AlgebraicTopology.top_coproduct_left_320`, `AlgebraicTopology.top_coproduct_right_320`, `AlgebraicTopology.not_top_coproduct_left_301`, `AlgebraicTopology.not_top_coproduct_right_301`, `AlgebraicTopology.top_coproduct_left_zmod_321`, `AlgebraicTopology.top_coproduct_right_zmod_321`, `AlgebraicTopology.top_coproduct_left_zmod_320`, `AlgebraicTopology.top_coproduct_right_zmod_320`, `AlgebraicTopology.not_top_coproduct_left_zmod_301`, `AlgebraicTopology.not_top_coproduct_right_zmod_301`: top-class coproduct formulas for $(3, 2, 1)$ and $(3, 2)$ and their failure for $(3, 0, 1)$.

**Literature-linked results**

- *theorem, narrower than source* — Explicit polynomial and tensor-square models for the truncated Milnor dual A(2)_*. (6 declarations; Milnor 1958; Margolis 1983)
- *theorem, narrower than source* — Frobenius nilpotence and explicit Milnor coproduct identity in top degree of A(2)_*. (6 declarations; Milnor 1958; Margolis 1983)

**Sources**: [Milnor 1958](https://doi.org/10.2307/1969932), *The Steenrod Algebra and Its Dual*; [Margolis 1983](https://doi.org/10.1016/s0924-6509(08)x7026-6), *Spectra and the Steenrod Algebra: Modules over the Steenrod Algebra and the Stable Homotopy Category*


### Conjugate Steenrod Squares, the Dyadic `β`-Invariant, and Wood's Hit Theorem

`PaperLib.AlgebraicTopology.SteenrodAlgebra.WoodHitTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SteenrodAlgebra/WoodHitTheorem.lean) · 29 public theorems · 3 definitions · 705 lines

This module develops Thom's conjugate Steenrod squares `mvChiSteenrodSq` on multivariate polynomial algebras `MvPolynomial σ (ZMod 2)`, proves their right convolution-inverse law, Cartan product formula, Wood's chi-reciprocity congruence `U * V ^ 2 ≡ χ(Sq^e)(U) * V (mod 𝒜⁺ · P)`, and dyadic vanishing `χ(Sq^e)(U) = 0` when `deg(U) < (deg(U) + e).popcount`, introduces the Kameko--Wood dyadic invariant `steenrodBeta`, and proves Wood's monomial hit theorem together with Peterson's conjecture in arbitrary finite rank.

**Main declarations**

- `AlgebraicTopology.mvChiSteenrodSq`, `AlgebraicTopology.mvChiSteenrodSq_mul`, `AlgebraicTopology.sum_mvChiSteenrodSq_comp_mvSteenrodSq`: conjugate Steenrod squares on `MvPolynomial σ (ZMod 2)`, Cartan formula, and right convolution identity.
- `AlgebraicTopology.mul_sq_sub_mvChiSteenrodSq_mem_mvHitSubmodule`, `AlgebraicTopology.mvChiSteenrodSq_X`, `AlgebraicTopology.mvChiSteenrodSq_eq_zero_of_lt_popcount`, `AlgebraicTopology.wood_mul_sq_mem_mvHitSubmodule`: Wood's chi-reciprocity identity and dyadic vanishing theorem.
- `AlgebraicTopology.steenrodBeta`, `AlgebraicTopology.steenrodBeta_le_iff`, `AlgebraicTopology.lt_steenrodBeta_iff`, `AlgebraicTopology.steenrodBeta_le_self`, `AlgebraicTopology.even_add_steenrodBeta`: the dyadic `β`-invariant and its upward-closure and parity properties.
- `AlgebraicTopology.monomialOddWeight`, `AlgebraicTopology.wood_monomial_mem_mvHitSubmodule`, `AlgebraicTopology.peterson_homogeneous_le_mvHitSubmodule`, `AlgebraicTopology.finrank_mvHitIndecomposables_eq_zero_of_lt_popcount`: Wood's monomial hit theorem and Peterson's conjecture.

**Literature-linked results**

- *theorem, exact match* — Conjugate Steenrod squares chi(Sq^t) on F_2-polynomials and the dyadic beta-function. (3 declarations; Wood 1989; Walker & Wood 2017)
- *theorem, exact match* — Wood's chi-reciprocity hit theorem and Peterson's hit theorem showing every polynomial of degree d with beta(d) > k is hit. (5 declarations; Wood 1989; Walker & Wood 2017)

**Sources**: [Wood 1989](https://doi.org/10.1017/s0305004100067797), *Steenrod squares of polynomials and the Peterson conjecture*; [Walker & Wood 2017](https://doi.org/10.1017/9781108333368), *Polynomials and the mod 2 Steenrod Algebra*


