# Nichols Algebra

Area `PaperLib.RepresentationTheory.NicholsAlgebra` of DeepMind's PaperLib: 17 modules, 399 public theorems, 249 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArithmeticRootSystem` | 41 | Arithmetic Root Systems and Quasi-Affine Generalized Dynkin Diagrams |
| `ChainExtensions` | 23 | Extended Simple Chains, Connectedness, and Contiguous Sub-Diagram Reductions |
| `ClassicalChambers` | 20 | Classical Bicharacter Lattices and Type $A$ Simple-Chain Arithmeticity |
| `ClassicalForkChambers` | 3 | Classical Type $C$ / $C(m)$ and Type $D$ / $D(k, l)$ Chambers |
| `ClassicalSubdiagrams` | 6 | Classical Generalized Dynkin Diagrams and Induced Sub-Diagrams of Heckenberger's Table C |
| `FiniteChamberArithmetic` | 18 | Finite-Chamber Arithmetic Root Systems |
| `GeneralizedDynkinDiagram` | 79 | Generalized Dynkin Diagrams, Extended Multiplicative Orders, and Simple Chains |
| `HeckenbergerClassification` | 101 | Heckenberger's Classification of Arithmetic Generalized Dynkin Diagrams |
| `PBWBasis` | 10 | Kharchenko–Heckenberger PBW Bases of Diagonal Nichols Algebras |
| `RankThreeChambers` | 15 | Rank-Three Table 2 Finite-Chamber Arithmeticity |
| `RankThreeGluing` | 40 | Rank-Three Quasi-Affine Generalized Dynkin Diagrams and Unconditional Root Orbits |
| `RankTwoChambers` | 16 | Rank-Two Table 1 Finite-Chamber Arithmeticity |
| `RankTwoClassification` | 2 | Heckenberger's Rank-2 Classification of Arithmetic Generalized Dynkin Diagrams |
| `RankTwoClosure` | 6 | Heckenberger's Rank-2 Table 1 Predicate, Arithmeticity, and Reflection Closure |
| `RankTwoSL2` | 2 | Rank-2 `SL(2, ℤ)` Cyclic Contraction and Local Chamber Bounds |
| `SimpleChainOrder` | 13 | Cyclotomic Extended Multiplicative Orders and Rank-Two Simple Chains |
| `TypeBChambers` | 4 | Classical Type $B$ / $B(k, l)$ and Cyclotomic $R_3$ Arithmetic Diagrams |

### Arithmetic Root Systems and Quasi-Affine Generalized Dynkin Diagrams

`PaperLib.RepresentationTheory.NicholsAlgebra.ArithmeticRootSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/ArithmeticRootSystem.lean) · 41 public theorems · 8 definitions · 843 lines

For a diagonal braiding matrix `q : Matrix I I Kˣ` over a field `K`, iterated Lusztig–Heckenberger reflections `NicholsAlgebra.reflMatrixWord q w` generate the Weyl-groupoid chambers of `q`, and pulling back simple roots along chamber words produces the set of real roots `NicholsAlgebra.weylRealRoots q` in `I →₀ ℤ`. Following Heckenberger (*Adv. Math.* 220, 2009), `q` has an *arithmetic root system* (`NicholsAlgebra.IsArithmeticBraiding q`) when every chamber is row-admissible with non-unit-1 diagonal entries and `weylRealRoots q` is finite.

**Main declarations**

- `NicholsAlgebra.weylRealRoots`, `NicholsAlgebra.IsArithmeticBraiding`, `NicholsAlgebra.IsTwistEquiv.isArithmeticBraiding_iff`, `NicholsAlgebra.IsArithmeticBraiding.reflMatrixWord`, `NicholsAlgebra.IsArithmeticBraiding.submatrix`, `NicholsAlgebra.isArithmeticBraiding_of_finite_nicholsAlgebra`
- `NicholsAlgebra.GeneralizedDynkinDiagram.IsArithmetic`, `NicholsAlgebra.GeneralizedDynkinDiagram.Iso.isArithmetic_iff`, `NicholsAlgebra.GeneralizedDynkinDiagram.IsArithmetic.induce`, `NicholsAlgebra.GeneralizedDynkinDiagram.IsArithmetic.omitVertex`, `NicholsAlgebra.GeneralizedDynkinDiagram.isArithmetic_fin1_iff`, `NicholsAlgebra.GeneralizedDynkinDiagram.drinfeldJimboA2GDD`, `NicholsAlgebra.GeneralizedDynkinDiagram.isArithmetic_drinfeldJimboA2GDD`
- `NicholsAlgebra.GeneralizedDynkinDiagram.IsQuasiAffine`, `NicholsAlgebra.GeneralizedDynkinDiagram.Iso.isQuasiAffine_iff`, `NicholsAlgebra.GeneralizedDynkinDiagram.isQuasiAffine_fin_succ_iff`, `NicholsAlgebra.GeneralizedDynkinDiagram.IsQuasiAffine.vertexLabel_ne_one`, `NicholsAlgebra.GeneralizedDynkinDiagram.IsQuasiAffine.isArithmetic_induce_of_not_surjective`, `NicholsAlgebra.GeneralizedDynkinDiagram.isQuasiAffine_fin2_iff`

**Literature-linked results**

- *theorem, exact match* — Twist invariance of reflected matrices and real roots, arithmeticity of finite-dimensional diagonal Nichols algebras, reflection closure, submatrix restriction, and finite multiplicative order of reflected diagonal entries. (8 declarations; Heckenberger 2005)
- *theorem, exact match* — Induced sub-diagram and isomorphism invariance of arithmetic and quasi-affine generalized Dynkin diagrams, rank-1 criterion, and arithmeticity of Drinfeld-Jimbo A_2. (7 declarations; Heckenberger 2008)

**Sources**: [Heckenberger & Schneider 2020](https://doi.org/10.1090/surv/247), *Hopf Algebras and Root Systems*; [Heckenberger 2005](https://doi.org/10.1007/s00222-005-0474-8), *The Weyl groupoid of a Nichols algebra of diagonal type*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Extended Simple Chains, Connectedness, and Contiguous Sub-Diagram Reductions

`PaperLib.RepresentationTheory.NicholsAlgebra.ChainExtensions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/ChainExtensions.lean) · 23 public theorems · 1 definitions · 1,275 lines

