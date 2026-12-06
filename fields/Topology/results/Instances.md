# Instances

Area `PaperLib.Topology.Instances` of DeepMind's PaperLib: 10 modules, 667 public theorems, 91 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AddCircle` | 61 | Torsion Subgroups, Minimal Rotations, Endomorphisms, and Torus Automorphisms on `AddCircle` |
| `ArithmeticTopology` | 144 | Arithmetic Topologies on the Positive Integers: Golomb, Kirch, and Macías Spaces |
| `BrouwerCantor` | 18 | Brouwer's Topological Characterization of the Cantor Space |
| `CantorSpace` | 86 | Shift Dynamics, Tail Equivalence, Coordinate Flips, and the Dyadic Odometer on Sequence Spaces |
| `ExtendedNumber` | 66 | Extended Number Systems: Compactification, Birational Order Homeomorphism, and Regularization |
| `Matrix` | 59 | Algebraic Loci, Nilpotent Cones, Generic Invertibility, and Infinitesimal Extensions |
| `NonzeroIntTopology` | 109 | Arithmetic Topologies on the Nonzero Integers: The Golomb and Kirch Spaces |
| `PuncturedCantor` | 61 | Locally Compact Stone Spaces and the Punctured Cantor Space |
| `Real` | 29 | Closed Additive Subgroups, Bloch--Floquet Factorization, Dyadic Approximation, and Irrationals |
| `SequenceMetric` | 34 | Reciprocal First-Difference Ultrametric and Cylinder Diameters on Sequence Spaces |

### Torsion Subgroups, Minimal Rotations, Endomorphisms, and Torus Automorphisms on `AddCircle`

`PaperLib.Topology.Instances.AddCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/AddCircle.lean) · 61 public theorems · 8 definitions · 931 lines

For a real period `p : ℝ`, `AddCircle p = ℝ ⧸ ℤ ∙ p` is the additive circle of circumference `p`, and for a finite index type `d`, `UnitAddTorus d = (d → UnitAddCircle)` is the `d`-dimensional unit additive torus `(ℝ / ℤ)^d`. Extending `Mathlib.Topology.Instances.AddCircle.*` and `TauCeti.Topology.Instances.AddCircle.*`, this module establishes four foundational results:

1. **Torsion classification and density**: `AddCircle.zmodAddMonoidHom p N : ZMod N →+ AddCircle p` embeds `ℤ/Nℤ` (`N ≠ 0`) via `(j mod N) ↦ [j * p / N]_p` (agreeing with `ZMod.toAddCircle` at `p = 1`). For `p > 0`, it is continuous and injective onto `AddCircle.torsionAddSubgroup p N`, inducing `AddCircle.zmodAddEquivTorsion p N` of cardinality `N`. Pushing forward `TauCeti.dense_iUnion_range_dyadicPoint` proves density of dyadic and full torsion.
2. **Minimal rotations**: `AddCircle.minimal_rotation_tfae` equates infinite additive order, two-sided cyclic orbit density, forward semi-orbit density, and closed `+ α`-invariant subset minimality on `AddCircle p` (`p > 0`), with irrational (`√2`) and rational (`1 / 2`) witnesses.
3. **Continuous endomorphisms and loop descent**: for `p > 0`, integer scalar multiplications identify `ℤ ≃+ (AddCircle p →ₜ+ AddCircle p)` (`AddCircle.intAddEquivContinuousEnd`), and the closed quotient winding map `AddCircle.ofUnitInterval p` induces the loop equivalence `AddCircle.continuousMapEquivLoop p X` with `{f : C(unitInterval, X) // f 0 = f 1}`.
4. **Faithful unimodular torus automorphisms**: `ContinuousAddEquiv.instGroup` equips `M ≃ₜ+ M` with its composition group structure, and `UnitAddTorus.glContinuousAddAutHom d` embeds `Matrix.GeneralLinearGroup d ℤ` faithfully into `UnitAddTorus d ≃ₜ+ UnitAddTorus d`.

**Main declarations**

- `AddCircle.zmodAddMonoidHom`, `AddCircle.torsionAddSubgroup`, `AddCircle.zmodAddEquivTorsion`, `AddCircle.natCard_torsionAddSubgroup`, `AddCircle.dense_dyadicTorsion`, `AddCircle.dense_torsion`
- `AddCircle.minimal_rotation_tfae`, `AddCircle.zsmulContinuousAddMonoidHom`, `AddCircle.intAddEquivContinuousEnd`, `AddCircle.continuousMapEquivLoop`
- `ContinuousAddEquiv.instGroup`, `UnitAddTorus.glContinuousAddEquiv`, `UnitAddTorus.glContinuousAddAutHom`, `UnitAddTorus.glContinuousAddEquiv_injective`

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Arithmetic Topologies on the Positive Integers: Golomb, Kirch, and Macías Spaces

`PaperLib.Topology.Instances.ArithmeticTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/ArithmeticTopology.lean) · 144 public theorems · 27 definitions · 1,427 lines

This module develops the canonical arithmetic topologies on the positive integers `ℕ+`: the **Golomb space** (Brown 1953; Golomb 1959), the **Kirch space** (Kirch 1969), and the **Macías space** (Macías 2024), together with the algebra of positive-integer arithmetic progressions, topological bases and subbases, separation and strictness of the topology inclusions $\tau_K \subsetneq \tau_G$ and $\tau_M \subsetneq \tau_G$, Dirichlet density of the primes, closures in the Kirch and Macías topologies, and superconnectedness / connectedness:

1. **Arithmetic progressions in `ℕ+`**: `PNat.arithProg a b`, its congruence and divisibility characterizations, preservation of coprimality, containment under divisibility, least-common-multiple intersection refinement preserving both coprimality and squarefreeness, finite prime-factor intersection for squarefree steps, and the Bézout intersection criterion `PNat.arithProg_inter_nonempty_of_gcd_dvd`.
2. **The Golomb space `GolombSpace`**: the positive integers equipped with the topology generated by coprime arithmetic progressions `GolombSpace.golombBasis`, proven to be a topological basis making `GolombSpace` a countable, infinite, nontrivial, Hausdorff (`T2Space`), superconnected, and connected (`ConnectedSpace`) space in which the prime numbers are dense (via Dirichlet's theorem `Nat.forall_exists_prime_gt_and_modEq`).
3. **The Kirch space `KirchSpace`**: the positive integers equipped with the strictly coarser topology generated by coprime squarefree-step arithmetic progressions `KirchSpace.kirchBasis` and equivalently by the prime-step subbase `KirchSpace.kirchSubbase`, together with the continuous bijection `GolombSpace.toKirchSpace`, the strictness witnesses `KirchSpace.not_isOpen_arithProg_one_four` and `KirchSpace.not_continuous_toGolombSpace`, Hausdorff separation (`T2Space`), and density of the prime numbers.
4. **Closure of arithmetic progressions in `KirchSpace` and superconnectedness**: exact characterization `KirchSpace.mem_closure_arithProg_iff` (valid for arbitrary `a b : ℕ+`), its integer-divisibility and prime-factor intersection forms, superconnectedness `KirchSpace.inter_closure_nonempty_of_isOpen`, and `ConnectedSpace KirchSpace`.
5. **The Macías space `MaciasSpace`**: the positive integers equipped with the topology generated by the coprime cylinders `MaciasSpace.sigma n := {m | Nat.Coprime n m}`, shown to form a basis making `MaciasSpace` a connected, non-$T_0$ topological commutative monoid strictly coarser than `GolombSpace`, with exact singleton closure and prime-subset density characterizations.

**Main declarations**

- `PNat.arithProg`, `PNat.arithProg_def`, `PNat.mem_arithProg_iff`, `PNat.self_mem_arithProg`, `PNat.arithProg_nonempty`, `PNat.arithProg_one_one`, `PNat.mem_arithProg_iff_le_and_modEq`, `PNat.mem_arithProg_iff_le_and_dvd`, `PNat.coprime_of_mem_arithProg`, `PNat.arithProg_subset_arithProg_of_mem_of_dvd`, `PNat.arithProg_lcm_subset_inter`, `PNat.arithProg_eq_biInter_primeFactors_of_squarefree`, `PNat.arithProg_inter_nonempty_of_gcd_dvd`.
- `GolombSpace`, `GolombSpace.equivPNat`, `GolombSpace.ofNat`, `GolombSpace.natVal`, `GolombSpace.natVal_pos`, `GolombSpace.natVal_injective`, `GolombSpace.arithProg`, `GolombSpace.golombBasis`, `GolombSpace.isTopologicalBasis_golombBasis`, `GolombSpace.isOpen_arithProg`, `GolombSpace.exists_coprime_arithProg_subset`, `GolombSpace.dense_primes`, `GolombSpace.exists_prime_mem_of_isOpen`, `GolombSpace.mem_closure_arithProg_of_dvd`, `GolombSpace.inter_closure_nonempty_of_isOpen`, `GolombSpace.isOpen_arithProg_one_four`.
- `KirchSpace`, `KirchSpace.equivPNat`, `KirchSpace.ofNat`, `KirchSpace.natVal`, `KirchSpace.natVal_pos`, `KirchSpace.natVal_injective`, `KirchSpace.toGolombSpace`, `GolombSpace.toKirchSpace`, `KirchSpace.arithProg`, `KirchSpace.kirchBasis`, `KirchSpace.kirchSubbase`, `KirchSpace.isTopologicalBasis_kirchBasis`, `KirchSpace.eq_generateFrom_kirchSubbase`, `KirchSpace.isOpen_arithProg`, `KirchSpace.exists_squarefree_coprime_arithProg_subset`, `GolombSpace.continuous_toKirchSpace`, `KirchSpace.not_isOpen_arithProg_one_four`, `KirchSpace.not_continuous_toGolombSpace`, `KirchSpace.dense_primes`, `KirchSpace.exists_prime_mem_of_isOpen`.
- `KirchSpace.mem_closure_arithProg_iff`, `KirchSpace.mem_closure_arithProg_iff_int_dvd`, `KirchSpace.closure_arithProg_eq`, `KirchSpace.closure_arithProg_eq_biInter_primeFactors`, `KirchSpace.mem_closure_arithProg_of_dvd`, `KirchSpace.inter_closure_nonempty_of_isOpen`.
- `MaciasSpace`, `MaciasSpace.equivPNat`, `MaciasSpace.ofNat`, `MaciasSpace.natVal`, `MaciasSpace.natVal_pos`, `MaciasSpace.natVal_injective`, `MaciasSpace.toGolombSpace`, `GolombSpace.toMaciasSpace`, `MaciasSpace.toKirchSpace`, `KirchSpace.toMaciasSpace`, `MaciasSpace.arithProg`, `MaciasSpace.sigma`, `MaciasSpace.maciasBasis`, `MaciasSpace.sigma_one`, `MaciasSpace.sigma_mul`, `MaciasSpace.sigma_eq_biInter_primeFactors`, `MaciasSpace.sigma_eq_biUnion_arithProg`, `MaciasSpace.sigma_infinite`, `MaciasSpace.isTopologicalBasis_maciasBasis`, `MaciasSpace.isOpen_sigma`, `MaciasSpace.exists_sigma_subset`, `GolombSpace.continuous_toMaciasSpace`, `MaciasSpace.not_isOpen_arithProg_one_three`, `MaciasSpace.not_continuous_toGolombSpace`, `MaciasSpace.not_t0Space`, `MaciasSpace.mem_closure_singleton_iff`, `MaciasSpace.closure_singleton_mul`, `MaciasSpace.inter_closure_nonempty_of_isOpen`, `MaciasSpace.dense_iff_infinite_of_subset_prime`, `MaciasSpace.dense_primes`, `MaciasSpace.exists_prime_mem_of_isOpen`, `MaciasSpace.dense_arithProg_of_coprime`.

**Sources**: [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; Engelking 1989, *General Topology*; [Golomb 1959](https://doi.org/10.1080/00029890.1959.11989385), *A Connected Topology for the Integers*; [Kirch 1969](https://doi.org/10.1080/00029890.1969.12000163), *A Countable, Connected, Locally Connected Hausdorff Space*; [Szczuka 2010](https://doi.org/10.1515/dema-2010-0416), *The connectedness of arithmetic progressions in Furstenberg's, Golomb's, and Kirch's topologies*


### Brouwer's Topological Characterization of the Cantor Space

`PaperLib.Topology.Instances.BrouwerCantor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/BrouwerCantor.lean) · 18 public theorems · 2 definitions · 541 lines

