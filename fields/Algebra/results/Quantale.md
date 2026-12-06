# Quantale

Area `PaperLib.Algebra.Quantale` of DeepMind's PaperLib: 11 modules, 835 public theorems, 197 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 123 | Quantale Morphisms, Isomorphisms, Subquantales, Units, and Simplicity |
| `Coquantale` | 150 | Co-quantales, Morphisms, Sub-coquantales, Nuclei, and Conuclei |
| `Endomorphism` | 40 | Endomorphism Quantales, Co-quantales, Cayley Embedding, and Paseka's Simplicity Theorem |
| `IntegralQuantale` | 99 | Commutative Integral Quantales and Quantale Modules |
| `LawvereCokleisli` | 58 | The Finite-Multiset CoKleisli Category of Lawvere-Quantale Weighted Relations |
| `LawvereModule` | 100 | Lawvere Quantale Modules and Lawvere-Enriched Categories |
| `LawvereRel` | 30 | The Lawvere-Quantale Weighted Relational Category |
| `MultiplicativeFilter` | 66 | Multiplicative Filters on Commutative Integral Quantales |
| `Nucleus` | 72 | Quantale Nuclei, Fixed-Point Quotient Quantales, and Representation |
| `PowerSemigroup` | 15 | Power-Semigroup Positive Powers and Power-Set Quantale Homomorphisms |
| `UnitIntervalMetric` | 82 | The Lawvere Unit-Interval Quantale and Quantitative Non-Expansiveness |

### Quantale Morphisms, Isomorphisms, Subquantales, Units, and Simplicity

`PaperLib.Algebra.Quantale.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/Basic.lean) · 123 public theorems · 35 definitions · 1,337 lines

This module develops foundational non-involutive quantale infrastructure on top of `Mathlib.Algebra.Order.Quantale`:

- Left, right, and two-sided units in multiplicative structures and quantales (`Quantale.IsLeftUnit`, `Quantale.IsRightUnit`, `Quantale.IsTwoSidedUnit`);
- Predicate and `SetLike` bundled subquantales (`Quantale.IsSubquantale`, `Quantale.Subquantale`), with their inherited complete lattice, semigroup, and quantale structures (`sSup` coinciding with the ambient quantale's `sSup`), canonical inclusion `Quantale.Subquantale.subtype`, and complete lattice structure on `Quantale.Subquantale Q`;
- Non-involutive quantale homomorphisms (`Quantale.Hom`), homomorphic ranges (`Quantale.Hom.range`, `Quantale.Hom.rangeRestrict`), and quantale isomorphisms (`Quantale.Iso`, including `Quantale.Iso.ofBijective`);
- Simple quantales (`Quantale.IsSimple`), the universe-polymorphic quotient dichotomy (`Quantale.IsSimple.bijective_or_subsingleton_of_surjective`), isomorphism invariance (`Quantale.IsSimple.of_quantaleIso`), and positive/negative non-vacuity and non-tautology witnesses.

**Main declarations**

- `Quantale.IsLeftUnit`, `Quantale.IsRightUnit`, `Quantale.IsTwoSidedUnit`, `Quantale.isTwoSidedUnit_one`.
- `Quantale.IsSubquantale`, `Quantale.isSubquantale_iff_sSup_mul`, `Quantale.Subquantale`, `Quantale.Subquantale.subtype`.
- `Quantale.Hom`, `Quantale.Hom.toMulHom`, `Quantale.Hom.id`, `Quantale.Hom.comp`, `Quantale.Hom.range`, `Quantale.Hom.rangeRestrict`, `Quantale.Hom.rangeRestrict_surjective`.
- `Quantale.Iso`, `Quantale.Iso.toOrderIso`, `Quantale.Iso.toMulEquiv`, `Quantale.Iso.toQuantaleHom`, `Quantale.Iso.refl`, `Quantale.Iso.symm`, `Quantale.Iso.trans`, `Quantale.Iso.ofBijective`.
- `Quantale.IsSimple`, `Quantale.IsSimple.bijective_or_subsingleton_of_surjective`, `Quantale.isSimple_of_forall_eq_bot_or_top`, `Quantale.isSimple_of_subsingleton`, `Quantale.IsSimple.of_quantaleIso`, `Quantale.Iso.isSimple_iff`.
- `Quantale.instIsQuantalePUnit`, `Quantale.isSimple_punit`, `Quantale.exists_nontrivial_unital_isSimple`, `Quantale.exists_nontrivial_unital_not_isSimple`, `Quantale.exists_isLeftUnit_and_not_isRightUnit`, `Quantale.exists_proper_nontrivial_subquantale`, `Quantale.exists_not_isSubquantale_of_mul_closed`.

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Picado & Pultr 2011](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Yetter 1990](https://doi.org/10.2307/2274953), *Quantales and (noncommutative) linear logic*; [Borceux & van den Bossche 1986](https://doi.org/10.1007/bf00403411), *Quantales and their sheaves*; [Kruml & Paseka 2008](https://doi.org/10.1016/s1570-7954(07)05006-1), *Algebraic and Categorical Aspects of Quantales*; [Borceux, Rosicky & Van Den Bossche 1989](https://doi.org/10.1112/jlms/s2-40.3.398), *Quantales and C∗-Algebras*


### Co-quantales, Morphisms, Sub-coquantales, Nuclei, and Conuclei

`PaperLib.Algebra.Quantale.Coquantale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/Coquantale.lean) · 150 public theorems · 33 definitions · 1,281 lines

