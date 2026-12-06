# Effect Algebra

Area `PaperLib.Algebra.EffectAlgebra` of DeepMind's PaperLib: 11 modules, 745 public theorems, 217 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Category` | 115 | Morphisms, Categories, and Coproducts of Effect Algebras |
| `Colimits` | 24 | Coequalizers and Cocompleteness of Effect Algebras |
| `Defs` | 137 | Foulis–Bennett Effect Algebras and Sharp Elements |
| `DefsExt` | 133 | Generalized Effect Algebras and Effect Algebras |
| `HorizontalSum` | 30 | Horizontal Sums of Effect Algebras |
| `HorizontalSumSequential` | 19 | Sequential Effect Algebra Structure on Horizontal Sums of Unit Intervals |
| `PartialMultiple` | 27 | Partial Natural-Number Multiples in Effect and Sequential Effect Algebras |
| `Refinement` | 34 | Riesz Decomposition, Matrix Refinement, and Effect Algebra Models |
| `Sequential` | 95 | Gudder–Greechie Sequential Effect Algebras |
| `Subalgebra` | 63 | Sub-Sequential Effect Algebras and Generated Subalgebras |
| `TensorProduct` | 68 | Bihomomorphisms, Tensor Products, and Monoidal Structure on Effect Algebras |

### Morphisms, Categories, and Coproducts of Effect Algebras

`PaperLib.Algebra.EffectAlgebra.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/Category.lean) · 115 public theorems · 57 definitions · 1,370 lines

This module develops morphisms, internal hom generalized effect algebras, bundled concrete categories, initial and strict terminal objects, the sub-two-element dichotomy, and small categorical coproducts for generalized effect algebras and effect algebras under standard Lean axioms.

**Main Declarations**

- `Order.GEAHom`, `Order.GEAIso`, and `Order.GEAHom.instGeneralizedEffectAlgebra`: morphisms and isomorphisms of generalized effect algebras, with pointwise order and partial subtraction.
- `Order.EffectAlgebraHom`, `Order.EffectAlgebraIso`, and `Order.GEAIso.intervalEffectAlgebraIso`: unit-preserving morphisms and isomorphisms of effect algebras, preservation of `compl`, and invariance of `Order.HasRieszDecomposition`.
- `Order.GenEffectCat`, `Order.EffectCat`, `Order.EffectCat.twoInitial`, `Order.EffectCat.oneTerminal`, `Order.EffectCat.iso_oneObj_or_iso_twoObj_of_forall_eq_zero_or_one`, `Order.EffectCoprod`, and `Order.EffectCat.instHasCoproducts`: concrete categories, initial and strict terminal objects, dichotomy, and small categorical coproducts.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Kalmbach & Riečanová 1994](https://doi.org/10.1515/dema-1994-3-420), *An axiomatization for abelian relative inverses*; [Foulis & Bennett 1994](https://doi.org/10.1007/bf02283036), *Effect algebras and unsharp quantum logics*; [Jacobs & Mandemaker 2012](https://doi.org/10.1007/s10701-012-9654-8), *Coreflections in Algebraic Quantum Logic*


### Coequalizers and Cocompleteness of Effect Algebras

`PaperLib.Algebra.EffectAlgebra.Colimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/Colimits.lean) · 24 public theorems · 36 definitions · 909 lines

This module constructs coequalizers of arbitrary parallel pairs of morphisms in the category of effect algebras (`Order.EffectCoequalizer`), establishes their finite orthosum generation and arbitrary-universe universal property (`Order.EffectCoequalizer.lift`), and deduces small cocompleteness of `Order.EffectCat.{u}` (`Order.EffectCat.instHasCoequalizers`, `Order.EffectCat.instHasColimits`) from the coproduct construction in `PaperLib.Algebra.EffectAlgebra.Category`, proved under standard Lean axioms.

**Main Declarations**

