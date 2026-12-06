# Big Operators

Area `PaperLib.Algebra.BigOperators` of DeepMind's PaperLib: 9 modules, 307 public theorems, 50 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ByParts` | 11 | Summation by Parts via Prefix Sums, Interval Anchoring, and Abel Inequalities |
| `DiffDir/Basic` | 69 | Directional Derivations, Multi-Graded Shifts, and Closed Multiple Products |
| `FactorialRatio` | 20 | Factorial Cast Ratios, Pochhammer Antiderivatives, and Reciprocal Telescoping Sums |
| `IsBorelAddGroup/Basic` | 65 | Borel Abelian Groups, Symmetric 2-Cocycles, and Rational Open Boxes |
| `ProdSubProd` | 13 | Finite Product Differences, Binet–Cauchy–Lagrange Identities, and Cauchy–Schwarz Equality |
| `RacahRecouplingSumInterop/SixJOrthogonality` | 32 | Quantum 6j orthogonality, naturality, and Biedenharn–Elliott recoupling sums |
| `SignedOpinionNetwork/Basic` | 52 | Signed Opinion Networks and Bounded-Confidence Opinion Dynamics |
| `Triangular` | 14 | Triangular Double Products and Sums over Order Intervals and Linear Orders |
| `Weierstrass` | 31 | Weierstrass Product Inequalities and Equality Rigidity |

### Summation by Parts via Prefix Sums, Interval Anchoring, and Abel Inequalities

