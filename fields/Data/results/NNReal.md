# NN Real

Area `PaperLib.Data.NNReal` of DeepMind's PaperLib: 3 modules, 158 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KummerDigitDominance` | 74 | Radix Carry, Kummer Digit Dominance, Binomial Valuations, and `ℝ≥0` Weights |
| `PositiveConeCarleman` | 32 | Hilbert Projective Metric on Positive Cones, Birkhoff Contraction, and Carleman–Hardy–Copson |
| `YoungHardyMajorization` | 52 | Nonnegative Orlicz–Young Duality, Karamata Majorization, Discrete Hardy, and Carleman Bounds |

### Radix Carry, Kummer Digit Dominance, Binomial Valuations, and `ℝ≥0` Weights

`PaperLib.Data.NNReal.KummerDigitDominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/NNReal/KummerDigitDominance.lean) · 74 public theorems · 6 definitions · 1,107 lines

Flags: 1 formalization caveat

This module bridges `PaperLib.Data.Nat.RadixCarry`, `PaperLib.Data.Nat.KummerResidues`, Lucas's binomial theorem, partial-order structures on `ℕ`, and `ℝ≥0` valuation norms and residue density weights. All results are proved in Lean 4 from standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) without external axioms.

**Main definitions**

- `PaperLib.Data.NNReal.radixCarryAt`: per-digit carry indicator `0` or `1` in base `b` addition.
- `PaperLib.Data.NNReal.instDecidableIsDigitDominating`: computable scoped decidability instance for `Nat.IsDigitDominating`.
- `PaperLib.Data.NNReal.digitDominatingPartialOrder`: non-instance bundled `PartialOrder ℕ` induced by base-`b` digit dominance (`2 ≤ b`).
- `PaperLib.Data.NNReal.pAdicBinomialNorm`: nonnegative real `p`-adic binomial valuation norm `(p : ℝ≥0)⁻¹ ^ (n.choose k).factorization p`.
- `PaperLib.Data.NNReal.radixCarryDensityWeight`: `ℝ≥0` density of `T`-digit base-`b` dominating residues for `k`.
- `PaperLib.Data.NNReal.crtDigitDomDensity`: `ℝ≥0` Chinese Remainder density across primes `S`.

**Main results**

- `PaperLib.Data.NNReal.radixCarry_eq_sum_radixCarryAt`: total carry equals the sum of `radixCarryAt` over `Finset.range T` for `Nat.log b (m + n) ≤ T`.
- `PaperLib.Data.NNReal.kummerPrimeValuation_choose_eq_carrySum` and `PaperLib.Data.NNReal.padicValNat_choose_eq_carrySum`: Kummer's theorem in per-digit carry-sum form.
- `PaperLib.Data.NNReal.kummerLucas_choose_modEq_prod_digits` and `PaperLib.Data.NNReal.prime_dvd_choose_iff_exists_digit_choose_zero`: Lucas's congruence and digitwise prime-divisibility criterion.
- `PaperLib.Data.NNReal.glaisher_card_not_dvd_choose` and `PaperLib.Data.NNReal.glaisher_card_not_dvd_choose_Iic`: Glaisher's residue count formula.
- `PaperLib.Data.NNReal.prod_pAdicBinomialNorm_eq_inv_choose`: adelic product formula in `ℝ≥0`.
- `PaperLib.Data.NNReal.crtDigitDomDensity_eq_prod` and `PaperLib.Data.NNReal.crtDigitDomDensity_interval_sandwich`: CRT multiplicativity and interval density sandwich in `ℝ≥0`.

**Literature-linked results**

- *theorem, exact match* — Kummer's theorem equating the p-adic valuation v_p(choose(n, k)) to the number of base-p carries in adding k and n - k, together with its p-adic norm formulation. (7 declarations; Kummer 1852)
- *theorem, exact match* — Lucas's theorem: choose(n, k) ≡ ∏ choose(n_i, k_i) (mod p) in base p, and its digit-dominance divisibility criterion. (3 declarations; Lucas 1878)
- *theorem, exact match* — Exact count ∏ (n_i + 1) of binomial coefficients choose(n, k) indivisible by a prime p (Glaisher 1899; Fine 1947), base-p digit-dominance partial order, and CRT residue density weights. (7 declarations; Fine 1947)

**Sources**: [Kummer 1852](https://doi.org/10.1515/crll.1852.44.93), *Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen*; [Lucas 1878](https://doi.org/10.2307/2369308), *Théorie des fonctions numériques simplement périodiques*; [Fine 1947](https://doi.org/10.2307/2304500), *Binomial Coefficients Modulo a Prime*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*


### Hilbert Projective Metric on Positive Cones, Birkhoff Contraction, and Carleman–Hardy–Copson

`PaperLib.Data.NNReal.PositiveConeCarleman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/NNReal/PositiveConeCarleman.lean) · 32 public theorems · 9 definitions · 1,323 lines

