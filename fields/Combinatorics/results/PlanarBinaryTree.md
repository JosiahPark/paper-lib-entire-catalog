# Planar Binary Tree

Area `PaperLib.Combinatorics.PlanarBinaryTree` of DeepMind's PaperLib: 12 modules, 872 public theorems, 231 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChargeRenormHopf` | 96 | Charge Renormalization Hopf Algebra and Semidirect Pruning Coproducts |
| `DuplicialSeries` | 169 | Formal Tree-Expanded Series, Pruning Convolution Groups, and the Duplicial Diffeomorphism Group |
| `LodayRonco` | 35 | The Loday--Ronco Hopf Algebra of Planar Binary Trees |
| `LodayRoncoEmbedding` | 25 | Embedding of the Loday--Ronco Hopf Algebra into the Malvenuto--Reutenauer Hopf Algebra |
| `MalvenutoReutenauer` | 23 | The Malvenuto--Reutenauer Hopf Algebra of Permutations |
| `OverUnder` | 163 | Over and Under Grafting, Spine Decompositions, and Right-Leaf Weights on Planar Binary Trees |
| `PruningHopf` | 88 | Noncommutative and Abelianized Pruning Hopf Algebras of Planar Binary Trees |
| `ShuffleDecomposition` | 47 | `(p, q)`-Shuffles, Ordinal Concatenation, and Unique Shuffle-Concatenation Splitting |
| `Simplicial` | 85 | Almost-Simplicial Operators and Simplicial Homology of Planar Binary Trees |
| `TamariMobius` | 62 | Tamari Interval Factorization and Möbius Function Evaluation |
| `TreeFiber` | 41 | Maximum-Splitting of Permutations, the Loday--Ronco Surjection, and Tree Fibers |
| `ZeroOneTree` | 38 | 0-1 Trees and Boolean-Catalan Numbers |

### Charge Renormalization Hopf Algebra and Semidirect Pruning Coproducts

`PaperLib.Combinatorics.PlanarBinaryTree.ChargeRenormHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/ChargeRenormHopf.lean) · 96 public theorems · 36 definitions · 1,343 lines

Constructs the Brouder–Frabetti–Chapoton commutative polynomial Hopf algebra `BinaryTree.ChargeRenormHopf R` ($\mathcal{H}^\alpha = R[V(t) \mid t \in \mathcal{T}]$) over any commutative (semi)ring `R`, realizes its character group as `DiffGroup.alphaSubgroup` ($G^\alpha$), equips all four pruning Hopf algebras with right `ChargeRenormHopf R`-comodule bialgebra structures, and constructs the Molnar smash coproduct Hopf algebras `UnderChargeSmashHopf R` and `OverChargeSmashHopf R`.

**Main declarations**

- `BinaryTree.TreeSeries.{map, overSeriesOf, alphaSeriesOf, comp_alphaSeriesOf, alphaSeriesOf_eq_alphaMap}`
- `BinaryTree.ChargeRenormHopf`, `ChargeRenormHopf.{var, treeElem, liftEquiv, coactCoeff, comulCoeff, deltaCoact, instBialgebra, instHopfAlgebra, comul_var, coactCoeff_node, deltaCoact_node, comul_treeElem, comul_coactCoeff, not_cocomm_of_nontrivial, equivAlphaSubgroup}`
- `{Under, Over, CommUnder, CommOver}PruningHopf.instComoduleBialgebraCharge`
- `BinaryTree.{UnderChargeSmashHopf, OverChargeSmashHopf}`, `ChargeRenormHopf.{includeIntoUnderSmash, includeIntoOverSmash}`, `{Under, Over}ChargeSmashHopf.{convMul_smash_var, convMul_smash_gen}`

**Literature-linked results**

- *theorem, close match* — Proves bialgebra and Hopf algebra axioms, character group realizations in the duplicial diffeomorphism group, and comodule-bialgebra compatibilities for charge renormalization on planar binary trees. (96 declarations; Brouder & Frabetti 2001; Brouder & Frabetti 2003; Connes & Kreimer 1998)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Brouder & Frabetti 2001](https://doi.org/10.1007/s100520100586), *Renormalization of QED with planar binary trees*; [Brouder & Frabetti 2003](https://doi.org/10.1016/s0021-8693(03)00331-4), *QED Hopf algebras on planar binary trees*; [Connes & Kreimer 1998](https://doi.org/10.1007/s002200050499), *Hopf Algebras, Renormalization and Noncommutative Geometry*


### Formal Tree-Expanded Series, Pruning Convolution Groups, and the Duplicial Diffeomorphism Group

`PaperLib.Combinatorics.PlanarBinaryTree.DuplicialSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/DuplicialSeries.lean) · 169 public theorems · 39 definitions · 1,483 lines

