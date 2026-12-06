# Difference Basis

Area `PaperLib.GroupTheory.DifferenceBasis` of DeepMind's PaperLib: 2 modules, 124 public theorems, 7 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 105 | Product Bases, Difference Bases, and Subset Decomposition Numbers of Groups |
| `KozmaLev` | 19 | Subquadratic Minimal Index of Nonabelian Simple Groups and the General Kozma–Lev Theorem |

### Product Bases, Difference Bases, and Subset Decomposition Numbers of Groups

`PaperLib.GroupTheory.DifferenceBasis.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/DifferenceBasis/Basic.lean) · 105 public theorems · 7 definitions · 1,307 lines

Flags: 3 formalization caveats

This module develops the theory of product bases ($S \cdot S = G$), difference bases ($T \cdot T^{-1} = G$), subset factorizations ($A \cdot B = G$), extremal basis and decomposition sizes, and Kozma–Lev's asymmetric decomposition induction under standard Lean axioms.

**Main declarations**

- `Group.IsProductBasis`, `Group.IsDifferenceBasis`, `Group.IsSubsetFactorization`: pointwise-product characterizations of product bases, difference bases, and two-subset factorizations of a group $G$, together with isomorphism transport, cardinality lower bounds, and translation normalization (`1 ∈ A'`, `1 ∈ B'`).
- `Group.productBasisSize`, `Group.differenceBasisSize`, `Group.decompositionNumber`: guarded `sInf` extremal size invariants in `ℕ`, attainment on finite groups, exact values on subsingleton and infinite groups, AM–GM lower bound $2\sqrt{|G|} \le d(G)$, and basis bounds $b_{\mathrm{prod}}(G) + 1 \le d(G)$ and $b_{\mathrm{diff}}(G) + 1 \le d(G)$.
- `Group.SatisfiesAsymmetricDecomposition`: Kozma–Lev's asymmetric decomposition property at constant $c \in \mathbb{R}$, specialization at $x = \sqrt{|G|}$, right-transversal subgroup lifting, inversion duality, subquadratic-index reduction, and normal-subgroup / quotient-group extension.
- `Group.exists_nat_pos_mul_ge_and_bound`, `Group.satisfiesAsymmetricDecomposition_of_isCyclic`, `Group.satisfiesAsymmetricDecomposition_of_forall_isNonabelianSimple`, `Group.satisfiesAsymmetricDecomposition_of_isSolvable`: convex rational envelope optimization, cyclic and unconditional solvable Kozma–Lev theorems at $c = 4 / \sqrt{3}$, and universe-monomorphic conditional induction from subquadratic minimal proper indices of nonabelian simple groups.
- `Group.decompositionNumber_multiplicative_zmod_three`, `Group.satisfiesAsymmetricDecomposition_alternatingGroup_fin_five`: exact sharpness $d(\mathbb{Z}/3\mathbb{Z}) = 4 = (4/\sqrt{3})\sqrt{3}$ and verification on $A_5$ under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Elementary √|G| lower bounds, Kozma–Lev's asymmetric decomposition induction across normal subgroups and quotients, and the unconditional 4/√3 · √|G| bound for all finite solvable groups (sharp at C₃). (13 declarations; Kozma & Lev 1992)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Kozma & Lev 1992](https://doi.org/10.1007/bf01190111), *Bases and decomposition numbers of finite groups*; [Haselgrove & Leech 1957](https://doi.org/10.1112/jlms/s1-32.2.228), *Note on Restricted Difference Bases*


### Subquadratic Minimal Index of Nonabelian Simple Groups and the General Kozma–Lev Theorem

`PaperLib.GroupTheory.DifferenceBasis.KozmaLev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/DifferenceBasis/KozmaLev.lean) · 19 public theorems · 0 definitions · 414 lines

Flags: **1 megatheorem** (stated, not proved) · 12 results depend on megatheorems

This module states the canonical Classification-dependent group-theoretic pillar that every finite nonabelian simple group $G$ satisfies $q(G)^2 < |G|$ (`Group.satisfiesSubquadraticMinimalIndex_of_isNonabelianSimple`), combines it with the inductive machinery of `PaperLib.GroupTheory.DifferenceBasis.Basic` to deduce Theorems 1 and 2 of Kozma and Lev (1992) for arbitrary finite groups (`@[megatheorem_corollary]`), and proves unconditional alternating-group base cases and hypothesis-sharpness counterexamples under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `satisfiesSubquadraticMinimalIndex_of_isNonabelianSimple` — Subquadratic Minimal Proper Index Theorem for Finite Nonabelian Simple Groups [Kleidman & Liebeck 1990; Cooperstein 1978; Guterman 1972; Kozma & Lev 1992]

**Main declarations**

