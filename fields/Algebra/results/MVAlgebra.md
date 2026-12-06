# MV Algebra

Area `PaperLib.Algebra.MVAlgebra` of DeepMind's PaperLib: 19 modules, 1,349 public theorems, 292 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChainAmalgamation` | 12 | Levi's Cone Extension Theorem and Pierce's Amalgamation of MV-Chains |
| `Complete` | 55 | Complete MV-Algebras, Infinite Distributivity, Boolean Skeletons, and Chain Classification |
| `Completeness` | 54 | Fourier–Motzkin Elimination and Chang's Equational Standard Completeness Theorem |
| `Defs/Basic` | 109 | Chang MV-Algebra Order Calculus, Distance Metric, and Partial Addition |
| `Defs/Wajsberg` | 22 | Wajsberg Implication Algebras and Term Equivalence with Chang MV-Algebras |
| `DeltaEquivalence` | 111 | Di Nola–Lettieri Equivalence Between Abelian $\ell$-Groups and Perfect MV-Algebras |
| `Filter` | 147 | MV-Filters, Negation Duality, Congruences, Generated Filters, and Filter Quotients |
| `Finite` | 59 | Finite MV-Algebras, Łukasiewicz Chains, and Direct-Product Decomposition |
| `FiniteEmbeddability` | 27 | Finite Embeddability Property of MV-Chains |
| `Free` | 65 | Free MV-Algebras and Standard-Completeness Evaluation Calculus |
| `Hom` | 183 | MV-Algebra Morphisms, Subalgebras, Products, Boolean Skeleton, and Interval Decomposition |
| `Hyperarchimedean` | 78 | Hyperarchimedean MV-Algebras, Strong Semisimplicity, Algebraic Patching, and Chang's Chain |
| `Ideal` | 130 | MV-Ideals, Congruences, Quotient MV-Algebras, Belluce Spectrum, and Semisimplicity |
| `OrderRigidity` | 31 | Bundled Wajsberg Isomorphisms and Order-Isomorphism Rigidity |
| `Perfect` | 47 | Perfect MV-Algebras, Chang's Variety $V(C)$, and Boolean–Radical Gluing |
| `Polyhedra/Duality` | 71 | Onesets, Polyhedral Quotients, MV-Algebra Duality, and Cabrer–Mundici Projectivity |
| `Polyhedra/WeylMinkowski` | 58 | Rational Polytopes, Rational Polyhedra, and Rational Weyl–Minkowski Duality |
| `PolyhedralBound` | 4 | Integer Affine Truncations and Piecewise-Linear Łojasiewicz Zero-Locus Bounds |
| `Representation` | 86 | McNaughton's Representation Theorem, ℤ-Homeomorphisms, and Projective MV-Algebras |

### Levi's Cone Extension Theorem and Pierce's Amalgamation of MV-Chains

`PaperLib.Algebra.MVAlgebra.ChainAmalgamation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/ChainAmalgamation.lean) · 12 public theorems · 5 definitions · 901 lines

Develops under standard Lean axioms:

1. **Levi's strict-cone total-order extension theorem** (`Order.exists_linearOrder_of_strictCone`): every strict positive subsemigroup $P_0$ ($0 \notin P_0$, $P_0 + P_0 \subseteq P_0$) in a torsion-free abelian group $G$ extends to the strict positive cone of a translation-invariant linear order on $G$.
2. **Wide, binary, and finite amalgamation of totally ordered abelian groups** (`Order.exists_wide_amalgamation_of_linearOrderedAddCommGroup`, `Order.exists_amalgamation_of_linearOrderedAddCommGroup`, `Order.exists_fin_amalgamation_of_linearOrderedAddCommGroup`): passing to $\mathbb{Q}$-divisible hulls (`DivisibleHull`), forming the amalgamated pushout quotient, and ordering the torsion-free pushout via `Order.exists_linearOrder_of_strictCone`.
3. **Pierce's wide, binary, and finite amalgamation property for MV-chains** (`MVAlgebra.IsMVChain.exists_wide_amalgamation`, `MVAlgebra.IsMVChain.exists_amalgamation`, `MVAlgebra.IsMVChain.exists_fin_amalgamation`): lifting injective MV-chain embeddings to unital order embeddings of universal totally ordered abelian groups via Mundici's functor and restricting the amalgamated ordered abelian group back to its unit interval.

**Main declarations**

- `Order.exists_linearOrder_of_strictCone`, `Order.exists_linearOrder_int_prod_quadrant`.
- `Order.exists_wide_amalgamation_of_linearOrderedAddCommGroup`, `Order.exists_amalgamation_of_linearOrderedAddCommGroup`, `Order.exists_fin_amalgamation_of_linearOrderedAddCommGroup`.
- `MVAlgebra.isMVChain_icc_of_pos`, `MVAlgebra.IsMVChain.exists_strongOrderUnit_iccMVEquiv`, `MVAlgebra.IsMVChain.exists_wide_amalgamation`, `MVAlgebra.IsMVChain.exists_amalgamation`, `MVAlgebra.IsMVChain.exists_fin_amalgamation`.
- `MVAlgebra.isEmpty_mvHom_icc_two_three_int`, `MVAlgebra.exists_amalgamation_icc_two_three_int`.

**Sources**: [Anderson & Feil 1988](https://doi.org/10.1007/978-94-009-2871-8), *Lattice-Ordered Groups*; [Kopytov & Medvedev 1994](https://doi.org/10.1007/978-94-015-8304-6), *The Theory of Lattice-Ordered Groups*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Chang 1959](https://doi.org/10.1090/s0002-9947-1959-0122718-1), *A new proof of the completeness of the Łukasiewicz axioms*


### Complete MV-Algebras, Infinite Distributivity, Boolean Skeletons, and Chain Classification

`PaperLib.Algebra.MVAlgebra.Complete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Complete.lean) · 55 public theorems · 12 definitions · 1,265 lines

This module develops the complete-lattice theory of Chang MV-algebras (`MVAlgebra`):

1. **Complete MV-algebras (`MVAlgebra.IsMVFrame`) and infinite distributivity**: compatibility between `[MVAlgebra A]` and `[CompleteLattice A]`, De Morgan duality `sSup S = mvNeg (sInf (mvNeg '' S))`, the Chang–D'Ottaviano–Mundici infinite distributivity laws `a ⊓ sSup S = ⨆ s ∈ S, a ⊓ s` and `a ⊔ sInf S = ⨅ s ∈ S, a ⊔ s`, frame and complete distributive lattice realizations (`IsMVFrame.frame`, `IsMVFrame.completeDistribLattice`), Archimedean completeness (`IsMVFrame.isArchimedeanMV`), and canonical instances on products, indexed products, intervals `Set.Icc (0 : G) u`, and complete Boolean algebras.
2. **Complete MV-subalgebras, pseudocomplementation, and the complete Boolean skeleton**: `MVSubalgebra.IsCompleteSubalgebra`, the pseudocomplement `IsMVFrame.pseudocompl`, its Boolean closure and double-pseudocomplement laws, the diamond-free `CompleteBooleanAlgebra (MVAlgebra.booleanSkeletonSubalgebra A)` instance whose joins and meets agree with those of `A`, and `MVAlgebra.BooleanSkeleton.completeBooleanAlgebra` extending `MVAlgebra.BooleanSkeleton.instBooleanAlgebra`.
3. **Principal lower intervals, atomistic product decomposition, and complete MV-chain dichotomy**: `CompleteLattice` and `IsMVFrame` structures on `MVAlgebra.Interval A a`, the isomorphism `MVEquiv.piIntervalOfIsAtomistic` when `booleanSkeletonSubalgebra A` is atomistic, the dichotomy classifying every complete MV-chain up to `MVEquiv` as either a finite Łukasiewicz chain `Set.Icc (0 : ℤ) (N + 1)` or `unitInterval`, and the complete atomistic product theorem.
4. **Concrete completeness and non-completeness witnesses**: positive and negative witnesses on `unitInterval`, `Set.Icc (0 : ℤ) 2`, and `ChangChain`.

