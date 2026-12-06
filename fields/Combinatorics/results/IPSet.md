# IP Set

Area `PaperLib.Combinatorics.IPSet` of DeepMind's PaperLib: 12 modules, 453 public theorems, 84 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostIP` | 53 | Almost-`IP*`, Almost-`IP_0*`, Syndeticity, `IP`-Limits, and Hierarchy Separation Witnesses |
| `Basic` | 51 | Semigroup `IP`, `IP_r`, `IP*`, and `IP_r*` Families, Hindman Filter, and Hierarchy Separation |
| `BergelsonRobertson` | 15 | Bergelson--Robertson Quantitative Finset `IP_r*` Intersection Theorem |
| `DeltaSet` | 40 | Positive Difference Sets, `Δ_r` and `Δ_r*` Families, Return Times, and Banach Density Differences |
| `Dynamical` | 16 | Dynamical `IP*` Sets of Measure-Preserving Semigroup Actions |
| `FinsetUnion` | 83 | Ordered Finite Unions, Finset `IP_r*` Families, and Partition Regularity |
| `MillikenTaylor` | 26 | Milliken--Taylor Systems, Coefficient String Equivalence, and Ultrafilter Identities |
| `Multiplicative` | 56 | Multiplicative and Injective-Sequence `IP` Families, Right Extensions, and Prefix Exhaustion |
| `NormDivergent` | 70 | Norm-Divergent `IP` / `IP*`, Distinct-Generator `IP_0*`, and Integer `Δ_r*` Bridges |
| `StoneCech` | 24 | Stone--Čech Idempotent Characterizations, Combined Configurations, and Shift Non-Invariance |
| `StronglyProductive` | 14 | Strongly Productive and Strongly Summable Ultrafilters |
| `StronglySummableGrowth` | 5 | Equivalence of Strongly Summable Existence on `ℤ` and `ℕ+` and Exponential FS-Growth |

### Almost-`IP*`, Almost-`IP_0*`, Syndeticity, `IP`-Limits, and Hierarchy Separation Witnesses

`PaperLib.Combinatorics.IPSet.AlmostIP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/AlmostIP.lean) · 53 public theorems · 13 definitions · 1,194 lines

Flags: 1 formalization caveat

This module builds on `PaperLib.Combinatorics.IPSet.NormDivergent` to develop almost-`IP*` families modulo zero upper Banach density sets on `Fin d → ℤ`, `IP`-limits along the tail filter of finite nonempty subsets of `ℕ`, and concrete separation witnesses across the `IP*` hierarchy:

1. **Almost-`IP*` and almost-`IP_0*` (`Set.IsAlmostIPStar`, `Set.IsAlmostIP0Star`)**: subsets `E : Set (Fin d → ℤ)` becoming norm-divergent `IP*` (resp. `IP_0*`) after adjoining a set `F` with `Dynamics.upperBanachDensityZN F = 0`, subadditivity of `Dynamics.upperBanachDensityZN`, binary and finite intersection closures, and the proper filters `Set.almostIPStarFilter` and `Set.almostIP0StarFilter` (`0 < d`).
2. **Syndeticity and positive upper Banach density**: unconditional proofs that every `Set.IsAddSyndeticSet` in `Fin d → ℤ` has positive `Dynamics.upperBanachDensityZN`, that `Set.IsAddSyndeticSet` persists after deleting a set of upper Banach density `0`, and that every `Set.IsNormDivIPStar`, `Set.IsIP0Star`, `Set.IsAlmostIPStar`, and `Set.IsAlmostIP0Star` subset of `Fin d → ℤ` (`0 < d`) is additively syndetic (`Set.IsAddSyndeticSet`) and has strictly positive upper Banach density.
3. **`IP`-limits (`Combinatorics.ipTailFilter`, `Combinatorics.HasIPLim`, `Combinatorics.ipLim`)**: the nontrivial, countably generated tail filter over nonempty `Finset ℕ`, metric `ε`--`k_ε` and `Finset.min'` characterizations, Hausdorff uniqueness (`Combinatorics.HasIPLim.unique`), and preservation by continuous maps (`Combinatorics.HasIPLim.comp_continuous`).
4. **Concrete separation witnesses on `Fin d → ℤ` (`0 < d`)**: `Set.evenFirstCoordSet` and `Set.oddFirstCoordSet` (separating `IsAddSyndeticSet` from `IsAlmostIPStar`), punctured `{0}ᶜ` (separating `IsIP0Star` from `IsIPStar`), `Set.twoPowTwoValComplZn` (separating `IsNormDivIPStar` from `IsIP0Star`), and `(Set.lacunaryPowFourIPSet d hd)ᶜ` (separating `IsAlmostIP0Star` / `IsAlmostIPStar` from `IsNormDivIPStar`).

**Main declarations**

- `Set.IsAlmostIPStar`, `Set.IsAlmostIP0Star`, `Set.IsAlmostIPStar.inter`, `Set.IsAlmostIP0Star.inter`, `Set.almostIPStarFilter`, `Set.almostIP0StarFilter`.
- `Set.isAddSyndeticSet_iff_exists_finset_add_singleton_eq_univ`, `Set.IsAddSyndeticSet.upperBanachDensityZN_pos`, `Set.IsAddSyndeticSet.of_union_upperBanachDensityZN_eq_zero`, `Set.IsNormDivIPStar.isAddSyndeticSet`, `Set.IsIP0Star.isAddSyndeticSet`, `Set.IsAlmostIPStar.isAddSyndeticSet`, `Set.IsAlmostIP0Star.isAddSyndeticSet`, `Set.IsAlmostIPStar.upperBanachDensityZN_pos`, `Set.IsAlmostIP0Star.upperBanachDensityZN_pos`.
- `Combinatorics.ipTailFilter`, `Combinatorics.ipTailFilter_neBot`, `Combinatorics.ipTailFilter_isCountablyGenerated`, `Combinatorics.HasIPLim`, `Combinatorics.ipLim`, `Combinatorics.hasIPLim_iff_dist`, `Combinatorics.hasIPLim_iff_min'`, `Combinatorics.HasIPLim.unique`, `Combinatorics.HasIPLim.comp_continuous`.
- `Set.evenFirstCoordSet`, `Set.oddFirstCoordSet`, `Set.twoPowTwoValComplZn`, `Set.lacunaryPowFourIPSet`, `Set.exists_isIP0Star_not_isIPStar`, `Set.isNormDivIPStar_and_not_isIP0Star_twoPowTwoValComplZn`, `Set.isAlmostIP0Star_and_not_isNormDivIPStar_compl_lacunaryPowFourIPSet`.

**Literature-linked results**

- *theorem, close match* — Almost-IP* and A-IP_0* filters, IP-limits along the finite-subset tail filter, and strict hierarchy separations on Z^d (53 declarations; Bergelson & Hindman 1990; Furstenberg & Katznelson 1985; Bergelson, Furstenberg & McCutcheon 1996)