This module develops foundational theory for **co-quantales**, the order-dual (contravariant) counterpart of quantales in which multiplication distributes over arbitrary infima `sInf`:

- Typeclass mixin `Quantale.IsCoquantale` and `@[variable_alias]` structure `Quantale.Coquantale`, indexed/binary meet distributivity, monotonicity (`Quantale.Coquantale.instMulLeftMono`, `Quantale.Coquantale.instMulRightMono`), top absorption (`Quantale.Coquantale.top_mul`, `Quantale.Coquantale.mul_top`), and the cycle-free order-duality bridge (`OrderDual.isQuantaleOfIsCoquantale`, `OrderDual.isCoquantaleOfIsQuantale`, `Quantale.Coquantale.isCoquantale_iff_isQuantale_orderDual`);
- Predicate and `SetLike` bundled sub-coquantales (`Quantale.Coquantale.IsSubcoquantale`, `Quantale.Coquantale.Subcoquantale`) inheriting `CompleteLattice`, `Semigroup`, and `Quantale.IsCoquantale` with `sInf` coinciding with the ambient co-quantale, canonical inclusion `Quantale.Coquantale.Subcoquantale.subtype`, and complete lattice structure on `Quantale.Coquantale.Subcoquantale Q`;
- Co-quantale homomorphisms (`Quantale.Coquantale.Hom`), homomorphic ranges (`Quantale.Coquantale.Hom.range`, `Quantale.Coquantale.Hom.rangeRestrict`), isomorphisms (`Quantale.Coquantale.Iso`, `Quantale.Coquantale.Iso.ofBijective`), and duality equivalences `Quantale.Coquantale.Hom.dual` and `Quantale.Coquantale.Iso.dual`;
- Co-quantale quotient criteria on the canonical fixed-point carrier `Quantale.NucleusImage j` of a nucleus `j : Quantale.Nucleus Q` (`Quantale.NucleusImage.isCoquantale_of_closed`, `Quantale.NucleusImage.isCoquantale_of_map_sInf`), co-quantale conuclei (`Quantale.Coquantale.IsConucleus`, `Quantale.Coquantale.Conucleus`, `Quantale.Coquantale.ConucleusImage`) unconditionally carrying `Quantale.IsCoquantale`, and sharpness counterexample `Quantale.Coquantale.exists_nucleus_not_isCoquantale`.

**Main declarations**

