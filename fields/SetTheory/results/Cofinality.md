# Cofinality

Area `PaperLib.SetTheory.Cofinality` of DeepMind's PaperLib: 4 modules, 155 public theorems, 90 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BartoszynskiSlalomCichon` | 38 | Bartoszyński's Slalom Characterization, Miller--Truss Theorem, and Cichoń's Diagram |
| `CichonDiagram` | 29 | Cichoń's Diagram: Vojtáš Galois–Tukey Duality, Rothberger, Miller–Truss, and Bartoszyński |
| `CichonHausdorffGap` | 57 | Reaping Number, Cofinality, Cichoń Ideal Invariants, and Hausdorff Gaps |
| `KonigPowerBounds` | 31 | König's Inequality, Hausdorff's Recursion, and Bukovský–Hechler Cardinal Exponentiation |

### Bartoszyński's Slalom Characterization, Miller--Truss Theorem, and Cichoń's Diagram

`PaperLib.SetTheory.Cofinality.BartoszynskiSlalomCichon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Cofinality/BartoszynskiSlalomCichon.lean) · 38 public theorems · 37 definitions · 1,388 lines

Flags: 1 formalization caveat

Under standard Lean axioms, this module formalizes:

1. Slalom invariants `slalomAdd`, `slalomCof` and Galois--Tukey `h`-invariance.
2. Bartoszyński's theorem: `slalomAdd = add(𝒩)` and `slalomCof = cof(𝒩)`.
3. The Miller--Truss theorem: `add(ℳ) = min(𝔟, cov(ℳ))` and `cof(ℳ) = max(𝔡, non(ℳ))`.
4. Rothberger's dualities, Bartoszyński's Cichoń inequalities, and the complete 10-cardinal Cichoń diagram (`rothbergerFremlin_cichonCompleteTen_diagram`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsSlalom`, `isSlalom_def`, `isSlalom_iff`, `IsSlalom.mono`, `isSlalom_empty`, `SlalomCaptures`, `slalomCaptures_def`, `slalomCaptures_iff`, `slalomCaptures_singleton`, `slalomAddOf`, `slalomAddOf_def`, `slalomCofOf`, `slalomCofOf_def`, `slalomAdd`, `slalomAdd_def`, `slalomCof`, `slalomCof_def`, `slalomAddOf_le_of_not_captured`, `exists_not_captured_card_eq_slalomAddOf`, `lt_slalomAddOf_iff`, `exists_slalom_capturing_of_card_lt`, `slalomCofOf_le_of_capturing`, `exists_capturing_slalomFamily_card_eq`, `slalomAddOf_le_slalomAdd`, `slalomCof_le_slalomCofOf`, `slalomAddOf_eq_slalomAdd`, `slalomCofOf_eq_slalomCof`, `isSlalom_range_succ_captures_le`, `not_captured_by_const_slalom`, `slalomAdd_eq_addNull`, `slalomCof_eq_cofNull`, `bartoszynskiSlalom_captures_addNull_covNull`, `addMeager_eq_min_bounding_covMeager`, `cofMeager_eq_max_dominating_nonMeager`, `millerTrussTheorem_addMeager_eq_minBCovMeager`, `covNull_le_nonMeager`, `covMeager_le_nonNull`, `slalomAdd_le_boundingNumber`, `dominatingNumber_le_slalomCof`, `slalomAdd_le_covMeager` …

**Literature-linked results**

- *theorem, exact match* — Bartoszyński's theorem (1984): slalom characterizations of add(N) and cof(N), implying add(N) ≤ add(M) and cof(M) ≤ cof(N). (7 declarations; Bartoszyński 1984)
- *theorem, exact match* — Miller–Truss theorem (Truss 1977; Miller 1981): add(M) = min(b, cov(M)) and cof(M) = max(d, non(M)). (3 declarations; Miller 1981)
- *theorem, close match* — Truss's characterization add(M) = min(b, cov(M)). (2 declarations; Truss 1977)
- *theorem, exact match* — Rothberger's inequalities cov(N) ≤ non(M) and cov(M) ≤ non(N). (2 declarations; Rothberger 1938)
- *theorem, exact match* — Complete 10-cardinal Cichoń diagram combining all ZFC inequalities and Miller–Truss / Bartoszyński identities (Fremlin 1984; Bartoszyński–Judah–Shelah 1993). (1 declaration; Bartoszyński, Judah & Shelah 1993)

