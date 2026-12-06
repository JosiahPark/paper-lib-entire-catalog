# Operad

Area `PaperLib.CategoryTheory.Operad` of DeepMind's PaperLib: 19 modules, 962 public theorems, 373 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 47 | Endomorphism Operads, Single-Object Deloopings, and Categories of Operadic Algebras |
| `Associative` | 63 | The Coordinate-Free Symmetric Associative Operad and Monoid Algebras |
| `Basic` | 75 | Symmetric Operads, Symmetric-Sequence Realization, and Finite Products |
| `CatWiringAlgebra` | 21 | Equivalence Between Category Wiring Algebras and Small Categories |
| `CatWiringOperad` | 17 | The Category Wiring Operad and Small Categories |
| `ColoredOperad` | 77 | Colored Symmetric Operads, Endomorphism Operads, and Colored Set Algebras |
| `Commutative` | 48 | Algebras over the Commutative and Associative Operads as Monoid Categories |
| `DGOperad` | 38 | Differential Graded Linear Operads and Cooperads |
| `Free` | 54 | Free Symmetric Operads, the Free–Forgetful Adjunction, and Magma Separation |
| `KoszulDuality` | 35 | Koszul Duality for Differential Graded Linear Operads |
| `MonoidalMulticategory` | 95 | Planar Multicategories, Algebras, and Iterated Monoidal Tensor Products |
| `Multicategory` | 74 | Coordinate-Free Symmetric Multicategories, Multifunctors, and Representable Examples |
| `OfMonoidalMulticategory` | 24 | Underlying Planar Multicategories of Monoidal Categories |
| `OperadConvolution` | 30 | Operadic Convolution Pre-Lie and Differential Graded Lie Algebra |
| `OperadTwisting` | 29 | Operadic Twisting Morphisms, Functoriality, and Arity-One Equivalence |
| `PartialComposition` | 52 | Markl Partial Composition Calculus for Symmetric Operads |
| `StrictSymmetric` | 49 | Underlying Colored Operads of Small Strict Symmetric Monoidal Categories |
| `Suboperad` | 37 | Suboperads and Partial-Composition Closure |
| `SyntaxTree` | 97 | Coordinate-Free Species, Operadic Congruences, Quotient Operads, and Syntax Trees |

### Endomorphism Operads, Single-Object Deloopings, and Categories of Operadic Algebras

`PaperLib.CategoryTheory.Operad.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/Algebra.lean) · 47 public theorems · 25 definitions · 833 lines

This module develops the representation theory of coordinate-free symmetric operads inside arbitrary coordinate-free symmetric multicategories: endomorphism operads `Operad.ofMulticategoryEnd`, single-object delooping multicategories `OperadSingleObj`, categories of operadic algebras `Operad.Alg O C`, the equivalence `Operad.algMultifunctorEquiv` with multifunctors out of `OperadSingleObj O`, faithful and conservative forgetful functors to `UnderlyingCat C`, contravariant restriction along operad morphisms and covariant pushforward along multifunctors, and the equivalence of algebras over the initial operad `Operad.idOperad` with `UnderlyingCat C`.

**Main declarations**

- `CategoryTheory.Operad.ofMulticategoryEnd`, `CategoryTheory.Operad.ofMulticategoryEnd_type_eq`, `CategoryTheory.Operad.ofMulticategoryEndTypeIso`, `CategoryTheory.Operad.semimoduleEnd`: endomorphism operads in arbitrary symmetric multicategories, comparison with `Operad.typeEnd`, and multilinear endomorphism operads of semimodules.
- `CategoryTheory.OperadSingleObj`, `CategoryTheory.OperadSingleObj.star`, `CategoryTheory.OperadSingleObj.instSymmetricMulticategory`, `CategoryTheory.OperadSingleObj.map`, `CategoryTheory.Operad.ofMulticategoryEndSingleObjIso`: single-object delooping symmetric multicategory `BO` of an operad `O`, functoriality in operad morphisms, and the canonical operad isomorphism `End_{BO}(*) ≅ O`.
- `CategoryTheory.Operad.Alg`, `CategoryTheory.Operad.Alg.Hom`, `CategoryTheory.Operad.Alg.instCategory`, `CategoryTheory.Operad.TypeAlg`, `CategoryTheory.Operad.SemimoduleAlg`, `CategoryTheory.Operad.Alg.ofTypeEndHom`, `CategoryTheory.Operad.Alg.toTypeEndHom`, `CategoryTheory.Operad.Alg.type_map_act_iff`, `CategoryTheory.Operad.Alg.mkTypeHom`: categories of `O`-algebras in any symmetric multicategory and specialized `Type v` / `SemimoduleCat.{v} R` interfaces.
- `CategoryTheory.Operad.Alg.ofEndHom`, `CategoryTheory.Operad.Alg.toEndHom`, `CategoryTheory.Operad.algStructEquivHomEnd`, `CategoryTheory.Operad.typeAlgStructEquivHomTypeEnd`, `CategoryTheory.Operad.algMultifunctorEquiv`: bijection between `O`-algebra structures on `X` and operad morphisms `O ⟶ End_C(X)`, and equivalence `Operad.Alg O C ≌ Multifunctor (OperadSingleObj O) C`.
- `CategoryTheory.Operad.Alg.forget`, `CategoryTheory.Operad.Alg.instFaithfulForget`, `CategoryTheory.Operad.Alg.instReflectsIsomorphismsForget`, `CategoryTheory.Operad.Alg.restrict`, `CategoryTheory.Operad.Alg.pushforward`, `CategoryTheory.Operad.idOperadAlgEquiv`: faithful and conservative forgetful functor, contravariant restriction, covariant pushforward, and equivalence `Operad.Alg Operad.idOperad C ≌ UnderlyingCat C`.

**Sources**: [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*


### The Coordinate-Free Symmetric Associative Operad and Monoid Algebras

`PaperLib.CategoryTheory.Operad.Associative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/Associative.lean) · 63 public theorems · 21 definitions · 983 lines

This module constructs the coordinate-free symmetric associative operad `Operad.assoc` whose `I`-ary operations are linear orders on `I`, its nontrivial involutive order-reversal automorphism `Operad.assocOp`, its `(Equiv.Perm (Fin n))ᵐᵒᵖ`-equivariant standard arity identification with `Equiv.Perm (Fin n)` of factorial cardinality `n!`, and the classification of `assoc`-algebra structures on a carrier `A : Type v` (`assoc.{v} ⟶ typeEnd A`) as `Monoid A` structures together with morphism preservation, commutative factorization through `Operad.comm`, opposite-monoid compatibility along `assocOp`, and the `Equiv.Perm (Fin 3)` separation witness proving `¬ Nonempty (assoc.{v} ≅ comm.{v})`.