- `Quantale.IsCoquantale`, `Quantale.Coquantale`, `Quantale.Coquantale.mul_sInf_distrib`, `Quantale.Coquantale.sInf_mul_distrib`.
- `Quantale.Coquantale.mul_iInf_distrib`, `Quantale.Coquantale.iInf_mul_distrib`, `Quantale.Coquantale.mul_inf_distrib`, `Quantale.Coquantale.inf_mul_distrib`, `Quantale.Coquantale.instMulLeftMono`, `Quantale.Coquantale.instMulRightMono`, `Quantale.Coquantale.top_mul`, `Quantale.Coquantale.mul_top`.
- `OrderDual.isQuantaleOfIsCoquantale`, `OrderDual.isCoquantaleOfIsQuantale`, `Quantale.Coquantale.isCoquantale_iff_isQuantale_orderDual`.
- `Quantale.Coquantale.IsSubcoquantale`, `Quantale.Coquantale.Subcoquantale`, `Quantale.Coquantale.Subcoquantale.subtype`.
- `Quantale.Coquantale.Hom`, `Quantale.Coquantale.Hom.range`, `Quantale.Coquantale.Hom.rangeRestrict`, `Quantale.Coquantale.Hom.dual`.
- `Quantale.Coquantale.Iso`, `Quantale.Coquantale.Iso.toCoquantaleHom`, `Quantale.Coquantale.Iso.ofBijective`, `Quantale.Coquantale.Iso.dual`.
- `Quantale.NucleusImage.isCoquantale_of_closed`, `Quantale.NucleusImage.isCoquantale_of_map_sInf`.
- `Quantale.Coquantale.IsConucleus`, `Quantale.Coquantale.Conucleus`, `Quantale.Coquantale.ConucleusImage`, `Quantale.Coquantale.ConucleusImage.instIsCoquantale`.
- `Quantale.Coquantale.instIsCoquantalePUnit`, `Quantale.Coquantale.exists_nucleus_not_isCoquantale`.

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Picado & Pultr 2011](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Yetter 1990](https://doi.org/10.2307/2274953), *Quantales and (noncommutative) linear logic*; [Han & Zhao 2009](https://doi.org/10.1007/s00012-009-0005-3), *The quantic conuclei on quantales*; [Kruml & Paseka 2008](https://doi.org/10.1016/s1570-7954(07)05006-1), *Algebraic and Categorical Aspects of Quantales*; [Niefield & Rosenthal 1988](https://doi.org/10.1017/s0305004100065403), *Constructing locales from quantales*


### Endomorphism Quantales, Co-quantales, Cayley Embedding, and Paseka's Simplicity Theorem

`PaperLib.Algebra.Quantale.Endomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/Endomorphism.lean) · 40 public theorems · 8 definitions · 754 lines

This module develops the canonical quantale and co-quantale structures on bundled supremum and infimum endomorphisms of complete lattices, proves that ordinary composition on `L →o L` fails to form a quantale or co-quantale whenever `L` is nontrivial, establishes the faithful Cayley embedding of any quantale into the unital endomorphism quantale of a complete lattice, and proves Paseka's theorem that `sSupHom L L` is a simple quantale for every complete lattice `L`. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.sSupHom.instMul`, `PaperLib.sSupHom.instOne`, `PaperLib.sSupHom.instMonoid`, `PaperLib.sSupHom.instIsQuantale`: composition monoid and unital quantale structure on `sSupHom L L`, with evaluation lemmas `PaperLib.sSupHom.mul_def`, `PaperLib.sSupHom.mul_apply`, `PaperLib.sSupHom.one_def`, `PaperLib.sSupHom.one_apply`, and `PaperLib.sSupHom.isTwoSidedUnit_one`.
- `PaperLib.sInfHom.instMul`, `PaperLib.sInfHom.instOne`, `PaperLib.sInfHom.instMonoid`, `PaperLib.sInfHom.instIsCoquantale`: composition monoid and unital co-quantale structure on `sInfHom L L`, with evaluation lemmas `PaperLib.sInfHom.mul_def`, `PaperLib.sInfHom.mul_apply`, `PaperLib.sInfHom.one_def`, `PaperLib.sInfHom.one_apply`, and `PaperLib.sInfHom.isTwoSidedUnit_one`.
- `PaperLib.sSupHom.dualCoquantaleIso`, `PaperLib.sInfHom.dualQuantaleIso`: order-dual isomorphisms identifying `(sSupHom L L)ᵒᵈ` with `sInfHom Lᵒᵈ Lᵒᵈ` as co-quantales and `(sInfHom L L)ᵒᵈ` with `sSupHom Lᵒᵈ Lᵒᵈ` as quantales.
- `PaperLib.OrderHom.exists_comp_sSup_ne`, `PaperLib.OrderHom.exists_comp_sInf_ne`: on any nontrivial complete lattice `L`, ordinary composition `OrderHom.comp` on `L →o L` fails left join-distributivity (`⊤ ∘ sSup ∅ = ⊤ ≠ ⊥`) and left meet-distributivity (`⊥ ∘ sInf ∅ = ⊥ ≠ ⊤`).
- `PaperLib.Quantale.Unitization`, `PaperLib.Quantale.unitizationCayleyHom`, `PaperLib.Quantale.unitizationCayleyHom_injective`, `PaperLib.Quantale.exists_injective_quantaleHom_unital`: faithful Cayley embedding of any quantale `Q` into the unital endomorphism quantale `sSupHom (PaperLib.Quantale.Unitization Q) (PaperLib.Quantale.Unitization Q)`.
- `PaperLib.sSupHom.pointHom`, `PaperLib.sSupHom.thresholdHom`, `PaperLib.sSupHom.thresholdHom_mul_mul_pointHom_eq_ite`, `PaperLib.sSupHom.thresholdHom_mul_eq_thresholdHom_rightAdjoint`, `PaperLib.sSupHom.isSimple`: rank-one step endomorphisms on `sSupHom L L` and Paseka's theorem that `sSupHom L L` is a simple unital quantale for every complete lattice `L`.

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Picado & Pultr 2011](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Paseka & Kruml 2000](https://doi.org/10.1016/s0022-4049(98)00154-6), *Embeddings of quantales into simple quantales*; [Brown & Gurr 1993](https://doi.org/10.1016/0022-4049(93)90169-t), *A representation theorem for quantales*; [Pelletier & Rosický 1997](https://doi.org/10.1006/jabr.1997.7051), *Simple Involutive Quantales*; [Battilotti & Sambin 2005](https://doi.org/10.1016/j.apal.2005.05.017), *Pretopologies and a uniform presentation of sup-lattices, quantales and frames*


### Commutative Integral Quantales and Quantale Modules

`PaperLib.Algebra.Quantale.IntegralQuantale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/IntegralQuantale.lean) · 99 public theorems · 24 definitions · 1,106 lines

Order-theoretic foundation for commutative integral quantales and quantale modules over complete join-semilattices without requiring a bottom element (`⊥`). All infinitary joins use nonempty subsets (`s.Nonempty`) or nonempty index types (`[Nonempty ι]`).

**Main declarations**

- **Complete semilattices**: `Order.CompleteSemilattice`, `Order.sSup_le_iff_of_nonempty`, `Order.isLUB_sSup_of_nonempty`, `Order.sSup_eq_of_isLUB`, `Order.sSup_le_sSup_of_nonempty`, `Order.sSup_singleton`, `Order.sSup_pair`, `Order.sSup_insert_of_nonempty`, `Order.le_iSup_of_nonempty`, `Order.iSup_le_of_nonempty`, `Order.iSup_le_iff_of_nonempty`, `Order.sSup_union_of_nonempty`, `Order.sSup_biUnion_of_nonempty`, `Order.sSup_iUnion_of_nonempty`.
- **Compactness, algebraicity, Noetherianity**: `Order.IsCompactSemilatticeElement`, `Order.IsCompactSemilatticeElement.sup`, `Order.IsCompactSemilattice`, `Order.IsAlgebraicSemilattice`, `Order.IsAlgebraicSemilattice.sSup_le_eq`, `Order.IsNoetherianSemilattice`, `Order.exists_finset_sup'_isLUB_of_wellFoundedGT`, `Order.IsNoetherianSemilattice.toCompleteSemilattice`, `Order.isNoetherianSemilattice_tfae`, `Order.isCompactSemilatticeElement_iff_isCompactElement`, `Order.isAlgebraicSemilattice_iff_isCompactlyGenerated`.
- **Prequantales, quantales, modules**: `Order.Prequantale`, `Order.IntegralQuantale`, `Order.IntegralQuantale.instLattice`, `Order.mul_le_mul_of_le`, `Order.pow_le_self`, `Order.pow_anti`, `Order.sSup_mul_distrib`, `Order.isIdempotent_iff_mul_eq_inf`, `Order.comaximal_mul`, `Order.comaximal_pow`, `Order.comaximal_finset_pow`, `Order.sup_pow_add_le`, `Order.sup'_pow_eq_top`, `Order.QuantalePremodule`, `Order.QuantaleModule`, `Order.QuantaleModule.self`, `Order.QuantaleHom`, `Order.QuantaleModuleHom`, `Order.QuantaleModule.comap`.
- **Spectra and witnesses**: `Order.IsPrimeElement`, `Order.IsMaximalElement`, `Order.exists_isMaximalElement_le`, `Order.IsReducedQuantale`, `Order.IsPrecoherentQuantale`, `Order.IsCoherentQuantale`, `Order.IsPrecoherentModule`, and instances for `TopologicalSpace.Opens`, `Ideal`, `Submodule`, `Bool`, and `Multiplicative ℕᵒᵈ`.

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 1978](https://doi.org/10.1007/978-3-0348-7633-9), *General Lattice Theory*; [Russo 2008](https://doi.org/10.1093/logcom/exn088), *Quantale Modules and their Operators, with Applications*; [Rump & Yang 2013](https://doi.org/10.1016/j.apal.2013.10.007), *Non-commutative logical algebras and algebraic quantales*; [Höhle 2014](https://doi.org/10.1007/s11083-014-9334-8), *Prime Elements of Non-integral Quantales and their Applications*; [Kruml & Paseka 2008](https://doi.org/10.1016/s1570-7954(07)05006-1), *Algebraic and Categorical Aspects of Quantales*; [Resende 2006](https://doi.org/10.1016/j.aim.2006.02.004), *Étale groupoids and their quantales*


### The Finite-Multiset CoKleisli Category of Lawvere-Quantale Weighted Relations

`PaperLib.Algebra.Quantale.LawvereCokleisli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/LawvereCokleisli.lean) · 58 public theorems · 18 definitions · 1,433 lines

This module formalizes the finite-multiset coKleisli category `Quantale.LawvereRelCoKleisli` ($\mathbb{L}\mathsf{Rel}_!$) of the Lawvere-quantale weighted relational category `Quantale.LawvereRel`, together with its Cartesian closed left-additive structure, tropical directional derivative operator, and functorial tropical power series semantics.

**Main declarations**

- **Multiset sum decomposition**: `Quantale.multisetSumEquiv` identifying `Multiset (X ⊕ Y) ≃ Multiset X × Multiset Y`, with additivity, reconstruction, and cardinality lemmas.
- **Category structure**: `Quantale.LawvereRelCoKleisli`, `Quantale.LawvereRelCoKleisli.of`, `Quantale.LawvereRelCoKleisli.Hom`, `Quantale.LawvereRelCoKleisli.id`, `Quantale.LawvereRelCoKleisli.comp`, `Quantale.LawvereRelCoKleisli.instCategory`, `Quantale.LawvereRelCoKleisli.comp_entry_eq_iInf_fin`.
- **Lattice and tropical monoid structure**: `Quantale.LawvereRelCoKleisli.instPartialOrder`, `Quantale.LawvereRelCoKleisli.instCompleteLattice`, `Quantale.LawvereRelCoKleisli.instAddCommMonoid`.
- **Cartesian closed left-additive structure**: `Quantale.LawvereRelCoKleisli.fstHom`, `Quantale.LawvereRelCoKleisli.sndHom`, `Quantale.LawvereRelCoKleisli.liftHom`, `Quantale.LawvereRelCoKleisli.isTerminalPEmpty`, `Quantale.LawvereRelCoKleisli.isLimitBinaryProduct`, `Quantale.LawvereRelCoKleisli.instCartesianMonoidalCategory`, `Quantale.LawvereRelCoKleisli.instCartesianLeftAdditiveCategory`, `Quantale.LawvereRelCoKleisli.ihomMap`, `Quantale.LawvereRelCoKleisli.curryEquiv`, `Quantale.LawvereRelCoKleisli.instMonoidalClosed`, `Quantale.LawvereRelCoKleisli.instCartesianClosedLeftAdditiveCategory`.
- **Tropical derivative**: `Quantale.LawvereRelCoKleisli.tropDeriv`, `Quantale.LawvereRelCoKleisli.tropDeriv_add`, `Quantale.LawvereRelCoKleisli.tropDeriv_zero`, `Quantale.LawvereRelCoKleisli.tropDeriv_id`, `Quantale.LawvereRelCoKleisli.tropDeriv_fst`, `Quantale.LawvereRelCoKleisli.tropDeriv_snd`, `Quantale.LawvereRelCoKleisli.tropDeriv_lift`.
- **Tropical power series evaluation functor**: `Quantale.LawvereRelCoKleisli.toTPS`, `Quantale.LawvereRelCoKleisli.toTPS_isPowerSeries`, `Quantale.LawvereRelCoKleisli.toTPS_id`, `Quantale.LawvereRelCoKleisli.toTPS_comp`.

**Sources**: [Hofmann, Seal & Tholen 2014](https://doi.org/10.1017/cbo9781107517288), *Monoidal Topology*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Dubuc 1970](https://doi.org/10.1007/bfb0060485), *Kan extensions in Enriched Category Theory*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Yetter 1990](https://doi.org/10.2307/2274953), *Quantales and (noncommutative) linear logic*; [Hofmann & Waszkiewicz 2011](https://doi.org/10.1016/j.topol.2011.02.003), *Approximation in quantale-enriched categories*; [Resende 2006](https://doi.org/10.1016/j.aim.2006.02.004), *Étale groupoids and their quantales*


### Lawvere Quantale Modules and Lawvere-Enriched Categories

`PaperLib.Algebra.Quantale.LawvereModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/LawvereModule.lean) · 100 public theorems · 35 definitions · 1,031 lines

