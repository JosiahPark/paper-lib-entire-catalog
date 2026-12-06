# Bohr Rank

Area `PaperLib.Combinatorics.BohrRank` of DeepMind's PaperLib: 9 modules, 200 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 38 | Bohr Sets of Bounded Rank and Radius in Topological Abelian Groups |
| `BohrRegularity` | 17 | Compact Arithmetic Regularity via Finite Character-Cut Partitions |
| `BrauerCombinatorics` | 7 | Fourier Stability and Combinatorial Brauer Lemma for Commuting Endomorphisms |
| `CompactBrauer` | 6 | Compact Partition Brauer Theorem and Bohr Sets in Triple Sumsets |
| `CompactConvolution` | 66 | Haar Probability, Fourier Series, and Convolution on Compact Abelian Groups |
| `CompactRoth` | 6 | Compact Roth-Type Triple Correlation and Triple Sumset Bohr Theorems |
| `CompactSumsets` | 28 | Finite-Index Endomorphisms, Compact Bogolyubov, and Triple Sumsets |
| `SumsetConjectures` | 24 | Open Conjectures and Questions on Bohr Sets in Sumsets and Partitions |
| `TrilinearUniformity` | 8 | Trilinear Correlation Averages, Uniformity Estimates, and Bohr Stability |

### Bohr Sets of Bounded Rank and Radius in Topological Abelian Groups

`PaperLib.Combinatorics.BohrRank.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BohrRank/Basic.lean) · 38 public theorems · 7 definitions · 604 lines

For a topological additive abelian group `G`, a finite set `Λ` of continuous characters `PontryaginDual (Multiplicative G)` (`Multiplicative G →ₜ* Circle`), and a positive radius `η > 0`, the **Bohr set** `TopologicalAddGroup.bohrSet Λ η` is `{x : G | ∀ γ ∈ Λ, ‖(γ (Multiplicative.ofAdd x) : ℂ) - 1‖ < η}`. A set `B ⊆ G` is a **Bohr-`(k, η)` set** (`TopologicalAddGroup.IsBohrSetOfRank k η B`) if `0 < η` and `B = bohrSet Λ η` for some finite character set `Λ` with `Λ.card ≤ k` (equivalently, cut out by a `Fin k`-indexed family of continuous characters).

**Main declarations**

- `TopologicalAddGroup.bohrSet`, `TopologicalAddGroup.bohrSet_def`, `TopologicalAddGroup.mem_bohrSet`, `TopologicalAddGroup.zero_mem_bohrSet`, `TopologicalAddGroup.isOpen_bohrSet`, `TopologicalAddGroup.neg_bohrSet`, `TopologicalAddGroup.bohrSet_add_bohrSet_subset`, `TopologicalAddGroup.bohrSet_fourfold_subset`: character-cut Bohr sets, symmetry, openness, and iterated sum/difference inclusions.
- `TopologicalAddGroup.compChar`, `TopologicalAddGroup.preimage_bohrSet`: continuous character pullback and exact preimage formula along continuous homomorphisms.
- `TopologicalAddGroup.IsBohrSetOfRank`, `TopologicalAddGroup.IsBohrSet`, `TopologicalAddGroup.ContainsBohrSetOfRank`, `TopologicalAddGroup.ContainsBohrSet`, `TopologicalAddGroup.isBohrSetOfRank_iff_exists_fin`, `TopologicalAddGroup.containsBohrSetOfRank_iff_exists_card_eq`: ranked and unranked Bohr-set predicates, `Fin k`-tuple characterization, and exact-cardinality characterization when `k ≤ ENat.card (PontryaginDual (Multiplicative G))`.
- `TopologicalAddGroup.IsBohrSetOfRank.preimage`, `TopologicalAddGroup.IsBohrSetOfRank.preimage_discrete`, `TopologicalAddGroup.IsBohrSetOfRank.addEquiv_image`: preimage stability under continuous (and discrete) homomorphisms and transport across topological group isomorphisms.
- `TopologicalAddGroup.bohrCoverBound`, `TopologicalAddGroup.exists_finset_translates_cover_bohrSet`, `TopologicalAddGroup.IsBohrSetOfRank.exists_finset_translates_cover`: quantitative pigeonhole covering of `G` by finitely many translates of any Bohr-`(k, η)` set.
- `TopologicalAddGroup.isBohrSetOfRank_singleton_zero_zmodTwo`, `TopologicalAddGroup.not_isBohrSet_empty`, `TopologicalAddGroup.not_containsBohrSet_singleton_one_int`: concrete positive and negative witnesses.

**Sources**: [Følner 1954](https://doi.org/10.7146/math.scand.a-10389), *Generalization of a theorem of Bogolioùboff to topological groups. With an appendix on Banach mean values in nonabelian groups*; [Ruzsa 1994](https://doi.org/10.1007/bf01876039), *Generalized arithmetical progressions and sumsets*; [Sanders 2012](https://doi.org/10.2140/apde.2012.5.627), *On the Bogolyubov-Ruzsa lemma*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Compact Arithmetic Regularity via Finite Character-Cut Partitions

`PaperLib.Combinatorics.BohrRank.BohrRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BohrRank/BohrRegularity.lean) · 17 public theorems · 10 definitions · 1,217 lines