Develops the edge-labelling, connectedness, and contiguous interval sub-diagram structure for Heckenberger's simple chains `simpleChainGDD`, right-attached chains `chainAttachRight`, and fork-attached chains `chainAttachFork`, and proves that every generalized Dynkin diagram in Classical Types 1–7 (`IsClassicalType1To7`) embeds as a connected induced sub-diagram into Rows 1–10 of Heckenberger's Table C (`IsHeckenbergerClassical`).

**Main declarations**

- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.chainAttachRight_edgeLabel_def`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.chainAttachRight_edgeLabel_of_not_adj`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.chainAttachFork_edgeLabel_def`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.chainAttachFork_edgeLabel_lt`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.chainAttachFork_edgeLabel_attach_first`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.chainAttachFork_edgeLabel_attach_second`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.chainAttachFork_edgeLabel_leaves`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.chainAttachFork_edgeLabel_eq_one_of_lt_stem`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.simpleChainGDD_neg_one_vertexLabel`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.simpleChainGDD_neg_one_eq_empty`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isConnected_simpleChainGDD`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isConnected_chainAttachRight`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isConnected_chainAttachFork`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.IsClassicalType1To7.isConnected`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.subDiagramEmb`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.IsClassicalType1To7.isHeckenbergerClassical`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.exists_orderEmb_induce_iso`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.not_isConnected_induce_of_cut`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isClassicalType7_induce_simpleChainGDD`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.chainAttachRight_induce_dichotomy`

**Literature-linked results**

- *theorem, close match* — Connectedness of simple chains and right/fork-attached chains, inclusion of Classical Types 1-7 into Heckenberger Table C, isomorphism closure, and contiguous sub-diagram dichotomy. (8 declarations; Heckenberger 2008)

**Sources**: [Heckenberger & Schneider 2020](https://doi.org/10.1090/surv/247), *Hopf Algebras and Root Systems*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Classical Bicharacter Lattices and Type $A$ Simple-Chain Arithmeticity

`PaperLib.RepresentationTheory.NicholsAlgebra.ClassicalChambers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/ClassicalChambers.lean) · 20 public theorems · 10 definitions · 846 lines

This module develops a bicharacter-lattice arithmeticity criterion for generalized Dynkin diagrams of diagonal type and applies it to prove unconditional arithmeticity (`NicholsAlgebra.GeneralizedDynkinDiagram.IsArithmetic`) under standard Lean axioms for all Heckenberger simple chains `simpleChainGDD m q S` (`q ≠ 1`, Type $A_m$ / $A(k, l)$ in Heckenberger's Table C, *Adv. Math.* **220**, 2009):

1. **Bicharacter-lattice arithmeticity criterion**: a multiplicative bicharacter `χ : L × L → Kˣ` on an additive abelian group `L` turns any `ℤ`-linearly independent tuple `B₀ : I → L` lying in a reflection-closed family of admissible tuples inside a finite ambient set `Φ ⊆ L` into an arithmetic diagonal braiding (`isArithmeticBraiding_bicharMatrix`), with exact reflection compatibility `reflMatrix_bicharMatrix` and permutation equivariance `reflectBasis_comp_equiv`.
2. **Serre-factor Cartan integer criteria**: reusable unit-group criteria `cartan_zero_of_edge_one`, `cartan_neg_one_of_mul_eq_one`, `cartan_neg_one_of_sq_eq_one`, and `cartan_neg_two_of_sq_mul_or_cube`.
3. **Type $A_m$ / $A(k, l)$ simple chains**: `isArithmetic_simpleChainGDD`.

**Main declarations**

- `PaperLib.NicholsAlgebra.LatticeBicharacter`, `PaperLib.NicholsAlgebra.bicharMatrix`, `PaperLib.NicholsAlgebra.reflectBasis`, `PaperLib.NicholsAlgebra.reflMatrix_bicharMatrix`, `PaperLib.NicholsAlgebra.reflectBasis_comp_equiv`, `PaperLib.NicholsAlgebra.isArithmeticBraiding_bicharMatrix`
- `PaperLib.NicholsAlgebra.cartan_zero_of_edge_one`, `PaperLib.NicholsAlgebra.cartan_neg_one_of_mul_eq_one`, `PaperLib.NicholsAlgebra.cartan_neg_one_of_sq_eq_one`, `PaperLib.NicholsAlgebra.cartan_neg_two_of_sq_mul_or_cube`
- `PaperLib.NicholsAlgebra.isArithmetic_simpleChainGDD`

**Literature-linked results**

- *theorem, exact match* — Unconditional arithmeticity of Heckenberger Table C Rows 1-2 simple chains C_{m, q, S} over a field of characteristic zero under standard Lean axioms. (1 declaration; Heckenberger 2008)

**Sources**: [Heckenberger 2005](https://doi.org/10.1007/s00222-005-0474-8), *The Weyl groupoid of a Nichols algebra of diagonal type*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Classical Type $C$ / $C(m)$ and Type $D$ / $D(k, l)$ Chambers

`PaperLib.RepresentationTheory.NicholsAlgebra.ClassicalForkChambers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/ClassicalForkChambers.lean) · 3 public theorems · 16 definitions · 1,482 lines

This module proves unconditional arithmeticity (`GeneralizedDynkinDiagram.IsArithmetic`) under standard Lean axioms for Heckenberger's classical Type $C$ / $C(m)$ and Type $D$ / $D(k, l)$ generalized Dynkin diagrams (Heckenberger, *Adv. Math.* **220**, 2009, Table C, Rows 7–10) at arbitrary rank $m \ge 3$ over a field $K$ of characteristic zero.

**Main results**

- `PaperLib.NicholsAlgebra.isArithmetic_typeC_super`
- `PaperLib.NicholsAlgebra.isArithmetic_typeD_fork_even`
- `PaperLib.NicholsAlgebra.isArithmetic_typeD_fork_odd`

**Literature-linked results**

- *theorem, exact match* — Unconditional arithmeticity of Heckenberger Table C Rows 7, 9, 10 Type C / C(m) generalized Dynkin diagrams over a field of characteristic zero under standard Lean axioms. (1 declaration; Heckenberger 2008)
- *theorem, exact match* — Unconditional arithmeticity of Heckenberger Table C Rows 8-10 Type D / D(k, l) even-fork and odd-fork generalized Dynkin diagrams over a field of characteristic zero under standard Lean axioms. (2 declarations; Heckenberger 2008)