**Sources**: [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Furstenberg & Katznelson 1985](https://doi.org/10.1007/bf02792547), *An ergodic Szemerédi theorem for IP-systems and combinatorial theory*; [Bergelson, Furstenberg & McCutcheon 1996](https://doi.org/10.1017/s0143385700010130), *IP-sets and polynomial recurrence*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*


### Semigroup `IP`, `IP_r`, `IP*`, and `IP_r*` Families, Hindman Filter, and Hierarchy Separation

`PaperLib.Combinatorics.IPSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/Basic.lean) · 51 public theorems · 7 definitions · 944 lines

This module develops infinite and bounded finite-sums relations in arbitrary additive semigroups, the families of $\mathrm{IP}$-sets and $\mathrm{IP}_r$-sets, their dual families $\mathrm{IP}^*$ and $\mathrm{IP}_r^*$, the proper $\mathrm{IP}^*$ filter via Hindman's finite-sums theorem, multiplicative dilation invariance in $\mathbb{N}_+$ and $\mathbb{Z}$, and Furstenberg's $2$-adic separation of $\mathrm{IP}^*$ from $\bigcup_{r \ge 1} \mathrm{IP}_r^*$:

1. **Bounded ordered finite sums (`Hindman.FSFin`)**: Inductive finite-sums predicate on `Fin r → S` for any `[AddSemigroup S]` without requiring `0`, structural transport (`FSFin.singleton`, `FSFin.castLE`, `FSFin.toFS`, `FS.map`, `FSFin.map`), and nonempty `Finset`-sum characterizations on `[AddCommMonoid M]` and `ℕ+`.
2. **$\mathrm{IP}$, $\mathrm{IP}_r$, $\mathrm{IP}^*$, and $\mathrm{IP}_r^*$ families (`Set`)**: `Set.IsIPSet`, `Set.IsIPrSet`, `Set.IsIPStar`, `Set.IsIPrStar`, monotonicity and hierarchy inclusions (`IsIPSet.isIPrSet`, `IsIPrStar.isIPStar`), Hindman partition regularity (`Set.hasRamseyProperty_setOf_isIPSet`), finite intersection closure (`IsIPStar.inter`, `IsIPStar.biInter_finset`), and the canonical proper filter `Set.ipStarFilter`.
3. **Multiplicative dilation invariance and Furstenberg separation**: Dilation closure `Set.IsIPStar.smul_pnat` on `ℕ+` and `Set.IsIPStar.smul_int` on `ℤ`, the sharp $\mathrm{IP}_m^*$ threshold for $m \cdot \mathbb{N}_+$, and Furstenberg's $2$-adic valuation set `Set.twoPowTwoValCompl` proving `Set.exists_isIPStar_forall_not_isIPrStar`.

**Main declarations**

- `Hindman.FSFin`, `Hindman.not_fsFin_zero`, `Hindman.FSFin.singleton`, `Hindman.FSFin.castLE`, `Hindman.FSFin.toFS`, `Hindman.FS.map`, `Hindman.FSFin.map`, `Hindman.fs_iff_exists_finsetSum`, `Hindman.fsFin_iff_exists_finsetSum`, `Hindman.fs_pnat_iff_exists_finsetSum`, `Hindman.fsFin_pnat_iff_exists_finsetSum`.
- `Set.IsIPSet`, `Set.IsIPrSet`, `Set.IsIPStar`, `Set.IsIPrStar`, `Set.IsIPSet.isIPrSet`, `Set.IsIPrStar.isIPStar`, `Set.hasRamseyProperty_setOf_isIPSet`, `Set.IsIPStar.inter`, `Set.IsIPStar.biInter_finset`, `Set.ipStarFilter`, `Set.ipStarFilter_neBot`.
- `Set.IsIPStar.smul_pnat`, `Set.zero_mem_of_isIPStar_int`, `Set.isIPStar_pnat_preimage_of_isIPStar_int`, `Set.IsIPStar.smul_int`.
- `Set.isIPrStar_pnat_smul_univ`, `Set.not_isIPrStar_pnat_smul_univ_pred`, `Set.twoPowTwoValCompl`, `Set.not_isIPrStar_twoPowTwoValCompl`, `Set.isIPStar_twoPowTwoValCompl`, `Set.exists_isIPStar_forall_not_isIPrStar`.

**Literature-linked results**

- *theorem, exact match* — Finite-rank IP_r and IP_r* sets and Furstenberg's 2-adic valuation example separating IP* from IP_r* (18 declarations; Furstenberg & Katznelson 1985; Bergelson & Hindman 1990)
- *theorem, exact match* — Ordered finite sums in additive semigroups, IP-sets, IP*-sets, and properness of the dual Hindman IP* filter (33 declarations; Hindman 1974; Bergelson & Hindman 1990)

**Sources**: [Furstenberg & Katznelson 1985](https://doi.org/10.1007/bf02792547), *An ergodic Szemerédi theorem for IP-systems and combinatorial theory*; [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*


### Bergelson--Robertson Quantitative Finset `IP_r*` Intersection Theorem

`PaperLib.Combinatorics.IPSet.BergelsonRobertson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/BergelsonRobertson.lean) · 15 public theorems · 3 definitions · 554 lines

This module proves the quantitative Bergelson--Robertson intersection theorem for finset $\mathrm{IP}_r^*$ families in $\mathcal{P}_f(\mathbb{N})$, $\mathcal{P}_f(\mathbb{N}_+)$, and arbitrary linear orders $\mathcal{P}_f(\alpha)$, together with singleton interval $\mathrm{IP}_r$ witnesses and sharp cardinality-threshold witnesses establishing the optimal product lower bound $l(r, s) \ge r s$:

1. **Bergelson--Robertson quantitative $\mathrm{IP}_r^*$ intersection theorem (`Set`)**: For all $r, s \in \mathbb{N}_+$, there exists $l = l(r, s) \in \mathbb{N}_+$ such that the intersection $A \cap B$ of any finset $\mathrm{IP}_r^*$-set $A$ and finset $\mathrm{IP}_s^*$-set $B$ is a finset $\mathrm{IP}_l^*$-set, proved on `Finset ℕ` via `Ultrafilter.of Filter.atTop`, padded block pullbacks, and finset $\mathrm{IP}^*$ intersection closure (`Set.exists_isFinsetIPrStar_inter_nat`), then transferred to any linear order `α` (`Set.exists_isFinsetIPrStar_inter`) and specialized to `ℕ+` (`Set.exists_isFinsetIPrStar_inter_pnat`).
2. **Singleton interval $\mathrm{IP}_r$-sets and infinite singleton $\mathrm{IP}$-set (`Finset`, `Set`)**: The strictly ordered singleton $r$-tuple `Finset.singletonSeq r` generating $\mathcal{P}_f(\{1, \dots, r\})$ (`Finset.isFinsetIPrSet_orderedFiniteUnionsFin_singletonSeq`, `Finset.mem_orderedFiniteUnionsFin_singletonSeq_iff`) and the infinite singleton sequence `Finset.singletonInfSeq` generating $\mathcal{P}_f(\mathbb{N}_+)$ (`Finset.isFinsetIPSet_orderedFiniteUnions_singletonInfSeq`, `Finset.orderedFiniteUnions_singletonInfSeq_eq`, `Set.isFinsetIPSet_nonempty_pnat`).
3. **Sharp cardinality-threshold witnesses and product lower bound $l(r, s) \ge r s$ (`Set`)**: The cardinality-threshold family $\{L \in \mathcal{P}_f(\mathbb{N}_+) : |L| \ge r\}$ is $\mathrm{IP}_r^*$ (`Set.isFinsetIPrStar_card_ge`) yet fails $\mathrm{IP}_{r - 1}^*$ for $r \ge 2$ (`Set.not_isFinsetIPrStar_card_ge_pred`); splitting at threshold $r s$ yields an $\mathrm{IP}_r^*$-set $A$ and an $\mathrm{IP}_s^*$-set $B$ whose intersection avoids $\mathcal{P}_f(\{1, \dots, r s - 1\})$ (`Set.exists_isFinsetIPrStar_not_isFinsetIPrStar_inter`, `Set.not_isFinsetIPrStar_prod_pred`), forcing $l(r, s) \ge r s$ (`Set.prod_le_of_forall_isFinsetIPrStar_inter`).

**Main declarations**

- `Set.exists_isFinsetIPrStar_inter_nat`, `Set.exists_isFinsetIPrStar_inter`, `Set.exists_isFinsetIPrStar_inter_pnat`.
- `Finset.singletonSeq`, `Finset.singletonSeq_def`, `Finset.isFinsetIPrSet_orderedFiniteUnionsFin_singletonSeq`, `Finset.mem_orderedFiniteUnionsFin_singletonSeq_iff`.
- `Finset.singletonInfSeq`, `Finset.singletonInfSeq_def`, `Finset.isFinsetIPSet_orderedFiniteUnions_singletonInfSeq`, `Finset.orderedFiniteUnions_singletonInfSeq_eq`, `Set.isFinsetIPSet_nonempty_pnat`.
- `Set.isFinsetIPrStar_card_ge`, `Set.not_isFinsetIPrStar_card_ge_pred`, `Set.exists_isFinsetIPrStar_not_isFinsetIPrStar_inter`, `Set.not_isFinsetIPrStar_prod_pred`, `Set.prod_le_of_forall_isFinsetIPrStar_inter`.

**Literature-linked results**

- *theorem, close match* — Quantitative finset IP_r* intersection theorems and sharp cardinality thresholds (15 declarations; Bergelson & Robertson 2016; Bergelson, Furstenberg & McCutcheon 1996)

**Sources**: [Bergelson & Robertson 2016](https://doi.org/10.1017/etds.2014.138), *Polynomial multiple recurrence over rings of integers*; [Bergelson, Furstenberg & McCutcheon 1996](https://doi.org/10.1017/s0143385700010130), *IP-sets and polynomial recurrence*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*


### Positive Difference Sets, `Δ_r` and `Δ_r*` Families, Return Times, and Banach Density Differences

`PaperLib.Combinatorics.IPSet.DeltaSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/DeltaSet.lean) · 40 public theorems · 7 definitions · 760 lines

This module develops positive difference sets $\Delta^+(S)$ in `ℕ+`, the families of $\Delta_r$-sets and $\Delta_r^*$-sets, the inclusion hierarchy $\Delta_r^* \subseteq \mathrm{IP}_r^* \subseteq \mathrm{IP}^*$, and the two canonical dynamical and combinatorial sources of $\mathrm{IP}_r^*$-sets in `(ℤ, +)` (Furstenberg 1981):

1. **Positive difference sets, $\Delta_r$-sets, and $\Delta_r^*$-sets (`Finset`, `Set`)**: `Finset.posDiffSet`, `Set.IsDeltaSet`, `Set.IsDeltaStar`, the `Finset ℕ` characterization `Set.isDeltaStar_iff_forall_finset_nat`, the inclusion `Set.IsIPrSet.isDeltaSet` for $r \ge 2$, and the dual hierarchy `Set.IsDeltaStar.isIPrStar` and `Set.IsDeltaStar.isIPStar` for all `r : ℕ`.
2. **Ergodic return-times sets (`MeasureTheory`)**: `MeasureTheory.returnTimes`, preservation of $\mu$ by integer group iterates `MeasurePreserving.zpow_measurableEquiv`, negation symmetry `MeasureTheory.neg_mem_returnTimes_iff`, and quantitative $\mathrm{IP}_r^*$ / $\mathrm{IP}^*$ recurrence `MeasureTheory.isIPrStar_returnTimes` and `MeasureTheory.isIPStar_returnTimes` at order `⌊1 / μ.real A⌋₊ + 1`.
3. **One-dimensional upper Banach density and self-difference sets (`Int`)**: `Int.upperBanachDensity` specialized from `Dynamics.upperBanachDensityZN`, unit-interval bounds and separation witnesses, and `Int.isIPrStar_sub_self_of_upperBanachDensity_pos`, `Int.isIPStar_sub_self_of_upperBanachDensity_pos`, and `Int.isDeltaStar_sub_self_of_upperBanachDensity_pos` (together with the `r + 1` corollary `Int.isDeltaStar_add_two_sub_self_of_upperBanachDensity_pos`).

**Main declarations**

- `Finset.posDiffSet`, `Finset.mem_posDiffSet_iff_lt_sub`, `Finset.posDiffSet_empty`, `Finset.posDiffSet_singleton`, `Finset.posDiffSet_mono`.
- `Set.IsDeltaSet`, `Set.IsDeltaStar`, `Set.isDeltaStar_iff_forall_finset_nat`, `Set.IsIPrSet.isDeltaSet`, `Set.IsDeltaStar.isIPrStar`, `Set.IsDeltaStar.isIPStar`.
- `MeasureTheory.returnTimes`, `MeasureTheory.MeasurePreserving.zpow_measurableEquiv`, `MeasureTheory.neg_mem_returnTimes_iff`, `MeasureTheory.isIPrStar_returnTimes`, `MeasureTheory.isIPStar_returnTimes`.
- `Int.upperBanachDensity`, `Int.isIPrStar_sub_self_of_upperBanachDensity_pos`, `Int.isIPStar_sub_self_of_upperBanachDensity_pos`, `Int.isDeltaStar_sub_self_of_upperBanachDensity_pos`, `Int.isDeltaStar_add_two_sub_self_of_upperBanachDensity_pos`.

**Literature-linked results**

- *theorem, exact match* — Difference sets Delta and Delta_r*, measure-preserving return-times sets, and positive upper Banach density difference theorems (40 declarations; Furstenberg & Katznelson 1985; Bergelson & Hindman 1990)

**Sources**: [Furstenberg & Katznelson 1985](https://doi.org/10.1007/bf02792547), *An ergodic Szemerédi theorem for IP-systems and combinatorial theory*; [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*


### Dynamical `IP*` Sets of Measure-Preserving Semigroup Actions

`PaperLib.Combinatorics.IPSet.Dynamical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/Dynamical.lean) · 16 public theorems · 1 definitions · 540 lines