Formal series indexed by planar binary trees `BinaryTree Unit`: over/under convolution products and groups (`OverGroup`, `UnderGroup`), pruning Hopf character isomorphisms, operadic vertex insertion `duplicialInsert`, duplicial powers `seriesPow`, formal composition `comp`, formal duplicial diffeomorphisms `DiffGroup`, suspension `suspendAut`, univariate projection onto `DiffSeries`, and canonical subgroups (`rhoSubgroup`, `lambdaSubgroup`, `leftCombSubgroup`, `rightCombSubgroup`, `alphaSubgroup`).

**Main declarations**

- `TreeSeries`, `TreeSeries.overMul`, `TreeSeries.underMul`, `TreeSeries.overMul_underMul_assoc`
- `OverGroup`, `UnderGroup`, `UnitSeries`, `OverGroup.equivCharacter`, `UnderGroup.equivCharacter`
- `duplicialInsert`, `TreeSeries.seriesPow`, `TreeSeries.comp`, `TreeSeries.overMul_comp`, `TreeSeries.underMul_comp`, `TreeSeries.comp_assoc`, `TreeSeries.project_comp`
- `DiffGroup`, `TreeSeries.suspend`, `DiffGroup.suspendAut`, `DiffSeries`, `DiffGroup.projectHom`
- `DiffGroup.rhoSubgroup`, `DiffGroup.lambdaSubgroup`, `DiffGroup.leftCombSubgroup`, `DiffGroup.rightCombSubgroup`, `TreeSeries.alphaMap`, `TreeSeries.alphaMap_mul`, `DiffGroup.alphaSubgroup`

**Literature-linked results**

- *theorem, close match* — Proves duplicial convolution associativity, character-group isomorphisms for pruning Hopf algebras, composition associativity, and canonical subgroup closures. (169 declarations; Brouder & Frabetti 2003; Loday 2007; Loday & Ronco 1998)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Brouder & Frabetti 2003](https://doi.org/10.1016/s0021-8693(03)00331-4), *QED Hopf algebras on planar binary trees*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*


### The Loday--Ronco Hopf Algebra of Planar Binary Trees

`PaperLib.Combinatorics.PlanarBinaryTree.LodayRonco` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/LodayRonco.lean) · 35 public theorems · 16 definitions · 1,258 lines

This module constructs the universe-polymorphic Loday--Ronco connected graded Hopf algebra `BinaryTree.LodayRonco R` of rooted planar binary trees (Loday and Ronco, *Adv. Math.* **139** (1998), 293--309) over an arbitrary commutative (semi)ring `R` under standard Lean axioms.

**Main declarations**

- `BinaryTree.LodayRonco`, `BinaryTree.LodayRonco.of`, `BinaryTree.LodayRonco.coeff`, `BinaryTree.LodayRonco.of_injective`, `BinaryTree.LodayRonco.liftLinear`, `BinaryTree.LodayRonco.homogeneousSubmodule`: free `R`-module on `BinaryTree Unit`, basis elements, coordinate functionals, universal linear property, and degree-`n` homogeneous submodules.
- `BinaryTree.LodayRonco.graftLin`, `BinaryTree.LodayRonco.mulTree`, `BinaryTree.LodayRonco.mulLinear`, `BinaryTree.LodayRonco.instSemiring`, `BinaryTree.LodayRonco.instAlgebra`, `BinaryTree.LodayRonco.not_comm_of_nontrivial`, `BinaryTree.LodayRonco.of_corolla_pow`, `BinaryTree.LodayRonco.sum_treesOfNumNodesEq_mul_sum_treesOfNumNodesEq`: root grafting, recursive Loday--Ronco multiplication, associativity, unitality, noncommutativity witness, and corolla power / Catalan sum identities.
- `BinaryTree.LodayRonco.graftTensor`, `BinaryTree.LodayRonco.comulTree`, `BinaryTree.LodayRonco.comulLinear`, `BinaryTree.LodayRonco.counitLinear`, `BinaryTree.LodayRonco.instCoalgebra`, `BinaryTree.LodayRonco.instBialgebra`, `BinaryTree.LodayRonco.comul_of_corolla`, `BinaryTree.LodayRonco.isPrimitiveElem_of_corolla`, `BinaryTree.LodayRonco.not_isCocomm_of_nontrivial`: coassociative coproduct, counit, bialgebra compatibility, primitivity of the corolla generator, and non-cocommutativity witness.
- `BinaryTree.LodayRonco.decomposeLinear`, `BinaryTree.LodayRonco.instGradedAlgebra`, `BinaryTree.LodayRonco.instRing`, `BinaryTree.LodayRonco.instIsConnectedGraded`, `BinaryTree.LodayRonco.instIsTakeuchiConilpotent`, `BinaryTree.LodayRonco.instHopfAlgebra`, `BinaryTree.LodayRonco.antipode_of_corolla`, `BinaryTree.LodayRonco.antipode_of_corolla_pow`: connected `ℕ`-grading, Takeuchi conilpotency, Hopf algebra structure, and antipode formulas.

