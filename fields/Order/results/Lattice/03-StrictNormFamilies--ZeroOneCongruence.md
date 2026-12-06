# Lattice — StrictNormFamilies – ZeroOneCongruence

Area `PaperLib.Order.Lattice` of DeepMind's PaperLib: 172 modules, 10,848 public theorems, 2,327 definitions. This file is part 3 of 3 (23 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StrictNormFamilies` | 71 | Classical Parametric Families of Strict Triangular Norms |
| `StrictTriangularNorm` | 83 | Strict Triangular Norms, Pseudo-Inverses, and Continuous Additive Generators |
| `SubdirectProduct` | 85 | Subdirect Products of Lattices, Direct Decompositions, and Finite Poset Chain Height |
| `SubordinationAlgebra` | 52 | Proto-Subordination Algebras and Slanted Algebras |
| `TetravalentModalAlgebra` | 35 | Tetravalent Modal Algebras and the Generating Four-Element Algebra $\mathfrak{M}_{4m}$ |
| `Tolerance` | 58 | Lattice Tolerances and Ordered Tolerances |
| `Trellis/Basic` | 104 | Trellises, Pseudo-Ordered Sets, and Modular Trellises |
| `Trellis/InteriorOperator` | 43 | Interior Operators and Subtrellis T-Norm Extensions on Bounded Trellises |
| `Trellis/SpecialElements` | 153 | Transitive, Associative, and Distributive Elements in Trellises |
| `Trellis/Subsets` | 71 | Special Subsets, Sublattice Structure, and Finite Suprema in Trellises |
| `Trellis/TNorm` | 70 | Triangular Norms on Bounded Psosets and Trellises |
| `TriangularNorm` | 66 | Triangular Norms, Triangular Conorms, and De Morgan Duality |
| `TriangularNormDuality` | 67 | Canonical Triangular Norms, Conorms, and Pointwise Dominance Hierarchy |
| `TriangularNormPower` | 62 | Iterated Triangular Norms, Zero Divisors, and the Hamacher Product |
| `Uninorm/Defs` | 197 | Uninorms, Triangular Norms, Triangular Conorms, and Incomparability Sets on Bounded Lattices |
| `Uninorm/Operators` | 43 | Join-Preserving Closure, Meet-Preserving Interior Operators, and Partition Associativity |
| `Uninorm/OrdinalSum` | 24 | Ordinal-Sum Extensions and Saminger's Characterization Theorem on Bounded Lattices |
| `WeaklyOrthomodular/Basic` | 51 | Weakly Orthomodular and Dually Weakly Orthomodular Lattices |
| `WeaklyOrthomodular/LeftResiduatedGroupoid` | 39 | Left Residuated l-Groupoids |
| `WeaklyOrthomodular/OrthomodularBridge` | 6 | Orthomodular Lattice Bridges to Weakly Orthomodular Lattices and Left Residuated l-Groupoids |
| `WithBotTop` | 71 | Bounded Extensions via `WithBotTop`: Duality, Filters, Ideals, and $01$-Congruences |
| `ZeroDistributive` | 73 | Zero-Distributive Lattices and Disjointness Polars |
| `ZeroOneCongruence` | 58 | Lattice Congruences, Chain Joins, Zero-One Congruences, and Simple Lattices |

### Classical Parametric Families of Strict Triangular Norms

`PaperLib.Order.Lattice.StrictNormFamilies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/StrictNormFamilies.lean) · 71 public theorems · 10 definitions · 1,068 lines

This module develops the five classical one-parameter families of strict triangular norms and their continuous strict additive generators on $[0, 1]$, together with the explicit inverse formulas for the product generator. All results in this module are proved unconditionally under standard Lean axioms.

**Main definitions**

- `TNorm.schweizerSklarGenerator`, `TNorm.schweizerSklar`: the Schweizer--Sklar additive generator and strict triangular norm for $\gamma < 0$.
- `TNorm.hamacherParamGenerator`, `TNorm.hamacherParam`: the parametric Hamacher additive generator and strict triangular norm for $\gamma > 0$.
- `TNorm.frankGenerator`, `TNorm.frank`: the Frank additive generator and strict triangular norm for $\gamma > 0$ with $\gamma \ne 1$.
- `TNorm.dombiGenerator`, `TNorm.dombi`: the Dombi additive generator and strict triangular norm for $\gamma > 0$.
- `TNorm.aczelAlsinaGenerator`: the Aczél--Alsina strict additive generator for $\gamma > 0$.

**Main results**

- `TNorm.coe_strictGenInv_productGenerator_of_ne_top`, `TNorm.coe_dualStrictGenInv_productGenerator_of_ne_top`, `TNorm.coe_strictGenInv_productGenerator_ofReal`, `TNorm.coe_dualStrictGenInv_productGenerator_ofReal`: explicit exponential inverses of the product additive generator $\tau_{\mathrm{P}}(x) = -\ln x$ and its dual generator.
- `TNorm.isStrictGenerator_schweizerSklarGenerator`, `TNorm.isStrict_schweizerSklar`, `TNorm.isAdditiveGenerator_schweizerSklar`, `TNorm.coe_strictGenInv_schweizerSklarGenerator_ofReal`, `TNorm.coe_schweizerSklar_of_pos`: strictness, explicit inverse formulas, and closed-form binary evaluation for the Schweizer--Sklar family ($\gamma < 0$).
- `TNorm.isStrictGenerator_hamacherParamGenerator`, `TNorm.isStrict_hamacherParam`, `TNorm.isAdditiveGenerator_hamacherParam`, `TNorm.coe_strictGenInv_hamacherParamGenerator_ofReal`, `TNorm.coe_hamacherParam_of_pos`, `TNorm.hamacherParam_one`: strictness, explicit inverses, binary evaluation, and coincidence with `TNorm.product` at $\gamma = 1$ for the parametric Hamacher family ($\gamma > 0$).
- `TNorm.isStrictGenerator_frankGenerator`, `TNorm.isStrict_frank`, `TNorm.isAdditiveGenerator_frank`, `TNorm.coe_strictGenInv_frankGenerator_ofReal`, `TNorm.coe_frank_of_pos`: strictness, base-$\gamma$ logarithmic inverses, and closed-form binary evaluation for the Frank family ($\gamma > 0$, $\gamma \ne 1$).
- `TNorm.isStrictGenerator_dombiGenerator`, `TNorm.isStrict_dombi`, `TNorm.isAdditiveGenerator_dombi`, `TNorm.coe_strictGenInv_dombiGenerator_ofReal`, `TNorm.coe_dombi_of_pos`, `TNorm.dombi_one`, `TNorm.isStrict_hamacher`: strictness, explicit inverses, binary evaluation, and coincidence with `TNorm.hamacher` at $\gamma = 1$ for the Dombi family ($\gamma > 0$).
- `TNorm.isStrictGenerator_aczelAlsinaGenerator`, `TNorm.aczelAlsina_eq_ofStrictGenerator`, `TNorm.isStrict_aczelAlsina`, `TNorm.isAdditiveGenerator_aczelAlsina`, `TNorm.coe_strictGenInv_aczelAlsinaGenerator_ofReal`, `TNorm.coe_aczelAlsina_of_pos`: strict additive generator representation, explicit inverses, and strictness for `TNorm.aczelAlsina` ($\gamma > 0$).

**Literature-linked results**

- *theorem, exact match* — Schweizer–Sklar family of strict triangular norms and additive generators. (2 declarations; Schweizer & Sklar 1983; Klement, Mesiar & Pap 2000)
- *theorem, exact match* — Strictness and additive-generator verification for the Schweizer–Sklar t-norm family. (3 declarations; Schweizer & Sklar 1983; Klement, Mesiar & Pap 2000)
- *theorem, exact match* — Hamacher parametric family of strict triangular norms and additive generators. (2 declarations; Klement, Mesiar & Pap 2000; Alsina, Frank & Schweizer 2006)
- *theorem, exact match* — Strictness and additive-generator verification for the Hamacher t-norm family. (4 declarations; Klement, Mesiar & Pap 2000; Alsina, Frank & Schweizer 2006)
- *theorem, exact match* — Frank parametric family of strict triangular norms and additive generators. (2 declarations; Frank 1979; Klement, Mesiar & Pap 2000)
- *theorem, exact match* — Strictness and additive-generator verification for the Frank t-norm family. (3 declarations; Frank 1979; Klement, Mesiar & Pap 2000)
- *theorem, exact match* — Dombi parametric family of strict triangular norms and additive generators. (2 declarations; Dombi 1982; Klement, Mesiar & Pap 2000)
- *theorem, exact match* — Strictness and additive-generator verification for the Dombi t-norm family. (3 declarations; Dombi 1982; Klement, Mesiar & Pap 2000)
- … 2 more in `data/results.jsonl.gz`

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Schweizer & Sklar 1983](https://openalex.org/W1485625483), *Probabilistic Metric Spaces*; [Frank 1979](https://doi.org/10.1007/bf02189866), *On the simultaneous associativity of F(x, y) and x+y−F(x, y)*; [Dombi 1982](https://doi.org/10.1016/0165-0114(82)90005-7), *A general class of fuzzy operators, the DeMorgan class of fuzzy operators and fuzziness measures induced by fuzzy operators*; [Aczél & Alsina 1982](https://doi.org/10.1007/bf02189626), *Characterizations of some classes of quasilinear functions with applications to triangular norms and to synthesizing judgements*


### Strict Triangular Norms, Pseudo-Inverses, and Continuous Additive Generators

`PaperLib.Order.Lattice.StrictTriangularNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/StrictTriangularNorm.lean) · 83 public theorems · 15 definitions · 1,299 lines

Flags: 2 formalization caveats

This module develops the textbook theory of strict triangular norms, extended-real pseudo-inverses, and continuous additive generators on the real unit interval $[0, 1]$, following Klement, Mesiar, and Pap (*Triangular Norms*, Kluwer, 2000) and the representation theorem of Aczél (1949) and Ling (1965).

**Main declarations**

- `SNorm.nary`, `SNorm.nary_eq_symm_toTNorm_nary`, `TNorm.toSNorm_nary`: the $n$-ary extension $S^{(n)} : [0, 1]^n \to [0, 1]$ of a triangular conorm and its De Morgan duality with `TNorm.nary`.
- `Order.pseudoInverse`, `Order.unitPseudoInverse`, `Order.pseudoInverse_eq_unitPseudoInverse`: pseudo-inverses on extended-real closed intervals and on $[0, 1] \to [0, \infty]$, together with their coincidence for strictly decreasing maps on $[0, 1]$.
- `TNorm.IsAdditiveGenerator`, `TNorm.IsStrictlyMonotone`, `TNorm.IsStrict`, `TNorm.IsStrictGenerator`, `TNorm.strictGenInv`, `TNorm.dualStrictGen`, `TNorm.dualStrictGenInv`: additive generators, strict monotonicity, strict t-norms, continuous strict generators, their inverses, and dual generators for the dual t-conorm.
- `TNorm.ofStrictGenerator`, `TNorm.nary_eq_of_isAdditiveGenerator`, `SNorm.nary_toSNorm_eq_of_isAdditiveGenerator`: constructing a strict t-norm from a strict generator and closed-form $n$-ary generator formulas for $T^{(n)}$ and $S^{(n)}$.
- `TNorm.IsStrict.exists_isStrictGenerator`, `TNorm.isStrict_iff_exists_continuous_additiveGenerator`, `TNorm.isStrict_iff_exists_isStrictGenerator`, `TNorm.exists_strict_tNorm_iff`: the Aczél--Ling / Klement--Mesiar--Pap characterization of strict triangular norms by continuous additive generators with $\tau(0) = \infty$.
- `TNorm.IsStrictGenerator.unique_scaling`, `TNorm.strictGenInv_mul_eq_of_isAdditiveGenerator`, `TNorm.dualStrictGenInv_mul_eq_of_isAdditiveGenerator`: uniqueness of strict additive generators up to a positive real scalar factor and generator-invariance of scalar rescaling.
- `TNorm.productGenerator`, `TNorm.isStrictGenerator_productGenerator`, `TNorm.isAdditiveGenerator_product`, `TNorm.isStrict_product`, `TNorm.not_isStrict_godel`, `TNorm.not_isStrict_lukasiewicz`: the logarithmic generator $-\ln x$ of the product t-norm and non-strictness of the Gödel and Łukasiewicz t-norms.

