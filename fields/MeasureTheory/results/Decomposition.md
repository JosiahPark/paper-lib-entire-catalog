# Decomposition

Area `PaperLib.MeasureTheory.Decomposition` of DeepMind's PaperLib: 2 modules, 33 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CocycleDisintegration` | 9 | Cocycle-Induced Actions and Radon--Nikodym State-Space Disintegration |
| `LebesgueKakutani/HellingerKakutaniDichotomy` | 24 | Total Variation, Scheffé's Identities, Hellinger Affinity, and Kakutani's Dichotomy |

### Cocycle-Induced Actions and Radon--Nikodym State-Space Disintegration

`PaperLib.MeasureTheory.Decomposition.CocycleDisintegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Decomposition/CocycleDisintegration.lean) · 9 public theorems · 3 definitions · 753 lines

This module develops general measure-theoretic and functional-analytic tools for cocycle-twisted skew-product actions and disintegration into weak-$*$ states:

1. **Cocycle-Induced Actions**: Given a left `G`-action on `Ω`, a left `Q`-action on `W`, and a 1-cocycle `c : G → Ω → Q` satisfying `c 1 x = 1` and `c (g₁ * g₂) x = c g₁ (g₂ • x) * c g₂ x`, `PaperLib.MeasureTheory.cocycleInducedSMul c` defines a left `G`-action on `Ω × W`. When `Ω`, `G`, `Q`, and `W` carry compatible topologies and `c` is continuous into discrete `Q`, the induced action is jointly continuous and converts `H`-invariant states on `C(Ω × Z, ℝ)` projecting to `m` into regular `H`-invariant Borel probability measures on `Ω × Z`.
2. **Radon--Nikodym Disintegration into `StateSpace Z`**: For any measurable space `(Ω, m)` and compact Hausdorff second-countable space `Z`, any Borel probability measure `μ'` on `Ω × Z` with first marginal `m` admits a Borel measurable disintegration `φ : Ω → StateSpace Z` satisfying `∫ x in A, (φ x).1 f ∂m = ∫ p in Prod.fst ⁻¹' A, f p.2 ∂μ'` for all `f : C(Z, ℝ)` and measurable `A ⊆ Ω`.
3. **Cocycle Equivariance**: Whenever `g : G` preserves `m` on `Ω` and preserves `μ'` under `cocycleInducedSMul c g`, the disintegration `φ` satisfies `φ (g • x) = c g x • φ x` for `m`-almost every `x : Ω`.

**Main declarations**

- `PaperLib.MeasureTheory.cocycleInducedSMul`, `PaperLib.MeasureTheory.cocycleInducedSMul_fst`, `PaperLib.MeasureTheory.cocycleInducedSMul_snd`, `PaperLib.MeasureTheory.cocycleInducedSMul_one`, `PaperLib.MeasureTheory.cocycleInducedSMul_mul`, `PaperLib.MeasureTheory.cocycleInducedMulAction`, `PaperLib.MeasureTheory.continuous_cocycleInducedSMul`, `PaperLib.MeasureTheory.continuous_cocycleInducedSMul_const`, `PaperLib.MeasureTheory.cocycleInducedHomeomorph`, `PaperLib.MeasureTheory.exists_measure_of_cocycleInvariantState`: cocycle-twisted skew-product actions and invariant Borel probability measures from states.
- `PaperLib.MeasureTheory.exists_state_disintegration`, `PaperLib.MeasureTheory.state_disintegration_equivariant`: Radon--Nikodym state-space disintegration and almost-everywhere cocycle equivariance.

**Sources**: [Bader & Shalom 2005](https://doi.org/10.1007/s00222-005-0469-5), *Factor and normal subgroup theorems for lattices in products of groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Total Variation, Scheffé's Identities, Hellinger Affinity, and Kakutani's Dichotomy

`PaperLib.MeasureTheory.Decomposition.LebesgueKakutani.HellingerKakutaniDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Decomposition/LebesgueKakutani/HellingerKakutaniDichotomy.lean) · 24 public theorems · 1 definitions · 1,273 lines

Unified measure-theoretic theory under standard Lean axioms linking Hahn, Jordan, and Lebesgue uniqueness, total variation norms and Banach-lattice additivity, Scheffé's `L¹`-to-TV identities and convergence lemma, Hellinger affinity tensorization and data processing, and Kakutani's dichotomy for countable products of probability measures.

**Main results**

- `MeasureTheory.DynkinKakutani.hahnDecomposition_unique`, `isHahnDecomposition_unique`, `jordanDecomposition_unique`, `lebesgueDecomposition_unique`, `signedMeasure_lebesgueDecomposition_unique`, `totalVariation_hahnJordan_normEq`, `totalVariationNorm_add_of_mutuallySingular`, and `tvDist_add_of_mutuallySingular`.
- `MeasureTheory.DynkinKakutani.scheffe_tvDist_eq_integral_abs`, `scheffe_prob_tvDist_sup_eq_half_integral`, `scheffe_tendsto_integral_abs_zero`, and `scheffe_tendsto_integral_abs_zero_of_eq`.
- `MeasureTheory.DynkinKakutani.hellingerAffinity_le_sqrt_mul`, `mutuallySingular_iff_hellingerAffinity_eq_zero`, `eq_iff_hellingerAffinity_eq_one`, `hellingerAffinity_prod_eq_mul`, `hellingerAffinity_le_map`, `hellingerAffinity_pi_eq_prod`, `multipliable_hellingerAffinity`, and `hellingerAffinity_infinitePi_eq_tprod` (stated directly on `InformationTheory.hellingerAffinity`).
- `MeasureTheory.DynkinKakutani.kakutani_infiniteProduct_dichotomy` and `kakutani_infiniteProduct_equiv_dichotomy`, proved via `L²` completeness of partial square-root likelihood ratios.

**Literature-linked results**

- *theorem, exact match* — Uniqueness of Hahn, Jordan, and Lebesgue decompositions, total-variation norm additivity under mutual singularity, and Scheffe's L^1 identities and convergence theorem. (13 declarations; Scheffé 1947; Halmos 1950; Bogachev 2007)
- *theorem, exact match* — Hellinger affinity data-processing and infinite-product formula together with Kakutani's equivalence-vs-singularity dichotomy for countable product probability measures. (11 declarations; Kakutani 1948; Bogachev 2007; Kallenberg 2021)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Scheffé 1947](https://doi.org/10.1214/aoms/1177730390), *A Useful Convergence Theorem for Probability Distributions*; [Kakutani 1948](https://doi.org/10.2307/1969123), *On Equivalence of Infinite Product Measures*