**Main declarations**

- `CategoryTheory.Operad.pullbackLinearOrder`, `CategoryTheory.Operad.sigmaLexLinearOrder`, `CategoryTheory.Operad.dualLinearOrder`, `CategoryTheory.Operad.assoc`: pullback, lexicographic, and dual linear orders, assembling into the coordinate-free associative operad `assoc`.
- `CategoryTheory.Operad.assocStdOp`, `CategoryTheory.Operad.assocOp`, `CategoryTheory.Operad.assocOp_comp_assocOp`, `CategoryTheory.Operad.assocOpIso`, `CategoryTheory.Operad.assocOp_ne_id`: standard `Fin n` order operation, order-reversal involution `assoc ⟶ assoc`, and nontriviality on `Fin 2`.
- `CategoryTheory.Operad.orderIsoFin`, `CategoryTheory.Operad.assocArityEquivPerm`, `CategoryTheory.Operad.assocArityEquivULiftPerm`, `CategoryTheory.Operad.natCard_assoc_arity`: canonical increasing enumeration `Fin (Nat.card I) ≃ I`, right-`(Equiv.Perm (Fin n))ᵐᵒᵖ`-equivariant permutation realization, and factorial arity count `Nat.card (assoc.{v}.Op (Fin n)) = n.factorial`.
- `CategoryTheory.Operad.orderedProd`, `CategoryTheory.Operad.assocToTypeEndOfMonoid`, `CategoryTheory.Operad.monoidOfAssocToTypeEnd`, `CategoryTheory.Operad.assocHomTypeEndEquivMonoid`, `CategoryTheory.Operad.map_assocToTypeEndOfMonoid_iff`: equivalence between `assoc ⟶ typeEnd A` and `Monoid A` and characterization of monoid homomorphisms.
- `CategoryTheory.Operad.commToTypeEndOfCommMonoid`, `CategoryTheory.Operad.toComm_comp_commToTypeEndOfCommMonoid`, `CategoryTheory.Operad.exists_toComm_comp_eq_assocToTypeEndOfMonoid_iff`, `CategoryTheory.Operad.monoidOfAssocOpComp_mul`, `CategoryTheory.Operad.assocOp_comp_assocToTypeEndOfMonoid`, `CategoryTheory.Operad.not_exists_toComm_comp_perm_fin3`, `CategoryTheory.Operad.not_nonempty_iso_assoc_comm`: compatibility with `Operad.comm` and `MulOpposite`, and non-isomorphism `assoc ≇ comm` witnessed on `Equiv.Perm (Fin 3)`.

**Literature-linked results**

- *theorem, close match* — Nontriviality of the opposite-multiplication automorphism of Ass and non-isomorphism between the symmetric associative and commutative operads. (2 declarations; Loday & Vallette 2012)

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*


### Symmetric Operads, Symmetric-Sequence Realization, and Finite Products

`PaperLib.CategoryTheory.Operad.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/Basic.lean) · 75 public theorems · 22 definitions · 903 lines

This module develops single-colored coordinate-free symmetric operads in `Type v` indexed over arbitrary finite input sets `{I : Type} [Finite I]`, their category of morphisms, their faithful and conservative forgetful realization into symmetric sequences `TauCeti.FiniteBijection ⥤ Type v`, their universal limits and canonical examples (initial identity operad, terminal commutative operad, positive commutative suboperad, and Hadamard binary products), and strict pairwise non-isomorphism witnesses across arities and nontrivial endomorphism operads.

**Main declarations**

- `CategoryTheory.Operad`: coordinate-free symmetric operads with finite-set-indexed operations `Op I`, unary identity `unit`, contravariant bijection action `reindex`, and simultaneous composition `comp`.
- `CategoryTheory.Operad.reindexEquiv`, `CategoryTheory.Operad.arity`, `CategoryTheory.Operad.instMulActionPermOp`, `CategoryTheory.Operad.typeEnd`: reindexing equivalences, standard finite arities `O.Op (Fin n)`, right symmetric group action by `(Equiv.Perm I)ᵐᵒᵖ`, and set-theoretic endomorphism operad `(I → X) → X`.
- `CategoryTheory.Operad.Hom`, `CategoryTheory.Operad.instCategory`, `CategoryTheory.Operad.isoMk`, `CategoryTheory.Operad.isoOfBijective`: morphisms, category instance `Category.{max 1 v} Operad.{v}`, and componentwise isomorphism constructors.
- `CategoryTheory.Operad.toSymmetricSeq`, `CategoryTheory.Operad.toSymmetricSeqFunctor`, `CategoryTheory.Operad.Hom.ext_arity`, `CategoryTheory.Operad.isIso_iff_bijective_arity`, `CategoryTheory.Operad.instFaithfulToSymmetricSeqFunctor`, `CategoryTheory.Operad.instReflectsIsomorphismsToSymmetricSeqFunctor`: faithful and conservative forgetful functor `Operad.{v} ⥤ (TauCeti.FiniteBijection ⥤ Type v)`.
- `CategoryTheory.Operad.idOperad`, `CategoryTheory.Operad.isInitialIdOperad`, `CategoryTheory.Operad.comm`, `CategoryTheory.Operad.isTerminalComm`, `CategoryTheory.Operad.commPos`, `CategoryTheory.Operad.commPosInclusion`, `CategoryTheory.Operad.not_isIso_commPosInclusion`, `CategoryTheory.Operad.hadamard`, `CategoryTheory.Operad.hadamardIsLimit`, `CategoryTheory.Operad.not_nonempty_iso_idOperad_typeEnd`, `CategoryTheory.Operad.not_nonempty_iso_commPos_typeEnd`, `CategoryTheory.Operad.pairwise_not_nonempty_iso`: initial, terminal, positive commutative, and Hadamard product operads, yielding `HasInitial`, `HasTerminal`, `HasBinaryProducts`, and `HasFiniteProducts` on `Operad.{v}`, together with strict pairwise non-isomorphism witnesses.

**Sources**: [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Equivalence Between Category Wiring Algebras and Small Categories

`PaperLib.CategoryTheory.Operad.CatWiringAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/CatWiringAlgebra.lean) · 21 public theorems · 7 definitions · 1,034 lines