This module formalizes dynamical `IP*`-sets (Hindman--Strauss Definition 19.34), their closure and finite-measure equivalence properties, itinerary-factor universe invariance on commutative semigroups, quantitative `IP_r*` / `IP*` inclusion, and Hindman--Strauss Theorem 19.35 on the self-shift property of dynamical `IP*`-sets:

1. **Dynamical `IP*`-sets (`Set.IsDynamicalIPStar`, `Set.IsAddDynamicalIPStar`)**: Defined on any semigroup `S : Type u` (and additively on any `AddSemigroup S`) with ambient probability-space universe `w` via probability-preserving measurable left actions `T : S → X → X` (`∀ s t x, T (s * t) x = T s (T t x)`) and measurable sets `E` of nonzero measure (`{s | μ (E ∩ T s ⁻¹' E) ≠ 0} ⊆ C`).
2. **Closure, finite-measure equivalence, and universe invariance**: `Set.isDynamicalIPStar_univ`, `Set.IsDynamicalIPStar.mono`, `Set.IsDynamicalIPStar.inter` (via product probability actions), equivalence with nonzero finite-measure actions (`Set.isDynamicalIPStar_iff_exists_isFiniteMeasure`), and universe invariance on commutative semigroups (`Set.IsDynamicalIPStar.ulift`, `Set.isDynamicalIPStar_iff_max`, `Set.isDynamicalIPStar_iff_zero`) via measurable itinerary pushforwards to `WithOne S → Bool`.
3. **Quantitative `IP_r*` inclusion and self-shift closure**:
- `MeasureTheory.isMulIPrStar_semigroupReturnTimes`: `{s | μ (E ∩ T s ⁻¹' E) ≠ 0}` is a multiplicative `IP_r*`-set for `r = ⌊1 / μ.real E⌋₊ + 1` on any (not necessarily commutative) semigroup `S`.
- `Set.IsDynamicalIPStar.exists_isMulIPrStar`, `Set.IsDynamicalIPStar.isMulIPStar`, `Set.IsDynamicalIPStar.isInjMulIPStar`, and `Set.not_isDynamicalIPStar_empty`.
- Hindman--Strauss Theorem 19.35 (`Set.IsDynamicalIPStar.exists_subset_forall_leftPreimageSet` and `Set.IsDynamicalIPStar.isDynamicalIPStar_setOf_leftPreimageSet`): every dynamical `IP*`-set `B` contains a dynamical `IP*`-set `C ⊆ B` such that `Set.leftPreimageSet s C` (and hence `Set.leftPreimageSet s B`) is a dynamical `IP*`-set for every `s ∈ C`.

**Main declarations**

- `Set.IsDynamicalIPStar`, `Set.IsAddDynamicalIPStar`, `Set.isDynamicalIPStar_def`, `Set.isDynamicalIPStar_iff`, `Set.isAddDynamicalIPStar_def`, `Set.isAddDynamicalIPStar_iff`.
- `Set.IsDynamicalIPStar.mono`, `Set.isDynamicalIPStar_univ`, `Set.IsDynamicalIPStar.inter`, `Set.isDynamicalIPStar_iff_exists_isFiniteMeasure`, `Set.IsDynamicalIPStar.ulift`, `Set.isDynamicalIPStar_iff_max`, `Set.isDynamicalIPStar_iff_zero`.
- `MeasureTheory.isMulIPrStar_semigroupReturnTimes`, `Set.IsDynamicalIPStar.exists_isMulIPrStar`, `Set.IsDynamicalIPStar.isMulIPStar`, `Set.IsDynamicalIPStar.isInjMulIPStar`, `Set.not_isDynamicalIPStar_empty`.
- `Set.IsDynamicalIPStar.exists_subset_forall_leftPreimageSet`, `Set.IsDynamicalIPStar.isDynamicalIPStar_setOf_leftPreimageSet`.

**Literature-linked results**

- *theorem, close match* — Dynamical IP*-sets defined via probability-preserving semigroup actions and return-time inclusions into IP_r* and injective IP* (16 declarations; Bergelson & Hindman 1990; Furstenberg & Katznelson 1985)