**Sources**: [Heckenberger 2005](https://doi.org/10.1007/s00222-005-0474-8), *The Weyl groupoid of a Nichols algebra of diagonal type*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Classical Generalized Dynkin Diagrams and Induced Sub-Diagrams of Heckenberger's Table C

`PaperLib.RepresentationTheory.NicholsAlgebra.ClassicalSubdiagrams` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/ClassicalSubdiagrams.lean) · 6 public theorems · 1 definitions · 1,090 lines

Completes the classification of connected induced sub-diagrams across all ten infinite families in Heckenberger's Table C (*Adv. Math.* **220**, 2009, Table C), establishing fork-leaf transposition symmetry and prefix simple-chain identifications for `chainAttachFork`, proving that every classical generalized Dynkin diagram (`IsHeckenbergerClassical`) belongs to Classical Types 1–7 (`IsClassicalType1To7`), and recording induced-subdiagram closure, vertex-omission closure, and non-unit vertex labels in characteristic zero.

**Main declarations**

- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.IsHeckenbergerClassical.isClassicalType1To7`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isHeckenbergerClassical_iff_isClassicalType1To7`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.IsHeckenbergerClassical.induce`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.IsHeckenbergerClassical.omitVertex`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.IsTableCDiagram.vertexLabel_ne_one`
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.IsHeckenbergerClassical.vertexLabel_ne_one`

**Literature-linked results**

- *theorem, exact match* — Equivalence of Heckenberger classical Table C diagrams with Types 1-7, closure under connected induced sub-diagrams and vertex omission, and non-unit vertex label property. (6 declarations; Heckenberger 2008)

**Sources**: [Heckenberger & Schneider 2020](https://doi.org/10.1090/surv/247), *Hopf Algebras and Root Systems*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Finite-Chamber Arithmetic Root Systems

`PaperLib.RepresentationTheory.NicholsAlgebra.FiniteChamberArithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/FiniteChamberArithmetic.lean) · 18 public theorems · 26 definitions · 922 lines

This module provides a generic finite-chamber arithmeticity criterion for generalized Dynkin diagrams and a fast `ℕ`-based symbolic verification layer (`SignedLabel` and `SignedChamberSpec`) for finite-order diagonal braidings whose chamber entries lie in `⟨-1, ζ⟩` for a primitive `M`-th root of unity `ζ`.

**Main definitions**

- `PaperLib.NicholsAlgebra.SignedLabel`: `ℕ`-backed symbolic representation `⟨neg, exp⟩` of `(±1) * ζ ^ exp`, equipped with computable modulo-`M` arithmetic (`one`, `norm`, `isOne`, `mul`, `inv`, `npow`, `zpow`, `eqb`, `serreZeroB`) and evaluation `SignedLabel.eval`.
- `PaperLib.NicholsAlgebra.singleRoot`: simple coordinate root vector in `List ℤ`.
- `PaperLib.NicholsAlgebra.SignedChamberSpec`: `List`-backed specification of a finite chamber system (`diagTbl`, `edgeTbl`, `cartanTbl`, `transTbl`, `rootsTbl`) with computable reflection steps (`reflDiagStep`, `reflEdgeStep`, `reflListVec`), Boolean verifier `SignedChamberSpec.check`, and diagram realization `SignedChamberSpec.toGDD`.

**Main results**

- `PaperLib.NicholsAlgebra.SignedLabel.eval_eq_one_iff_isOne`, `PaperLib.NicholsAlgebra.SignedLabel.eval_eq_iff_eqb`, `PaperLib.NicholsAlgebra.SignedLabel.serreZeroB_iff`: exact correctness of symbolic `SignedLabel` arithmetic at any primitive `M`-th root of unity in characteristic zero (`1 ≤ M`).
- `PaperLib.NicholsAlgebra.isAdmissibleAt_and_braidedCartanInt_of_serreFactor`, `PaperLib.NicholsAlgebra.serreFactor_eq_zero_iff_pow_or_mul`, `PaperLib.NicholsAlgebra.ofBraiding_reflectBraiding_vertexLabel`, `PaperLib.NicholsAlgebra.ofBraiding_reflectBraiding_edgeLabel_of_ne`: diagram-level reflection formulas and Serre-factor admissibility criteria.
- `PaperLib.NicholsAlgebra.isArithmetic_of_finite_chamber`: generic arithmeticity criterion under standard Lean axioms for any finite closed chamber system with admissible chambers, non-`1` vertex labels, and closed finite root-vector sets.
- `PaperLib.NicholsAlgebra.isArithmetic_of_signedChamberSpec`: kernel-computable arithmeticity bridge turning `spec.check n C M = true` into `(spec.toGDD n C ζ t).IsArithmetic`.

**Literature-linked results**

- *theorem, close match* — Correctness of symbolic signed-power arithmetic, diagram-level Weyl-groupoid reflection identities, and finite-chamber arithmeticity criteria. (9 declarations; Heckenberger 2005; Heckenberger 2008)

**Sources**: [Heckenberger 2005](https://doi.org/10.1007/s00222-005-0474-8), *The Weyl groupoid of a Nichols algebra of diagonal type*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Generalized Dynkin Diagrams, Extended Multiplicative Orders, and Simple Chains

`PaperLib.RepresentationTheory.NicholsAlgebra.GeneralizedDynkinDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/GeneralizedDynkinDiagram.lean) · 79 public theorems · 25 definitions · 1,002 lines

For a diagonal braiding matrix `q = (q_{i,j})_{i,j ∈ I}` over a commutative group `G` (typically the unit group `Kˣ` of a field `K`), Heckenberger's generalized Dynkin diagram records the vertex scalars `d_i = q_{i,i}` and the symmetric off-diagonal mutual braiding scalars `m_{i,j} = q_{i,j} q_{j,i}` (`i ≠ j`), forgetting individual antisymmetric bicharacter twists.

**Main declarations**