**Main declarations**

- `MVAlgebra.IsMVFrame`, `MVAlgebra.isMVFrame_iff`, `MVAlgebra.IsMVFrame.inf_sSup_eq`, `MVAlgebra.IsMVFrame.sup_sInf_eq`, `MVAlgebra.IsMVFrame.mvAdd_sSup_of_nonempty`, `MVAlgebra.IsMVFrame.mvMul_sSup`, `MVAlgebra.IsMVFrame.frame`, `MVAlgebra.IsMVFrame.completeDistribLattice`, `MVAlgebra.IsMVFrame.isArchimedeanMV`.
- `MVSubalgebra.IsCompleteSubalgebra`, `MVSubalgebra.IsCompleteSubalgebra.completeLattice`, `MVSubalgebra.IsCompleteSubalgebra.isMVFrame`.
- `MVAlgebra.IsMVFrame.pseudocompl`, `MVAlgebra.IsMVFrame.isBoolean_pseudocompl`, `MVAlgebra.IsMVFrame.le_pseudocompl_pseudocompl`, `MVAlgebra.IsMVFrame.pseudocompl_pseudocompl_mono`, `MVAlgebra.instCompleteBooleanAlgebraBooleanSkeletonSubalgebra`, `MVAlgebra.BooleanSkeleton.completeBooleanAlgebra`.
- `MVAlgebra.Interval.instCompleteLattice`, `MVAlgebra.Interval.instIsMVFrame`, `MVAlgebra.Interval.isMVChain_of_isAtom_booleanSkeleton`, `MVEquiv.piIntervalOfIsAtomistic`, `MVEquiv.piCongrRight`, `MVEquiv.piCongr`, `MVEquiv.orderIso`, `MVAlgebra.IsMVFrame.exists_mvEquiv_icc_or_unitInterval_of_isMVChain`, `MVAlgebra.IsMVFrame.exists_mvEquiv_pi_icc_or_unitInterval_of_isAtomistic`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Anderson & Feil 1988](https://doi.org/10.1007/978-94-009-2871-8), *Lattice-Ordered Groups*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Mundici 1999](https://doi.org/10.1006/aama.1998.0631), *Tensor Products and the Loomis–Sikorski Theorem for MV-Algebras*; [Belluce 1986](https://doi.org/10.4153/cjm-1986-069-0), *Semisimple Algebras of Infinite Valued Logic and Bold Fuzzy Set Theory*


### Fourier–Motzkin Elimination and Chang's Equational Standard Completeness Theorem

`PaperLib.Algebra.MVAlgebra.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Completeness.lean) · 54 public theorems · 16 definitions · 865 lines

Develops:

1. Elementary Fourier–Motzkin elimination over totally ordered abelian groups (`Order.exists_rat_solution_of_linearOrderedAddCommGroup` and its real, unit-normalized `q 0 = 1`, and non-strict inequality variants).
2. Totally ordered abelian universal-group representation of MV-chains (`MVAlgebra.exists_totalAddCommGroup_unitIntervalEquiv`, `PseudoMVAlgebra.UniversalGroup`).
3. Syntactic MV-terms (`MVTerm`) and Chang's universe-polymorphic equational standard completeness theorem (`MVTerm.eval_eq_tfae`, `MVTerm.forall_eval_eq_iff_realUnitInterval`).

**Main declarations**

- `Order.exists_rat_solution_of_linearOrderedAddCommGroup`, `exists_real_solution_of_linearOrderedAddCommGroup`, `exists_rat_unit_solution_le_of_linearOrderedAddCommGroup`, `exists_rat_unit_solution_of_linearOrderedAddCommGroup`, `exists_real_unit_solution_of_linearOrderedAddCommGroup`, `exists_rat_solution_witness`.
- `MVAlgebra.instFactZeroLeOneReal`, `instFactZeroLeOneRat`, `UnitIntervalPseudoMV.instMVAlgebra`, `iccMVHom`, `ofIccMVHom`, `ULift.instMVAlgebra`, `ULift.mvHomUp`, `ULift.mvHomDown`.
- `PseudoMVAlgebra.UniversalGroup`: `add_comm_of_add_comm`, `nontrivial_and_total_of_isPseudoMVChain`, `toAddCommGroup`, `toLinearOrder`, `toIsOrderedAddMonoid`, `universalUnit_pos_of_isPseudoMVChain`.
- `MVAlgebra.isPseudoMVChain_toPseudoMVAlgebra_iff`, `exists_totalAddCommGroup_unitIntervalEquiv`, `exists_totalAddCommGroup_iccEquiv`.
- `MVTerm`, `one`, `eval`, `map`, `bind`, `MVHom.map_eval`, `eval_eq_tfae`, `forall_eval_eq_iff_chains`, `forall_eval_eq_iff_realUnitInterval`, `forall_eval_eq_iff_realUnitIntervalPseudoMV`, `forall_eval_eq_iff_ratUnitInterval`, `forall_eval_eq_iff_ratUnitIntervalPseudoMV`, `forall_eval_add_neg_eq_one`, `not_forall_eval_add_self_eq_var`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Anderson & Feil 1988](https://doi.org/10.1007/978-94-009-2871-8), *Lattice-Ordered Groups*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Chang 1959](https://doi.org/10.1090/s0002-9947-1959-0122718-1), *A new proof of the completeness of the Łukasiewicz axioms*; [Panti 1995](https://doi.org/10.2307/2275851), *A geometric proof of the completeness of the Łukasiewicz calculus*


### Chang MV-Algebra Order Calculus, Distance Metric, and Partial Addition

`PaperLib.Algebra.MVAlgebra.Defs.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Defs/Basic.lean) · 109 public theorems · 8 definitions · 774 lines

This module develops the equational, order-theoretic, metric, and partial-addition calculus of Chang's MV-algebras (`MVAlgebra`): extensionality of `MVAlgebra` instances (`MVAlgebra.ext_inst`), iterated additive multiples (`MVAlgebra.mvNSMul`), multiplicative powers (`MVAlgebra.mvPow`), Chang's symmetric distance metric (`MVAlgebra.mvDist`), partial addition and partial natural multiples (`MVAlgebra.IsPartialAddDefined`, `MVAlgebra.IsPartialNSMulDefined`), infinitesimals, Archimedean MV-algebras, and MV-chains (`MVAlgebra.IsInfinitesimal`, `MVAlgebra.IsArchimedeanMV`, `MVAlgebra.IsMVChain`), four-way `List.TFAE` order characterization (`MVAlgebra.mvLe_tfae`), distance metric and operation subadditivity laws, partial cancellation, Riesz decomposition, and nontrivial witnesses on `Set.Icc (0 : ℤ) 2`.

**Main declarations**