This module builds on `PaperLib.Combinatorics.BohrRank.Basic` and `PaperLib.Combinatorics.BohrRank.CompactConvolution` to prove a compact-group arithmetic regularity decomposition under standard Lean axioms:

1. **Circle arc bins and arc-rotation translation stability** on `UnitAddCircle` / `Circle`.
2. **Finite character-cut cell averages** (`TopologicalAddGroup.charCellAvg`), exact refinement Pythagoras, Fourier energy increment, and $L^1$ translation stability on Bohr sets.
3. **Compact arithmetic regularity decomposition** (`f = f_str + f_sml + f_unf`) with universal tower-type rank and modulus bounds depending only on the error parameters.

**Main declarations**

- `TopologicalAddGroup.circleBin`, `TopologicalAddGroup.circleBin_def`, `TopologicalAddGroup.circleBin_val`, `TopologicalAddGroup.measurable_circleBin`, `TopologicalAddGroup.circleBin_eq_of_dvd`, `TopologicalAddGroup.norm_homeomorphCircle_sub_le_of_circleBin_eq`, `TopologicalAddGroup.measureReal_circleBin_translate_ne_le`: equal-arc partition of `UnitAddCircle`, refinement, chord diameter, and arc-rotation lemma.
- `TopologicalAddGroup.charCellKey`, `TopologicalAddGroup.charCellKey_def`, `TopologicalAddGroup.charCellKey_apply`, `TopologicalAddGroup.charCellAvg`, `TopologicalAddGroup.charCellAvg_def`, `TopologicalAddGroup.measurable_charCellAvg`, `TopologicalAddGroup.charCellAvg_mem_Icc`, `TopologicalAddGroup.integral_charCellAvg`, `TopologicalAddGroup.integral_sq_charCellAvg_sub`, `TopologicalAddGroup.integral_sq_charCellAvg_gt_of_norm_haarFourierCoeff_ge`, `TopologicalAddGroup.integral_abs_charCellAvg_translate_sub_le`: character-cut partition averages, Pythagoras, Fourier increment, and $L^1$ shift stability.
- `TopologicalAddGroup.exists_charCellAvg_uniform`, `TopologicalAddGroup.exists_bohr_regularity_decomp`: inner uniformization loop and outer compact arithmetic regularity decomposition.