`PaperLib.Algebra.BigOperators.ByParts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BigOperators/ByParts.lean) · 11 public theorems · 0 definitions · 441 lines

This module develops summation-by-parts identities for finite tuples `Fin (n + 1) → M` expressed directly in terms of `TauCeti.prefixSum`, anchored prefix and suffix summation-by-parts formulas on half-open natural and integer intervals `Finset.Ico` (without extraneous `[0, m)` terms), and quantitative Abel partial-sum bounds over linearly ordered commutative rings.

**Main declarations**

- `TauCeti.sum_univ_by_parts`: summation by parts on `Fin (n + 1)` differencing the scalar tuple against `TauCeti.prefixSum` of the module tuple.
- `TauCeti.sum_univ_by_parts'`: dual summation by parts on `Fin (n + 1)` pairing `TauCeti.prefixSum` of the scalar tuple against differences of the module tuple.
- `Finset.sum_Ico_by_parts_Ico`: anchored prefix summation by parts on `Finset.Ico m n` in `ℕ`.
- `Finset.sum_Ico_by_parts_Ico_suffix`: anchored suffix summation by parts on `Finset.Ico m n` in `ℕ`.
- `Int.sum_Ico_by_parts`: anchored prefix summation by parts on `Finset.Ico a b` in `ℤ`.
- `Int.sum_Ico_by_parts_suffix`: anchored suffix summation by parts on `Finset.Ico a b` in `ℤ`.
- `Int.abs_sum_Ico_mul_le_of_antitone`: Abel inequality $|\sum_{i=a}^{b-1} f(i) g(i)| \le f(a) B$ for nonnegative antitone $f$ and bounded anchored prefix sums.
- `Int.abs_sum_Ico_mul_le_of_monotone_suffix`: dual Abel inequality $|\sum_{i=a}^{b-1} f(i) g(i)| \le f(b - 1) B$ for nonnegative monotone $f$ and bounded suffix sums.
- `Int.abs_sum_Ico_mul_le_of_monotone`: sign-free monotone Abel inequality $|\sum_{i=a}^{b-1} f(i) g(i)| \le (|f(b - 1)| + f(b - 1) - f(a)) B$ from prefix-sum bounds.
- `Finset.abs_sum_range_mul_le_of_antitone`: range specialization $|\sum_{i=0}^{n-1} f(i) g(i)| \le f(0) B$ on `ℕ`.
- `Int.abs_sum_Ico_mul_antitone_sharp_witness`: concrete sharpness witness on `ℤ` over `Finset.Ico (-1 : ℤ) 3` with alternating `g`, strict variation in `f`, and `B = 1`.

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Garling 2007](https://doi.org/10.1017/cbo9780511755217), *Inequalities: A Journey into Linear Analysis*


### Directional Derivations, Multi-Graded Shifts, and Closed Multiple Products

`PaperLib.Algebra.BigOperators.DiffDir.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BigOperators/DiffDir/Basic.lean) · 69 public theorems · 18 definitions · 794 lines

This module establishes algebraic and combinatorial infrastructure for horizontal and vertical directional derivations acting on associative (not necessarily commutative) `R`-algebras endowed with an associative `l`-ary multilinear product `MultilinearMap.mkPiAlgebraFin` and internal multi-gradings:

1. **Directional indices and commutation relations (`PaperLib.DiffDir`)**: the two-element direction index `PaperLib.DiffDir` (`horiz` and `vert`) with opposite-direction involution `PaperLib.DiffDir.opp`, scalar commutation relations `PaperLib.DiffDir.SatisfiesCommRel`, endomorphism-valued commutation relations `PaperLib.DiffDir.SatisfiesEndCommRel`, and pairwise zero-composition predicates `PaperLib.DiffDir.IsZeroProduct`.
2. **Multi-index shifts (`PaperLib.DiffDir.MultiIndex`, `PaperLib.DiffDir.shiftIndex`)**: the finitely supported multi-index group `(ℤ →₀ ℤ) × (ℤ →₀ ℤ)` and single-slot index shift `n_i ↦ n_i + 1, m_i ↦ m_i - 1`.
3. **Associative `l`-ary multilinear products (`PaperLib.DiffDir.multiProd`) and Leibniz rules**: the `l`-ary product `(Fin l → A) →ₘₗ[R] A` realized via `MultilinearMap.mkPiAlgebraFin`, specialization and slot-update APIs, grading coherence `PaperLib.DiffDir.multiProd_mem_grade`, the `l`-ary Leibniz rule `PaperLib.DiffDir.deriv_map_multiProd` for derivations in `TauCeti.derivationLieAlgebra R A`, and grading homogeneity `PaperLib.DiffDir.IsHomogeneousDiff`.
4. **Distributed vanishing ideals and maximal powers**: distributed vanishing ideals `PaperLib.DiffDir.IsDistributedIdeal`, distributed tuple and pair vanishing (`PaperLib.DiffDir.VanishesWhenDistributed`, `PaperLib.DiffDir.VanishesPair`), and distributed maximal powers `PaperLib.DiffDir.HasDistributedMaxPower`, together with monotonicity, containment, and commutative nilpotency equivalences.
5. **Closed completions, maximal differential orders, and admissible words**: complement-vanishing closed completions `PaperLib.DiffDir.IsClosedCompletion`, maximal differential orders `PaperLib.DiffDir.HasMaxDiffOrder`, iterated differential words `PaperLib.DiffDir.DiffWord` with right-to-left evaluation `PaperLib.DiffDir.evalDiffWord`, recurrence admissibility `PaperLib.DiffDir.IsAdmissibleWord` with `WithTop ℕ` order bounds, and multi-grading coherence `PaperLib.DiffDir.evalDiffWord_mem_grade`.

**Main definitions**

- `PaperLib.DiffDir`, `PaperLib.DiffDir.opp`: horizontal/vertical differential direction index and opposite-direction involution.
- `PaperLib.DiffDir.SatisfiesCommRel`, `PaperLib.DiffDir.SatisfiesEndCommRel`, `PaperLib.DiffDir.IsZeroProduct`: scalar and endomorphism commutation relations and zero-product conditions.
- `PaperLib.DiffDir.MultiIndex`, `PaperLib.DiffDir.shiftIndex`: finitely supported bi-sequence multi-index group and single-slot shifts.
- `PaperLib.DiffDir.multiProd`, `PaperLib.DiffDir.IsHomogeneousDiff`: associative `l`-ary multilinear product and homogeneous derivations.
- `PaperLib.DiffDir.IsDistributedIdeal`, `PaperLib.DiffDir.VanishesWhenDistributed`, `PaperLib.DiffDir.VanishesPair`, `PaperLib.DiffDir.HasDistributedMaxPower`: distributed vanishing ideals and maximal powers.
- `PaperLib.DiffDir.IsClosedCompletion`, `PaperLib.DiffDir.HasMaxDiffOrder`, `PaperLib.DiffDir.DiffWord`, `PaperLib.DiffDir.evalDiffWord`, `PaperLib.DiffDir.IsAdmissibleWord`: closed completions, maximal differential orders, and admissible differential words.

**Main results**

- `PaperLib.DiffDir.opp_opp`, `PaperLib.DiffDir.opp_ne`, `PaperLib.DiffDir.ne_opp`, `PaperLib.DiffDir.satisfiesCommRel_toEndCommRel`: involution properties and scalar-to-endomorphism commutation.
- `PaperLib.DiffDir.shiftIndex_fst`, `PaperLib.DiffDir.shiftIndex_snd`, `PaperLib.DiffDir.shiftIndex_fst_add_snd`, `PaperLib.DiffDir.add_shiftIndex_fst_self`, `PaperLib.DiffDir.add_shiftIndex_snd_self`, `PaperLib.DiffDir.add_shiftIndex_of_ne`: coordinate laws for single-slot shifts.
- `PaperLib.DiffDir.multiProd_apply`, `PaperLib.DiffDir.multiProd_append`, `PaperLib.DiffDir.multiProd_mem_grade`, `PaperLib.DiffDir.deriv_map_list_prod`, `PaperLib.DiffDir.deriv_map_multiProd`, `PaperLib.DiffDir.IsHomogeneousDiff.iterate_mem`: `l`-ary product identities, Leibniz rule, and grading coherence.
- `PaperLib.DiffDir.IsDistributedIdeal.mono`, `PaperLib.DiffDir.hasDistributedMaxPower_iff_pow_eq_zero_comm`: monotonicity, containment, and commutative nilpotency equivalence for distributed vanishing ideals.
- `PaperLib.DiffDir.apply_multiProd_of_isClosedCompletion`, `PaperLib.DiffDir.hasMaxDiffOrder_iff`, `PaperLib.DiffDir.evalDiffWord_append`, `PaperLib.DiffDir.evalDiffWord_mem_grade`: closed completion restriction, maximal-order characterization, and word grading coherence.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Factorial Cast Ratios, Pochhammer Antiderivatives, and Reciprocal Telescoping Sums

`PaperLib.Algebra.BigOperators.FactorialRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BigOperators/FactorialRatio.lean) · 20 public theorems · 0 definitions · 450 lines