- `MVAlgebra.ext_inst`, `MVAlgebra.mvNSMul`, `MVAlgebra.mvPow`, `MVAlgebra.mvDist`: instance extensionality, iterated `⊕`-multiples, iterated `⊙`-powers, and Chang's symmetric distance `d(x, y) = (x ⊖ y) ⊕ (y ⊖ x)`.
- `MVAlgebra.IsPartialAddDefined`, `MVAlgebra.IsPartialNSMulDefined`, `MVAlgebra.IsInfinitesimal`, `MVAlgebra.IsArchimedeanMV`, `MVAlgebra.IsMVChain`: partial addition, partial natural multiples, infinitesimals, Archimedean MV-algebras, and linearly ordered MV-chains.
- `MVAlgebra.mvLe_tfae`, `MVAlgebra.mvDist_eq_zero_iff`, `MVAlgebra.mvDist_triangle`, `MVAlgebra.exists_mvAdd_of_mvLe_mvAdd`: 4-way `List.TFAE` order characterization, distance metric laws and operation subadditivity, partial cancellation, and Riesz decomposition.
- `MVAlgebra.isMVChain_icc_two_int`, `MVAlgebra.isArchimedeanMV_icc_two_int`: positive witnesses on `Set.Icc (0 : ℤ) 2`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Chang 1959](https://doi.org/10.1090/s0002-9947-1959-0122718-1), *A new proof of the completeness of the Łukasiewicz axioms*


### Wajsberg Implication Algebras and Term Equivalence with Chang MV-Algebras

`PaperLib.Algebra.MVAlgebra.Defs.Wajsberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Defs/Wajsberg.lean) · 22 public theorems · 6 definitions · 338 lines

This module defines Mordchaj Wajsberg's implication-negation algebras (`WajsbergAlgebra`), proves their core equational and order-theoretic calculus, establishes the exact bidirectional term equivalence between `WajsbergAlgebra` and Chang's `MVAlgebra` (`WajsbergAlgebra.toMVAlgebra`, `MVAlgebra.toWajsbergAlgebra`), bundles Wajsberg homomorphisms (`WajsbergHom`) with the canonical bijection `MVHom.equivWajsbergHom`, and exhibits a nontrivial witness on `Bool`.

**Main declarations**

- `WajsbergAlgebra`, `WajsbergAlgebra.ext_inst`, `WajsbergAlgebra.wLe`: Wajsberg algebras `(W, →, ¬, 1)`, instance extensionality, and induced order.
- `WajsbergAlgebra.toMVAlgebra`, `MVAlgebra.toWajsbergAlgebra`, `MVAlgebra.toMVAlgebra_toWajsbergAlgebra`, `WajsbergAlgebra.toWajsbergAlgebra_toMVAlgebra`: mutually inverse term passages between `WajsbergAlgebra` and `MVAlgebra`.
- `WajsbergHom`, `MVHom.equivWajsbergHom`: bundled Wajsberg homomorphisms and canonical bijection with `MVHom`.
- `WajsbergAlgebra.exists_nontrivial`: nontrivial non-vacuity witness on `Bool`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Martínez 1990](https://doi.org/10.1007/bf00401552), *The Priestley duality for Wajsberg algebras*


### Di Nola–Lettieri Equivalence Between Abelian $\ell$-Groups and Perfect MV-Algebras

`PaperLib.Algebra.MVAlgebra.DeltaEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/DeltaEquivalence.lean) · 111 public theorems · 36 definitions · 1,475 lines

This module develops Di Nola and Lettieri's categorical equivalence between abelian lattice-ordered groups and perfect MV-algebras (`MVAlgebra.abelianLGroupEquivPerfectCat`), together with the Di Nola–Lettieri lexicographic construction `MVAlgebra.Delta`, the bundled concrete categories `MVAlgebra.VCCat` (Chang's variety $V(C)$) and `MVAlgebra.PerfectCat` (perfect MV-algebras), a canonical `Classical.choose`-free inverse functor `MVAlgebra.deltaInvFunctor`, and concrete witnesses on `ℤ`, `ℚ`, `PUnit`, and `MVAlgebra.ChangChain`. All results are proved under standard Lean axioms.

**Main declarations**

- `MVAlgebra.Delta`, `MVAlgebra.Delta.instMVAlgebraDelta`, `MVAlgebra.Delta.instDistribLattice`, `MVAlgebra.Delta.ofZero`, `MVAlgebra.Delta.ofOne`, `MVAlgebra.Delta.dichotomy`, `MVAlgebra.Delta.cases`, `MVAlgebra.Delta.isPerfect`, `MVAlgebra.Delta.mem_radical_iff`, `MVAlgebra.Delta.mem_coradical_iff`, `MVAlgebra.Delta.radicalOrderIso`, `MVAlgebra.Delta.map`, `MVAlgebra.Delta.equivUnitInterval`: the Di Nola–Lettieri MV-algebra $\Delta(G) = \Gamma(\mathbb{Z} \times_{\mathrm{lex}} G, (1, 0))$, radical–coradical classification, order-additive isomorphism on the radical, functoriality, and unit-interval identification.
- `MVAlgebra.VCCat`, `MVAlgebra.PerfectCat`, `MVAlgebra.VCCat.forgetToCat`, `MVAlgebra.PerfectCat.forgetToVCCat`, `MVAlgebra.PerfectCat.forgetToCat`: bundled concrete categories of MV-algebras in $V(C)$ and perfect MV-algebras with full and faithful forgetful functors.
- `MVAlgebra.boolEquivUnitIntervalInt`, `MVAlgebra.IsPerfect.universalGroupProj`, `MVAlgebra.IsPerfect.toBoolHom_comp`, `MVAlgebra.IsPerfect.universalGroupProj_comp`, `MVAlgebra.deltaInvCarrier`, `MVAlgebra.IsPerfect.ker_nonneg_le_universalUnit`, `MVAlgebra.IsPerfect.deltaEquiv`, `MVAlgebra.deltaFunctor`, `MVAlgebra.deltaInvFunctor`, `MVAlgebra.abelianLGroupEquivPerfectCat`: canonical inverse construction via the universal unital $\ell$-group projection to $\mathbb{Z}$ and the Di Nola–Lettieri equivalence `Order.AbelianLGroupCat ≌ MVAlgebra.PerfectCat`.
- `MVAlgebra.Delta.changChainEquiv`, `MVAlgebra.Delta.isPerfect_int`, `MVAlgebra.Delta.isPerfect_rat`, `MVAlgebra.Delta.punitEquivBool`: explicit witnesses on `ChangChain`, `ℤ`, `ℚ`, and `PUnit`.