This module establishes the categorical equivalence `CategoryTheory.catWiringAlgEquivSmallCatOn : CatWiringAlg.{u, v} O ≌ SmallCatOn.{u, v} O` between planar algebras of `CatWiringOperad O` in `OfMonoidal (Type v)` and small category structures with object type `O`, together with the nontrivial two-object witness `CategoryTheory.twoPointCatWiringAlg` on `Bool`.

**Main declarations**

- `CategoryTheory.algToSmallCatOn`: converts a `CatWiringAlg.{u, v} O` into a `SmallCatOn.{u, v} O`.
- `CategoryTheory.smallCatOnToAlg`: converts a `SmallCatOn.{u, v} O` into a `CatWiringAlg.{u, v} O`.
- `CategoryTheory.algToSmallCatOn_roundtrip`: strict roundtrip identity `smallCatOnToAlg (algToSmallCatOn A) = A`.
- `CategoryTheory.catWiringAlgEquivSmallCatOn`: equivalence of categories `CatWiringAlg.{u, v} O ≌ SmallCatOn.{u, v} O`.
- `CategoryTheory.twoPointHom`, `CategoryTheory.twoPointSmallCatOn`, `CategoryTheory.twoPointCatWiringAlg`, `CategoryTheory.twoPointCatWiringAlg_nontrivial`: non-degenerate two-object witness on `Bool`.

**Sources**: [Yau 2018](https://doi.org/10.1007/978-3-319-95001-3), *Operads of Wiring Diagrams*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Yau 2016](https://doi.org/10.1090/gsm/170), *Colored Operads*


### The Category Wiring Operad and Small Categories

`PaperLib.CategoryTheory.Operad.CatWiringOperad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/CatWiringOperad.lean) · 17 public theorems · 8 definitions · 675 lines

This module constructs the colored planar operad `CategoryTheory.CatWiringOperad` on object pairs `(src, tgt) : O × O`, defines small category structures `CategoryTheory.SmallCatOn O` with fixed object type `O` and the algebra category `CategoryTheory.CatWiringAlg O`, and proves `CategoryTheory.SmallCatOn.evalChain_family`, showing that iterated chain composition intertwines planar substitution with `OfMonoidal.familyTensorHom`.

**Main declarations**

- `CategoryTheory.CatWiringOperad`, `CategoryTheory.CatWiringOperad.ChainMatch`, `CategoryTheory.CatWiringOperad.instPlanarMulticategory`: objects `(src, tgt) : O × O`, path-matching predicate `ChainMatch`, and planar multicategory structure on `CatWiringOperad O`.
- `CategoryTheory.CatWiringOperad.idOp`, `CategoryTheory.CatWiringOperad.compOp`: nullary identity and binary composition wiring diagrams.
- `CategoryTheory.CatWiringAlg`: planar algebras of `CatWiringOperad.{u} O` valued in `OfMonoidal (Type v)`.
- `CategoryTheory.SmallCatOn`, `CategoryTheory.SmallCatOn.Functor`, `CategoryTheory.SmallCatOn.instCategory`: small category structures with fixed object type `O` and identity-on-objects functors.
- `CategoryTheory.SmallCatOn.evalChain`, `CategoryTheory.SmallCatOn.evalChain_family`: iterated chain evaluation in a `SmallCatOn O` and compatibility with simultaneous planar substitution.

**Sources**: [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Yau 2016](https://doi.org/10.1090/gsm/170), *Colored Operads*; [Yau 2018](https://doi.org/10.1007/978-3-319-95001-3), *Operads of Wiring Diagrams*


### Colored Symmetric Operads, Endomorphism Operads, and Colored Set Algebras

`PaperLib.CategoryTheory.Operad.ColoredOperad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/ColoredOperad.lean) · 77 public theorems · 34 definitions · 1,473 lines

This module develops multi-colored symmetric operads (`CategoryTheory.ColoredOperad`), their categories of color-fixing morphisms, pullback functors along color maps, the Grothendieck-type total category of colored operads (`CategoryTheory.SigmaColoredOperad`), and set-valued colored operad algebras together with multi-colored endomorphism operads (`CategoryTheory.ColoredOperad.endOperad` and `CategoryTheory.ColoredOperad.SetAlgebra`).

**Main declarations**

- `CategoryTheory.FreeSymMonCat.ofFn`, `CategoryTheory.FreeSymMonCat.profileTensor`, `CategoryTheory.FreeSymMonCat.profilePerm`, `CategoryTheory.FreeSymMonCat.profileTensorHom`, `CategoryTheory.FreeSymMonCat.flattenColors`, `CategoryTheory.FreeSymMonCat.flattenProfiles`: tuple-indexed input profiles, iterated tensor flattening, block permutations, and nested profile flattening in `FreeSymMonCat C`.
- `CategoryTheory.ColoredOperad`, `CategoryTheory.ColoredOperad.Hom`, `CategoryTheory.ColoredOperad.comap`, `CategoryTheory.ColoredOperad.comapFunctor`, `CategoryTheory.SigmaColoredOperad`: colored symmetric operads, their category `Opd_C`, base-change functors `f^*`, and the total category `Opd`.
- `CategoryTheory.ColoredOperad.ProfileProd`, `CategoryTheory.ColoredOperad.endOperad`, `CategoryTheory.ColoredOperad.SetAlgebra`, `CategoryTheory.ColoredOperad.SetAlgebra.equivEndHom`: profile-indexed products, multi-colored endomorphism operads, set algebras over a colored operad, their category of homomorphisms, and the canonical equivalence between algebra structures on `X` and operad morphisms `O ⟶ endOperad X`.