This module proves Brouwer's topological characterization of the Cantor space (1910): every nonempty, compact, Hausdorff, second-countable (equivalently, compact metrizable), totally disconnected (equivalently, zero-dimensional) topological space without isolated points is homeomorphic to `ℕ → Bool` and to the ternary Cantor set `cantorSet`.

**Main declarations**

- `TopologicalSpace.countable_clopens_of_compact_secondCountable`
- `TopologicalSpace.not_isOpen_singleton_pi`
- `TopologicalSpace.not_isOpen_singleton_nat_bool`
- `TopologicalSpace.not_isOpen_singleton_cantorSet`
- `TopologicalSpace.nonempty_homeomorph_nat_bool_of_no_isolated`
- `TopologicalSpace.nonempty_homeomorph_nat_bool_of_metrizable_no_isolated`
- `TopologicalSpace.nonempty_homeomorph_cantorSet_of_no_isolated`
- `TopologicalSpace.nonempty_homeomorph_cantorSet_of_metrizable_no_isolated`
- `TopologicalSpace.nonempty_homeomorph_nat_bool_iff`
- `TopologicalSpace.nonempty_homeomorph_nat_bool_iff_zeroDimensional`
- `TopologicalSpace.nonempty_homeomorph_nat_bool_iff_metrizable`
- `TopologicalSpace.nonempty_homeomorph_cantorSet_iff`
- `TopologicalSpace.nonempty_homeomorph_cantorSet_iff_metrizable`
- `TopologicalSpace.nonempty_homeomorph_pi_nat_fin_three_nat_bool`
- `TopologicalSpace.nonempty_homeomorph_pi_nat_fin_three_cantorSet`
- `TopologicalSpace.not_nonempty_homeomorph_bool_nat_bool`
- `TopologicalSpace.not_isOpen_singleton_Icc_zero_one`
- `TopologicalSpace.not_nonempty_homeomorph_Icc_zero_one_nat_bool`

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Brouwer 1909](https://openalex.org/W2986365208), *On the structure of perfect sets of points*


### Shift Dynamics, Tail Equivalence, Coordinate Flips, and the Dyadic Odometer on Sequence Spaces

`PaperLib.Topology.Instances.CantorSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/CantorSpace.lean) · 86 public theorems · 12 definitions · 959 lines

This module extends `TauCeti.Topology.Instances.CantorSpace` and `Mathlib.Topology.Instances.CantorSet` with the topological dynamics of the one-sided shift, tail equivalence $E_0$, the Boolean group of finite-support coordinate flips, the dyadic carry odometer on $\{0, 1\}^{\mathbb{N}}$, and ternary word cylinders of the middle-third Cantor set:

1. **Head--tail splitting, one-sided shift, and tail equivalence**: `PiNat.shift`, `PiNat.headTail`, `PiNat.headTailHomeomorph`, `PiNat.TailEquiv`, shift-cylinder identities, unconditional continuity, surjectivity, openness, and quotient-map properties of `shift` (plus closedness over compact Hausdorff alphabets), and density of `PiNat.shiftPeriodicSet`.
2. **Tail equivalence $E_0$ and finite-support coordinate flips**: equivalence, equal-length prefix invariance, shift invariance, and orbit density of `PiNat.TailEquiv`, together with the involutive homeomorphisms `PiNat.flipSet S` on `ℕ → Bool`, their `symmDiff` group law, singleton agreement with `PiNat.flipAt`, and exact flip-orbit characterization of `TailEquiv`.
3. **Dyadic carry odometer and binary-prefix minimality**: the homeomorphism `PiNat.odometer` on `ℕ → Bool` with explicit conjugation inverse, carry action on $1^k 0 \frown x$, fixed-point freeness, modulo-$2^n$ progression of `PiNat.binaryPrefixVal`, cylinder visits within $2^{|w|}$ steps, and density of forward (`ℕ`) and two-sided (`ℤ`) orbits.
4. **Ternary Cantor word cylinders**: preimages `cantorWordCylinder` in `cantorSet`, clopenness, binary partition, extreme endpoints `cantorWordLeftEndpoint` and `cantorWordRightEndpoint`, exact $3^{-|w|}$ span, and closed-interval order bounds.

**Main declarations**

- `PiNat.shift`, `PiNat.shift_def`, `PiNat.shift_apply`, `PiNat.headTail`, `PiNat.headTail_def`, `PiNat.headTail_zero`, `PiNat.headTail_succ`, `PiNat.headTail_eq_prependWord`, `PiNat.shift_headTail`, `PiNat.headTail_zero_shift`, `PiNat.TailEquiv`, `PiNat.tailEquiv_def`, `PiNat.tailEquiv_iff`, `PiNat.tailEquiv_iff_eventuallyEq`, `PiNat.tailEquivSetoid`, `PiNat.tailEquivSetoid_eq_germSetoid`, `PiNat.tailEquivSetoid_bool_eq_eZero`, `PiNat.tailEquiv_bool_iff_eZero`.
- `PiNat.headTailHomeomorph`, `PiNat.headTailHomeomorph_apply`, `PiNat.headTailHomeomorph_symm_apply`, `PiNat.shift_iterate_apply`, `PiNat.shift_prependWord_singleton`, `PiNat.shift_iterate_prependWord`, `PiNat.image_shift_wordCylinder_cons`, `PiNat.preimage_shift_wordCylinder`, `PiNat.continuous_shift`, `PiNat.shift_surjective`, `PiNat.isOpenMap_shift`, `PiNat.isQuotientMap_shift`, `PiNat.isClosedMap_shift`, `PiNat.shift_iterate_eq_self_iff`, `PiNat.shiftPeriodicSet`, `PiNat.mem_shiftPeriodicSet_iff`, `PiNat.dense_shiftPeriodicSet`, `PiNat.exists_mem_shiftPeriodicSet_bool`, `PiNat.exists_notMem_shiftPeriodicSet_bool`.
- `PiNat.tailEquiv_refl`, `PiNat.TailEquiv.symm`, `PiNat.TailEquiv.trans`, `PiNat.equivalence_tailEquiv`, `PiNat.tailEquiv_prependWord_of_length_eq`, `PiNat.tailEquiv_shift_iff`, `PiNat.dense_tailEquivClass`, `PiNat.flipSet`, `PiNat.flipSet_def`, `PiNat.flipSet_apply_of_mem`, `PiNat.flipSet_apply_of_notMem`, `PiNat.symm_flipSet`, `PiNat.flipSet_flipSet`, `PiNat.flipSet_involutive`, `PiNat.flipSet_empty`, `PiNat.flipSet_singleton`, `PiNat.flipSet_apply_flipSet`, `PiNat.flipSet_trans`, `PiNat.tailEquiv_bool_iff_exists_flipSet`, `PiNat.exists_tailEquiv_and_ne_bool`, `PiNat.exists_not_tailEquiv_bool`.
- `PiNat.odometer`, `PiNat.odometer_def`, `PiNat.odometer_symm_apply`, `PiNat.odometer_all_true`, `PiNat.odometer_apply_of_lt_find`, `PiNat.odometer_apply_find`, `PiNat.odometer_apply_of_find_lt`, `PiNat.odometer_prependWord_replicate_true_false`, `PiNat.odometer_ne_self`, `PiNat.binaryPrefixVal`, `PiNat.binaryPrefixVal_def`, `PiNat.binaryPrefixVal_zero`, `PiNat.binaryPrefixVal_succ`, `PiNat.binaryPrefixVal_lt`, `PiNat.binaryPrefixVal_eq_iff`, `PiNat.binaryPrefixVal_odometer_mod`, `PiNat.binaryPrefixVal_odometer_iterate_mod`, `PiNat.exists_lt_two_pow_odometer_iterate_mem_wordCylinder`, `PiNat.dense_range_odometer_iterate`, `PiNat.dense_range_odometer_zpow`.
- `cantorWordCylinder`, `cantorWordCylinder_def`, `mem_cantorWordCylinder_iff`, `cantorWordCylinder_nonempty`, `isClopen_cantorWordCylinder`, `disjoint_cantorWordCylinder_append_false_true`, `cantorWordCylinder_append_false_union_true`, `cantorWordLeftEndpoint`, `cantorWordLeftEndpoint_def`, `cantorWordRightEndpoint`, `cantorWordRightEndpoint_def`, `cantorWordLeftEndpoint_mem_cantorWordCylinder`, `cantorWordRightEndpoint_mem_cantorWordCylinder`, `coe_cantorWordRightEndpoint_sub_leftEndpoint`, `coe_cantorWordRightEndpoint_sub_leftEndpoint_zpow`, `coe_mem_Icc_endpoints_of_mem_cantorWordCylinder`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Extended Number Systems: Compactification, Birational Order Homeomorphism, and Regularization

`PaperLib.Topology.Instances.ExtendedNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/ExtendedNumber.lean) · 66 public theorems · 7 definitions · 887 lines