**Sources**: [Anderson & Feil 1988](https://doi.org/10.1007/978-94-009-2871-8), *Lattice-Ordered Groups*; [Darnel 2021](https://doi.org/10.1201/9781003067337), *Theory of Lattice-Ordered Groups*; [Di Nola & Lettieri 1994](https://doi.org/10.1007/bf01057937), *Perfect MV-algebras are categorically equivalent to abelian l-groups*; [Belluce, Di Nola & Gerla 2007](https://doi.org/10.1007/s10485-007-9069-4), *Perfect MV-algebras and their Logic*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*


### MV-Filters, Negation Duality, Congruences, Generated Filters, and Filter Quotients

`PaperLib.Algebra.MVAlgebra.Filter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Filter.lean) · 147 public theorems · 21 definitions · 1,080 lines

Develops implicative filters (`MVAlgebra.Filter`) on Chang's MV-algebras (`MVAlgebra`), dual to `MVAlgebra.Ideal`: complete lattice (`⊤ = Set.univ`, `⊥ = {mvOne}`), `Order.Frame`, closure laws, negation isomorphism `Filter.negEquivIdeal`, congruence correspondence (`MVCongruence.orderIsoFilter`), generated/principal filters (`Filter.span`, `Filter.principal`, `Filter.principal_sup`, `Filter.span_finset_eq_principal_foldr_mvInf`), functorial/proper/prime/ maximal filters and prime separation, filter quotients (`Filter.Quotient`, `Filter.quotientLiftEquiv`, `Filter.quotientEquivIdealQuotient`), and witnesses on `Set.Icc (0 : ℤ) 2`, `Bool`, and `Bool × Bool`.

**Main declarations**

- `MVAlgebra.Filter`, `MVAlgebra.Filter.instCompleteLattice`, `MVAlgebra.Filter.instFrame`.
- `MVAlgebra.Filter.negEquivIdeal`, `MVCongruence.toFilter`, `MVAlgebra.Filter.toCongruence`, `MVCongruence.orderIsoFilter`.
- `MVAlgebra.Filter.span`, `MVAlgebra.Filter.principal`, `MVAlgebra.Filter.mem_principal_iff`, `MVAlgebra.Filter.principal_sup`, `MVAlgebra.Filter.mem_span_iff`, `MVAlgebra.Filter.span_finset_eq_principal_foldr_mvInf`.
- `MVAlgebra.Filter.comap`, `MVAlgebra.Filter.map`, `MVAlgebra.Filter.coker`, `MVAlgebra.Filter.IsProper`, `MVAlgebra.Filter.IsPrime`, `MVAlgebra.Filter.IsMaximal`, `MVAlgebra.Filter.isPrime_tfae`, `MVAlgebra.Filter.exists_isPrime_le_and_notMem`.
- `MVAlgebra.Filter.setoid`, `MVAlgebra.Filter.Quotient`, `MVAlgebra.Filter.quotientMk`, `MVAlgebra.Filter.quotientMkHom`, `MVAlgebra.Filter.quotientLift`, `MVAlgebra.Filter.quotientLiftEquiv`, `MVAlgebra.Filter.quotientEquivIdealQuotient`.
- `MVAlgebra.Filter.isMaximal_bot_icc_two_int`, `MVAlgebra.Filter.principal_mid_eq_top_icc_two_int`, `MVAlgebra.Filter.isMaximal_bot_bool`, `MVAlgebra.Filter.not_isProper_principal_false_bool`, `MVAlgebra.Filter.isProper_bot_prod_bool`, `MVAlgebra.Filter.not_isPrime_bot_prod_bool`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Belluce 1986](https://doi.org/10.4153/cjm-1986-069-0), *Semisimple Algebras of Infinite Valued Logic and Bold Fuzzy Set Theory*


### Finite MV-Algebras, Łukasiewicz Chains, and Direct-Product Decomposition

`PaperLib.Algebra.MVAlgebra.Finite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Finite.lean) · 59 public theorems · 11 definitions · 991 lines

This module develops the finite structure theory of Chang MV-algebras (`MVAlgebra`):

1. Finite Łukasiewicz chains `MVAlgebra.LukasiewiczChain n = Set.Icc (0 : ℤ) (n : ℤ)` (`Ł_{n+1}`), including their canonical `MVAlgebra` and `Fintype` structures, equivalences with `Fin (n + 1)`, linearity, Archimedeanity, simplicity, Hölder unit-interval embeddings, and divisibility classification of homomorphisms `Ł_{m+1} → Ł_{n+1}`.
2. Invariance of chainhood, Archimedeanity, simplicity, and semisimplicity under `MVEquiv`, automatic Archimedeanity and semisimplicity of every finite MV-algebra (`MVAlgebra.isArchimedeanMV_of_finite`, `MVAlgebra.isSemisimple_of_finite`), simplicity of finite MV-chains (`MVAlgebra.IsMVChain.isSimple_of_finite`), and classification of finite MV-chains as finite Łukasiewicz chains (`MVAlgebra.IsMVChain.exists_mvEquiv_lukasiewiczChain_of_finite`).
3. Bundled Chinese Remainder isomorphism (`MVAlgebra.Ideal.chineseRemainderMVEquiv`), ideal-lattice primality (`MVAlgebra.Ideal.IsPrime.inf_le_iff`), finite direct-product decomposition over maximal ideals (`MVAlgebra.maximalQuotientMVEquiv`, `MVAlgebra.exists_finite_prod_lukasiewiczChain`), and chainhood of prime-cardinality finite MV-algebras (`MVAlgebra.isMVChain_of_prime_card`).

**Main declarations**