**Sources**: [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Furstenberg & Katznelson 1985](https://doi.org/10.1007/bf02792547), *An ergodic Szemerédi theorem for IP-systems and combinatorial theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*


### Ordered Finite Unions, Finset `IP_r*` Families, and Partition Regularity

`PaperLib.Combinatorics.IPSet.FinsetUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/FinsetUnion.lean) · 83 public theorems · 12 definitions · 1,268 lines

This module develops ordered finite unions of strictly increasing blocks in a linear order, the families of $\mathrm{IP}$, $\mathrm{IP}_r$, $\mathrm{IP}^*$, and $\mathrm{IP}_r^*$ subsets of finite sets, block-union composition and order transport, and strong partition regularity of ordered finite unions via binary-support idempotent ultrafilters:

1. **Ordered finite unions, block-union composition, and order transport (`Finset`)**: Infinite and $r$-bounded ordered finite-unions families `Finset.orderedFiniteUnions` and `Finset.orderedFiniteUnionsFin`, `biUnion` characterizations, block-order lemmas (`Finset.max'_lt_min'_iff`, `Finset.disjoint_of_forall_lt`), block-union composition (`Finset.forall_lt_biUnion_of_max'_lt_min'`, `Finset.orderedFiniteUnions_biUnion_eq`, `Finset.orderedFiniteUnions_biUnion_subset`, `Finset.orderedFiniteUnionsFin_biUnion_eq`, `Finset.orderedFiniteUnionsFin_biUnion_subset`), and order transport along `OrderEmbedding` and `OrderIso` (including `Finset.pnatOrderIsoNat` and `Finset.natOrderIsoPNat`).
2. **Finset $\mathrm{IP}$, $\mathrm{IP}_r$, $\mathrm{IP}^*$, and $\mathrm{IP}_r^*$ families**: `Set.IsFinsetIPSet`, `Set.IsFinsetIPrSet`, `Set.IsFinsetIPStar`, and `Set.IsFinsetIPrStar` defined via inclusion $\mathrm{FU}(H) \subseteq B$ and $\mathrm{FU}_r(H) \subseteq B$, upward closedness, properness, hierarchy inclusions (`Set.IsFinsetIPrSet.anti_r`, `Set.IsFinsetIPSet.isFinsetIPrSet`, `Set.IsFinsetIPrStar.mono_r`, `Set.IsFinsetIPrStar.isFinsetIPStar`), block-sequence characterizations, and order-isomorphism invariance.
3. **Binary-support isomorphism, partition regularity, and the finset $\mathrm{IP}^*$ filter**: The binary-support map `Finset.binarySupport` sending $S \mapsto \sum_{k \in S} 2^k$, $2$-adic tail membership in idempotent ultrafilters on $\mathbb{N}_+$, strong partition regularity `Finset.exists_orderedFiniteUnions_mono_of_finite`, `Finset.exists_orderedFiniteUnions_mono_of_finite_of_linearOrder`, and `Finset.exists_orderedFiniteUnions_mono_of_finite_pnat`, the Ramsey property `Set.hasRamseyProperty_setOf_isFinsetIPSet`, finite intersection closure (`Set.IsFinsetIPStar.inter_nat`, `Set.IsFinsetIPStar.inter`, `Set.IsFinsetIPStar.biInter_finset`), and the proper filter `Set.finsetIPStarFilter`.

**Main declarations**

- `Finset.orderedFiniteUnions`, `Finset.orderedFiniteUnions_eq_biUnion`, `Finset.nonempty_of_mem_orderedFiniteUnions`, `Finset.mem_orderedFiniteUnions_self`, `Finset.orderedFiniteUnionsFin`, `Finset.orderedFiniteUnionsFin_eq_biUnion`, `Finset.nonempty_of_mem_orderedFiniteUnionsFin`, `Finset.mem_orderedFiniteUnionsFin_self`, `Finset.max'_lt_min'_iff`, `Finset.disjoint_of_forall_lt`.
- `Finset.forall_lt_biUnion_of_max'_lt_min'`, `Finset.orderedFiniteUnions_biUnion_eq`, `Finset.orderedFiniteUnions_biUnion_subset`, `Finset.orderedFiniteUnionsFin_biUnion_eq`, `Finset.orderedFiniteUnionsFin_biUnion_subset`, `Finset.min'_map_orderEmbedding`, `Finset.max'_map_orderEmbedding`, `Finset.orderedFiniteUnions_map_orderEmbedding`, `Finset.orderedFiniteUnionsFin_map_orderEmbedding`, `Finset.pnatOrderIsoNat`, `Finset.natOrderIsoPNat`.
- `Set.IsFinsetIPSet`, `Set.IsFinsetIPSet.mono`, `Set.IsFinsetIPSet.nonempty`, `Set.not_isFinsetIPSet_empty`, `Set.isFinsetIPSet_univ`, `Set.isUpward_setOf_isFinsetIPSet`, `Set.isProper_setOf_isFinsetIPSet`, `Set.IsFinsetIPrSet`, `Set.IsFinsetIPrSet.mono`, `Set.IsFinsetIPrSet.anti_r`, `Set.IsFinsetIPSet.isFinsetIPrSet`, `Set.isFinsetIPrSet_zero_empty`, `Set.isFinsetIPrSet_zero`.
- `Set.IsFinsetIPStar`, `Set.IsFinsetIPStar.mono`, `Set.isFinsetIPStar_univ`, `Set.not_isFinsetIPStar_empty`, `Set.IsFinsetIPStar.nonempty`, `Set.isFinsetIPStar_iff_forall_orderedFiniteUnions`, `Set.IsFinsetIPrStar`, `Set.IsFinsetIPrStar.mono`, `Set.IsFinsetIPrStar.mono_r`, `Set.IsFinsetIPrStar.isFinsetIPStar`, `Set.not_isFinsetIPrStar_zero`, `Set.isFinsetIPrStar_univ`, `Set.isFinsetIPrStar_iff_forall_orderedFiniteUnionsFin`, `Set.IsFinsetIPSet.map_orderEmbedding`, `Set.IsFinsetIPrSet.map_orderEmbedding`, `Set.isFinsetIPSet_image_orderIso`, `Set.isFinsetIPrSet_image_orderIso`, `Set.isFinsetIPStar_image_orderIso`, `Set.isFinsetIPrStar_image_orderIso`.
- `Finset.binarySupport`, `Finset.binarySupport_pos`, `Finset.binarySupport_injective`, `Finset.exists_finset_binarySupport`, `Finset.binarySupport_union_of_disjoint`, `Finset.pow_two_dvd_binarySupport_iff`, `Finset.pow_two_le_binarySupport`, `Finset.binarySupport_lt_pow_two_succ`, `Finset.max'_lt_min'_iff_binarySupport`.
- `Finset.exists_orderedFiniteUnions_mono_of_finite`, `Finset.exists_orderedFiniteUnions_mono_of_finite_of_linearOrder`, `Finset.exists_orderedFiniteUnions_mono_of_finite_pnat`, `Set.hasRamseyProperty_setOf_isFinsetIPSet`, `Set.IsFinsetIPStar.inter_nat`, `Set.IsFinsetIPStar.inter`, `Set.IsFinsetIPStar.biInter_finset`, `Set.finsetIPStarFilter`, `Set.mem_finsetIPStarFilter_iff`, `Set.finsetIPStarFilter_neBot`.

**Literature-linked results**

- *theorem, exact match* — Ordered finite unions of disjoint finite sets, finset IP and IP_r families, binary-support equivalence with additive IP-sets, and the finset IP* filter (83 declarations; Hindman 1974; Milliken 1975; Taylor 1976)

**Sources**: [Hindman 1974](https://doi.org/10.1016/0097-3165(74)90023-5), *Finite sums from sequences within cells of a partition of N*; [Milliken 1975](https://doi.org/10.1016/0097-3165(75)90039-4), *Ramsey's theorem with sums or unions*; [Taylor 1976](https://doi.org/10.1016/0097-3165(76)90058-3), *A canonical partition relation for finite subsets of ω*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*


### Milliken--Taylor Systems, Coefficient String Equivalence, and Ultrafilter Identities

`PaperLib.Combinatorics.IPSet.MillikenTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/MillikenTaylor.lean) · 26 public theorems · 6 definitions · 868 lines

This module develops the ultrafilter algebra of finite signed combinations of a fixed idempotent ultrafilter, reduced coefficient strings and their canonical normal forms, Milliken--Taylor combinatorial block-sum systems, and the equivalence between string equivalence and idempotent ultrafilter identities on $\mathbb{Z}$ and $\mathbb{N}_+$ (all under standard Lean axioms):

1. **Monoid structures on `Ultrafilter S` (`PaperLib.UltrafilterSemigroup`)**: Scoped identity elements `instZero` (`pure 0`), `instOne` (`pure 1`), and monoid structures `instAddMonoid` and `instMonoid` extending the scoped semigroup operations.
2. **Coefficient string combinations (`Ultrafilter`)**: `Ultrafilter.stringCombo` sending a list `σ : List ℤ` and an ultrafilter `U : Ultrafilter G` to the iterated Stone--Čech sum $\sum_i a_i \cdot U$, together with its structural API and invariance `Ultrafilter.stringCombo_congr_of_stringEquiv` under `List.StringEquiv` when `U + U = U`.
3. **String equivalence and canonical reduction (`List`)**: `List.StringEquiv` generated by dropping/inserting `0` and collapsing/duplicating adjacent equal entries, the normal-form predicate `List.IsReduced`, and the linear-time normalizer `List.reduceString` proving uniqueness of reduced representatives (`List.StringEquiv.eq_of_isReduced`).
4. **Milliken--Taylor systems and equivalence theorem (`Set`, `List`)**: `Set.millikenTaylorSystem`, membership in `Ultrafilter.stringCombo σ U` when `U` concentrates on all tail `FS`-sets of `x` (`Set.millikenTaylorSystem_mem_stringCombo`), and the `TFAE` theorem `List.stringEquiv_tfae` characterizing `σ.StringEquiv τ` by equality of `U.stringCombo` across all additive idempotents on `ℤ` or `ℕ+`.