This module develops exact ratio identities for factorials, descending factorials, and ascending factorials in division semirings and fields of characteristic zero, discrete antiderivative summation formulas for rising factorials and general-base ascending and descending Pochhammer polynomials over commutative rings, and partial-fraction telescoping evaluations for reciprocal shifted products and factorial quotients. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Nat.cast_factorial_sub_div_factorial`: ratio $(m - k)! / m! = (m^{\underline{k}})^{-1}$ in a characteristic-zero division semiring for $k \le m$.
- `PaperLib.Nat.cast_descFactorial_div_factorial`: ratio $m^{\underline{k}} / m! = ((m - k)!)^{-1}$ in a characteristic-zero division semiring for $k \le m$.
- `PaperLib.Nat.cast_factorial_div_factorial_add`: ratio $n! / (n + k)! = ((n + 1)^{\overline{k}})^{-1}$ in a characteristic-zero division semiring.
- `PaperLib.Nat.cast_ascFactorial_div_factorial_add`: ratio $(n + 1)^{\overline{k}} / (n + k)! = (n!)^{-1}$ in a characteristic-zero division semiring.
- `PaperLib.Nat.cast_descFactorial_three`, `PaperLib.Nat.cast_descFactorial_four`: unconditional ring expansions of $n^{\underline{3}}$ and $n^{\underline{4}}$ for all $n \in \mathbb{N}$.
- `PaperLib.Nat.cast_factorial_two_mul_sub_two_div_factorial_two_mul`, `PaperLib.Nat.cast_factorial_two_mul_sub_four_div_factorial_two_mul`: even-factorial quotient identities over a characteristic-zero field.
- `PaperLib.Nat.mul_sum_range_ascFactorial_succ_add`, `PaperLib.Nat.mul_sum_range_ascFactorial_succ`: discrete antiderivative of rising factorials on `Finset.range`.
- `PaperLib.Finset.mul_sum_range_ascPochhammer_eval_add_one`, `PaperLib.Finset.mul_sum_range_descPochhammer_eval`: discrete antiderivatives of `ascPochhammer` and `descPochhammer` at an arbitrary base $x \in R$.
- `PaperLib.Finset.div_prod_range_add_eq_sub`, `PaperLib.Finset.mul_sum_range_inv_prod_add`: partial-fraction step and telescoping sum for reciprocal shifted products over any field.
- `PaperLib.Finset.mul_sum_range_inv_ascFactorial`, `PaperLib.Finset.mul_sum_range_factorial_div_factorial`: telescoping sums for reciprocal rising factorials and general-gap factorial ratios.
- `PaperLib.Nat.cast_factorial_pred_div_factorial_succ`, `PaperLib.Finset.sum_factorial_pred_div_factorial_succ`, `PaperLib.Finset.sum_factorial_div_factorial`, `PaperLib.Finset.mul_sum_factorial_div_factorial`: gap-two factorial partial fractions and telescoping evaluations.

**Sources**: Knuth 1997, *The Art of Computer Programming, Vol. 1: Fundamental Algorithms*


### Borel Abelian Groups, Symmetric 2-Cocycles, and Rational Open Boxes

`PaperLib.Algebra.BigOperators.IsBorelAddGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BigOperators/IsBorelAddGroup/Basic.lean) · 65 public theorems · 15 definitions · 735 lines

This module develops foundational structures and lemmas for Borel abelian groups, algebraic abelian 2-cocycles, and rational open boxes on `EuclideanSpace ℝ (Fin N)`, verified under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Borel abelian groups** (`BorelAddGroup.IsBorelAddGroup`): standard Borel additive commutative groups with Borel measurable addition, automatic instances for countable standard Borel groups and Polish topological additive groups, and automatic Borel measurability of negation and subtraction via the Borel graph theorem;
- **Symmetric and normalized abelian 2-cocycles** (`BorelAddGroup.IsSymmCocycle`, `BorelAddGroup.IsAbelianCocycle`, `BorelAddGroup.AbelianCocycle`), coboundaries (`BorelAddGroup.coboundary`, `BorelAddGroup.IsCoboundary`), and recursive multi-argument cocycle extensions (`BorelAddGroup.multiCocycle`) satisfying concatenation, permutation invariance, coboundary telescoping, and replication formulas;
- **Rational open intervals and boxes** (`BorelAddGroup.RatInterval`, `BorelAddGroup.CohenCond`, `BorelAddGroup.CohenPairCond`, `BorelAddGroup.CohenBox`, `BorelAddGroup.boxSet`) ordered coordinatewise by reverse inclusion, with openness, non-emptiness, countability, and order characterization via box inclusion.