**Literature-linked results**

- *theorem, exact match* — Proves associativity, coassociativity, bialgebra compatibility, grading laws, and the connected graded Hopf algebra structure of the Loday–Ronco algebra of planar binary trees. (35 declarations; Loday & Ronco 1998; Aguiar & Sottile 2006)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*; [Aguiar & Sottile 2006](https://doi.org/10.1016/j.jalgebra.2005.06.021), *Structure of the Loday–Ronco Hopf algebra of trees*


### Embedding of the Loday--Ronco Hopf Algebra into the Malvenuto--Reutenauer Hopf Algebra

`PaperLib.Combinatorics.PlanarBinaryTree.LodayRoncoEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/LodayRoncoEmbedding.lean) · 25 public theorems · 6 definitions · 1,137 lines

Constructs the canonical injective bialgebra (and over a commutative ring, Hopf algebra) homomorphism `BinaryTree.LodayRonco.toMalvenutoReutenauer R` from `BinaryTree.LodayRonco R` into `Equiv.Perm.MalvenutoReutenauer R` (Loday and Ronco, *Adv. Math.* **139** (1998), 293--309) over any commutative (semi)ring `R` under standard Lean axioms.

**Main declarations**

- Linear map & injectivity: `toMalvenutoReutenauerLinear*`, `coeff_toMalvenutoReutenauerLinear*`, `toMalvenutoReutenauerLinear_injective`.
- Bialgebra compatibilities: `toMalvenutoReutenauerLinear_{mul,one}`, `comul_toMalvenutoReutenauerLinear*`, `counit_toMalvenutoReutenauerLinear`.
- Bundled embedding, evaluations & antipode: `toMalvenutoReutenauer*`, `coeff_toMalvenutoReutenauer`, `toMalvenutoReutenauer_of_corolla*`, `treeFiber_corolla_node_corolla`, `toMalvenutoReutenauer_antipode*`.

**Literature-linked results**

- *theorem, exact match* — Proves injectivity via tree fibers and full multiplication, comultiplication, counit, and antipode preservation for the Loday–Ronco embedding. (25 declarations; Loday & Ronco 1998; Aguiar & Sottile 2006; Hivert, Novelli & Thibon 2005)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Street 2007](https://doi.org/10.1017/cbo9780511618505), *Quantum Groups*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*; [Aguiar & Sottile 2006](https://doi.org/10.1016/j.jalgebra.2005.06.021), *Structure of the Loday–Ronco Hopf algebra of trees*; [Hivert, Novelli & Thibon 2005](https://doi.org/10.1016/j.tcs.2005.01.012), *The algebra of binary search trees*


### The Malvenuto--Reutenauer Hopf Algebra of Permutations

`PaperLib.Combinatorics.PlanarBinaryTree.MalvenutoReutenauer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/MalvenutoReutenauer.lean) · 23 public theorems · 12 definitions · 899 lines

This module develops the universe-polymorphic Malvenuto--Reutenauer connected graded Hopf algebra of permutations (Malvenuto and Reutenauer, *J. Algebra* **177** (1995), 967--982; Loday and Ronco, *Adv. Math.* **139** (1998), 293--309) on top of the shuffle-concatenation splitting theory in `PaperLib.Combinatorics.PlanarBinaryTree.ShuffleDecomposition` under standard Lean axioms.

**Main declarations**