- `NicholsAlgebra.mulOrderENat`, `NicholsAlgebra.mulOrderENat_eq_one_iff`, `NicholsAlgebra.one_lt_mulOrderENat_iff`, `NicholsAlgebra.mulOrderENat_units_eq_coe_iff`
- `NicholsAlgebra.GeneralizedDynkinDiagram`, `NicholsAlgebra.GeneralizedDynkinDiagram.ofBraiding`, `NicholsAlgebra.GeneralizedDynkinDiagram.ofBraiding_eq_iff_isTwistEquiv`, `NicholsAlgebra.GeneralizedDynkinDiagram.toUpperBraiding`
- `NicholsAlgebra.GeneralizedDynkinDiagram.graph`, `NicholsAlgebra.GeneralizedDynkinDiagram.IsConnected`, `NicholsAlgebra.GeneralizedDynkinDiagram.Iso`, `NicholsAlgebra.GeneralizedDynkinDiagram.IsIso`
- `NicholsAlgebra.GeneralizedDynkinDiagram.induce`, `NicholsAlgebra.GeneralizedDynkinDiagram.omitVertex`, `NicholsAlgebra.GeneralizedDynkinDiagram.mkFin2`, `NicholsAlgebra.GeneralizedDynkinDiagram.mkChain3`, `NicholsAlgebra.GeneralizedDynkinDiagram.mkCycle3`
- `NicholsAlgebra.GeneralizedDynkinDiagram.IsLabelledChain`, `NicholsAlgebra.GeneralizedDynkinDiagram.SimpleChainVertexCond`, `NicholsAlgebra.GeneralizedDynkinDiagram.IsSimpleChain`, `NicholsAlgebra.GeneralizedDynkinDiagram.simpleChainGDD`

**Literature-linked results**

- *theorem, exact match* — Bijection between generalized Dynkin diagrams and twist-equivalence classes of diagonal braidings, agreement of extended multiplicative order with quantum truncation order, and connectedness/sub-diagram compatibility. (6 declarations; Heckenberger 2008)

**Sources**: [Heckenberger & Schneider 2020](https://doi.org/10.1090/surv/247), *Hopf Algebras and Root Systems*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*; [Andruskiewitsch & Angiono 2017](https://doi.org/10.1007/s13373-017-0113-x), *On finite dimensional Nichols algebras of diagonal type*


### Heckenberger's Classification of Arithmetic Generalized Dynkin Diagrams

`PaperLib.RepresentationTheory.NicholsAlgebra.HeckenbergerClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/HeckenbergerClassification.lean) · 101 public theorems · 37 definitions · 1,493 lines

Flags: **1 megatheorem** (stated, not proved) · 10 results depend on megatheorems

This module formalizes the classification predicates and published external pillars for finite-dimensional Nichols algebras of diagonal type, Nichols braided Lie algebras, and arithmetic generalized Dynkin diagrams in characteristic zero: Weyl-groupoid equivalence (`IsWeylEquiv`), diagram extensions (`chainAttachRight`, `chainAttachFork`), Table C (`IsTableCDiagram`, `IsHeckenbergerClassical`), classical families (`IsClassicalType1`..`7`, `IsClassicalType1To7`), rank-2 Table 1 (`IsHeckenbergerRankTwoGDD`, `gddOrderTriple`, `heckenbergerSporadicOrderTriples`), rank-3 Table 2 (`IsHeckenbergerRankThreeGDD`), published classification pillars, quasi-affine corollaries, and unconditional Table 1/2 and sharpness witnesses proved under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `heckenberger_rankThree_isArithmetic_iff` — Heckenberger's rank-3 classification theorem [Heckenberger 2008]

**Public declarations** (extracted from source; the module docstring lists none)

`isOfFinOrder_reflMatrixWord_of_finite`, `IsWeylEquiv`, `isWeylEquiv_def`, `isWeylEquiv_iff`, `IsWeylEquiv.refl`, `IsIso.isWeylEquiv`, `IsArithmetic.of_isWeylEquiv`, `chainAttachRight`, `chainAttachRight_vertexLabel_of_lt`, `chainAttachRight_vertexLabel_of_not_lt`, `chainAttachRight_edgeLabel_lt`, `chainAttachRight_edgeLabel_attach`, `chainAttachFork`, `chainAttachFork_vertexLabel_of_lt`, `chainAttachFork_vertexLabel_first`, `chainAttachFork_vertexLabel_second`, `chainAttachFork_edgeLabel_first`, `chainAttachFork_edgeLabel_leaves`, `IsTableCDiagram`, `isTableCDiagram_def`, `IsHeckenbergerClassical`, `isHeckenbergerClassical_def`, `IsClassicalType1`, `isClassicalType1_def`, `IsClassicalType2`, `isClassicalType2_def`, `IsClassicalType3`, `isClassicalType3_def`, `IsClassicalType4`, `isClassicalType4_def`, `IsClassicalType5`, `isClassicalType5_def`, `IsClassicalType6`, `isClassicalType6_def`, `IsClassicalType7`, `isClassicalType7_def`, `IsClassicalType1To7`, `isClassicalType1To7_iff`, `gddOrderTriple`, `gddOrderTriple_mkFin2` …

**Literature-linked results**

- *theorem, exact match* — Proved as a corollary of the Kharchenko-Heckenberger PBW basis megatheorem (PBWBasis): an arithmetic diagonal braiding whose reflected diagonal entries all have finite multiplicative order yields a finite-dimensional Nichols algebra in characteristic zero (also Heckenberger 2009, Angiono 2013). (1 declaration; Heckenberger 2005)
- *theorem, exact match* — Proved as a corollary of the Kharchenko-Heckenberger PBW basis megatheorem (PBWBasis): if all diagonal entries satisfy q_{ii} != 1 and the Nichols braided Lie algebra is finite-dimensional in characteristic zero, then the Nichols algebra is finite-dimensional. (1 declaration; Wu, Zhang & Zhang 2015)
- *theorem, exact match* — Unconditional proof under standard Lean axioms (via bicharacter-lattice chamber realizations) that every classical generalized Dynkin diagram in Heckenberger Table C over a field of characteristic zero is arithmetic. (1 declaration; Heckenberger 2008)
- *theorem, exact match* — Unconditional proof under standard Lean axioms of Heckenberger's rank-2 classification: a connected rank-2 generalized Dynkin diagram in characteristic zero is arithmetic iff it belongs to Table 1. (1 declaration; Heckenberger 2008; Heckenberger 2008)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Heckenberger rank-3 classification: a connected rank-3 generalized Dynkin diagram in characteristic zero is arithmetic iff it belongs to Table 2. (1 declaration; Heckenberger 2008)
- *theorem, exact match* — Complete finiteness equivalences for diagonal Nichols algebras and Nichols braided Lie algebras, quasi-affine infiniteness and proper-submatrix finiteness, and rank-2/rank-3 quasi-affine characterizations. (10 declarations; Heckenberger 2008)

**Sources**: [Heckenberger & Schneider 2020](https://doi.org/10.1090/surv/247), *Hopf Algebras and Root Systems*; [Heckenberger 2005](https://doi.org/10.1007/s00222-005-0474-8), *The Weyl groupoid of a Nichols algebra of diagonal type*; [Heckenberger 2008](https://doi.org/10.1007/s10468-007-9064-1), *Rank 2 Nichols algebras with finite arithmetic root system*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*; [Angiono 2013](https://doi.org/10.1515/crelle-2011-0008), *On Nichols algebras of diagonal type*; [Wu, Zhang & Zhang 2015](https://doi.org/10.1142/s0129167x15500822), *On Nichols (braided) Lie algebras*


### Kharchenko–Heckenberger PBW Bases of Diagonal Nichols Algebras

`PaperLib.RepresentationTheory.NicholsAlgebra.PBWBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/PBWBasis.lean) · 10 public theorems · 3 definitions · 552 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