**Literature-linked results**

- *theorem, exact match* — Pseudo-inverses, additive generators, strict t-norms, strict generator construction, and the product generator −ln x. (10 declarations; Klement, Mesiar & Pap 2000; Alsina, Frank & Schweizer 2006)
- *theorem, exact match* — Aczél's representation theorem: a t-norm is strict iff it admits a continuous strict additive generator, unique up to positive scalar multiplication. (7 declarations; Aczél 1948; Klement, Mesiar & Pap 2000; Alsina, Frank & Schweizer 2006)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Schweizer & Sklar 1983](https://openalex.org/W1485625483), *Probabilistic Metric Spaces*; [Aczél 1948](https://doi.org/10.24033/bsmf.1396), *Sur les opérations définies pour nombres réels*


### Subdirect Products of Lattices, Direct Decompositions, and Finite Poset Chain Height

`PaperLib.Order.Lattice.SubdirectProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/SubdirectProduct.lean) · 85 public theorems · 18 definitions · 1,110 lines

Flags: 1 formalization caveat

This module develops textbook structural theory for binary and indexed subdirect products and direct-product decompositions of lattices following S. Burris and H. P. Sankappanavar, *A Course in Universal Algebra*, Graduate Texts in Mathematics, vol. 78, Springer, 1981 (Theorem II.7.5 and Lemma II.8.2), together with the maximum chain cardinality `Order.chainHeight` of finite preorders and partial orders, its product and indexed $\Pi$-type formulas, and the exact chain height of the equivalence-relation lattice `Setoid X` on a nonempty finite set.

**Main definitions**

- `Sublattice.IsSubdirectProduct`, `Sublattice.IsIndexedSubdirectProduct`, `Sublattice.diag`: binary and indexed subdirect products of lattices and the diagonal sublattice.
- `LatticeHom.prod`, `LatticeHom.pi`, `LatticeHom.orderIsoRange`, `LatticeHom.IsBinarySubdirectEmbedding`, `LatticeHom.IsSubdirectEmbedding`, `LatticeHom.diag`: product homomorphisms, order isomorphisms onto ranges of injective lattice homomorphisms, and binary/indexed subdirect embeddings.
- `LatticeHom.orderIsoProdOfSurjective`, `LatticeHom.orderIsoProdOfKer`: direct-product decomposition order isomorphisms (Burris and Sankappanavar, Theorem II.7.5).
- `Order.chainHeight`: maximum cardinality of a finite `(· ≤ ·)`-chain in a finite preorder.

**Main results**

- `Sublattice.isSubdirectProduct_iff_forall_exists`, `Sublattice.isSubdirectProduct_iff_surjective`, `Sublattice.isSubdirectProduct_diag`, `Sublattice.isIndexedSubdirectProduct_iff_forall_exists`, `Sublattice.isIndexedSubdirectProduct_iff_surjective`: coordinate-surjectivity characterizations of binary and indexed subdirect products.
- `LatticeHom.le_iff_of_injective`, `LatticeHom.strictMono_of_injective`, `LatticeHom.isBinarySubdirectEmbedding_prod_of_surjective`, `LatticeHom.isBinarySubdirectEmbedding_prod_of_ker_inf_eq_bot`, `LatticeHom.isBinarySubdirectEmbedding_prod_iff`, `LatticeHom.isSubdirectEmbedding_pi_of_surjective`, `LatticeHom.isSubdirectEmbedding_pi_of_iInf_ker_eq_bot`, `LatticeHom.isSubdirectEmbedding_pi_iff`: order-reflection properties and kernel-separation subdirect embedding criteria (Burris and Sankappanavar, Lemma II.8.2).
- `Order.exists_finset_isChain_card_eq_chainHeight`, `Order.exists_ltSeries_length_add_one_eq_chainHeight`, `Order.length_add_one_le_chainHeight`, `Order.krullDim_eq_chainHeight_sub_one`, `Order.coe_chainHeight_eq_krullDim_add_one`, `Order.chainHeight_le_of_strictMono`, `OrderEmbedding.chainHeight_le`, `LatticeHom.chainHeight_le_of_injective`, `OrderIso.chainHeight_eq`, `Order.chainHeight_prod`, `Order.chainHeight_pi_eq_sum_sub_one_add_one`, `Order.chainHeight_pi`: attainment, equivalence with `LTSeries` and `Order.krullDim`, monotonicity under strict embeddings and injective lattice homomorphisms, and binary/indexed Cartesian product formulas.
- `Setoid.chainHeight_eq_natCard`, `Sublattice.isSubdirectProduct_diag_bool_and_ne_top`, `Sublattice.not_isSubdirectProduct_bot_bool`, `Setoid.chainHeight_fin_three`, `Order.chainHeight_bool_prod_bool`, `Setoid.chainHeight_empty`: exact height `|X|` of the equivalence lattice `Setoid X` for nonempty finite `X`, and concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Binary and indexed subdirect products and subdirect embeddings of lattices. (4 declarations; Burris & Sankappanavar 1981; Birkhoff 1944)
- *theorem, exact match* — Kernel-intersection criterion for binary and indexed subdirect embeddings and direct-product decompositions of lattices. (6 declarations; Burris & Sankappanavar 1981; Birkhoff 1944)
- *theorem, exact match* — Maximum cardinality of a chain in a finite preorder or partial order. (1 declaration; Stanley 2012; Grätzer 2011; Davey & Priestley 2002)
- *theorem, exact match* — Product and indexed-product chain-height formulas and exact chain height |X| of the partition lattice Setoid X on a nonempty finite set. (4 declarations; Stanley 2012; Grätzer 2011)

**Sources**: [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Birkhoff 1944](https://doi.org/10.1090/s0002-9904-1944-08235-9), *Subdirect unions in universal algebra*


### Proto-Subordination Algebras and Slanted Algebras

`PaperLib.Order.Lattice.SubordinationAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/SubordinationAlgebra.lean) · 52 public theorems · 34 definitions · 560 lines

This module develops the general theory of proto-subordination relations on partially ordered sets and lattices together with their associated slanted algebras on canonical extensions (cf. Bezhanishvili–Bezhanishvili–Sourabh–Venema 2017, Celani 2020, and De Domenico et al. 2021).

**Main declarations**

- `Order.SubordinationRel`, `Order.subordImage`, `Order.subordPreimage`, `Order.subordSetImage`, `Order.subordSetPreimage`: direct and inverse images of elements and subsets under a binary subordination relation `r : A → A → Prop`.
- `Order.SubordSI`, `Order.SubordWO`, `Order.SubordBot`, `Order.SubordTop`, `Order.SubordAnd`, `Order.SubordOr`, `Order.SubordDD`, `Order.SubordUD`, `Order.SubordDense`, `Order.SubordTrans`, `Order.SubordCut`, `Order.SubordAntitone`, `Order.SubordS9Forward`, `Order.SubordS9Backward`, `Order.SubordS9`, `Order.SubordSL1`, `Order.SubordSL2`, `Order.SubordSL2Dual`, `Order.IsSubordinationAlgebra`: relational properties of proto-subordination algebras and their lattice equivalences (`Order.subordUD_iff_subordOr`, `Order.subordDD_iff_subordAnd`).
- `Order.SlantedAlgebra`, `Order.SlantedAlgebra.IsTense`, `Order.SlantedAlgebra.IsMonotone`, `Order.SlantedAlgebra.IsRegular`, `Order.SlantedAlgebra.IsNormal`, `Order.SlantedAlgebra.diamondSigma`, `Order.SlantedAlgebra.boxPi`: slanted algebras on a poset `A` with values in a canonical extension `e : A →o L` and their `σ`/`π` canonical extensions.
- `Order.subordDiamond`, `Order.subordBox`, `Order.subordSlantedAlgebra`: slanted modal operators induced by a subordination relation, together with their fundamental compactness characterizations (`Order.subordDiamond_le_emb_iff`, `Order.emb_le_subordBox_iff`, `Order.subordDiamond_sigmaExt_eq`, `Order.subordBox_piExt_eq`).

**Literature-linked results**

- *theorem, close match* — Subordination relations and standard subordination axioms on posets and lattices. (14 declarations; Bezhanishvili, Bezhanishvili, Sourabh & Venema 2016; Celani 2022)
- *theorem, close match* — Slanted modal algebras and induced σ/π-extension operators on canonical extensions of subordination algebras. (6 declarations; Gehrke & Harding 2001; Gehrke & Jónsson 2004; Celani 2022)
- *theorem, close match* — Equivalence of directedness with join/meet axioms and coincidence of subordination-induced operators with σ/π canonical extensions. (6 declarations; Gehrke & Harding 2001; Celani 2022)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Bezhanishvili, Bezhanishvili, Sourabh & Venema 2016](https://doi.org/10.1007/s10485-016-9434-2), *Irreducible Equivalence Relations, Gleason Spaces, and de Vries Duality*; [Celani 2022](https://doi.org/10.1007/s11083-021-09580-5), *Subordinations on Bounded Distributive Lattices*; [Gehrke & Harding 2001](https://doi.org/10.1006/jabr.2000.8622), *Bounded Lattice Expansions*; [Gehrke & Jónsson 2004](https://doi.org/10.7146/math.scand.a-14428), *Bounded distributive lattice expansions*


### Tetravalent Modal Algebras and the Generating Four-Element Algebra $\mathfrak{M}_{4m}$

`PaperLib.Order.Lattice.TetravalentModalAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/TetravalentModalAlgebra.lean) · 35 public theorems · 8 definitions · 600 lines

This module formalizes Monteiro's variety of **tetravalent modal algebras** (**TMA**), their equational arithmetic, structure-preserving homomorphisms (`TetravalentModalHom`), the four-element generating algebra $\mathfrak{M}_{4m}$ supported on `BelnapFour`, the canonical Boolean-algebra embedding, and Monteiro–Loureiro's prime-filter representation theorem showing that $\mathfrak{M}_{4m}$ generates the variety of all tetravalent modal algebras.

**Main definitions**

- `TetravalentModalAlgebra`: typeclass extending `InvolutionLattice.DeMorganAlgebra` by an epistemic modal operator `box : A → A` satisfying $\square a \wedge \neg a = 0$ and $\neg\square a \wedge a = \neg a \wedge a$.
- `TetravalentModalHom`: bundled homomorphisms of tetravalent modal algebras preserving `⊥`, `⊤`, `⊓`, `⊔`, `InvolutionLattice.inv`, and `TetravalentModalAlgebra.box`, with `id` and `comp`.
- `BelnapFour.box`, `BelnapFour.instTetravalentModalAlgebra`: the four-element tetravalent modal algebra $\mathfrak{M}_{4m}$ on `BelnapFour`.
- `BooleanAlgebra.toTetravalentModalAlgebra`: canonical tetravalent modal algebra on any `BooleanAlgebra` with $\square = \mathrm{id}$.
- `TetravalentModalAlgebra.primePairFun`, `TetravalentModalAlgebra.primeFilterHom`: evaluation homomorphism into `BelnapFour` ($\mathfrak{M}_{4m}$) induced by a prime ideal–filter partition.

**Main results**

- `TetravalentModalAlgebra.inv_box_sup_self`, `TetravalentModalAlgebra.box_sup_inv`, `TetravalentModalAlgebra.box_sup_inv_box`, `TetravalentModalAlgebra.box_inf_inv_box`, `TetravalentModalAlgebra.box_le`, `TetravalentModalAlgebra.box_top`, `TetravalentModalAlgebra.box_bot`, `TetravalentModalAlgebra.box_mono`, `TetravalentModalAlgebra.box_box`, `TetravalentModalAlgebra.box_inf`, `TetravalentModalAlgebra.box_sup_box`, `TetravalentModalAlgebra.box_inv_box`, `TetravalentModalAlgebra.self_inf_box_inv`, `TetravalentModalAlgebra.box_box_inf_box`, `TetravalentModalAlgebra.box_box_sup_box`: fundamental algebraic identities of tetravalent modal algebras.
- `TetravalentModalAlgebra.le_sup_box_of_le_sup_of_inf_inv_le`: the disjunction-box splitting inequality $x \le y \vee z \land x \wedge \neg z \le y \implies x \le y \vee \square z$.
- `TetravalentModalAlgebra.exists_hom_belnapFour_separating`, `TetravalentModalAlgebra.le_iff_forall_hom_belnapFour`, `TetravalentModalAlgebra.eq_iff_forall_hom_belnapFour`: prime-filter representation into `BelnapFour` ($\mathfrak{M}_{4m}$) proving that $\mathfrak{M}_{4m}$ generates the variety of tetravalent modal algebras.

**Literature-linked results**

- *theorem, exact match* — Tetravalent modal algebras (De Morgan algebras expanded with □a ∧ ¬a = 0 and ¬□a ∧ a = ¬a ∧ a), homomorphisms, the four-element generator, and prime-filter homomorphisms. (5 declarations; Font & Rius 2000; Loureiro 1983)
- *theorem, exact match* — Prime-filter separation and representation theorem: the four-element tetravalent modal algebra generates the variety of all tetravalent modal algebras. (3 declarations; Font & Rius 2000; Loureiro 1983)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Font & Rius 2000](https://doi.org/10.2307/2586552), *An abstract algebraic logic approach to tetravalent modal logics*; [Loureiro 1983](https://doi.org/10.1305/ndjfl/1093870382), *Prime spectrum of a tetravalent modal algebra*


### Lattice Tolerances and Ordered Tolerances

`PaperLib.Order.Lattice.Tolerance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/Tolerance.lean) · 58 public theorems · 13 definitions · 691 lines