**Main declarations**

- `PaperLib.UltrafilterSemigroup.instZero`, `PaperLib.UltrafilterSemigroup.instOne`, `PaperLib.UltrafilterSemigroup.instAddMonoid`, `PaperLib.UltrafilterSemigroup.instMonoid`.
- `Ultrafilter.pure_zero`, `Ultrafilter.pure_one`, `Ultrafilter.stringCombo`, `Ultrafilter.stringCombo_def`, `Ultrafilter.stringCombo_nil`, `Ultrafilter.stringCombo_cons`, `Ultrafilter.stringCombo_append`, `Ultrafilter.stringCombo_singleton`, `Ultrafilter.stringCombo_congr_of_stringEquiv`.
- `List.StringEquiv`, `List.IsReduced`, `List.isReduced_def`, `List.isReduced_iff`, `List.isReduced_nil`, `List.isReduced_singleton`, `List.isReduced_cons_cons`, `List.reduceString`, `List.reduceString_nil`, `List.reduceString_cons`, `List.isReduced_reduceString`, `List.stringEquiv_reduceString`, `List.reduceString_eq_self_iff_isReduced`, `List.stringEquiv_iff_reduceString_eq`, `List.StringEquiv.eq_of_isReduced`.
- `Set.millikenTaylorSystem`, `Set.millikenTaylorSystem_def`, `Set.mem_millikenTaylorSystem_iff`, `Set.millikenTaylorSystem_mem_stringCombo`.
- `List.stringEquiv_iff_forall_add_self_stringCombo_eq`, `List.stringEquiv_iff_forall_add_self_stringCombo_eq_pnat`, `List.stringEquiv_tfae`.

**Literature-linked results**

- *theorem, exact match* — Reduced coefficient strings, Milliken-Taylor linear block-sum systems, and ultrafilter linear-combination characterizations of string equivalence (26 declarations; Milliken 1975; Taylor 1976; Hindman & Leader 1993)

**Sources**: [Milliken 1975](https://doi.org/10.1016/0097-3165(75)90039-4), *Ramsey's theorem with sums or unions*; [Taylor 1976](https://doi.org/10.1016/0097-3165(76)90058-3), *A canonical partition relation for finite subsets of ω*; [Hindman & Leader 1993](https://doi.org/10.1017/s0963548300000821), *Image Partition Regularity of Matrices*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*


### Multiplicative and Injective-Sequence `IP` Families, Right Extensions, and Prefix Exhaustion

`PaperLib.Combinatorics.IPSet.Multiplicative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/Multiplicative.lean) · 56 public theorems · 9 definitions · 746 lines

This module develops bounded ordered finite products `Hindman.FPFin`, right-extension (`Fin.snoc`) and prefix-exhaustion characterizations for both `FPFin`/`FP` and `FSFin`/`FS`, the multiplicative $\mathrm{IP}$, $\mathrm{IP}_r$, $\mathrm{IP}^*$, and $\mathrm{IP}_r^*$ set families on arbitrary semigroups together with the proper multiplicative Hindman filter `Set.mulIPStarFilter`, and the injective-sequence multiplicative $\mathrm{IP}$ and $\mathrm{IP}^*$ families on `ℕ+`:

1. **Bounded ordered finite products (`Hindman.FPFin`)**: Inductive relation on `Fin r → S` for any `[Semigroup S]`, structural transport via `Additive`/`Multiplicative`, finiteness of `{s | FPFin x s}` and `{s | FSFin x s}`, `Fin.snoc` decomposition, prefix exhaustion of infinite `FP` and `FS` streams, and nonempty `Finset`-product characterizations on `[CommMonoid M]` and `ℕ+`.
2. **Multiplicative `IP`, `IP_r`, `IP*`, and `IP_r*` families (`Set`)**: `Set.IsMulIPSet`, `Set.IsMulIPrSet`, `Set.IsMulIPStar`, `Set.IsMulIPrStar`, hierarchy inclusions, Hindman partition regularity, finite intersection closure, and `Set.mulIPStarFilter`.
3. **Injective-sequence multiplicative `IP` and `IP*` families on `ℕ+` (`Set`)**: `Set.IsInjMulIPSet`, `Set.IsInjMulIPStar`, upward closure, comparison with unrestricted multiplicative families, and the strict-monotonicity (`x_n ≥ 2`) characterization `Set.isInjMulIPSet_iff_exists_strictMono`.

**Main declarations**

- `Hindman.FPFin`, `Hindman.not_fpFin_zero`, `Hindman.FPFin.singleton`, `Hindman.FPFin.castLE`, `Hindman.FPFin.toFP`, `Hindman.FP.map`, `Hindman.FPFin.map`, `Hindman.finite_setOf_fpFin`, `Hindman.finite_setOf_fsFin`, `Hindman.fpFin_snoc_iff`, `Hindman.fsFin_snoc_iff`, `Hindman.fp_iff_exists_fpFin`, `Hindman.fs_iff_exists_fsFin`, `Hindman.fp_iff_exists_finsetProd`, `Hindman.fpFin_iff_exists_finsetProd`, `Hindman.fp_pnat_iff_exists_finsetProd`, `Hindman.fpFin_pnat_iff_exists_finsetProd`.
- `Set.IsMulIPSet`, `Set.IsMulIPrSet`, `Set.IsMulIPStar`, `Set.IsMulIPrStar`, `Set.IsMulIPSet.isMulIPrSet`, `Set.IsMulIPrStar.isMulIPStar`, `Set.hasRamseyProperty_setOf_isMulIPSet`, `Set.IsMulIPStar.inter`, `Set.IsMulIPStar.biInter_finset`, `Set.mulIPStarFilter`, `Set.mulIPStarFilter_neBot`.
- `Set.IsInjMulIPSet`, `Set.IsInjMulIPStar`, `Set.IsInjMulIPSet.isMulIPSet`, `Set.IsMulIPStar.isInjMulIPStar`, `Set.isInjMulIPSet_iff_exists_strictMono`.

**Literature-linked results**

- *theorem, close match* — Ordered finite products in general semigroups, multiplicative IP and IP* filters, and injective-sequence multiplicative IP-sets in N+ (56 declarations; Bergelson & Hindman 1990; Hindman, Leader & Strauss 2003)

**Sources**: [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Hindman, Leader & Strauss 2003](https://doi.org/10.1017/s0963548303005716), *Open Problems in Partition Regularity*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*


### Norm-Divergent `IP` / `IP*`, Distinct-Generator `IP_0*`, and Integer `Δ_r*` Bridges

`PaperLib.Combinatorics.IPSet.NormDivergent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/NormDivergent.lean) · 70 public theorems · 11 definitions · 1,168 lines

