# Projective

Area `PaperLib.LinearAlgebra.Projective` of DeepMind's PaperLib: 5 modules, 279 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DualBasis` | 117 | Projective Dual Bases and Idempotent Gram Matrices |
| `Kaplansky` | 12 | Kaplansky's Decomposition and Local-Ring Freeness Theorems |
| `Nakayama` | 36 | Jacobson Matrix Perturbations and the Projective Nakayama Lemma |
| `StablyFree` | 59 | Eilenberg's Swindle, Stably Free Modules, and Unimodular Functional Kernels |
| `TraceIdeal` | 55 | Trace Ideals, Generator Modules, and Central Trace Idempotents |

### Projective Dual Bases and Idempotent Gram Matrices

`PaperLib.LinearAlgebra.Projective.DualBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Projective/DualBasis.lean) · 117 public theorems · 18 definitions · 1,013 lines

Replacing biorthogonal bases by a vector family `vec : ι → P` and an `R`-linear coordinate map `repr : P →ₗ[R] (ι →₀ R)` satisfying `Finsupp.linearCombination R vec (repr p) = p` yields the Cartan–Eilenberg dual basis characterization of projectivity over arbitrary (not necessarily commutative) semirings. Over a finite index type `ι`, the pairwise evaluations `G i j = coord j (vec i)` form an idempotent Gram matrix `G * G = G` whose right row-multiplication image `LinearMap.range G.vecMulLinear` recovers `P` up to canonical `R`-linear equivalence, reducing to `G = 1` precisely when `vec` is left `R`-linearly independent.

**Main declarations**

- `Module.ProjectiveDualBasis`, `Module.ProjectiveDualBasis.coord`, `Module.ProjectiveDualBasis.retraction`, `Module.ProjectiveDualBasis.idempotent`, `Module.ProjectiveDualBasis.gramMatrix`, `Module.ProjectiveDualBasis.ofCoord`, `Module.ProjectiveDualBasis.ofFintype`: projective dual bases, coordinate functionals, canonical retractions, splitting idempotents, Gram matrices, and finite-support / `Fintype` constructors.
- `Module.ProjectiveDualBasis.map`, `Module.ProjectiveDualBasis.reindex`, `Module.ProjectiveDualBasis.prod`, `Module.ProjectiveDualBasis.ofRetract`, `Module.ProjectiveDualBasis.ofBasis`, `Module.ProjectiveDualBasis.self`: functorial operations and free-module specializations.
- `Module.ProjectiveDualBasis.projective`, `Module.ProjectiveDualBasis.choose`, `Module.projective_tfae`, `Module.finite_and_projective_tfae`: Cartan–Eilenberg general and finitely generated projectivity characterizations and `iff` bridges.
- `Module.ProjectiveDualBasis.isIdempotentElem_gramMatrix`, `Module.ProjectiveDualBasis.gramMatrix_eq_one_iff_linearIndependent`, `Module.ProjectiveDualBasis.basisOfGramMatrixEqOne`, `Module.ProjectiveDualBasis.ofIdempotentMatrix`, `IsIdempotentElem.projective_range_vecMulLinear`, `IsIdempotentElem.finite_range_vecMulLinear`, `Module.ProjectiveDualBasis.equivRangeGramMatrix`: idempotent Gram matrix calculus and row-space correspondence on `LinearMap.range E.vecMulLinear`.
- `IsIdempotentElem.not_free_span_singleton`, `Module.ProjectiveDualBasis.spanOneZeroRatProd`, `Module.ProjectiveDualBasis.spanOneZeroRatProd_witness`, `Module.ProjectiveDualBasis.isEmpty_projectiveDualBasis_zmod_two`, `Module.ProjectiveDualBasis.not_projective_int_zmod_two`: non-free projective and non-projective torsion witnesses.

**Literature-linked results**

- *theorem, exact match* — Characterization of finitely generated projective modules as images of idempotent matrices and non-projectivity witness ℤ/2ℤ over ℤ. (2 declarations; Lam 1999; Anderson & Fuller 1992)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Kaplansky's Decomposition and Local-Ring Freeness Theorems

`PaperLib.LinearAlgebra.Projective.Kaplansky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Projective/Kaplansky.lean) · 12 public theorems · 8 definitions · 1,099 lines