**Sources**: [Yau 2016](https://doi.org/10.1090/gsm/170), *Colored Operads*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Algebras over the Commutative and Associative Operads as Monoid Categories

`PaperLib.CategoryTheory.Operad.Commutative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/Commutative.lean) · 48 public theorems · 16 definitions · 659 lines

This module completes the classification of set-theoretic algebras over the commutative operad `Operad.comm` and the coordinate-free associative operad `Operad.assoc`:

- on a fixed carrier `A : Type v`, `comm`-algebra structures (`comm.{v} ⟶ typeEnd A`) correspond bijectively to `CommMonoid A` structures, with `comm`-algebra maps coinciding with monoid homomorphisms;
- the categories `Operad.Alg Operad.comm.{v} (Type v)` and `Operad.Alg Operad.assoc.{v} (Type v)` are equivalent to `CommMonCat.{v}` and `MonCat.{v}`, respectively;
- contravariant restriction along `Operad.toComm Operad.assoc.{v}` corresponds to the forgetful inclusion `forget₂ CommMonCat.{v} MonCat.{v}`, contravariant restriction along the order-reversal involution `Operad.assocOp.{v}` corresponds to the opposite-monoid autoequivalence `MonCat.opFunctor.{v}`, and the symmetric group `ULift.{v} (Equiv.Perm (Fin 3))` yields an `assoc`-algebra `permFin3AssocAlg` not isomorphic to any restricted `comm`-algebra.

**Main declarations**

- `CategoryTheory.Operad.commMonoidOfCommToTypeEnd`, `CategoryTheory.Operad.commMonoidOfCommToTypeEnd_commToTypeEndOfCommMonoid`, `CategoryTheory.Operad.commToTypeEndOfCommMonoid_commMonoidOfCommToTypeEnd`, `CategoryTheory.Operad.commHomTypeEndEquivCommMonoid`: mutually inverse correspondence between `comm.{v} ⟶ typeEnd A` and `CommMonoid A`.
- `CategoryTheory.Operad.map_commToTypeEndOfCommMonoid_iff`, `CategoryTheory.Operad.exists_monoidHom_iff_map_commToTypeEndOfCommMonoid`: coincidence of maps commuting with all `comm`-algebra operations and monoid homomorphisms.
- `MonCat.opFunctor`, `MonCat.opOpNatIso`, `MonCat.opEquivalence`: opposite-monoid endofunctor `M ↦ Mᵐᵒᵖ` and self-equivalence `MonCat.{v} ≌ MonCat.{v}`.
- `CategoryTheory.Operad.commAlgToCommMonCat`, `CategoryTheory.Operad.commMonCatToCommAlg`, `CategoryTheory.Operad.commAlgEquivCommMonCat`: categorical equivalence `Operad.Alg Operad.comm.{v} (Type v) ≌ CommMonCat.{v}`.
- `CategoryTheory.Operad.assocAlgToMonCat`, `CategoryTheory.Operad.monCatToAssocAlg`, `CategoryTheory.Operad.assocAlgEquivMonCat`: categorical equivalence `Operad.Alg Operad.assoc.{v} (Type v) ≌ MonCat.{v}`.
- `CategoryTheory.Operad.commAlgRestrictToCommMulEquiv`, `CategoryTheory.Operad.commAlgRestrictToCommIso`, `CategoryTheory.Operad.assocAlgRestrictOpMulEquiv`, `CategoryTheory.Operad.assocAlgRestrictOpIso`, `CategoryTheory.Operad.permFin3AssocAlg`, `CategoryTheory.Operad.not_exists_commAlg_iso_permFin3AssocAlg`: compatibility of operadic restriction with `forget₂ CommMonCat MonCat` and `MonCat.opFunctor`, and non-lifting of the `Equiv.Perm (Fin 3)` `assoc`-algebra along `toComm assoc`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Differential Graded Linear Operads and Cooperads

`PaperLib.CategoryTheory.Operad.DGOperad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/DGOperad.lean) · 38 public theorems · 15 definitions · 467 lines

Differential graded nonsymmetric linear operads and coaugmented conilpotent cooperads over a commutative ring `R`, arity transport equivalences `castFamily`, Koszul-signed tensor swaps `gradedTensorSwap` and `gradedSwap23`, operad and cooperad morphisms, and the coradical filtration characterizing conilpotent cooperads.

**Public declarations** (extracted from source; the module docstring lists none)

`castFamily`, `castFamily_rfl`, `castFamily_apply_rfl`, `castFamily_symm`, `castFamily_castFamily`, `castFamily_comp_castFamily`, `castFamily_natural`, `castFamily_isHomogeneous`, `castFamily_koszulTwist`, `gradedTensorSwap`, `gradedTensorSwap_tmul_of_mem`, `gradedSwap23`, `gradedSwap23_tmul_of_mem`, `gradedSwap23_involutive`, `DGLinearOperad`, `isHomogeneous_diff`, `Hom`, `ext`, `id`, `comp`, `id_app`, `comp_app`, `id_comp`, `comp_id`, `comp_assoc`, `DGLinearCooperad`, `isHomogeneous_diff`, `pDecomp_koszulTwist`, `coidealProj`, `coidealProj_one`, `coidealProj_zero`, `coidealProj_add_two`, `coidealProj_of_ne_one`, `reducedDecomp`, `reducedDecomp_def`, `reducedDecomp_apply`, `coradicalFiltration`, `coradicalFiltration_zero_zero`, `coradicalFiltration_zero_one`, `coradicalFiltration_zero_add_two` …

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Ginzburg & Kapranov 1994](https://doi.org/10.1215/s0012-7094-94-07608-4), *Koszul duality for operads*; [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*


### Free Symmetric Operads, the Free–Forgetful Adjunction, and Magma Separation

`PaperLib.CategoryTheory.Operad.Free` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/Free.lean) · 54 public theorems · 25 definitions · 699 lines

This module constructs the free symmetric operad on any coordinate-free combinatorial species, establishes the free–forgetful adjunction between `Species.{v}` and `Operad.{v}`, identifies the free operad on the initial empty species with `Operad.idOperad`, and classifies algebras over the free operad on the binary corolla species as general (not necessarily associative) magmas, yielding a universal separation criterion against operads whose binary endomorphism operations are associative.

**Main declarations**

- `CategoryTheory.corollaPermRel`, `CategoryTheory.corollaPermCon`, `CategoryTheory.freeOperad`: vertex-permutation generator relation, generated operadic congruence on `Operad.planarFree (fun n ↦ S.Obj (Fin n))`, and free symmetric operad `freeOperad S`.
- `CategoryTheory.freeOperadUnit`, `CategoryTheory.freeOperadUnit_app_eq`, `CategoryTheory.freeOperadLift`, `CategoryTheory.freeOperadHomEquiv`: universal unit species morphism `S ⟶ Operad.forgetToSpecies.obj (freeOperad S)` independent of the chosen finite enumeration bijection, universal operad lift, and natural Hom-set equivalence `(freeOperad S ⟶ P) ≃ (S ⟶ Operad.forgetToSpecies.obj P)`.
- `CategoryTheory.freeOperadFunctor`, `CategoryTheory.freeOperadAdjunction`: left adjoint functor `Species.{v} ⥤ Operad.{v}` and adjunction `freeOperadFunctor ⊣ Operad.forgetToSpecies`.
- `CategoryTheory.Species.empty`, `CategoryTheory.Species.isInitialEmpty`, `CategoryTheory.Species.instHasInitial`, `CategoryTheory.freeOperadEmptyIso`: initial empty species and canonical isomorphism `freeOperad Species.empty ≅ Operad.idOperad`.
- `CategoryTheory.Species.binary`, `CategoryTheory.Species.binaryHomEquiv`, `CategoryTheory.binaryFreeHomTypeEndEquiv`, `CategoryTheory.intDoubleAdd`, `CategoryTheory.uliftIntDoubleAdd`, `CategoryTheory.intDoubleAddOperadHom`, `CategoryTheory.not_nonempty_iso_freeOperad_binary_of_binary_assoc`, `CategoryTheory.not_nonempty_iso_freeOperad_binary_assoc`: binary corolla species, magma classification `(freeOperad Species.binary ⟶ Operad.typeEnd A) ≃ (A × A → A)`, explicit non-associative integer magma `2 * x + y`, general separation criterion, and non-isomorphism `freeOperad Species.binary ≇ Operad.assoc`.