This module develops norm-divergent Hindman theory on integer lattices `Fin d → ℤ` together with distinct-generator finite-sums hierarchies `IP_r`, `IP_0`, `IP_r*`, and `IP_0*` in additive semigroups and commutative groups:

1. **Norm-divergent `IP` and `IP*` sets on `Fin d → ℤ` (`Set.IsNormDivIPSet`, `Set.IsNormDivIPStar`)**: finite-sums sets generated by sequences `x : Stream' (Fin d → ℤ)` satisfying `Tendsto (‖x.get ·‖) atTop atTop`, Stone--Čech characterizations via nonprincipal additive idempotent ultrafilters `p ∈ Ultrafilter.remainderSet (Fin d → ℤ)`, norm-divergent Hindman's theorem (`Set.IsNormDivIPSet.or_of_union`), the finite intersection property (`Set.IsNormDivIPStar.inter`), and the proper filter `Set.normDivIPStarFilter` (`0 < d`).
2. **Distinct-generator `IP_r`, `IP_0`, `IP_r*`, and `IP_0*` sets and `Δ_r*` bridges**: `Set.IsDistinctIPrSet`, `Set.IsDistinctIPrStar`, `Set.IsIP0Set`, `Set.IsIP0Star`, the quantitative finite-intersection theorem `Set.IsDistinctIPrStar.exists_inter` and `Set.IsIP0Star.inter` via `Combinatorics.exists_finiteUnions_ramsey` and injective subset-sum extraction `Finset.exists_subset_injective_sum_addCommGroup` in arbitrary `AddCommGroup`s, the hierarchy inclusion `Set.IsIP0Star.isNormDivIPStar`, and the integer `Δ_r*` bridge `Set.IsIntDeltaStar`.

**Main declarations**

- `Set.IsNormDivIPSet`, `Set.IsNormDivIPStar`, `Set.isNormDivIPSet_iff_exists_remainder_idempotent`, `Set.isNormDivIPStar_iff_forall_remainder_idempotent`, `Set.isIPStar_pi_int_iff_isNormDivIPStar`, `Set.IsNormDivIPSet.or_of_union`, `Set.IsNormDivIPStar.inter`, `Set.normDivIPStarFilter`.
- `Finset.exists_subset_injective_sum_addCommGroup`, `Set.IsDistinctIPrSet`, `Set.IsDistinctIPrStar`, `Set.IsIP0Set`, `Set.IsIP0Star`, `Set.IsDistinctIPrStar.exists_inter`, `Set.IsIP0Star.inter`, `Set.ip0StarFilter`, `Set.IsIP0Star.isNormDivIPStar`, `Set.IsIntDeltaStar`, `Set.IsIntDeltaStar.isIPrStar`, `Set.IsDeltaStar.isIntDeltaStar`.

**Literature-linked results**

- *theorem, close match* — Norm-divergent IP and IP* sets on Z^d, distinct-generator IP_r sets, and IP_0 / Delta* hierarchy bridges (70 declarations; Bergelson & Hindman 1990; Furstenberg & Katznelson 1985)

**Sources**: [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Furstenberg & Katznelson 1985](https://doi.org/10.1007/bf02792547), *An ergodic Szemerédi theorem for IP-systems and combinatorial theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*


### Stone--Čech Idempotent Characterizations, Combined Configurations, and Shift Non-Invariance

`PaperLib.Combinatorics.IPSet.StoneCech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/StoneCech.lean) · 24 public theorems · 5 definitions · 1,040 lines

This module develops the ultrafilter algebra behind additive, multiplicative, and injective-sequence multiplicative `IP` and `IP*` families, Bergelson--Hindman's combined sum-and-product theorem for `IP*`-sets in `ℕ+`, the multiplicative left-ideal structure of `closure {p : Ultrafilter ℕ+ | p + p = p}`, and Hindman--Strauss's Theorem 16.32 on additive shift non-invariance of `IP*`-sets:

1. **Idempotent ultrafilter characterizations (`Hindman`, `Set`, `Ultrafilter`)**:
- Tail-drop idempotent ultrafilter lemmas `Hindman.exists_idempotent_ultrafilter_forall_drop_fp` and `Hindman.exists_idempotent_ultrafilter_forall_drop_fs`.
- Exact Stone--Čech characterizations `Set.isMulIPSet_iff_exists_idempotent_ultrafilter`, `Set.isIPSet_iff_exists_idempotent_ultrafilter`, `Set.isMulIPStar_iff_forall_idempotent_ultrafilter`, and `Set.isIPStar_iff_forall_idempotent_ultrafilter`.
- Nonprincipality of additive idempotents on `ℕ+` (`Ultrafilter.mem_remainderSet_of_add_self`), nonprincipal multiplicative idempotent characterizations of `Set.IsInjMulIPSet` and `Set.IsInjMulIPStar`, and the `pure (1 : ℕ+)` distinction between `Set.IsMulIPStar` and `Set.IsInjMulIPStar`.
2. **Sum subsystems and Bergelson--Hindman's combined theorem (`Hindman`, `Set`)**:
- `Hindman.IsSumSubsystem`, finite-sums containment `Hindman.IsSumSubsystem.fs_subset`, multiplicative preimage invariance `Set.IsIPStar.leftPreimageSet_mul_pnat`, and `Set.IsIPStar.exists_isSumSubsystem_fs_union_fp_subset`.
3. **Closure of additive idempotents in `(βℕ+, ·)` (`Ultrafilter`)**:
- `Ultrafilter.addIdempotentSet`, inclusion of its closure in `Ultrafilter.remainderSet ℕ+`, multiplicative left-ideal property `Ultrafilter.isLeftIdeal_closure_addIdempotentSet_pnat`, and `Ultrafilter.exists_mem_closure_addIdempotentSet_and_mul_self_pnat`.
4. **Additive shift non-invariance of `IP*`-sets (`Set`)**:
- Hindman--Strauss Theorem 16.32 (`Set.exists_isIPStar_forall_not_isIPStar_leftAddPreimageSet`), proved via explicit dyadic exponent coding.

**Main declarations**

- `Hindman.exists_idempotent_ultrafilter_forall_drop_fp`, `Hindman.exists_idempotent_ultrafilter_forall_drop_fs`.
- `Set.isMulIPSet_iff_exists_idempotent_ultrafilter`, `Set.isIPSet_iff_exists_idempotent_ultrafilter`, `Set.isMulIPStar_iff_forall_idempotent_ultrafilter`, `Set.isIPStar_iff_forall_idempotent_ultrafilter`.
- `Ultrafilter.mem_remainderSet_of_add_self_pnat`, `Ultrafilter.pure_one_mul_self_pnat`, `Set.isInjMulIPSet_iff_exists_remainder_idempotent`, `Set.isInjMulIPStar_iff_forall_remainder_idempotent`, `Set.isMulIPStar_pnat_iff_isInjMulIPStar`, `Set.not_isInjMulIPSet_singleton_one`, `Set.isInjMulIPStar_compl_singleton_one`.
- `Hindman.IsSumSubsystem`, `Hindman.IsSumSubsystem.fs_subset`, `Set.IsIPStar.leftPreimageSet_mul_pnat`, `Set.IsIPStar.exists_isSumSubsystem_fs_union_fp_subset`.
- `Ultrafilter.addIdempotentSet`, `Ultrafilter.closure_addIdempotentSet_subset_remainderSet_pnat`, `Ultrafilter.isLeftIdeal_closure_addIdempotentSet_pnat`, `Ultrafilter.exists_mem_closure_addIdempotentSet_and_mul_self_pnat`.
- `Set.exists_isIPStar_forall_not_isIPStar_leftAddPreimageSet`.

**Literature-linked results**

- *theorem, exact match* — Galvin-Glazer idempotent ultrafilters in the Stone-Cech compactification, sum subsystems, left ideals of E(beta N), and shift non-invariance of IP*-sets (24 declarations; Bergelson & Hindman 1990; Hindman, Leader & Strauss 2003)

**Sources**: [Bergelson & Hindman 1990](https://doi.org/10.1090/s0002-9947-1990-0982232-5), *Nonmetrizable Topological Dynamics and Ramsey Theory*; [Hindman, Leader & Strauss 2003](https://doi.org/10.1017/s0963548303005716), *Open Problems in Partition Regularity*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*


### Strongly Productive and Strongly Summable Ultrafilters

`PaperLib.Combinatorics.IPSet.StronglyProductive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/StronglyProductive.lean) · 14 public theorems · 7 definitions · 1,406 lines