This module establishes Kaplansky's finite free summand lemma over arbitrary (not necessarily commutative) local rings, deduces freeness of finitely generated and countably generated projective modules over local rings, proves Kaplansky's transfinite decomposition of any projective module over an arbitrary ring into countably generated projective summands, and concludes Kaplansky's theorem that over any local ring a left module is projective if and only if it is free.

**Main declarations**

- `Module.Projective.exists_isCompl_finite_free_mem`, `Module.Projective.exists_isCompl_finite_free_subset`, `Module.Projective.exists_isCompl_finite_free_of_finite`: Kaplansky's finite free summand lemma for single elements, `Finset`s, and `Set.Finite` subsets of projective modules over local rings.
- `Module.Projective.free_of_finite_of_isLocalRing`, `Module.Projective.free_of_countable_range_of_isLocalRing`, `Module.Projective.free_of_countable_span_of_isLocalRing`: freeness of finitely generated and countably generated projective modules over (not necessarily commutative) local rings.
- `Module.Projective.exists_isInternal_countable_projective`, `Module.Projective.exists_directSum_countable_projective`: Kaplansky's transfinite decomposition of any projective left module over an arbitrary ring into countably generated projective summands.
- `Module.Projective.free_of_isLocalRing`, `Module.projective_iff_free_of_isLocalRing`: Kaplansky's theorem over arbitrary local rings.
- `Module.Projective.projective_and_not_free_span_one_zero_rat_prod`, `Module.Projective.not_projective_and_not_free_quotient_maximalIdeal_localization_two_int`: sharpness witnesses over `ℚ × ℚ` and `ℤ_{(2)}`.

**Literature-linked results**

- *theorem, exact match* — Kaplansky's transfinite decomposition into countably generated projective summands and Kaplansky's theorem that every projective module over a (not necessarily commutative) local ring is free. (7 declarations; Kaplansky 1958; Lam 1999; Anderson & Fuller 1992)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Kaplansky 1958](https://doi.org/10.2307/1970252), *Projective Modules*


### Jacobson Matrix Perturbations and the Projective Nakayama Lemma

`PaperLib.LinearAlgebra.Projective.Nakayama` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Projective/Nakayama.lean) · 36 public theorems · 1 definitions · 615 lines

This module develops block Schur-complement invertibility of identity perturbations over the Jacobson radical of an arbitrary (not necessarily commutative) ring, the projective Nakayama lemma without finite-generation hypotheses, the flat non-projective counterexample of $\mathbb{Q}$ over $\mathbb{Z}_{(2)}$, and the residue criterion for unimodular elements of projective modules over local rings.

**Main declarations**