**Main definitions**

- `BorelAddGroup.IsBorelAddGroup`: standard Borel additive commutative group class.
- `BorelAddGroup.IsSymmCocycle`, `BorelAddGroup.IsAbelianCocycle`, `BorelAddGroup.AbelianCocycle`: symmetric and normalized abelian 2-cocycles.
- `BorelAddGroup.coboundary`, `BorelAddGroup.IsCoboundary`: coboundaries $C_h$ and coboundary predicate.
- `BorelAddGroup.multiCocycle`: recursive multi-argument cocycle extension on finite lists.
- `BorelAddGroup.RatInterval`, `BorelAddGroup.RatInterval.len`, `BorelAddGroup.RatInterval.toSet`, `BorelAddGroup.RatInterval.midpoint`, `BorelAddGroup.CohenCond`, `BorelAddGroup.CohenPairCond`, `BorelAddGroup.CohenBox`, `BorelAddGroup.boxSet`: rational open intervals and multidimensional boxes under reverse-inclusion order.

**Main results**

- `BorelAddGroup.instIsBorelAddGroupOfCountable`, `BorelAddGroup.instIsBorelAddGroupOfPolish`: automatic abelian Borel group instances for countable standard Borel groups and Polish topological additive groups.
- `BorelAddGroup.instMeasurableNegOfIsBorelAddGroup`, `BorelAddGroup.instMeasurableSub₂OfIsBorelAddGroup`: automatic Borel measurability of negation and subtraction.
- `BorelAddGroup.IsSymmCocycle.assoc_eq`, `BorelAddGroup.symmCocycle_swap_sub`, `BorelAddGroup.isSymmCocycle_coboundary`, `BorelAddGroup.coboundary_add`, `BorelAddGroup.coboundary_neg`, `BorelAddGroup.coboundary_sub`: algebraic cocycle and coboundary identities.
- `BorelAddGroup.multiCocycle_append`, `BorelAddGroup.multiCocycle_concat`, `BorelAddGroup.multiCocycle_cons_of_ne_nil`, `BorelAddGroup.multiCocycle_perm`, `BorelAddGroup.multiCocycle_coboundary`, `BorelAddGroup.multiCocycle_add`, `BorelAddGroup.multiCocycle_sub_const`, `BorelAddGroup.multiCocycle_replicate`: multi-argument cocycle identities on finite lists.
- `BorelAddGroup.RatInterval.le_iff_toSet_subset`, `BorelAddGroup.isOpen_boxSet`, `BorelAddGroup.nonempty_boxSet`, `BorelAddGroup.boxSet_mono`, `BorelAddGroup.le_iff_boxSet_subset`: openness, non-emptiness, and reverse-inclusion order characterization of rational boxes.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical descriptive set theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Kunen 1980, *Set Theory: An Introduction to Independence Proofs*


### Finite Product Differences, Binet–Cauchy–Lagrange Identities, and Cauchy–Schwarz Equality