For a diagonal braiding matrix `q : Matrix I I Kˣ` over a field `K` of characteristic zero on a finite index type `I`, Kharchenko's quantum PBW theorem and Heckenberger–Angiono's root-system refinement provide a canonical ordered PBW basis of `NicholsAlgebra (valMatrix q)` indexed by multi-homogeneous braided Lie generators `(gen j)_{j : J}` with truncation heights `height j ∈ ℕ∞`.

**Megatheorems (literature results taken as axioms)**

- `kharchenko_heckenberger_pbw_basis` — Kharchenko–Heckenberger PBW Basis Theorem [Kharchenko 1999; Heckenberger 2005; Angiono 2013; Heckenberger & Schneider 2020]

**Main declarations**

- `PaperLib.NicholsAlgebra.natToIntFinsupp`: canonical embedding `(I →₀ ℕ) → (I →₀ ℤ)` with `@[simp]` API lemmas (`natToIntFinsupp_zero`, `natToIntFinsupp_single`, `natToIntFinsupp_add`).
- `PaperLib.NicholsAlgebra.pbwMonomial`: ordered PBW monomial `∏_{j ∈ e.support} (gen j) ^ (e j)` in ascending order of `J` with `@[simp]` API lemmas (`pbwMonomial_zero`, `pbwMonomial_single`).
- `PaperLib.NicholsAlgebra.bichar_reflectVecWord`: bicharacter invariance along Weyl-groupoid reflection words (proved under standard Lean axioms).
- `PaperLib.NicholsAlgebra.kharchenko_heckenberger_pbw_basis` (`megatheorem`): existence of a Kharchenko–Heckenberger PBW basis of `NicholsAlgebra (valMatrix q)` in characteristic zero on canonical Mathlib/PaperLib carriers.
- `PaperLib.NicholsAlgebra.finite_nicholsAlgebra_of_isArithmetic_pbw`: PBW proof of the Heckenberger–Angiono finiteness theorem for arithmetic braidings with finite-order reflected diagonals.
- `PaperLib.NicholsAlgebra.finite_nicholsAlgebra_of_finite_nicholsBraidedLie_pbw`: PBW proof of the Wu–Zhang–Zhang finiteness theorem from finite-dimensional Nichols braided Lie algebras.
- `PaperLib.NicholsAlgebra.rankOne_kharchenko_heckenberger_pbw_basis`, `PaperLib.NicholsAlgebra.rankOne_trivial_sharpness`: unconditional rank-one base case and diagonal-sharpness witness under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Kharchenko-Heckenberger PBW basis theorem for Nichols algebras of diagonal type in characteristic zero, identifying PBW degrees with Weyl-groupoid real roots and heights with quantum truncation orders in the arithmetic regime. (1 declaration; Kharchenko 1999; Heckenberger 2005; Angiono 2013; Heckenberger & Schneider 2020)
- *theorem, exact match* — Bicharacter invariance along Weyl-groupoid reflections, PBW derivations of the Heckenberger-Angiono and Wu-Zhang-Zhang finiteness theorems, and unconditional rank-one base case and sharpness witness. (5 declarations; Heckenberger 2005; Wu, Zhang & Zhang 2015)