- `Equiv.Perm.GradedPerm`, `Equiv.Perm.MalvenutoReutenauer`, `Equiv.Perm.MalvenutoReutenauer.of`, `Equiv.Perm.MalvenutoReutenauer.coeff`, `Equiv.Perm.MalvenutoReutenauer.liftLinear`: graded permutation basis, coordinate functionals, and universal free-module property.
- `Equiv.Perm.MalvenutoReutenauer.mulLinear`, `Equiv.Perm.MalvenutoReutenauer.instSemiring`, `Equiv.Perm.MalvenutoReutenauer.instAlgebra`, `Equiv.Perm.MalvenutoReutenauer.of_mul_of`, `Equiv.Perm.MalvenutoReutenauer.not_comm_of_nontrivial`: associative unital shifted-shuffle algebra structure and noncommutativity witness.
- `Equiv.Perm.MalvenutoReutenauer.comulLinear`, `Equiv.Perm.MalvenutoReutenauer.counitLinear`, `Equiv.Perm.MalvenutoReutenauer.instCoalgebra`, `Equiv.Perm.MalvenutoReutenauer.instBialgebra`, `Equiv.Perm.MalvenutoReutenauer.isPrimitiveElem_of_one`, `Equiv.Perm.MalvenutoReutenauer.not_cocomm_of_nontrivial`: unconcatenation coalgebra, bialgebra compatibility, primitivity, and non-cocommutativity.
- `Equiv.Perm.MalvenutoReutenauer.homogeneousSubmodule`, `Equiv.Perm.MalvenutoReutenauer.decomposeLinear`, `Equiv.Perm.MalvenutoReutenauer.instGradedAlgebra`, `Equiv.Perm.MalvenutoReutenauer.instRing`, `Equiv.Perm.MalvenutoReutenauer.instIsConnectedGraded`, `Equiv.Perm.MalvenutoReutenauer.instIsTakeuchiConilpotent`,
- `Equiv.Perm.MalvenutoReutenauer.instHopfAlgebra`, `Equiv.Perm.MalvenutoReutenauer.antipode_of_one`: connected $\mathbb{N}$-grading, Takeuchi conilpotency, Hopf algebra structure, and degree-$1$ antipode.

**Literature-linked results**

- *theorem, exact match* — Proves shuffle-product associativity, deconcatenation coassociativity, bialgebra compatibility, and Hopf algebra axioms for the Malvenuto–Reutenauer algebra of permutations. (23 declarations; Aguiar & Sottile 2005; Loday & Ronco 1998; Hivert, Novelli & Thibon 2005)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Aguiar & Sottile 2005](https://doi.org/10.1016/j.aim.2004.03.007), *Structure of the Malvenuto–Reutenauer Hopf algebra of permutations*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*; [Hivert, Novelli & Thibon 2005](https://doi.org/10.1016/j.tcs.2005.01.012), *The algebra of binary search trees*


### Over and Under Grafting, Spine Decompositions, and Right-Leaf Weights on Planar Binary Trees

`PaperLib.Combinatorics.PlanarBinaryTree.OverUnder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/OverUnder.lean) · 163 public theorems · 24 definitions · 994 lines

This module develops Loday's *over* (`/`) and *under* (`\`) grafting operations on planar binary trees `BinaryTree Unit`, together with left and right combs, the mirror involution, right-oriented leaf counts, canonical spine decompositions, unique factorizations into over- and under-irreducible trees, the unital infinitesimal cocycle identities, and V-shaped trees.

**Main declarations**

- `BinaryTree.corolla`, `BinaryTree.NonLeafTree`: the single-vertex corolla `Y` and the subtype of non-leaf planar binary trees.
- `BinaryTree.over`, `BinaryTree.under`: Loday's over and under grafting operations, their associativity (`over_assoc`, `under_assoc`), duplicial associativity on non-leaf middle trees (`over_under_assoc`), non-commutativity witnesses (`over_comm_false`, `under_comm_false`), and two-sided cancellativity (`over_left_injective`, `over_right_injective`, `under_left_injective`, `under_right_injective`).
- `BinaryTree.leftComb`, `BinaryTree.rightComb`, `BinaryTree.mirror`: left/right comb trees and the left-right reflection involution intertwining `over` and `under`.
- `BinaryTree.numRightLeaves`, `BinaryTree.rightLeafExcess`: count of right-oriented leaves and its excess above `1`, with exact additivity laws under `over`, `under`, and root grafting.
- `BinaryTree.underDecomp`, `BinaryTree.overDecomp`: duplicate-free canonical enumerations of all under- and over-factorizations of a tree, with characterization (`mem_underDecomp_iff`, `mem_overDecomp_iff`), coassociativity permutations (`underDecomp_coassoc_perm`, `overDecomp_coassoc_perm`), and unital infinitesimal cocycle laws (`underDecomp_under_perm`, `overDecomp_over_perm`, `sum_underDecomp_under_add`, `sum_overDecomp_over_add`).
- `BinaryTree.IsUnderPrime`, `BinaryTree.IsOverPrime`, `BinaryTree.underFactorsEquiv`, `BinaryTree.overFactorsEquiv`: unique factorization of planar binary trees into under- and over-irreducibles, realizing `(BinaryTree Unit, under, nil)` and `(BinaryTree Unit, over, nil)` as free monoids.
- `BinaryTree.vTree`, `BinaryTree.IsVTree`: V-shaped trees `(leftComb p) / (Y \ rightComb q)` and their bijective characterization.

**Literature-linked results**

- *theorem, close match* — Proves over and under associativity, duplicial mixed associativity, unique prime factorizations into over- and under-irreducible trees, and unital infinitesimal cocycle identities. (163 declarations; Loday & Ronco 1998; Loday & Ronco 2002; Loday 2007)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*; [Loday & Ronco 2002](https://doi.org/10.1023/a:1015064508594), *Order Structure on the Algebra of Permutations and of Planar Binary Trees*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*


### Noncommutative and Abelianized Pruning Hopf Algebras of Planar Binary Trees

`PaperLib.Combinatorics.PlanarBinaryTree.PruningHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/PruningHopf.lean) · 88 public theorems · 38 definitions · 1,459 lines