This module develops foundational theory for modules over the Lawvere quantale `([0, ∞], ≥, +, 0)` and for Lawvere-enriched categories (generalized metric spaces), bridging directly with `PaperLib.Algebra.Quantale.Basic` and `PaperLib.CategoryTheory.Enriched.Poset.Specializations`.

**Main declarations**

- **Lawvere quantale**: `Quantale.LawvereQuantale` (`OrderDual ℝ≥0∞`) and order/lattice conversion lemmas (`Quantale.LawvereQuantale.le_iff`, `Quantale.LawvereQuantale.ofDual_bot`, `Quantale.LawvereQuantale.ofDual_top`, `Quantale.LawvereQuantale.ofDual_sSup`, `Quantale.LawvereQuantale.ofDual_iSup`, `Quantale.LawvereQuantale.add_sInf`, `Quantale.LawvereQuantale.sInf_add`).
- **Lawvere modules**: `Quantale.LawvereModule`, derived continuity and monotonicity lemmas (`Quantale.LawvereModule.lAct_iInf`, `Quantale.LawvereModule.lAct_iSup`, `Quantale.LawvereModule.lAct_bot`, `Quantale.LawvereModule.lAct_top_scalar`, `Quantale.LawvereModule.lAct_mono_right`, `Quantale.LawvereModule.lAct_anti_left`), canonical instances on `Quantale.LawvereQuantale` and dependent products `∀ i, M i` (including free modules `X → LawvereQuantale`), homomorphisms `Quantale.LawvereModuleHom` with their pointwise `Quantale.LawvereModule` structure, and the bundled category `Quantale.LawvereModuleCat`.
- **Lawvere-enriched categories**: `Quantale.LawvereCat`, equivalence with poset-enriched categories over `CategoryTheory.PosetEnriched.ennrealLawvereSMC` (`Quantale.LawvereCat.toPCat`, `Quantale.LawvereCat.ofPCat`, `Quantale.LawvereCat.equivPCat`), `Quantale.LawvereCat.IsSkeletal`, `Quantale.LawvereCat.IsSymmetric`, `Quantale.LawvereCat.punit`, `Quantale.LawvereCat.op`, `Quantale.LawvereCat.self`, `Quantale.LawvereFunctor` and the `Category` instance on `Quantale.LawvereCat`, `Quantale.LawvereDistributor` with composition `Quantale.LawvereDistributor.comp`, weighted colimits `Quantale.IsWeightedColimit`, `Quantale.IsCocontinuous`, `Quantale.IsCocomplete`, and tensors `Quantale.IsTensor` (including `Quantale.isTensor_iff_isWeightedColimit`).
- **Module-to-category bridge**: `Quantale.LawvereModule.edist`, `Quantale.LawvereModule.toLawvereCat`, `Quantale.LawvereModule.toLawvereCat_isSkeletal`, `Quantale.LawvereModule.edist_lAct`, `Quantale.LawvereModule.isTensor_lAct`, `Quantale.LawvereModule.toLawvereCat_isCocomplete`, `Quantale.LawvereModuleHom.toLawvereFunctor`, and `Quantale.LawvereModuleHom.toLawvereFunctor_isCocontinuous`.