- `MVAlgebra.LukasiewiczChain`, `MVAlgebra.instMVAlgebraLukasiewiczChain`, `MVAlgebra.lukasiewiczChainEquivFin`, `Fintype.card_lukasiewiczChain`, `MVAlgebra.isMVChain_lukasiewiczChain`, `MVAlgebra.isArchimedeanMV_lukasiewiczChain`, `MVAlgebra.isSimple_lukasiewiczChain`, `MVAlgebra.LukasiewiczChain.nonempty_mvHom_iff_dvd`.
- `MVAlgebra.isMVChain_of_mvEquiv`, `MVAlgebra.isArchimedeanMV_of_finite`, `MVAlgebra.isSemisimple_of_finite`, `MVAlgebra.IsMVChain.isSimple_of_finite`, `MVAlgebra.IsMVChain.exists_mvEquiv_lukasiewiczChain_of_finite`.
- `MVAlgebra.Ideal.chineseRemainderMVEquiv`, `MVAlgebra.Ideal.IsPrime.inf_le_iff`, `MVAlgebra.maximalQuotientMVEquiv`, `MVAlgebra.exists_finite_prod_lukasiewiczChain`, `MVAlgebra.isMVChain_of_prime_card`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Di Nola & Lettieri 1999](https://doi.org/10.1006/jabr.1999.7900), *Equational Characterization of All Varieties of MV-Algebras*; [Belluce 1986](https://doi.org/10.4153/cjm-1986-069-0), *Semisimple Algebras of Infinite Valued Logic and Bold Fuzzy Set Theory*


### Finite Embeddability Property of MV-Chains

`PaperLib.Algebra.MVAlgebra.FiniteEmbeddability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/FiniteEmbeddability.lean) · 27 public theorems · 4 definitions · 803 lines

This module proves strong partial MV-embeddability and the Finite Embeddability Property (FEP) for arbitrary MV-chains into finite Łukasiewicz chains (`MVAlgebra.LukasiewiczChain m`), together with finite quasi-equational completeness of MV-chains under standard Lean axioms.

**Main declarations**

- `MVAlgebra.mvNSMul_succ_self_lukasiewiczChain`, `MVAlgebra.isHyperarchimedean_lukasiewiczChain`, `MVAlgebra.LukasiewiczChain.toUnitIntervalHom_def`, `MVAlgebra.LukasiewiczChain.toUnitIntervalHom_eq_unitIntervalHom`: `(m + 1) · x = m · x` stabilization, hyperarchimedeanity of `LukasiewiczChain m`, and Hölder uniqueness of `LukasiewiczChain.toUnitIntervalHom`.
- `MVAlgebra.IsPartialMVEmbedding`: strong partial MV-embeddings on subsets `S : Set A` preserving order and all MV-operations whose inputs and output belong to `S`.
- `MVAlgebra.IsMVChain.exists_isPartialMVEmbedding_lukasiewiczChain`, `MVAlgebra.IsMVChain.exists_lukasiewiczChain_partial_embedding`, `MVAlgebra.IsMVChain.exists_lukasiewiczChain_partial_embedding_fun`, `MVAlgebra.IsMVChain.exists_lukasiewiczChain_partial_embedding_finset`: the Finite Embeddability Property of arbitrary MV-chains into finite Łukasiewicz chains.
- `MVTerm.eval_eq_of_lukasiewiczChain_quasiIdentity`, `MVTerm.forall_eval_eq_iff_lukasiewiczChain`, `MVAlgebra.ChangChain.exists_lukasiewiczChain_partial_embedding_eps`: finite quasi-equational and equational completeness of `LukasiewiczChain m` (`1 ≤ m`) and non-vacuity on Chang's non-Archimedean MV-chain.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Anderson & Feil 1988](https://doi.org/10.1007/978-94-009-2871-8), *Lattice-Ordered Groups*; [Blok & Ferreirim 2000](https://doi.org/10.1007/s000120050156), *On the structure of hoops*; [Chang 1959](https://doi.org/10.1090/s0002-9947-1959-0122718-1), *A new proof of the completeness of the Łukasiewicz axioms*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*


### Free MV-Algebras and Standard-Completeness Evaluation Calculus

`PaperLib.Algebra.MVAlgebra.Free` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Free.lean) · 65 public theorems · 17 definitions · 566 lines

This module constructs the free Chang MV-algebra `MVAlgebra.FreeMVAlgebra α` on an arbitrary generating type `α : Type u` as the equational quotient of syntactic terms `MVTerm α` (from `PaperLib.Algebra.MVAlgebra.Completeness`), equips it with its canonical `MVAlgebra` structure, universal lifting property (`FreeMVAlgebra.lift`, `FreeMVAlgebra.homEquiv`), pointwise evaluation (`FreeMVAlgebra.eval`), and for finitely many generators `Fin n`, establishes the canonical evaluation homomorphism `FreeMVAlgebra.toMcNaughtonFun`, unit-cube evaluation `FreeMVAlgebra.evalCube`, and the Chang-completeness consequences `FreeMVAlgebra.eq_iff_evalCube_eq`, `FreeMVAlgebra.toMcNaughtonFun_injective`, and `FreeMVAlgebra.mvLe_iff_evalCube_le`.

**Main declarations**

- `MVTerm.mul`, `MVTerm.sub`, `MVTerm.sup`, `MVTerm.inf`, `MVTerm.nsmul`, `MVTerm.eval_eq_of_forall_small`: derived syntactic MV-term combinators and small-to-arbitrary universe equational transfer.
- `MVAlgebra.FreeMVAlgebra`, `MVAlgebra.FreeMVAlgebra.instMVAlgebra`, `MVAlgebra.FreeMVAlgebra.var`, `MVAlgebra.FreeMVAlgebra.mk`, `MVAlgebra.FreeMVAlgebra.mk_surjective`, `MVAlgebra.FreeMVAlgebra.lift`, `MVAlgebra.FreeMVAlgebra.homEquiv`, `MVAlgebra.FreeMVAlgebra.eval`, `MVAlgebra.FreeMVAlgebra.ext_hom`, `MVAlgebra.FreeMVAlgebra.instNontrivial`, `MVAlgebra.FreeMVAlgebra.var_zero_ne_mvZero`: the free MV-algebra on `α`, its universal property, evaluation calculus, and nontriviality.
- `MVAlgebra.FreeMVAlgebra.toMcNaughtonFun`, `MVAlgebra.FreeMVAlgebra.evalCube`, `MVAlgebra.FreeMVAlgebra.eq_iff_evalCube_eq`, `MVAlgebra.FreeMVAlgebra.toMcNaughtonFun_injective`, `MVAlgebra.FreeMVAlgebra.mvLe_iff_evalCube_le`: canonical evaluation homomorphism into `McNaughton.McNaughtonFun n`, unit-cube evaluation into `unitInterval`, and Chang's standard-completeness injectivity and order-reflection theorems on `FreeMVAlgebra (Fin n)`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [McNaughton 1951](https://doi.org/10.2307/2268660), *A theorem about infinite-valued sentential logic*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Panti 2008](https://doi.org/10.1080/00927870802104394), *Invariant Measures in Free MV-Algebras*


### MV-Algebra Morphisms, Subalgebras, Products, Boolean Skeleton, and Interval Decomposition

`PaperLib.Algebra.MVAlgebra.Hom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Hom.lean) · 183 public theorems · 38 definitions · 1,249 lines

This module develops morphisms (`MVHom`, `MVEquiv`), subalgebras (`MVSubalgebra`), products, continuous unit-interval function algebras `C(X, unitInterval)`, the Boolean skeleton, and principal lower interval decomposition for Chang's MV-algebras (`MVAlgebra`).

**Main declarations**

- `MVHom.map_mvNSMul`, `MVHom.map_mvPow`, `MVHom.map_mvDist`, `MVHom.injective_iff_eq_zero`, `MVHom.toPseudoMVHom`, `PseudoMVHom.toMVHom`, `MVHom.equivPseudoMVHom`.
- `MVEquiv`, `MVEquiv.refl`, `MVEquiv.symm`, `MVEquiv.trans`, `MVEquiv.toMVHom`, `MVEquiv.ofBijective`, `MVEquiv.toOrderIso`, `MVEquiv.equivPseudoMVEquiv`.
- `MVSubalgebra`, `MVSubalgebra.instCompleteLattice`, `MVSubalgebra.span`, `MVSubalgebra.gi`, `MVSubalgebra.instMVAlgebra`, `MVSubalgebra.subtype`, `MVSubalgebra.map`, `MVSubalgebra.comap`, `MVSubalgebra.gc_map_comap`, `MVHom.range`, `MVHom.rangeRestrict`, `MVEquiv.ofInjective`, `MVSubalgebra.orderIsoPseudoMVSubalgebra`.
- `MVAlgebra.instMVAlgebraProd`, `MVHom.fst`, `MVHom.snd`, `MVHom.prod`, `MVHom.prodEquiv`, `MVAlgebra.instMVAlgebraPi`, `MVHom.eval`, `MVHom.pi`, `MVHom.piEquiv`, `MVAlgebra.instMVAlgebraContinuousMap`, `ContinuousMap.mvEvalHom`, `ContinuousMap.compMVHom`.
- `MVAlgebra.IsBoolean`, `MVAlgebra.isBoolean_tfae`, `MVAlgebra.BooleanSkeleton`, `MVAlgebra.booleanSkeletonSubalgebra`, `MVAlgebra.BooleanSkeleton.instBooleanAlgebra`, `MVAlgebra.isBoolean_eq_zero_or_one_of_isMVChain`, `MVHom.mapBooleanSkeleton`, `MVAlgebra.ofBooleanAlgebra`.
- `MVAlgebra.Interval`, `MVAlgebra.Interval.instMVAlgebra`, `MVHom.intervalProj`, `MVEquiv.booleanDecomp`.
- `MVAlgebra.isBoolean_one_icc_two_int`, `MVAlgebra.not_isBoolean_mid_icc_two_int`, `MVAlgebra.isBoolean_bool`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Belluce 1986](https://doi.org/10.4153/cjm-1986-069-0), *Semisimple Algebras of Infinite Valued Logic and Bold Fuzzy Set Theory*


### Hyperarchimedean MV-Algebras, Strong Semisimplicity, Algebraic Patching, and Chang's Chain

`PaperLib.Algebra.MVAlgebra.Hyperarchimedean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Hyperarchimedean.lean) · 78 public theorems · 10 definitions · 857 lines

This module develops the theory of Archimedean elements (`MVAlgebra.IsArchimedeanElem`), strongly semisimple MV-algebras (`MVAlgebra.IsStronglySemisimple`), and hyperarchimedean MV-algebras (`MVAlgebra.IsHyperarchimedean`), together with an explicit unconditional algebraic patching formula for principal MV-ideals (`MVAlgebra.principalPatch`) and Chang's non-Archimedean MV-chain witness (`MVAlgebra.ChangChain`).

**Main declarations**

- `MVAlgebra.IsArchimedeanElem`, `MVAlgebra.isArchimedeanElem_tfae`: six-way equivalence for Archimedean elements (`(n + 1) · a = n · a`, positive Boolean multiple, successor Boolean multiple, principal ideal generated by a Boolean element, `a ∧ ¬(n · a) = 0`, and complemented principal ideal).
- `MVAlgebra.IsStronglySemisimple`, `MVAlgebra.Ideal.isSemisimple_quotient_iff_eq_sInf_isMaximal`, `MVAlgebra.isStronglySemisimple_iff_forall_eq_sInf_isMaximal`: strong semisimplicity and its characterization via intersections of maximal ideals.
- `MVAlgebra.IsHyperarchimedean`, `MVAlgebra.isHyperarchimedean_tfae`, `MVAlgebra.isHyperarchimedean_iff_forall_isPrime_isMaximal`, `MVAlgebra.isHyperarchimedean_iff_forall_isPrime_isSimple_quotient`, `MVAlgebra.isHyperarchimedean_iff_forall_principal_eq_boolean`, `MVAlgebra.isHyperarchimedean_iff_forall_principal_complemented`: algebraic characterizations of hyperarchimedean MV-algebras, implications to strong semisimplicity, semisimplicity, and Archimedeanity, and closure under quotients, subalgebras, finite products, equivalences, Boolean MV-algebras, and simple MV-algebras.
- `MVAlgebra.principalPatch`, `MVAlgebra.quotientMk_principalPatch_left_of_mvSub_le`, `MVAlgebra.quotientMk_principalPatch_right_of_mvSub_le`, `MVAlgebra.exists_principalPatch_quotientMk_eq`, `MVAlgebra.existsUnique_quotientMk_principal_eq_of_mvInf_eq_zero`: algebraic patching for principal MV-ideals.
- `MVAlgebra.ChangChain`, `MVAlgebra.ChangChain.eps`, `MVAlgebra.ChangChain.infinitesimalIdeal`, `MVAlgebra.ChangChain.quotientInfinitesimalIdealEquivBool`, `MVAlgebra.isHyperarchimedean_icc_two_int`, `MVAlgebra.isHyperarchimedean_bool`: negative and positive nontrivial witnesses.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Anderson & Feil 1988](https://doi.org/10.1007/978-94-009-2871-8), *Lattice-Ordered Groups*; [Belluce 1986](https://doi.org/10.4153/cjm-1986-069-0), *Semisimple Algebras of Infinite Valued Logic and Bold Fuzzy Set Theory*; [Di Nola & Lettieri 1999](https://doi.org/10.1006/jabr.1999.7900), *Equational Characterization of All Varieties of MV-Algebras*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*


### MV-Ideals, Congruences, Quotient MV-Algebras, Belluce Spectrum, and Semisimplicity

`PaperLib.Algebra.MVAlgebra.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Ideal.lean) · 130 public theorems · 26 definitions · 1,044 lines