- `Matrix.isUnit_one_sub_of_mem_jacobson`, `Matrix.isUnit_one_add_of_mem_jacobson`, `Matrix.isUnit_of_one_sub_mem_jacobson`, `Matrix.isUnit_of_one_sub_diag_mem_jacobson`, `Matrix.isUnit_of_not_isUnit_one_sub_diag`: invertibility of `1 - A`, `1 + A`, and matrices congruent to `1` modulo `Ring.jacobson R`.
- `Matrix.eq_zero_of_vecMul_eq_self_of_mem_jacobson`, `Matrix.eq_zero_of_vecMul_eq_of_mem_jacobson`, `Matrix.vecMul_eq_self_iff_eq_zero_of_mem_jacobson`, `Matrix.eq_zero_of_mulVec_eq_self_of_mem_jacobson`, `Matrix.eq_zero_of_mulVec_eq_of_mem_jacobson`, `Matrix.mulVec_eq_self_iff_eq_zero_of_mem_jacobson`: vanishing of fixed row and column vectors of a square matrix with entries in `Ring.jacobson R`.
- `Module.Projective.subsingleton_of_smul_top_eq_top`, `Module.Projective.eq_top_of_sup_smul_top_eq_top`, `Module.Projective.eq_top_of_isCompl_of_sup_smul_top_eq_top`: the projective Nakayama lemma for two-sided ideals contained in `Ring.jacobson R` without finite generation.
- `Module.Projective.jacobson_smul_top_eq_top_iff`, `Module.Projective.jacobson_smul_top_lt_top`, `Module.Projective.eq_top_of_sup_jacobson_smul_top_eq_top`, `Module.Projective.eq_top_of_isCompl_of_sup_jacobson_smul_top_eq_top`, `Module.Projective.maximalIdeal_smul_top_eq_top_iff`, `Module.Projective.maximalIdeal_smul_top_lt_top`: specializations to `Ring.jacobson R` and `IsLocalRing.maximalIdeal R`.
- `Module.Projective.flat_rat_localization_atPrime_span_two_int`, `Module.Projective.jacobson_smul_top_rat_localization_atPrime_span_two_int`, `Module.Projective.maximalIdeal_smul_top_rat_localization_atPrime_span_two_int`, `Module.Projective.not_projective_rat_localization_atPrime_span_two_int`, `Module.Projective.flat_and_jacobson_smul_top_eq_top_and_not_projective_rat`: sharpness of projectivity in the projective Nakayama lemma witnessed by $\mathbb{Q}$ over $\mathbb{Z}_{(2)}$.
- `Module.Projective.isUnimodular_iff_notMem_jacobson_smul_top`, `Module.Projective.isUnimodular_iff_notMem_maximalIdeal_smul_top`, `Module.Projective.isUnimodular_one_two_localization_atPrime_span_two_int`, `Module.Projective.not_isUnimodular_two_two_localization_atPrime_span_two_int`: residue criterion and concrete separating witnesses for unimodular elements over local rings.
- `Module.Projective.spanSingletonEquivOfApplyEqOne`, `Module.Projective.free_span_singleton_of_apply_eq_one`, `Module.Projective.isCompl_span_singleton_ker_of_apply_eq_one`, `Module.Projective.free_and_exists_isCompl_of_isUnimodular`: rank-one freeness of `R ∙ x` and direct-sum complementation `P = (R ∙ x) ⊕ ker φ` whenever `φ x = 1`.

**Literature-linked results**

- *theorem, exact match* — Characterization of unimodular elements in projective modules via J(R) P, splitting of free rank-1 summands, and Bass's counterexample ℚ over ℤ_(2) (flat with J(R) M = M, non-projective). (4 declarations; Bass 1960; Lam 1999; Anderson & Fuller 1992)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bass 1960](https://doi.org/10.1090/s0002-9947-1960-0157984-8), *Finitistic Dimension and a Homological Generalization of Semi-Primary Rings*


### Eilenberg's Swindle, Stably Free Modules, and Unimodular Functional Kernels