This module constructs the noncommutative and commutative (abelianized) pruning Hopf algebras of planar binary trees over an arbitrary commutative (semi)ring `R`:

- `BinaryTree.UnderPruningHopf R`: the free associative `R`-algebra on `NonLeafTree` with under-pruning coproduct `Δ(t) = ∑_{u \ v = t} u ⊗ v` and counit `ε(t) = δ_{t, nil}`.
- `BinaryTree.OverPruningHopf R`: the dual-side noncommutative pruning Hopf algebra with over-pruning coproduct `Δ(t) = ∑_{u / v = t} u ⊗ v`.
- `BinaryTree.CommUnderPruningHopf R` and `BinaryTree.CommOverPruningHopf R`: the abelianized (commutative polynomial) pruning Hopf algebras on `NonLeafTree`, together with canonical surjective bialgebra/Hopf algebra homomorphisms `UnderPruningHopf.abelianize` and `OverPruningHopf.abelianize`.
- Recursive coproduct formulas on `l △ r`, unital infinitesimal cocycle laws on generators, non-commutativity and non-cocommutativity witnesses on `[Nontrivial R]`, and character convolution-group evaluation and abelianization isomorphism lemmas via `WithConv (H →ₐ[R] A)`.

**Main declarations**

- `BinaryTree.UnderPruningHopf`, `BinaryTree.OverPruningHopf`, `BinaryTree.CommUnderPruningHopf`, `BinaryTree.CommOverPruningHopf`
- `BinaryTree.UnderPruningHopf.abelianize`, `BinaryTree.OverPruningHopf.abelianize`
- `BinaryTree.UnderPruningHopf.characterEquivComm`, `BinaryTree.OverPruningHopf.characterEquivComm`

**Literature-linked results**

- *theorem, close match* — Proves pruning coassociativity, recursive generator coproduct formulas, antipode identities, and surjective abelianization morphisms for planar binary tree pruning Hopf algebras. (88 declarations; Brouder & Frabetti 2003; Loday & Ronco 2002; Connes & Kreimer 1998)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Brouder & Frabetti 2003](https://doi.org/10.1016/s0021-8693(03)00331-4), *QED Hopf algebras on planar binary trees*; [Loday & Ronco 2002](https://doi.org/10.1023/a:1015064508594), *Order Structure on the Algebra of Permutations and of Planar Binary Trees*; [Connes & Kreimer 1998](https://doi.org/10.1007/s002200050499), *Hopf Algebras, Renormalization and Noncommutative Geometry*


### `(p, q)`-Shuffles, Ordinal Concatenation, and Unique Shuffle-Concatenation Splitting

`PaperLib.Combinatorics.PlanarBinaryTree.ShuffleDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/ShuffleDecomposition.lean) · 47 public theorems · 14 definitions · 841 lines

This module develops the theory of $(p, q)$-shuffle permutations on `Fin (p + q)`, ordinal block concatenation `concatPerm`, the unique shuffle-concatenation factorization $\tau = (\tau_1 \times \tau_2) \cdot w^{-1}$, 3-block shuffles `IsShufflePermThree`, and 4-block spliced shuffles `spliceShuffle` under standard Lean axioms.

**Main declarations**

- `Equiv.Perm.IsShufflePerm`, `Equiv.Perm.shufflesFinset`, `Equiv.Perm.card_shufflesFinset`: $(p, q)$-shuffles and their $\binom{p + q}{p}$ binomial enumeration.
- `Equiv.Perm.concatPerm`, `Equiv.Perm.concatPerm_mul`, `Equiv.Perm.concatPerm_inv`, `Equiv.Perm.concatPerm_assoc`: ordinal block concatenation $\rho \times \sigma$ and its multiplicative, inverse, and associativity laws.
- `Equiv.Perm.shuffleSplitShuffle`, `Equiv.Perm.shuffleSplitLeft`, `Equiv.Perm.shuffleSplitRight`, `Equiv.Perm.concatPerm_shuffleSplit_mul_inv`, `Equiv.Perm.eq_shuffleSplit_of_mul_inv`, `Equiv.Perm.existsUnique_shuffleSplit`: existence and uniqueness of the factorization $\tau = (\tau_1 \times \tau_2) \cdot w^{-1}$.
- `Equiv.Perm.IsShufflePermThree`, `Equiv.Perm.shufflesThreeFinset`, `Equiv.Perm.isShufflePermThree_left`, `Equiv.Perm.exists_shufThree_left`, `Equiv.Perm.isShufflePermThree_right`, `Equiv.Perm.exists_shufThree_right`: 3-block shuffles and their left/right iterated splitting bijections.
- `Equiv.Perm.spliceShuffle`, `Equiv.Perm.isShufflePerm_spliceShuffle`, `Equiv.Perm.spliceShuffle_inj`, `Equiv.Perm.shuffleSplit_spliceShuffle`, `Equiv.Perm.card_lt_spliceShuffle`, `Equiv.Perm.exists_spliceShuffle_of_threshold`: 4-block spliced shuffles and their threshold reconstruction.

**Literature-linked results**

- *theorem, close match* — Proves binomial enumeration of shuffles, block-concatenation group laws, and unique shuffle-concatenation factorization of permutations. (47 declarations; Loday & Ronco 1998; Aguiar & Sottile 2005)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*; [Aguiar & Sottile 2005](https://doi.org/10.1016/j.aim.2004.03.007), *Structure of the Malvenuto–Reutenauer Hopf algebra of permutations*


### Almost-Simplicial Operators and Simplicial Homology of Planar Binary Trees

`PaperLib.Combinatorics.PlanarBinaryTree.Simplicial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/Simplicial.lean) · 85 public theorems · 12 definitions · 944 lines