**Sources**: [Kharchenko 1999](https://doi.org/10.1007/bf02671731), *A quantum analog of the Poincare-Birkhoff-Witt theorem*; [Heckenberger 2005](https://doi.org/10.1007/s00222-005-0474-8), *The Weyl groupoid of a Nichols algebra of diagonal type*; [Angiono 2013](https://doi.org/10.1515/crelle-2011-0008), *On Nichols algebras of diagonal type*; [Heckenberger & Schneider 2020](https://doi.org/10.1090/surv/247), *Hopf Algebras and Root Systems*; [Wu, Zhang & Zhang 2015](https://doi.org/10.1142/s0129167x15500822), *On Nichols (braided) Lie algebras*


### Rank-Three Table 2 Finite-Chamber Arithmeticity

`PaperLib.RepresentationTheory.NicholsAlgebra.RankThreeChambers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/RankThreeChambers.lean) · 15 public theorems · 33 definitions · 1,210 lines

This module proves unconditional arithmeticity (`NicholsAlgebra.GeneralizedDynkinDiagram.IsArithmetic`) under standard Lean axioms alone for all connected rank-three families and sporadic rows of Heckenberger's Table 2 (*Adv. Math.* **220**, 2009, Table 2) realized via finite chamber orbits:

1. **Characteristic-free single-chamber parametric families**: Classical Types 1, 2, 3 (`B_3`/`C_3`, $18$ roots) and Classical Type 5 (`A_3`/`D_3` fork, $12$ roots) over an arbitrary field `K`.
2. **Characteristic-zero multi-chamber parametric families**: Classical Type 6 ($5$ chambers, $16$ roots), Row 7 (`G(3)`, $4$ chambers, $26$ roots), and Row 9 (`D(2, 1; \alpha)`, $4$ chambers, $14$ roots).
3. **Characteristic-zero cyclotomic rows**: Classical Type 4 ($q \in R_3$, $18$ roots) and exceptional Rows 13 ($q \in R_3 \cup R_6$, $26$ roots), 15 ($q \in R_3$, $20$ roots), 16 ($q \in R_3$, $20$ roots), 17 ($q \in R_3$, $22$ roots), and 18 ($\zeta \in R_9$, $26$ roots), certified via kernel-verified `SignedChamberSpec` tables.

**Main definitions**

- None (this module proves finite-chamber arithmeticity theorems for `mkChain3` and `mkCycle3` diagrams in `NicholsAlgebra.GeneralizedDynkinDiagram` using the finite-chamber verification layer of `PaperLib.NicholsAlgebra`).

**Main results**

- `PaperLib.NicholsAlgebra.isArithmetic_tableA2Type1`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Type2`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Type3`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Type5`: characteristic-free single-chamber arithmeticity for Classical Types 1, 2, 3, and 5.
- `PaperLib.NicholsAlgebra.isArithmetic_tableA2Type6`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Row7`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Row9`: multi-chamber arithmeticity in characteristic zero for Classical Type 6, Row 7, and Row 9.
- `PaperLib.NicholsAlgebra.isArithmetic_tableA2Type4`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Row13_three`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Row13_six`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Row13`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Row15`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Row16`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Row17`, `PaperLib.NicholsAlgebra.isArithmetic_tableA2Row18`: kernel-verified cyclotomic arithmeticity for Classical Type 4 and Table 2 Rows 13, 15, 16, 17, 18.

**Literature-linked results**

- *theorem, exact match* — Unconditional finite-chamber arithmeticity proofs for rank-3 Classical Types 1-6, parametric Rows 7 and 9, and cyclotomic exceptional Rows 13, 15, 16, 17, and 18 of Table 2. (15 declarations; Heckenberger 2005; Heckenberger 2008)

**Sources**: [Heckenberger 2005](https://doi.org/10.48550/arxiv.math/0509145), *Classification of arithmetic root systems of rank 3*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Rank-Three Quasi-Affine Generalized Dynkin Diagrams and Unconditional Root Orbits

`PaperLib.RepresentationTheory.NicholsAlgebra.RankThreeGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/RankThreeGluing.lean) · 40 public theorems · 10 definitions · 1,362 lines

Flags: 1 result depend on megatheorems

This module develops the intrinsic structure of connected rank-three generalized Dynkin diagrams, proves unconditional arithmeticity theorems (using standard Lean axioms alone, with zero external pillars) for disconnected rank-two diagrams, rank-three Heckenberger simple chains ($A_3$ root systems), and the four-chamber $D(2, 1; \alpha)$ Lie superalgebra Weyl-groupoid root system, and establishes the rank-three quasi-affine chain/cycle gluing characterization over Heckenberger's rank-two (Table 1) list.

**Main declarations**

- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isConnected_mkChain3_iff`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isConnected_mkCycle3_of_ne_one`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.not_isIso_mkChain3_mkCycle3`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isConnected_fin3_iff_chain_or_cycle`: topological decomposition of connected rank-three generalized Dynkin diagrams into two-edge chains (`mkChain3`) and three-edge cycles (`mkCycle3`).
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isArithmetic_mkFin2_one_iff`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isArithmetic_of_isSimpleChain_three`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isArithmetic_simpleChainGDD_three`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isArithmetic_d21AlphaCycle`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isArithmetic_d21AlphaChain`: unconditional arithmeticity of disconnected rank-two diagrams ($4$ real roots), rank-three simple chains ($12$ real roots), and $D(2, 1; \alpha)$ cycles and chains ($14$ real roots).
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.IsTableA1GluedChain`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.IsTableA1GluedCycle`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.not_isTableA1GluedChain_and_cycle`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isConnected_of_tableA1Glued`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isTableA1GluedChain_and_cycle_drinfeldJimbo`: intrinsic Table-1 glued rank-three chain and cycle predicates, disjointness, connectivity, and unconditional Drinfeld–Jimbo witnesses.
- `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isQuasiAffine_mkChain3_iff_not_isArithmetic`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isQuasiAffine_mkCycle3_iff_not_isArithmetic`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isQuasiAffine_fin3_gluing_iff_not_isArithmetic`, `PaperLib.NicholsAlgebra.GeneralizedDynkinDiagram.isQuasiAffine_fin3_gluing_iff_not_rankThreeGDD`, and `simpleChainGDD_three_isConnected_and_isArithmetic`: explicit chain/cycle gluing characterizations of rank-three quasi-affine generalized Dynkin diagrams over Heckenberger's rank-two Table 1 and rank-three Table 2 lists, and unconditional base-case witnesses.

**Literature-linked results**

- *theorem, exact match* — Chain-or-cycle dichotomy for connected rank-3 diagrams, unconditional arithmeticity of rank-3 simple chains and D(2,1;alpha) chains/cycles, and gluing characterizations of rank-3 quasi-affine diagrams. (9 declarations; Heckenberger 2005)

**Sources**: [Heckenberger & Schneider 2020](https://doi.org/10.1090/surv/247), *Hopf Algebras and Root Systems*; [Heckenberger 2005](https://doi.org/10.48550/arxiv.math/0509145), *Classification of arithmetic root systems of rank 3*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Rank-Two Table 1 Finite-Chamber Arithmeticity

`PaperLib.RepresentationTheory.NicholsAlgebra.RankTwoChambers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/RankTwoChambers.lean) · 16 public theorems · 17 definitions · 1,062 lines

This module proves under standard Lean axioms that every generalized Dynkin diagram in Heckenberger's Table 1 (connected rank-2 classification) is arithmetic (`IsArithmetic`):

- the decoupled rank-2 diagram `[d₀] [d₁]` (`e₀₁ = 1`, `d₀ ≠ 1`, `d₁ ≠ 1`);
- the infinite parametric families: Classical Types 1, 2, 3 (`q^2 ≠ 1`), Row 6 (`ξ ∈ R_3`, `q ≠ 1`, `q^3 ≠ 1`), and Row 11 (`G_2` type, `q^2 ≠ 1`, `q^3 ≠ 1`);
- Classical Type 4 (`q ∈ R_3`) and all nine sporadic cyclotomic rank-2 rows (Rows 8, 9, 10, 12, 13, 14, 15, 16, and 17) in characteristic zero, certified via kernel-verified `SignedChamberSpec` tables.

**Main definitions**

- All results are stated directly on `NicholsAlgebra.GeneralizedDynkinDiagram.mkFin2` and `NicholsAlgebra.GeneralizedDynkinDiagram.IsArithmetic`; no new public carriers are introduced (all finite-chamber specifications and root tables are kept `private`).

**Main results**

- `PaperLib.NicholsAlgebra.isArithmetic_mkFin2_one`
- `PaperLib.NicholsAlgebra.isArithmetic_tableA1Type1`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Type2`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Type3`
- `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row6`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row11`
- `PaperLib.NicholsAlgebra.isArithmetic_tableA1Type4`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row8`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row9`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row10`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row12`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row13`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row14`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row15`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row16`, `PaperLib.NicholsAlgebra.isArithmetic_tableA1Row17`

**Literature-linked results**

- *theorem, exact match* — Unconditional finite-chamber arithmeticity proofs for decoupled rank-2 diagrams, Classical Types 1-4, parametric Rows 6 and 11, and all nine sporadic cyclotomic rows (Rows 8-10, 12-17) of Table 1. (16 declarations; Heckenberger 2008; Heckenberger 2008)

**Sources**: [Heckenberger 2008](https://doi.org/10.1007/s10468-007-9064-1), *Rank 2 Nichols algebras with finite arithmetic root system*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Heckenberger's Rank-2 Classification of Arithmetic Generalized Dynkin Diagrams

`PaperLib.RepresentationTheory.NicholsAlgebra.RankTwoClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/RankTwoClassification.lean) · 2 public theorems · 0 definitions · 1,147 lines