**Sources**: [Hofmann, Seal & Tholen 2014](https://doi.org/10.1017/cbo9781107517288), *Monoidal Topology*; [Dubuc 1970](https://doi.org/10.1007/bfb0060485), *Kan extensions in Enriched Category Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Flagg 1997](https://doi.org/10.1007/s000120050018), *Quantales and continuity spaces*; [Hofmann & Waszkiewicz 2011](https://doi.org/10.1016/j.topol.2011.02.003), *Approximation in quantale-enriched categories*; [Tao, Lai & Zhang 2012](https://doi.org/10.1016/j.fss.2012.09.013), *Quantale-valued preorders: Globalization and cocompleteness*; [Russo 2008](https://doi.org/10.1093/logcom/exn088), *Quantale Modules and their Operators, with Applications*; [Höhle & Kubiak 2010](https://doi.org/10.1016/j.fss.2010.12.001), *A non-commutative and non-idempotent theory of quantale sets*


### The Lawvere-Quantale Weighted Relational Category

`PaperLib.Algebra.Quantale.LawvereRel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/LawvereRel.lean) · 30 public theorems · 9 definitions · 567 lines

This module formalizes the Lawvere-quantale weighted relational category `Quantale.LawvereRel` ($\mathbb{L}\mathsf{Rel}$), whose objects are `u`-small types and whose morphisms are `[0, ∞]`-valued relations composed by tropical matrix multiplication (inf-plus convolution).

**Main declarations**

- `Quantale.LawvereRel`, `Quantale.LawvereRel.of`, `Quantale.LawvereRel.Hom`, `Quantale.LawvereRel.id`, `Quantale.LawvereRel.comp`, `Quantale.LawvereRel.instCategory`, `Quantale.LawvereRel.hom_ext`, `Quantale.LawvereRel.id_entry`, `Quantale.LawvereRel.comp_entry`: category structure on `[0, ∞]`-weighted relations.
- `Quantale.LawvereRel.instPartialOrder`, `Quantale.LawvereRel.instCompleteLattice`, `Quantale.LawvereRel.instAddCommMonoid`: pointwise complete lattice and tropical commutative monoid (`0 := ⊤`, `f + g := min f g`) on hom-sets.
- `Quantale.LawvereRel.ofFun`, `Quantale.LawvereRel.ofEquiv`: graph embedding of functions and induced isomorphisms from carrier equivalences.
- `Quantale.LawvereRel.instMonoidalCategory`, `Quantale.LawvereRel.instSymmetricCategory`, `Quantale.LawvereRel.ihomFunctor`, `Quantale.LawvereRel.curryEquiv`, `Quantale.LawvereRel.instMonoidalClosed`, `Quantale.LawvereRel.ihom_obj_carrier`, `Quantale.LawvereRel.curry_entry`, `Quantale.LawvereRel.uncurry_entry`, `Quantale.LawvereRel.ev_entry`: symmetric monoidal closed structure with tensor product `X × Y`, unit `PUnit`, and internal hom `X ⟹ Z = X × Z`.

**Sources**: [Hofmann, Seal & Tholen 2014](https://doi.org/10.1017/cbo9781107517288), *Monoidal Topology*; [Dubuc 1970](https://doi.org/10.1007/bfb0060485), *Kan extensions in Enriched Category Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Resende 2006](https://doi.org/10.1016/j.aim.2006.02.004), *Étale groupoids and their quantales*; [Höhle & Kubiak 2010](https://doi.org/10.1016/j.fss.2010.12.001), *A non-commutative and non-idempotent theory of quantale sets*; [Tao, Lai & Zhang 2012](https://doi.org/10.1016/j.fss.2012.09.013), *Quantale-valued preorders: Globalization and cocompleteness*


### Multiplicative Filters on Commutative Integral Quantales

`PaperLib.Algebra.Quantale.MultiplicativeFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/MultiplicativeFilter.lean) · 66 public theorems · 5 definitions · 815 lines