Flags: 1 formalization caveat

This module develops Hilbert's projective pseudometric on nonnegative real vectors `Fin n → ℝ≥0`, Birkhoff's projective contraction theorem for strictly positive matrices, geometric convergence to the normalized Perron eigenvector, Carleman's geometric mean inequality with Pólya's telescoping proof and sharpness of `Real.exp 1`, and Redheffer–Hardy–Copson discrete weighted inequalities, proved from standard Lean axioms.

**Main definitions**

- `PaperLib.Data.NNReal.hilbertProjectiveDistNNRealVec`: Hilbert's projective pseudometric on `Fin n → ℝ≥0`, defined via `TauCeti.hilbertProjectiveDist`.
- `PaperLib.Data.NNReal.nnrealProjectiveDiameter`: Birkhoff's projective diameter of `A : Matrix (Fin n) (Fin n) ℝ≥0`, defined via `Matrix.projectiveDiameter`.

**Main results**

- `PaperLib.Data.NNReal.hilbertProjectiveDistNNRealVec_eq_log_sup_mul_sup` and `PaperLib.Data.NNReal.hilbertProjectiveDistNNRealVec_eq_log_sup_div_inf`: exact max-ratio and `max / min` formulas on strictly positive vectors.
- `PaperLib.Data.NNReal.birkhoff_positiveMatrix_projectiveContraction`: Birkhoff's contraction inequality with contraction factor `Real.tanh (nnrealProjectiveDiameter A / 4) < 1`.
- `PaperLib.Data.NNReal.perron_normalized_eigenvector_exists_unique` and `PaperLib.Data.NNReal.perron_normalized_iterate_tendsto`: existence, uniqueness, and geometric convergence of normalized matrix iterates to the Perron eigenvector.
- `PaperLib.Data.NNReal.nnreal_carleman_geometricMeanSum_lt_exp` and `PaperLib.Data.NNReal.nnreal_carleman_constant_sharp`: Carleman's inequality with strictness and sharpness of `Real.exp 1`.
- `PaperLib.Data.NNReal.nnreal_redheffer_hardyCopson_bound`, `PaperLib.Data.NNReal.redheffer_carleman_recurrentStep`, and `PaperLib.Data.NNReal.nnreal_weighted_carlemanCopson_bound`: Copson's weighted Hardy `ℓ^p` inequality, Redheffer's recurrent steps, and the weighted Carleman–Copson bound.

**Literature-linked results**

