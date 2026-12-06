# Fuzzy

Area `PaperLib.Logic.Fuzzy` of DeepMind's PaperLib: 3 modules, 216 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HajekBLGodelProductLogic/HajekGodelDummett` | 88 | Hajek's BL-Algebras, Prime Filter Subdirect Representation, and Godel-Dummett Completeness |
| `HajekBLGodelProductLogic/HajekOrdinalSum` | 44 | Ordinal-Sum Closure of Hájek BL-Chains |
| `LukasiewiczMV/ResiduumChang` | 84 | Left-Continuous & Continuous Triangular Norms, Residua, MV-Algebras, and Chang's Theory |

### Hajek's BL-Algebras, Prime Filter Subdirect Representation, and Godel-Dummett Completeness

`PaperLib.Logic.Fuzzy.HajekBLGodelProductLogic.HajekGodelDummett` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Fuzzy/HajekBLGodelProductLogic/HajekGodelDummett.lean) · 88 public theorems · 36 definitions · 1,417 lines

This module formalizes three pillars of Basic Logic (`BL`) and Godel-Dummett logic (`GD`) in `Logic.EliasHajekSambin` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) (see companion `HajekOrdinalSum` for ordinal-sum closure of BL-chains):

1. `HajekBLAlgebra` as a divisible, prelinear, integral commutative bounded residuated lattice, subvarieties (`IsMVBL`, `IsGodelBL`, `IsProductBL`) bridged to `MVAlgebra` and `HeytingAlgebra`, and continuous t-norm algebras `TNormAlg T` with pairwise non-isomorphism of Lukasiewicz, Godel, and Product algebras.
2. Prime deductive filters, linearity of their quotient chains, prime filter separation, and the Birkhoff-Hajek subdirect representation theorem (`blAlgebra_subdirect_chains`).
3. Completeness of Godel-Dummett logic (`IntFormula.GDProvable`) over `[0, 1]_G`.

**Public declarations** (extracted from source; the module docstring lists none)

`HajekBLAlgebra`, `neg`, `neg_def`, `neg_apply`, `le_one`, `le_himp_iff`, `himp_eq_top_iff`, `himp_self`, `top_himp`, `himp_top`, `bot_himp`, `neg_bot`, `neg_top`, `mul_le_left`, `mul_le_right`, `mul_le_inf`, `mul_bot`, `himp_himp_eq_mul_himp`, `himp_himp_comm`, `le_neg_neg`, `himp_inf`, `sup_himp`, `mul_sup`, `sup_mul`, `inf_sup_left`, `sup_pow_eq_top_of_sup_eq_top`, `hajekBLAlgebra_iff_commResiduatedLattice`, `HajekBLAlgebra.ofCommResiduatedLattice`, `HajekBLHom`, `id`, `ext`, `map_bot`, `map_top`, `map_inf`, `map_sup`, `map_mul`, `map_himp`, `map_neg`, `id_apply`, `comp` …

**Literature-linked results**

- *theorem, exact match* — Linearity of prime filter quotients, prime filter separation, Birkhoff-Hájek subdirect representation of BL-algebras into BL-chains, and pairwise non-isomorphism of standard Łukasiewicz, Gödel, and Product t-norm algebras. (6 declarations; Galatos, Jipsen, Kowalski & Ono 2007)
- *theorem, close match* — Completeness of Gödel-Dummett logic over linear Heyting algebras and the standard Gödel unit interval [0, 1]_G. (4 declarations; Dummett 1959)