`PaperLib.Algebra.BigOperators.ProdSubProd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BigOperators/ProdSubProd.lean) · 13 public theorems · 0 definitions · 411 lines

This module develops exact prefix-suffix telescoping expansions for differences of finite products over lists, natural-number ranges, and finite subsets of linear orders; deduces divisibility, ideal congruence, and uniform `|·|`-perturbation bounds for finite products; and establishes the algebraic Binet–Cauchy and Lagrange identities together with the exact equality rigidity criterion for the finite Cauchy–Schwarz inequality over strict ordered commutative rings.

**Main declarations**

- `List.prod_map_sub_prod_map`: noncommutative prefix-suffix telescoping expansion of `(l.map f).prod - (l.map g).prod` over `Fin l.length` in any `Ring R`.
- `Finset.prod_range_sub_prod_range`: prefix-suffix telescoping expansion of `(∏ i ∈ range n, f i) - (∏ i ∈ range n, g i)` in a commutative ring.
- `Finset.prod_sub_prod_of_linearOrder`: order-interval telescoping expansion of `(∏ i ∈ s, f i) - (∏ i ∈ s, g i)` on a finite subset `s` of a linear order.
- `Finset.dvd_prod_sub_prod`: pointwise divisibility `∀ i ∈ s, d ∣ f i - g i` implies `d ∣ (∏ i ∈ s, f i) - (∏ i ∈ s, g i)`.
- `Ideal.prod_sub_prod_mem`: pointwise ideal congruence `∀ i ∈ s, f i - g i ∈ I` implies `(∏ i ∈ s, f i) - (∏ i ∈ s, g i) ∈ I`.
- `Finset.abs_prod_sub_prod_le`: uniform `C`-bounded factors satisfy `|∏ i ∈ s, f i - ∏ i ∈ s, g i| ≤ C ^ (s.card - 1) * ∑ i ∈ s, |f i - g i|`.
- `Finset.two_mul_sum_mul_sum_sub_sum_mul_sum`: ordered-pair Binet–Cauchy identity over any commutative ring.
- `Finset.sum_mul_sum_sub_sum_mul_sum_of_linearOrder`: division-free triangular (`i < j`) Binet–Cauchy identity on a finite subset of a linear order over any commutative ring.
- `Finset.two_mul_sum_sq_mul_sum_sq_sub_sq_sum_mul`: ordered-pair Lagrange identity over any commutative ring.
- `Finset.sum_sq_mul_sum_sq_sub_sq_sum_mul_of_linearOrder`: division-free triangular (`i < j`) Lagrange identity on a finite subset of a linear order over any commutative ring.
- `Finset.sum_mul_sq_eq_sq_mul_sq_iff`: Cauchy–Schwarz equality holds over a strict ordered commutative ring if and only if `a i * b j = a j * b i` for all `i, j ∈ s`.
- `Finset.sum_mul_sq_eq_int_pos_witness`, `Finset.sum_mul_sq_ne_int_neg_witness`: positive and negative `[Nontrivial]` integer witnesses on `Fin 2 → ℤ` demonstrating proportional and non-proportional pairs on `Finset.univ`.

**Sources**: [Steele 2004](https://doi.org/10.1017/cbo9780511817106), *The Cauchy-Schwarz Master Class*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*


### Quantum 6j orthogonality, naturality, and Biedenharn–Elliott recoupling sums

`PaperLib.Algebra.BigOperators.RacahRecouplingSumInterop.SixJOrthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BigOperators/RacahRecouplingSumInterop/SixJOrthogonality.lean) · 32 public theorems · 4 definitions · 1,230 lines

This module develops finite-sum and linear-algebraic interoperability for the generic-parameter `U_q(sl₂)` six-weight recoupling (`F`-matrix) entries `TauCeti.UqSl2.sixJ` and `TauCeti.UqSl2.invSixJ` and the fourfold recoupling intertwiner `TauCeti.UqSl2.quadRecouplingHom`. All proofs use only standard Lean axioms.

**Main declarations**

- Channel membership, boundary uniqueness, and cardinality equality: `Algebra.QuantumSixJInterop.mem_leftSixJChannel_iff`, `Algebra.QuantumSixJInterop.mem_rightSixJChannel_iff`, `Algebra.QuantumSixJInterop.leftSixJChannel_add_mem`, `Algebra.QuantumSixJInterop.rightSixJChannel_add_mem`, `Algebra.QuantumSixJInterop.leftSixJChannel_zero_left_unique`, `Algebra.QuantumSixJInterop.rightSixJChannel_zero_right_unique`, `Algebra.QuantumSixJInterop.card_leftSixJChannel_eq_card_rightSixJChannel`.
- Unconditional and subtype orthogonality, invertibility, and inverse boundary values: `Algebra.QuantumSixJInterop.sum_invSixJ_mul_sixJ_uncond`, `Algebra.QuantumSixJInterop.sum_sixJ_mul_invSixJ_uncond`, `Algebra.QuantumSixJInterop.sum_rightSixJChannel_invSixJ_mul_sixJ`, `Algebra.QuantumSixJInterop.sum_leftSixJChannel_sixJ_mul_invSixJ`, `Algebra.QuantumSixJInterop.sixJ_invSixJ_kronecker_sum`, `Algebra.QuantumSixJInterop.sixJMatrix_isUnit`, `Algebra.QuantumSixJInterop.sixJMatrix_det_ne_zero`, `Algebra.QuantumSixJInterop.sixJChannelLinearEquiv`, `Algebra.QuantumSixJInterop.invSixJ_add_add`, `Algebra.QuantumSixJInterop.invSixJ_zero_left`, `Algebra.QuantumSixJInterop.invSixJ_zero_right`.
- Triple-product channel basis expansions and Schur-scalar naturality: `Algebra.QuantumSixJInterop.assoc_clebschGordanLeftInclusion_sixJ_vec`, `Algebra.QuantumSixJInterop.assoc_symm_clebschGordanRightInclusion_invSixJ_vec`, `Algebra.QuantumSixJInterop.sixJ_tensorMap_naturality`, `Algebra.QuantumSixJInterop.clebschGordanRecouplingEquiv_tensorMap_naturality`.
- Fourfold recoupling kernels, mixed Racah--Elliott contraction, inverse Biedenharn--Elliott pentagon identity, unified pentagon coherence, and a concrete non-degenerate witness: `Algebra.QuantumSixJInterop.fourfoldRecouplingKernel`, `Algebra.QuantumSixJInterop.invFourfoldRecouplingKernel`, `Algebra.QuantumSixJInterop.fourfoldRecouplingKernel_eq_threeStep_sum`, `Algebra.QuantumSixJInterop.fourfoldRecouplingKernel_mul_inv`, `Algebra.QuantumSixJInterop.invFourfoldRecouplingKernel_mul`, `Algebra.QuantumSixJInterop.sixJ_mixed_racah_elliott_sum`, `Algebra.QuantumSixJInterop.invSixJ_pentagon`, `Algebra.QuantumSixJInterop.sixJ_pentagon_recoupling_coherence`, `Algebra.QuantumSixJInterop.sixJ_nondegenerate_witness`.