**Sources**: [Bartoszyński & Judah 1995](https://doi.org/10.1201/9781439863466), *Set Theory: On the Structure of the Real Line*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Bartoszyński 1984](https://doi.org/10.1090/s0002-9947-1984-0719666-7), *Additivity of Measure Implies Additivity of Category*; [Miller 1981](https://doi.org/10.1090/s0002-9947-1981-0613787-2), *Some Properties of Measure and Category*; [Truss 1977](https://doi.org/10.1016/s0049-237x(09)70447-1), *Sets Having Calibre ℵ₁*; [Rothberger 1938](https://doi.org/10.4064/fm-30-1-215-217), *Eine Äquivalenz zwischen der Kontinuumhypothese und der Existenz der Lusinschen und Sierpińskischen Mengen*; [Bartoszyński, Judah & Shelah 1993](https://doi.org/10.2307/2275212), *The Cichoń diagram*


### Cichoń's Diagram: Vojtáš Galois–Tukey Duality, Rothberger, Miller–Truss, and Bartoszyński

`PaperLib.SetTheory.Cofinality.CichonDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Cofinality/CichonDiagram.lean) · 29 public theorems · 26 definitions · 1,497 lines

Flags: 3 formalization caveats

Develops Vojtáš's Galois–Tukey duality (`tukeyGaloisMorphism_dualNormInequality`) on canonical `PaperLib.Order.RelSys`, regularity of `add(𝓘)`, Rothberger's inequalities, Miller–Truss's theorems (`addMeager_eq_minBoundingCovMeager` and `cofMeager_eq_maxDominatingNonMeager`), Bartoszyński's inequalities via $2^{3n+5}$-slaloms, and `cichonDiagram_bartoszynskiMiller_order` under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`tukeyGaloisMorphism_dualNormInequality`, `idealAdd`, `idealAdd_def`, `idealCov`, `idealCov_def`, `idealNon`, `idealNon_def`, `idealCof`, `idealCof_def`, `covRelSystem`, `cofRelSystem`, `domRelSystem`, `covRelSystem_dfrak`, `covRelSystem_bfrak`, `cofRelSystem_dfrak`, `cofRelSystem_bfrak`, `domRelSystem_dfrak`, `domRelSystem_bfrak`, `idealAdd_isRegular`, `addMeager_isRegular`, `addNull_isRegular`, `meagerIdealOf`, `mem_meagerIdealOf_iff`, `meagerIdealOf_invariants_eq_of_homeomorph`, `meagerIdealOf_invariants_eq_of_isMeagre_compl`, `cantorNullIdeal`, `mem_cantorNullIdeal_iff`, `meager_and_null_cantor_transfer`, `denseNullGDeltaCantor`, `denseNullGDeltaCantor_def`, `isMeagre_compl_denseNullGDeltaCantor`, `fairCoinMeasure_denseNullGDeltaCantor`, `rothberger_inequalities`, `cantorIntervalMeager`, `cantorIntervalMeager_def`, `addMeager_eq_minBoundingCovMeager`, `cofMeager_eq_maxDominatingNonMeager`, `slalomRel`, `addNull_le_addMeager`, `cofMeager_le_cofNull` …

**Literature-linked results**

- *theorem, exact match* — Vojtáš Galois–Tukey dual norm inequality, regularity of add(I), and invariance of meager/null invariants under transfer to Cantor space. (9 declarations; Blass 2010)
- *theorem, exact match* — Decomposition of Cantor space into a meager set and a null G_δ set yielding Rothberger's inequalities cov(N) ≤ non(M) and cov(M) ≤ non(N). (4 declarations; Rothberger 1938)
- *theorem, exact match* — Miller–Truss and Bartoszyński slalom inequalities assembling the full Cichoń diagram via Galois–Tukey morphisms. (5 declarations; Bartoszyński 1984)

**Sources**: [Bartoszyński & Judah 1995](https://doi.org/10.1201/9781439863466), *Set Theory: On the Structure of the Real Line*; [Oxtoby 1980](https://doi.org/10.1007/978-1-4684-9339-9), *Measure and Category*; [Blass 2010](https://doi.org/10.1007/978-1-4020-5764-9_7), *Combinatorial Cardinal Characteristics of the Continuum*; [Rothberger 1938](https://doi.org/10.4064/fm-30-1-215-217), *Eine Äquivalenz zwischen der Kontinuumhypothese und der Existenz der Lusinschen und Sierpińskischen Mengen*; [Bartoszyński 1984](https://doi.org/10.1090/s0002-9947-1984-0719666-7), *Additivity of Measure Implies Additivity of Category*


### Reaping Number, Cofinality, Cichoń Ideal Invariants, and Hausdorff Gaps

`PaperLib.SetTheory.Cofinality.CichonHausdorffGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Cofinality/CichonHausdorffGap.lean) · 57 public theorems · 26 definitions · 1,482 lines