**Sources**: [Green & Tao 2010](https://doi.org/10.1007/978-3-642-14444-8_7), *An Arithmetic Regularity Lemma, An Associated Counting Lemma, and Applications*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*


### Fourier Stability and Combinatorial Brauer Lemma for Commuting Endomorphisms

`PaperLib.Combinatorics.BohrRank.BrauerCombinatorics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BohrRank/BrauerCombinatorics.lean) · 7 public theorems · 14 definitions · 796 lines

This module provides two core ingredients for the compact partition Brauer theorem:

1. **Fourier stability of the Brauer correlation integral**: for a compact Hausdorff Borel additive abelian group `K`, finite-index continuous endomorphisms `φ₁, φ₂ : K →ₜ+ K` with `φ₁.range.index ≤ m₁`, and an a.e. strongly measurable `[0, 1]`-valued function `g : K → ℝ`, strict positivity of the zero-shift correlation integral `c ≤ ∫ v, ∫ u, g (φ₂ v) * g u * g (u + φ₁ v) ∂μ_K ∂μ_K` forces the positivity locus `{w : K | 0 < ∫ v, ∫ u, g (φ₂ v) * g (w + u) * g (u + φ₁ v) ∂μ_K ∂μ_K}` to contain a Bohr-`(⌊36 * m₁ / c ^ 2⌋₊, c / 3)` set.
2. **Algebraic combinatorial Brauer lemma**: for any additive abelian group `K`, commuting endomorphisms `φ₁, φ₂ : K →+ K`, and `r`-coloring `c : K → Fin r` (`r > 0`), repeated application of the multidimensional Hales--Jewett theorem produces a uniform dimension `brauerDim r > 0` such that every offset-tuple pair `(u₀, y) ∈ K × (Fin (brauerDim r) → K)` admits a disjoint-support pattern evaluating to a monochromatic triple `φ₂ v`, `u`, `u + φ₁ v`.

**Main declarations**

- `TopologicalAddGroup.containsBohrSetOfRank_brauer_integral_of_zero_pos`: Fourier stability of the Brauer correlation integral from positivity at `0`.
- `AddCommGroup.iterAddHom`, `AddCommGroup.iterAddHom_zero`, `AddCommGroup.iterAddHom_succ`, `AddCommGroup.iterAddHom_comp_comm`: iterated additive endomorphisms and commutativity.
- `AddCommGroup.brauerDim`, `AddCommGroup.brauerDim_pos`: uniform Hales--Jewett dimension threshold for the algebraic combinatorial Brauer lemma.
- `AddCommGroup.exists_brauer_triple_at_dim`, `AddCommGroup.exists_brauer_triple_of_comm`: algebraic combinatorial Brauer lemma for commuting endomorphisms.

**Sources**: [Bergelson & Ruzsa 2009](https://doi.org/10.1007/s11856-009-0100-3), *Sumsets in difference sets*; [Green & Tao 2010](https://doi.org/10.1007/978-3-642-14444-8_7), *An Arithmetic Regularity Lemma, An Associated Counting Lemma, and Applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*


### Compact Partition Brauer Theorem and Bohr Sets in Triple Sumsets

`PaperLib.Combinatorics.BohrRank.CompactBrauer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BohrRank/CompactBrauer.lean) · 6 public theorems · 18 definitions · 1,054 lines

For a compact Hausdorff Borel additive abelian group `K`, commuting continuous endomorphisms `φ₁ φ₂ : K →ₜ+ K` with finite-index ranges, and a finite measurable `[0, 1]`-valued family `ρ : Fin r → K → ℝ` (`1 ≤ ∑ i, ρ i` a.e.), this module proves that for some `i : Fin r`, `{w : K | 0 < ∫ v, ∫ u, ρ i (φ₂ v) * ρ i (w + u) * ρ i (u + φ₁ v) ∂μ_K ∂μ_K}` contains a Bohr-`(k, η)` set whose rank `k` and radius `η > 0` depend only on `r` and upper bounds `m₁, m₂` on the range indices of `φ₁, φ₂`. Consequently, for any measurable cover `K = ⋃ i : Fin r, A i`, some `i` has `φ₁ '' A i + φ₂ '' A i - φ₂ '' A i` containing a Bohr-`(k, η)` set with `k, η` depending only on `r, m₁, m₂`.