This module develops the theory of multiplicative filters (upward-closed submonoids) on commutative integral prequantales and quantales, including generated filters, complete lattice and idempotent integral quantale structures under intersection, principal, comaximal, and codense filters, compactness and coherence, and concrete evaluations and separations on `Bool` and `Multiplicative ℕᵒᵈ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Order.MultiplicativeFilter`: bundled upward-closed submonoid on a commutative integral prequantale `Q` containing `⊤`.
- `PaperLib.Order.MultiplicativeFilter.closure`: multiplicative filter generated by a subset `S : Set Q`.
- `PaperLib.Order.MultiplicativeFilter.principal`: principal multiplicative filter generated by an element `f : Q`.
- `PaperLib.Order.MultiplicativeFilter.comaximal`: comaximal multiplicative filter `{q | q ⊔ a = ⊤}`.
- `PaperLib.Order.MultiplicativeFilter.codense`: codense multiplicative filter `{q | ∀ x, q * x ≤ a → x ≤ a}`.

**Main results**

- `PaperLib.Order.MultiplicativeFilter.mem_closure_iff_exists_list`, `PaperLib.Order.MultiplicativeFilter.mem_closure_iff_exists_pos_of_nonempty`: explicit product characterizations of generated filters.
- `PaperLib.Order.MultiplicativeFilter.mem_inf_iff_exists_sup`, `PaperLib.Order.MultiplicativeFilter.mem_sup_iff_exists_mul`, `PaperLib.Order.MultiplicativeFilter.mul_eq_inf`, `PaperLib.Order.MultiplicativeFilter.isIdempotent_multiplicativeFilter`: complete lattice and idempotent integral quantale structure on `MultiplicativeFilter Q`.
- `PaperLib.Order.MultiplicativeFilter.principal_eq_Ici_of_isIdempotent`, `PaperLib.Order.MultiplicativeFilter.principal_mul_principal`, `PaperLib.Order.MultiplicativeFilter.principal_sup_principal`, `PaperLib.Order.MultiplicativeFilter.isCompactSemilatticeElement_principal`, `PaperLib.Order.MultiplicativeFilter.isCompactSemilatticeElement_iff_exists_principal`: principal-filter calculus and compactness characterization.
- `PaperLib.Order.instIsPrecoherentQuantaleMultiplicativeFilter`, `PaperLib.Order.instIsCompactSemilatticeMultiplicativeFilter`, `PaperLib.Order.instIsCoherentQuantaleMultiplicativeFilter`: algebraic, precoherent, and coherent quantale instances on `MultiplicativeFilter Q`.
- `PaperLib.Order.MultiplicativeFilter.mem_comaximal_of_isMaximalElement`, `PaperLib.Order.MultiplicativeFilter.comaximal_le_codense`, `PaperLib.Order.MultiplicativeFilter.codense_eq_of_isPrimeElement`, `PaperLib.Order.MultiplicativeFilter.comaximal_eq_codense_of_isMaximalElement`: comaximal and codense filter characterizations for prime and maximal elements, together with concrete evaluations on `Bool` and `Multiplicative ℕᵒᵈ`.

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Höhle 2014](https://doi.org/10.1007/s11083-014-9334-8), *Prime Elements of Non-integral Quantales and their Applications*; [Rump & Yang 2013](https://doi.org/10.1016/j.apal.2013.10.007), *Non-commutative logical algebras and algebraic quantales*; [Yetter 1990](https://doi.org/10.2307/2274953), *Quantales and (noncommutative) linear logic*


### Quantale Nuclei, Fixed-Point Quotient Quantales, and Representation

`PaperLib.Algebra.Quantale.Nucleus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/Nucleus.lean) · 72 public theorems · 21 definitions · 965 lines

This module develops nuclei on ordered multiplicative structures and quantales, their fixed-point quotient quantales, and the representation theorem associating a quantale nucleus and quotient isomorphism to every surjective quantale homomorphism:

- Predicate and bundled quantale nuclei (`Quantale.IsNucleus`, `Quantale.Nucleus`), coercion to `ClosureOperator`, multiplicative compatibility `Quantale.Nucleus.map_mul_apply_eq`, and identity nucleus `Quantale.Nucleus.id`;
- Fixed-point quotient carrier `Quantale.NucleusImage j` for `j : Quantale.Nucleus Q`, closure under arbitrary infima `sInf`, complete lattice structure (`val_sInf`, `val_iInf`, `val_inf`, `val_top`, `val_sSup`, `val_iSup`, `val_sup`, `val_bot`), quotient semigroup and quantale structure (`Quantale.NucleusImage.instIsQuantale`), and canonical surjective quotient homomorphism `Quantale.Nucleus.toQuantaleHom`;
- Quotient subset predicate `Quantale.IsQuotient` (`isQuotient_def`, `isQuotient_iff`, `range_eq_isQuotient`, `isQuotient_univ`) and closure under `sInf` and left/right residuation;
- Surjective homomorphism to nucleus representation theorem (`Quantale.Nucleus.ofSurjectiveHom`, `Quantale.Nucleus.quotientIsoOfSurjectiveHom`) factoring any surjective `Quantale.Hom Q R` through `Quantale.NucleusImage`;
- Concrete positive and negative witnesses (`Quantale.exists_nontrivial_quotient_nucleus`, `Quantale.exists_closureOperator_not_isNucleus`).

**Main declarations**

- `Quantale.IsNucleus`, `Quantale.isNucleus_def`, `Quantale.isNucleus_iff`, `Quantale.isNucleus_id`.
- `Quantale.Nucleus`, `Quantale.Nucleus.toClosureOperator`, `Quantale.Nucleus.le_apply`, `Quantale.Nucleus.monotone`, `Quantale.Nucleus.idempotent`, `Quantale.Nucleus.mul_le`, `Quantale.Nucleus.map_mul_apply_eq`, `Quantale.Nucleus.id`.
- `Quantale.NucleusImage`, `Quantale.NucleusImage.coe_injective`, `Quantale.NucleusImage.instPartialOrder`, `Quantale.NucleusImage.instCompleteLattice`, `Quantale.NucleusImage.instSemigroup`, `Quantale.NucleusImage.instIsQuantale`, `Quantale.Nucleus.toQuantaleHom`, `Quantale.Nucleus.toQuantaleHom_surjective`.
- `Quantale.IsQuotient`, `Quantale.isQuotient_def`, `Quantale.isQuotient_iff`, `Quantale.range_eq_isQuotient`, `Quantale.isQuotient_univ`.
- `Quantale.Nucleus.ofSurjectiveHom`, `Quantale.Nucleus.quotientIsoOfSurjectiveHom`, `Quantale.Nucleus.quotientIsoOfSurjectiveHom_apply`, `Quantale.Nucleus.quotientIsoOfSurjectiveHom_symm_apply`.
- `Quantale.exists_nontrivial_quotient_nucleus`, `Quantale.exists_closureOperator_not_isNucleus`.

**Sources**: [Picado & Pultr 2011](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Niefield & Rosenthal 1988](https://doi.org/10.1017/s0305004100065403), *Constructing locales from quantales*; [Yetter 1990](https://doi.org/10.2307/2274953), *Quantales and (noncommutative) linear logic*; [Han & Zhao 2009](https://doi.org/10.1007/s00012-009-0005-3), *The quantic conuclei on quantales*; [Kruml & Paseka 2008](https://doi.org/10.1016/s1570-7954(07)05006-1), *Algebraic and Categorical Aspects of Quantales*; [Borceux & van den Bossche 1986](https://doi.org/10.1007/bf00403411), *Quantales and their sheaves*


### Power-Semigroup Positive Powers and Power-Set Quantale Homomorphisms

`PaperLib.Algebra.Quantale.PowerSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/PowerSemigroup.lean) · 15 public theorems · 1 definitions · 204 lines