This module develops the theory of tolerance relations on lattices and their bijective correspondence with ordered tolerances on comparable pairs:

- `PaperLib.Order.Lattice.BinaryRel`, `PaperLib.Order.Lattice.BinaryRel.ext`: type of binary relations on a carrier type and its pointwise extensionality lemma.
- `Order.LatticeTolerance`: reflexive, symmetric binary relations on a lattice `L` compatible with both `⊔` and `⊓`, equipped with `CoeFun`, `@[ext]` extensionality, comparable-pair relations `Order.LatticeTolerance.tolLe` (`x ≤_ξ y`) and `Order.LatticeTolerance.tolGe` (`x ≥_ξ y`), embeddings from `LatticeCon L` (`LatticeCon.toLatticeTolerance`), and order-dual transport `Order.LatticeTolerance.dual`.
- Bandelt's lemma for lattice tolerances: interval convexity (`Order.LatticeTolerance.convex`), the join-meet characterization `Order.LatticeTolerance.rel_iff_sup_inf`, bounded join/meet closure (`Order.LatticeTolerance.rel_sup_of_le_inf`, `Order.LatticeTolerance.rel_inf_of_sup_le`), and full interval closure from endpoint relatedness (`Order.LatticeTolerance.rel_all_of_rel_sup`, `Order.LatticeTolerance.rel_all_of_rel_inf`).
- `Order.OrderedTolerance`: reflexive subrelations of `≤` compatible with `⊔` and `⊓`, together with interval convexity (`Order.OrderedTolerance.convex`) and unique extension to lattice tolerances (`Order.OrderedTolerance.toLatticeTolerance`, `Order.LatticeTolerance.orderedToleranceEquiv`).
- Concrete non-congruence tolerance `Order.finThreeChainTolerance` on `Fin 3` and universe-polymorphic `Order.exists_not_trans_latticeTolerance`.

**Main definitions**

- `PaperLib.Order.Lattice.BinaryRel`: binary relation type on a carrier type `L`.
- `Order.LatticeTolerance`: tolerance relations on a lattice `L`.
- `Order.LatticeTolerance.tolLe`, `Order.LatticeTolerance.tolGe`: induced comparable-below and comparable-above relations.
- `LatticeCon.toLatticeTolerance`: canonical map sending a lattice congruence to its underlying lattice tolerance.
- `Order.LatticeTolerance.dual`: order-dual equivalence `LatticeTolerance L ≃ LatticeTolerance Lᵒᵈ`.
- `Order.OrderedTolerance`: reflexive subrelations of `≤` compatible with `⊔` and `⊓`.
- `Order.OrderedTolerance.toLatticeTolerance`, `Order.LatticeTolerance.toOrderedTolerance`, `Order.LatticeTolerance.orderedToleranceEquiv`: extension, restriction, and bijection between lattice tolerances and ordered tolerances.
- `Order.finThreeChainTolerance`: non-transitive lattice tolerance on `Fin 3`.

**Main results**

- `PaperLib.Order.Lattice.BinaryRel.ext`: pointwise equivalence extensionality for `BinaryRel`.
- `LatticeCon.toLatticeTolerance_injective`: injectivity of `LatticeCon.toLatticeTolerance`.
- `Order.LatticeTolerance.convex`, `Order.LatticeTolerance.rel_iff_sup_inf`, `Order.LatticeTolerance.rel_sup_of_le_inf`, `Order.LatticeTolerance.rel_inf_of_sup_le`, `Order.LatticeTolerance.rel_all_of_rel_sup`, `Order.LatticeTolerance.rel_all_of_rel_inf`: Bandelt's lemma for lattice tolerances.
- `Order.OrderedTolerance.convex`, `Order.OrderedTolerance.toLatticeTolerance_unique`: interval convexity for ordered tolerances and uniqueness of the lattice-tolerance extension.
- `Order.not_trans_finThreeChainTolerance`, `Order.finThreeChainTolerance_not_mem_range_toLatticeCon`, `Order.exists_not_trans_latticeTolerance`: non-transitivity and non-congruence separation results at every universe level.

**Literature-linked results**

- *theorem, exact match* — Lattice tolerances (reflexive, symmetric, compatible relations), embedding of lattice congruences, and ordered tolerances. (4 declarations; Bandelt 1981; Grätzer 2011)
- *theorem, exact match* — Bandelt's lemma (interval convexity and x ξ y ↔ (x ⊓ y) ξ (x ⊔ y)), uniqueness of the lattice-tolerance extension of an ordered tolerance, and non-congruence tolerance witness. (6 declarations; Bandelt 1981; Grätzer 2011)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Bandelt 1981](https://doi.org/10.1017/s0004972700007255), *Tolerance relations on lattices*


### Trellises, Pseudo-Ordered Sets, and Modular Trellises

`PaperLib.Order.Lattice.Trellis.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/Trellis/Basic.lean) · 104 public theorems · 38 definitions · 1,101 lines

Foundational theory of pseudo-ordered sets (**psosets**), meet- and join-semitrellises, **trellises** (Skala 1971), bounded psosets, modular trellises, and complete trellises. A psoset drops transitivity of `≤`, keeping reflexivity and antisymmetry; a trellis is a psoset in which every pair admits a greatest lower bound `a ⊓ b` and a least upper bound `a ⊔ b`.

**Main declarations**

- **Hierarchy**: `PaperLib.Order.Psoset`, `PaperLib.Order.MeetSemiTrellis`, `PaperLib.Order.JoinSemiTrellis`, `PaperLib.Order.Trellis`, `PaperLib.Order.BoundedPsoset`, `PaperLib.Order.IsModularTrellis`, `PaperLib.Order.IsCompleteTrellis`.
- **Psoset, reachability & bounds**: `PaperLib.Order.Psoset.*` API, `Reach`, `ReachIn`, `reachIn_iff_exists_list`, `IsPseudoChain`, `IsCycle`, `IsPseudoChainType`, `IsCycle.exists_three_distinct`, `IsCycle.three_le_ncard`, `IsLowerBound`, `IsUpperBound`, `IsGLB`, `IsLUB`, `IsMinimal`, `IsMaximal`, `IsCoatom`.
- **Calculus & algebraic characterization**: `PaperLib.Order.MeetSemiTrellis.*`, `PaperLib.Order.JoinSemiTrellis.*`, `PaperLib.Order.Trellis.sup_inf_self`, `PaperLib.Order.Trellis.inf_sup_self`, `PaperLib.Order.Trellis.sup_inf_sup_inf`, `PaperLib.Order.Trellis.inf_sup_inf_sup`, `PaperLib.Order.BoundedPsoset.*`, `PaperLib.Order.Trellis.ofAlgebraicLE`, `PaperLib.Order.Trellis.ofAlgebraicLT`, `PaperLib.Order.Trellis.ofAlgebraic`.
- **Substructures, duality & bridges**: `PaperLib.Order.IsMeetSubTrellis`, `PaperLib.Order.IsJoinSubTrellis`, `PaperLib.Order.IsSubTrellis`, `PaperLib.Order.IsTransitiveOn`, `PaperLib.Order.IsMeetSubLattice`, `PaperLib.Order.IsJoinSubLattice`, `PaperLib.Order.IsSubLattice`, `PaperLib.Order.instPsosetSubtype`, `PaperLib.Order.MeetSemiTrellis.subtypeMin`, `PaperLib.Order.MeetSemiTrellis.subtype`, `PaperLib.Order.JoinSemiTrellis.subtypeMax`, `PaperLib.Order.JoinSemiTrellis.subtype`, `PaperLib.Order.Trellis.subtype`, `OrderDual` instances, `PaperLib.Order.Psoset.ofPartialOrder`, `PaperLib.Order.Trellis.ofLattice`, `PaperLib.Order.Psoset.toPartialOrder`, `PaperLib.Order.Trellis.toLattice`, `PaperLib.Order.BoundedPsoset.ofBoundedOrder`, `PaperLib.Order.BoundedPsoset.toBoundedOrder`.
- **Transitivity, modularity & witness**: `PaperLib.Order.Trellis.transitive_tfae`, `PaperLib.Order.IsModularTrellis.no_three_cycle`, `PaperLib.Order.IsModularTrellis.inf_le_of_le_of_sup_eq_top`, `PaperLib.Order.FiveTrellis`.

**Literature-linked results**

- *theorem, exact match* — Psoset reachability, pseudo-chain and minimum 3-cycle cardinality laws, uniqueness of GLBs/LUBs, absorption and Skala part-preservation identities, and subtrellis/duality laws. (93 declarations; Skala 1971; Skala 1972)
- *theorem, exact match* — Algebraic characterization of trellises, equivalence of order transitivity and operation associativity, absence of 3-cycles in modular trellises, and FiveTrellis witnesses. (23 declarations; Skala 1971; Skala 1972; Fried & Grätzer 1973)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Skala 1971](https://doi.org/10.1007/bf02944982), *Trellis theory*; [Skala 1972](https://doi.org/10.1090/memo/0121), *Trellis theory*; [Fried & Grätzer 1973](https://doi.org/10.4064/cm-27-2-215-221), *Some examples of weakly associative lattices*


### Interior Operators and Subtrellis T-Norm Extensions on Bounded Trellises

`PaperLib.Order.Lattice.Trellis.InteriorOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/Trellis/InteriorOperator.lean) · 43 public theorems · 11 definitions · 673 lines

Theory of **interior operators** (`PaperLib.Order.InteriorOperator`) on meet-semitrellises, their range meet-subtrellises and meet-sublattices, the **interior-operator extension theorem** (`T^{I, V}` and the meet-distributive specialization `T^I`), and the **canonical finite-subtrellis interior operator** `λ_A(x) = ⋁ (A ∩ ↓x)` together with its induced subtrellis t-norms `T^{[A, V]}` and `T^{[A]}`.

**Main declarations**