This module develops cardinal characteristics of the continuum, Rothberger–Cichoń inequalities for the meager and Lebesgue null $\sigma$-ideals, and Hausdorff's $(\omega_1, \omega_1^*)$-gap in $\mathcal{P}(\mathbb{N}) / \mathrm{Fin}$ under standard Lean axioms, building directly on canonical `Cardinal.boundingNumber` ($\mathfrak{b}$), `Cardinal.dominatingNumber` ($\mathfrak{d}$), `Cardinal.splittingNumber` ($\mathfrak{s}$), and `PaperLib.Cardinal.Baire.covMeager` ($\mathrm{cov}(\mathcal{M})$):

1. **Reaping families and $\mathfrak{r}$** (`PaperLib.SetTheory.Cichon.*`): `PaperLib.SetTheory.Cichon.IsReapingFamily` and `PaperLib.SetTheory.Cichon.reapingNumber` with positive/negative witnesses and $\mathfrak{r} \le \mathfrak{c}$.
2. **Sharp cofinality and regularity** (`PaperLib.SetTheory.Cichon.*`): `PaperLib.SetTheory.Cichon.boundingNumber_isRegular` and $\mathfrak{b} \le \mathrm{cf}(\mathfrak{d}) \le \mathfrak{d} \le \mathfrak{c}$.
3. **Van Douwen inequalities** (`PaperLib.SetTheory.Cichon.*`): `PaperLib.SetTheory.Cichon.alternatingIntervalSet` proving `Cardinal.splittingNumber ≤ Cardinal.dominatingNumber`, `Cardinal.boundingNumber ≤ PaperLib.SetTheory.Cichon.reapingNumber`, and $\aleph_1 \le \mathfrak{r}$.
4. **Rothberger–Cichoń meager and null ideal invariants** (`PaperLib.SetTheory.Cichon.Baire.*`, `PaperLib.SetTheory.Cichon.Lebesgue.*`): `PaperLib.SetTheory.Cichon.Baire.meagerIdeal` on $\mathbb{N}^{\mathbb{N}}$, `PaperLib.SetTheory.Cichon.Lebesgue.nullIdeal` on $\mathbb{R}$, their invariants, the ideal diamond inequalities, and the Baire-category relations $\mathrm{add}(\mathcal{M}) \le \mathfrak{b} \le \mathrm{non}(\mathcal{M})$ and $\mathrm{cov}(\mathcal{M}) \le \mathfrak{d} \le \mathrm{cof}(\mathcal{M})$.
5. **Hausdorff's $(\omega_1, \omega_1^*)$-gap** (`PaperLib.SetTheory.HausdorffGap.*`): universe-polymorphic transfinite construction of an inseparable $(\omega_1, \omega_1^*)$-gap with the Hausdorff gap property, together with sharpness showing that every countable $(\omega, \omega^*)$-pregap admits a separator.