**Sources**: [Biedenharn, Louck & Carruthers 1984](https://doi.org/10.1017/cbo9780511759888), *Angular Momentum in Quantum Physics*; [Biedenharn & Louck 1984](https://doi.org/10.1017/cbo9781107340695), *The Racah-Wigner Algebra in Quantum Theory*; [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Kirillov & Reshetikhin 1990](https://doi.org/10.1142/9789812798329_0012), *Representations of the algebra U_q(sl(2)), q-orthogonal polynomials and invariants of links*; [Turaev & Viro 1992](https://doi.org/10.1016/0040-9383(92)90015-a), *State sum invariants of 3-manifolds and quantum 6j-symbols*


### Signed Opinion Networks and Bounded-Confidence Opinion Dynamics

`PaperLib.Algebra.BigOperators.SignedOpinionNetwork.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BigOperators/SignedOpinionNetwork/Basic.lean) · 52 public theorems · 13 definitions · 718 lines

This module develops the foundational structures, operators, and single-step bounds for signed opinion networks and discrete-time bounded-confidence opinion dynamics on a vertex type `V`, proved unconditionally under standard Lean axioms:

1. **Signed opinion networks and signed adjacency entries**: `PaperLib.OpinionDynamics.SignedOpinionNetwork V` pairs two disjoint simple graphs `attractive` and `repulsive` on `V`. Its signed adjacency entry `PaperLib.OpinionDynamics.SignedOpinionNetwork.adjEntry` takes values `A_{ij} ∈ {-1, 0, 1}`, equal to `1` on the diagonal `i = j` and on attractive edges, `-1` on repulsive edges, and `0` otherwise. Canonical constructors `PaperLib.OpinionDynamics.SignedOpinionNetwork.ofGraphs`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.completeRepulsive`, and `PaperLib.OpinionDynamics.SignedOpinionNetwork.ofSimpleGraph` realize graph-difference, complete purely repulsive, and purely attractive networks.
2. **Hegselmann--Krause bounded-confidence updates**: `PaperLib.OpinionDynamics.hkStep` and `PaperLib.OpinionDynamics.hkStepAlt` formalize the direct-average and incremental Hegselmann--Krause bounded-confidence update rules for a row-weighted interaction matrix `A : V → V → ℝ` and confidence radius `c : ℝ`, together with their algebraic equivalence whenever the active weight denominator is nonzero.
3. **Distance-scaled repulsive influence and update trajectories**: `PaperLib.OpinionDynamics.scaledForce` formalizes the distance-scaled signed influence `M_{ij}` with tie-breaking on a linear order `V`, bounded by `|M_{ij}| ≤ c` whenever `|x j - x i| ≤ c`. `PaperLib.OpinionDynamics.repulsiveDenom`, `PaperLib.OpinionDynamics.naiveRepulsiveStep`, `PaperLib.OpinionDynamics.naiveRepulsiveTrajectory`, `PaperLib.OpinionDynamics.repulsiveStep`, and `PaperLib.OpinionDynamics.repulsiveTrajectory` define the active weight denominator, naive and distance-scaled single-step updates, and discrete-time trajectories, establishing the reduction to `PaperLib.OpinionDynamics.hkStepAlt` in the absence of repulsive edges (`G.repulsive = ⊥`) and the single-step displacement bound `|repulsiveStep G c x i - x i| ≤ c`.

**Main definitions**

- `PaperLib.OpinionDynamics.SignedOpinionNetwork`: signed opinion network with disjoint attractive and repulsive `SimpleGraph V` layers, with canonical constructors `PaperLib.OpinionDynamics.SignedOpinionNetwork.ofGraphs`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.completeRepulsive`, and `PaperLib.OpinionDynamics.SignedOpinionNetwork.ofSimpleGraph`.
- `PaperLib.OpinionDynamics.SignedOpinionNetwork.adjEntry`: signed adjacency entry `A_{ij} ∈ {-1, 0, 1}`.
- `PaperLib.OpinionDynamics.hkStep`, `PaperLib.OpinionDynamics.hkStepAlt`: direct-average and incremental Hegselmann--Krause bounded-confidence update rules.
- `PaperLib.OpinionDynamics.scaledForce`: distance-scaled signed repulsive influence `M_{ij}`.
- `PaperLib.OpinionDynamics.repulsiveDenom`, `PaperLib.OpinionDynamics.naiveRepulsiveStep`, `PaperLib.OpinionDynamics.naiveRepulsiveTrajectory`, `PaperLib.OpinionDynamics.repulsiveStep`, `PaperLib.OpinionDynamics.repulsiveTrajectory`: active weight denominator, single-step signed bounded-confidence updates, and discrete-time trajectories.

**Main results**

- `PaperLib.OpinionDynamics.SignedOpinionNetwork.adjEntry_symm`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.adjEntry_cases`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.adjEntry_eq_one_iff`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.adjEntry_eq_neg_one_iff`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.adjEntry_eq_zero_iff`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.adjEntry_nonneg_iff`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.adjEntry_lt_zero_iff`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.abs_adjEntry`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.abs_adjEntry_le_one`, `PaperLib.OpinionDynamics.SignedOpinionNetwork.ofGraphs_adjEntry_eq_sub`: sign, symmetry, absolute-value, and constructor characterizations of signed adjacency entries.
- `PaperLib.OpinionDynamics.hkStep_eq_hkStepAlt`, `PaperLib.OpinionDynamics.hkStep_eq_hkStepAlt_of_pos`: algebraic equivalence of the direct-average and incremental Hegselmann--Krause updates.
- `PaperLib.OpinionDynamics.abs_scaledForce_le`: uniform confidence bound `|scaledForce G c x i j| ≤ c` whenever `|x j - x i| ≤ c`.
- `PaperLib.OpinionDynamics.one_le_repulsiveDenom`, `PaperLib.OpinionDynamics.repulsiveDenom_pos`, `PaperLib.OpinionDynamics.repulsiveTrajectory_eq_const_of_fixed`, `PaperLib.OpinionDynamics.repulsiveStep_eq_self_of_forall`, `PaperLib.OpinionDynamics.repulsiveStep_eq_hkStepAlt_of_repulsive_eq_bot`, `PaperLib.OpinionDynamics.abs_repulsiveStep_sub_le`: denominator positivity, fixed-point invariance, Hegselmann--Krause reduction, and single-step displacement bound.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Triangular Double Products and Sums over Order Intervals and Linear Orders

`PaperLib.Algebra.BigOperators.Triangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BigOperators/Triangular.lean) · 14 public theorems · 0 definitions · 299 lines