**Literature-linked results**

- *theorem, close match* — Separation between the free operad on a binary operation (parameterizing non-associative magmas) and the associative operad. (1 declaration; Loday & Vallette 2012)

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Koszul Duality for Differential Graded Linear Operads

`PaperLib.CategoryTheory.Operad.KoszulDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/KoszulDuality.lean) · 35 public theorems · 31 definitions · 1,488 lines

The associative operad `Ass` and its conilpotent Koszul dual cooperad `Ass^¡`, their canonical operadic twisting morphism `κ : Ass^¡ → Ass`, genuinely coupled nonsymmetric and `S₃`-equivariant quadratic operadic presentations and orthogonal duals (`Ass^! = Ass`, `Com^! = Lie`, `Lie^! = Com`) with bridges to `DGLinearOperad.assoc`, and explicit non-degenerate witnesses over standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`PosArity`, `posEquiv`, `posMul`, `posRidSymm`, `posComp`, `assoc_pComp_homogeneous`, `assoc_pComp_leibniz`, `assoc_pComp_unit_left`, `assoc_pComp_seq_assoc`, `assoc_pComp_par_assoc`, `DGLinearOperad.assoc`, `coassocGrading`, `posDecomp`, `coassoc_pDecomp_homogeneous`, `coassoc_pDecomp_counit_left`, `coassoc_pDecomp_counit_right`, `coassoc_pDecomp_seq_coassoc`, `coassoc_pDecomp_par_coassoc`, `DGLinearCooperad.coassoc`, `isConilpotent_coassoc`, `assocCanonicalTwist`, `assocCanonicalTwist_two`, `assocCanonicalTwist_of_ne_two`, `isOperadicTwistingMorphism_assocCanonicalTwist`, `QuadraticPresentation`, `koszulDualRelations`, `mem_koszulDualRelations_iff`, `koszulDual`, `relations_le_doubleKoszulDual`, `koszulDualRelations_antitone`, `nonsymBinaryTreeEquiv`, `nonsymLeftTree`, `nonsymRightTree`, `nonsymTreePairing`, `assoc`, `assocTreeEval`, `assocTreeEval_leftTree`, `assocTreeEval_rightTree`, `assocTreeEval_ker_eq_relations`, `assocQuotientArityThreeEquiv` …

**Literature-linked results**

- *theorem, exact match* — Ginzburg-Kapranov Koszul duality identities Ass^! = Ass, Com^! = Lie, and Lie^! = Com, together with the canonical twisting morphism κ : Ass^¡ → Ass. (5 declarations; Ginzburg & Kapranov 1994; Loday & Vallette 2012)

**Sources**: [Ginzburg & Kapranov 1994](https://doi.org/10.1215/s0012-7094-94-07608-4), *Koszul duality for operads*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*


### Planar Multicategories, Algebras, and Iterated Monoidal Tensor Products

`PaperLib.CategoryTheory.Operad.MonoidalMulticategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/MonoidalMulticategory.lean) · 95 public theorems · 28 definitions · 1,388 lines

This module develops planar (non-symmetric, ordered) colored operads (planar multicategories), planar multifunctors, multinatural transformations, underlying 1-categories of unary morphisms, planar operadic algebras, the equivalence `PlanarAlg C D ≌ PlanarMultifunctor C D`, and the iterated tensor product `tensorList` with its associativity isomorphisms in a monoidal category.

**Main declarations**

- `CategoryTheory.PlanarMorFamily`: ordered lists of inner multimorphisms along a target profile, together with total input flattening `inputs`, splitting `split`, and levelwise composition `compose`.
- `CategoryTheory.PlanarMulticategory`: planar (ordered) multicategories on `C : Type u` with list-indexed multimorphisms `Hom : List C → C → Type v`, unary identities `id : Hom [X] X`, and simultaneous list-substitution `comp`, satisfying left/right unitality and associativity.
- `CategoryTheory.PlanarMulticategory.congrProfile`, `CategoryTheory.PlanarMulticategory.compUnary`: transport along equalities of input lists and typed composition of unary multimorphisms.
- `CategoryTheory.PlanarMultifunctor`, `CategoryTheory.PlanarMultinatTrans`, `CategoryTheory.PlanarMultifunctor.instCategory`: planar multifunctors and multinatural transformations forming the category `PlanarMultifunctor C D`.
- `CategoryTheory.PlanarUnderlyingCat`, `CategoryTheory.PlanarMultifunctor.toFunctor`, `CategoryTheory.planarUnderlying2Functor`: underlying 1-category of unary maps `Hom [X] Y` and restriction functor.
- `CategoryTheory.PlanarAlg`, `CategoryTheory.PlanarAlg.Hom`, `CategoryTheory.PlanarAlg.instCategory`, `CategoryTheory.planarAlgEquivMultifunctor`: planar operadic algebras of `C` in `D` and equivalence with `PlanarMultifunctor C D`.
- `CategoryTheory.tensorList`, `CategoryTheory.tensorListConsIso`, `CategoryTheory.tensorListAppendIso`: canonical iterated tensor product of an ordered list of objects in a monoidal category `C` together with cons and append isomorphisms.