This module proves Heckenberger's rank-2 classification theorem unconditionally under standard Lean axioms in characteristic zero: a connected generalized Dynkin diagram `D` on `Fin 2` over a characteristic-zero field `K` is arithmetic (`D.IsArithmetic`) if and only if `D` belongs to Heckenberger's Table 1 (`IsTable1RankTwoGDD D`).

**Main results**

- `PaperLib.NicholsAlgebra.isArithmetic_fin2_iff_isTable1RankTwoGDD`

**Literature-linked results**

- *theorem, exact match* — Unconditional proof under standard Lean axioms of Heckenberger's rank-2 classification theorem: a connected rank-2 generalized Dynkin diagram over a characteristic-zero field is arithmetic iff it satisfies IsTable1RankTwoGDD. (2 declarations; Heckenberger 2008; Heckenberger 2008)

**Sources**: [Heckenberger 2008](https://doi.org/10.1007/s10468-007-9064-1), *Rank 2 Nichols algebras with finite arithmetic root system*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Heckenberger's Rank-2 Table 1 Predicate, Arithmeticity, and Reflection Closure

`PaperLib.RepresentationTheory.NicholsAlgebra.RankTwoClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/RankTwoClosure.lean) · 6 public theorems · 29 definitions · 1,491 lines

This module defines the explicit rank-2 Table 1 predicate `IsTable1RankTwoGDD` on `Fin 2` over a commutative ring `K` and establishes two core structural properties over a characteristic-zero field `K`:

1. **Backward direction** (`isArithmetic_of_isTable1RankTwoGDD`): every diagram satisfying `IsTable1RankTwoGDD` is arithmetic (`D.IsArithmetic`), covering classical Types 1–4, 7, Row 6, Row 11 (`G₂`), and all nine sporadic cyclotomic rows (Rows 8, 9, 10, 12, 13, 14, 15, 16, 17).
2. **Weyl-groupoid reflection closure** (`isTable1RankTwoGDD_of_reflMatrixWord`): `IsTable1RankTwoGDD` is invariant under single-vertex reflections `reflMatrix` and therefore pulls back along any reflection word `reflMatrixWord q w` of an arithmetic braiding `q`.

**Main results**

- `PaperLib.NicholsAlgebra.IsTable1RankTwoGDD`
- `PaperLib.NicholsAlgebra.isTable1RankTwoGDD_def`
- `PaperLib.NicholsAlgebra.isTable1RankTwoGDD_of_isIso`
- `PaperLib.NicholsAlgebra.ofBraiding_reflMatrix_mkFin2_zero`
- `PaperLib.NicholsAlgebra.ofBraiding_reflMatrix_mkFin2_one`
- `PaperLib.NicholsAlgebra.isArithmetic_of_isTable1RankTwoGDD`
- `PaperLib.NicholsAlgebra.isTable1RankTwoGDD_of_reflMatrixWord`

**Literature-linked results**

- *theorem, exact match* — Unconditional proofs of rank-2 reflection formulas, arithmeticity of all Table 1 diagrams, and closure of Table 1 under reflection words. (6 declarations; Heckenberger 2008; Heckenberger 2008)

**Sources**: [Heckenberger 2008](https://doi.org/10.1007/s10468-007-9064-1), *Rank 2 Nichols algebras with finite arithmetic root system*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Rank-2 `SL(2, ℤ)` Cyclic Contraction and Local Chamber Bounds

`PaperLib.RepresentationTheory.NicholsAlgebra.RankTwoSL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/RankTwoSL2.lean) · 2 public theorems · 22 definitions · 1,442 lines

This module proves that every connected arithmetic rank-2 generalized Dynkin diagram `D` over a field `K` reaches (via a Weyl-groupoid reflection word and optional vertex swap) a connected arithmetic chamber `D'` whose local Cartan integers satisfy one of three tight configurations:

1. `(m₀, m₁) = (1, 1)` (Type `A₂`);
2. `(m₀, m₁) = (1, 2)` with either `m₁(s₀(D')) ≤ 5` or `m₀(s₁(D')) ≤ 3`;
3. `(m₀, m₁) = (1, 3)` with `m₀(s₁(D')) = 1` and `m₁(s₀(D')) ≤ 5`.

**Main results**

- `PaperLib.NicholsAlgebra.reflMatrix_reflMatrix_of_adm`: single-vertex reflection involutivity assuming only row admissibility.
- `PaperLib.NicholsAlgebra.exists_local_chamber_violation`: every connected arithmetic rank-2 diagram reaches one of the three local Cartan configurations above.

**Literature-linked results**

- *theorem, exact match* — Unconditional proofs of single-vertex reflection involutivity and local Cartan chamber bounds via SL2(Z) contraction for connected rank-2 arithmetic diagrams. (2 declarations; Heckenberger 2008; Heckenberger 2008)