- **Base-case and sharpness theorems (under standard Lean axioms)**:
- `Group.exists_proper_subgroup_card_gt_sqrt_alternatingGroup`, `Group.satisfiesSubquadraticMinimalIndex_finPi_alternatingGroup`: for every $n \ge 5$, $A_n$ possesses a proper subgroup of cardinality strictly exceeding $\sqrt{|A_n|}$, and direct powers `Fin m → alternatingGroup (Fin n)` ($m \ge 1$) satisfy `Group.SatisfiesSubquadraticMinimalIndex` when $m = 1$.
- `Group.isSimpleGroup_and_card_proper_subgroup_lt_sqrt_multiplicative_zmod`, `Group.minimalProperIndex_sq_eq_card_multiplicative_zmod_sq`, `Group.not_forall_decompositionNumber_le_of_lt_four_div_sqrt_three`, `Group.sqrt_natCard_le_natCard_of_isProductBasis`, `Group.sqrt_natCard_le_natCard_of_isDifferenceBasis`: sharpness of noncommutativity (`Multiplicative (ZMod p)` has no proper subgroup of order $\ge \sqrt{p}$), sharpness of simplicity (`Multiplicative (ZMod (p ^ 2))` has $q(G)^2 = |G|$), sharpness of the constant $4 / \sqrt{3}$ in Kozma–Lev's decomposition bound, and lower-bound sharpness $\sqrt{|G|} \le |T|$ for arbitrary product and difference bases.
- **Canonical CFSG pillar megatheorem**:
- `Group.satisfiesSubquadraticMinimalIndex_of_isNonabelianSimple`: every finite nonabelian simple group $G$ satisfies $q(G)^2 < |G|$ (Guterman 1972; Patton 1972; Kleidman–Liebeck 1990, Theorem 5.2.2; Kozma–Lev 1992, Lemma 4).
- **Kozma–Lev corollaries (`@[megatheorem_corollary]`)**:
- `Group.minimalProperIndex_sq_lt_natCard_of_isNonabelianSimple`, `Group.exists_lt_top_sqrt_natCard_lt_card_of_isNonabelianSimple`: explicit minimal-index and large proper subgroup consequences on finite nonabelian simple groups.
- `Group.satisfiesAsymmetricDecomposition_four_div_sqrt_three`, `Group.decompositionNumber_le_four_div_sqrt_three_mul_sqrt_natCard`: asymmetric decomposition at $4 / \sqrt{3}$ and $d(G) \le (4 / \sqrt{3}) \sqrt{|G|}$ for every finite group $G$ (Kozma–Lev 1992, Theorem 2).
- `Group.productBasisSize_lt_four_div_sqrt_three_mul_sqrt_natCard`, `Group.productBasisSize_le_four_div_sqrt_three_mul_sqrt_natCard`, `Group.differenceBasisSize_lt_four_div_sqrt_three_mul_sqrt_natCard`, `Group.differenceBasisSize_le_four_div_sqrt_three_mul_sqrt_natCard`, `Group.exists_finset_isProductBasis_card_le`, `Group.exists_isProductBasis_natCard_le`, `Group.exists_finset_isDifferenceBasis_card_le`, `Group.exists_isDifferenceBasis_natCard_le`: product and difference bases of cardinality $\le (4 / \sqrt{3}) \sqrt{|G|}$ for every finite group $G$ (Kozma–Lev 1992, Theorem 1).

**Literature-linked results**

- *theorem, exact match* — Axiomatized PaperLib megatheorem (not proved from standard Lean axioms): every finite nonabelian simple group G satisfies q(G)² &lt; |G|, where q(G) is the minimal index of a proper subgroup (CFSG + Kleidman–Liebeck Thm. 5.2.2 / Kozma–Lev 1992 Lemma 4). (1 declaration; Kleidman & Liebeck 1990; Cooperstein 1978; Guterman 1972; Kozma & Lev 1992)
- *theorem, exact match* — Theorems 1 and 2 of Kozma–Lev (1992) (proved relative to the axiomatized megatheorem): every finite group G satisfies d(G) ≤ (4/√3)√|G|, b_prod(G) &lt; (4/√3)√|G|, and b_diff(G) &lt; (4/√3)√|G|, plus sharpness at C₃ and unconditional alternating-group cases. (11 declarations; Kozma & Lev 1992)

**Sources**: [Kleidman & Liebeck 1990](https://doi.org/10.1017/cbo9780511629235), *The Subgroup Structure of the Finite Classical Groups*; [Gorenstein, Lyons & Solomon 1994](https://doi.org/10.1090/surv/040.1), *The Classification of the Finite Simple Groups*; [Wilson, Conway & Norton 1985](https://openalex.org/W12766527), *ATLAS of Finite Groups*; Gorenstein 2007, *Finite Groups*; [Cooperstein 1978](https://doi.org/10.1007/bf02761072), *Minimal degree for a permutation representation of a classical group*; [Guterman 1972](https://doi.org/10.1016/0021-8693(72)90080-4), *A characterization of the groups F4(2n)*; [Kozma & Lev 1992](https://doi.org/10.1007/bf01190111), *Bases and decomposition numbers of finite groups*; [Liebeck, Praeger & Saxl 1987](https://doi.org/10.1016/0021-8693(87)90223-7), *A classification of the maximal subgroups of the finite alternating and symmetric groups*