**Sources**: [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Yau 2016](https://doi.org/10.1090/gsm/170), *Colored Operads*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Coordinate-Free Symmetric Multicategories, Multifunctors, and Representable Examples

`PaperLib.CategoryTheory.Operad.Multicategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/Multicategory.lean) · 74 public theorems · 23 definitions · 1,082 lines

Coordinate-free symmetric multicategories over `{I : Type} [Finite I]`, multifunctors and multinatural transformations, underlying categories and unary-concentrated left adjoints, Cartesian symmetric multicategories, and multilinear multicategories of semimodules.

**Main declarations**

- `CategoryTheory.SymmetricMulticategory`, `CategoryTheory.SymmetricMulticategory.reindexEquiv`, `CategoryTheory.SymmetricMulticategory.instMulActionPermMultihom`: symmetric multicategories, reindexing equivalences, and right `(Equiv.Perm I)ᵐᵒᵖ`-actions on constant profiles.
- `CategoryTheory.Multifunctor`, `CategoryTheory.MultinatTrans`, `CategoryTheory.UnderlyingCat`, `CategoryTheory.Multifunctor.toFunctor`, `CategoryTheory.underlying2Functor`: multifunctors, multinatural transformations, underlying categories, and 2-categorical restriction.
- `CategoryTheory.UnaryMulticat`, `CategoryTheory.UnaryMultihom`, `CategoryTheory.underlyingUnaryEquiv`, `CategoryTheory.unaryMultifunctorEquiv`, `CategoryTheory.card_fin_two_fun`, `CategoryTheory.sixteen_le_card_fin_two_fun`, `CategoryTheory.natCard_fin_two_fun`, `CategoryTheory.sixteen_le_natCard_fin_two_fun`: unary embedding, equivalences, and binary operation cardinal formulas and lower bounds.
- `CategoryTheory.CartesianMulticat`, `CategoryTheory.underlyingCartesianEquiv`, `CategoryTheory.Multifunctor.ofPreservesFiniteProducts`, `CategoryTheory.forgetMultilinear`, `CategoryTheory.underlyingSemimoduleEquiv`, `CategoryTheory.intMulMultihom`: Cartesian and `R`-multilinear symmetric multicategories and integer witnesses.

**Sources**: [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Yau 2016](https://doi.org/10.1090/gsm/170), *Colored Operads*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Underlying Planar Multicategories of Monoidal Categories

`PaperLib.CategoryTheory.Operad.OfMonoidalMulticategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/OfMonoidalMulticategory.lean) · 24 public theorems · 7 definitions · 1,485 lines

This module constructs `CategoryTheory.OfMonoidal`, the underlying planar multicategory of a monoidal category `C`, whose multimorphisms `Hom xs Y` are morphisms `tensorList (toList xs) ⟶ Y.as`, together with the induced planar multifunctor `OfMonoidal.mapFunctor` of a lax monoidal functor `F : C ⥤ D` and preservation of identities (`OfMonoidal.mapFunctor_id`) and composition (`OfMonoidal.mapFunctor_comp`).

**Main declarations**

- `CategoryTheory.OfMonoidal`: wrapper equipping a monoidal category `C` with its underlying planar multicategory structure `OfMonoidal.instPlanarMulticategory`.
- `CategoryTheory.OfMonoidal.toList`, `CategoryTheory.OfMonoidal.MonoidalHom`: underlying object lists and multimorphism types `tensorList (toList xs) ⟶ Y.as`.
- `CategoryTheory.OfMonoidal.familyTensorHom`: iterated tensor product of a `PlanarMorFamily` of multimorphisms in `OfMonoidal C`.
- `CategoryTheory.OfMonoidal.laxMonoidalTensorList`: iterated lax monoidal comparison morphism `tensorList (xs.map F.obj) ⟶ F.obj (tensorList xs)`.
- `CategoryTheory.OfMonoidal.mapFunctor`, `CategoryTheory.OfMonoidal.mapFunctor_id`, `CategoryTheory.OfMonoidal.mapFunctor_comp`: functoriality of `OfMonoidal` on lax monoidal functors.

**Sources**: [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Yau 2016](https://doi.org/10.1090/gsm/170), *Colored Operads*


### Operadic Convolution Pre-Lie and Differential Graded Lie Algebra

`PaperLib.CategoryTheory.Operad.OperadConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/OperadConvolution.lean) · 30 public theorems · 14 definitions · 905 lines

The graded convolution complex `OperadConv C P = ⨁ p : ℤ, OperadConvPiece C P p` from a coaugmented differential graded linear cooperad `C` to a differential graded linear operad `P`, carrying the convolution differential `∂`, the infinitesimal pre-Lie convolution product `⋆` satisfying the graded Leibniz rule and graded pre-Lie identity, and the resulting degree-`0` differential graded Lie algebra structure (`OperadConv.isDGLieAlgebra`).

**Public declarations** (extracted from source; the module docstring lists none)

`negOnePow_cast_eq`, `rawConvDiff`, `rawConvDiff_def`, `rawConvDiff_apply`, `rawConvDiff_homogeneous`, `rawConvDiff_sq`, `rawConvProdTerm`, `rawConvProdTerm_def`, `rawConvProdTerm_apply`, `rawConvProdTerm_zero_left`, `rawConvProdTerm_zero_right`, `rawConvProd`, `rawConvProd_def`, `rawConvProd_apply`, `rawConvProdTerm_homogeneous`, `rawConvProd_homogeneous`, `rawConvProd_leibniz`, `rawConvProd_preLie`, `OperadConvPiece`, `mem_operadConvPiece_iff`, `OperadConv`, `of`, `of_def`, `piece`, `piece_def`, `mem_piece_iff`, `of_inj`, `of_eq_zero_iff`, `grading`, `grading_piece`, `of_mem_piece`, `convProd`, `convProd_of`, `diff`, `diff_of`, `bracket`, `bracket_of`, `diff_sq`, `diff_leibniz_convProd`, `preLie` …

**Literature-linked results**

- *theorem, exact match* — Pre-Lie identity and Leibniz rule for the operadic convolution product, making (Hom(C, P), ∂, [-, -]) a differential graded Lie algebra. (4 declarations; Loday & Vallette 2012)

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*


### Operadic Twisting Morphisms, Functoriality, and Arity-One Equivalence

`PaperLib.CategoryTheory.Operad.OperadTwisting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/OperadTwisting.lean) · 29 public theorems · 13 definitions · 1,158 lines