**Main declarations**

- `TopologicalAddGroup.exists_containsBohrSetOfRank_brauer_integral`, `TopologicalAddGroup.exists_containsBohrSetOfRank_brauer_integral_of_sum_eq_one`: compact partition Brauer theorem for `[0, 1]`-valued families.
- `TopologicalAddGroup.exists_containsBohrSetOfRank_add_sub_of_cover`: compact Bohr-set partition theorem for `φ₁ '' A i + φ₂ '' A i - φ₂ '' A i`.
- `TopologicalAddGroup.exists_containsBohrSetOfRank_brauer_integral_zmodTwo`, `TopologicalAddGroup.exists_containsBohrSetOfRank_add_sub_zmodTwo`, `TopologicalAddGroup.not_containsBohrSetOfRank_add_sub_singleton_one_zmodTwo`: concrete `[Nontrivial]` positive and sharpness witnesses on `ZMod 2`.

**Sources**: [Bergelson & Ruzsa 2009](https://doi.org/10.1007/s11856-009-0100-3), *Sumsets in difference sets*; [Katznelson 2001](https://doi.org/10.1007/s004930100019), *Chromatic Numbers of Cayley Graphs on Z and Recurrence*; [Green & Tao 2010](https://doi.org/10.1007/978-3-642-14444-8_7), *An Arithmetic Regularity Lemma, An Associated Counting Lemma, and Applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*


### Haar Probability, Fourier Series, and Convolution on Compact Abelian Groups

`PaperLib.Combinatorics.BohrRank.CompactConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BohrRank/CompactConvolution.lean) · 66 public theorems · 8 definitions · 769 lines

For a compact Borel additive abelian group `K`, this module constructs the normalized Haar probability measure `TopologicalAddGroup.addHaarProb K`, bridges it to `TauCeti.haarProb (Multiplicative K)`, and develops character Fourier series, large-spectrum bounds, and compact convolution for complex- and real-valued functions on `K`.

**Main declarations**

- `TopologicalAddGroup.addHaarProb`, `TopologicalAddGroup.eq_addHaarProb_of_isAddLeftInvariant`, `TopologicalAddGroup.map_addHaarProb_eq`: Haar probability, uniqueness, and quotient pushforward.
- `TopologicalAddGroup.haarCharacterBasis`, `TopologicalAddGroup.haarFourierCoeff`, `TopologicalAddGroup.hasSum_star_haarFourierCoeff_mul`, `TopologicalAddGroup.largeSpectrumFinset`, `TopologicalAddGroup.card_largeSpectrumFinset_le_natFloor`: character `HilbertBasis`, Parseval–Plancherel identities, and `θ`-large spectrum bounds.
- `TopologicalAddGroup.haarConv`, `TopologicalAddGroup.haarRealConv`, `TopologicalAddGroup.hasSum_haarConv`, `TopologicalAddGroup.continuous_haarConv`, `TopologicalAddGroup.haarConv_assoc`, `TopologicalAddGroup.mem_add_of_haarRealConv_ne_zero`, `TopologicalAddGroup.haarRealConv_threefold_eq_integral_prod`: compact convolution, Fourier series, continuity, associativity, Fubini formula, and sumset support inclusions.

**Sources**: [Følner 1954](https://doi.org/10.7146/math.scand.a-10389), *Generalization of a theorem of Bogolioùboff to topological groups. With an appendix on Banach mean values in nonabelian groups*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*


### Compact Roth-Type Triple Correlation and Triple Sumset Bohr Theorems

`PaperLib.Combinatorics.BohrRank.CompactRoth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BohrRank/CompactRoth.lean) · 6 public theorems · 0 definitions · 859 lines

