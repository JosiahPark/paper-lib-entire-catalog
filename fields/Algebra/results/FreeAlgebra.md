# Free Algebra

Area `PaperLib.Algebra.FreeAlgebra` of DeepMind's PaperLib: 12 modules, 663 public theorems, 236 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CohnLewinFoxCalculus/FoxCalculusCentralizer` | 67 | Free Algebra Derivations, Fox Calculus, Weak Algorithm, and Centralizers |
| `FreeExtension/Basic` | 91 | Free Associative Semiring and Ring Extensions |
| `FreeProduct/Basic` | 78 | Free Products of Associative Algebras with Free Algebras |
| `FreeProduct/Basis` | 41 | Alternating Monomial Bases for Free Products with Free Algebras |
| `GLHopfParabolicInterop/BorelParabolicHopf` | 18 | General Linear Coordinate Hopf Algebras and Borel / Parabolic Quotients |
| `GLHopfParabolicInterop/ParabolicLieBialgebra` | 36 | Infinitesimal Lie Coalgebras, Parabolic Coideals, and `GL_2`/`B_2` Lie Bialgebras |
| `HopfModTaftNicholsInterop/TaftNicholsBridge` | 98 | Taft and Nichols Finite Hopf Module Realization Bridge |
| `LyndonMagnus/LyndonMagnusEmbedding` | 41 | Lyndon Words, Chen–Fox–Lyndon Factorization, Witt Formula, and the Magnus Embedding |
| `MinDegree` | 16 | Homogeneous Projections and Minimum Degree in Free Algebras |
| `PreLieEnvelopingInterop/PreLieBridge` | 74 | Pre-Lie and Lie Universal Enveloping Algebra Bridge |
| `Primitive` | 7 | Primitivity of Free Associative Algebras |
| `SLHopfBicrossedInterop/BorelBicrossedBridge` | 96 | Special Linear and Borel Coordinate Hopf Algebras and Bicrossed Products |

### Free Algebra Derivations, Fox Calculus, Weak Algorithm, and Centralizers

