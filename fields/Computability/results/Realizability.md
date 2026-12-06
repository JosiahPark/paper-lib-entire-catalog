# Realizability

Area `PaperLib.Computability.Realizability` of DeepMind's PaperLib: 7 modules, 586 public theorems, 242 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Assembly` | 142 | Categories of Assemblies, Modest and Partitioned Assemblies, and Cartesian Closure |
| `Covers` | 29 | Assembly Embedding, Epimorphic Covers, and Canonical Partitioned Covers |
| `Defs` | 161 | Partial Combinatory Algebras, Elementary Subalgebras, and Combinatory Completeness |
| `Kleene` | 62 | Kleene's First and Second Partial Combinatory Algebras |
| `Logic` | 117 | Realizability Predicates, Heyting Algebras, and Quantifier Adjunctions |
| `Projectivity` | 13 | External and Internal Projectivity of Partitioned Assemblies |
| `Topos` | 62 | Relative Realizability Categories and Binary Products |

### Categories of Assemblies, Modest and Partitioned Assemblies, and Cartesian Closure

`PaperLib.Computability.Realizability.Assembly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Realizability/Assembly.lean) · 142 public theorems · 49 definitions · 1,122 lines

This module develops assemblies over a partial combinatory algebra (`Assembly`), their equivalent formulations via inhabited existence predicates (`Assembly.existencePred`, `Assembly.ofExistencePred`) and multi-valued partial representations (`Assembly.multiRep`), modest and partitioned assemblies (`Assembly.IsModest`, `Assembly.IsPartitioned`), relative tracked morphisms (`Assembly.Tracks`, `AssemblyHom`), the category of assemblies (`AsmCat`), the full and faithful codiscrete embedding (`Assembly.nabla`, `AsmCat.nablaFunctor`), the natural-number assembly (`Assembly.natAsm`) and constancy of every morphism $\nabla \mathbb{N} \to N$ over nontrivial PCAs, terminal, initial, binary product, indexed dependent coproduct, and binary coproduct assemblies, and the exponential assembly (`Assembly.expAsm`) establishing Cartesian closure (`Assembly.evalHom`, `Assembly.curryEquiv`).

**Main declarations**

- `Realizability.Assembly`, `Realizability.Assembly.existencePred`, `Realizability.Assembly.ofExistencePred`, `Realizability.Assembly.multiRep`: assemblies, existence predicates $\mathsf{E}_S$, and multi-valued partial representations $\delta_S$.
- `Realizability.Assembly.IsModest`, `Realizability.Assembly.IsPartitioned`, `Realizability.Assembly.IsPartitioned.realizerOf`: modest and partitioned assemblies, characterizations, and canonical realizer extraction.
- `Realizability.Assembly.TracksInPCA`, `Realizability.Assembly.Tracks`, `Realizability.AssemblyHom`, `Realizability.AsmCat`: ambient and relative tracking predicates, tracked assembly morphisms, and the category $\mathsf{Asm}(A, A')$.
- `Realizability.Assembly.nabla`, `Realizability.Assembly.nablaHomEquiv`, `Realizability.AsmCat.nablaFunctor`, `Realizability.AsmCat.nablaFunctorFullyFaithful`: full and faithful codiscrete assembly functor $\nabla$.
- `Realizability.Assembly.natAsm`, `Realizability.Assembly.isPartitioned_natAsm`, `Realizability.Assembly.isModest_natAsm`, `Realizability.Assembly.natToNablaHom`, `Realizability.Assembly.eq_of_nablaNat_to_natAsm`, `Realizability.Assembly.not_nonempty_iso_nablaNat_natAsm`: natural-number assembly $N$ vs. $\nabla \mathbb{N}$.
- `Realizability.Assembly.unitAsm`, `Realizability.Assembly.emptyAsm`, `Realizability.Assembly.prodAsm`, `Realizability.Assembly.prodHomEquiv`, `Realizability.Assembly.sigmaAsm`, `Realizability.Assembly.sumAsm`, `Realizability.Assembly.sumHomEquiv`: limits and coproducts.
- `Realizability.Assembly.expAsm`, `Realizability.Assembly.evalHom`, `Realizability.Assembly.curryHom`, `Realizability.Assembly.uncurryHom`, `Realizability.Assembly.curryEquiv`, `Realizability.Assembly.IsModest.expAsm`: exponential assembly and Cartesian closure.

**Sources**: [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80004-3), *Realizability triposes and toposes*; [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80005-5), *The Effective Topos*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*; [Hofstra 2006](https://doi.org/10.1017/s0305004106009352), *All realizability is relative*; [Hyland 1988](https://doi.org/10.1016/0168-0072(88)90018-8), *A small complete category*; [Robinson & Rosolini 1990](https://doi.org/10.2307/2274658), *Colimit completions and the effective topos*


### Assembly Embedding, Epimorphic Covers, and Canonical Partitioned Covers

`PaperLib.Computability.Realizability.Covers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Realizability/Covers.lean) · 29 public theorems · 20 definitions · 755 lines