This module builds on `PaperLib.Combinatorics.BohrRank.BohrRegularity`, `PaperLib.Combinatorics.BohrRank.TrilinearUniformity`, `PaperLib.Combinatorics.BohrRank.CompactSumsets`, and `PaperLib.Topology.Algebra.Group.DenseGroupRotation` to prove under standard Lean axioms:

1. **Compact Bohr-in-triple-correlation theorem** (Le–Lê): for every density `δ > 0` and positive range-index bounds `m₁, m₂, m₃`, there exist universal `(k, η)` such that for every compact Hausdorff Borel additive abelian group `K`, continuous endomorphisms `φ₁, φ₂, φ₃ : K →ₜ+ K` with `φ₁ + φ₂ + φ₃ = 0` and range indices `≤ m₁, m₂, m₃`, and every `AEStronglyMeasurable` `[0, 1]`-valued function `f : K → ℝ` with `∫ f ≥ δ`, the positivity set `{w : K | 0 < haarRealTrilinearAvg φ₁ φ₂ f f f w}` contains a Bohr-`(k, η)` set (both in standard and shifted-variable form).
2. **Compact triple-sumset Bohr theorem**: under the additional commutativity hypothesis `φ₂ ∘ φ₃ = φ₃ ∘ φ₂` (which together with `φ₁ + φ₂ + φ₃ = 0` implies pairwise commutativity), for every measurable `A ⊆ K` with `(addHaarProb K).real A ≥ δ`, the triple sumset `φ₁ '' A + φ₂ '' A + φ₃ '' A` contains a Bohr-`(k', η')` set with `(k', η')` depending only on `δ, m₁, m₂, m₃`.
3. **Concrete `[Nontrivial]` witnesses on `ZMod 2`** verifying both the positive conclusion and sharpness of the zero-sum condition `φ₁ + φ₂ + φ₃ = 0`.

**Main declarations**

- `TopologicalAddGroup.exists_containsBohrSetOfRank_roth_integral`, `TopologicalAddGroup.exists_containsBohrSetOfRank_roth_integral_shifted`: compact Bohr-in-triple-correlation theorem in standard and shifted-variable forms.
- `TopologicalAddGroup.exists_containsBohrSetOfRank_add3_image_of_comm`: compact triple-sumset Bohr theorem for commuting finite-index endomorphisms summing to `0`.
- `TopologicalAddGroup.exists_containsBohrSetOfRank_add3_image_zmodTwo`, `TopologicalAddGroup.not_containsBohrSet_add3_image_without_sum_zero_zmodTwo`: positive and sharpness witnesses on `ZMod 2`.