This module develops Frabetti's almost-simplicial structure on rooted planar binary trees `BinaryTree Unit` (Alessandra Frabetti, *Simplicial properties of the set of planar binary trees*, J. Algebraic Combin. 13 (2001), no. 1, 41--65) and its simplicial chain homology over an arbitrary commutative ring `R`:

- `BinaryTree.leafFace`, `BinaryTree.leafDegen`, `BinaryTree.extraDegen`: leaf-erasing face maps $d_i$, leaf-bifurcating degeneracy maps $s_j$, and the extra degeneracy $h(t) = \mathrm{nil} \triangle t$, with vertex-count laws on `BinaryTree.treesOfNumNodesEq`.
- `BinaryTree.leafFace_leafFace`, `BinaryTree.leafFace_leafDegen_lt`, `BinaryTree.leafFace_leafDegen_eq`, `BinaryTree.leafFace_leafDegen_succ`, `BinaryTree.leafFace_leafDegen_gt`, `BinaryTree.leafDegen_leafDegen`, `BinaryTree.leafDegen_diag_ne`, `BinaryTree.leafDegen_zero_diag_ne`: Frabetti's almost-simplicial identities and the systematic failure of the diagonal degeneracy law $s_j s_j \ne s_{j+1} s_j$.
- `BinaryTree.simplicialBoundary`, `BinaryTree.extraDegenLin`, `BinaryTree.treeHomogeneousSubmodule`, `BinaryTree.treeAugmentation`, `BinaryTree.treeUnitLin`: the alternating boundary $\partial$, extra-degeneracy homotopy $h$, homogeneous degree-`n` chain submodules, augmentation $\varepsilon$, and unit inclusion $\eta$ on `BinaryTree Unit →₀ R`.
- `BinaryTree.simplicialBoundary_comp_self`, `BinaryTree.simplicialBoundary_extraDegenLin_single_add`, `BinaryTree.simplicialBoundary_comp_extraDegenLin_add_unit_aug`, `BinaryTree.treeHomologyZeroEquiv`, `BinaryTree.totalSimplicialHomologyEquiv`: $\partial^2 = 0$, positive-degree acyclicity, the augmented contracting homotopy $\partial h + h \partial + \eta \varepsilon = \mathrm{id}$, and $H_0(\mathcal{T}; R) \simeq_R R$.

**Main declarations**

- `BinaryTree.leafFace`, `BinaryTree.leafDegen`, `BinaryTree.extraDegen`
- `BinaryTree.leafFace_leafFace`, `BinaryTree.leafDegen_leafDegen`, `BinaryTree.leafDegen_diag_ne`
- `BinaryTree.simplicialBoundary`, `BinaryTree.extraDegenLin`, `BinaryTree.treeHomogeneousSubmodule`, `BinaryTree.treeAugmentation`, `BinaryTree.treeUnitLin`
- `BinaryTree.treeCycleSubmodule`, `BinaryTree.treeBoundarySubmodule`, `BinaryTree.treeHomologyZeroEquiv`, `BinaryTree.totalSimplicialHomologyEquiv`

**Literature-linked results**