This module develops quantale unit and positive-power laws on `PowerSemigroup` together with universal power-set quantale homomorphisms out of `Set (AddIdempSemiring.CommWord α)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Unital power semigroups and positive powers**: identifying `PowerSemigroup.singleton (1 : M)` as a two-sided quantale unit and establishing positive-power (`ℕ+`) laws on singletons and commuting elements (`powerSemigroup_ppow_add_comm`, `powerSemigroup_singleton_ppow`, `powerSemigroup_singleton_one_ppow`, `powerSemigroup_mul_ppow_of_comm`, `powerSemigroup_mul_ppow`).
2. **Power-set quantale homomorphisms**: `commWordPowerSetQuantaleHom` extends any valuation `v : α → M` into a commutative semigroup `M` to a quantale homomorphism `Quantale.Hom (Set (AddIdempSemiring.CommWord α)) (Set M)` compatible with singletons, composition, injectivity, surjectivity, and `PowerSemigroup.map`.

**Main definitions**

- `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom`: power-set quantale homomorphism `Set (AddIdempSemiring.CommWord α) → Set M` induced by `v : α → M`.

**Main results**

- `PaperLib.Algebra.Quantale.powerSemigroup_isTwoSidedQuantaleUnit_singleton_one`.
- `PaperLib.Algebra.Quantale.powerSemigroup_ppow_add_comm`, `PaperLib.Algebra.Quantale.powerSemigroup_singleton_ppow`, `PaperLib.Algebra.Quantale.powerSemigroup_singleton_one_ppow`, `PaperLib.Algebra.Quantale.powerSemigroup_mul_ppow_of_comm`, `PaperLib.Algebra.Quantale.powerSemigroup_mul_ppow`.
- `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom_def`, `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom_apply`, `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom_singleton`, `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom_singleton_of`, `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom_id`, `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom_comp`, `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom_injective_iff`, `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom_surjective_iff`, `PaperLib.Algebra.Quantale.commWordPowerSetQuantaleHom_coe_powerSemigroup`.

**Literature-linked results**

- *theorem, related* — Two-sided unit law for {1}, positive-power identities in power semigroups, and functoriality, injectivity/surjectivity characterizations, and power-semigroup agreement for power-set quantale morphisms. (15 declarations; Mulvey 1986; Howie 1995)

**Sources**: [Mulvey 1986](https://zbmath.org/?q=an%3A0633.46065), *&*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### The Lawvere Unit-Interval Quantale and Quantitative Non-Expansiveness

`PaperLib.Algebra.Quantale.UnitIntervalMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quantale/UnitIntervalMetric.lean) · 82 public theorems · 8 definitions · 1,114 lines