- **Interior operators & interior ranges**: `PaperLib.Order.InteriorOperator`, `PaperLib.Order.InteriorOperator.range`, `PaperLib.Order.IsInteriorRange`, `PaperLib.Order.InteriorOperator.apply_eq_self_of_mem_range`, `PaperLib.Order.InteriorOperator.mem_range_iff`, `PaperLib.Order.InteriorOperator.mono`, `PaperLib.Order.InteriorOperator.isMeetSubTrellis_range`, `PaperLib.Order.InteriorOperator.instMinRange`, `PaperLib.Order.InteriorOperator.instMeetSemiTrellisRange`, `PaperLib.Order.InteriorOperator.instBotRange`, `PaperLib.Order.InteriorOperator.instTopRange`, `PaperLib.Order.InteriorOperator.instBoundedPsosetRange`, `PaperLib.Order.InteriorOperator.isMeetSubLattice_range_of_subset_right_or_left`, `PaperLib.Order.InteriorOperator.isTrans_range_of_subset_right_or_left`.
- **Interior-operator extension theorem & meet-distributivity**: `PaperLib.Order.InteriorOperator.extend`, `PaperLib.Order.InteriorOperator.extend_apply`, `PaperLib.Order.InteriorOperator.extend_apply_details`, `PaperLib.Order.InteriorOperator.extendMeet`, `PaperLib.Order.InteriorOperator.extendMeet_apply`, `PaperLib.Order.InteriorOperator.extendMeet_apply_details`, `PaperLib.Order.InteriorOperator.extendMeet_inf_right`, `PaperLib.Order.InteriorOperator.extendMeet_inf_left`.
- **Canonical finite-subtrellis interior operator & subtrellis t-norms**: `PaperLib.Order.subtrellisLambda`, `PaperLib.Order.isLUB_subtrellisLambda`, `PaperLib.Order.subtrellisLambda_le_self`, `PaperLib.Order.le_subtrellisLambda_iff`, `PaperLib.Order.subtrellisLambda_eq_self_of_mem`, `PaperLib.Order.subtrellisLambda_mem`, `PaperLib.Order.subtrellisInterior`, `PaperLib.Order.range_subtrellisInterior`, `PaperLib.Order.BoundedPsoset.ofFiniteSubtrellisTop`, `PaperLib.Order.BoundedPsoset.ofFiniteSubtrellis`, `PaperLib.Order.TNorm.transportSubtrellisRange`, `PaperLib.Order.TNorm.transportSubtrellisRange_apply`, `PaperLib.Order.TNorm.ofSubtrellisWith`, `PaperLib.Order.TNorm.ofSubtrellisWith_apply`, `PaperLib.Order.TNorm.ofSubtrellisWith_apply_details`, `PaperLib.Order.TNorm.ofSubtrellis`, `PaperLib.Order.TNorm.ofSubtrellis_apply`, `PaperLib.Order.TNorm.ofSubtrellis_apply_details`.

**Literature-linked results**

- *theorem, close match* — Monotonicity, fixed-point characterization, bounded meet-subtrellis structure, and meet-sublattice transitivity of interior ranges inside right- or left-transitive sets. (26 declarations; Skala 1972; Everett 1944; Ouyang, Zhang & De Baets 2019)
- *theorem, close match* — Piecewise characterization and meet-distributivity of interior-operator t-norm extensions, LUB properties of subtrellisLambda, and finite-subtrellis t-norm formulas. (22 declarations; Klement, Mesiar & Pap 2000; Karaçal & Mesiar 2015; Ouyang, Zhang & De Baets 2019; Skala 1972)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Skala 1972](https://doi.org/10.1090/memo/0121), *Trellis theory*; [Everett 1944](https://doi.org/10.1090/s0002-9947-1944-0010556-9), *Closure Operators and Galois Theory in Lattices*; [Ouyang, Zhang & De Baets 2019](https://doi.org/10.1016/j.fss.2019.05.006), *Constructing uninorms via closure operators on a bounded lattice*; [Karaçal & Mesiar 2015](https://doi.org/10.1016/j.fss.2014.05.001), *Uninorms on bounded lattices*


### Transitive, Associative, and Distributive Elements in Trellises

`PaperLib.Order.Lattice.Trellis.SpecialElements` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/Trellis/SpecialElements.lean) · 153 public theorems · 32 definitions · 1,221 lines

Elementwise counterparts of transitivity, associativity, and distributivity in pseudo-ordered sets (**psosets**) and **trellises** (Skala 1971, 1972; Fried and Grätzer 1973), together with reachability collapse, singleton-cycle collapse, monotonicity, the equivalence of meet- and join-distributivity, sharpness counterexamples, and Skala's `Ass = tr` theorem on modular trellises and pseudo-chains.

**Main declarations**

- **Transitive elements in psosets**: `PaperLib.Order.Psoset.IsRightTransitive`, `PaperLib.Order.Psoset.IsLeftTransitive`, `PaperLib.Order.Psoset.IsMiddleTransitive`, `PaperLib.Order.Psoset.IsTransitiveElem`, `PaperLib.Order.Psoset.rightTransitiveSet`, `PaperLib.Order.Psoset.leftTransitiveSet`, `PaperLib.Order.Psoset.middleTransitiveSet`, `PaperLib.Order.Psoset.transitiveSet`, `PaperLib.Order.Psoset.IsRightTransitive.le_of_reach`, `PaperLib.Order.Psoset.IsLeftTransitive.le_of_reach`, `PaperLib.Order.Psoset.IsCycle.eq_singleton_of_right_or_left`, `PaperLib.Order.Psoset.IsCoatom.isRightTransitive`.
- **Associative and distributive elements in trellises**: `PaperLib.Order.IsMeetAssocTriple`, `PaperLib.Order.IsJoinAssocTriple`, `PaperLib.Order.IsMeetDistribTriple`, `PaperLib.Order.IsJoinDistribTriple`, `PaperLib.Order.IsMeetAssocElem`, `PaperLib.Order.IsJoinAssocElem`, `PaperLib.Order.IsAssocElem`, `PaperLib.Order.IsMeetDistribElem`, `PaperLib.Order.IsJoinDistribElem`, `PaperLib.Order.IsDistribElem`, `PaperLib.Order.IsDistributiveTrellis`, `PaperLib.Order.meetAssocSet`, `PaperLib.Order.joinAssocSet`, `PaperLib.Order.assocSet`, `PaperLib.Order.distribSet`, `PaperLib.Order.BoundedPsoset.subtypeBot`, `PaperLib.Order.BoundedPsoset.subtypeTop`, `PaperLib.Order.BoundedPsoset.subtype`.
- **Hierarchy, distributivity equivalence & counterexamples**: `PaperLib.Order.IsMeetAssocElem.isTransitiveElem`, `PaperLib.Order.IsJoinAssocElem.isTransitiveElem`, `PaperLib.Order.isMeetDistribElem_iff_isJoinDistribElem`, `PaperLib.Order.IsDistribElem.isAssocElem`, `PaperLib.Order.IsDistributiveTrellis.trans`, `PaperLib.Order.IsDistributiveTrellis.toDistribLattice`, `PaperLib.Order.SixTrellis`, `PaperLib.Order.DiamondTrellis`.
- **Coincidence of associative and transitive elements (`Ass = tr`)**: `PaperLib.Order.IsModularTrellis.isAssocElem_iff_isTransitiveElem`, `PaperLib.Order.Psoset.IsPseudoChainType.isAssocElem_iff_isTransitiveElem`.

**Literature-linked results**

- *theorem, exact match* — Reachability collapse and singleton-cycle collapse for right/left-transitive elements, coatom right-transitivity, monotonicity of associative elements, and associative-implies-transitive laws. (127 declarations; Skala 1971; Skala 1972)
- *theorem, exact match* — Equivalence of meet- and join-distributivity, distributive-trellis lattice upgrade, Skala's Ass = tr theorem on modular trellises and pseudo-chains, and sharpness counterexamples. (64 declarations; Skala 1971; Skala 1972; Fried & Grätzer 1973)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Skala 1971](https://doi.org/10.1007/bf02944982), *Trellis theory*; [Skala 1972](https://doi.org/10.1090/memo/0121), *Trellis theory*; [Fried & Grätzer 1973](https://doi.org/10.4064/cm-27-2-215-221), *Some examples of weakly associative lattices*


### Special Subsets, Sublattice Structure, and Finite Suprema in Trellises

`PaperLib.Order.Lattice.Trellis.Subsets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/Trellis/Subsets.lean) · 71 public theorems · 5 definitions · 639 lines

Subalgebraic and lattice-theoretic structure of the special subsets `X^{\mathrm{rtr}}`, `X^{\mathrm{ltr}}`, `X^{\mathrm{tr}}`, `X^{\mathrm{m\text{-}ass}}`, `X^{\mathrm{j\text{-}ass}}`, `X^{\mathrm{ass}}`, and `X^{\mathrm{dis}}` of a trellis, together with permutation-invariant finite joins and meets on right- and left-transitive subsets (Skala 1971, 1972).

**Main declarations**

- **Subtrellises & restricted associativity**: `PaperLib.Order.isMeetSubTrellis_leftTransitiveSet`, `PaperLib.Order.isJoinSubTrellis_rightTransitiveSet`, `PaperLib.Order.isMeetSubTrellis_meetAssocSet`, `PaperLib.Order.isJoinSubTrellis_joinAssocSet`, `PaperLib.Order.isTransitiveOn_of_subset_rightTransitiveSet`, `PaperLib.Order.isTransitiveOn_of_subset_leftTransitiveSet`, `PaperLib.Order.sup_assoc_of_subset_rightTransitiveSet`, `PaperLib.Order.inf_assoc_of_subset_leftTransitiveSet`.
- **Sublattices & modular/pseudo-chain specializations**: `PaperLib.Order.IsMeetSubTrellis.isMeetSubLattice_of_subset_right_or_left`, `PaperLib.Order.IsJoinSubTrellis.isJoinSubLattice_of_subset_right_or_left`, `PaperLib.Order.IsSubTrellis.isSubLattice_of_subset_right_or_left`, `PaperLib.Order.IsModularTrellis.isSubLattice_transitiveSet`, `PaperLib.Order.IsModularTrellis.isSubLattice_assocSet`, `PaperLib.Order.Psoset.IsPseudoChainType.isSubLattice_transitiveSet`, `PaperLib.Order.Psoset.IsPseudoChainType.isSubLattice_assocSet`, `PaperLib.Order.Psoset.IsPseudoChainType.isSubTrellis_of_subset_right_or_left`.
- **Distributive sublattice & lattice characterization**: `PaperLib.Order.IsDistribElem.eq_of_inf_eq_of_sup_eq`, `PaperLib.Order.IsDistribElem.le_iff_inf_le_and_sup_le`, `PaperLib.Order.isSubLattice_distribSet`, `PaperLib.Order.distribSetDistribLattice`, `PaperLib.Order.Trellis.specialSet_univ_tfae`.
- **Finite joins and meets**: `PaperLib.Fin.trellisJoin`, `PaperLib.Fin.isLUB_trellisJoin`, `PaperLib.Fin.trellisJoin_comp_perm`, `PaperLib.Fin.trellisMeet`, `PaperLib.Fin.isGLB_trellisMeet`, `PaperLib.Fin.trellisMeet_comp_perm`, `PaperLib.Finset.trellisSup`, `PaperLib.Finset.isLUB_trellisSup`, `PaperLib.Finset.trellisInf`, `PaperLib.Finset.isGLB_trellisInf`.

**Literature-linked results**

- *theorem, exact match* — Meet/join-subtrellis and sublattice theorems for special subsets of a trellis, modular and pseudo-chain associative sublattices, and distributive-element cancellation. (34 declarations; Skala 1971; Skala 1972)
- *theorem, close match* — Existence, uniqueness, and permutation-invariance of finite least upper bounds on right-transitive subsets and greatest lower bounds on left-transitive subsets. (37 declarations; Skala 1972; Skala 1971)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Skala 1972](https://doi.org/10.1090/memo/0121), *Trellis theory*; [Skala 1971](https://doi.org/10.1007/bf02944982), *Trellis theory*


### Triangular Norms on Bounded Psosets and Trellises

`PaperLib.Order.Lattice.Trellis.TNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/Trellis/TNorm.lean) · 70 public theorems · 15 definitions · 864 lines