**Sources**: [Roth 1953](https://doi.org/10.1112/jlms/s1-28.1.104), *On Certain Sets of Integers*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*; [Green & Tao 2010](https://doi.org/10.1007/978-3-642-14444-8_7), *An Arithmetic Regularity Lemma, An Associated Counting Lemma, and Applications*; [Meshulam 1995](https://doi.org/10.1016/0097-3165(95)90024-1), *On subsets of finite abelian groups with no 3-term arithmetic progressions*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*


### Finite-Index Endomorphisms, Compact Bogolyubov, and Triple Sumsets

`PaperLib.Combinatorics.BohrRank.CompactSumsets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BohrRank/CompactSumsets.lean) · 28 public theorems · 1 definitions · 939 lines

This module builds on `PaperLib.Combinatorics.BohrRank.Basic` and `PaperLib.Combinatorics.BohrRank.CompactConvolution` to prove four results on compact abelian groups: (1) topological, Haar-measure, composition, and dual-fiber bounds for finite-index continuous homomorphisms; (2) the compact Bogolyubov theorem for `[0, 1]`-valued functions and measurable sets; (3) the compact Bohr-set image theorem under finite-index continuous homomorphisms; and (4) the compact triple sumset Bohr theorem.

**Main declarations**

- `TopologicalAddGroup.isClosed_range_of_continuous`, `TopologicalAddGroup.isOpen_range_of_finiteIndex`, `TopologicalAddGroup.isOpenMap_of_finiteIndex`, `TopologicalAddGroup.addHaarProb_range_eq_inv_index`, `TopologicalAddGroup.map_addHaarProb_eq_index_smul_restrict`, `TopologicalAddGroup.quasiMeasurePreserving_of_finiteIndex`, `TopologicalAddGroup.ae_comp_of_finiteIndex`, `TopologicalAddGroup.lintegral_comp_le_index_mul`, `TopologicalAddGroup.integral_comp_eq_index_mul_setIntegral`, `TopologicalAddGroup.integral_comp_le_index_mul`: topological and Haar-measure transport along finite-index continuous homomorphisms.
- `TopologicalAddGroup.finiteIndex_comp`, `TopologicalAddGroup.index_comp_le_mul`, `TopologicalAddGroup.finite_fiber_compChar_of_finiteIndex`, `TopologicalAddGroup.ncard_fiber_compChar_le_index`, `TopologicalAddGroup.summable_compChar_of_finiteIndex`, `TopologicalAddGroup.tsum_compChar_le_index_mul`: composition index submultiplicativity and dual pullback fiber and series bounds.
- `TopologicalAddGroup.containsBohrSetOfRank_fourfold_haarRealConv`, `TopologicalAddGroup.containsBohrSetOfRank_fourfold_diff`: compact Bogolyubov theorem.
- `TopologicalAddGroup.bohrImageRankBound`, `TopologicalAddGroup.bohrImageRankBound_def`, `TopologicalAddGroup.containsBohrSetOfRank_image_of_finiteIndex`, `TopologicalAddGroup.ContainsBohrSetOfRank.image_of_finiteIndex`: quantitative Bohr-set image theorem under finite-index continuous homomorphisms.
- `TopologicalAddGroup.exists_containsBohrSetOfRank_haarRealConv_threefold`, `TopologicalAddGroup.exists_containsBohrSetOfRank_haarRealConv_threefold_of_sum_eq_one`: compact triple sumset Bohr theorem.
- `TopologicalAddGroup.addHaarProb_range_zeroEnd_zmodTwo`, `TopologicalAddGroup.ncard_fiber_compChar_zeroEnd_zmodTwo`, `TopologicalAddGroup.containsBohrSetOfRank_fourfold_diff_singleton_one_zmodTwo`, `TopologicalAddGroup.not_containsBohrSetOfRank_singleton_one_zmodTwo`, `TopologicalAddGroup.exists_containsBohrSetOfRank_haarRealConv_threefold_zmodTwo`: concrete positive and negative witnesses on `ZMod 2`.

**Sources**: [Følner 1954](https://doi.org/10.7146/math.scand.a-10389), *Generalization of a theorem of Bogolioùboff to topological groups. With an appendix on Banach mean values in nonabelian groups*; [Ruzsa 1994](https://doi.org/10.1007/bf01876039), *Generalized arithmetical progressions and sumsets*; [Sanders 2012](https://doi.org/10.2140/apde.2012.5.627), *On the Bogolyubov-Ruzsa lemma*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*


### Open Conjectures and Questions on Bohr Sets in Sumsets and Partitions

`PaperLib.Combinatorics.BohrRank.SumsetConjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BohrRank/SumsetConjectures.lean) · 24 public theorems · 10 definitions · 548 lines

Flags: 1 formalization caveat · states conjecture(s)

This module defines canonical invariant-mean upper Banach density for subsets of discrete additive abelian groups via `TauCeti.Mean (Multiplicative G)` and formalizes the central open questions and conjectures on Bohr sets of bounded rank and radius in sumsets and finite partitions of abelian groups:

1. **Katznelson--Ruzsa question** (`KatznelsonRuzsaGroupQuestion`, `KatznelsonRuzsaQuestion`): whether every finite partition of `ℤ` (or an additive abelian group `G` with a topology) contains a cell `A_i` whose difference set `A_i - A_i` contains a Bohr set (Katznelson 2001; Ruzsa 2009).
2. **Multi-term endomorphism density and partition conjectures** (`BohrEndomorphismDensityConjecture`, `BohrEndomorphismPartitionConjecture`): generalizations of Bergelson--Ruzsa (2009), Griesmer (2022), and Le--Lê (2023) to `d ≥ 3` finite-index endomorphisms on arbitrary discrete abelian groups.
3. **Noncommuting triple questions, linear rank bounds, and single-element shift questions** (`BohrNoncommutingTripleDensityQuestion`, `BohrNoncommutingTriplePartitionQuestion`, `BohrSumsetLinearRankBoundQuestion`, `BohrSingleElementPartitionQuestion`).

**Main declarations**

- `TopologicalAddGroup.invariantMeanIndicator`, `TopologicalAddGroup.invariantMeanDensity`, `TopologicalAddGroup.invariantMeanDensity_def`, `TopologicalAddGroup.invariantMeanDensity_nonneg`, `TopologicalAddGroup.invariantMeanDensity_le_one`, `TopologicalAddGroup.invariantMeanDensity_empty`, `TopologicalAddGroup.invariantMeanDensity_univ`, `TopologicalAddGroup.invariantMeanDensity_mono`, `TopologicalAddGroup.invariantMeanDensity_pos_iff`: invariant-mean upper Banach density on discrete additive abelian groups.
- `TopologicalAddGroup.KatznelsonRuzsaGroupQuestion`, `TopologicalAddGroup.KatznelsonRuzsaQuestion`, `TopologicalAddGroup.BohrEndomorphismDensityConjecture`, `TopologicalAddGroup.BohrEndomorphismPartitionConjecture`, `TopologicalAddGroup.BohrNoncommutingTripleDensityQuestion`, `TopologicalAddGroup.BohrNoncommutingTriplePartitionQuestion`, `TopologicalAddGroup.BohrSumsetLinearRankBoundQuestion`, `TopologicalAddGroup.BohrSingleElementPartitionQuestion` (and `_def`/`_iff` lemmas): canonical open conjecture and question `Prop` predicates.
- `TopologicalAddGroup.containsBohrSet_diff_of_cover_fin_one`, `TopologicalAddGroup.isBohrSetOfRank_singleton_zero_zmod`, `TopologicalAddGroup.katznelsonRuzsaGroupQuestion_zmod`, `TopologicalAddGroup.exists_four_endomorphisms_int_sum_zero_not_finiteIndex_pair`: unconditional base-case, finite cyclic group, and `d = 4` non-reductibility theorems under standard Lean axioms.

**Literature-linked results**

- *conjecture, exact match* — Open Katznelson-Ruzsa question parameterized by a topological additive abelian group, asking whether every finite partition has a cell whose difference set contains a Bohr set. (1 declaration; Katznelson 2001; Bergelson & Ruzsa 2009)
- *conjecture, exact match* — Open Katznelson-Ruzsa question on the integers asking whether every finite partition has a cell whose difference set contains a Bohr set. (1 declaration; Katznelson 2001; Bergelson & Ruzsa 2009)
- *conjecture, close match* — Open multi-term density conjecture predicting uniform bounded-rank Bohr sets inside finite-index endomorphism sumsets of positive invariant-mean density sets. (1 declaration; Bergelson & Ruzsa 2009; Følner 1954)
- *conjecture, close match* — Open Rado-type partition analogue predicting uniform bounded-rank Bohr sets in multi-term finite-index endomorphism sumsets of a monochromatic cell. (1 declaration; Bergelson & Ruzsa 2009; Katznelson 2001)
- *conjecture, close match* — Open question asking whether commutativity can be dropped from the uniform Bohr-set density theorem for three finite-index endomorphisms summing to zero. (1 declaration; Bergelson & Ruzsa 2009; Følner 1954)
- *conjecture, close match* — Open question asking whether commutativity can be dropped from the uniform Bohr-set partition theorem for triple endomorphism combinations. (1 declaration; Bergelson & Ruzsa 2009; Katznelson 2001)
- *conjecture, close match* — Open question asking whether triple sumsets of positive-density sets with a partition cell always contain a Bohr set of rank linear in the inverse density product. (1 declaration; Bergelson & Ruzsa 2009; Sanders 2012)
- *conjecture, close match* — Open single-element shift partition question asking whether some shift from a positive-density set plus another positive-density set and a partition cell contains a Bohr set. (1 declaration; Bergelson & Ruzsa 2009; Katznelson 2001)