Extends `MVAlgebra.Ideal` (from `PaperLib.Algebra.PseudoMVAlgebra.Ideal.Prime`) with the complete ideal frame, generated/principal ideals, `comap`/`map`/`ker`, congruences (`MVCongruence`), quotients (`Ideal.Quotient`), First/Fourth/Chinese Remainder Isomorphism Theorems, prime/maximal ideals (`Ideal.isPrime_tfae`), the Belluce spectral map (`MVAlgebra.belluceOpen`), simple MV-algebras (`MVAlgebra.IsSimple`), Hölder's unique `unitInterval` embedding, the radical–infinitesimal identity, and Chang–Belluce semisimplicity.

**Public declarations** (extracted from source; the module docstring lists none)

`map_mvNSMul`, `mvNSMul_mem`, `mvInf_mem_left`, `mvInf_mem_right`, `mvSup_mem_iff`, `mvAdd_mem_iff`, `mvDist_mem_iff`, `eq_top_iff_mvOne_mem`, `isProper_iff_ne_top`, `isProper_bot_iff_nontrivial`, `IsPrime.ne_top`, `IsPrime.isProper`, `IsPrime.mem_or_mem`, `IsMaximal.ne_top`, `IsMaximal.isProper`, `IsMaximal.eq_or_eq_top`, `span`, `gi`, `mem_span_iff`, `mem_sSup_of_directedOn`, `principal`, `mem_principal_iff`, `mem_principal_self`, `principal_le_iff`, `span_singleton`, `principal_mvZero`, `principal_mvOne`, `principal_inf`, `principal_sup_eq_mvSup`, `principal_sup_eq_mvAdd`, `mem_sup_iff`, `comap`, `comap_isPrime`, `map`, `gc_map_comap`, `mem_map_iff`, `mem_map_iff_of_surjective`, `ker`, `mem_ker`, `ker_eq_bot_iff_injective` …

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Belluce 1986](https://doi.org/10.4153/cjm-1986-069-0), *Semisimple Algebras of Infinite Valued Logic and Bold Fuzzy Set Theory*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*


### Bundled Wajsberg Isomorphisms and Order-Isomorphism Rigidity

`PaperLib.Algebra.MVAlgebra.OrderRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/OrderRigidity.lean) · 31 public theorems · 15 definitions · 680 lines

This module develops bundled Wajsberg algebra isomorphisms (`WajsbergAlgebra.Equiv`, together with their canonical equivalences with `MVEquiv`) and establishes constructive order-isomorphism rigidity for finite MV-algebras and finite Wajsberg algebras:

1. Bundled Wajsberg isomorphisms (`WajsbergAlgebra.Equiv`) with `EquivLike`, `refl`, `symm`, `trans`, `ofBijective`, order preservation/reflection (`WajsbergAlgebra.Equiv.map_wLe_iff`), and canonical bijections `MVEquiv.equivWajsbergEquiv` and `WajsbergAlgebra.Equiv.equivMVEquiv`.
2. Atom-and-axis rigidity for order isomorphisms between products of nontrivial Łukasiewicz chains (`MVAlgebra.exists_perm_and_eq_of_orderIso_pi_lukasiewiczChain`, `MVAlgebra.exists_perm_of_orderIso_pi_lukasiewiczChain`), proving that every such order isomorphism agrees element-by-element with a coordinate-permuted `MVEquiv`.
3. Constructive order-isomorphism rigidity (`MVAlgebra.mvEquivOfOrderIso`, `WajsbergAlgebra.equivOfOrderIso`): every order isomorphism between finite MV-algebras or finite Wajsberg algebras is itself an algebra isomorphism, yielding `MVAlgebra.nonempty_mvEquiv_iff_nonempty_orderIso_of_finite` and `WajsbergAlgebra.nonempty_equiv_iff_nonempty_orderIso_of_finite`.

**Main declarations**

- `WajsbergAlgebra.Equiv`, `MVEquiv.equivWajsbergEquiv`, `WajsbergAlgebra.Equiv.equivMVEquiv`.
- `MVAlgebra.exists_perm_and_eq_of_orderIso_pi_lukasiewiczChain`, `MVAlgebra.exists_perm_of_orderIso_pi_lukasiewiczChain`, `MVAlgebra.nonempty_mvEquiv_of_orderIso_pi_lukasiewiczChain`.
- `MVAlgebra.mvEquivOfOrderIso`, `MVAlgebra.nonempty_mvEquiv_iff_nonempty_orderIso_of_finite`.
- `WajsbergAlgebra.mvLe_toMVAlgebra_iff`, `WajsbergAlgebra.equivOfOrderIso`, `WajsbergAlgebra.nonempty_equiv_iff_nonempty_orderIso_of_finite`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Martínez 1990](https://doi.org/10.1007/bf00401552), *The Priestley duality for Wajsberg algebras*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Di Nola & Lettieri 1999](https://doi.org/10.1006/jabr.1999.7900), *Equational Characterization of All Varieties of MV-Algebras*


### Perfect MV-Algebras, Chang's Variety $V(C)$, and Boolean–Radical Gluing

`PaperLib.Algebra.MVAlgebra.Perfect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Perfect.lean) · 47 public theorems · 12 definitions · 723 lines