`PaperLib.LinearAlgebra.Projective.StablyFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Projective/StablyFree.lean) · 59 public theorems · 11 definitions · 944 lines

While a projective module over a general ring need not admit a finitely generated free complement making the direct sum free, adding a countably infinite free module always absorbs the obstruction. This module develops three structural pillars around stable freeness inside `namespace Module`:

1. **Eilenberg's swindle and countable free absorption**: the explicit index-shift isomorphism `Module.eilenbergShiftEquiv : (M × (ℕ →₀ M)) ≃ₗ[R] (ℕ →₀ M)` over an arbitrary semiring $R$, the coordinatewise product splitting `Module.finsuppProdEquiv : (ι →₀ (P × Q)) ≃ₗ[R] (ι →₀ P) × (ι →₀ Q)`, the telescoping absorption isomorphism `Module.eilenbergSwindleEquiv : (P × (ℕ →₀ F)) ≃ₗ[R] (ℕ →₀ F)` attached to any decomposition $\alpha : P \times Q \simeq_R F$, and the Bass–Eilenberg countable absorption theorem showing that every finitely generated projective left module $P$ over a ring $R$ satisfies $P \times R^{(\mathbb{N})} \simeq_R R^{(\mathbb{N})}$ (`Module.nonempty_prod_nat_finsupp_linearEquiv`, `Module.free_prod_nat_finsupp`).
2. **Permanence and stalk-rank constancy of stably free modules**: closure of `Module.IsStablyFree` under binary products (`Module.IsStablyFree.prod`), finite dependent products (`Module.IsStablyFree.pi`), finite direct sums (`Module.IsStablyFree.dfinsupp`, `Module.IsStablyFree.directSum`), and scalar extension along algebras over commutative rings (`Module.IsStablyFree.tensorProduct`); the finite stably free criterion $M \times R^m \simeq_R R^n$ (`Module.finite_and_isStablyFree_iff`); constancy of `Module.rankAtStalk` across $\mathrm{Spec}(R)$ (`Module.exists_rankAtStalk_eq_of_finite_of_isStablyFree`); and the separating $(\mathbb{Q} \times \mathbb{Q})$-witness $P = (\mathbb{Q} \times \mathbb{Q}) \cdot (1, 0)$, which is nontrivial, finitely generated, projective, and absorbed by $(\mathbb{Q} \times \mathbb{Q})^{(\mathbb{N})}$, yet not stably free (`Module.not_isStablyFree_span_one_zero_ratProd`).
3. **Unimodular functional kernels, Dedekind-finite rigidity, and length-two completion**: splitting $\ker(\varphi) \times R \simeq_R R^n$ and stable freeness of $\ker(\varphi)$ for any surjective left $R$-linear functional $\varphi : R^n \to R$; automatic bijectivity and trivial kernel when $n = 1$ over Dedekind-finite semirings (`Module.bijective_of_surjective_fin_one`), contrasted with the unilateral shift endomorphisms `Module.finsuppRightShift` and `Module.finsuppLeftShift` on $\mathbb{Q}^{(\mathbb{N})}$ whose endomorphism ring violates Dedekind-finiteness and admits a surjective rank-one functional with nontrivial kernel; and, over commutative rings when $n = 2$, the explicit rank-one kernel isomorphism `Module.kerFinTwoEquiv` and unimodular $\mathrm{SL}_2(R)$ matrix completion `Module.unimodularCompletionSL2`, witnessed concretely on $(2, 3) \in \mathbb{Z}^2$.

**Main declarations**

- `Module.eilenbergShiftEquiv`, `Module.finsuppProdEquiv`, `Module.eilenbergSwindleEquiv`, `Module.nonempty_prod_nat_finsupp_linearEquiv`, `Module.free_prod_nat_finsupp`.
- `Module.IsStablyFree.prod`, `Module.IsStablyFree.dfinsupp`, `Module.IsStablyFree.directSum`, `Module.IsStablyFree.pi`, `Module.IsStablyFree.tensorProduct`, `Module.finite_and_isStablyFree_iff`.
- `Module.rankAtStalk_add_eq_of_prod_fin_linearEquiv`, `Module.rankAtStalk_eq_sub_of_prod_fin_linearEquiv`, `Module.le_of_prod_fin_linearEquiv`, `Module.exists_rankAtStalk_eq_of_finite_of_isStablyFree`, `Module.nonempty_span_one_zero_ratProd_prod_nat_finsupp_linearEquiv`, `Module.not_isStablyFree_span_one_zero_ratProd`.
- `Module.nonempty_ker_prod_self_linearEquiv`, `Module.finite_ker_of_surjective`, `Module.isStablyFree_ker_of_surjective`, `Module.bijective_of_surjective_self`, `Module.ker_eq_bot_of_surjective_self`, `Module.bijective_of_surjective_fin_one`, `Module.ker_eq_bot_of_surjective_fin_one`, `Module.subsingleton_ker_of_surjective_fin_one`.
- `Module.finsuppRightShift`, `Module.finsuppLeftShift`, `Module.not_isDedekindFiniteMonoid_end_nat_finsupp`, `Module.not_isDedekindFiniteMonoid_end_nat_finsupp_rat`, `Module.finsuppRightShiftFinOneMap`, `Module.surjective_finsuppRightShiftFinOneMap`, `Module.nontrivial_ker_finsuppRightShiftFinOneMap`, `Module.ker_finsuppRightShiftFinOneMap_ne_bot`, `Module.nontrivial_ker_finsuppRightShiftFinOneMap_rat`.
- `Module.kerFinTwoEquiv`, `Module.nonempty_self_linearEquiv_ker_fin_two`, `Module.free_ker_fin_two`, `Module.unimodularCompletionFinTwo`, `Module.det_unimodularCompletionFinTwo`, `Module.unimodularCompletionSL2`, `Module.twoThreeIntLinearMap`, `Module.nontrivial_and_isStablyFree_ker_twoThreeIntLinearMap`.

**Literature-linked results**

- *theorem, exact match* — Freeness of kernels of split surjections R² → R and unit determinant of unimodular row completions in SL₂(R). (3 declarations; Lam 2006; Rosenberg 1994; Bass 1963)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Bass 1963](https://doi.org/10.1215/ijm/1255637479), *Big projective modules are free*


### Trace Ideals, Generator Modules, and Central Trace Idempotents

`PaperLib.LinearAlgebra.Projective.TraceIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Projective/TraceIdeal.lean) · 55 public theorems · 5 definitions · 866 lines