**Sources**: [Heckenberger 2008](https://doi.org/10.1007/s10468-007-9064-1), *Rank 2 Nichols algebras with finite arithmetic root system*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Cyclotomic Extended Multiplicative Orders and Rank-Two Simple Chains

`PaperLib.RepresentationTheory.NicholsAlgebra.SimpleChainOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/SimpleChainOrder.lean) · 13 public theorems · 1 definitions · 436 lines

This module develops two general tools for generalized Dynkin diagrams of diagonal braidings:

1. **Extended multiplicative orders of cyclotomic powers and signed powers**: given a unit `u : Rˣ` whose underlying ring element `(u : R)` is a primitive `m`-th root of unity (`1 ≤ m`), we compute `NicholsAlgebra.mulOrderENat` in closed form for `u ^ k`, `u⁻¹ ^ k`, `-(u ^ k)`, and `-(u⁻¹ ^ k)` over integral domains with `2 ≠ 0` (`[NeZero (2 : R)]`) via `signedCyclotomicOrder`.
2. **Characterization of rank-two simple chains**: on `Fin 2` over any integral domain `K`, a generalized Dynkin diagram `D` is a labelled chain if and only if it is connected, `IsSimpleChain` is invariant under diagram isomorphism, and a diagram `D` satisfies `IsSimpleChain` if and only if `D` is isomorphic to `simpleChainGDD 2 q S` (`C_{2, q, S}`) for some `q ≠ 1` and `S : Finset (Fin 2)`.

**Main definitions**

- `NicholsAlgebra.signedCyclotomicOrder`: exact multiplicative order of `-x` in an integral domain with `2 ≠ 0` when `x` is a primitive `d`-th root of unity (`1 ≤ d`).

**Main results**

- `NicholsAlgebra.isPrimitiveRoot_pow_div_gcd`, `NicholsAlgebra.isPrimitiveRoot_neg_of_charZero`, `NicholsAlgebra.mulOrderENat_pow_of_isPrimitiveRoot`, `NicholsAlgebra.mulOrderENat_inv_pow_of_isPrimitiveRoot`, `NicholsAlgebra.mulOrderENat_neg_pow_of_isPrimitiveRoot`, `NicholsAlgebra.mulOrderENat_neg_inv_pow_of_isPrimitiveRoot`
- `NicholsAlgebra.GeneralizedDynkinDiagram.isLabelledChain_fin2_iff_isConnected`, `NicholsAlgebra.GeneralizedDynkinDiagram.IsIso.isSimpleChain_fin2_iff`, `NicholsAlgebra.GeneralizedDynkinDiagram.isSimpleChain_fin2_iff_exists_simpleChainGDD`

**Literature-linked results**

- *theorem, close match* — Extended multiplicative orders of powers and negated powers of primitive roots of unity, and characterization of rank-2 simple-chain generalized Dynkin diagrams. (6 declarations; Heckenberger 2008)

**Sources**: [Heckenberger & Schneider 2020](https://doi.org/10.1090/surv/247), *Hopf Algebras and Root Systems*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


### Classical Type $B$ / $B(k, l)$ and Cyclotomic $R_3$ Arithmetic Diagrams

`PaperLib.RepresentationTheory.NicholsAlgebra.TypeBChambers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebra/TypeBChambers.lean) · 4 public theorems · 10 definitions · 1,195 lines

This module proves unconditional arithmeticity (`NicholsAlgebra.GeneralizedDynkinDiagram.IsArithmetic`) under standard Lean axioms for the four infinite Type $B$ classical families in Heckenberger's classification table (*Adv. Math.* **220**, 2009, Table C, Rows 3–6) over any field $K$ of characteristic zero at arbitrary rank $m \ge 2$:

1. **Bosonic Type $B_m$** (`isArithmetic_typeB_bosonic`): $q^2 \neq 1$, $S = \emptyset$, $p = q^2$, $e_R = q^{-2}$, $d_R = q$.
2. **Super Type $B(k, l)$, even short root** (`isArithmetic_typeB_super_even`): $q^4 \neq 1$, arbitrary $S \subseteq \mathrm{Fin}(m - 1)$, $p = q^2$, $e_R = q^{-2}$, $d_R = q$.
3. **Super Type $B(k, l)$, odd short root** (`isArithmetic_typeB_super_odd`): $q^4 \neq 1$, arbitrary $S \subseteq \mathrm{Fin}(m - 1)$, $p = q^{-2}$, $e_R = q^2$, $d_R = -q^{-1}$.
4. **Cyclotomic $R_3$ Type $B$** (`isArithmetic_typeB_prim3`): primitive third root of unity $q \in K^\times$, arbitrary $S \subseteq \mathrm{Fin}(m - 1)$, $p = -q^{-1}$, $e_R = -q$, $d_R = q$.

**Main results**

- `PaperLib.NicholsAlgebra.isArithmetic_typeB_bosonic`
- `PaperLib.NicholsAlgebra.isArithmetic_typeB_super_even`
- `PaperLib.NicholsAlgebra.isArithmetic_typeB_super_odd`
- `PaperLib.NicholsAlgebra.isArithmetic_typeB_prim3`

**Literature-linked results**

- *theorem, exact match* — Unconditional arithmeticity of Heckenberger Table C Row 3 bosonic Type B_m generalized Dynkin diagrams over a field of characteristic zero under standard Lean axioms. (1 declaration; Heckenberger 2008)
- *theorem, exact match* — Unconditional arithmeticity of Heckenberger Table C Row 4 super Type B(k, l) diagrams with even short root over a field of characteristic zero under standard Lean axioms. (1 declaration; Heckenberger 2008)
- *theorem, exact match* — Unconditional arithmeticity of Heckenberger Table C Row 5 super Type B(k, l) diagrams with odd short root over a field of characteristic zero under standard Lean axioms. (1 declaration; Heckenberger 2008)
- *theorem, exact match* — Unconditional arithmeticity of Heckenberger Table C Row 6 cyclotomic R_3 Type B generalized Dynkin diagrams over a field of characteristic zero under standard Lean axioms. (1 declaration; Heckenberger 2008)

**Sources**: [Heckenberger 2005](https://doi.org/10.1007/s00222-005-0474-8), *The Weyl groupoid of a Nichols algebra of diagonal type*; [Heckenberger 2008](https://doi.org/10.1016/j.aim.2008.08.005), *Classification of arithmetic root systems*