`PaperLib.Algebra.FreeAlgebra.CohnLewinFoxCalculus.FoxCalculusCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/CohnLewinFoxCalculus/FoxCalculusCentralizer.lean) · 67 public theorems · 17 definitions · 1,292 lines

Flags: 1 formalization caveat

Foundational noncommutative algebra for `FreeAlgebra R X`, proved under standard Lean axioms:

1. Power rule, generator extensionality, and universal bijection on canonical `TauCeti.BimoduleDerivation` (`FreeAlgebra.bimoduleDeriv_map_pow`, `FreeAlgebra.bimoduleDeriv_ext_ι`, `FreeAlgebra.bimoduleDerivEquiv`).
2. Right and left Fox partial derivatives (`FreeAlgebra.augment`, `FreeAlgebra.foxRightDeriv`, `FreeAlgebra.foxLeftDeriv`, `FreeAlgebra.foxRightFinsupp`, `FreeAlgebra.foxReconstruct`) and exactness of the augmentation ideal sequence (`FreeAlgebra.augmentation_foxExactDecomposition`).
3. Word-length filtration (`FreeAlgebra.wordDeg`, `FreeAlgebra.IsHomogeneousDeg`, `FreeAlgebra.homogComp`), degree additivity via a bi-invariant shortlex order on `FreeMonoid X`, `FreeAlgebra.domain_and_unitGroup_eq_base`, and `FreeAlgebra.unitsEquiv`.
4. Homogeneous weak algorithm (`FreeAlgebra.homogeneous_weakAlgorithm`), leading-coefficient scalar commutation, power commutation, Cohn's centralizer theorem (`FreeAlgebra.commutingPair_centralizer_commutative`), and word commutation on `FreeMonoid X` (`FreeMonoid.commute_iff_exists_pow`).
5. Concrete non-vacuity witnesses on `FreeAlgebra ℚ (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`bimoduleDeriv_map_pow`, `bimoduleDeriv_ext_ι`, `bimoduleDerivEquiv`, `bimoduleDerivEquiv_apply_ι`, `bimoduleDerivEquiv_symm_apply`, `augment`, `augment_def`, `augment_ι`, `augment_algebraMap`, `augment_one`, `augment_mul`, `foxRightDeriv`, `foxLeftDeriv`, `foxRightDeriv_one`, `foxRightDeriv_algebraMap`, `foxRightDeriv_ι`, `foxLeftDeriv_one`, `foxLeftDeriv_algebraMap`, `foxLeftDeriv_ι`, `foxRightDeriv_mul`, `foxLeftDeriv_mul`, `foxRightFinsupp`, `foxRightFinsupp_apply`, `foxReconstruct`, `foxReconstruct_apply`, `foxReconstruct_mul_right`, `foxRightFinsupp_reconstruct`, `augmentation_foxExactDecomposition`, `homogComp`, `wordDeg`, `wordDeg_def`, `IsHomogeneousDeg`, `isHomogeneousDeg_iff`, `wordDeg_zero`, `wordDeg_algebraMap`, `wordDeg_one`, `wordDeg_ι`, `wordDeg_add_le`, `wordDeg_mul_le`, `isHomogeneousDeg_zero` …

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Cohn 1963](https://doi.org/10.1090/s0002-9947-1963-0153696-8), *Rings With a Weak Algorithm*; [Cohn 1964](https://doi.org/10.1112/plms/s3-14.4.618), *Subalgebras of Free Associative Algebras*; [Bergman 1969](https://doi.org/10.1090/s0002-9947-1969-0236208-5), *Centralizers in Free Associative Algebras*


### Free Associative Semiring and Ring Extensions

`PaperLib.Algebra.FreeAlgebra.FreeExtension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/FreeExtension/Basic.lean) · 91 public theorems · 28 definitions · 980 lines

Given an arbitrary (not necessarily commutative) unital associative semiring or ring `R` and a type `X` of indeterminates, this module constructs the **free associative semiring/ring extension** `FreeExtension R X` ($R\langle X \rangle_{\mathrm{ext}} \cong R *_{\mathbb{N}} \mathbb{N}\langle X \rangle$; Lausch–Nöbauer, *Algebra of Polynomials*, Ch. 1, §2; Cohn, *Free Rings and Their Relations*, Ch. 0) as `RingQuot (FreeExtension.Rel R X)` over `FreeAlgebra ℕ (R ⊕ X)`. Scalars `C r` and indeterminates `X x` need not commute.

**Main declarations**

- `PaperLib.FreeExtension.Rel`, `PaperLib.FreeExtension`, `PaperLib.FreeExtension.C`, `PaperLib.FreeExtension.X`: defining scalar relation, quotient carrier, scalar homomorphism, indeterminate map, and compatible `Semiring` and `Ring` structures (`commute_C_natCast`, `C_neg_one_mul`, `mul_C_neg_one`, `commute_C_intCast`).
- `PaperLib.FreeExtension.hom_ext`, `PaperLib.FreeExtension.lift`, `PaperLib.FreeExtension.coprodLiftEquiv` (with alias `PaperLib.FreeExtension.liftEquiv`), `PaperLib.FreeExtension.induction_on`, `PaperLib.FreeExtension.adjoin_C_X_eq_top`, `PaperLib.FreeExtension.subringClosure_C_X_eq_top`: universal coproduct property, structural induction, and generation.
- `PaperLib.FreeExtension.eval`, `PaperLib.FreeExtension.subst`, `PaperLib.FreeExtension.C_injective`, `PaperLib.FreeExtension.nontrivial_iff`, `PaperLib.FreeExtension.X_injective`, `PaperLib.FreeExtension.X_ne_C`: evaluation, polynomial substitution, faithfulness of `C` and `X`, and scalar-indeterminate disjointness.
- `PaperLib.FreeExtension.map`, `PaperLib.FreeExtension.congr`, `PaperLib.FreeExtension.mulOppositeEquiv`, `PaperLib.FreeExtension.isEmptyEquiv`, `PaperLib.FreeExtension.sumEquiv`: bifunctoriality, congruence, opposite isomorphism, empty-alphabet collapse, and iterated extension isomorphism.
- `PaperLib.FreeExtension.exists_finset_lift_eq_of_eqOn`, `PaperLib.FreeExtension.exists_finset_eval_eq_of_eqOn`, `PaperLib.FreeExtension.exists_finset_subst_eq_of_eqOn`: universal finite variable support.
- `PaperLib.FreeExtension.toFreeAlgebra`, `PaperLib.FreeExtension.toFreeAlgebra_surjective`, `PaperLib.FreeExtension.equivFreeAlgebraOfCommute`, `PaperLib.FreeExtension.equivFreeAlgebraOfSurjectiveNatCast`, `PaperLib.FreeExtension.equivFreeAlgebraOfSurjectiveIntCast`, `PaperLib.FreeExtension.natEquivFreeAlgebra`, `PaperLib.FreeExtension.intEquivFreeAlgebra`, `PaperLib.FreeExtension.zmodEquivFreeAlgebra`: comparison with `FreeAlgebra R X` and prime-quotient isomorphisms.
- `PaperLib.FreeExtension.C_single_mul_X_ne_X_mul_C_single`, `PaperLib.FreeExtension.X_false_mul_X_true_ne`, `PaperLib.FreeExtension.C_piSingle_mul_X_ne_X_mul_C_piSingle`, `PaperLib.FreeExtension.not_injective_toFreeAlgebra`: explicit noncommutative separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Free associative semiring/ring extension R&lt;X>_ext without scalar centrality, universal coproduct property, substitution, and base-change functoriality. (34 declarations; Lausch & Nöbauer 1973; Cohn 1959)
- *theorem, close match* — Nontriviality, empty-alphabet equivalence with R, quotient onto central FreeAlgebra when R is commutative, and matrix noncommutativity witnesses. (62 declarations; Bergman 1974; Bergman 1978; Cohn 2006)

**Sources**: [Lausch & Nöbauer 1973](https://doi.org/10.1016/s0924-6509(08)x7033-3), *Algebra of Polynomials*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Cohn 1959](https://doi.org/10.1007/bf01181410), *On the free product of associative rings*; [Bergman 1974](https://doi.org/10.1090/s0002-9947-1974-0357502-5), *Modules Over Coproducts of Rings*; [Bergman 1978](https://doi.org/10.1016/0001-8708(78)90010-5), *The diamond lemma for ring theory*


### Free Products of Associative Algebras with Free Algebras

`PaperLib.Algebra.FreeAlgebra.FreeProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/FreeProduct/Basic.lean) · 78 public theorems · 19 definitions · 995 lines

Given a commutative semiring `K`, a unital associative `K`-algebra `A`, and an arbitrary type `X` of indeterminates, this module constructs the free product (categorical coproduct in the category of unital associative `K`-algebras)

**Main definitions**