This module develops the theory of two-sided trace ideals of modules over arbitrary semirings and rings, universal evaluation homomorphisms and the six-way characterization of generator modules in `R-Mod`, a faithful non-generator torsion witness over `ℤ`, the Whitehead–Bass projective trace ideal theorem, and central trace idempotents and annihilator complements for finitely generated projective modules over commutative rings:

1. **Trace ideals and functorial properties (`\label{def:la-proj-trace-ideal}`, `\label{prop:la-proj-trace-ideal-properties}`)**: Over any semiring $R$ and left $R$-module $M$, `Module.traceIdeal R M` is defined as $\mathrm{tr}_R(M) = \sum_{\varphi \in \mathrm{Hom}_R(M, R)} \mathrm{im}(\varphi) \subseteq R$, bridged to `TauCeti.Module.IsGenerator R M` via `Module.one_mem_traceIdeal_iff` and `Module.traceIdeal_eq_top_iff`. Despite being defined as a left ideal, `Module.traceIdeal R M` is closed under right multiplication (`Module.mul_mem_traceIdeal_right`, `Module.instIsTwoSidedTraceIdeal`), admits the finite-sum membership formula `Module.mem_traceIdeal_iff`, satisfies monotonicity along retractions (`Module.traceIdeal_le_of_retract`) and invariance under linear equivalences (`Module.traceIdeal_congr`), and commutes with binary products (`Module.traceIdeal_prod`) and arbitrary direct sums (`Module.traceIdeal_dfinsupp`, `Module.traceIdeal_directSum`).
2. **Universal evaluation and generator characterizations (`\label{thm:la-proj-generator-tfae}`)**: Over any semiring $R$, `Module.generatorEval R M N` implements the canonical evaluation homomorphism $\mathrm{ev}_{M, N} : M^{(\mathrm{Hom}_R(M, N))} \to_R N$ sending $(m_g)_g \mapsto \sum_g g(m_g)$, with `Module.range_generatorEval_eq_iSup_range`, the five-way semiring equivalence `Module.isGenerator_semiring_tfae`, and vanishing of the annihilator (`Module.annihilator_eq_bot_of_isGenerator`). Over any ring $R$, `Module.isGenerator_ring_tfae` and `Module.isGenerator_iff_forall_comp_ne_zero` add faithfulness of $\mathrm{Hom}_R(M, -)$ on homomorphisms in the universe of $R$ (with universe-polymorphic forward direction `Module.exists_comp_ne_zero_of_isGenerator`). Over $\mathbb{Z}$, the direct sum `Module.primeCyclicDirectSum` ($\bigoplus_{p\text{ prime}} \mathbb{Z}/p\mathbb{Z}$) is nontrivial and faithful (`Module.annihilator_primeCyclicDirectSum`), yet satisfies `Module.traceIdeal_primeCyclicDirectSum` ($\mathrm{tr}_{\mathbb{Z}}(T) = \{0\}$) and is not a generator (`Module.not_isGenerator_primeCyclicDirectSum`).
3. **Whitehead–Bass projective trace theorem and central trace idempotents (`\label{thm:la-proj-whitehead-trace}`)**: Over any semiring $R$ and projective left $R$-module $P$, `Module.traceIdeal_smul_top` proves $\mathrm{tr}_R(P) \cdot P = P$, `Module.traceIdeal_mul_self` proves idempotence $\mathrm{tr}_R(P)^2 = \mathrm{tr}_R(P)$, and `Module.traceIdeal_eq_bot_iff` characterizes $\mathrm{tr}_R(P) = \{0\}$ by subsingletonity of $P$. Over any commutative ring $R$ and finitely generated projective $R$-module $P$, `Module.fg_traceIdeal` establishes finite generation of $\mathrm{tr}_R(P)$, `Module.existsUnique_isIdempotentElem_span_eq_traceIdeal` proves existence and uniqueness of the central trace idempotent `Module.traceIdempotent R P`, `Module.span_one_sub_traceIdempotent` identifies $\mathrm{ann}_R(P) = R(1 - e)$, `Module.isCompl_traceIdeal_annihilator` proves $R = \mathrm{tr}_R(P) \oplus \mathrm{ann}_R(P)$, and `Module.isGenerator_iff_annihilator_eq_bot` / `Module.isGenerator_iff_faithfulSMul` equate the generator and faithfulness properties. Over $\mathbb{Q} \times \mathbb{Q}$, the principal ideal `Module.ratProdFstIdeal` generated by $(1, 0)$ is nontrivial, finitely generated, and projective with trace idempotent $(1, 0)$ and annihilator generated by $(0, 1)$, hence neither faithful nor a generator.