This module develops topological, order-theoretic, and variational regularity properties of the extended natural numbers `ℕ∞`, the extended real line `EReal`, and the extended nonnegative real half-line `ℝ≥0∞` in their canonical order topologies:

1. **Alexandroff compactification, Cantor–Bendixson derived set, and clopen algebra of `ℕ∞`**: the explicit homeomorphism `ENat.homeomorphOnePointNat : ℕ∞ ≃ₜ OnePoint ℕ` sending `(n : ℕ) ↦ (n : OnePoint ℕ)` and `⊤ ↦ ∞`, `TotallySeparatedSpace` and `PolishSpace` instances on `ℕ∞` (complementing Mathlib's `CompactSpace` and `T2Space` instances), characterization of open singletons (`ENat.isOpen_singleton_iff`), accumulation points (`ENat.accPt_principal_iff`), the Cantor–Bendixson derived-set dichotomy (`ENat.derivedSet_eq_singleton_top_iff`, `ENat.derivedSet_eq_empty_iff`, `ENat.derivedSet_dichotomy`, `ENat.derivedSet_univ`, `ENat.derivedSet_derivedSet_univ`), and the finite–cofinite characterization of the clopen algebra (`ENat.isClopen_iff`).
2. **Odd birational order homeomorphism `EReal ≃ₜ Set.Icc (-1 : ℝ) 1`**: explicit forward and inverse maps `EReal.birationalToIcc` (`x ↦ x / (1 + |x|)` on `ℝ`, `⊥ ↦ -1`, `⊤ ↦ 1`) and `EReal.birationalOfIcc` (`y ↦ y / (1 - |y|)` on `(-1, 1)`, `-1 ↦ ⊥`, `1 ↦ ⊤`), bundled as `EReal.birationalOrderIsoIcc` and `EReal.birationalHomeomorphIcc`, with `PolishSpace EReal`, oddness (`EReal.birationalHomeomorphIcc_neg`), and exact image of `[0, ∞]` (`EReal.image_coe_birationalHomeomorphIcc_Ici_zero`, `EReal.image_coe_birationalHomeomorphIcc_range_ennreal`).
3. **Filter-free extended limit inequalities and Hausdorff–Baier infimal Lipschitz envelopes**: finite-sum `limsup` subadditivity `ENNReal.limsup_finset_sum_le` along arbitrary filters (without `CountableInterFilter`, extending `ENNReal.limsup_add_le'`) with strict-inequality witness `ENNReal.limsup_add_lt_add_limsup_even_odd`; finite-sum `liminf` superadditivity and guarded finite-sum `limsup` subadditivity on `EReal` (`EReal.sum_liminf_le_liminf_sum`, `EReal.limsup_finset_sum_le`); and the infimal `k`-Lipschitz envelope `ENNReal.infLipschitzEnvelope` on any `[PseudoEMetricSpace X]`, establishing monotonicity, Lipschitz subadditivity (`ENNReal.infLipschitzEnvelope_le_add_edist`), lower semicontinuity (`ENNReal.lowerSemicontinuous_infLipschitzEnvelope`), the Hausdorff–Baier characterization `ENNReal.lowerSemicontinuous_iff_iSup_infLipschitzEnvelope`, and contrasting open vs. closed half-line indicator witnesses on `ℝ` (`ENNReal.lowerSemicontinuous_indicator_Ioi_zero`, `ENNReal.not_lowerSemicontinuous_indicator_Ici_zero`).

**Main declarations**

- `ENat.equivOnePointNat`, `ENat.homeomorphOnePointNat`: explicit equivalence and homeomorphism `ℕ∞ ≃ₜ OnePoint ℕ` with the Alexandroff one-point compactification of discrete `ℕ`.
- `ENat.instTotallySeparatedSpace`, `ENat.instPolishSpace`: `TotallySeparatedSpace ℕ∞` (hence `TotallyDisconnectedSpace ℕ∞`) and `PolishSpace ℕ∞`.
- `ENat.isOpen_singleton_iff`, `ENat.accPt_principal_iff`, `ENat.derivedSet_eq_singleton_top_iff`, `ENat.derivedSet_eq_empty_iff`, `ENat.derivedSet_dichotomy`, `ENat.derivedSet_univ`, `ENat.derivedSet_singleton_top`, `ENat.derivedSet_derivedSet_univ`: isolated points and Cantor–Bendixson derived sets in `ℕ∞`.
- `ENat.isClopen_iff`: finite–cofinite classification of clopen subsets of `ℕ∞`.
- `EReal.birationalToIcc`, `EReal.birationalOfIcc`, `EReal.birationalOrderIsoIcc`, `EReal.birationalHomeomorphIcc`, `EReal.polishSpace_ereal`: odd birational order isomorphism and homeomorphism `EReal ≃ₜ Set.Icc (-1 : ℝ) 1` and `PolishSpace EReal`.
- `EReal.birationalHomeomorphIcc_neg`, `EReal.image_coe_birationalHomeomorphIcc_Ici_zero`, `EReal.image_coe_birationalHomeomorphIcc_range_ennreal`: oddness and `[0, ∞] ↦ [0, 1]` image.
- `ENNReal.limsup_finset_sum_le`, `ENNReal.limsup_add_lt_add_limsup_even_odd`: filter-free finite-sum `limsup` subadditivity on `ℝ≥0∞` and alternating strict-inequality witness.
- `EReal.sum_liminf_le_liminf_sum`, `EReal.limsup_finset_sum_le`: finite-sum `liminf` superadditivity and guarded finite-sum `limsup` subadditivity on `EReal`.
- `ENNReal.infLipschitzEnvelope`, `ENNReal.infLipschitzEnvelope_le_add_edist`, `ENNReal.lowerSemicontinuous_infLipschitzEnvelope`, `ENNReal.lowerSemicontinuous_iff_iSup_infLipschitzEnvelope`: infimal `k`-Lipschitz envelope and Hausdorff–Baier characterization of lower semicontinuity on extended pseudometric spaces.
- `ENNReal.lowerSemicontinuous_indicator_Ioi_zero`, `ENNReal.infLipschitzEnvelope_indicator_Ici_zero`, `ENNReal.not_lowerSemicontinuous_indicator_Ici_zero`: half-line indicator witnesses on `ℝ`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*


### Algebraic Loci, Nilpotent Cones, Generic Invertibility, and Infinitesimal Extensions

`PaperLib.Topology.Instances.Matrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/Matrix.lean) · 59 public theorems · 2 definitions · 827 lines

This module extends `Mathlib.Topology.Instances.Matrix`, `Mathlib.Topology.Instances.TrivSqZeroExt`, and `TauCeti.Topology.Instances.Matrix` with four structural results in entrywise matrix topology and infinitesimal ring extensions:

1. **Closedness of classical algebraic loci in `Matrix n n R`**:
- The diagonal map `Matrix.diagonal : (n → R) → Matrix n n R` is a topological embedding over any topological space `R` with zero (`Matrix.isEmbedding_diagonal`), and a closed embedding with image `{A | ∀ i j, i ≠ j → A i j = 0}` when `R` is Hausdorff (`Matrix.range_diagonal_eq`, `Matrix.isClosed_offDiag_zero`, `Matrix.isClosedEmbedding_diagonal`).
- Over Hausdorff spaces, the symmetric (`Matrix.isClosed_isSymm`), skew-symmetric (`Matrix.isClosed_transpose_eq_neg`), Hermitian (`Matrix.isClosed_isHermitian`), and skew-Hermitian (`Matrix.isClosed_conjTranspose_eq_neg`) loci are closed.
- For finite `n` and Hausdorff topological semiring `R`, centralizers (`Matrix.isClosed_centralizer`), idempotents (`Matrix.isClosed_isIdempotentElem`), involutions (`Matrix.isClosed_sq_eq_one`), and `k`-nilpotent loci (`Matrix.isClosed_pow_eq_zero`) are closed.
2. **Nilpotent cone and idempotent trace/rank rigidity**:
- Over a reduced commutative ring (in particular any integral domain), `IsNilpotent A`, `A ^ Fintype.card n = 0`, `A.charpoly = X ^ Fintype.card n`, and vanishing of lower characteristic coefficients are equivalent (`Matrix.isNilpotent_tfae`), making the nilpotent cone closed over Hausdorff topological semirings (`Matrix.isClosed_isNilpotent`).
- Over any field `K`, an idempotent matrix satisfies `P.trace = (P.rank : K)` (`Matrix.IsIdempotentElem.trace_eq_rank`). When `K` is a `T₁` topological field with continuous addition, `P ↦ P.val.trace` is locally constant on `{P // IsIdempotentElem P}` (`Matrix.isLocallyConstant_idempotent_trace`), and when `[CharZero K]` also holds, `P ↦ P.val.rank` is locally constant (`Matrix.isLocallyConstant_idempotent_rank`), hence constant on connected components and along continuous paths, illustrated on `Matrix (Fin 2) (Fin 2) ℝ` (`Matrix.shearIdempotent`, `Matrix.exists_idempotent_fin_two_real_ranks_zero_one_two`).
3. **Generic scalar-shift invertibility, density of `GL_n(K)`, and `T₁` sharpness**:
- Over an integral domain, `{t | (A + t • 1).det = 0}` is finite of cardinality at most `Fintype.card n` (`Matrix.finite_det_add_smul_one_eq_zero`, `Matrix.ncard_det_add_smul_one_eq_zero_le`).
- Over a `T₁` topological field, `A + t • 1` is eventually invertible on `𝓝[≠] 0` (`Matrix.eventually_nhdsWithin_isUnit_add_smul_one`), and when `0` is non-isolated in a `T₁` topological ring field (`Matrix.nhdsWithin_zero_neBot_iff`), invertible matrices are dense (`Matrix.dense_isUnit`, `Matrix.dense_det_ne_zero`) and open-and-dense when `[IsOpenUnits K]` (`Matrix.isOpen_and_dense_isUnit`, `Matrix.isOpen_and_dense_det_ne_zero`).
- On `ZMod 2` equipped with the indiscrete topology `⊤`, ring operations are continuous and `0` is non-isolated, yet `det (diagonal ![0, 1] + t • 1) = 0` for every `t : ZMod 2` (`Matrix.not_eventually_nhdsWithin_top_isUnit_zmod_two`).
4. **Product homeomorphism and open units on `TrivSqZeroExt R M`**:
- Coordinate homeomorphism `TrivSqZeroExt.homeomorphProd : TrivSqZeroExt R M ≃ₜ R × M`.
- Explicit unit-group inverse formulas `TrivSqZeroExt.fst_coe_units_inv` and `TrivSqZeroExt.snd_coe_units_inv`.
- Open-units permanence instance `TrivSqZeroExt.instIsOpenUnits`.

**Main declarations**

- `Matrix.isEmbedding_diagonal`, `Matrix.range_diagonal_eq`, `Matrix.isClosed_offDiag_zero`, `Matrix.isClosedEmbedding_diagonal`
- `Matrix.isClosed_isSymm`, `Matrix.isClosed_transpose_eq_neg`, `Matrix.isClosed_isHermitian`, `Matrix.isClosed_conjTranspose_eq_neg`
- `Matrix.isClosed_centralizer`, `Matrix.isClosed_isIdempotentElem`, `Matrix.isClosed_sq_eq_one`, `Matrix.isClosed_pow_eq_zero`
- `Matrix.charpoly_eq_X_pow_iff_coeff_eq_zero`, `Matrix.isClosed_charpoly_eq_X_pow`, `Matrix.isNilpotent_tfae`, `Matrix.isNilpotent_iff_pow_card_eq_zero`, `Matrix.isNilpotent_iff_charpoly_eq_X_pow`, `Matrix.isNilpotent_iff_charpoly_coeff_eq_zero`, `Matrix.isClosed_isNilpotent`
- `Matrix.IsIdempotentElem.trace_eq_rank`, `Matrix.IsIdempotentElem.exists_le_card_trace_eq_natCast`, `Matrix.isLocallyConstant_idempotent_trace`, `Matrix.isLocallyConstant_idempotent_rank`, `Matrix.idempotent_trace_eq_of_connectedComponent_eq`, `Matrix.idempotent_rank_eq_of_connectedComponent_eq`, `Matrix.idempotent_trace_eq_of_joinedIn`, `Matrix.idempotent_rank_eq_of_joinedIn`
- `Matrix.shearIdempotent`, `Matrix.shearIdempotent_def`, `Matrix.shearIdempotent_apply`, `Matrix.continuous_shearIdempotent`, `Matrix.isIdempotentElem_shearIdempotent`, `Matrix.shearIdempotent_injective`, `Matrix.joinedIn_isIdempotentElem_shearIdempotent`, `Matrix.trace_shearIdempotent`, `Matrix.rank_shearIdempotent`, `Matrix.exists_idempotent_fin_two_real_ranks_zero_one_two`
- `Matrix.det_add_smul_one`, `Matrix.finite_det_add_smul_one_eq_zero`, `Matrix.ncard_det_add_smul_one_eq_zero_le`, `Matrix.eventually_nhdsWithin_det_add_smul_one_ne_zero`, `Matrix.setOf_det_ne_zero_eq_setOf_isUnit`, `Matrix.eventually_nhdsWithin_isUnit_add_smul_one`, `Matrix.nhdsWithin_zero_neBot_iff`, `Matrix.dense_det_ne_zero`, `Matrix.dense_isUnit`, `Matrix.isOpen_and_dense_isUnit`, `Matrix.isOpen_and_dense_det_ne_zero`
- `Matrix.isTopologicalRing_top_zmod_two`, `Matrix.nhdsWithin_neBot_top_zmod_two`, `Matrix.not_t1Space_top_zmod_two`, `Matrix.det_diagonal_zero_one_add_smul_one_zmod_two`, `Matrix.not_eventually_nhdsWithin_top_isUnit_zmod_two`
- `TrivSqZeroExt.homeomorphProd`, `TrivSqZeroExt.homeomorphProd_apply`, `TrivSqZeroExt.homeomorphProd_symm_apply`, `TrivSqZeroExt.fst_coe_units_inv`, `TrivSqZeroExt.snd_coe_units_inv`, `TrivSqZeroExt.fst_coe_units_inv_eq_ringInverse`, `TrivSqZeroExt.snd_coe_units_inv_eq_ringInverse`, `TrivSqZeroExt.instIsOpenUnits`, `TrivSqZeroExt.isOpen_isUnit_and_witness_real`

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Arithmetic Topologies on the Nonzero Integers: The Golomb and Kirch Spaces

`PaperLib.Topology.Instances.NonzeroIntTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/NonzeroIntTopology.lean) · 109 public theorems · 23 definitions · 1,307 lines

This module develops the two-sided arithmetic topologies on the nonzero integers $\mathbb{Z}^\bullet = \mathbb{Z} \setminus \{0\}$ extending the positive-integer **Golomb space** and **Kirch space** (`GolombSpace` and `KirchSpace` on `ℕ+`):

1. **Carriers and involutive negation (`Int.GolombSpace`, `Int.KirchSpace`)**: canonical wrappers over nonzero integers equipped with equivalences to `{z : ℤ // z ≠ 0}`, decidable equality, countability, infinitude, nontriviality, involutive negation `x ↦ -x` without fixed points, embeddings `ofPNat`, `ofGolombSpace`, and `ofKirchSpace` from positive integers, and mutually inverse bijections `toKirchSpace` and `toGolombSpace`.
2. **Two-sided arithmetic progressions, bases, and subbases**: progressions `arithProg a b = {x | b ∣ x.val - a}` on $\mathbb{Z}^\bullet$, the coprime progression basis `Int.GolombSpace.golombBasis`, the coprime squarefree-step basis `Int.KirchSpace.kirchBasis`, equivalence with the prime-step subbase `Int.KirchSpace.kirchSubbase`, openness of coprime (and prime-step) progressions, and arbitrarily large squarefree step refinement `Int.KirchSpace.exists_gt_squarefree_coprime_arithProg_subset`.
3. **Separation, strictness, negation homeomorphism, subspace induction, primes, closure, and superconnectedness**: Hausdorff separation (`T2Space`), strictness of the topology inclusion via `1 + 4ℤ`, the involutive negation self-homeomorphism `Int.KirchSpace.negHomeomorph`, subspace induction `Int.KirchSpace.isInducing_ofKirchSpace` (and `Int.GolombSpace.isInducing_ofGolombSpace`) identifying the positive-integer topologies with the subspace topologies on $\mathbb{Z}_{>0} \subset \mathbb{Z}^\bullet$, density of positive primes, the exact closure formula `Int.KirchSpace.mem_closure_arithProg_iff` for arbitrary nonzero step `b`, and superconnectedness and connectedness of both spaces under standard Lean axioms.

**Main declarations**

- `Int.GolombSpace`, `Int.GolombSpace.equivSubtype`, `Int.GolombSpace.ofInt`, `Int.GolombSpace.ofPNat`, `Int.GolombSpace.ofGolombSpace`, `Int.GolombSpace.natAbs`, `Int.GolombSpace.toKirchSpace`, `Int.GolombSpace.arithProg`, `Int.GolombSpace.golombBasis`, `Int.GolombSpace.isTopologicalBasis_golombBasis`, `Int.GolombSpace.isOpen_arithProg`, `Int.GolombSpace.continuous_toKirchSpace`, `Int.GolombSpace.isOpen_arithProg_one_four`, `Int.GolombSpace.negHomeomorph`, `Int.GolombSpace.isInducing_ofGolombSpace`, `Int.GolombSpace.dense_pos_primes`, `Int.GolombSpace.exists_prime_mem_of_isOpen`, `Int.GolombSpace.isSuperconnectedSpace`.
- `Int.KirchSpace`, `Int.KirchSpace.equivSubtype`, `Int.KirchSpace.ofInt`, `Int.KirchSpace.ofPNat`, `Int.KirchSpace.ofKirchSpace`, `Int.KirchSpace.natAbs`, `Int.KirchSpace.toGolombSpace`, `Int.KirchSpace.arithProg`, `Int.KirchSpace.kirchBasis`, `Int.KirchSpace.kirchSubbase`, `Int.KirchSpace.isTopologicalBasis_kirchBasis`, `Int.KirchSpace.eq_generateFrom_kirchSubbase`, `Int.KirchSpace.isOpen_arithProg`, `Int.KirchSpace.isOpen_arithProg_prime`, `Int.KirchSpace.exists_squarefree_coprime_arithProg_subset`, `Int.KirchSpace.exists_gt_squarefree_coprime_arithProg_subset`, `Int.KirchSpace.not_isOpen_arithProg_one_four`, `Int.KirchSpace.not_continuous_toGolombSpace`, `Int.KirchSpace.negHomeomorph`, `Int.KirchSpace.isInducing_ofKirchSpace`, `Int.KirchSpace.exists_prime_mem_of_isOpen`, `Int.KirchSpace.dense_pos_primes`, `Int.KirchSpace.mem_closure_arithProg_iff`, `Int.KirchSpace.closure_arithProg_eq`, `Int.KirchSpace.closure_arithProg_eq_biInter_primeFactors`, `Int.KirchSpace.isSuperconnectedSpace`.

**Sources**: [Steen & Seebach 1978](https://doi.org/10.1007/978-1-4612-6290-9), *Counterexamples in Topology*; Engelking 1989, *General Topology*; [Golomb 1959](https://doi.org/10.1080/00029890.1959.11989385), *A Connected Topology for the Integers*; [Kirch 1969](https://doi.org/10.1080/00029890.1969.12000163), *A Countable, Connected, Locally Connected Hausdorff Space*; [Banakh, Mioduszewski & Turek 2019](https://doi.org/10.14712/1213-7243.2015.269), *On continuous self-maps and homeomorphisms of the Golomb space*; [Banakh, Spirito & Turek 2021](https://doi.org/10.14712/1213-7243.2021.023), *The Golomb space is topologically rigid*


### Locally Compact Stone Spaces and the Punctured Cantor Space

`PaperLib.Topology.Instances.PuncturedCantor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/PuncturedCantor.lean) · 61 public theorems · 6 definitions · 809 lines

This module develops the topological dictionary between Boolean spaces (locally compact Stone spaces) and their generalized Boolean algebras `TopologicalSpace.CompactOpens X` of compact-open subsets, establishes the Stone-space permanence of the Alexandroff one-point compactification `OnePoint X` together with topological homogeneity of Cantor space, and proves the topological characterization of the punctured Cantor space (`cantorSet \ {0}` and `{x : ℕ → Bool // x ≠ fun _ ↦ false}`):

1. **Topological dictionary for Boolean spaces**: proves that a topological space `X` satisfies `IsBooleanSpace X` if and only if `X` is Hausdorff, locally compact, and totally disconnected (equivalently, zero-dimensional), and establishes for Boolean spaces:
- `SecondCountableTopology X ↔ Countable (CompactOpens X)`;
- `Nonempty X ↔ Nontrivial (CompactOpens X)`;
- `CompactSpace X ↔ ∃ T : CompactOpens X, ∀ K : CompactOpens X, K ≤ T` (equivalently `Nonempty (OrderTop (CompactOpens X))`);
- `IsAtom K ↔ ∃ x : X, IsOpen ({x} : Set X) ∧ (K : Set X) = {x}` and atomlessness of `CompactOpens X` if and only if `X` has no isolated points.
2. **Homogeneity of Cantor spaces and Stone structure of `OnePoint X`**: constructs involutive coordinatewise addition-modulo-2 homeomorphisms `TopologicalSpace.natBoolXorHomeomorph` on `ℕ → Bool`, deduces topological homogeneity of `ℕ → Bool` and `cantorSet` along with basepoint independence of punctured Cantor spaces, and shows that for any Boolean space `X` the family `TopologicalSpace.onePointClopenBasis X` of images and complements of `CompactOpens X` in `OnePoint X` is a clopen topological basis (countable whenever `X` is second-countable), while characterizing isolated points of `OnePoint X` in terms of isolated points and compactness of `X`.
3. **Topological characterization of the punctured Cantor space**: combines `OnePoint X`, Brouwer's theorem (`PaperLib.Topology.Instances.BrouwerCantor`), and homogeneity of `cantorSet` to prove that a topological space `X` is homeomorphic to `{x : cantorSet // x ≠ ⟨0, zero_mem_cantorSet⟩}` (equivalently `↥(cantorSet \ {0})` or `{x : ℕ → Bool // x ≠ fun _ ↦ false}`) if and only if `X` is Hausdorff, locally compact, second-countable, totally disconnected, nonempty, non-compact, and has no isolated points.
4. **Positive and separating witnesses**: proves that `ℕ × (ℕ → Bool)` (with discrete `ℕ`) is homeomorphic to the punctured Cantor space, whereas `cantorSet` (compact), `ℕ` (isolated points), and `ℝ` (connected and nontrivial) are not.

**Main declarations**

- `TopologicalSpace.zeroDimensionalSpace_of_isBooleanSpace`
- `TopologicalSpace.isBooleanSpace_of_totallyDisconnected`
- `TopologicalSpace.isBooleanSpace_iff_t2_locallyCompact_totallyDisconnected`
- `TopologicalSpace.isBooleanSpace_iff_t2_locallyCompact_zeroDimensional`
- `TopologicalSpace.countable_compactOpens_of_secondCountable`
- `TopologicalSpace.secondCountableTopology_iff_countable_compactOpens`
- `TopologicalSpace.nonempty_iff_nontrivial_compactOpens`
- `TopologicalSpace.compactSpace_iff_exists_top_compactOpens`
- `TopologicalSpace.compactSpace_iff_nonempty_orderTop_compactOpens`
- `TopologicalSpace.isAtom_compactOpens_iff`
- `TopologicalSpace.forall_not_isAtom_compactOpens_iff`
- `TopologicalSpace.natBoolXorHomeomorph`
- `TopologicalSpace.exists_homeomorph_nat_bool_apply_eq`
- `TopologicalSpace.exists_homeomorph_cantorSet_apply_eq`
- `TopologicalSpace.cantorSetHomeomorphNatToBool_symm_false`
- `TopologicalSpace.cantorSetHomeomorphNatToBool_zero`
- `TopologicalSpace.puncturedHomeomorph`
- `TopologicalSpace.puncturedCantorHomeomorphComplZero`
- `TopologicalSpace.puncturedCantorHomeomorphPuncturedNatBool`
- `TopologicalSpace.nonempty_homeomorph_punctured_cantorSet_of_pt`
- `TopologicalSpace.nonempty_homeomorph_punctured_nat_bool_of_pt`
- `TopologicalSpace.onePointClopenBasis`
- `TopologicalSpace.isClopen_of_mem_onePointClopenBasis`
- `TopologicalSpace.isTopologicalBasis_onePointClopenBasis`
- `TopologicalSpace.zeroDimensionalSpace_onePoint_of_isBooleanSpace`
- `TopologicalSpace.isBooleanSpace_onePoint`
- `TopologicalSpace.secondCountableTopology_onePoint_of_isBooleanSpace`
- `TopologicalSpace.isOpen_singleton_coe_onePoint_iff`
- `TopologicalSpace.isOpen_singleton_infty_onePoint_iff`
- `TopologicalSpace.forall_not_isOpen_singleton_onePoint_iff`
- `TopologicalSpace.onePointComplInftyHomeomorph`
- `TopologicalSpace.locallyCompactSpace_punctured_nat_bool`
- `TopologicalSpace.locallyCompactSpace_punctured_cantorSet`
- `TopologicalSpace.not_compactSpace_punctured_nat_bool`
- `TopologicalSpace.not_compactSpace_punctured_cantorSet`
- `TopologicalSpace.not_isOpen_singleton_punctured_nat_bool`
- `TopologicalSpace.not_isOpen_singleton_punctured_cantorSet`
- `TopologicalSpace.nonempty_homeomorph_punctured_cantorSet_of_no_isolated`
- `TopologicalSpace.nonempty_homeomorph_punctured_nat_bool_of_no_isolated`
- `TopologicalSpace.nonempty_homeomorph_punctured_cantorSet_iff`
- `TopologicalSpace.nonempty_homeomorph_punctured_nat_bool_iff`
- `TopologicalSpace.nonempty_homeomorph_cantorSet_diff_zero_iff`
- `TopologicalSpace.nonempty_homeomorph_punctured_cantorSet_iff_isBooleanSpace`
- `TopologicalSpace.nonempty_homeomorph_punctured_cantorSet_iff_compactOpens`
- `TopologicalSpace.not_compactSpace_nat_prod_nat_bool`
- `TopologicalSpace.not_isOpen_singleton_nat_prod_nat_bool`
- `TopologicalSpace.nonempty_homeomorph_nat_prod_nat_bool_punctured_cantorSet`
- `TopologicalSpace.nonempty_homeomorph_nat_prod_nat_bool_punctured_nat_bool`
- `TopologicalSpace.not_nonempty_homeomorph_cantorSet_punctured_cantorSet`
- `TopologicalSpace.not_nonempty_homeomorph_nat_punctured_cantorSet`
- `TopologicalSpace.not_nonempty_homeomorph_real_punctured_cantorSet`

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*; [Brouwer 1909](https://openalex.org/W2986365208), *On the structure of perfect sets of points*


### Closed Additive Subgroups, Bloch--Floquet Factorization, Dyadic Approximation, and Irrationals

`PaperLib.Topology.Instances.Real` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/Real.lean) · 29 public theorems · 2 definitions · 570 lines

Flags: 2 formalization caveats

This module develops four bodies of general topological theory on linearly ordered Archimedean groups, the Euclidean real line `ℝ`, compact intervals `Set.Icc a b`, and the subspace `{x : ℝ // Irrational x}` of irrational real numbers, extending `TauCeti.Topology.Instances.Real.DyadicGrid` and `TauCeti.Topology.Instances.Real.TwistedExtension`:

1. **Closed additive subgroups in densely linearly ordered Archimedean groups**: complete trichotomy characterizing `IsClosed (H : Set G)` as `H = ⊥ ∨ (∃ g > 0, H = .zmultiples g) ∨ H = ⊤`, uniqueness of the positive generator `g > 0`, and recovery of the fundamental period `p = sInf ((H : Set ℝ) ∩ Set.Ioi 0) > 0` for proper nontrivial closed additive subgroups of `ℝ`.
2. **Continuous Bloch--Floquet factorization**: for `d > 0`, `c > 0`, and any real topological module `V` (`ContinuousSMul ℝ V`), continuous functions `g : ℝ → V` satisfying the twisted periodicity relation `g (t + d) = c • g t` correspond bijectively to continuous `d`-periodic factors `p : ℝ → V` via `g t = c ^ (t / d) • p t`, with unique periodic factor `blochPeriodicFactor c d g t = c ^ (-(t / d)) • g t`, complementing `TauCeti.exists_continuous_add_eq_smul_eqOn`.
3. **Sharp midpoint dyadic approximation on compact intervals**: every `t ∈ Set.Icc a b` lies within `(b - a) / 2 ^ (n + 1)` of a level-`n` `TauCeti.dyadicPoint`, yielding uniform level-`n` mesh approximation of continuous maps `Set.Icc a b → E` into pseudometric spaces and Hausdorff extensionality from equality on all `TauCeti.dyadicPoint` grid points.
4. **Topological structure of `{x : ℝ // Irrational x}`**: `PolishSpace`, clopen rational Dedekind cuts `{x : {x : ℝ // Irrational x} | (x : ℝ) < (q : ℝ)}` and their complements, `TotallySeparatedSpace` and `TotallyDisconnectedSpace`, empty interior of every compact subset, and failure of `LocallyCompactSpace`, `SigmaCompactSpace`, and `CompactSpace`.

**Main declarations**

- `AddSubgroup.zmultiples_eq_zmultiples_iff_of_pos`: uniqueness of positive generators of cyclic additive subgroups in linearly ordered additive commutative groups.
- `AddSubgroup.isClosed_iff_eq_bot_or_zmultiples_or_eq_top`: closed-subgroup trichotomy in nontrivial densely linearly ordered Archimedean additive groups.
- `Real.fundamentalPeriod`, `Real.fundamentalPeriod_pos`, `Real.fundamentalPeriod_mem`, `Real.zmultiples_fundamentalPeriod_eq`: positive fundamental period `sInf (H ∩ (0, ∞))` of a proper nontrivial closed additive subgroup `H ≤ ℝ`.
- `Real.blochPeriodicFactor`, `Real.continuous_and_add_eq_smul_iff_exists_periodic`, `Real.existsUnique_periodic_bloch_factorization`: continuous Bloch--Floquet factorization and uniqueness of the periodic factor.
- `Real.exists_dyadicPoint_abs_sub_le`, `Real.exists_nat_forall_dyadicPoint_dist_lt`, `Real.eq_of_forall_dyadicPoint_eq`: sharp `(b - a) / 2 ^ (n + 1)` midpoint dyadic bound, uniform approximation of continuous maps on `Set.Icc a b`, and Hausdorff determination on dyadic grids.
- `Irrational.instPolishSpaceSubtype`, `Irrational.isClopen_lt_ratCast`, `Irrational.instTotallySeparatedSpaceSubtype` (hence `TotallyDisconnectedSpace`), `Irrational.interior_eq_empty_of_isCompact`, `Irrational.not_locallyCompactSpace_subtype`, `Irrational.not_sigmaCompactSpace_subtype`, `Irrational.not_compactSpace_subtype`: Polish zero-dimensionality and non-local/non-`σ`-compactness of the irrationals.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Reciprocal First-Difference Ultrametric and Cylinder Diameters on Sequence Spaces

`PaperLib.Topology.Instances.SequenceMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Instances/SequenceMetric.lean) · 34 public theorems · 2 definitions · 464 lines

This module extends `Mathlib.Topology.MetricSpace.PiNat` and `TauCeti.Topology.Instances.CantorSpace` with the reciprocal first-difference ultrametric on sequence spaces `ℕ → A`, exact diameters and extended diameters of cylinders and word cylinders under both the dyadic ultrametric `PiNat.metricSpace` and `PiNat.invFirstDiffMetricSpace`, the topological basis of word cylinders, and the cylinder characterization of continuity at a point:

1. **Reciprocal first-difference ultrametric**: `PiNat.invFirstDiffDist`, defined by `0` on the diagonal and `(firstDiff x y + 1)⁻¹` off the diagonal, together with its symmetry, `[0, 1]` bounds, ultrametric inequality, cylinder-ball equivalence, prefix agreement below `(m + 1)⁻¹`, non-vacuity and unshifted-reciprocal sharpness witnesses on `ℕ → Bool`, and the complete bounded ultrametric space structure `PiNat.invFirstDiffMetricSpace` whose topology is definitionally the product topology of discrete `A`.
2. **Exact cylinder diameters**: `PiNat.firstDiff_prependWord_const`, exact diameters and extended diameters of `wordCylinder w` and `cylinder x n` under both `PiNat.metricSpace` (`(1 / 2) ^ |w|` and `(2⁻¹) ^ |w|`) and `PiNat.invFirstDiffMetricSpace` (`(|w| + 1)⁻¹`), together with subsingleton degeneracy witnesses.
3. **Word-cylinder basis and pointwise continuity**: `PiNat.isTopologicalBasis_wordCylinder` and `PiNat.continuousAt_iff_cylinder`.

**Main declarations**

- `PiNat.invFirstDiffDist`, `PiNat.invFirstDiffDist_def`, `PiNat.invFirstDiffDist_self`, `PiNat.invFirstDiffDist_of_ne`, `PiNat.invFirstDiffDist_comm`, `PiNat.invFirstDiffDist_nonneg`, `PiNat.invFirstDiffDist_le_one`, `PiNat.invFirstDiffDist_eq_zero_iff`, `PiNat.invFirstDiffDist_ultrametric`, `PiNat.invFirstDiffDist_triangle`, `PiNat.mem_cylinder_iff_invFirstDiffDist_le`, `PiNat.apply_eq_of_invFirstDiffDist_lt`, `PiNat.exists_ne_invFirstDiffDist_eq_one`, `PiNat.exists_ne_firstDiff_inv_eq_zero`.
- `PiNat.isOpen_iff_invFirstDiffDist`, `PiNat.invFirstDiffMetricSpace`, `PiNat.invFirstDiffMetricSpace_def`, `PiNat.invFirstDiffMetricSpace_dist_eq`, `PiNat.topologicalSpace_invFirstDiffMetricSpace_eq`, `PiNat.isUltrametricDist_invFirstDiffMetricSpace`, `PiNat.completeSpace_invFirstDiffMetricSpace`, `PiNat.boundedSpace_invFirstDiffMetricSpace`, `PiNat.boundedSpace_piNatMetricSpace`.
- `PiNat.firstDiff_prependWord_const`, `PiNat.diam_wordCylinder_piNatMetricSpace`, `PiNat.ediam_wordCylinder_piNatMetricSpace`, `PiNat.diam_cylinder_piNatMetricSpace`, `PiNat.ediam_cylinder_piNatMetricSpace`, `PiNat.diam_wordCylinder_piNatMetricSpace_eq_zero`, `PiNat.diam_wordCylinder_invFirstDiff`, `PiNat.ediam_wordCylinder_invFirstDiff`, `PiNat.diam_cylinder_invFirstDiff`, `PiNat.ediam_cylinder_invFirstDiff`, `PiNat.diam_wordCylinder_invFirstDiff_eq_zero`.
- `PiNat.isTopologicalBasis_wordCylinder`, `PiNat.continuousAt_iff_cylinder`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Munkres 2000, *Topology*