Develops the coradical and perfect part of an MV-algebra (`MVAlgebra.coradical`, `MVAlgebra.perfectPart`), perfect MV-algebras (`MVAlgebra.IsPerfect`), Chang's variety $V(C)$ (`MVAlgebra.IsInVC`) defined by `(x ⊕ x) ⊙ (x ⊕ x) = (x ⊙ x) ⊕ (x ⊙ x)`, Boolean square-doubling `MVAlgebra.IsInVC.isBoolean_two_mvMul_self`, and Stone-split Boolean–radical gluing inside $V(C)$ (`MVAlgebra.booleanRadicalGlue`, `MVAlgebra.boolean_radical_gluing`).

**Main declarations**

- `MVAlgebra.coradical`, `MVAlgebra.perfectPart`, `MVAlgebra.perfectPart_eq_span_radical`: coradical `{x | ¬x ∈ radical A}` and the perfect subalgebra `radical A ∪ coradical A`.
- `MVAlgebra.IsPerfect`, `MVAlgebra.isPerfect_perfectPart`, `MVAlgebra.IsPerfect.toBoolHom`, `MVAlgebra.IsPerfect.isMaximal_radical`, `MVAlgebra.IsPerfect.isBoolean_iff`: perfect MV-algebras, their canonical two-valued quotient homomorphism, maximal radical, and trivial Boolean skeleton.
- `MVAlgebra.IsInVC`, `MVAlgebra.IsPerfect.isInVC`, `MVAlgebra.IsInVC.mem_radical_iff_mvMul_self_eq_zero`, `MVAlgebra.IsPerfect.of_isInVC_of_isMVChain`, `MVAlgebra.IsInVC.isBoolean_two_mvMul_self`: Chang's variety $V(C)$, chain perfection, and Boolean idempotence of `2(x ⊙ x)`.
- `MVAlgebra.stoneSplitEmbedding`, `MVAlgebra.booleanRadicalGlue`, `MVAlgebra.booleanRadicalGlueSkeletonEquiv`, `MVAlgebra.booleanRadicalGluePerfectPartEquiv`, `MVAlgebra.booleanRadicalGlueRadicalEquiv`, `MVAlgebra.boolean_radical_gluing`: explicit realization of any nontrivial Boolean algebra and perfect MV-algebra inside $V(C)$.

**Sources**: [Anderson & Feil 1988](https://doi.org/10.1007/978-94-009-2871-8), *Lattice-Ordered Groups*; [Kopytov & Medvedev 1994](https://doi.org/10.1007/978-94-015-8304-6), *The Theory of Lattice-Ordered Groups*; [Di Nola & Lettieri 1994](https://doi.org/10.1007/bf01057937), *Perfect MV-algebras are categorically equivalent to abelian l-groups*; [Belluce, Di Nola & Gerla 2007](https://doi.org/10.1007/s10485-007-9069-4), *Perfect MV-algebras and their Logic*; [Di Nola & Lettieri 1999](https://doi.org/10.1006/jabr.1999.7900), *Equational Characterization of All Varieties of MV-Algebras*


### Onesets, Polyhedral Quotients, MV-Algebra Duality, and Cabrer–Mundici Projectivity

`PaperLib.Algebra.MVAlgebra.Polyhedra.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Polyhedra/Duality.lean) · 71 public theorems · 19 definitions · 1,045 lines

Develops onesets (`oneset`), the formula–polyhedron correspondence, polyhedral filters and ideals (`polyFilter`, `polyIdeal`), restricted McNaughton algebras (`McNaughtonOn`), the duality between rational polyhedra `P ⊆ [0, 1]^n` and finitely presented quotients `FreeMVAlgebra (Fin n) / polyFilter P`, and **Cabrer–Mundici Theorem 1.2** characterizing finitely generated projective MV-algebras via `ℤ`-retracts.

**Main declarations**

- `MVAlgebra.FreeMVAlgebra.oneset`, `McNaughton.McNaughtonFun.oneset`, `MVTerm.oneset`, `McNaughton.exists_freeMV_oneset_eq_of_isRationalPolyhedronCube`, `McNaughton.exists_term_oneset_eq_of_isRationalPolyhedronCube`, `MVAlgebra.FreeMVAlgebra.isRationalPolyhedronCube_oneset`, `LukasiewiczLogic.derivable_singleton_iff_oneset_subset`, `MVAlgebra.FreeMVAlgebra.filter_principal_le_iff_oneset_subset`.
- `MVAlgebra.FreeMVAlgebra.polyFilter`, `MVAlgebra.FreeMVAlgebra.polyIdeal`, `MVAlgebra.FreeMVAlgebra.polyFilter_principal_eq_of_oneset`, `MVAlgebra.FreeMVAlgebra.polyFilter_sup_eq_inter`, `McNaughton.McNaughtonOn`, `McNaughton.McNaughtonFun.restrictOn`, `MVAlgebra.FreeMVAlgebra.polyQuotientEquivMcNaughtonOn`, `MVAlgebra.FreeMVAlgebra.homUnitIntervalEquivPolyhedron`, `MVAlgebra.FreeMVAlgebra.polyQuotientMVEquivOfZHomeomorph`, `MVAlgebra.FreeMVAlgebra.polyQuotient_mvEquiv_iff_nonempty_zHomeomorph`.
- `MVCongruence.span`, `MVAlgebra.FreeMVAlgebra.polyQuotientCongruenceEquivInter`, `MVAlgebra.FreeMVAlgebra.polyQuotientPrincipalEquivInter`, `MVAlgebra.FreeMVAlgebra.exists_polyQuotient_mvEquiv_inter_of_fg_congruence`.
- `McNaughton.isRationalPolyhedronCube_of_isZRetract`, `MVAlgebra.FreeMVAlgebra.isProjectiveMV_polyQuotient_of_isZRetract`, `MVAlgebra.isProjectiveMV_iff_mvEquiv_polyQuotient_isZRetract`, `MVAlgebra.FreeMVAlgebra.polyQuotientMapOfSubset`, `MVAlgebra.FreeMVAlgebra.polyQuotient_surjective_of_subset`.

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Marra & Spada 2012](https://doi.org/10.1016/j.apal.2012.10.001), *Duality, projectivity, and unification in Łukasiewicz logic and MV-algebras*; [McNaughton 1951](https://doi.org/10.2307/2268660), *A theorem about infinite-valued sentential logic*; [Panti 1995](https://doi.org/10.2307/2275851), *A geometric proof of the completeness of the Łukasiewicz calculus*


### Rational Polytopes, Rational Polyhedra, and Rational Weyl–Minkowski Duality

`PaperLib.Algebra.MVAlgebra.Polyhedra.WeylMinkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Polyhedra/WeylMinkowski.lean) · 58 public theorems · 8 definitions · 915 lines

Formalizes rational polytopes (`McNaughton.IsRationalPolytope`, `IsRationalPolytopeCube`) and rational polyhedra (`McNaughton.IsRationalPolyhedron`, `IsRationalPolyhedronCube`) inside the unit cube `[0, 1]^n`, proves the rational Weyl–Minkowski theorem equating V-polytopes/V-polyhedra with H-presentations `PolyhedronOfForms S` (and finite unions thereof) for every `n : ℕ` (including `n = 0`), establishes closure under intersections, unions, and convex hulls, and supplies positive and negative unit-interval witnesses.