**Main declarations**

- `Module.traceIdeal`, `Module.traceIdeal_def`, `Module.range_le_traceIdeal`, `Module.apply_mem_traceIdeal`, `Module.traceIdeal_le_iff`, `Module.one_mem_traceIdeal_iff`, `Module.traceIdeal_eq_top_iff`, `Module.isGenerator_iff_traceIdeal_eq_top`
- `Module.mem_traceIdeal_iff`, `Module.mul_mem_traceIdeal_right`, `Module.instIsTwoSidedTraceIdeal`, `Module.traceIdeal_self`, `Module.traceIdeal_eq_bot_of_subsingleton`, `Module.traceIdeal_le_of_retract`, `Module.traceIdeal_congr`, `Module.traceIdeal_prod`, `Module.traceIdeal_dfinsupp`, `Module.traceIdeal_directSum`
- `Module.generatorEval`, `Module.generatorEval_def`, `Module.generatorEval_single`, `Module.generatorEval_comp_lsingle`, `Module.range_generatorEval_eq_iSup_range`, `Module.range_generatorEval_self`, `Module.generatorEval_surjective`, `Module.isGenerator_iff_exists_split`, `Module.isGenerator_iff_forall_generatorEval_surjective`, `Module.isGenerator_semiring_tfae`, `Module.annihilator_eq_bot_of_isGenerator`, `Module.exists_comp_ne_zero_of_isGenerator`, `Module.isGenerator_iff_forall_comp_ne_zero`, `Module.isGenerator_ring_tfae`
- `Module.primeCyclicDirectSum`, `Module.instNontrivialPrimeCyclicDirectSum`, `Module.annihilator_primeCyclicDirectSum`, `Module.instFaithfulSMulPrimeCyclicDirectSum`, `Module.traceIdeal_primeCyclicDirectSum`, `Module.not_isGenerator_primeCyclicDirectSum`
- `Module.traceIdeal_smul_top`, `Module.traceIdeal_mul_self`, `Module.isIdempotentElem_traceIdeal`, `Module.traceIdeal_eq_bot_iff`, `Module.traceIdeal_ne_bot_iff`
- `Module.fg_traceIdeal`, `Module.existsUnique_isIdempotentElem_span_eq_traceIdeal`, `Module.traceIdempotent`, `Module.traceIdempotent_def`, `Module.isIdempotentElem_traceIdempotent`, `Module.span_traceIdempotent`, `Module.traceIdempotent_mem_traceIdeal`, `Module.traceIdempotent_unique`, `Module.traceIdempotent_smul`, `Module.one_sub_traceIdempotent_smul`, `Module.span_one_sub_traceIdempotent`, `Module.isCompl_traceIdeal_annihilator`, `Module.isGenerator_iff_annihilator_eq_bot`, `Module.isGenerator_iff_faithfulSMul`
- `Module.ratProdFstIdeal`, `Module.instProjectiveRatProdFstIdeal`, `Module.instFiniteRatProdFstIdeal`, `Module.instNontrivialRatProdFstIdeal`, `Module.traceIdeal_ratProdFstIdeal`, `Module.traceIdempotent_ratProdFstIdeal`, `Module.annihilator_ratProdFstIdeal`, `Module.not_faithfulSMul_ratProdFstIdeal`, `Module.not_isGenerator_ratProdFstIdeal`

**Literature-linked results**

- *theorem, exact match* — Central idempotence of the trace ideal generator, complementary decomposition with the annihilator, and equivalence of faithful and generator projective modules. (4 declarations; Lam 1999; Anderson & Fuller 1992; Bass 1963)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; [Bass 1963](https://doi.org/10.1215/ijm/1255637479), *Big projective modules are free*