Theory of increasing, conjunctive, and disjunctive binary operations on pseudo-ordered sets and semitrellises, **triangular norms** (`PaperLib.Order.TNorm`) on bounded psosets and trellises, idempotent t-norm characterization, and canonical examples: the drastic t-norm `T_D`, coatom t-norms `T_i`, and Zhang's modular operation `T_Z` with unconditional associativity, its 4-variable join characterization of increasingness, and its 6-element non-monotone sharpness witness (Zhang, Mesiar, and Ouyang).

**Main declarations**

- **Binary operation predicates & meet/join monotonicity**: `PaperLib.Order.Psoset.IsRightIncreasing`, `PaperLib.Order.Psoset.IsLeftIncreasing`, `PaperLib.Order.Psoset.IsIncreasing`, `PaperLib.Order.Psoset.isIncreasing_iff_right_and_left_of_isTrans`, `PaperLib.Order.Psoset.isTrans_and_isGLB_of_increasing_idempotent`, `PaperLib.Order.MeetSemiTrellis.IsConjunctive`, `PaperLib.Order.JoinSemiTrellis.IsDisjunctive`, `PaperLib.Order.MeetSemiTrellis.isIncreasing_inf_iff_isTrans`, `PaperLib.Order.JoinSemiTrellis.isRightIncreasing_sup_iff_isTrans`, `PaperLib.Order.JoinSemiTrellis.isIncreasing_sup_iff_isTrans`, `PaperLib.Order.Trellis.isIncreasing_inf_tfae`, `PaperLib.Order.Trellis.isIncreasing_sup_tfae`, `PaperLib.Order.MeetSemiTrellis.eq_inf_of_increasing_conjunctive_idempotent`.
- **Triangular norms & idempotent characterization**: `PaperLib.Order.TNorm`, `PaperLib.Order.TNorm.instLE`, `PaperLib.Order.TNorm.instLT`, `PaperLib.Order.TNorm.instPsoset`, `PaperLib.Order.TNorm.isTrans_and_isGLB_of_idempotent`, `PaperLib.Order.TNorm.eq_inf_and_isTrans_of_idempotent`, `PaperLib.Order.TNorm.infOfIsTrans`, `PaperLib.Order.TNorm.le_infOfIsTrans`, `PaperLib.Order.TNorm.instBot`, `PaperLib.Order.TNorm.instTop`, `PaperLib.Order.TNorm.instBoundedPsoset`.
- **Canonical t-norms & modular sharpness**: `PaperLib.Order.TNorm.drastic`, `PaperLib.Order.TNorm.drastic_le`, `PaperLib.Order.TNorm.drastic_apply_trellis`, `PaperLib.Order.TNorm.ofCoatom`, `PaperLib.Order.modularTNormOp`, `PaperLib.Order.IsModularTrellis.modularTNormOp_assoc`, `PaperLib.Order.IsModularTrellis.isIncreasing_modularTNormOp_iff`, `PaperLib.Order.IsModularTrellis.exists_tnorm_modularTNormOp_iff`, `PaperLib.Order.TNorm.modular`, `PaperLib.Order.TNorm.modularOfIsTrans`, `PaperLib.Order.SixModularTrellis`, `PaperLib.Order.SixModularTrellis.not_isIncreasing_modularTNormOp`.

**Literature-linked results**

- *theorem, close match* — Equivalence of meet/join monotonicity with order transitivity, idempotent t-norm characterization, drastic and coatom t-norm properties, and associativity and monotonicity criteria for modular t-norm operations on bounded modular trellises. (88 declarations; Klement, Mesiar & Pap 2000; Klement, Mesiar & Pap 2003; Karaçal & Mesiar 2015; Skala 1971)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Karaçal & Mesiar 2015](https://doi.org/10.1016/j.fss.2014.05.001), *Uninorms on bounded lattices*; [Skala 1971](https://doi.org/10.1007/bf02944982), *Trellis theory*; [Skala 1972](https://doi.org/10.1090/memo/0121), *Trellis theory*; [Klement, Mesiar & Pap 2003](https://doi.org/10.1016/j.fss.2003.06.007), *Triangular norms. Position paper I: basic analytical and algebraic properties*


### Triangular Norms, Triangular Conorms, and De Morgan Duality

`PaperLib.Order.Lattice.TriangularNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/TriangularNorm.lean) · 66 public theorems · 13 definitions · 529 lines

This module develops the axiomatic foundations of triangular norms (t-norms), triangular conorms (s-norms), their boundary and monotonicity laws, pointwise dominance partial orders, and the order-reversing De Morgan duality isomorphism on the real unit interval $[0, 1]$.

**Main declarations**

- `IsTNorm`, `IsSNorm`: characteristic predicates for triangular norms and triangular conorms on `unitInterval`.
- `TNorm`, `SNorm`: bundled structures of triangular norms and triangular conorms on `unitInterval`, equipped with `PartialOrder` instances for pointwise dominance.
- `IsDualTSNorm`, `TNorm.toSNorm`, `SNorm.toTNorm`, `TNorm.dualEquiv`, `TNorm.dualOrderIso`: De Morgan duality relation $S(x, y) = 1 - T(1 - x, 1 - y)$ and canonical order-reversing isomorphism `TNorm ≃o SNormᵒᵈ`.

**Literature-linked results**

- *theorem, exact match* — Triangular norms, triangular conorms, and De Morgan duality S(x, y) = 1 − T(1 − x, 1 − y). (9 declarations; Menger 1942; Schweizer & Sklar 1960; Klement, Mesiar & Pap 2000; Klement, Mesiar & Pap 2003)
- *theorem, exact match* — Boundary and dominance laws (T ≤ min, max ≤ S) and order-reversing involutivity of De Morgan duality between t-norms and t-conorms. (9 declarations; Schweizer & Sklar 1960; Klement, Mesiar & Pap 2000; Klement, Mesiar & Pap 2003)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Schweizer & Sklar 1983](https://openalex.org/W1485625483), *Probabilistic Metric Spaces*; [Menger 1942](https://doi.org/10.1073/pnas.28.12.535), *Statistical Metrics*; [Schweizer & Sklar 1960](https://doi.org/10.2140/pjm.1960.10.313), *Statistical metric spaces*; [Klement, Mesiar & Pap 2003](https://doi.org/10.1016/j.fss.2003.06.007), *Triangular norms. Position paper I: basic analytical and algebraic properties*


### Canonical Triangular Norms, Conorms, and Pointwise Dominance Hierarchy

`PaperLib.Order.Lattice.TriangularNormDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/TriangularNormDuality.lean) · 67 public theorems · 16 definitions · 648 lines

This module constructs the five canonical triangular norms on $[0, 1]$ (Łukasiewicz, Gödel, product, drastic, and Fodor's nilpotent minimum) and the four canonical triangular conorms, establishes their continuity and discontinuity properties, proves their De Morgan duality pairings and bounded-order pointwise dominance hierarchies, and exhibits explicit counterexamples ruling out the zero-default expression for the drastic triangular conorm.

**Main declarations**

- `TNorm.lukasiewicz`, `SNorm.lukasiewicz`: Łukasiewicz t-norm $T_{\mathrm{L}}$ and s-norm $S_{\mathrm{L}}$, together with joint continuity and De Morgan duality.
- `TNorm.godel`, `SNorm.godel`: Gödel (minimum/maximum) t-norm $T_{\mathrm{G}}$ and s-norm $S_{\mathrm{G}}$, together with joint continuity and De Morgan duality.
- `TNorm.product`, `SNorm.product`: product t-norm $T_{\mathrm{P}}$ and probabilistic sum s-norm $S_{\mathrm{P}}$, together with joint continuity and De Morgan duality.
- `TNorm.drastic`, `SNorm.drastic`, `TNorm.nilpotentMin`: drastic t-norm $T_{\mathrm{D}}$ and s-norm $S_{\mathrm{D}}$, and Fodor's discontinuous nilpotent minimum t-norm $T_{\mathrm{NM}}$.
- `drasticSNormLiteral`, `not_isSNorm_drasticSNormLiteral`: zero-default expression on the open square $\min(x, y) \neq 0$ and counterexamples to monotonicity, duality, and Gödel dominance.
- `TNorm.instBoundedOrder`, `SNorm.instBoundedOrder`, `TNorm.lukasiewicz_le_product`, `TNorm.lukasiewicz_le_nilpotentMin`, `SNorm.product_le_lukasiewicz`: bounded-order structures and pointwise dominance chains $T_{\mathrm{D}} \le T_{\mathrm{L}} \le T_{\mathrm{P}} \le T_{\mathrm{G}}$ and $T_{\mathrm{L}} \le T_{\mathrm{NM}} \le T_{\mathrm{G}}$.

**Literature-linked results**

- *theorem, exact match* — The four basic triangular norms and conorms: Łukasiewicz, Gödel (min/max), product, and drastic. (8 declarations; Klement, Mesiar & Pap 2000; Klement, Mesiar & Pap 2003; Schweizer & Sklar 1983)
- *theorem, exact match* — Fodor's nilpotent minimum triangular norm T_{NM}. (1 declaration; Fodor 1995; Klement, Mesiar & Pap 2000)
- *theorem, exact match* — Bounded-order pointwise dominance chains T_D ≤ T_L ≤ T_P ≤ T_G, T_L ≤ T_{NM} ≤ T_G, dual s-norm hierarchy, discontinuity of T_{NM}, and De Morgan duality pairings. (17 declarations; Klement, Mesiar & Pap 2000; Klement, Mesiar & Pap 2003; Fodor 1995)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Schweizer & Sklar 1983](https://openalex.org/W1485625483), *Probabilistic Metric Spaces*; [Klement, Mesiar & Pap 2003](https://doi.org/10.1016/j.fss.2003.06.007), *Triangular norms. Position paper I: basic analytical and algebraic properties*; [Fodor 1995](https://doi.org/10.1016/0165-0114(94)00210-x), *Contrapositive symmetry of fuzzy implications*


### Iterated Triangular Norms, Zero Divisors, and the Hamacher Product

`PaperLib.Order.Lattice.TriangularNormPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/TriangularNormPower.lean) · 62 public theorems · 10 definitions · 758 lines

This module develops the theory of $n$-ary extensions and iterated powers of triangular norms on the real unit interval $[0, 1]$, establishes the equivalence between zero divisors and nilpotent elements (Klement--Mesiar--Pap), evaluates the $n$-ary extensions of the Gödel, product, and Łukasiewicz t-norms, constructs the Hamacher product t-norm $T_{\mathrm{H}}$ together with its continuity, residuation, dominance bounds, and closed-form $n$-ary formulas, and classifies zero divisors and nilpotent elements across the canonical triangular norms.

**Main declarations**

- `isTNorm_iff_right_mono_one_right`: characterization of `IsTNorm` via right-handed associativity, monotonicity in the second argument, commutativity, and right neutrality of $1$.
- `TNorm.nary`, `TNorm.npow`: the $n$-ary extension $T^{(n)}(a_1, \dots, a_n)$ and $n$-th t-norm power $a_T^{(n)}$.
- `TNorm.IsZeroDivisor`, `TNorm.HasZeroDivisors`, `TNorm.HasNoZeroDivisors`, `TNorm.IsNilpotentElement`, `TNorm.HasNilpotentElements`: predicates for zero divisors and nilpotent elements of a triangular norm.
- `TNorm.hasZeroDivisors_iff_hasNilpotentElements`: Klement--Mesiar--Pap theorem that a t-norm has zero divisors if and only if it has nilpotent elements.
- `TNorm.nary_godel_succ`, `TNorm.nary_product`, `TNorm.coe_nary_lukasiewicz`: closed-form $n$-ary formulas for $T_{\mathrm{G}}$, $T_{\mathrm{P}}$, and $T_{\mathrm{L}}$.
- `TNorm.hamacher`, `ResiduatedTNorm.hamacher`, `TNorm.coe_nary_hamacher_inv`, `TNorm.coe_nary_hamacher_div`: the Hamacher product t-norm $T_{\mathrm{H}}$, its continuity, residuation, dominance bounds $T_{\mathrm{P}} \le T_{\mathrm{H}} \le T_{\mathrm{G}}$, and its reciprocal-sum and rational $n$-ary formulas.

**Literature-linked results**

- *theorem, exact match* — n-ary extensions, t-norm powers, zero divisors, nilpotent elements, and the Hamacher product t-norm. (7 declarations; Klement, Mesiar & Pap 2000; Klement, Mesiar & Pap 2003)
- *theorem, exact match* — Equivalence between existence of zero divisors and nilpotent elements, classification across canonical t-norms, and analytic/dominance/n-ary properties of the Hamacher product. (13 declarations; Klement, Mesiar & Pap 2000; Klement, Mesiar & Pap 2003)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Klement, Mesiar & Pap 2003](https://doi.org/10.1016/j.fss.2003.06.007), *Triangular norms. Position paper I: basic analytical and algebraic properties*


### Uninorms, Triangular Norms, Triangular Conorms, and Incomparability Sets on Bounded Lattices

`PaperLib.Order.Lattice.Uninorm.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/Uninorm/Defs.lean) · 197 public theorems · 31 definitions · 1,293 lines