**Public declarations** (extracted from source; the module docstring lists none)

`IsReapingFamily`, `isReapingFamily_def`, `isReapingFamily_iff`, `isReapingFamily_setOf_infinite`, `not_isReapingFamily_singleton_univ`, `reapingNumber`, `reapingNumber_def`, `reapingNumber_le_of_isReapingFamily`, `exists_isReapingFamily_card_eq`, `reapingNumber_le_continuum`, `boundingNumber_isRegular`, `cof_ord_dominatingNumber_le`, `boundingNumber_le_cof_ord_dominatingNumber`, `aleph_one_le_b_isRegular_le_cof_d_le_continuum`, `alternatingIntervalSet`, `alternatingIntervalSet_def`, `mem_alternatingIntervalSet_iff`, `splittingNumber_le_dominatingNumber`, `boundingNumber_le_reapingNumber`, `aleph_one_le_reapingNumber`, `meagerIdeal`, `mem_meagerIdeal_iff`, `meagerIdeal_def`, `isSigmaIdeal_meagerIdeal`, `nullIdeal`, `mem_nullIdeal_iff`, `nullIdeal_def`, `isSigmaIdeal_nullIdeal`, `addMeager`, `nonMeager`, `cofMeager`, `addMeager_def`, `nonMeager_def`, `cofMeager_def`, `addNull`, `covNull`, `cofNull`, `addNull_def`, `covNull_def`, `cofNull_def` …

**Literature-linked results**

- *theorem, exact match* — ZFC inequalities of van Douwen's and Cichoń's diagrams: ℵ₁ ≤ b ≤ cf(d) ≤ d ≤ c, s ≤ d, b ≤ r, and meager-ideal bounds relative to b and d. (9 declarations; Blass 2010)
- *theorem, exact match* — Hausdorff's gap theorem (1936): every countable pregap in P(ℕ)/Fin is separated, whereas ZFC produces an unseparated (ω₁, ω₁*)-gap. (7 declarations; Hausdorff 1936)