- *theorem, exact match* — Contraction of strictly positive matrices in Hilbert's projective metric with factor tanh(Δ(A)/4) &lt; 1 and geometric convergence of normalized iterates to the unique Perron eigenvector. (6 declarations; Birkhoff 1957)
- *theorem, close match* — Redheffer's recurrent inequality framework deriving discrete weighted Hardy–Copson and Carleman–Copson inequalities. (4 declarations; Redheffer 1967)
- *theorem, close match* — Weighted generalization of Hardy's discrete inequality for positive series (see also Copson 1928). (2 declarations; Copson 1927)
- *theorem, related* — Carleman's geometric-mean series inequality ∑ (a_1 ··· a_n)^{1/n} ≤ e ∑ a_n (Carleman 1923) with Pólya's telescoping proof and sharpness of e. (3 declarations; Hardy, Littlewood & Pólya 1952)

**Sources**: [Birkhoff 1957](https://doi.org/10.1090/s0002-9947-1957-0087058-6), *Extensions of Jentzsch's Theorem*; [Bushell 1973](https://doi.org/10.1007/bf00247467), *Hilbert's metric and positive contraction mappings in a Banach space*; [Redheffer 1967](https://doi.org/10.1112/plms/s3-17.4.683), *Recurrent Inequalities*; [Copson 1927](https://doi.org/10.1112/jlms/s1-2.1.9), *Note on Series of Positive Terms*; Hardy, Littlewood & Pólya 1952, *Inequalities*; [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*


### Nonnegative Orlicz–Young Duality, Karamata Majorization, Discrete Hardy, and Carleman Bounds

`PaperLib.Data.NNReal.YoungHardyMajorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/NNReal/YoungHardyMajorization.lean) · 52 public theorems · 5 definitions · 1,349 lines

This module develops four classical analytical inequality pillars on `ℝ≥0` in `namespace PaperLib.Data.NNReal` under standard Lean axioms:

1. **General `ℝ≥0` Orlicz–Young duality and exact equality**: for a continuous strictly increasing surjection `φ : ℝ≥0 → ℝ≥0` (which automatically satisfies `φ 0 = 0`), we define the integral primitive `nnrealYoungPrimitive φ a = ∫ t in 0..a, φ t` and conjugate `nnrealYoungConjugate φ b = ∫ s in 0..b, φ⁻¹ s`, prove Young's inequality `nnrealOrliczYoung_le` (`a * b ≤ Φ a + Ψ b`) and the exact equality characterization `nnrealOrliczYoung_equality_iff` (`a * b = Φ a + Ψ b ↔ b = φ a`), establish convexity, continuity, strict positivity, and the Legendre–Fenchel supremum identity `iSup_mul_sub_nnrealYoungPrimitive`, and specialize to conjugate power exponents `(p, q)` (`nnrealYoung_rpow_le`, `nnrealYoung_rpow_equality_iff`, `nnrealYoung_nnreal_equality_iff`) matching `NNReal.young_inequality`.
2. **Hardy–Littlewood–Pólya rearrangement and Karamata majorization on `ℝ≥0`**: bridging `Tuple.descendingSort`, `PaperLib.Analysis.MajorizationEquicont`, `TauCeti.MajorizedBy`, and `PaperLib.SchurConvex`, we establish `nnrealNonincRearrangement`, `NNRealMajorizes`, `karamata_majorization_convexSum`, `karamata_majorization_concaveSum`, `karamata_majorization_rpowSum`, Muirhead's symmetric-mean inequality (`nnrealMuirhead_symmetricMean_le`), AM-GM (`nnrealMuirhead_am_gm`), and weighted power-mean monotonicity (`nnrealWeightedPowerMean_mono`).
3. **Discrete `ℓ^p` Hardy inequality and sharp constant on `ℝ≥0`**: bridging `SequenceSpace.sum_div_rpow_le_hardy`, `SequenceSpace.tsum_div_rpow_le_hardy`, and `SequenceSpace.discrete_hardy_constant_sharp`, we prove `hardyDiscreteLp_finset_nnreal`, `hardyDiscreteLp_summable_nnreal`, `hardyDiscreteLp_tsum_nnreal`, and sharpness of `(p / (p - 1)) ^ p` (`hardyDiscreteLp_sharpConstant`).
4. **Carleman's geometric-mean inequality and sharpness of `e`**: using Pólya's telescoping weight optimization and `(1 + 1/(n + 1))^(n + 1) < e`, we prove `carleman_geometricMean_finsetBound`, `carleman_geometricMean_summable`, `carleman_geometricMean_seriesBound`, `carleman_geometricMean_strict_of_pos`, and sharpness of `Real.exp 1` (`carleman_constant_sharp`).

**Public declarations** (extracted from source; the module docstring lists none)

`nnrealYoungPrimitive`, `nnrealYoungPrimitive_def`, `nnrealYoungPrimitive_apply`, `nnrealYoungPrimitive_zero`, `nnrealYoungConjugate`, `nnrealYoungConjugate_def`, `nnrealYoungConjugate_apply`, `nnrealYoungConjugate_zero`, `coe_nnrealYoungPrimitive`, `coe_nnrealYoungConjugate`, `map_zero_of_strictMono_surjective`, `surjective_of_continuous_strictMono_tendsto`, `strictMono_invFun_of_strictMono_surjective`, `continuous_invFun_of_strictMono_surjective`, `nnrealYoungPrimitive_add_conjugate_eq_mul`, `nnrealOrliczYoung_lt_of_ne`, `nnrealOrliczYoung_le`, `nnrealOrliczYoung_equality_iff`, `nnrealYoungConjugate_involutive`, `nnrealYoungPrimitive_convex_le`, `continuous_nnrealYoungPrimitive`, `nnrealYoungPrimitive_pos_of_pos`, `iSup_mul_sub_nnrealYoungPrimitive`, `nnrealYoungPrimitive_rpow`, `nnrealYoungConjugate_rpow`, `nnrealYoung_rpow_equality_iff`, `nnrealYoung_rpow_le`, `nnrealYoung_nnreal_equality_iff`, `nnrealNonincRearrangement`, `nnrealNonincRearrangement_def`, `nnrealNonincRearrangement_antitone`, `nnrealNonincRearrangement_sum_eq`, `coe_nnrealNonincRearrangement`, `NNRealMajorizes`, `nnrealMajorizes_def`, `nnrealMajorizes_iff`, `nnrealMajorizes_iff_partialSums`, `nnrealMajorizes_iff_majorizedBy`, `nnrealMajorizes_const_average`, `karamata_majorization_convexSum` …

**Literature-linked results**

- *theorem, exact match* — Integral Young inequality ab ≤ ∫_0^a φ(t) dt + ∫_0^b φ^{-1}(s) ds with exact equality iff b = φ(a), Legendre–Fenchel supremum identity, and conjugate power-exponent specialization. (8 declarations; Young 1912)
- *theorem, exact match* — Karamata–Hardy–Littlewood–Pólya majorization inequality ∑ f(x_i) ≤ ∑ f(y_i) for convex f when y majorizes x. (6 declarations; Karamata 1932)
- *theorem, close match* — Muirhead's inequality comparing symmetric means under exponent majorization, specializing to AM–GM and power-mean monotonicity. (3 declarations; Muirhead 1902)
- *theorem, exact match* — Hardy's discrete ℓ^p inequality for Cesàro averages on ℝ≥0 (finite sums, summability, infinite series, and sharpness of (p/(p-1))^p). (4 declarations; Hardy 1920)

**Sources**: [Young 1912](https://doi.org/10.1098/rspa.1912.0076), *On classes of summable functions and their Fourier Series*; [Karamata 1932](https://openalex.org/W3111731288), *Sur une inégalité relative aux fonctions convexes*; [Muirhead 1902](https://doi.org/10.1017/s0013091500032594), *Inequalities relating to some Algebraic Means*; [Hardy 1920](https://doi.org/10.1007/bf01199965), *Note on a theorem of Hilbert*; Hardy, Littlewood & Pólya 1952, *Inequalities*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*