This module constructs the full and faithful product-preserving embedding $\iota : \mathsf{Asm}(A, A') \hookrightarrow \mathsf{RT}(A, A')$ (`Assembly.toRTObj`, `Assembly.toRTObj_prodAsm`, `AssemblyHom.toRTHom`, `Assembly.toRTHomEquiv`, `AsmCat.toRTFunctor`, `AsmCat.toRTFunctorFullyFaithful`), defines covers (`RTFuncRel.IsCover`, `RTHom.IsCover`) and the subobject-classifier object $\Omega$ (`omegaRTObj`), characterizes covers as categorical epimorphisms (`RTHom.IsCover.epi`, `RTHom.isCover_of_epi`, `RTHom.isCover_iff_epi`), and builds the canonical partitioned assembly cover $\varepsilon_X : \iota(\widehat{X}) \to X$ (`RTObj.partCoverAsm`, `RTObj.isPartitioned_partCoverAsm`, `RTObj.partCoverHom`, `RTObj.isCover_partCoverHom`) under standard Lean axioms.

**Main declarations**

- `Realizability.Assembly.toRTObj`, `Realizability.Assembly.toRTObj_prodAsm`, `Realizability.AssemblyHom.toRTFuncRel`, `Realizability.AssemblyHom.toRTHom`, `Realizability.Assembly.ofRTHom`, `Realizability.Assembly.toRTHomEquiv`, `Realizability.AsmCat.toRTFunctor`, `Realizability.AsmCat.toRTFunctorFullyFaithful`, `Realizability.AsmCat.instFullToRTFunctor`, `Realizability.AsmCat.instFaithfulToRTFunctor`: full and faithful embedding of assemblies into $\mathsf{RT}(A, A')$.
- `Realizability.RTFuncRel.IsCover`, `Realizability.RTHom.IsCover`, `Realizability.RTHom.IsCover.id`, `Realizability.RTHom.IsCover.comp`, `Realizability.RTHom.IsCover.of_comp`, `Realizability.RTHom.IsCover.cancel_right`, `Realizability.RTHom.IsCover.epi`: covers and their closure and cancellation properties.
- `Realizability.omegaRTObj`, `Realizability.RTHom.isCover_of_epi`, `Realizability.RTHom.isCover_iff_epi`: subobject-classifier object $\Omega$ and equivalence between covers and epimorphisms.
- `Realizability.RTObj.partCoverAsm`, `Realizability.RTObj.isPartitioned_partCoverAsm`, `Realizability.RTObj.partCoverHom`, `Realizability.RTObj.isCover_partCoverHom`: canonical partitioned assembly cover of any object of $\mathsf{RT}(A, A')$.

**Sources**: [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80004-3), *Realizability triposes and toposes*; [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80005-5), *The Effective Topos*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Robinson & Rosolini 1990](https://doi.org/10.2307/2274658), *Colimit completions and the effective topos*; [Carboni & Vitale 1998](https://doi.org/10.1016/s0022-4049(96)00115-6), *Regular and exact completions*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*; [Frey 2018](https://doi.org/10.1016/j.jpaa.2018.08.012), *Characterizing partitioned assemblies and realizability toposes*


### Partial Combinatory Algebras, Elementary Subalgebras, and Combinatory Completeness

`PaperLib.Computability.Realizability.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Realizability/Defs.lean) · 161 public theorems · 39 definitions · 1,147 lines

This module develops partial combinatory algebras (`PartialCombinatoryAlgebra`), the complete lattice of elementary subalgebras (`ElementarySubPCA`), multivariable partial applicative terms (`PCATerm`) with bracket abstraction and combinatory completeness, two-argument $\eta$-totality, derived combinators, Booleans, pairing and projections, Curry numerals with injectivity on nontrivial carriers, strict fixed-point recursion, and total, graph-model, and strictly partial witnesses.

**Main declarations**

- `Realizability.PartialCombinatoryAlgebra`, `Realizability.PartialCombinatoryAlgebra.kApp`, `Realizability.PartialCombinatoryAlgebra.sApp₁`, `Realizability.PartialCombinatoryAlgebra.sApp₂`, `Realizability.PartialCombinatoryAlgebra.pappPart`, `Realizability.PartialCombinatoryAlgebra.papp₂`, `Realizability.PartialCombinatoryAlgebra.papp₃`: PCA typeclass and helpers.
- `Realizability.ElementarySubPCA`, `Realizability.ElementarySubPCA.instSetLike`, `Realizability.ElementarySubPCA.instCompleteLattice`: elementary sub-PCAs closed under `kComb`, `sComb`, and `papp`, forming a complete lattice.
- `Realizability.PCATerm`, `Realizability.PCATerm.ConstsIn`, `Realizability.PCATerm.eval`, `Realizability.PCATerm.abstractLast`, `Realizability.PCATerm.compile`, `Realizability.PartialCombinatoryAlgebra.abst₁`, `Realizability.PartialCombinatoryAlgebra.abst₂`, `Realizability.PartialCombinatoryAlgebra.abst₃`, `Realizability.PartialCombinatoryAlgebra.etaExpand₂`: applicative terms, bracket abstraction, combinatory completeness, and two-argument $\eta$-totality.
- `Realizability.PartialCombinatoryAlgebra.iComb`, `Realizability.PartialCombinatoryAlgebra.bComb`, `Realizability.PartialCombinatoryAlgebra.trueComb`, `Realizability.PartialCombinatoryAlgebra.falseComb`, `Realizability.PartialCombinatoryAlgebra.pairComb`, `Realizability.PartialCombinatoryAlgebra.pair`, `Realizability.PartialCombinatoryAlgebra.fstComb`, `Realizability.PartialCombinatoryAlgebra.sndComb`, `Realizability.PartialCombinatoryAlgebra.numeral`, `Realizability.PartialCombinatoryAlgebra.isZeroComb`, `Realizability.PartialCombinatoryAlgebra.branchZeroComb`, `Realizability.PartialCombinatoryAlgebra.succComb`, `Realizability.PartialCombinatoryAlgebra.predComb`, `Realizability.PartialCombinatoryAlgebra.numeral_injective`, `Realizability.PartialCombinatoryAlgebra.fixComb`, `Realizability.PartialCombinatoryAlgebra.fixElem`: combinators, pairing, Curry numerals, thunked zero-branching, numeral injectivity, and strict recursion.
- `Realizability.PartialCombinatoryAlgebra.instPartialCombinatoryAlgebraPUnit`, `CombinatoryAlgebra.toPartialCombinatoryAlgebra`, `EngelerBasis.instPartialCombinatoryAlgebraSet`, `Realizability.PartialCombinatoryAlgebra.exists_nontrivial_strict_papp`: PCA witnesses.

**Sources**: [Beeson 1985](https://doi.org/10.1007/978-3-642-68952-9), *Foundations of Constructive Mathematics*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics: An Introduction*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80004-3), *Realizability triposes and toposes*; [Feferman 1975](https://doi.org/10.1007/bfb0062852), *A language and axioms for explicit mathematics*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*


### Kleene's First and Second Partial Combinatory Algebras

`PaperLib.Computability.Realizability.Kleene` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Realizability/Kleene.lean) · 62 public theorems · 55 definitions · 1,227 lines

This module constructs Kleene's first partial combinatory algebra $\mathcal{K}_1$ (`KleeneFirst`) of Gödel-numbered unary partial recursive functions on $\mathbb{N}$ and Kleene's second partial combinatory algebra $\mathcal{K}_2$ (`KleeneSecond`) of continuous prefix-coded partial operators on Baire space $\mathbb{N}^{\mathbb{N}}$, together with the proper elementary subalgebra `KleeneSecond.effectiveSubPCA` of total computable sequences.

**Main declarations**

- `Realizability.KleeneFirst`, `Realizability.KleeneFirst.papp`, `Realizability.KleeneFirst.kCode`, `Realizability.KleeneFirst.sCode`, `Realizability.KleeneFirst.instPartialCombinatoryAlgebra`, `Realizability.KleeneFirst.papp₃_sComb_eq`: Kleene's first PCA.
- `Realizability.KleeneFirst.exists_not_dom_papp`, `Realizability.KleeneFirst.partrec_iff_exists_code_elem`, `Realizability.KleeneFirst.exists_realizer_natFun_iff_computable`, `Realizability.KleeneFirst.realizerToCodeComb`, `Realizability.KleeneFirst.exists_code_of_realizer`: partiality, representation, and Church's Thesis in $\mathcal{K}_1$.
- `Realizability.KleeneSecond`, `Realizability.KleeneSecond.homeomorphSeq`, `Realizability.KleeneSecond.baireOut`, `Realizability.KleeneSecond.papp`, `Realizability.KleeneSecond.kSeq`, `Realizability.KleeneSecond.sSeq`, `Realizability.KleeneSecond.instPartialCombinatoryAlgebra`, `Realizability.KleeneSecond.exists_not_dom_papp`, `Realizability.KleeneSecond.exists_papp_eq_of_isGδ_continuous`: Kleene's second PCA $\mathcal{K}_2$ and representation of $G_\delta$-domain partial continuous maps.
- `Realizability.KleeneSecond.effectiveSubPCA`, `Realizability.KleeneSecond.effectiveSubPCA_ne_top`, `Realizability.KleeneSecond.decodeNumeralComb`, `Realizability.KleeneSecond.encodeNumeralComb`, `Realizability.KleeneSecond.exists_realizer_natFun`, `Realizability.KleeneSecond.exists_effective_realizer_natFun_iff`: effective Baire subalgebra and function representation on Curry numerals in $\mathcal{K}_2$.

**Sources**: [Beeson 1985](https://doi.org/10.1007/978-3-642-68952-9), *Foundations of Constructive Mathematics*; [Kleene & Vesley 1965](https://doi.org/10.1016/s0049-237x(08)x7064-8), *The Foundations of Intuitionistic Mathematics*; [Troelstra 1973](https://doi.org/10.1007/bfb0066739), *Metamathematical Investigation of Intuitionistic Arithmetic and Analysis*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics: An Introduction*; [Kleene 1945](https://doi.org/10.2307/2269016), *On the interpretation of intuitionistic number theory*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*


### Realizability Predicates, Heyting Algebras, and Quantifier Adjunctions

`PaperLib.Computability.Realizability.Logic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Realizability/Logic.lean) · 117 public theorems · 27 definitions · 956 lines

This module develops the predicate logic of assemblies over a partial combinatory algebra (`A`) equipped with an elementary subalgebra (`A' : ElementarySubPCA A`), following van Oosten, *Realizability: An Introduction to its Categorical Side*, Sections 2.2–2.3 and 2.6.9.

**Main declarations**

- `Realizability.rzTruthImp`, `Realizability.rzTruthEntails`: truth-value implication & entailment.
- `Realizability.RzPred`, `Realizability.RzPred.equivFun`, `Realizability.RzPred.Entails`, `Realizability.RzPred.RzEquiv`, `Realizability.rzPredSetoid`, `Realizability.RzPredQuot`, `Realizability.RzPredQuot.instPartialOrder`: realizability predicates and poset reflection.
- `Realizability.RzPred.bot`, `Realizability.RzPred.top`, `Realizability.RzPred.andPred`, `Realizability.RzPred.orPred`, `Realizability.RzPred.impPred`, `Realizability.RzPred.notPred`, `Realizability.RzPred.notNotPred`, `Realizability.RzPredQuot.instHeytingAlgebra`: Heyting connectives, unconditional Heyting algebra instance, and non-Booleanness on `nabla A Bool`.
- `Realizability.RzPred.reindex`, `Realizability.RzPred.Entails.reindex_hom`, `Realizability.RzPred.forallPred`, `Realizability.RzPred.existsPred`, `Realizability.RzPred.entails_forallPred_iff`, `Realizability.RzPred.existsPred_entails_iff`, `Realizability.RzPred.forallUnary`, `Realizability.RzPred.existsUnary`, `Realizability.RzPred.IsNotNotDense`, `Realizability.RzPred.isNotNotDense_iff_forall_nonempty`, `Realizability.Assembly.IsPartitioned.rzTruthEntails_forallUnary_existsUnary`, `Realizability.RzPred.eqPred`: substitution, quantifiers, `¬¬`-density, choice, and equality.

**Sources**: [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80004-3), *Realizability triposes and toposes*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [Pitts 1999](https://doi.org/10.1016/s1571-0661(04)00107-0), *Tripos Theory in Retrospect*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*


### External and Internal Projectivity of Partitioned Assemblies

`PaperLib.Computability.Realizability.Projectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Realizability/Projectivity.lean) · 13 public theorems · 17 definitions · 895 lines

This module proves that every partitioned assembly embeds as an externally and internally projective object in the relative realizability category $\mathsf{RT}(A, A')$. Externally, every morphism from $\iota(P)$ lifts across any cover (`Assembly.IsPartitioned.exists_lift_of_isCover`), making $\iota(P)$ categorically projective (`Assembly.IsPartitioned.projective_toRTObj`) and equipping $\mathsf{RT}(A, A')$ with enough projectives (`RTObj.partCoverPresentation`, `RTObj.instEnoughProjectives`). Internally, for any partitioned assembly `P`, the exponential object $X^{\iota(P)}$ (`RTObj.expPartitioned`) satisfies the Cartesian-closed currying adjunction (`RTObj.evalPartitionedHom`, `RTObj.curryPartitionedEquiv`), its functorial action preserves covers (`RTObj.expPartitionedMap`, `RTObj.isCover_expPartitionedMap`), and parametrized morphisms lift globally over partitioned contexts (`Assembly.IsPartitioned.exists_prod_lift_of_isCover`) and locally over arbitrary contexts (`Assembly.IsPartitioned.exists_local_prod_lift_of_isCover`) under standard Lean axioms.

**Main declarations**

- `Realizability.Assembly.IsPartitioned.exists_lift_of_isCover`, `Realizability.Assembly.IsPartitioned.projective_toRTObj`, `Realizability.RTObj.partCoverPresentation`, `Realizability.RTObj.instEnoughProjectives`: external projectivity of partitioned assemblies and enough projectives in $\mathsf{RT}(A, A')$.
- `Realizability.RTObj.expPartitioned`, `Realizability.RTObj.evalPartitionedHom`, `Realizability.RTObj.curryPartitionedHom`, `Realizability.RTObj.uncurryPartitionedHom`, `Realizability.RTObj.curryPartitionedEquiv`, `Realizability.RTObj.curryPartitionedHom_comp_prodMap`: exponential objects $X^{\iota(P)}$ and currying equivalence.
- `Realizability.RTObj.expPartitionedMap`, `Realizability.RTObj.isCover_expPartitionedMap`, `Realizability.RTObj.comp_uncurryPartitionedHom`, `Realizability.Assembly.IsPartitioned.exists_prod_lift_of_isCover`, `Realizability.Assembly.IsPartitioned.exists_local_prod_lift_of_isCover`: preservation of covers by $(-)^{\iota(P)}$ and internal projectivity.

**Sources**: [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80004-3), *Realizability triposes and toposes*; [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80005-5), *The Effective Topos*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Robinson & Rosolini 1990](https://doi.org/10.2307/2274658), *Colimit completions and the effective topos*; [Carboni & Vitale 1998](https://doi.org/10.1016/s0022-4049(96)00115-6), *Regular and exact completions*; [Frey 2018](https://doi.org/10.1016/j.jpaa.2018.08.012), *Characterizing partitioned assemblies and realizability toposes*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*


### Relative Realizability Categories and Binary Products

`PaperLib.Computability.Realizability.Topos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Realizability/Topos.lean) · 62 public theorems · 35 definitions · 938 lines

This module constructs the relative realizability category $\mathsf{RT}(A, A')$ (`RTObj`, `RTHom`) over a partial combinatory algebra `A` equipped with an elementary sub-PCA `A'`, proves reflexivity, transitivity, and symmetry of relative entailment on strict extensional functional relations (`RTFuncRel.Entails.refl`, `RTFuncRel.Entails.trans`, `RTFuncRel.Entails.symm`), defines relational identities and composition (`RTFuncRel.id`, `RTFuncRel.comp`), equips `RTObj A'` with its category structure (`RTObj.instCategory`), and constructs binary products (`RTObj.prodObj`, `RTObj.fstRTHom`, `RTObj.sndRTHom`, `RTObj.prodLiftRTHom`, `RTObj.prodHomEquiv`, `RTObj.prodMapRTHom`) under standard Lean axioms.

**Main declarations**

- `Realizability.RTObj`, `Realizability.RTObj.extent`, `Realizability.RTObj.extentLeftComb`, `Realizability.RTObj.extentRightComb`: objects of $\mathsf{RT}(A, A')$, existence predicates $\mathsf{E}_X(x) = (x =_X x)$, and left/right extent combinators in `A'`.
- `Realizability.RTFuncRel`, `Realizability.RTFuncRel.Entails`, `Realizability.RTFuncRel.Entails.symm`, `Realizability.RTFuncRel.instSetoid`, `Realizability.RTFuncRel.id`, `Realizability.RTFuncRel.comp`: strict extensional functional relations, symmetric entailment, identity, and relational composition.
- `Realizability.RTHom`, `Realizability.RTHom.mk`, `Realizability.RTHom.id`, `Realizability.RTHom.comp`, `Realizability.RTObj.instCategory`: entailment-equivalence classes of functional relations and the category $\mathsf{RT}(A, A')$.
- `Realizability.RTObj.prodObj`, `Realizability.RTObj.fstFuncRel`, `Realizability.RTObj.sndFuncRel`, `Realizability.RTObj.prodLiftFuncRel`, `Realizability.RTObj.fstRTHom`, `Realizability.RTObj.sndRTHom`, `Realizability.RTObj.prodLiftRTHom`, `Realizability.RTObj.prodHomEquiv`, `Realizability.RTObj.prodMapRTHom`: binary products and product functoriality in $\mathsf{RT}(A, A')$.

**Sources**: [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80004-3), *Realizability triposes and toposes*; [van Oosten 2008](https://doi.org/10.1016/s0049-237x(08)80005-5), *The Effective Topos*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*; [Hofstra 2006](https://doi.org/10.1017/s0305004106009352), *All realizability is relative*