This module develops the truncated-arithmetic truth-value algebra on the closed unit interval `[0, 1]` (`unitInterval`), its opposite-ordered commutative integral unital quantale structure `Quantale.UnitIntervalQuantale` (Lawvere's `[0, 1]`-enriched metric truth-value quantale), and quantitative non-expansiveness inequalities for the quantale connectives, `ℝ≥0∞`-scaling, lattice operations, infima/suprema, and 1-bounded pseudometrics.

**Main declarations**

- Truth-value connectives on `unitInterval`: `Quantale.qAdd`, `Quantale.qImp`, `Quantale.qNeg`, `Quantale.qScale`, `Quantale.qAnd`, `Quantale.qOr`.
- Algebraic, residuation, negation, and scaling laws: `Quantale.qAdd_comm`, `Quantale.qAdd_assoc`, `Quantale.qAdd_mono`, `Quantale.le_qAdd_iff_qImp_le`, `Quantale.qImp_one`, `Quantale.qImp_eq_qNeg_iff`, `Quantale.qScale_qAdd_le`, `Quantale.qScale_add_le`, `Quantale.qScale_mul_le`, `Quantale.qScale_mul_eq_of_le_one_or_one_le`, `Quantale.qScale_sInf`, `Quantale.qScale_sSup`.
- Lawvere quantale carrier: `Quantale.UnitIntervalQuantale`, `Quantale.UnitIntervalQuantale.instLinearOrder`, `Quantale.UnitIntervalQuantale.instCompleteLattice`, `Quantale.UnitIntervalQuantale.instCommMonoid`, `Quantale.UnitIntervalQuantale.instIsQuantale`, `Quantale.UnitIntervalQuantale.qImpObj`, `Quantale.UnitIntervalQuantale.mul_le_iff_le_qImpObj`.
- Non-expansiveness inequalities: `Quantale.dist_qAdd_le`, `Quantale.dist_qImp_le`, `Quantale.dist_qNeg_eq`, `Quantale.dist_qScale_le`, `Quantale.dist_max_le`, `Quantale.dist_min_le`, `Quantale.dist_iSup_le`, `Quantale.dist_iInf_le`, `Quantale.dist_metric_le_tensor`.
- Explicit witnesses: `Quantale.qAdd_half_three_quarters`, `Quantale.qImp_quarter_three_quarters`, `Quantale.exists_not_idempotent_unitIntervalQuantale`, `Quantale.exists_qScale_mul_ne`.

**Sources**: [Hofmann, Seal & Tholen 2014](https://doi.org/10.1017/cbo9781107517288), *Monoidal Topology*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Flagg 1997](https://doi.org/10.1007/s000120050018), *Quantales and continuity spaces*; [Kopperman, Matthews & Pajoohesh 2004](https://doi.org/10.4995/agt.2004.2000), *Partial metrizability in value quantales*