- `Order.EffectCoequalizer`, `Order.EffectCoequalizer.instEffectAlgebra`, `Order.EffectCoequalizer.π`, `Order.EffectCoequalizer.hom`, `Order.EffectCoequalizer.condition`, `Order.EffectCoequalizer.exists_listOrthoSum_hom`: quotient-interval construction of the coequalizer of two effect algebra morphisms and finite orthosum span by generator images.
- `Order.EffectCoequalizer.lift`, `Order.EffectCoequalizer.lift_π`, `Order.EffectCoequalizer.lift_comp`, `Order.EffectCoequalizer.lift_unique`, `Order.EffectCoequalizer.geahom_ext`, `Order.EffectCoequalizer.hom_ext`, `Order.EffectCoequalizer.homEquiv`, `Order.EffectCoequalizer.isoOfEq`: arbitrary-universe universal property via term-subalgebra transfer and generator extensionality.
- `Order.EffectCat.coequalizerObj`, `Order.EffectCat.coequalizerCofork`, `Order.EffectCat.isColimitCoequalizerCofork`, `Order.EffectCat.instHasCoequalizers`, `Order.EffectCat.instHasColimits`: categorical coequalizer coforks, existence of all coequalizers, and small cocompleteness of `Order.EffectCat.{u}`.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Jacobs & Mandemaker 2012](https://doi.org/10.1007/s10701-012-9654-8), *Coreflections in Algebraic Quantum Logic*; [Jenča & Pulmannová 2002](https://doi.org/10.1007/s00012-002-8199-7), *Quotients of partial abelian monoids and the Riesz decomposition property*


### Foulis–Bennett Effect Algebras and Sharp Elements

`PaperLib.Algebra.EffectAlgebra.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/Defs.lean) · 137 public theorems · 14 definitions · 1,371 lines

Flags: 3 formalization caveats

This module develops the foundational theory of **effect algebras** introduced by Foulis and Bennett (*Found. Phys.* 24 (1994), 1331–1352) to axiomatize unsharp quantum events and bounded positive operators, together with **sharp elements** in the sense of Gudder (*Tatra Mt. Math. Publ.* 15 (1998), 23–30), effect algebra morphisms, and the canonical Boolean and unit-interval models.

**Main declarations**

- `QuantumLogic.EffectAlgebra`: typeclass of Foulis–Bennett effect algebras extending `Zero`, `One`, and `PartialOrder`.
- `QuantumLogic.EffectAlgebra.ofCore`, `QuantumLogic.EffectAlgebra.ofCoreWithOrder`: smart constructors deriving the induced partial order from `(EA1)`–`(EA4)` or equipping a pre-existing `PartialOrder` diamond-freely.
- `QuantumLogic.EffectAlgebra.Orth`, `QuantumLogic.EffectAlgebra.osum`, `QuantumLogic.EffectAlgebra.twoSum`, `QuantumLogic.EffectAlgebra.odiff`: orthogonality predicate, totalized orthogonal sum (with `0` fallback outside `Orth`), doubling `2a`, and partial ortho-difference `b ⊖ a = (a ⊕ b')'`.
- `QuantumLogic.EffectAlgebra.oadd_left_cancel`, `QuantumLogic.EffectAlgebra.oadd_right_cancel`, `QuantumLogic.EffectAlgebra.eq_zero_of_oadd_eq_zero`, `QuantumLogic.EffectAlgebra.orth_assoc_iff`, `QuantumLogic.EffectAlgebra.osum_assoc`, `QuantumLogic.EffectAlgebra.orth_iff_le_ocompl`, `QuantumLogic.EffectAlgebra.ocompl_le_ocompl_iff`, `QuantumLogic.EffectAlgebra.osum_le_osum`, `QuantumLogic.EffectAlgebra.oadd_odiff`: cancellation, positivity, associativity, De Morgan order duality, monotonicity of `Orth` and `osum`, and unique ortho-difference witnesses.
- `QuantumLogic.EffectAlgebra.IsSharp`, `QuantumLogic.EffectAlgebra.isSharp_iff_isGLB`, `QuantumLogic.EffectAlgebra.sharpSet`, `QuantumLogic.EffectAlgebra.eq_zero_of_isSharp_of_orth_self`, `QuantumLogic.EffectAlgebra.eq_osum_of_isSharp_of_le`, `QuantumLogic.EffectAlgebra.IsOrthoalgebra`, `QuantumLogic.EffectAlgebra.isOrthoalgebra_iff_forall_orth_self_eq_zero`: Gudder's sharp elements (`a ∧ a' = 0`), minimal-upper-bound property, and orthoalgebras.
- `QuantumLogic.EffectHom`, `QuantumLogic.EffectHom.id`, `QuantumLogic.EffectHom.comp`: bundled morphisms of effect algebras preserving `1` and defined orthogonal sums, with automatic preservation of `0`, `ocompl`, `Orth`, `osum`, `odiff`, and `≤`.
- `QuantumLogic.EffectAlgebra.instEffectAlgebraBool`, `QuantumLogic.EffectAlgebra.instEffectAlgebraIcc`, `QuantumLogic.EffectAlgebra.instEffectAlgebraProd`, `QuantumLogic.EffectAlgebra.isSharp_prod_iff`, `QuantumLogic.EffectAlgebra.isSharp_icc_int`, `QuantumLogic.EffectAlgebra.not_isSharp_half_icc_rat`: canonical Boolean, ordered-ring unit-interval, and direct-product effect algebras, with sharp (`Set.Icc (0 : ℤ) 1`) and unsharp (`Set.Icc (0 : ℚ) 1`) benchmarks.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; Birkhoff 1940, *Lattice Theory*; [Foulis & Bennett 1994](https://doi.org/10.1007/bf02283036), *Effect algebras and unsharp quantum logics*; [Gudder 1998](https://doi.org/10.1006/aama.1997.0575), *Sharp and Unsharp Quantum Effects*; [Riečanová 2000](https://doi.org/10.1023/a:1003619806024), *Generalization of Blocks for D-Lattices and Lattice-Ordered Effect Algebras*


### Generalized Effect Algebras and Effect Algebras

`PaperLib.Algebra.EffectAlgebra.DefsExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/DefsExt.lean) · 133 public theorems · 13 definitions · 1,216 lines

Flags: 2 formalization caveats

This module develops the foundational axiomatic and order-theoretic calculus of Foulis–Bennett generalized effect algebras (`Order.GeneralizedEffectAlgebra`) and effect algebras (`Order.EffectAlgebra`) under standard Lean axioms:

- **Generalized effect algebras (`Order.GeneralizedEffectAlgebra`)**: partial commutative associative monoids with zero `(E, ⊕, 0)` satisfying left cancellation and positivity, orthogonality (`Ortho`), totalized partial addition (`oadd`), the induced natural partial order (`PartialOrder E`, `OrderBot E` with `⊥ = 0`), order monotonicity, partial subtraction (`osub`), and the cancellation-subtraction identity `osub (oadd a b) (oadd c d) = oadd (osub a c) (osub b d)`.
- **Effect algebras (`Order.EffectAlgebra`)**: generalized effect algebras equipped with a top unit `1` and orthocomplementation `compl`, inducing `BoundedOrder E` (`⊤ = 1`), order antitonicity, subsingleton and nontriviality characterizations (`0 = 1` vs `0 ≠ 1`), the minimal 4-axiom Foulis–Bennett constructor (`Order.EffectAlgebra.ofAxioms`), principal lower interval effect algebras (`Order.GeneralizedEffectAlgebra.Interval a` for `[0, a]`), and scoped universe-polymorphic instances (`Order.EffectAlgebra.Instances`) on `Bool`, `ULift Bool`, `PUnit`, and Cartesian products `E₁ × E₂`.

**Main declarations**

- `Order.GeneralizedEffectAlgebra`, `Order.GeneralizedEffectAlgebra.ext`, `Order.GeneralizedEffectAlgebra.Ortho`, `Order.GeneralizedEffectAlgebra.oadd`, `Order.GeneralizedEffectAlgebra.osub`, `Order.GeneralizedEffectAlgebra.osub_oadd_osub`.
- `Order.EffectAlgebra`, `Order.EffectAlgebra.ext`, `Order.EffectAlgebra.compl`, `Order.EffectAlgebra.subsingleton_iff_zero_eq_one`, `Order.EffectAlgebra.nontrivial_iff_zero_ne_one`, `Order.EffectAlgebra.ofAxioms`.
- `Order.GeneralizedEffectAlgebra.Interval`, `Order.GeneralizedEffectAlgebra.Interval.instEffectAlgebra`, `Order.GeneralizedEffectAlgebra.Interval.oadd?_eq_some_iff`, `Order.GeneralizedEffectAlgebra.Interval.ortho_iff`, `Order.GeneralizedEffectAlgebra.Interval.coe_oadd`, `Order.GeneralizedEffectAlgebra.Interval.coe_osub`, `Order.GeneralizedEffectAlgebra.Interval.le_iff`.
- Scoped canonical instances (`open scoped Order.EffectAlgebra.Instances`): `Order.instEffectAlgebraBool`, `Order.instEffectAlgebraULiftBool`, `Order.instEffectAlgebraPUnit`, `Order.instGeneralizedEffectAlgebraProd`, `Order.instEffectAlgebraProd`.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; Fuchs 1963, *Partially Ordered Algebraic Systems*; [Kalmbach & Riečanová 1994](https://doi.org/10.1515/dema-1994-3-420), *An axiomatization for abelian relative inverses*; [Hedlíková & Pulmannová 1996](https://openalex.org/W2733293804), *Generalized difference posets and orthoalgebras*; [Foulis & Bennett 1994](https://doi.org/10.1007/bf02283036), *Effect algebras and unsharp quantum logics*


### Horizontal Sums of Effect Algebras

`PaperLib.Algebra.EffectAlgebra.HorizontalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/HorizontalSum.lean) · 30 public theorems · 5 definitions · 734 lines

This module formalizes the horizontal (0–1 pasted) sum `QuantumLogic.HorizontalSumEA E₁ E₂` of two effect algebras `E₁` and `E₂`, identifying their bottom elements `0` and top elements `1` while keeping nontrivial interior elements disjoint and non-orthogonal across summands.

**Main declarations**

- `QuantumLogic.HorizontalSumEA`: inductive carrier for the 0–1 pasting of `E₁` and `E₂`.
- `QuantumLogic.HorizontalSumEA.ofLeft`, `QuantumLogic.HorizontalSumEA.ofRight`: canonical embeddings of `E₁` and `E₂` into `HorizontalSumEA E₁ E₂`, with injectivity and preservation of `0` and `1`.
- `QuantumLogic.HorizontalSumEA.oadd`, `QuantumLogic.HorizontalSumEA.ocompl`, `QuantumLogic.HorizontalSumEA.instEffectAlgebra`: Foulis–Bennett effect algebra structure on `HorizontalSumEA E₁ E₂`.
- `QuantumLogic.HorizontalSumEA.oadd_ofLeft`, `QuantumLogic.HorizontalSumEA.oadd_ofRight`, `QuantumLogic.HorizontalSumEA.ocompl_ofLeft`, `QuantumLogic.HorizontalSumEA.ocompl_ofRight`, `QuantumLogic.HorizontalSumEA.ofLeft_le_iff`, `QuantumLogic.HorizontalSumEA.ofRight_le_iff`, `QuantumLogic.HorizontalSumEA.eq_ofLeft_or_ofRight`: embedding API for partial addition, orthocomplementation, and the induced partial order.
- `QuantumLogic.HorizontalSumEA.isSharp_ofLeft_iff`, `QuantumLogic.HorizontalSumEA.isSharp_ofRight_iff`, `QuantumLogic.HorizontalSumEA.isSharp_icc_sum_iff`: sharpness preservation and characterization of sharp elements in horizontal sums of ordered-ring unit intervals.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; Birkhoff 1940, *Lattice Theory*; [Foulis & Bennett 1994](https://doi.org/10.1007/bf02283036), *Effect algebras and unsharp quantum logics*; [Hedlíková & Pulmannová 1996](https://openalex.org/W2733293804), *Generalized difference posets and orthoalgebras*


### Sequential Effect Algebra Structure on Horizontal Sums of Unit Intervals

`PaperLib.Algebra.EffectAlgebra.HorizontalSumSequential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/HorizontalSumSequential.lean) · 19 public theorems · 3 definitions · 713 lines

This module equips the horizontal sum `HorizontalSumEA (Set.Icc (0 : R) 1) (Set.Icc (0 : R) 1)` over any linearly ordered unital ring `R` with its canonical non-commutative sequential effect algebra structure (`QuantumLogic.HorizontalSumEA.instSequentialEffectAlgebraIccSum`), extending the sequential product of `Set.Icc (0 : R) 1` across summands via the canonical folding map `QuantumLogic.HorizontalSumEA.fold`.

**Main declarations**

- `QuantumLogic.HorizontalSumEA.fold`, `QuantumLogic.HorizontalSumEA.foldHom`: canonical folding effect-algebra morphism `HorizontalSumEA E E → E` identifying the two summands.
- `QuantumLogic.HorizontalSumEA.instSequentialEffectAlgebraIccSum`: non-commutative sequential effect algebra structure on `HorizontalSumEA (Set.Icc (0 : R) 1) (Set.Icc (0 : R) 1)`.
- `QuantumLogic.HorizontalSumEA.sprod_ofLeft_ofLeft`, `QuantumLogic.HorizontalSumEA.sprod_ofLeft_ofRight`, `QuantumLogic.HorizontalSumEA.sprod_ofRight_ofLeft`, `QuantumLogic.HorizontalSumEA.sprod_ofRight_ofRight`: embedding formulas for the sequential product.
- `QuantumLogic.HorizontalSumEA.nsmulOpt_ofLeft_eq_some`, `QuantumLogic.HorizontalSumEA.nsmulOpt_ofRight_eq_some`, `QuantumLogic.HorizontalSumEA.nsmulOpt_ofLeft_icc_eq_some`, `QuantumLogic.HorizontalSumEA.nsmulOpt_ofRight_icc_eq_some`: partial natural-number multiple formulas in horizontal sums.
- `QuantumLogic.HorizontalSumEA.not_seqIndep_ofLeft_ofRight`, `QuantumLogic.HorizontalSumEA.not_seqIndep_half_left_right`, `QuantumLogic.HorizontalSumEA.not_isCommutative_icc_sum`: non-commutativity witnesses for horizontal sums of ordered-ring unit intervals.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Gudder & Greechie 2002](https://doi.org/10.1016/s0034-4877(02)80007-6), *Sequential products on effect algebras*; [Gudder 2005](https://doi.org/10.1007/s10773-005-8015-1), *Open Problems for Sequential Effect Algebras*


### Partial Natural-Number Multiples in Effect and Sequential Effect Algebras

`PaperLib.Algebra.EffectAlgebra.PartialMultiple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/PartialMultiple.lean) · 27 public theorems · 3 definitions · 307 lines

This module defines iterated partial natural-number multiples $n \cdot a$ in an effect algebra (`QuantumLogic.EffectAlgebra.nsmulOpt`, `IsNSMulDefined`, `nsmul`), establishes their recursion, definedness, monotonicity, and cancellation properties, and proves left distributivity of the sequential product over defined partial multiples in a sequential effect algebra.

**Main declarations**

- `QuantumLogic.EffectAlgebra.nsmulOpt`: partial `n`-fold orthogonal sum `Option E`.
- `QuantumLogic.EffectAlgebra.IsNSMulDefined`: predicate asserting that `nsmulOpt n a` is defined.
- `QuantumLogic.EffectAlgebra.nsmul`: defined `n`-fold orthogonal sum guarded by `IsNSMulDefined`.
- `QuantumLogic.EffectAlgebra.IsNSMulDefined.pred`, `QuantumLogic.EffectAlgebra.oadd_nsmul`, `QuantumLogic.EffectAlgebra.le_of_nsmulOpt_eq_some`, `QuantumLogic.EffectAlgebra.le_of_nsmul_eq`, `QuantumLogic.EffectAlgebra.isNSMulDefined_mono`, `QuantumLogic.EffectAlgebra.nsmul_le_nsmul`, `QuantumLogic.EffectAlgebra.nsmulOpt_add`: structural, order, and additive laws.
- `QuantumLogic.SequentialEffectAlgebra.nsmulOpt_eq_some_sprod`, `QuantumLogic.SequentialEffectAlgebra.isNSMulDefined_sprod`, `QuantumLogic.SequentialEffectAlgebra.sprod_nsmul`: left distributivity of `sprod` over defined partial multiples.
- `QuantumLogic.EffectAlgebra.nsmulOpt_two_true_bool`, `QuantumLogic.EffectAlgebra.nsmulOpt_two_half_icc_rat`, `QuantumLogic.SequentialEffectAlgebra.sprod_nsmul_icc_rat`: Boolean and rational unit-interval witnesses.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; Fuchs 1963, *Partially Ordered Algebraic Systems*; [Foulis & Bennett 1994](https://doi.org/10.1007/bf02283036), *Effect algebras and unsharp quantum logics*; [Gudder & Greechie 2002](https://doi.org/10.1016/s0034-4877(02)80007-6), *Sequential products on effect algebras*


### Riesz Decomposition, Matrix Refinement, and Effect Algebra Models

`PaperLib.Algebra.EffectAlgebra.Refinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/Refinement.lean) · 34 public theorems · 8 definitions · 1,082 lines

This module develops the Riesz decomposition and matrix refinement theory of Foulis–Bennett generalized effect algebras (`Order.GeneralizedEffectAlgebra`) and effect algebras (`Order.EffectAlgebra`), together with canonical finite and horizontal-sum models and separation witnesses under standard Lean axioms:

- **Riesz decomposition and $2 \times 2$ refinement (`Order.HasRieszDecomposition`)**: the Riesz decomposition property on generalized effect algebras, equivalence with $2 \times 2$ Riesz refinement (`Order.hasRieszDecomposition_iff_refinement`), and preservation under principal lower intervals (`Interval a`), together with scoped instances (`Order.EffectAlgebra.Instances`) for `Bool`, `ULift Bool`, `PUnit`, and Cartesian products `E₁ × E₂`.
- **Finite list orthosums and $m \times n$ matrix refinement (`Order.GeneralizedEffectAlgebra.ListOrthoSum`)**: inductive finite list orthosums with uniqueness, concatenation/splitting, member upper bounds, permutation invariance (`ListOrthoSum.perm`), and $m \times n$ matrix Riesz refinement (`Order.GeneralizedEffectAlgebra.exists_listOrthoSum_refinement`).
- **Concrete models and Riesz separation (`Order.ThreeChainEA`, `Order.HorizontalSumEA`, `Order.DiamondM2EA`)**: the three-element chain effect algebra `ThreeChainEA` satisfying Riesz decomposition, the horizontal sum (0–1 pasting) `HorizontalSumEA ι E` of an arbitrary family of effect algebras, and the 6-element Chinese lantern effect algebra `DiamondM2EA` separating effect algebras from those with Riesz decomposition (`Order.not_hasRieszDecomposition_diamondM2EA`).

**Main declarations**

- `Order.HasRieszDecomposition`, `Order.hasRieszDecomposition_iff`, `Order.hasRieszDecomposition_iff_refinement`.
- `Order.GeneralizedEffectAlgebra.Interval.instHasRieszDecomposition`, and scoped instances (`open scoped Order.EffectAlgebra.Instances`) `Order.instHasRieszDecompositionBool`, `Order.instHasRieszDecompositionULiftBool`, `Order.instHasRieszDecompositionPUnit`, `Order.instHasRieszDecompositionProd`.
- `Order.GeneralizedEffectAlgebra.ListOrthoSum`, `Order.GeneralizedEffectAlgebra.listOrthoSum_unique`, `Order.GeneralizedEffectAlgebra.listOrthoSum_append_iff`, `Order.GeneralizedEffectAlgebra.ListOrthoSum.perm`, `Order.GeneralizedEffectAlgebra.exists_listOrthoSum_refinement`.
- `Order.ThreeChainEA`, `Order.ThreeChainEA.instEffectAlgebra`, `Order.ThreeChainEA.instHasRieszDecomposition`, `Order.ThreeChainEA.card`, `Order.ThreeChainEA.le_total`.
- `Order.HorizontalSumEA`, `Order.HorizontalSumEA.instEffectAlgebra`, `Order.HorizontalSumEA.of`, `Order.HorizontalSumEA.of_injective`, `Order.HorizontalSumEA.of_oadd?`, `Order.DiamondM2EA`, `Order.not_hasRieszDecomposition_horizontalSumEA`, `Order.not_hasRieszDecomposition_diamondM2EA`.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; Fuchs 1963, *Partially Ordered Algebraic Systems*; [Jenča & Pulmannová 2002](https://doi.org/10.1007/s00012-002-8199-7), *Quotients of partial abelian monoids and the Riesz decomposition property*; [Foulis & Bennett 1994](https://doi.org/10.1007/bf02283036), *Effect algebras and unsharp quantum logics*; [Riečanová 2001](https://doi.org/10.1023/a:1004161923053), *Sharp Elements in Effect Algebras*


### Gudder–Greechie Sequential Effect Algebras

`PaperLib.Algebra.EffectAlgebra.Sequential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/Sequential.lean) · 95 public theorems · 10 definitions · 985 lines

This module develops **sequential effect algebras** introduced by Gudder and Greechie (*Rep. Math. Phys.* 49 (2002), 87–111) to model sequential quantum measurement composition via a total sequential product `sprod : E → E → E` satisfying `(SEA1)`–`(SEA5)`.

**Main declarations**

- `QuantumLogic.SequentialEffectAlgebra`: typeclass extending `QuantumLogic.EffectAlgebra` with `sprod` and `(SEA1)`–`(SEA5)`.
- `QuantumLogic.SequentialEffectAlgebra.SeqIndep`, `QuantumLogic.SequentialEffectAlgebra.sq`, `QuantumLogic.SequentialEffectAlgebra.IsCommutative`, `QuantumLogic.SequentialEffectAlgebra.ofOrth`, `QuantumLogic.SequentialEffectAlgebra.ofCommAssoc`: sequential independence (`a ∘ b = b ∘ a`), squares, commutativity predicate, and smart constructors.
- `QuantumLogic.SequentialEffectAlgebra.sprod_zero`, `QuantumLogic.SequentialEffectAlgebra.zero_sprod`, `QuantumLogic.SequentialEffectAlgebra.sprod_one`, `QuantumLogic.SequentialEffectAlgebra.osum_sprod_ocompl`, `QuantumLogic.SequentialEffectAlgebra.sprod_le_left`, `QuantumLogic.SequentialEffectAlgebra.sprod_le_sprod_right`, `QuantumLogic.SequentialEffectAlgebra.odiff_sprod_right`, `QuantumLogic.SequentialEffectAlgebra.orth_sprod_right`, `QuantumLogic.SequentialEffectAlgebra.seqIndep_right_of_oadd`, `QuantumLogic.SequentialEffectAlgebra.seqIndep_odiff_of_le`: basic sequential product and independence laws.
- `QuantumLogic.SequentialEffectAlgebra.orth_of_sprod_eq_zero`, `QuantumLogic.SequentialEffectAlgebra.isSharp_iff_sq_eq_self`, `QuantumLogic.SequentialEffectAlgebra.isSharp_iff_sprod_ocompl_eq_zero`, `QuantumLogic.SequentialEffectAlgebra.orth_iff_sprod_eq_zero_of_isSharp`, `QuantumLogic.SequentialEffectAlgebra.le_iff_sprod_eq_of_isSharp_left`: equational sharpness and sharp orthogonality/order criteria.
- `QuantumLogic.SequentialHom`, `QuantumLogic.SequentialHom.id`, `QuantumLogic.SequentialHom.comp`: bundled morphisms of sequential effect algebras.
- `QuantumLogic.SequentialEffectAlgebra.instSequentialEffectAlgebraBool`, `QuantumLogic.SequentialEffectAlgebra.instSequentialEffectAlgebraIcc`, `QuantumLogic.SequentialEffectAlgebra.instSequentialEffectAlgebraProd`, `QuantumLogic.SequentialEffectAlgebra.isCommutative_icc`, `QuantumLogic.SequentialEffectAlgebra.isCommutative_prod_iff`, `QuantumLogic.SequentialEffectAlgebra.sq_icc_int`, `QuantumLogic.SequentialEffectAlgebra.not_isSharp_half_icc_rat_via_sq`: canonical Boolean, ordered-ring unit-interval, and direct-product sequential effect algebras with sharp/unsharp witnesses.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Gudder & Greechie 2002](https://doi.org/10.1016/s0034-4877(02)80007-6), *Sequential products on effect algebras*; [Gudder 2005](https://doi.org/10.1007/s10773-005-8015-1), *Open Problems for Sequential Effect Algebras*; [Gudder 1998](https://doi.org/10.1006/aama.1997.0575), *Sharp and Unsharp Quantum Effects*


### Sub-Sequential Effect Algebras and Generated Subalgebras

`PaperLib.Algebra.EffectAlgebra.Subalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/Subalgebra.lean) · 63 public theorems · 11 definitions · 931 lines

This module formalizes sub-sequential effect algebras (`QuantumLogic.SubSequentialEffectAlgebra`) inside the `QuantumLogic` namespace, their induced sequential effect algebra structure on subtypes (`instSequentialEffectAlgebraCoe`), closure characterizations (`ofClosed`, `exists_subSequentialEffectAlgebra_iff`), the complete lattice of sub-sequential effect algebras (`instCompleteLattice`), generated sub-sequential effect algebras (`closure`, `gi`, `closure_induction`), the iterative single-step closure hierarchy (`oneStep`, `iterGen`, `iterUnion`, `closure_eq_iterUnion_of_nonempty`), commutant subalgebras (`commutant`), and non-vacuity separation witnesses on `Bool`, `Set.Icc (0 : ℝ) 1`, and `HorizontalSumEA (Set.Icc (0 : R) 1) (Set.Icc (0 : R) 1)`.

**Main declarations**

- `QuantumLogic.SubSequentialEffectAlgebra`: structure bundling a carrier set containing `0` and `1` and closed under `EffectAlgebra.ocompl`, `SequentialEffectAlgebra.sprod`, and defined `EffectAlgebra.oadd`, equipped with `SetLike`, `@[ext]`, and `instSequentialEffectAlgebraCoe`.
- `QuantumLogic.SubSequentialEffectAlgebra.ofClosed`, `QuantumLogic.SubSequentialEffectAlgebra.exists_subSequentialEffectAlgebra_iff`: closure characterization showing any nonempty subset closed under `ocompl`, `sprod`, and defined `oadd` automatically contains `0` and `1` and forms a sub-sequential effect algebra.
- `QuantumLogic.SubSequentialEffectAlgebra.instCompleteLattice`: complete lattice structure on `SubSequentialEffectAlgebra E` with `⊥ = {0, 1}`, `⊤ = Set.univ`, `⊓`, `⊔`, `sInf`, and `sSup`.
- `QuantumLogic.SubSequentialEffectAlgebra.closure`, `QuantumLogic.SubSequentialEffectAlgebra.gi`, `QuantumLogic.SubSequentialEffectAlgebra.closure_induction`: generated sub-sequential effect algebra, Galois insertion with `SetLike.coe`, and structural induction principle.
- `QuantumLogic.SubSequentialEffectAlgebra.oneStep`, `QuantumLogic.SubSequentialEffectAlgebra.iterGen`, `QuantumLogic.SubSequentialEffectAlgebra.iterUnion`, `QuantumLogic.SubSequentialEffectAlgebra.isClosed_iterUnion`, `QuantumLogic.SubSequentialEffectAlgebra.closure_eq_iterUnion_of_nonempty`: constructive iterative closure hierarchy and equality with `closure A` for nonempty subsets `A`.
- `QuantumLogic.SubSequentialEffectAlgebra.commutant`: centralizer sub-sequential effect algebra of a subset.
- `QuantumLogic.SubSequentialEffectAlgebra.closure_singleton_zero_bool`, `QuantumLogic.SubSequentialEffectAlgebra.bot_eq_top_bool`, `QuantumLogic.SubSequentialEffectAlgebra.rationalSubalgebra`, `QuantumLogic.SubSequentialEffectAlgebra.bot_lt_rationalSubalgebra`, `QuantumLogic.SubSequentialEffectAlgebra.rationalSubalgebra_lt_top`, `QuantumLogic.SubSequentialEffectAlgebra.bot_lt_closure_half_lt_top`, `QuantumLogic.SubSequentialEffectAlgebra.leftBranchSubalgebra`, `QuantumLogic.SubSequentialEffectAlgebra.seqIndep_leftBranchSubalgebra`, `QuantumLogic.SubSequentialEffectAlgebra.bot_lt_leftBranchSubalgebra`, `QuantumLogic.SubSequentialEffectAlgebra.leftBranchSubalgebra_lt_top`: non-vacuity and strict separation witnesses.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; Birkhoff 1940, *Lattice Theory*; [Gudder & Greechie 2002](https://doi.org/10.1016/s0034-4877(02)80007-6), *Sequential products on effect algebras*; [Riečanová 2000](https://doi.org/10.1023/a:1003619806024), *Generalization of Blocks for D-Lattices and Lattice-Ordered Effect Algebras*


### Bihomomorphisms, Tensor Products, and Monoidal Structure on Effect Algebras

`PaperLib.Algebra.EffectAlgebra.TensorProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EffectAlgebra/TensorProduct.lean) · 68 public theorems · 57 definitions · 1,498 lines

This module constructs the universal tensor product `Order.EATensor E F` of two effect algebras (following Dvurečenskij and Pulmannová), establishes its universal property classifying effect algebra bihomomorphisms (`Order.EABihom`), proves finite simple-tensor orthosum generation (`Order.EATensor.exists_listOrthoSum_tmul`), and equips `Order.EffectCat.{u}` with a universe-polymorphic monoidal category structure (`Order.EffectCat.instMonoidalCategory`) with monoidal unit `Order.EffectCat.twoObj.{u}`, proved under standard Lean axioms.

**Main Declarations**

- `Order.EABihom`, `Order.EABihom.ofOrthoOadd`, `Order.EABihom.toGEAHomLeft`, `Order.EABihom.toGEAHomRight`, `Order.EABihom.toEffectAlgebraHomLeft`, `Order.EABihom.toEffectAlgebraHomRight`, `Order.EABihom.postcomp`, `Order.EABihom.precomp`: effect algebra bihomomorphisms and their associated partial-sum and unital morphisms.
- `Order.EATensor`, `Order.EATensor.instEffectAlgebra`, `Order.EATensor.tmul`, `Order.EATensor.bihom`, `Order.EATensor.exists_listOrthoSum_tmul`: canonical quotient-interval construction of the tensor product and finite orthosum span by pure tensors.
- `Order.EATensor.lift`, `Order.EATensor.lift_tmul`, `Order.EATensor.lift_unique`, `Order.EATensor.hom_ext`, `Order.EATensor.geahom_ext`, `Order.EATensor.homEquivBihom`, `Order.EATensor.ext_threefold`, `Order.EATensor.ext_threefold_right`, `Order.EATensor.ext_fourfold`: universal property and multifold pure-tensor extensionality principles.
- `Order.EATensor.mapHom`, `Order.EATensor.assocHom`, `Order.EATensor.assocInv`, `Order.EATensor.leftUnitorHom`, `Order.EATensor.leftUnitorInv`, `Order.EATensor.rightUnitorHom`, `Order.EATensor.rightUnitorInv`, `Order.EffectCat.instMonoidalCategoryStruct`, `Order.EffectCat.instMonoidalCategory`, `Order.EffectCat.oneObjTensorIso`, `Order.EffectCat.tensorOneObjIso`: functoriality, associators, unitors, monoidal structure on `Order.EffectCat.{u}`, and absorption on the strict terminal object.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Dvurečenskij & Pulmannová 1994](https://doi.org/10.1016/0034-4877(94)90001-9), *Tensor products of D-posets and D-test spaces*; [Foulis & Bennett 1993](https://doi.org/10.1007/bf01110548), *Tensor products of orthoalgebras*; [Jacobs & Mandemaker 2012](https://doi.org/10.1007/s10701-012-9654-8), *Coreflections in Algebraic Quantum Logic*