- `PaperLib.FreeAlgebra.FreeProduct.Rel`: defining `K`-algebra relation on `FreeAlgebra K (A ⊕ X)`.
- `PaperLib.FreeAlgebra.FreeProduct`: the free product $A *_K K\langle X \rangle$, equipped with canonical `Semiring`, `Algebra K`, and (when `K` is a `CommRing` and `A` is a `Ring`) compatible `Ring` instances.
- `PaperLib.FreeAlgebra.FreeProduct.mkAlgHom`, `PaperLib.FreeAlgebra.FreeProduct.iotaA`, `PaperLib.FreeAlgebra.FreeProduct.X`, `PaperLib.FreeAlgebra.FreeProduct.iotaX`: quotient map, canonical factor homomorphisms, and formal indeterminates.
- `PaperLib.FreeAlgebra.FreeProduct.lift`, `PaperLib.FreeAlgebra.FreeProduct.coprod`, `PaperLib.FreeAlgebra.FreeProduct.liftEquiv`, `PaperLib.FreeAlgebra.FreeProduct.coprodEquiv`: universal lifting homomorphisms and bundled coproduct bijections.
- `PaperLib.FreeAlgebra.FreeProduct.eval`, `PaperLib.FreeAlgebra.FreeProduct.subst`, `PaperLib.FreeAlgebra.FreeProduct.map`, `PaperLib.FreeAlgebra.FreeProduct.congr`, `PaperLib.FreeAlgebra.FreeProduct.isEmptyEquiv`, `PaperLib.FreeAlgebra.FreeProduct.baseRingEquiv`, `PaperLib.FreeAlgebra.FreeProduct.sumEquiv`: evaluation, substitution, bifunctoriality, and canonical collapse and associativity isomorphisms.

**Main results**

- `PaperLib.FreeAlgebra.FreeProduct.hom_ext`, `PaperLib.FreeAlgebra.FreeProduct.hom_ext'`: homomorphism extensionality on `iotaA` and `X` (or `iotaX`).
- `PaperLib.FreeAlgebra.FreeProduct.induction_on`, `PaperLib.FreeAlgebra.FreeProduct.adjoin_iotaA_X_eq_top`: structural induction and algebra generation.
- `PaperLib.FreeAlgebra.FreeProduct.iotaA_injective`, `PaperLib.FreeAlgebra.FreeProduct.nontrivial_iff`, `PaperLib.FreeAlgebra.FreeProduct.iotaX_eq_zero_iff`, `PaperLib.FreeAlgebra.FreeProduct.iotaX_injective_iff`, `PaperLib.FreeAlgebra.FreeProduct.X_injective`, `PaperLib.FreeAlgebra.FreeProduct.X_ne_iotaA`: unconditional embedding of `A`, exact kernel and injectivity criterion for `iotaX`, and faithfulness and disjointness of indeterminates.

**Literature-linked results**