This module develops strongly productive and strongly summable ultrafilters in the sense of Hindman (see Hindman--Strauss, Chapter 12; Hindman--Protasov--Strauss 1998; Hindman--Legette Jones 2014):

1. **Definitions and basic properties (`Ultrafilter`)**: `Ultrafilter.IsStronglyProductive`, `Ultrafilter.IsStronglySummable`, nonprincipality (`mem_remainderSet`), sign trichotomy on `ℤ` (`ici_one_or_iic_neg_one_mem`), pushforward along injective homomorphisms (`map_of_injective`), negation invariance (`map_neg`), finite-quotient kernel membership (`ker_mem_of_finite`), and `Ultrafilter.StronglySummableExists`.
2. **Idempotence on free semigroups and countable Abelian groups**: Every strongly productive ultrafilter on `FreeSemigroup α` is idempotent (`IsStronglyProductive.mul_self_freeSemigroup`), and every strongly summable ultrafilter on a countable Abelian group is idempotent (`IsStronglySummable.add_self_of_countable`), with direct corollaries on `ℤ`, `ℕ`, and `ℕ+`.

**Main declarations**

- `Ultrafilter.IsStronglyProductive`, `Ultrafilter.isStronglyProductive_def`, `Ultrafilter.isStronglyProductive_iff`, `Ultrafilter.IsStronglySummable`, `Ultrafilter.isStronglySummable_def`, `Ultrafilter.isStronglySummable_iff`.
- `Ultrafilter.IsStronglyProductive.mem_remainderSet`, `Ultrafilter.IsStronglySummable.mem_remainderSet`, `Ultrafilter.IsStronglyProductive.map_of_injective`, `Ultrafilter.IsStronglySummable.map_of_injective`, `Ultrafilter.IsStronglySummable.map_neg`, `Ultrafilter.IsStronglySummable.ici_one_or_iic_neg_one_mem`, `Ultrafilter.IsStronglySummable.ker_mem_of_finite`.
- `Ultrafilter.StronglySummableExists`, `Ultrafilter.stronglySummableExists_def`, `Ultrafilter.stronglySummableExists_iff`.
- `Ultrafilter.IsStronglyProductive.mul_self_freeSemigroup`, `Ultrafilter.IsStronglySummable.add_self_of_countable`, `Ultrafilter.IsStronglySummable.add_self_pnat`, `Ultrafilter.IsStronglySummable.add_self_nat`.

**Literature-linked results**

- *theorem, close match* — Strongly productive and strongly summable ultrafilters on semigroups and countable abelian groups (14 declarations; Blass & Hindman 1987)

**Sources**: [Blass & Hindman 1987](https://doi.org/10.1090/s0002-9947-1987-0906807-4), *On strongly summable ultrafilters and union ultrafilters*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*


### Equivalence of Strongly Summable Existence on `ℤ` and `ℕ+` and Exponential FS-Growth

`PaperLib.Combinatorics.IPSet.StronglySummableGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IPSet/StronglySummableGrowth.lean) · 5 public theorems · 3 definitions · 683 lines

This module proves two fundamental structural properties of strongly summable ultrafilters on `ℕ+` and `ℤ` (Hindman--Protasov--Strauss 1998; Hindman--Strauss, Chapter 12):

1. **Existence equivalence between `ℤ` and `ℕ+`**: A strongly summable ultrafilter exists on `ℤ` if and only if one exists on `ℕ+` (`Ultrafilter.stronglySummableExists_pnat_of_int`, `Ultrafilter.stronglySummableExists_int_of_pnat`, `Ultrafilter.stronglySummableExists_int_iff_pnat`).
2. **Exponentially growing `FS`-streams**: Every strongly summable ultrafilter `U` on `ℕ+` (respectively `ℤ`) concentrates on `FS x` and every tail `FS (x.drop m)` inside any `A ∈ U` for a stream `x` whose terms (respectively absolute values) grow faster than `k` times the sum of all preceding terms (`Ultrafilter.IsStronglySummable.exists_fs_exponential_growth_pnat`, `Ultrafilter.IsStronglySummable.exists_fs_exponential_growth_int`).

**Main declarations**

- `Ultrafilter.stronglySummableExists_pnat_of_int`
- `Ultrafilter.stronglySummableExists_int_of_pnat`
- `Ultrafilter.stronglySummableExists_int_iff_pnat`
- `Ultrafilter.IsStronglySummable.exists_fs_exponential_growth_pnat`
- `Ultrafilter.IsStronglySummable.exists_fs_exponential_growth_int`

**Literature-linked results**

- *theorem, close match* — Equivalence of strongly summable ultrafilter existence between Z and N+ and rapid lacunary finite-sum witnesses (5 declarations; Blass & Hindman 1987)

**Sources**: [Blass & Hindman 1987](https://doi.org/10.1090/s0002-9947-1987-0906807-4), *On strongly summable ultrafilters and union ultrafilters*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Cech Compactification*; [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*