**Sources**: Birkhoff 1940, *Lattice Theory*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Esteva & Godo 2001](https://doi.org/10.1016/s0165-0114(01)00098-7), *Monoidal t-norm based logic—towards a logic for left-continuous t-norms*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Dummett 1959](https://doi.org/10.2307/2964753), *A propositional calculus with denumerable matrix*


### Ordinal-Sum Closure of Hájek BL-Chains

`PaperLib.Logic.Fuzzy.HajekBLGodelProductLogic.HajekOrdinalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Fuzzy/HajekBLGodelProductLogic/HajekOrdinalSum.lean) · 44 public theorems · 14 definitions · 863 lines

This module develops ordinal-sum closure for linearly ordered Hájek BL-algebras (`Logic.EliasHajekSambin.HajekBLAlgebra`) inside `namespace PaperLib.Logic.Fuzzy`, constructing arbitrary `LinearOrder I`-indexed ordinal sums `PaperLib.Logic.Fuzzy.OrdinalSumChain`, bridging the binary case to the glued ordinal sum `OrdinalSum L₁ L₂`, and proving non-closure when the lower summand is not linearly ordered.

**Main definitions**

- `PaperLib.Logic.Fuzzy.OrdinalSumChain`: ordinal sum of a linearly ordered family of BL-chains `(L i)_{i ∈ I}`, formed by removing top elements from each component and adjoining a global top element.
- `PaperLib.Logic.Fuzzy.OrdinalSumChain.le`, `PaperLib.Logic.Fuzzy.OrdinalSumChain.instLinearOrder`, `PaperLib.Logic.Fuzzy.OrdinalSumChain.instBoundedOrder`, `PaperLib.Logic.Fuzzy.OrdinalSumChain.instNontrivial`: linear order, bounded order, and nontriviality instances on `OrdinalSumChain L`.
- `PaperLib.Logic.Fuzzy.OrdinalSumChain.mul`, `PaperLib.Logic.Fuzzy.OrdinalSumChain.himp`, `PaperLib.Logic.Fuzzy.OrdinalSumChain.instHajekBLAlgebra`: monoid multiplication, residual implication, and `HajekBLAlgebra` structure on `OrdinalSumChain L`.
- `PaperLib.Logic.Fuzzy.OrdinalSumChain.embBot`: canonical bottom-component BL-homomorphism `L ⊥ → OrdinalSumChain L`.
- `PaperLib.Logic.Fuzzy.boolSumFamily`, `PaperLib.Logic.Fuzzy.boolSumChainOfFalse`, `PaperLib.Logic.Fuzzy.boolSumChainOfTrue`, `PaperLib.Logic.Fuzzy.ordinalSumChainBoolOrderIso`, `PaperLib.Logic.Fuzzy.ordinalSumHajekBLAlgebra`, `PaperLib.Logic.Fuzzy.ordinalSumChainBoolEquiv`: canonical `Bool`-indexed family, component embeddings, order isomorphism, and BL-algebra equivalence identifying `OrdinalSumChain (boolSumFamily L₁ L₂)` with the glued ordinal sum `OrdinalSum L₁ L₂`.

**Main results**

- `PaperLib.Logic.Fuzzy.OrdinalSumChain.mul_comm'`, `PaperLib.Logic.Fuzzy.OrdinalSumChain.mul_assoc'`, `PaperLib.Logic.Fuzzy.OrdinalSumChain.mul_le_iff_le_himp'`: commutativity, associativity, and residuation adjunction on `OrdinalSumChain L`.
- `PaperLib.Logic.Fuzzy.OrdinalSumChain.embBot_injective`: injectivity of the canonical bottom-component embedding `embBot L`.
- `PaperLib.Logic.Fuzzy.not_exists_hajekBLAlgebra_ordinalSum_of_not_total_chain`, `PaperLib.Logic.Fuzzy.not_exists_hajekBLAlgebra_ordinalSum_bool_prod_bool`: non-closure obstruction showing that `OrdinalSum L₁ L₂` admits no compatible `HajekBLAlgebra` when `L₁` is not total and `L₂` is a nontrivial chain (instantiated at `(Bool × Bool) ⊕ Bool`).

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Left-Continuous & Continuous Triangular Norms, Residua, MV-Algebras, and Chang's Theory

`PaperLib.Logic.Fuzzy.LukasiewiczMV.ResiduumChang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Fuzzy/LukasiewiczMV/ResiduumChang.lean) · 84 public theorems · 10 definitions · 1,189 lines

Developed under standard Lean axioms across three parts (companion blueprint):

1. Left-continuous & jointly continuous triangular norms (`IsLeftContinuousTNorm`, `PaperLib.ContinuousTNorm`), Galois adjunction equivalence with `TNorm.IsResiduated`, uniqueness of residua, prelinearity via `TNorm.IsResiduated.resid_max_resid`, divisibility via `TNorm.min_eq_mul_resid`, closed forms for `lukasiewicz`, `godel`, `product`, and negative witnesses for `drastic` via `TNorm.not_isResiduated_drastic`.
2. Chang's MV-algebras (`_root_.MVAlgebra`), standard `[0, 1]` bridge to `PaperLib.ContinuousTNorm.lukasiewicz` directly on `MVAlgebra.instMVAlgebraIcc (1 : ℝ)`, order/lattice laws, quotient MV-algebras `(MVAlgebra.idealOrderIsoPseudoMVIdeal A I).Quotient` equipped with commutative `_root_.MVAlgebra` via `PseudoMVAlgebra.toMVAlgebraOfAddComm`, prime quotient chain characterization on `@PseudoMVAlgebra.IsPseudoMVChain`, prime ideal separation via `PseudoMVIdeal.exists_isPrime_le_and_notMem`, Chang's Subdirect Representation via `MVAlgebra.isRepresentablePseudoMV` and `PseudoMVAlgebra.primeNormalQuotientPi`, and chain witnesses on `Bool` (via `BooleanAlgebra.toMVAlgebra`), `unitInterval`, and `Bool × Bool`.
3. Wajsberg's Łukasiewicz propositional calculus (`LukasiewiczFormula`, `LukasiewiczProv`), soundness, `LindenbaumMV`, and Chang completeness equivalence `lukasiewiczProv_tfae`.

**Main definitions**

- `PaperLib.Logic.GodelFuzzyQE.IsLeftContinuousTNorm`, `PaperLib.Logic.GodelFuzzyQE.mvIdealQuotientMVAlgebra`, `PaperLib.Logic.GodelFuzzyQE.LukasiewiczFormula`, `PaperLib.Logic.GodelFuzzyQE.LukasiewiczProv`, `PaperLib.Logic.GodelFuzzyQE.LindenbaumMV`.

**Main results**

- `PaperLib.Logic.GodelFuzzyQE.isLeftContinuousTNorm_iff_isResiduated`, `PaperLib.Logic.GodelFuzzyQE.residuum_unique`, `PaperLib.Logic.GodelFuzzyQE.ContinuousTNorm.isLeftContinuous`, `PaperLib.Logic.GodelFuzzyQE.not_isLeftContinuous_drastic`, `PaperLib.Logic.GodelFuzzyQE.not_continuous_drastic`.
- `PaperLib.Logic.GodelFuzzyQE.mvAlgebra_changSubdirect_linearChains`, `PaperLib.Logic.GodelFuzzyQE.lukasiewiczProv_sound`, `PaperLib.Logic.GodelFuzzyQE.lukasiewiczProv_tfae`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of left-continuity and residuation for t-norms on [0, 1], prelinearity, divisibility of continuous t-norms, closed-form residua for Łukasiewicz/Gödel/Product t-norms, and non-residuation of the drastic t-norm. (9 declarations; Klement, Mesiar & Pap 2000; Esteva & Godo 2001)
- *theorem, exact match* — Chang's subdirect representation theorem embedding every MV-algebra into a product of linearly ordered MV-chains. (3 declarations; Chang 1958)
- *theorem, close match* — Algebraic and MV-chain completeness of Wajsberg's Łukasiewicz propositional calculus. (3 declarations; Chang 1959; Chang 1958)

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Cignoli & Mundici 1997](https://doi.org/10.1023/a:1004991931741), *An Elementary Proof of Chang's Completeness Theorem for the Infinite-Valued Calculus of Łukasiewicz*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Esteva & Godo 2001](https://doi.org/10.1016/s0165-0114(01)00098-7), *Monoidal t-norm based logic—towards a logic for left-continuous t-norms*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Chang 1959](https://doi.org/10.2307/1993423), *A New Proof of the Completeness of the Lukasiewicz Axioms*