- *theorem, close match* — Proves the almost-simplicial face-degeneracy identities, square-zero differential law, contracting homotopy via extra degeneracy, and acyclicity in positive degrees. (85 declarations; Brouder & Frabetti 2003; Brouder & Frabetti 2001; Loday & Ronco 1998)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Brouder & Frabetti 2003](https://doi.org/10.1016/s0021-8693(03)00331-4), *QED Hopf algebras on planar binary trees*; [Brouder & Frabetti 2001](https://doi.org/10.1007/s100520100586), *Renormalization of QED with planar binary trees*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*


### Tamari Interval Factorization and Möbius Function Evaluation

`PaperLib.Combinatorics.PlanarBinaryTree.TamariMobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/TamariMobius.lean) · 62 public theorems · 11 definitions · 979 lines

This module develops the Björner–Wachs interval factorization and exact Möbius function evaluation for the Tamari lattice on planar binary trees `BinaryTree.treesOfNumNodesEq n`, using Pallo's bracket-vector realization `PalloVec n` and Weisner cancellation.

**Main declarations**

- `PalloVec.instLocallyFiniteOrder`, `BinaryTree.instLocallyFiniteOrderTreesOfNumNodesEq`: computable locally finite order instances on `PalloVec n` and `BinaryTree.treesOfNumNodesEq n`.
- `BinaryTree.toPalloVec_leftComb`, `BinaryTree.toPalloVec_rightComb`, `BinaryTree.leftComb_eq_top_treesOfNumNodesEq`, `BinaryTree.rightComb_eq_bot_treesOfNumNodesEq`: extremality of left and right combs in the Tamari lattice.
- `BinaryTree.tamariMu`, `BinaryTree.tamariMu_eq_mu_orderDual`, `BinaryTree.tamariMu_eq_palloMu`, `BinaryTree.intCast_tamariMu`: canonical integer Tamari Möbius function from the left comb to a planar binary tree in the order-dual (Björner–Wachs / Chapoton–Frabetti) orientation.
- `PalloVec.over`, `BinaryTree.toPalloVec_over`, `PalloVec.IciOverOrderIso`, `PalloVec.IccOverTopOrderIso`, `PalloVec.mu_over_top`, `BinaryTree.tamariIntervalOverOrderIso`, `BinaryTree.tamariMu_over`: Pallo-vector realization of over-grafting, Björner–Wachs interval factorization, and multiplicativity of `tamariMu`.
- `PalloVec.underCorolla`, `BinaryTree.toPalloVec_corolla_under`, `PalloVec.coatom`, `PalloVec.mu_underCorolla_top_eq_zero`, `PalloVec.mu_bot_top`, `BinaryTree.tamariMu_rightComb`, `BinaryTree.tamariMu_corolla_under`, `BinaryTree.tamariMu_node`, `BinaryTree.sum_tamariMu_treesOfNumNodesEq`: coatoms of `PalloVec`, vanishing on non-comb over-primes, exact evaluation on right combs, and zero-sum cancellation.

**Literature-linked results**

- *theorem, close match* — Proves comb extremality, Tamari interval product decompositions, and the exact {0, +1, -1}-valued Möbius function formula on the Tamari lattice. (62 declarations; Björner & Wachs 1997; Björner & Wachs 1996; Pallo 1986)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Björner & Wachs 1997](https://doi.org/10.1090/s0002-9947-97-01838-2), *Shellable nonpure complexes and posets. II*; [Björner & Wachs 1996](https://doi.org/10.1090/s0002-9947-96-01534-6), *Shellable Nonpure Complexes and Posets. I*; [Pallo 1986](https://doi.org/10.1093/comjnl/29.2.171), *Enumerating, Ranking and Unranking Binary Trees*


### Maximum-Splitting of Permutations, the Loday--Ronco Surjection, and Tree Fibers

`PaperLib.Combinatorics.PlanarBinaryTree.TreeFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/TreeFiber.lean) · 41 public theorems · 10 definitions · 738 lines

This module develops maximum-splitting of permutations (`Equiv.Perm.insertMaxAt`, `Equiv.Perm.removeMaxAt`, `Equiv.Perm.maxSplitEquiv`), the Loday--Ronco surjection `Equiv.Perm.permToTree` from permutations `Equiv.Perm (Fin n)` onto planar binary trees `BinaryTree Unit`, small-degree evaluations, and the permutation fibers `BinaryTree.treeFiber` with their shuffle-factorization bijections `BinaryTree.treeFiberNodeEquiv`, binomial cardinality recursion, and fiber partition of `Equiv.Perm (Fin n)` over `BinaryTree.treesOfNumNodesEq n`.

**Main declarations**