This module develops the foundational theory of incomparability sets in partially ordered sets and of uninorms, triangular norms (t-norms), and triangular conorms (t-conorms) on bounded lattices, together with subinterval restrictions to principal ideals and filters, characteristic classes ($\mathcal{U}_{\min}^*$, $\mathcal{U}_{\max}^*$, $\mathcal{U}_\bot^*$, $\mathcal{U}_\top^*$), order duality on `Lᵒᵈ`, transport along order isomorphisms, and canonical meet, join, and drastic examples.

**Main definitions**

- `PaperLib.Lattice.Incomp`, `PaperLib.Lattice.incompSet`, `PaperLib.Lattice.incompCompSet`, `PaperLib.Lattice.incompPairSet`: incomparability relation $x \parallel y$ and the sets $I_a$, $I_a^b$, and $I_{a,b}$ on a partially ordered set.
- `PaperLib.Lattice.IsUninorm`, `PaperLib.Lattice.IsTNorm`, `PaperLib.Lattice.IsTConorm`, `PaperLib.Lattice.Uninorm`: characteristic predicates and bundled structure for uninorms, t-norms, and t-conorms on bounded lattices.
- `PaperLib.Lattice.IsIdempotentElem`, `PaperLib.Lattice.IsIdempotent`, `PaperLib.Lattice.IsConjunctive`, `PaperLib.Lattice.IsDisjunctive`, `PaperLib.Lattice.InUMinStar`, `PaperLib.Lattice.InUMaxStar`, `PaperLib.Lattice.InUBotStar`, `PaperLib.Lattice.InUTopStar`: special properties and structural classes of uninorms on bounded lattices.
- `PaperLib.Lattice.IsUninorm.restrictIic`, `PaperLib.Lattice.IsUninorm.restrictIci`: induced t-norm on `Set.Iic e` and induced t-conorm on `Set.Ici e`.
- `PaperLib.Lattice.dualOp`, `PaperLib.Lattice.Uninorm.dual`, `PaperLib.Lattice.Uninorm.dualEquiv`, `PaperLib.Lattice.orderDualIicIsoIci`, `PaperLib.Lattice.orderDualIciIsoIic`: order-dual binary operations and interval order isomorphisms.
- `PaperLib.Lattice.infTNorm`, `PaperLib.Lattice.supTConorm`, `PaperLib.Lattice.drasticTNorm`, `PaperLib.Lattice.drasticTConorm`: canonical meet t-norm, join t-conorm, drastic t-norm, and drastic t-conorm on bounded lattices.

**Main results**

- `PaperLib.Lattice.Iic_eq_union_three`, `PaperLib.Lattice.compl_Iic_eq_union_three`, `PaperLib.Lattice.six_way_cases_of_le`, `PaperLib.Lattice.Ici_eq_union_three`, `PaperLib.Lattice.compl_Ici_eq_union_three`, `PaperLib.Lattice.six_way_cases_dual_of_le`: six-way order partitions for $e \le a$ and $b \le e$ with pairwise disjointness lemmas.
- `PaperLib.Lattice.IsUninorm.isTNorm_restrictIic`, `PaperLib.Lattice.IsUninorm.isTConorm_restrictIci`: interval restrictions of a uninorm form a t-norm on `Set.Iic e` and a t-conorm on `Set.Ici e`.
- `PaperLib.Lattice.isUninorm_dualOp_iff`, `PaperLib.Lattice.isTNorm_dualOp_iff`, `PaperLib.Lattice.isTConorm_dualOp_iff`, `PaperLib.Lattice.IsUninorm.orderIso_iff`: order-duality invariance and order-isomorphism transport for uninorms.
- `PaperLib.Lattice.isTNorm_inf`, `PaperLib.Lattice.isTConorm_sup`, `PaperLib.Lattice.isTNorm_drasticTNorm`, `PaperLib.Lattice.isTConorm_drasticTConorm`: verification of the canonical meet, join, and drastic t-norms and t-conorms.

**Literature-linked results**

- *theorem, exact match* — Six-way comparability/incomparability partitions, restriction of a uninorm to a t-norm on [bot, e] and a t-conorm on [e, top], conjunctive/disjunctive criteria, order-dual involutions, and meet/join/drastic laws. (198 declarations; Yager & Rybalov 1996; Karaçal & Mesiar 2015; Klement, Mesiar & Pap 2000; Klement, Mesiar & Pap 2003)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Yager & Rybalov 1996](https://doi.org/10.1016/0165-0114(95)00133-6), *Uninorm aggregation operators*; [Karaçal & Mesiar 2015](https://doi.org/10.1016/j.fss.2014.05.001), *Uninorms on bounded lattices*; [Klement, Mesiar & Pap 2003](https://doi.org/10.1016/j.fss.2003.06.007), *Triangular norms. Position paper I: basic analytical and algebraic properties*


### Join-Preserving Closure, Meet-Preserving Interior Operators, and Partition Associativity

`PaperLib.Order.Lattice.Uninorm.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/Uninorm/Operators.lean) · 43 public theorems · 13 definitions · 601 lines

This module develops two general lattice-theoretic and algebraic foundations used to construct uninorms, triangular norms, and triangular conorms on bounded lattices:

1. **Join-preserving closure operators and meet-preserving interior operators on semilattices** (Everett 1944; Ouyang–Zhang–De Baets 2019):
- `PaperLib.Lattice.JoinClosureOperator`: extensive ($x \le \mathrm{cl}(x)$), join-preserving ($\mathrm{cl}(x \sqcup y) = \mathrm{cl}(x) \sqcup \mathrm{cl}(y)$), idempotent ($\mathrm{cl}(\mathrm{cl}(x)) = \mathrm{cl}(x)$) operators on a join-semilattice, with derived monotonicity (`PaperLib.Lattice.JoinClosureOperator.mono`) and canonical embedding into Mathlib's preorder `ClosureOperator` (`PaperLib.Lattice.JoinClosureOperator.toClosureOperator`).
- `PaperLib.Lattice.MeetInteriorOperator`: contractive ($\mathrm{int}(x) \le x$), meet-preserving ($\mathrm{int}(x \sqcap y) = \mathrm{int}(x) \sqcap \mathrm{int}(y)$), idempotent ($\mathrm{int}(\mathrm{int}(x)) = \mathrm{int}(x)$) operators on a meet-semilattice, with derived monotonicity (`PaperLib.Lattice.MeetInteriorOperator.mono`).
- Order-duality equivalences (`PaperLib.Lattice.JoinClosureOperator.dualEquiv`, `PaperLib.Lattice.MeetInteriorOperator.dualEquiv`), canonical identity and principal-translation constructions (`id`, `supRight`, `infRight`), and private non-vacuity witnesses on `Bool × Bool`.
2. **Ji's partition criterion for associativity of commutative binary operations** (Ji 2021):
- `PaperLib.Lattice.associative_on_iUnion_iff_of_comm`: for any family of subsets $(A_i)_{i \in \iota}$ indexed by a linearly ordered type $\iota$ and any commutative binary operation $H : S \to S \to S$, associativity of $H$ on $\bigcup_{i \in \iota} A_i$ is equivalent to four strictly ordered index-pattern conditions ($i < j < k$, $i = j < k$, $i < j = k$, $i = j = k$).
- `PaperLib.Lattice.associative_on_iUnion_fin_iff_of_comm` and `PaperLib.Lattice.associative_iff_of_comm_of_iUnion_eq_univ`: finite-family (`Fin n`) and global-cover (`⋃ i, A i = Set.univ`) specializations.

**Main definitions**

- `PaperLib.Lattice.JoinClosureOperator`, `PaperLib.Lattice.JoinClosureOperator.toClosureOperator`, `PaperLib.Lattice.JoinClosureOperator.id`, `PaperLib.Lattice.JoinClosureOperator.supRight`: join-preserving closure operators on join-semilattices, bridge to `ClosureOperator`, and canonical constructors.
- `PaperLib.Lattice.MeetInteriorOperator`, `PaperLib.Lattice.MeetInteriorOperator.id`, `PaperLib.Lattice.MeetInteriorOperator.infRight`: meet-preserving interior operators on meet-semilattices and canonical constructors.
- `PaperLib.Lattice.JoinClosureOperator.dual`, `PaperLib.Lattice.MeetInteriorOperator.dual`, `PaperLib.Lattice.JoinClosureOperator.dualEquiv`, `PaperLib.Lattice.MeetInteriorOperator.dualEquiv`: order-duality equivalences between join-preserving closure operators on $L$ and meet-preserving interior operators on $L^{\mathrm{od}}$.

**Main results**

- `PaperLib.Lattice.JoinClosureOperator.mono`, `PaperLib.Lattice.JoinClosureOperator.le_apply_iff`, `PaperLib.Lattice.JoinClosureOperator.toClosureOperator_injective`, `PaperLib.Lattice.JoinClosureOperator.map_top`: monotonicity from join preservation, order characterization, injectivity of `toClosureOperator`, and top preservation.
- `PaperLib.Lattice.MeetInteriorOperator.mono`, `PaperLib.Lattice.MeetInteriorOperator.apply_le_iff`, `PaperLib.Lattice.MeetInteriorOperator.map_bot`: monotonicity from meet preservation, dual order characterization, and bottom preservation.
- `PaperLib.Lattice.JoinClosureOperator.dual_id`, `PaperLib.Lattice.MeetInteriorOperator.dual_id`, `PaperLib.Lattice.JoinClosureOperator.dual_supRight`, `PaperLib.Lattice.MeetInteriorOperator.dual_infRight`: order duality of canonical identity and principal-translation operators.
- `PaperLib.Lattice.associative_on_iUnion_iff_of_comm`, `PaperLib.Lattice.associative_on_iUnion_fin_iff_of_comm`, `PaperLib.Lattice.associative_iff_of_comm_of_iUnion_eq_univ`: Ji's partition criterion for associativity of a commutative binary operation on an indexed union and on the whole carrier.

**Literature-linked results**

- *theorem, close match* — Monotonicity, fixed-point and Mathlib ClosureOperator bridges, order-duality involutions for join-closure and meet-interior operators, and block-partition associativity. (47 declarations; Everett 1944; Ouyang, Zhang & De Baets 2019; Karaçal & Mesiar 2015)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Everett 1944](https://doi.org/10.1090/s0002-9947-1944-0010556-9), *Closure Operators and Galois Theory in Lattices*; [Ouyang, Zhang & De Baets 2019](https://doi.org/10.1016/j.fss.2019.05.006), *Constructing uninorms via closure operators on a bounded lattice*; [Karaçal & Mesiar 2015](https://doi.org/10.1016/j.fss.2014.05.001), *Uninorms on bounded lattices*


### Ordinal-Sum Extensions and Saminger's Characterization Theorem on Bounded Lattices

`PaperLib.Order.Lattice.Uninorm.OrdinalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/Uninorm/OrdinalSum.lean) · 24 public theorems · 5 definitions · 663 lines