This module develops Fubini-type triangular index-interchange identities for finite double products and sums over locally finite preorders, natural-number ranges and half-open intervals, and finite subsets of linear orders, together with the trichotomy square decomposition into lower-triangular, diagonal, and upper-triangular factors. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Finset.prod_Icc_Icc_comm`, `PaperLib.Finset.sum_Icc_Icc_comm`: triangular interchange over `x ∈ Icc a b` and `y ∈ Icc x b` (`a ≤ x ≤ y ≤ b`).
- `PaperLib.Finset.prod_Ico_Icc_comm`, `PaperLib.Finset.sum_Ico_Icc_comm`: triangular interchange over `x ∈ Ico a b` and `y ∈ Ico x b` (`a ≤ x ≤ y < b`).
- `PaperLib.Finset.prod_Ioc_Ioc_comm`, `PaperLib.Finset.sum_Ioc_Ioc_comm`: triangular interchange over `x ∈ Ioc a b` and `y ∈ Icc x b` (`a < x ≤ y ≤ b`).
- `PaperLib.Finset.prod_Icc_Ioc_comm`, `PaperLib.Finset.sum_Icc_Ioc_comm`: strict triangular interchange over `x ∈ Icc a b` and `y ∈ Ioc x b` (`a ≤ x < y ≤ b`).
- `PaperLib.Finset.prod_Ico_Ioo_comm`, `PaperLib.Finset.sum_Ico_Ioo_comm`: strict triangular interchange over `x ∈ Ico a b` and `y ∈ Ioo x b` (`a ≤ x < y < b`).
- `PaperLib.Finset.prod_Ioo_Ioo_comm`, `PaperLib.Finset.sum_Ioo_Ioo_comm`: strict open triangular interchange over `x ∈ Ioo a b` and `y ∈ Ioo x b` (`a < x < y < b`).
- `PaperLib.Finset.prod_range_prod_range_succ_comm`, `PaperLib.Finset.sum_range_sum_range_succ_comm`: natural-number triangular interchange between `k ∈ range n, j ∈ range (k + 1)` and `j ∈ range n, k ∈ Ico j n`.
- `PaperLib.Finset.prod_range_prod_range_comm`, `PaperLib.Finset.sum_range_sum_range_comm`: strict natural-number triangular interchange between `k ∈ range n, j ∈ range k` and `j ∈ range n, k ∈ Ico (j + 1) n`.
- `PaperLib.Finset.prod_Ico_Ico_comm`, `PaperLib.Finset.prod_Ico_Ico_comm'`: multiplicative companions to `Finset.sum_Ico_Ico_comm` and `Finset.sum_Ico_Ico_comm'` on `ℕ`.
- `PaperLib.Finset.prod_prod_eq_mul_diag_mul_lt`, `PaperLib.Finset.sum_sum_eq_add_diag_add_lt`: trichotomy decomposition of a double product or sum over `s × s` in a linear order into `j < i`, diagonal, and `i < j` parts.
- `PaperLib.Finset.prod_filter_lt_comm`, `PaperLib.Finset.sum_filter_lt_comm`: reindexing between lower-triangular (`j < i`) and upper-triangular (`i < j`) filtered double products and sums.
- `PaperLib.Finset.prod_erase_eq_prod_lt_mul_swap`, `PaperLib.Finset.sum_erase_eq_sum_lt_add_swap`: folding an off-diagonal product or sum over `j ∈ s.erase i` onto strict upper-triangular pairs `i < j`.
- `PaperLib.Finset.prod_prod_of_symm`, `PaperLib.Finset.sum_sum_of_symm`: reduction of a symmetric double product or sum on a linear order to the diagonal and twice the strict upper triangle.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*


### Weierstrass Product Inequalities and Equality Rigidity

`PaperLib.Algebra.BigOperators.Weierstrass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/BigOperators/Weierstrass.lean) · 31 public theorems · 0 definitions · 565 lines