- `Equiv.Perm.insertMaxAt`, `Equiv.Perm.removeMaxAt`, `Equiv.Perm.maxSplitEquiv`: insertion and removal of the maximum element `Fin.last m` and unique decomposition into position, left/right block permutations, and a `(p, m - p)`-shuffle.
- `Equiv.Perm.permToTree`, `Equiv.Perm.numNodes_permToTree`, `Equiv.Perm.permToTree_surjective`: the recursive Loday--Ronco surjection from `Equiv.Perm (Fin n)` to planar binary trees.
- `BinaryTree.treeFiber`, `BinaryTree.treeFiberNodeEquiv`, `BinaryTree.card_treeFiber_node`, `BinaryTree.sum_treeFiber_node`, `BinaryTree.treesOfNumNodesEq_biUnion_treeFiber`, `BinaryTree.sum_treesOfNumNodesEq_treeFiber`: permutation fibers of trees, canonical product-with-shuffle equivalences, disjointness, binomial fiber counts, and degree-`n` fiber partitions.

**Literature-linked results**

- *theorem, exact match* — Proves shuffle-factorization bijections on tree fibers, binomial fiber-cardinality recurrences, surjectivity onto planar binary trees, and fiber partition identities. (41 declarations; Loday & Ronco 1998; Hivert, Novelli & Thibon 2005; Aguiar & Sottile 2006)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*; [Hivert, Novelli & Thibon 2005](https://doi.org/10.1016/j.tcs.2005.01.012), *The algebra of binary search trees*; [Aguiar & Sottile 2006](https://doi.org/10.1016/j.jalgebra.2005.06.021), *Structure of the Loday–Ronco Hopf algebra of trees*


### 0-1 Trees and Boolean-Catalan Numbers

`PaperLib.Combinatorics.PlanarBinaryTree.ZeroOneTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarBinaryTree/ZeroOneTree.lean) · 38 public theorems · 13 definitions · 1,109 lines

This module develops the combinatorics and generating-function theory of **0-1 planar binary trees** and the **Boolean-Catalan numbers** $a_n$ (OEIS A071356, shifted by 1). A 0-1 tree is a planar binary tree whose binary internal nodes (nodes with two non-leaf children) are labeled with a Boolean value `some b` (`b : Bool`), while internal nodes with at least one leaf child carry `none`.

**Main declarations**

- `BinaryTree.IsZeroOneTree`, `BinaryTree.ZeroOneTree`, `BinaryTree.numBinaryNodes`: predicate and subtype for 0-1 planar binary trees, computable decidability, and binary-node count.
- `BinaryTree.zeroOneTreesOfShape`, `BinaryTree.card_zeroOneTreesOfShape`: finite fiber of 0-1 trees over a fixed planar binary tree shape `s`, having cardinality `2 ^ s.numBinaryNodes`.
- `BinaryTree.zeroOneTreesOfNumNodesEq`, `BinaryTree.mem_zeroOneTreesOfNumNodesEq_iff`, `BinaryTree.zeroOneTreesOfNumNodesEq_card_succ`: recursive finite enumeration of 0-1 trees on `n` internal nodes and its quadratic convolution recurrence.
- `Nat.booleanCatalan`, `Nat.booleanCatalan_succ_succ`, `Nat.booleanCatalan_pos`: the Boolean-Catalan sequence $a_0 = 0$, $a_1 = 1$, $a_{n+2} = 2 a_{n+1} + 2 \sum_{i=2}^{n+1} a_{i-1} a_{n+2-i}$.
- `BinaryTree.card_zeroOneTreesOfNumNodesEq_succ`, `BinaryTree.card_zeroOneTreesOfNumNodesEq_of_pos`: exact enumeration showing that `(zeroOneTreesOfNumNodesEq n).card = Nat.booleanCatalan n` for all $n \ge 1$.
- `PowerSeries.booleanCatalanSeries`, `PowerSeries.booleanCatalanSeries_eq`, `PowerSeries.booleanCatalanSeriesQ`, `PowerSeries.booleanCatalanSeriesQ_sq_identity`, `PowerSeries.eq_booleanCatalanSeriesQ_of_functional_eq`: formal ordinary generating function $A(X) = X + 2 X A(X) + 2 X A(X)^2$ and its uniqueness over $\mathbb{Q}$.
- `Real.summable_booleanCatalan_real`, `Real.tsum_booleanCatalan_eq`: absolute convergence for $|z| < (\sqrt{2} - 1) / 2$ and the closed-form evaluation $\sum_{n=0}^{\infty} a_n z^n = (1 - 2 z - \sqrt{1 - 4 z - 4 z^2}) / (4 z)$.

**Literature-linked results**

- *theorem, close match* — Proves power-of-two shape-fiber enumeration, quadratic generating-series equations, and recurrence relations for 0-1 planar binary trees and Boolean-Catalan numbers. (38 declarations; Postnikov 2009; Loday & Ronco 1998)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*