Operadic twisting morphisms `IsOperadicTwistingMorphism C P α` from a coaugmented differential graded linear cooperad `C` to a differential graded linear operad `P` over a commutative ring `R`, proven under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Operad.IsOperadicTwistingMorphism`: degree-`+1` linear maps `α n : C.Coop n →ₗ[R] P.Op n` vanishing on `C.coaug 1` and solving `rawConvDiff C P 1 α k + rawConvProd C P 1 α α k = 0`.
- `CategoryTheory.Operad.ArityOne`, `CategoryTheory.Operad.arityOneGrading`: family and internal `ℤ`-grading concentrated in arity `1`.
- `CategoryTheory.Operad.DGLinearOperad.ofDGAlgebra`, `CategoryTheory.Operad.DGLinearOperad.homOfDGAlgHom`: embedding of DG `R`-algebras and DG algebra morphisms as arity-`1` DG linear operads.
- `CategoryTheory.Operad.prodInternalGrading`, `CategoryTheory.Operad.augComul`, `CategoryTheory.Operad.DGLinearCooperad.ofNonCounitalDGCoalgebra`, `CategoryTheory.Operad.DGLinearCooperad.homOfNonCounitalDGCoalgebraHom`: coaugmented arity-`1` DG linear cooperad associated to a non-counital DG coalgebra and its functoriality.
- `CategoryTheory.Operad.arityOneTwistingMap`, `CategoryTheory.Operad.arityOneTwistingEquiv`: restriction/extension bijection between arity-`1` operadic twisting morphisms and `TauCeti.IsTwistingCochain`.

**Main results**

- `CategoryTheory.Operad.isOperadicTwistingMorphism_iff_mc`: Maurer–Cartan characterization in `OperadConv C P`.
- `CategoryTheory.Operad.IsOperadicTwistingMorphism.pushforward`, `CategoryTheory.Operad.IsOperadicTwistingMorphism.pullback`: covariant pushforward along operad morphisms and contravariant pullback along cooperad morphisms.
- `CategoryTheory.Operad.isOperadicTwistingMorphism_arityOne_iff`, `CategoryTheory.Operad.arityOneTwistingEquiv_pushforward`, `CategoryTheory.Operad.arityOneTwistingEquiv_pullback`: identification with classical twisting cochains and naturality in DG algebra and non-counital DG coalgebra morphisms.

**Literature-linked results**

- *theorem, exact match* — Characterization of operadic twisting morphisms as Maurer-Cartan solutions ∂α + α ⋆ α = 0 in the convolution pre-Lie algebra, and pushforward/pullback stability. (3 declarations; Loday & Vallette 2012)

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Ginzburg & Kapranov 1994](https://doi.org/10.1215/s0012-7094-94-07608-4), *Koszul duality for operads*


### Markl Partial Composition Calculus for Symmetric Operads

`PaperLib.CategoryTheory.Operad.PartialComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/PartialComposition.lean) · 52 public theorems · 28 definitions · 982 lines

This module develops Markl's coordinate-free partial composition `O.partialComp θ i₀ φ` on grafted input index sets `GraftIndex I i₀ J = { i : I // i ≠ i₀ } ⊕ J`, establishing preservation by operad morphisms, simultaneous and left/right bijection equivariance, left and right partial unitality, sequential associativity, and parallel commutativity.

**Main declarations**

- `CategoryTheory.Operad.GraftIndex`, `CategoryTheory.Operad.partialCompSlot`, `CategoryTheory.Operad.graftSigmaEquiv`, `CategoryTheory.Operad.partialComp`: grafted input index sets and slotwise partial composition `θ ∘_{i₀} φ`.
- `CategoryTheory.Operad.Hom.map_partialComp`, `CategoryTheory.Operad.typeEnd_partialComp_apply`: functoriality under operad morphisms and explicit evaluation on `Operad.typeEnd X`.
- `CategoryTheory.Operad.graftReindexLeft`, `CategoryTheory.Operad.partialComp_reindex_left`, `CategoryTheory.Operad.graftReindexRight`, `CategoryTheory.Operad.partialComp_reindex_right`, `CategoryTheory.Operad.graftReindex`, `CategoryTheory.Operad.graftReindex_trans`, `CategoryTheory.Operad.partialComp_reindex`: outer, inner, and simultaneous equivariance of partial composition.
- `CategoryTheory.Operad.graftPUnitEquiv`, `CategoryTheory.Operad.partialComp_unit_right`, `CategoryTheory.Operad.reindex_graftPUnitEquiv_symm_partialComp_unit`, `CategoryTheory.Operad.punitGraftEquiv`, `CategoryTheory.Operad.unit_partialComp`, `CategoryTheory.Operad.reindex_punitGraftEquiv_symm_unit_partialComp`: right and left partial unitality.
- `CategoryTheory.Operad.graftAssocEquiv`, `CategoryTheory.Operad.partialComp_assoc`, `CategoryTheory.Operad.graftCommEquiv`, `CategoryTheory.Operad.partialComp_comm`: sequential associativity and parallel commutativity.

**Literature-linked results**

- *theorem, exact match* — Markl's partial-composition axioms (unitality, sequential associativity, and parallel commutativity) derived from total operadic substitution. (4 declarations; Markl, Shnider & Stasheff 2007; Loday & Vallette 2012)

**Sources**: [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Underlying Colored Operads of Small Strict Symmetric Monoidal Categories

`PaperLib.CategoryTheory.Operad.StrictSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/StrictSymmetric.lean) · 49 public theorems · 12 definitions · 1,221 lines

This module bundles small strict symmetric monoidal categories (`CategoryTheory.StrictSymMonCat`) with braided strict monoidal functors as morphisms, constructs the underlying colored symmetric operad `CategoryTheory.StrictSymMonCat.toColoredOperad` whose operations from a color profile `xs : FreeSymMonCat D.Carrier` to `d : D.Carrier` are morphisms `(evalFunctor D).obj xs ⟶ d` in `D`, and upgrades this assignment to a functor `CategoryTheory.StrictSymMonCat.toSigmaColoredOperad : StrictSymMonCat ⥤ SigmaColoredOperad`.

**Main declarations**

- `CategoryTheory.StrictSymMonCat`, `CategoryTheory.StrictSymMonCat.Hom`, `CategoryTheory.StrictSymMonCat.instCategoryStrictSymMonCat`: the category of small strict symmetric monoidal categories and braided strict monoidal functors.
- `CategoryTheory.StrictSymMonCat.finTensorObj`, `CategoryTheory.StrictSymMonCat.finTensorHom`, `CategoryTheory.StrictSymMonCat.evalFunctor`: iterated finite tensor products and the universal strict symmetric monoidal evaluation functor `FreeSymMonCat D.Carrier ⥤ D.Carrier`.
- `CategoryTheory.StrictSymMonCat.toColoredOperad`: underlying `D.Carrier`-colored symmetric operad `Op(D)` of a small strict symmetric monoidal category `D`.
- `CategoryTheory.StrictSymMonCat.mapToSigmaColoredOperad`, `CategoryTheory.StrictSymMonCat.toSigmaColoredOperad`: functoriality `Op : StrictSymMonCat ⥤ SigmaColoredOperad` along braided strict monoidal functors.
- `CategoryTheory.StrictSymMonCat.finiteBijectionBundle`, `CategoryTheory.StrictSymMonCat.nontrivial_toColoredOperad_finiteBijection`: concrete non-degenerate witness on `TauCeti.FiniteBijection`.

**Sources**: [Yau 2016](https://doi.org/10.1090/gsm/170), *Colored Operads*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Suboperads and Partial-Composition Closure

`PaperLib.CategoryTheory.Operad.Suboperad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/Suboperad.lean) · 37 public theorems · 15 definitions · 723 lines