**Sources**: [Følner 1954](https://doi.org/10.7146/math.scand.a-10389), *Generalization of a theorem of Bogolioùboff to topological groups. With an appendix on Banach mean values in nonabelian groups*; [Katznelson 2001](https://doi.org/10.1007/s004930100019), *Chromatic Numbers of Cayley Graphs on Z and Recurrence*; [Bergelson & Ruzsa 2009](https://doi.org/10.1007/s11856-009-0100-3), *Sumsets in difference sets*; [Sanders 2012](https://doi.org/10.2140/apde.2012.5.627), *On the Bogolyubov-Ruzsa lemma*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*


### Trilinear Correlation Averages, Uniformity Estimates, and Bohr Stability

`PaperLib.Combinatorics.BohrRank.TrilinearUniformity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BohrRank/TrilinearUniformity.lean) · 8 public theorems · 2 definitions · 878 lines

This module builds on `PaperLib.Combinatorics.BohrRank.BohrRegularity` and `PaperLib.Combinatorics.BohrRank.CompactSumsets` to establish Fourier uniformity estimates and Bohr-set stability for compact-group trilinear correlation averages along finite-index continuous endomorphisms:

1. Complex and real trilinear correlation averages (`TopologicalAddGroup.haarTrilinearAvg` and `TopologicalAddGroup.haarRealTrilinearAvg`), their real-to-complex compatibility bridge, and the shifted-variable identity when `φ₁ + φ₂ + φ₃ = 0`.
2. Quantitative trilinear Fourier uniformity estimates in each of the three arguments (`norm_haarTrilinearAvg_le_third`, `norm_haarTrilinearAvg_le_first`, `norm_haarTrilinearAvg_le_second`) controlled by the square root of the product of range indices and the $L^2$ norms of the remaining two factors.
3. Quantitative Bohr-set stability (`containsBohrSetOfRank_roth_integral_of_zero_pos`): positivity of the diagonal correlation average at `0` propagates to a Bohr-`(k, η)` neighborhood whose rank and radius depend only on the lower bound and the range indices.

**Main declarations**

- `TopologicalAddGroup.haarTrilinearAvg`, `TopologicalAddGroup.haarTrilinearAvg_def`, `TopologicalAddGroup.haarRealTrilinearAvg`, `TopologicalAddGroup.haarRealTrilinearAvg_def`, `TopologicalAddGroup.ofReal_haarRealTrilinearAvg`, `TopologicalAddGroup.haarRealTrilinearAvg_shifted`: complex and real trilinear correlation averages and change-of-variables identities.
- `TopologicalAddGroup.norm_haarTrilinearAvg_le_third`, `TopologicalAddGroup.norm_haarTrilinearAvg_le_first`, `TopologicalAddGroup.norm_haarTrilinearAvg_le_second`: trilinear Fourier uniformity bounds via Parseval and finite-index dual fiber counting.
- `TopologicalAddGroup.containsBohrSetOfRank_roth_integral_of_zero_pos`: Bohr-set stability of positive trilinear correlation averages around `0`.

**Sources**: [Roth 1953](https://doi.org/10.1112/jlms/s1-28.1.104), *On Certain Sets of Integers*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*; [Green & Tao 2010](https://doi.org/10.1007/978-3-642-14444-8_7), *An Arithmetic Regularity Lemma, An Associated Counting Lemma, and Applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*