**Main declarations**

- `McNaughton.ratCubePoint`, `McNaughton.ratUnitCubePoint`: rational points in `Fin n → ℝ` and `Fin n → unitInterval`.
- `McNaughton.IsRationalPolytope`, `McNaughton.IsRationalPolyhedron`, `McNaughton.IsRationalPolytopeCube`, `McNaughton.IsRationalPolyhedronCube`: rational polytopes and rational polyhedra in `unitCube n` and `Fin n → unitInterval`.
- `McNaughton.isRationalPolytope_iff_exists_polyhedronOfForms`, `McNaughton.isRationalPolyhedron_iff_exists_finset_polyhedronOfForms`, `McNaughton.isRationalPolytope_iff_compact_convex_polyhedron`: rational Weyl–Minkowski duality for all `n : ℕ`.
- `McNaughton.IsRationalPolyhedron.convexHull_isRationalPolytope`, `McNaughton.IsRationalPolyhedronCube.convexHull_isRationalPolytopeCube`, `McNaughton.subset_preimage_convexHull_unitCube`: the real convex hull of a rational polyhedron is a rational polytope containing the original polyhedron.
- `McNaughton.isRationalPolytopeCube_iff_exists_polyhedronOfForms`, `McNaughton.isRationalPolyhedronCube_iff_exists_finset_polyhedronOfForms`, `McNaughton.isRationalPolytopeCube_iff_compact_convex_polyhedron`, `McNaughton.IsRationalPolytopeCube.isCompact`, `McNaughton.IsRationalPolyhedronCube.isCompact`, `McNaughton.IsRationalPolyhedronCube.union`, `McNaughton.IsRationalPolyhedronCube.inter`: unit-cube H-representations and closure properties.
- `McNaughton.isRationalPolytopeCube_half_unitInterval`, `McNaughton.isRationalPolyhedronCube_two_points`, `McNaughton.not_isRationalPolytopeCube_two_points`, `McNaughton.exists_singleton_not_isRationalPolyhedronCube`, `McNaughton.not_isRationalPolyhedronCube_open_half`: positive and negative witnesses.

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Panti 1995](https://doi.org/10.2307/2275851), *A geometric proof of the completeness of the Łukasiewicz calculus*; [Marra & Spada 2012](https://doi.org/10.1016/j.apal.2012.10.001), *Duality, projectivity, and unification in Łukasiewicz logic and MV-algebras*


### Integer Affine Truncations and Piecewise-Linear Łojasiewicz Zero-Locus Bounds

`PaperLib.Algebra.MVAlgebra.PolyhedralBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/PolyhedralBound.lean) · 4 public theorems · 7 definitions · 890 lines

This module proves that every unit-interval truncation `h.sharp` of an integer affine linear form `h : McNaughton.IntAffineForm n` is realized by an element of the free MV-algebra `MVAlgebra.FreeMVAlgebra (Fin n)`, and establishes the piecewise-linear Łojasiewicz zero-locus bound `Z(f) ⊆ Z(g) ↔ ∃ m : ℕ, mvLe g (mvNSMul m f)` via affine Farkas' lemma on rational polyhedral linearity cells.

**Main declarations**

- `McNaughton.IntAffineForm.exists_freeMV_evalCube_eq_sharp`, `McNaughton.IntAffineForm.ofSharp_mem_range_toMcNaughtonFun`: every truncated integer affine form `h.sharp` lies in the image of `FreeMVAlgebra.toMcNaughtonFun n`.
- `MVAlgebra.FreeMVAlgebra.exists_mvLe_mvNSMul_of_zeroLocus_subset`, `MVAlgebra.FreeMVAlgebra.zeroLocus_subset_iff_exists_mvLe_mvNSMul`: piecewise-linear Łojasiewicz zero-locus characterization `Z(f) ⊆ Z(g) ↔ ∃ m, mvLe g (mvNSMul m f)`.

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [McNaughton 1951](https://doi.org/10.2307/2268660), *A theorem about infinite-valued sentential logic*; [Panti 1995](https://doi.org/10.2307/2275851), *A geometric proof of the completeness of the Łukasiewicz calculus*; [Panti 2008](https://doi.org/10.1080/00927870802104394), *Invariant Measures in Free MV-Algebras*


### McNaughton's Representation Theorem, ℤ-Homeomorphisms, and Projective MV-Algebras

`PaperLib.Algebra.MVAlgebra.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVAlgebra/Representation.lean) · 86 public theorems · 21 definitions · 930 lines

This module develops index-type functoriality for free Chang MV-algebras, proves **McNaughton's Representation Theorem** identifying `MVAlgebra.FreeMVAlgebra (Fin n)` with `McNaughton.McNaughtonFun n` for every `n : ℕ` (including `n = 0`), introduces the unit-cube homeomorphism `McNaughton.unitCubeHomeomorph` together with `ℤ`-maps (`McNaughton.ZMap`), `ℤ`-retracts (`McNaughton.IsZRetract`), and `ℤ`-homeomorphisms (`McNaughton.ZHomeomorph`) on `[0, 1]^n`, and characterizes projective MV-algebras (`MVAlgebra.IsProjectiveMV`).

**Main declarations**

- `MVAlgebra.FreeMVAlgebra.map`, `equivOfEquiv`, `equivFinOfFintype`: index-type functoriality and finite-index reduction for free MV-algebras.
- `MVAlgebra.FreeMVAlgebra.toMcNaughtonFun_surjective`, `toMcNaughtonFun_bijective`, `equivMcNaughtonFun`: McNaughton's Representation Theorem for all `n : ℕ` (including `n = 0`).
- `McNaughton.McNaughtonFun.continuous`, `unitCubeEquiv`, `unitCubeHomeomorph`: continuity of McNaughton functions and `(Fin n → unitInterval) ≃ₜ McNaughton.unitCube n`.
- `McNaughton.ZMap`, `ZMap.id`, `ZMap.comp`, `ZMap.continuous`, `ZMap.pullbackMVHom`: `ℤ`-maps and contravariant pullback MV-homomorphisms.
- `McNaughton.IsZRetract`, `ZHomeomorph`, `ZHomeomorph.toHomeomorph`, `IsZRetract.of_zHomeomorph`, `isZRetract_half_unitInterval`, `zHomeomorphHalfUnitInterval`, `isZRetract_upper_half_unitInterval`, `not_isZRetract_empty`, `not_isZRetract_two_points`: `ℤ`-retracts, `ℤ`-homeomorphisms, invariance, and witnesses.
- `MVAlgebra.IsProjectiveMV`, `FreeMVAlgebra.lift_surjective`, `isProjectiveMV_free`, `IsProjectiveMV.lift_univ`, `isProjectiveMV_of_retract_free`, `isProjectiveMV_iff_retract_free_self`, `isProjectiveMV_iff_exists_retract_free`, `IsProjectiveMV.of_mvEquiv`, `isProjectiveMV_congr`, `isProjectiveMV_free_fin_two`, `isProjectiveMV_bool`, `not_isProjectiveMV_punit`, `not_isProjectiveMV_icc_two_int`: projective MV-algebras, characterizations, invariance, and separating witnesses.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on 0/1-Polytopes*; [McNaughton 1951](https://doi.org/10.2307/2268660), *A theorem about infinite-valued sentential logic*; [Marra & Spada 2012](https://doi.org/10.1016/j.apal.2012.10.001), *Duality, projectivity, and unification in Łukasiewicz logic and MV-algebras*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*