This module develops Saminger's (2006) ordinal-sum extensions of triangular norms (t-norms) and triangular conorms (t-conorms) from principal filters `[b, ⊤]` and principal ideals `[⊥, a]` to an arbitrary bounded lattice `L`, together with the order-duality bridge between the two constructions, sufficiency for single t-norms and t-conorms, Saminger's necessary-and-sufficient incomparability characterization, and concrete failure witnesses on the Boolean cube `(Bool × Bool) × Bool`.

**Main definitions**

- `PaperLib.Lattice.ordinalSumTNorm`, `PaperLib.Lattice.ordinalSumTConorm`: ordinal-sum extensions $T_1^*(V)$ (extending $V$ on `Set.Ici b` by binary meet outside) and $S_1^*(W)$ (extending $W$ on `Set.Iic a` by binary join outside).
- `PaperLib.Lattice.dualIicOp`, `PaperLib.Lattice.dualIciOp`: order-duality transport of binary operations between `Set.Iic a` and `Set.Ici (OrderDual.toDual a)`, and between `Set.Ici b` and `Set.Iic (OrderDual.toDual b)`.

**Main results**

- `PaperLib.Lattice.ordinalSumTNorm_comm`, `PaperLib.Lattice.ordinalSumTNorm_top_left`, `PaperLib.Lattice.ordinalSumTNorm_top_right`, `PaperLib.Lattice.ordinalSumTConorm_comm`, `PaperLib.Lattice.ordinalSumTConorm_bot_left`, `PaperLib.Lattice.ordinalSumTConorm_bot_right`: commutativity and boundary neutrality lemmas for ordinal-sum extensions.
- `PaperLib.Lattice.dualOp_ordinalSumTConorm`, `PaperLib.Lattice.dualOp_ordinalSumTNorm`, `PaperLib.Lattice.isTNorm_dualIicOp_iff`, `PaperLib.Lattice.isTConorm_dualIciOp_iff`: exact order-duality identities identifying `dualOp (ordinalSumTConorm a W)` with `ordinalSumTNorm` on `Lᵒᵈ` and `dualOp (ordinalSumTNorm b V)` with `ordinalSumTConorm` on `Lᵒᵈ`.
- `PaperLib.Lattice.isTConorm_ordinalSumTConorm_of_incomp`, `PaperLib.Lattice.isTNorm_ordinalSumTNorm_of_incomp`: sufficiency of Saminger's incomparability condition for a single t-conorm on `Set.Iic a` or t-norm on `Set.Ici b`.
- `PaperLib.Lattice.forall_isTConorm_ordinalSumTConorm_iff`, `PaperLib.Lattice.forall_isTNorm_ordinalSumTNorm_iff`: Saminger's characterization theorem equating universal extendability over all t-conorms on `Set.Iic a` (respectively all t-norms on `Set.Ici b`) with the incomparability condition between $I_a$ and $(\bot, a]$ (respectively between $I_b$ and $[b, \top)$).
- `PaperLib.Lattice.exists_not_isTConorm_ordinalSumTConorm_bool_cube`, `PaperLib.Lattice.exists_not_isTNorm_ordinalSumTNorm_bool_cube`: concrete failure witnesses on the Boolean cube `(Bool × Bool) × Bool`.

**Literature-linked results**

- *theorem, exact match* — Order-duality intertwining between ordinal-sum t-norms and t-conorms, Saminger's incomparability characterization theorem on bounded lattices, and Boolean cube witnesses. (24 declarations; Saminger-Platz 2006; Medina 2012; Klement, Mesiar & Pap 2000)

**Sources**: [Klement, Mesiar & Pap 2000](https://doi.org/10.1007/978-94-015-9540-7), *Triangular Norms*; [Alsina, Frank & Schweizer 2006](https://doi.org/10.1142/6036), *Associative Functions: Triangular Norms and Copulas*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Saminger-Platz 2006](https://doi.org/10.1016/j.fss.2005.12.021), *On ordinal sums of triangular norms on bounded lattices*; [Medina 2012](https://doi.org/10.1016/j.fss.2012.03.002), *Characterizing when an ordinal sum of t-norms is a t-norm on bounded lattices*


### Weakly Orthomodular and Dually Weakly Orthomodular Lattices

`PaperLib.Order.Lattice.WeaklyOrthomodular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/WeaklyOrthomodular/Basic.lean) · 51 public theorems · 10 definitions · 549 lines

This module develops the foundational theory of weakly orthomodular and dually weakly orthomodular lattices (Chajda–Länger 2018), which relax orthomodular lattices by omitting both antitonicity and involutivity of the unary operation while retaining the lattice identity $(x \sqcap y) \sqcup (x \sqcap (x \sqcap y)') = x$ or its order dual $(x \sqcup y) \sqcap (x \sqcup (x \sqcup y)') = x$.

**Main declarations**

- `PaperLib.IsWeaklyOrthomodular`, `PaperLib.IsDuallyWeaklyOrthomodular`, `PaperLib.IsComplementation`: unbundled predicates on a unary operation $c : L \to L$ over a lattice `L`, together with order-implication equivalences (`PaperLib.isWeaklyOrthomodular_iff_le_imp`, `PaperLib.isDuallyWeaklyOrthomodular_iff_le_imp`) and order-duality transfer lemmas (`PaperLib.isWeaklyOrthomodular_toDual_iff`, `PaperLib.isDuallyWeaklyOrthomodular_toDual_iff`).
- `PaperLib.IsWeaklyOrthomodular.existsUnique_isGreatest`, `PaperLib.IsWeaklyOrthomodular.sup_compl_eq_top`, `PaperLib.IsWeaklyOrthomodular.compl_bot`, `PaperLib.IsDuallyWeaklyOrthomodular.existsUnique_isLeast`, `PaperLib.IsDuallyWeaklyOrthomodular.inf_compl_eq_bot`, `PaperLib.IsDuallyWeaklyOrthomodular.compl_top`: canonical extremal elements and complement identities on nonempty (dually) weakly orthomodular lattices.
- `PaperLib.IsWeaklyOrthomodularLattice`, `PaperLib.IsDuallyWeaklyOrthomodularLattice`: bundled `Prop` mixins over `[Lattice L] [Compl L]`, with constructors, `PaperLib.IsWeaklyOrthomodularLattice.topElem` / `PaperLib.IsDuallyWeaklyOrthomodularLattice.botElem`, `PaperLib.IsWeaklyOrthomodularLattice.toOrderTop` / `PaperLib.IsDuallyWeaklyOrthomodularLattice.toOrderBot`, and `PaperLib.IsWeaklyOrthomodularLattice.toBoundedOrder`.
- `PaperLib.BooleanAlgebra.toIsWeaklyOrthomodularLattice`, `PaperLib.BooleanAlgebra.toIsDuallyWeaklyOrthomodularLattice`, `PaperLib.OrthomodularLattice.isWeaklyOrthomodular_inv`, `PaperLib.OrthomodularLattice.isDuallyWeaklyOrthomodular_inv`: canonical bridges from Boolean algebras and orthomodular lattices.
- `PaperLib.IsWeaklyOrthomodularLattice.exists_nontrivial`, `PaperLib.exists_isWeaklyOrthomodular_not_isDuallyWeaklyOrthomodular`, `PaperLib.exists_isDuallyWeaklyOrthomodular_not_isWeaklyOrthomodular`, `PaperLib.exists_isComplementation_not_weakly_not_duallyWeakly`: concrete nontrivial non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves order-implication characterizations, order-duality transfer, existence of canonical greatest/least elements and complement laws, embeddings of Boolean and orthomodular lattices, and separation witnesses between weak and dual weak orthomodularity. (15 declarations; Chajda & Länger 2018)

**Sources**: [Chajda & Länger 2018](https://doi.org/10.1007/s11083-017-9448-x), *Weakly Orthomodular and Dually Weakly Orthomodular Lattices*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices*


### Left Residuated l-Groupoids

`PaperLib.Order.Lattice.WeaklyOrthomodular.LeftResiduatedGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/WeaklyOrthomodular/LeftResiduatedGroupoid.lean) · 39 public theorems · 8 definitions · 526 lines

This module develops the order-algebraic theory of left residuated l-groupoids $\langle L; \sqcup, \sqcap, \odot, \to, \bot, \top \rangle$: bounded lattices equipped with a not-necessarily-associative binary multiplication $\odot$ having two-sided unit $\top$ and a right residual implication $\to$ satisfying the adjointness law $x \odot y \le z \iff x \le y \to z$.

**Main declarations**

- `PaperLib.LeftResiduatedLGroupoidOps`, `PaperLib.LeftResiduatedLGroupoid`: typeclasses for the primitive operations and equational/order axioms of a left residuated l-groupoid.
- `PaperLib.LeftResiduatedLGroupoid.IsLeftResiduated`, `PaperLib.LeftResiduatedLGroupoid.ofIsLeftResiduated`: characteristic predicate on `PaperLib.LeftResiduatedLGroupoidOps` and instance constructor.
- `PaperLib.LeftResiduatedLGroupoid.galoisConnection`, `PaperLib.LeftResiduatedLGroupoid.sup_mul`, `PaperLib.LeftResiduatedLGroupoid.imp_inf`, `PaperLib.LeftResiduatedLGroupoid.top_le_imp_iff`, `PaperLib.LeftResiduatedLGroupoid.imp_eq_top_iff`, `PaperLib.LeftResiduatedLGroupoid.top_imp`, `PaperLib.LeftResiduatedLGroupoid.bot_imp`, `PaperLib.LeftResiduatedLGroupoid.bot_mul`, `PaperLib.LeftResiduatedLGroupoid.mul_bot`: Galois-connection residuation calculus and boundary identities.
- `PaperLib.HeytingAlgebra.toLeftResiduatedLGroupoid`, `PaperLib.ResiduatedLattice.toLeftResiduatedLGroupoid`: canonical left residuated l-groupoid structures induced by Heyting algebras and integral bounded residuated lattices.
- `PaperLib.LeftResiduatedLGroupoid.NonAssocLGroupoidFour`, `PaperLib.LeftResiduatedLGroupoid.NonAssocLGroupoidFour.exists_mul_assoc_ne`, `PaperLib.LeftResiduatedLGroupoid.exists_isLeftResiduated`, `PaperLib.LeftResiduatedLGroupoid.exists_not_isLeftResiduated`: concrete four-element positive, non-associative, and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the left-residuation Galois connection, left-monotonicity and join preservation of multiplication, right-monotonicity and meet preservation of implication, and non-associativity / non-right-monotonicity separations on NonAssocLGroupoidFour. (9 declarations; Chajda & Länger 2017)