**Sources**: [Bartoszyński & Judah 1995](https://doi.org/10.1201/9781439863466), *Set Theory: On the Structure of the Real Line*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [van Douwen 1984](https://doi.org/10.1016/b978-0-444-86580-9.50006-9), *The Integers and Topology*; [Blass 2010](https://doi.org/10.1007/978-1-4020-5764-9_7), *Combinatorial Cardinal Characteristics of the Continuum*; [Hausdorff 1936](https://doi.org/10.4064/fm-26-1-241-255), *Summen von ℵ₁ Mengen*


### König's Inequality, Hausdorff's Recursion, and Bukovský–Hechler Cardinal Exponentiation

`PaperLib.SetTheory.Cofinality.KonigPowerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Cofinality/KonigPowerBounds.lean) · 31 public theorems · 1 definitions · 662 lines

This module develops classical cardinal arithmetic around König's sum-product inequality, Hausdorff's successor exponentiation recursion, the gimel function $\gimel(\kappa)$, and the Tarski–Bukovský–Hechler reduction of cardinal exponentiation, all proved under standard Lean axioms:

1. **König's sum-product inequality and cofinality bounds**: strict sum-product inequality $\sum_{i \in \iota} \kappa_i < \prod_{i \in \iota} \lambda_i$, supremum and power corollaries, cofinality lower bounds $\kappa < \kappa^{\mathrm{cf}(\kappa)}$, $\kappa < \mathrm{cf}(2^\kappa)$, $\lambda < \mathrm{cf}(\kappa^\lambda)$, and the refutation $2^{\aleph_0} \ne \aleph_\omega$.
2. **Regularity and singularity API**: regularity of successor cardinals, cofinality characterizations, and the short-sum characterization of regularity.
3. **Hausdorff's recursion and Bernstein's formula**: $(\kappa^+)^\lambda = \kappa^\lambda \cdot \kappa^+$ for $\kappa \ge \aleph_0$ and $\lambda \ne 0$, and Bernstein's iterated successor formula $\aleph_n^\lambda = 2^\lambda \cdot \aleph_n$ for $\lambda \ge \aleph_0$.
4. **The gimel function $\gimel(\kappa) = \kappa^{\mathrm{cf}(\kappa)}$**: definition, boundary evaluations at finite cardinals, $\aleph_0$, regular cardinals, and successor cardinals, monotonicity bounds, and König's strict inequality $\kappa < \gimel(\kappa)$.
5. **Tarski–Bukovský–Hechler reduction and Bukovský's continuum theorem**: all four cases and the combined trichotomy for $\kappa^\lambda$ ($\aleph_0 \le \kappa, \lambda$), together with Bukovský's theorem on $2^\kappa$ for singular $\kappa$.

**Main definitions**

- `PaperLib.SetTheory.Cofinality.gimel`: the gimel function $\gimel(\kappa) := \kappa^{\mathrm{cf}(\kappa)}$ on `Cardinal.{u}`.

**Main results**

- `PaperLib.SetTheory.Cofinality.konig_sum_lt_prod_cardinal`, `PaperLib.SetTheory.Cofinality.konig_iSup_lt_prod_cardinal`, `PaperLib.SetTheory.Cofinality.konig_sum_lt_pow_cardinal`, `PaperLib.SetTheory.Cofinality.cardinal_lt_pow_cofinality`, `PaperLib.SetTheory.Cofinality.cof_twoPow_gt_cardinal`, `PaperLib.SetTheory.Cofinality.cof_pow_gt_exponent`, `PaperLib.SetTheory.Cofinality.twoPow_ne_of_cof_le`, `PaperLib.SetTheory.Cofinality.twoPow_aleph0_ne_aleph_omega0`: König's inequality, cofinality lower bounds, and $2^{\aleph_0} \ne \aleph_\omega$.
- `PaperLib.SetTheory.Cofinality.isRegular_succCardinal`, `PaperLib.SetTheory.Cofinality.cof_ord_succCardinal`, `PaperLib.SetTheory.Cofinality.cof_ord_isRegular`, `PaperLib.SetTheory.Cofinality.isRegular_iff_sum_lt`, `PaperLib.SetTheory.Cofinality.isSingular_iff_cof_lt`: regularity and singularity characterizations.
- `PaperLib.SetTheory.Cofinality.hausdorff_succCardinal_pow`, `PaperLib.SetTheory.Cofinality.bernstein_aleph_nat_pow`: Hausdorff's recursion and Bernstein's iterated successor power formula.
- `PaperLib.SetTheory.Cofinality.gimel_def`, `PaperLib.SetTheory.Cofinality.gimel_zero`, `PaperLib.SetTheory.Cofinality.gimel_one`, `PaperLib.SetTheory.Cofinality.gimel_of_pos_lt_aleph0`, `PaperLib.SetTheory.Cofinality.gimel_le_twoPow`, `PaperLib.SetTheory.Cofinality.gimel_le_pow_of_cof_le`, `PaperLib.SetTheory.Cofinality.lt_gimel`, `PaperLib.SetTheory.Cofinality.gimel_of_isRegular`, `PaperLib.SetTheory.Cofinality.gimel_aleph0`, `PaperLib.SetTheory.Cofinality.gimel_succ`: API for `gimel`.
- `PaperLib.SetTheory.Cofinality.pow_eq_twoPow_of_le`, `PaperLib.SetTheory.Cofinality.pow_eq_of_exists_lt_pow_le`, `PaperLib.SetTheory.Cofinality.pow_eq_self_of_forall_pow_lt_of_lt_cof`, `PaperLib.SetTheory.Cofinality.pow_eq_gimel_of_forall_pow_lt_of_cof_le`, `PaperLib.SetTheory.Cofinality.tarski_bukovsky_pow_trichotomy`, `PaperLib.SetTheory.Cofinality.bukovsky_twoPow_singular`: Tarski–Bukovský–Hechler reduction and Bukovský's theorem on $2^\kappa$ for singular cardinals.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