This module develops coordinate-free suboperads `CategoryTheory.Operad.Suboperad O` of a symmetric operad `O : Operad.{v}`, their underlying operads `S.toOperad` and faithful monomorphic inclusions `S.subtype : S.toOperad ⟶ O`, and Markl's suboperad generation criterion `Suboperad.ofPartialComp` (together with its positive-arity specialization `Suboperad.ofPosPartialComp`), showing by finite-set grafting induction that closure under `O.unit`, bijection reindexing `O.reindex`, and slotwise partial composition `O.partialComp` implies closure under full simultaneous composition `O.comp` without any nonemptiness assumptions on input sets. Concrete universe-polymorphic and arithmetic examples establish nontriviality and exact hypothesis sharpness. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `CategoryTheory.Operad.Suboperad`: coordinate-free suboperad of a symmetric operad `O : Operad.{v}`.
- `CategoryTheory.Operad.topSuboperad`: full suboperad of `O` containing every operation.
- `CategoryTheory.Operad.Suboperad.arity`: standard `n`-ary operation subset `S.carrier (Fin n)`.
- `CategoryTheory.Operad.Suboperad.toOperad`, `CategoryTheory.Operad.Suboperad.subtype`: restricted symmetric operad structure on a suboperad and its canonical inclusion operad morphism `S.toOperad ⟶ O`.
- `CategoryTheory.Operad.Suboperad.ofPartialComp`, `CategoryTheory.Operad.Suboperad.ofPosPartialComp`: suboperad and positive-arity suboperad constructors from closure under `unit`, `reindex`, and `partialComp`.
- `CategoryTheory.Operad.commPosSuboperad`, `CategoryTheory.Operad.commPosSuboperadIso`, `CategoryTheory.Operad.monotoneSuboperad`, `CategoryTheory.Operad.natBoundedPosCarrier`: positive commutative and monotone endomorphism suboperads together with the `[0, 1] → [0, 2]` sharpness carrier on `ℕ`.

**Main results**

- `CategoryTheory.Operad.Suboperad.ext`, `CategoryTheory.Operad.Suboperad.ext_arity`, `CategoryTheory.Operad.Suboperad.reindex_mem_iff`, `CategoryTheory.Operad.Suboperad.partialComp_mem`: extensionality across finite input sets or standard arities `Fin n`, equivariance of membership, and closure under Markl's partial composition.
- `CategoryTheory.Operad.Suboperad.subtype_app_injective`, `CategoryTheory.Operad.Suboperad.instMonoSubtype`, `CategoryTheory.Operad.Suboperad.isIso_subtype_iff`: faithfulness, monomorphicity, and the full-suboperad isomorphism criterion for `S.subtype`.
- `CategoryTheory.Operad.Suboperad.ofPartialComp_carrier`, `CategoryTheory.Operad.Suboperad.ofPosPartialComp_carrier_empty`, `CategoryTheory.Operad.Suboperad.ofPosPartialComp_carrier_of_nonempty`: carrier recovery for partial-composition and positive-arity suboperad generation.
- `CategoryTheory.Operad.not_isIso_subtype_commPosSuboperad`, `CategoryTheory.Operad.add_mem_monotoneSuboperad_nat`, `CategoryTheory.Operad.not_isIso_subtype_monotoneSuboperad_nat`, `CategoryTheory.Operad.not_exists_suboperad_natBoundedPosCarrier`, `CategoryTheory.Operad.exists_unit_reindex_closed_not_partialComp_closed`: properness witnesses and hypothesis sharpness for partial-composition closure.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*


### Coordinate-Free Species, Operadic Congruences, Quotient Operads, and Syntax Trees

`PaperLib.CategoryTheory.Operad.SyntaxTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Operad/SyntaxTree.lean) · 97 public theorems · 29 definitions · 1,083 lines

This module develops coordinate-free species (`CategoryTheory.Species`) and `forgetToSpecies`; operadic congruences (`CategoryTheory.OperadCon`), their explicit `CompleteLattice`, congruence generation, kernels, and quotient operads (`Operad.quotient`) with their natural universal bijection; and formal planar syntax trees (`Operad.SyntaxTree`), strict grafting with leaf bijections (`graft`, `graftLeavesEquiv`), recursive evaluation (`eval`), and the planar-generator operad (`planarFree`) with `planarFreeHomEquiv`.

**Main declarations**

- `CategoryTheory.Species`, `Species.reindexEquiv`, `Species.Hom`, `Species.instCategory`, `Species.isoMk`, `Operad.toSpecies`, `Operad.forgetToSpecies`, `Operad.instFaithfulForgetToSpecies`.
- `CategoryTheory.OperadCon`, `OperadCon.setoid`, `OperadCon.instPartialOrder`, `OperadCon.instCompleteLattice`, `OperadCon.generate`, `OperadCon.ker`.
- `Operad.quotient`, `Operad.quotientMk`, `Operad.quotientMk_app_surjective`, `Operad.ker_quotientMk`, `Operad.quotientDesc`, `Operad.quotientHomEquiv`.
- `Operad.SyntaxTree`, `SyntaxTree.corolla`, `SyntaxTree.Leaves`, `SyntaxTree.graft`, `SyntaxTree.graftLeavesEquiv`, `SyntaxTree.eval`, `SyntaxTree.eval_graft`, `Operad.planarFree`, `Operad.planarFreeCorolla`, `Operad.planarFreeHomEquiv`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*; [Kock 2010](https://doi.org/10.1093/imrn/rnq068), *Polynomial Functors and Trees*