**Sources**: [Chajda & Länger 2017](https://doi.org/10.18514/mmn.2017.1730), *Orthomodular lattices can be converted into left residuated l-groupoids*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Orthomodular Lattice Bridges to Weakly Orthomodular Lattices and Left Residuated l-Groupoids

`PaperLib.Order.Lattice.WeaklyOrthomodular.OrthomodularBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/WeaklyOrthomodular/OrthomodularBridge.lean) · 6 public theorems · 1 definitions · 132 lines

This module connects `ComplOrthomodularLattice` (`PaperLib.Logic.NonClassical.OrthomodularLattice`) to the hierarchies `PaperLib.IsWeaklyOrthomodularLattice`, `PaperLib.IsDuallyWeaklyOrthomodularLattice`, and `PaperLib.LeftResiduatedLGroupoid`, proving that every orthomodular lattice is both weakly and dually weakly orthomodular, forms a left residuated l-groupoid under transposed Sasaki projection and Sasaki hook, and is separated from weak orthomodularity by the six-element benzene ortholattice `BenzeneO6` while being inhabited on the non-distributive Hilbert-space closed-subspace lattice `ClosedSubmodule ℝ (EuclideanSpace ℝ (Fin 2))`.

**Main declarations**

- `PaperLib.ComplOrthomodularLattice.toIsWeaklyOrthomodularLattice`, `PaperLib.ComplOrthomodularLattice.toIsDuallyWeaklyOrthomodularLattice`: canonical `Prop`-mixin instances showing that every `ComplOrthomodularLattice` is both weakly and dually weakly orthomodular.
- `PaperLib.ComplOrthomodularLattice.toLeftResiduatedLGroupoid`, `PaperLib.ComplOrthomodularLattice.toLeftResiduatedLGroupoid_mul`, `PaperLib.ComplOrthomodularLattice.toLeftResiduatedLGroupoid_imp`: canonical `PaperLib.LeftResiduatedLGroupoid` structure on any `ComplOrthomodularLattice` with `mul x y = Ortholattice.sasakiProj y x` and `imp x y = Ortholattice.sasakiHook x y`.
- `PaperLib.Ortholattice.not_isWeaklyOrthomodularLattice_benzeneO6`, `PaperLib.Ortholattice.not_isDuallyWeaklyOrthomodularLattice_benzeneO6`: separation witnesses on `BenzeneO6`.
- `PaperLib.ClosedSubmodule.isWeaklyOrthomodularLattice_euclideanFin2`, `PaperLib.ClosedSubmodule.isDuallyWeaklyOrthomodularLattice_euclideanFin2`: non-distributive Hilbert subspace lattice witness.

**Literature-linked results**

- *theorem, exact match* — Proves that every orthomodular lattice (including the closed-subspace lattice of ℝ^2) is weakly and dually weakly orthomodular, identifies the Sasaki multiplication and implication operations, and proves that the benzene ortholattice O_6 fails both weak and dual weak orthomodularity. (8 declarations; Chajda & Länger 2018)

**Sources**: [Chajda & Länger 2017](https://doi.org/10.18514/mmn.2017.1730), *Orthomodular lattices can be converted into left residuated l-groupoids*; [Chajda & Länger 2018](https://doi.org/10.1007/s11083-017-9448-x), *Weakly Orthomodular and Dually Weakly Orthomodular Lattices*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices*


### Bounded Extensions via `WithBotTop`: Duality, Filters, Ideals, and $01$-Congruences

`PaperLib.Order.Lattice.WithBotTop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/WithBotTop.lean) · 71 public theorems · 14 definitions · 705 lines

This module develops the order-theoretic, filter/ideal, congruence, and cardinal theory of Mathlib's two-sided bounded extension `WithBotTop L` ($\mathrm{B}(L) = L_{01} = \{0\} \oplus L \oplus \{1\}$), obtained by adjoining a new strict bottom element $\bot$ and a new strict top element $\top$ to a type, poset, semilattice, or lattice $L$. Building directly on Mathlib's `WithBotTop` and `Mathlib.Order.Hom.WithTopBot`, we establish self-duality `(WithBotTop L)ᵒᵈ ≃o WithBotTop Lᵒᵈ`, functoriality under order isomorphisms, filter and ideal decompositions, $01$-congruence lifting (`WithBotTop.conZeroOneOrderIso`), and the associated cardinal identities.

**Main declarations**

- `WithBotTop.orderEmbedding`, `WithBotTop.dualOrderIso`, `WithBotTop.orderIsoCongr`: canonical interior order embedding $L \hookrightarrow_o \mathrm{B}(L)$, order-duality isomorphism $(\mathrm{B}(L))^d \simeq_o \mathrm{B}(L^d)$, and functorial transport of order isomorphisms.
- `WithBotTop.liftPFilter`, `WithBotTop.unliftPFilter`, `WithBotTop.pfilterEquiv`, `WithBotTop.idealEquiv`: filter lifting/unlifting and canonical bijections for filters and ideals of `WithBotTop L`.
- `WithBotTop.inf_eq_bot_iff`, `WithBotTop.sup_eq_top_iff`: meet-irreducibility of $\bot$ and join-irreducibility of $\top$ in `WithBotTop L`.
- `WithBotTop.liftCon`, `WithBotTop.collapseMiddleCon`, `WithBotTop.restrictCon`, `WithBotTop.conZeroOneOrderIso`: lifting and restricting lattice congruences on `WithBotTop L`, the three-block middle-collapse $01$-congruence, and the canonical order isomorphism $\mathrm{Con}(L) \simeq_o \mathrm{Con}_{01}(\mathrm{B}(L))$.
- `Cardinal.mk_withBotTop`, `Cardinal.mk_pfilter_withBotTop`, `Cardinal.mk_ideal_withBotTop`, `Cardinal.mk_conZeroOne_withBotTop`: cardinal identities for elements, filters, ideals, and $01$-congruences of `WithBotTop L`.
- `WithBotTop.exists_nontrivial_collapseMiddleCon`: non-vacuity witness exhibiting a nontrivial $01$-congruence on `WithBotTop Bool`.

**Literature-linked results**

- *theorem, exact match* — Order-dual isomorphism, filter/ideal equivalences, and 01-congruence lifting isomorphism Con(L) ≃o Con_{01}(L_{01}). (6 declarations; Grätzer 2011; Davey & Priestley 2002)
- *theorem, exact match* — Bijective correspondence between congruences of L and 01-congruences of L_{01}, and filter/ideal/congruence cardinality formulas. (6 declarations; Grätzer 2011; Davey & Priestley 2002)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*


### Zero-Distributive Lattices and Disjointness Polars

`PaperLib.Order.Lattice.ZeroDistributive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/ZeroDistributive.lean) · 73 public theorems · 7 definitions · 890 lines

This module formalizes $0$-distributive lattices (`IsZeroDistributive`), transfer results along injective `⊥`-preserving lattice homomorphisms and order isomorphisms, canonical instances on distributive lattices, products, dependent function spaces, principal lower intervals, `WithTop`, `WithBot`, sublattices containing `⊥`, and ideals, together with disjointness polar ideals (`Order.disjointIdeal`) and their correspondence with the formal concept lattice `Concept L L (Disjoint : L → L → Prop)`.

**Main declarations**

- `IsZeroDistributive`, `isZeroDistributive_iff`, `IsZeroDistributive.disjoint_sup_left`, `IsZeroDistributive.disjoint_sup_right`, `IsZeroDistributive.disjoint_sup_left_iff`, `IsZeroDistributive.disjoint_sup_right_iff`, `IsZeroDistributive.sup_inf_eq_bot`, `IsZeroDistributive.inf_sup_eq_bot`, `IsZeroDistributive.finsetSup_inf_eq_bot`, `IsZeroDistributive.inf_finsetSup_eq_bot`: typeclass and disjointness calculus for $0$-distributive lattices.
- `IsZeroDistributive.of_injective`, `OrderIso.isZeroDistributive`, `OrderIso.isZeroDistributive_iff`: pullback along `⊥`-preserving injective lattice homomorphisms and invariance under order isomorphisms.
- `DistribLattice.toIsZeroDistributive`, `Prod.instIsZeroDistributive`, `Pi.instIsZeroDistributive`, `Set.Iic.instIsZeroDistributive`, `WithTop.instIsZeroDistributive`, `WithBot.instIsZeroDistributive`, `Sublattice.isZeroDistributive_of_bot_mem`, `Order.Ideal.isZeroDistributive`, `Order.Ideal.instIsZeroDistributive`: canonical instances and inheritance for sublattices and ideals.
- `Order.disjointIdeal`, `Order.coe_disjointIdeal`, `Order.mem_disjointIdeal_iff`, `Order.disjointIdeal_anti`, `Order.disjointIdeal_empty`, `Order.disjointIdeal_univ`, `Order.subset_disjointIdeal_disjointIdeal`, `Order.disjointIdeal_disjointIdeal_disjointIdeal`, `Order.inf_eq_bot_iff_le_disjointIdeal`: disjointness polar ideals, Galois closure properties, and ideal-pseudocomplement adjunction.
- `Order.lowerPolar_disjoint_eq_upperPolar`, `Order.isIntent_disjoint_iff_isExtent`, `Order.isIdeal_of_isExtent_disjoint`, `Order.isIdeal_of_isIntent_disjoint`, `Order.IsClosedDisjointIdeal`, `Order.disjointExtentOrderIsoConcept`, `Order.disjointExtentOrderIsoClosedIdeal`, `Order.closedDisjointIdealDualOrderIso`, `Order.conceptDisjointSwapOrderIso`: order isomorphism between disjointness-extent ideals and `Concept L L (Disjoint : L → L → Prop)`, and the order-reversing involution on closed disjointness ideals.
- `IsZeroDistributive.exists_nontrivial`, `Order.exists_nontrivial_disjointIdeal_proper`, `Order.exists_intermediate_concept_disjoint`, `Set.Iic.exists_nontrivial_isZeroDistributive`, `WithTop.exists_nontrivial_isZeroDistributive`, `Sublattice.exists_nontrivial_isZeroDistributive`, `Order.Ideal.exists_nontrivial_isZeroDistributive`: concrete nontrivial witnesses on `Bool`, `Fin 2 → Bool`, `Set.Iic`, `WithTop`, sublattices, and ideals.

**Literature-linked results**

- *theorem, exact match* — 0-distributive lattices (a ∧ b = 0 and a ∧ c = 0 imply a ∧ (b ∨ c) = 0), disjointness polar ideals A^⊥, and their isomorphism with the concept lattice of the disjointness relation. (5 declarations; Grätzer 2011; Davey & Priestley 2002)
- *theorem, exact match* — Characterization of 0-distributivity via ideal closure of disjointness polars and Galois polarity closure properties of A^⊥. (5 declarations; Grätzer 2011; Davey & Priestley 2002)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*


### Lattice Congruences, Chain Joins, Zero-One Congruences, and Simple Lattices

`PaperLib.Order.Lattice.ZeroOneCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Lattice/ZeroOneCongruence.lean) · 58 public theorems · 10 definitions · 685 lines

This module develops the complete lattice structure on the type `LatticeCon L` of lattice congruences of a lattice `L`, Grätzer's ascending chain characterization of arbitrary congruence joins, order-duality and sublattice restriction of congruences, the complete lattices of $0$-, $1$-, and $01$-congruences on bounded lattices, $0$-regularity, simple lattices, and cardinal characterizations.

**Main declarations**

- `LatticeCon.instFunLike`, `LatticeCon.ext`, `LatticeCon.instPartialOrder`, `LatticeCon.instBoundedOrder`, `LatticeCon.instCompleteLattice`: relation coercion, extensionality, relational-inclusion partial order, bounded order, and complete lattice structure on `LatticeCon L`.
- `LatticeCon.SupChain`, `LatticeCon.sSup_iff_chain`, `LatticeCon.dualOrderIso`, `LatticeCon.restrict`: Grätzer's finite ascending chain characterization of congruence joins, order duality $\mathrm{Con}(L^{\mathrm{op}}) \simeq_o \mathrm{Con}(L)$, and sublattice restriction.
- `LatticeCon.IsZeroCon`, `LatticeCon.IsOneCon`, `LatticeCon.IsZeroOneCon`, `LatticeCon.instCompleteLatticeSubtypeIsZeroCon`, `LatticeCon.instCompleteLatticeSubtypeIsOneCon`, `LatticeCon.instCompleteLatticeSubtypeIsZeroOneCon`: $0$-, $1$-, and $01$-congruences and their complete lattice structures.
- `IsZeroRegular`, `IsSimpleLattice`, `LatticeCon.isSimpleOrder_iff`, `isSimpleLattice_iff_card_le_two`, `isSimpleLattice_iff_card_eq_two`: $0$-regular and simple lattices and their cardinal characterizations.

**Literature-linked results**

- *theorem, exact match* — Congruence join chains, 0-/1-/01-congruences on bounded lattices, 0-regularity, and simple lattices. (8 declarations; Grätzer 2011; Funayama & Nakayama 1942; Burris & Sankappanavar 1981)
- *theorem, exact match* — Grätzer's finite-chain characterization of arbitrary congruence joins, complete-lattice closure of 0-/1-/01-congruences, and characterization of simple lattices. (6 declarations; Grätzer 2011; Funayama & Nakayama 1942; Burris & Sankappanavar 1981)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Funayama & Nakayama 1942](https://doi.org/10.3792/pia/1195573786), *On the distributivity of a lattice of lattice-congruences*