This module develops division-free additive (Bernoulli) and subtractive Weierstrass finite product inequalities in unit (`1 ± a i`) and scaled (`t ± a i`) form, their single-support equality rigidity criteria over strict ordered commutative semirings and strict linearly ordered commutative rings, complementary multiplicative upper bounds, addition-only natural-number specializations, and concrete `[Nontrivial]` integer witnesses.

**Main declarations**

- `Finset.subsingleton_pos_iff_forall_ne_eq_zero`: equivalence between subsingleton positive support `{i ∈ s | 0 < a i}` and pairwise vanishing `a i = 0 ∨ a j = 0` for nonnegative `a`.
- `Finset.prod_add_eq_pow_add_pow_mul_sum_of_forall_ne`, `Finset.prod_add_eq_pow_add_pow_mul_sum_of_subsingleton`, `Finset.prod_one_add_eq_one_add_sum_of_subsingleton`, `Finset.prod_sub_eq_pow_sub_pow_mul_sum_of_forall_ne`, `Finset.prod_sub_eq_pow_sub_pow_mul_sum_of_subsingleton`, `Finset.prod_one_sub_eq_one_sub_sum_of_subsingleton`: unconditional linearization of `∏ i ∈ s, (t ± a i)` and `∏ i ∈ s, (1 ± a i)` when at most one summand is nonzero or positive.
- `Finset.pow_add_pow_mul_sum_le_prod_add`, `Finset.one_add_sum_le_prod_one_add`, `Finset.pow_add_pow_mul_sum_lt_prod_add_of_pos`, `Finset.one_add_sum_lt_prod_one_add_of_pos`: non-strict and strict additive Bernoulli–Weierstrass finite product lower bounds.
- `Finset.prod_add_eq_pow_add_pow_mul_sum_iff`, `Finset.prod_add_eq_pow_add_pow_mul_sum_iff_subsingleton`, `Finset.prod_one_add_eq_one_add_sum_iff`, `Finset.prod_one_add_eq_one_add_sum_iff_subsingleton`: equality rigidity for scaled (`0 < t`) and unit additive finite products over a strict ordered commutative semiring.
- `Finset.pow_sub_pow_mul_sum_le_prod_sub`, `Finset.one_sub_sum_le_prod_one_sub`, `Finset.pow_sub_pow_mul_sum_lt_prod_sub_of_pos`, `Finset.one_sub_sum_lt_prod_one_sub_of_pos`: non-strict and strict subtractive Weierstrass finite product lower bounds.
- `Finset.prod_sub_eq_pow_sub_pow_mul_sum_iff`, `Finset.prod_sub_eq_pow_sub_pow_mul_sum_iff_subsingleton`, `Finset.prod_one_sub_eq_one_sub_sum_iff`, `Finset.prod_one_sub_eq_one_sub_sum_iff_subsingleton`: unconditional equality rigidity for scaled (`0 ≤ a i ≤ t`) and unit (`0 ≤ a i ≤ 1`) subtractive Weierstrass products.
- `Finset.one_add_sum_mul_prod_one_sub_le_one`, `Finset.one_sub_sum_mul_prod_one_add_le_one`: division-free complementary Weierstrass upper bounds over an ordered commutative ring.
- `Finset.pow_le_prod_sub_add_pow_mul_sum_nat`, `Finset.prod_sub_add_pow_mul_sum_eq_pow_nat_iff`: addition-only `ℕ` specialization and rigidity.
- `Finset.prod_add_eq_zero_threshold_witness`, `Finset.prod_sub_eq_int_pos_witness`, `Finset.pow_sub_lt_prod_sub_le_sum_int_witness`, `Finset.pow_sub_lt_prod_sub_gt_sum_int_witness`: `[Nontrivial]` integer witnesses on `Fin 2 → ℤ` and `Fin 3 → ℤ`.

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Klamkin & Newman 1970](https://doi.org/10.1080/0025570x.1970.11976027), *Extensions of the Weierstrass Product Inequalities*