- *theorem, exact match* — Universal coproduct property, homomorphism extensionality, structural induction, generation, evaluation/substitution chain rules, unconditional embedding of A, exact kernel and injectivity criterion for iotaX, faithfulness and disjointness of indeterminates, bifunctoriality, and collapse/associativity laws. (78 declarations; Cohn 1959; Cohn 2006; Bergman 1974)

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Cohn 1959](https://doi.org/10.1007/bf01181410), *On the free product of associative rings*; [Bergman 1974](https://doi.org/10.1090/s0002-9947-1974-0357502-5), *Modules Over Coproducts of Rings*


### Alternating Monomial Bases for Free Products with Free Algebras

`PaperLib.Algebra.FreeAlgebra.FreeProduct.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/FreeProduct/Basis.lean) · 41 public theorems · 28 definitions · 1,422 lines

Given a commutative semiring `K`, a unital associative `K`-algebra `A` admitting a `K`-basis `b : Module.Basis ι K A` with distinguished index `i₀ : ι` satisfying `b i₀ = 1`, and an arbitrary type `X` of indeterminates, this module constructs the induced `K`-basis of alternating monomials for `FreeProduct K A X` ($A *_K K\langle X \rangle$) by van der Waerden's representation method on the free `K`-module of alternating words. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.FreeAlgebra.FreeProduct.IsAlternatingWord`, `PaperLib.FreeAlgebra.FreeProduct.AlternatingWord`: inductive characterization and carrier of $I$-reduced alternating words over `(I, X)` where `I = {i : ι // i ≠ i₀}`.
- `PaperLib.FreeAlgebra.FreeProduct.altMonomial`: alternating monomial $m_b(w)$ associated to an alternating word $w$.
- `PaperLib.FreeAlgebra.FreeProduct.AlternatingTuple`, `PaperLib.FreeAlgebra.FreeProduct.AlternatingTuple.equivSigma`, `PaperLib.FreeAlgebra.FreeProduct.altTupleMonomial`, `PaperLib.FreeAlgebra.FreeProduct.alternatingTupleEquivWord`: alternating tuples $\bigsqcup_{n \ge 0} (\iota \times (X \times \iota)^n)$, their monomials $M_b(t)$, and the canonical bijection to alternating words.
- `PaperLib.FreeAlgebra.FreeProduct.vdwEndX`, `PaperLib.FreeAlgebra.FreeProduct.vdwHomA`, `PaperLib.FreeAlgebra.FreeProduct.vdwLift`: van der Waerden representation of `FreeProduct K A X` on the free `K`-module `AlternatingWord {i : ι // i ≠ i₀} X →₀ K`.
- `PaperLib.FreeAlgebra.FreeProduct.altMonomialBasis`, `PaperLib.FreeAlgebra.FreeProduct.altTupleBasis`, `PaperLib.FreeAlgebra.FreeProduct.altWordReprEquiv`: induced `K`-bases of alternating monomials and alternating tuple monomials and the explicit coordinate isomorphism.

**Main results**

- `PaperLib.FreeAlgebra.FreeProduct.isAlternatingWord_iff_isChain`: equivalence between inductive alternating words and lists having no two consecutive `Sum.inl` entries.
- `PaperLib.FreeAlgebra.FreeProduct.altMonomial_alternatingTupleEquivWord`: compatibility of alternating word and tuple monomials under the bijection.
- `PaperLib.FreeAlgebra.FreeProduct.vdwLift_altMonomial_single_empty`: action of alternating monomials on the empty basis vector under the van der Waerden representation.
- `PaperLib.FreeAlgebra.FreeProduct.exists_isCompl_range_iotaA`, `PaperLib.FreeAlgebra.FreeProduct.exists_isCompl_range_iotaX`, `PaperLib.FreeAlgebra.FreeProduct.range_iotaA_inter_range_iotaX`, `PaperLib.FreeAlgebra.FreeProduct.iotaA_basis_mul_X_ne`, `PaperLib.FreeAlgebra.FreeProduct.X_mul_X_ne_comm`: direct-summand decompositions, exact factor intersection `K · 1`, and noncommutative separation witnesses.
- `PaperLib.FreeAlgebra.FreeProduct.exists_altMonomialBasis_of_field`, `PaperLib.FreeAlgebra.FreeProduct.exists_altMonomialBasis_center`, `PaperLib.FreeAlgebra.FreeProduct.exists_altMonomialBasis_of_center`: specializations to arbitrary nontrivial algebras over a field and to division rings over their centers.

**Literature-linked results**

- *theorem, exact match* — Alternating-word/chain equivalence, compatibility of word and tuple monomials, van der Waerden representation theorems, direct-summand decompositions, exact intersection K*1, noncommutative separation, and specializations to algebras over fields and division rings over centers. (41 declarations; Bergman 1974; Cohn 2006; Cohn 1995)

**Sources**: [Bergman 1974](https://doi.org/10.1090/s0002-9947-1974-0357502-5), *Modules Over Coproducts of Rings*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*


### General Linear Coordinate Hopf Algebras and Borel / Parabolic Quotients

`PaperLib.Algebra.FreeAlgebra.GLHopfParabolicInterop.BorelParabolicHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/GLHopfParabolicInterop/BorelParabolicHopf.lean) · 18 public theorems · 2 definitions · 539 lines

This module connects the localized general linear coordinate Hopf algebra (`TauCeti.GeneralLinear.CoordinateRing`, `TauCeti.GeneralLinear.coordinateRingMap`, `TauCeti.GeneralLinear.comul`), the standard Borel upper-triangular quotient (`TauCeti.GeneralLinear.UpperTriangular.definingHopfIdeal`, `TauCeti.GeneralLinear.UpperTriangular.coordinateHopfAlgebra`), and the dynamic weight-parabolic Levi and unipotent decompositions (`TauCeti.GeneralLinear.Dynamic.weightLeviInParabolicHopfIdeal`, `TauCeti.GeneralLinear.Dynamic.weightUnipotentInParabolicHopfIdeal`, `TauCeti.GeneralLinear.Dynamic.weightLeviInParabolicCoordinateIso`, `TauCeti.GeneralLinear.Dynamic.weightLeviInParabolicGroupSchemeIso`).

**Main definitions**

- `PaperLib.Algebra.GLHopfParabolicInterop.borelFromCoordRing`: canonical `R`-algebra homomorphism from the localized general linear coordinate ring `O(GL_n)` onto the standard upper-triangular Borel coordinate Hopf algebra `O(B_n)`.

**Main results**

- `PaperLib.Algebra.GLHopfParabolicInterop.borelFromCoordRing_surjective`, `PaperLib.Algebra.GLHopfParabolicInterop.borelQuotient_X_eq_zero_of_lt`: surjectivity of `O(GL_n) → O(B_n)` and vanishing of strictly subdiagonal matrix coordinates.
- `PaperLib.Algebra.GLHopfParabolicInterop.borelQuotient_comul_compat`, `PaperLib.Algebra.GLHopfParabolicInterop.borelQuotient_counit_compat`, `PaperLib.Algebra.GLHopfParabolicInterop.borelQuotient_antipode_compat`: compatibility of the Borel quotient with the localized `GL_n` comultiplication, counit, and antipode.
- `PaperLib.Algebra.GLHopfParabolicInterop.borelQuotient_comul_X_upper`, `PaperLib.Algebra.GLHopfParabolicInterop.isGroupLikeElem_borelQuotient_diag`: upper-triangular collapse of matrix-entry comultiplication in `O(B_n)` and group-likeness of diagonal entries.
- `PaperLib.Algebra.GLHopfParabolicInterop.parabolicLevi_hopfIdeal_exact`, `PaperLib.Algebra.GLHopfParabolicInterop.parabolicLevi_hopfIdeal_kerOfSurjective`, `PaperLib.Algebra.GLHopfParabolicInterop.parabolicLevi_coordinateIso_compat`, `PaperLib.Algebra.GLHopfParabolicInterop.parabolicUnipotent_hopfIdeal_exact`: exactness of the relative Levi and unipotent Hopf ideals inside the weight-parabolic coordinate Hopf algebra `O(P(w))`.
- `PaperLib.Algebra.GLHopfParabolicInterop.parabolicLevi_sup_unipotent_eq_augmentation`: scheme-level disjointness `L(w) ∩ U(w) = 1` inside `P(w)`, expressed as `I_{L ⊂ P}(w) ⊔ I_{U ⊂ P}(w) = I_{P(w)}`.
- `PaperLib.Algebra.GLHopfParabolicInterop.borelRestriction_weightParabolic_le`, `PaperLib.Algebra.GLHopfParabolicInterop.dynamicLevi_groupScheme_borelRestriction`, `PaperLib.Algebra.GLHopfParabolicInterop.weightLeviToParabolic_comp_borelInclusion`, `PaperLib.Algebra.GLHopfParabolicInterop.borel_inclusion_weightParabolic`: canonical closed immersions from `B_n` into Borel-compatible weight parabolics `P(w)` and restriction of dynamic Levi quotients to `B_n`.

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups: The Theory of Group Schemes of Finite Type over a Field*; Jantzen 2003, *Representations of Algebraic Groups*


### Infinitesimal Lie Coalgebras, Parabolic Coideals, and `GL_2`/`B_2` Lie Bialgebras

`PaperLib.Algebra.FreeAlgebra.GLHopfParabolicInterop.ParabolicLieBialgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/GLHopfParabolicInterop/ParabolicLieBialgebra.lean) · 36 public theorems · 28 definitions · 1,377 lines

This module connects the localized general linear coordinate Hopf algebra (`TauCeti.GeneralLinear.CoordinateRing`, `TauCeti.GeneralLinear.comul`), weight-parabolic and Borel quotients (`TauCeti.GeneralLinear.weightParabolicCoordinateMap`, `TauCeti.GeneralLinear.UpperTriangular.coordinateMap`), cotangent spaces (`TauCeti.Bialgebra.CotangentSpace`, `TauCeti.GeneralLinear.cotangentDualMatrixEquiv`), and exterior-tensor Lie bialgebra carriers (`TensorProduct.LieModule.skewSubmodule`, `TensorProduct.LieModule.altIncl`, `TensorProduct.LieModule.altToSkew`, `LieBialgebra` from `PaperLib.Algebra.Lie.Bialgebra`), proved entirely under standard Lean axioms.

**Main declarations**

- Section 1 (`hopfCocommutator`, `comulCocommutator`, `comulCocommutatorSkew`, `altToSkew_comulCocommutator_simp`, `infinitesimalCobraket`, `infinitesimalCobraket_skewSubmodule_factor`, `glCotangentLieCoalgebra`, `weightParabolic_cotangent_ker_isLieCoideal`, `borel_cotangent_ker_isLieCoideal`, `cotangentDualMatrixEquiv_dualBracket_eq`): Hopf cocommutators, `altToSkew` factorization on matrix entries, cotangent-space infinitesimal cobrackets factoring through `skewSubmodule`, Lie coalgebra structure on `T_e^* GL_n`, and parabolic/Borel Lie coideals.
- Section 2 (`gl2_comulCocommutator_ne_zero`, `borel2_hopfCocommutator_ne_zero`, `borel2_infinitesimalCobraket_ne_zero`, `gl2_standard_lieBialgebra`, `borel2_standard_lieBialgebra`): explicit `GL_2` and `B_2` non-vacuity and Drinfeld coboundary Lie bialgebra witnesses over any `[Nontrivial R]`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups: The Theory of Group Schemes of Finite Type over a Field*; [Michaelis 1980](https://doi.org/10.1016/0001-8708(80)90056-0), *Lie coalgebras*; [Drinfeld 1990](https://doi.org/10.1142/9789812798336_0009), *Hamiltonian structures on Lie groups, Lie bialgebras and the geometric meaning of the classical Yang–Baxter equations*


### Taft and Nichols Finite Hopf Module Realization Bridge

`PaperLib.Algebra.FreeAlgebra.HopfModTaftNicholsInterop.TaftNicholsBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/HopfModTaftNicholsInterop/TaftNicholsBridge.lean) · 98 public theorems · 48 definitions · 1,293 lines

Interoperability bridge between `FreeAlgebra`, `TauCeti.FiniteHopfModuleCat`, right Hopf modules (`PaperLib.Algebra.HopfAlgebra.HopfModule`), and `HopfAlgebra.TaftHopf` / `HopfAlgebra.NicholsHopf` under standard Lean axioms (`\label{sec:tnh-bridge}`).

**Public declarations** (extracted from source; the module docstring lists none)

`taftFreeAlgebraHom`, `taftFreeAlgebraHom_def`, `taftFreeAlgebraHom_iota`, `taftFreeAlgebraHom_surjective`, `nicholsFreeAlgebraHom`, `nicholsFreeAlgebraHom_def`, `nicholsFreeAlgebraHom_iota_none`, `nicholsFreeAlgebraHom_iota_some`, `nicholsFreeAlgebraHom_surjective`, `TaftOperatorModule`, `taftOperatorAlgHom`, `taftOperatorAlgHom_def`, `taftOperatorAlgHom_g`, `taftOperatorAlgHom_x`, `taftOperatorAlgHom_basisElem`, `taftFiniteHopfModuleOfOperators`, `taftFiniteHopfModuleOfOperatorsEquiv`, `taftFiniteHopfModuleOfOperatorsEquiv_smul`, `taftFiniteHopfModuleOfOperators_basisElem_smul`, `taftFiniteHopfModuleOfOperators_g_smul`, `taftFiniteHopfModuleOfOperators_x_smul`, `taftFiniteHopfModuleOfOperators_finrank`, `taftFiniteHopfModuleOfOperatorsHom`, `taftFiniteHopfModuleOfOperatorsHom_apply`, `NicholsOperatorModule`, `nicholsOperatorAlgHom`, `nicholsOperatorAlgHom_def`, `nicholsOperatorAlgHom_g`, `nicholsOperatorAlgHom_x`, `nicholsOperatorAlgHom_gx`, `nicholsOperatorAlgHom_basisElem`, `nicholsFiniteHopfModuleOfOperators`, `nicholsFiniteHopfModuleOfOperatorsEquiv`, `nicholsFiniteHopfModuleOfOperatorsEquiv_smul`, `nicholsFiniteHopfModuleOfOperators_basisElem_smul`, `nicholsFiniteHopfModuleOfOperators_g_smul`, `nicholsFiniteHopfModuleOfOperators_x_smul`, `nicholsFiniteHopfModuleOfOperators_finrank`, `nicholsFiniteHopfModuleOfOperatorsHom`, `nicholsFiniteHopfModuleOfOperatorsHom_apply` …

**Sources**: [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Taft 1971](https://doi.org/10.1073/pnas.68.11.2631), *The Order of the Antipode of Finite-dimensional Hopf Algebra*; [Nichols 1978](https://doi.org/10.1080/00927877808822306), *Bialgebras of type one*


### Lyndon Words, Chen–Fox–Lyndon Factorization, Witt Formula, and the Magnus Embedding

`PaperLib.Algebra.FreeAlgebra.LyndonMagnus.LyndonMagnusEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/LyndonMagnus/LyndonMagnusEmbedding.lean) · 41 public theorems · 15 definitions · 1,397 lines

This module unifies the classical combinatorics and algebra of Lyndon words, free Lie algebras, and free groups under standard Lean axioms:

1. **Lyndon words and proper-suffix characterization (`Data.GrayKleeneLyndon.IsLyndonWord`, `Data.GrayKleeneLyndon.isLyndonWord_iff_lt_proper_suffix`)**: equivalence with `List.IsLyndon` and the theorem that over a linear order, a nonempty word `w` is Lyndon iff `w < v` for every proper nonempty suffix `v` of `w`.
2. **Duval's standard factorization and Chen–Fox–Lyndon unique factorization (`Data.GrayKleeneLyndon.duvalStandardFactorization`, `Data.GrayKleeneLyndon.chenFoxLyndonFactor`, `Data.GrayKleeneLyndon.chenFoxLyndon_uniqueFactorization`)**: splitting any Lyndon word of length `≥ 2` into `u ++ v = w` where `v` is the longest proper nonempty Lyndon suffix (`u < v`), and decomposing any word uniquely into a lexicographically nonincreasing chain `l₁ ≥ l₂ ≥ ⋯ ≥ l_k` of Lyndon words.
3. **Witt's necklace-counting dimension formula via Möbius inversion (`Data.GrayKleeneLyndon.wittNecklaceCount`, `Data.GrayKleeneLyndon.card_lyndonWords_eq_wittNecklaceCount`, `Data.GrayKleeneLyndon.freeLieAlgebra_homogeneous_finrank_eq_witt`)**: divisor-sum identity, Möbius inversion formula, Lyndon word count, and homogeneous / lower-central-quotient rank of `FreeLieAlgebra`.
4. **Magnus faithful embedding and residual torsion-free nilpotence of free groups (`Data.GrayKleeneLyndon.magnusPowerSeriesHom`, `Data.GrayKleeneLyndon.magnusPowerSeries_injective_freeGroup`, `Data.GrayKleeneLyndon.freeGroupMagnusSubgroup`, `Data.GrayKleeneLyndon.freeGroup_residually_torsionFree_nilpotent`, `Data.GrayKleeneLyndon.iInf_lowerCentralSeries_freeGroup_eq_bot`)**: embedding `FreeGroup α` into the integral Magnus unit group `1 + I ⊆ ℤ⟨⟨α⟩⟩` via `x_i ↦ 1 + X_i`, congruence subgroups `M_n(α)`, torsion-freeness and nilpotency of `FreeGroup α ⧸ M_n(α)`, trivial intersection of the lower central series, and concrete witnesses on `FreeGroup (Fin 2)` and `List Bool`.

**Main declarations**

- `Data.GrayKleeneLyndon.IsLyndonWord`, `Data.GrayKleeneLyndon.isLyndonWord_iff_listIsLyndon`, `Data.GrayKleeneLyndon.isLyndonWord_iff_lt_proper_suffix`
- `Data.GrayKleeneLyndon.duvalStandardFactorization`, `Data.GrayKleeneLyndon.duvalStandardFactorization_spec`, `Data.GrayKleeneLyndon.chenFoxLyndonFactor`, `Data.GrayKleeneLyndon.chenFoxLyndonFactor_flatten`, `Data.GrayKleeneLyndon.mem_chenFoxLyndonFactor_isLyndonWord`, `Data.GrayKleeneLyndon.isChain_chenFoxLyndonFactor`, `Data.GrayKleeneLyndon.chenFoxLyndon_uniqueFactorization`
- `Data.GrayKleeneLyndon.wittNecklaceCount`, `Data.GrayKleeneLyndon.sum_mul_wittNecklaceCount_eq_pow`, `Data.GrayKleeneLyndon.wittNecklaceCount_moebius_formula`, `Data.GrayKleeneLyndon.card_lyndonWords_eq_wittNecklaceCount`, `Data.GrayKleeneLyndon.freeLieAlgebra_homogeneous_finrank_eq_witt`, `Data.GrayKleeneLyndon.freeLieAlgebra_lowerCentralQuotient_finrank_eq_witt`
- `Data.GrayKleeneLyndon.magnusPowerSeriesHom`, `Data.GrayKleeneLyndon.magnusPowerSeriesHom_of`, `Data.GrayKleeneLyndon.magnusPowerSeries_injective_freeGroup`, `Data.GrayKleeneLyndon.magnusCongruenceSubgroup`, `Data.GrayKleeneLyndon.freeGroupMagnusSubgroup`, `Data.GrayKleeneLyndon.quotient_freeGroupMagnusSubgroup_torsionFree`, `Data.GrayKleeneLyndon.lowerCentralSeries_le_freeGroupMagnusSubgroup`, `Data.GrayKleeneLyndon.quotient_freeGroupMagnusSubgroup_isNilpotent`, `Data.GrayKleeneLyndon.freeGroup_residually_torsionFree_nilpotent`, `Data.GrayKleeneLyndon.iInf_lowerCentralSeries_freeGroup_eq_bot`

**Sources**: Bourbaki 1998, *Lie Groups and Lie Algebras. Chapters 1–3*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Chen, Fox & Lyndon 1958](https://doi.org/10.2307/1970044), *Free Differential Calculus, IV. The Quotient Groups of the Lower Central Series*; [Duval 1983](https://doi.org/10.1016/0196-6774(83)90017-2), *Factorizing words over an ordered alphabet*; [Witt 1937](https://doi.org/10.1515/crll.1937.177.152), *Treue Darstellung Liescher Ringe*; [Magnus 1935](https://doi.org/10.1007/bf01472217), *Beziehungen zwischen Gruppen und Idealen in einem speziellen Ring*


### Homogeneous Projections and Minimum Degree in Free Algebras

`PaperLib.Algebra.FreeAlgebra.MinDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/MinDegree.lean) · 16 public theorems · 2 definitions · 277 lines

This module defines the homogeneous degree-`d` projection linear map `PaperLib.FreeAlgebra.homogeneousComponent` and the minimum monomial degree `PaperLib.FreeAlgebra.minDeg` on the free associative algebra `FreeAlgebra R X`, and proves additivity of `minDeg` on products over a ring without zero divisors. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.FreeAlgebra.homogeneousComponent`: the `R`-linear projection onto the homogeneous degree-`d` subspace of `FreeAlgebra R X`.
- `PaperLib.FreeAlgebra.minDeg`: the minimum word length occurring with nonzero coefficient in a noncommutative polynomial (`0` for the zero polynomial).

**Main results**

- `PaperLib.FreeAlgebra.coeff_homogeneousComponent`: coordinates of a homogeneous projection.
- `PaperLib.FreeAlgebra.isHomogeneous_homogeneousComponent`: the image of `homogeneousComponent d` is homogeneous of degree `d`.
- `PaperLib.FreeAlgebra.homogeneousComponent_eq_self_of_isHomogeneous`: `homogeneousComponent d` acts as the identity on homogeneous degree-`d` polynomials.
- `PaperLib.FreeAlgebra.mul_ne_zero_of_ne_zero`: `FreeAlgebra R X` has no zero divisors whenever `R` has no zero divisors.
- `PaperLib.FreeAlgebra.minDeg_mul`: `minDeg (f * g) = minDeg f + minDeg g` for nonzero `f, g` when `R` has no zero divisors.
- `PaperLib.FreeAlgebra.homogeneousComponent_eq_zero_of_lt_minDeg`: `homogeneousComponent d f = 0` whenever `d < minDeg f`.

**Sources**: [Nisan & Widgerson 1991](https://doi.org/10.1145/103418.103463), *Rounds in communication complexity revisited*; [Nisan 1991](https://openalex.org/W1488671644), *Lower Bounds for Non-Commutative Computation (Extended Abstract)*


### Pre-Lie and Lie Universal Enveloping Algebra Bridge

`PaperLib.Algebra.FreeAlgebra.PreLieEnvelopingInterop.PreLieBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/PreLieEnvelopingInterop/PreLieBridge.lean) · 74 public theorems · 17 definitions · 1,130 lines

Interoperability bridge linking the universal multiplicative enveloping algebra `LeftPreLieAlgebra.UniversalEnvelopingAlgebra R A` of a left pre-Lie algebra `A`, the universal enveloping algebra `_root_.UniversalEnvelopingAlgebra R A` of its sub-adjacent commutator Lie algebra, free associative algebras on bases via `rightSubalgebraAlgEquivFreeAlgebra`, and the Lie-module / enveloping-algebra module dictionary of `TauCeti.Algebra.Lie.UniversalEnveloping.Module`.

**Main declarations**

- Section 1 (`preLieToLieEnvelopingAlgHom`, `freeToPreLieEnvelopingAlgHom`, `adDiffLieHom`, `adOfLieEnveloping`): canonical augmentation projection onto `_root_.UniversalEnvelopingAlgebra`, free-algebra embedding into the right subalgebra, and the adjoint-difference Lie algebra homomorphism `x ↦ inl R x - inr R x` lifting to a second algebra section of the augmentation.
- Section 2 (`repPairToLieHom`, `repPairOfLieHom`, `regularEnvelopingRep`, `regularRepPair_universalLift_simp`, `regularEnvelopingRep_comp_adOfLieEnveloping`): lifting representation pairs, compatibility with `TensorAlgebra` quotient relations, the regular representation, and its adjoint pullback matching `TauCeti.UniversalEnvelopingAlgebra.representation`.
- Section 3 (`preLieRepOfLieModule`, `preLieSubmoduleToLieSubmodule`, `preLieSubmoduleOrderIsoLieSubmodule`, `preLieLinearMapEquivLieModuleHom`, `isSimplePreLieModule_iff_isIrreducible_of_inr_zero`): module-theory dictionary pulling back Lie modules and identifying pre-Lie enveloping modules annihilated by `inr` with commutator Lie modules.
- Section 4 (`TwoDimAffinePreLie`, `twoDimAffinePreLieBasis`, `twoDimAffinePreLie_not_associative`, `twoDimAffinePreLie_not_lieAbelian`, `twoDimAffinePreLie_regularEnvelopingRep_witness`, `ofLieEnveloping_ne_adOfLieEnveloping_zeroLeftPreLie`): explicit finite-dimensional non-associative left pre-Lie algebra and zero-multiplication separation witnesses.

**Sources**: Bourbaki 1998, *Lie Groups and Lie Algebras. Chapters 1–3*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Oudom & Guin 2008](https://doi.org/10.1017/is008001011jkt037), *On the Lie enveloping algebra of a pre-Lie algebra*


### Primitivity of Free Associative Algebras

`PaperLib.Algebra.FreeAlgebra.Primitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/Primitive.lean) · 7 public theorems · 11 definitions · 868 lines

This module proves that over any field `K : Type u` and any countable nontrivial alphabet `ι : Type v` (i.e. `2 ≤ #ι ≤ ℵ₀`), the free associative algebra `FreeAlgebra K ι` is both left and right primitive: it admits a simple left `FreeAlgebra K ι`-module `M : Type u` with trivial annihilator (`Module.annihilator (FreeAlgebra K ι) M = ⊥`), so `(⊥ : TwoSidedIdeal (FreeAlgebra K ι)).IsLeftPrimitive`, `(⊥ : TwoSidedIdeal (FreeAlgebra K ι)).IsRightPrimitive`, and `(⊥ : Ideal (FreeAlgebra K ι)).IsPrimitive`.

**Main declarations**

- `FreeAlgebra.exists_isSimpleModule_annihilator_bot`: existence of a simple left `FreeAlgebra K ι`-module in `Type u` with trivial annihilator whenever `Field K`, `Countable ι`, and `Nontrivial ι`.
- `FreeAlgebra.isLeftPrimitive_bot`, `FreeAlgebra.isRightPrimitive_bot`, `FreeAlgebra.isPrimitive_bot`: primitivity of the zero ideal of `FreeAlgebra K ι`.
- `FreeAlgebra.isLeftPrimitive_bot_of_isEmpty`, `FreeAlgebra.not_isLeftPrimitive_bot_of_unique`: empty-alphabet primitivity and singleton-alphabet non-primitivity via `K[X]`.
- `FreeAlgebra.rank_le_aleph0_of_countable`: `Module.rank R (FreeAlgebra R ι) ≤ Cardinal.aleph0` for any `[CommSemiring R]` and `[Countable ι]`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Formanek 1973](https://doi.org/10.1016/0021-8693(73)90011-2), *Group rings of free products are primitive*; [Bell & Colak 2009](https://doi.org/10.1016/j.jpaa.2008.11.039), *Primitivity of finitely presented monomial algebras*


### Special Linear and Borel Coordinate Hopf Algebras and Bicrossed Products

`PaperLib.Algebra.FreeAlgebra.SLHopfBicrossedInterop.BorelBicrossedBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/FreeAlgebra/SLHopfBicrossedInterop/BorelBicrossedBridge.lean) · 96 public theorems · 21 definitions · 1,385 lines

This module develops the coordinate-generator calculus, Hopf-ideal quotient factorization, bicrossed lifting, and finite-type product witnesses bridging `SpecialLinear`, `SpecialLinear.Borel`, and `Bialgebra.BicrossedProduct` over an arbitrary commutative ring `R`:

1. **`SL_n` and `SL_2` Borel coordinate generators and Hopf-ideal factorization**: defines `slCoordinateEntry`, `slGenericMatrix`, and `slBorelCoordinateEntry` with explicit counit, comultiplication, determinant, adjugate antipode, group-like, skew-primitive, and point-evaluation laws, together with the universal factorization `slBorelQuotient_coordinateMap_factor` and the composite `GL_2 -> SL_2 -> B_2` diagram.
2. **Bicrossed universal lifting and `SL_2` Borel factorization**: proves general commutativity and postcomposition naturality criteria for `IsBicrossedPair`, `lift`, and `bialgLift`, establishes `slBorel_bicrossedLift_compat`, constructs the torus bialgebra homomorphism `slBorelTorusBialgHom` and unipotent polynomial lifts (including the weight-`-2` comultiplication of `x_{11} x_{01}`), and identifies `O(B_2)` as an algebra with `R[Z] ⊗_R R[X]` and a trivial bicrossed product via evaluation on `SL2Borel`.
3. **Finite-type `SL_n` coordinate Hopf algebras and separation witnesses**: connects `SpecialLinear.finiteTypeCoordinateHopfAlgebra` with `trivialBialgEquiv` in `finiteTypeSLCoordinate_bicrossedTrivial_witness` and provides concrete separation witnesses over `ℤ` and `ℚ`.

**Public declarations** (extracted from source; the module docstring lists none)

`slCoordinateEntry`, `slCoordinateEntry_def`, `slGenericMatrix`, `slGenericMatrix_def`, `slGenericMatrix_apply`, `slGenericMatrix_det`, `slCoordinateEntry_counit`, `slCoordinateEntry_comul`, `slCoordinateEntry_antipode`, `slGenericMatrix_map_counit`, `slGenericMatrix_map_comul`, `slGenericMatrix_map_antipode`, `slCoordinateEntry_adjoin_eq_top`, `slCoordinateEntry_one_zero_eq_lowerLeftCoordinate`, `slCoordinateEntry_pointsMulEquiv_symm`, `slCoordinateEntry_pointsMulEquiv_eval`, `slGenericMatrix_map_pointsMulEquiv_symm`, `slBorelCoordinateEntry`, `slBorelCoordinateEntry_def`, `slBorelCoordinateEntry_one_zero`, `slBorelCoordinateEntry_zero_zero_mul_one_one`, `slBorelCoordinateEntry_one_one_mul_zero_zero`, `slBorelCoordinateEntry_counit`, `slBorelCoordinateEntry_zero_zero_comul`, `slBorelCoordinateEntry_one_one_comul`, `slBorelCoordinateEntry_zero_one_comul`, `isGroupLikeElem_slBorelCoordinateEntry_zero_zero`, `isGroupLikeElem_slBorelCoordinateEntry_one_one`, `isSkewPrimitiveElem_slBorelCoordinateEntry_zero_one`, `slBorelCoordinateEntry_antipode_zero_zero`, `slBorelCoordinateEntry_antipode_one_one`, `slBorelCoordinateEntry_antipode_zero_one`, `slBorelCoordinateEntry_antipode_one_zero`, `slBorelCoordinateEntry_adjoin_eq_top`, `slBorelCoordinateEntry_pointsMulEquiv_symm`, `slBorelCoordinateEntry_pointsMulEquiv_symm_mk`, `slBorelCoordinateEntry_pointsMulEquiv_eval`, `slBorelQuotient_definingHopfIdeal_le_ker_iff`, `slBorelQuotientLift`, `slBorelQuotient_coordinateMap_comp_lift` …

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups: The Theory of Group Schemes of Finite Type over a Field*; [Majid 1990](https://doi.org/10.1016/0021-8693(90)90099-a), *Physics for algebraists: Non-commutative and non-cocommutative Hopf algebras by a bicrossproduct construction*; [Takeuchi 1981](https://doi.org/10.1080/00927878108822621), *Matched pairs of groups and bismash products of hopf algebras*


