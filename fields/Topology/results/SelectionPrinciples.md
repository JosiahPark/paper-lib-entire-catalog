# Selection Principles

Area `PaperLib.Topology.SelectionPrinciples` of DeepMind's PaperLib: 25 modules, 1,269 public theorems, 246 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BCKMPlank` | 5 | The Bonanzinga--Cammaroto--Kočinac--Matveev Deleted Tychonoff Plank |
| `BaireCardinals` | 38 | Dominating Numbers, Baire-Space Thresholds, and Forcing Consequences |
| `Bartoszynski` | 16 | Bartoszyński's Eventually-Different Characterization of $\mathrm{cov}(\mathcal{M})$ |
| `Basic` | 95 | Topological Selection Principles and Core Covering Reductions |
| `ContinuumCardinals` | 35 | Continuum Cardinals $\mathfrak{d}$ and $\mathrm{cov}(\mathcal{M})$ and Martin's Axiom |
| `Covers` | 113 | Cover Classes, Refinements, and Shrinkable Open Covers for Selection Principles |
| `FanTightness` | 72 | Strong Countable Fan Tightness and Countable Fan Tightness |
| `FunctionFamily` | 115 | Measurable Function Families, Zero-Accumulation Properties, and Sublevel Covers |
| `Games` | 77 | Topological Selection Games $G_1$, $G_{\mathrm{fin}}$, and $G_k$ |
| `GammaSets` | 39 | Property $(\gamma)$, Rothberger Spaces, Absolute Measure Zero, and Galvin--Miller |
| `IteratedStarSelection` | 62 | Iterated Star Selection Principles and Hurewicz Covering Properties |
| `LuzinFamily` | 41 | Luzin Almost Disjoint Families, $\Psi$-Space Regularity, and Clopen Separation on $\omega_1$ |
| `MeagerCofinality` | 11 | Cofinality of the Meager Ideal $\mathrm{cof}(\mathcal{M})$ |
| `Menger` | 36 | Menger Spaces and the Selection Hierarchy |
| `MrowkaIsbell` | 50 | Almost Disjoint Families and Mrówka–Isbell $\Psi$-Spaces |
| `NetworkSelection` | 16 | Network Selection Principles ($\mathrm{S}_1(\mathrm{Nw})$ and $\mathrm{S}_{\mathrm{fin}}$) |
| `NiemytzkiPlane` | 53 | The Niemytzki Plane |
| `QuasiNormal` | 65 | Sequence Dominance, Haleš's Monotone Bound, and Quasi-Normal Convergence |
| `SelectiveSeparability` | 22 | Selective Separability, $H$-Separability, and $mH$-Separability |
| `SetStarCovering` | 27 | Set Star-Compact and Set Star-Lindelöf Topological Spaces |
| `Star` | 74 | Star Operations, Open Covers, and Strongly Star Selection Principles |
| `StarCovering` | 80 | Iterated Cover Stars, Star Refinements, and Star-Covering Spaces |
| `StarLindelofRefinement` | 10 | Star-Lindelöf Spaces under Dense Lindelöf Subspaces, Meta-Lindelöfness, and Para-Lindelöfness |
| `StarSelection` | 70 | Kočinac Star Selection Principles and Covering Property Hierarchy |
| `ThickCovers` | 47 | Point Stars, $t$-Covers ($\tau$-Covers), and Subcover Selection Principles |

### The Bonanzinga--Cammaroto--Kočinac--Matveev Deleted Tychonoff Plank

`PaperLib.Topology.SelectionPrinciples.BCKMPlank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/BCKMPlank.lean) · 5 public theorems · 2 definitions · 465 lines

Construction and star-covering separation properties of the Bonanzinga--Cammaroto--Kočinac--Matveev (BCKM) deleted plank $(\alpha(D(\kappa)) \times [0, \kappa^+]) \setminus \{(\infty, \kappa^+)\}$ built over an uncountable discrete space $D(\kappa)$: it is a Tychonoff ($T_{3.5}$) space that is star-Rothberger (hence star-Menger) yet not strongly star-Menger (hence not strongly star-Rothberger), yielding a universe-polymorphic witness separating star from strongly star covering properties.

**Main declarations**

- `Topology.BCKMPlank`, `Topology.instTopologicalSpaceBCKMPlank`, `Topology.instT2SpaceBCKMPlank`, `Topology.instT35SpaceBCKMPlank`: the BCKM deleted plank carrier, induced subspace topology, and Hausdorff ($T_2$) and Tychonoff ($T_{3.5}$) instances.
- `Topology.not_isStronglyStarMengerSpace_bckmPlank`, `Topology.not_isStronglyStarRothbergerSpace_bckmPlank`: failure of strongly star-Menger and strongly star-Rothberger covering properties over any uncountable discrete space $D$.
- `Topology.isStarRothbergerSpace_bckmPlank`, `Topology.isStarMengerSpace_bckmPlank`: star-Rothberger and star-Menger covering properties over any uncountable discrete space $D$.
- `Topology.exists_t35Space_isStarRothbergerSpace_not_isStronglyStarMengerSpace`: universe-polymorphic existence of a Tychonoff ($T_{3.5}$) space in `Type u` that is star-Rothberger and star-Menger yet neither strongly star-Menger nor strongly star-Rothberger.

**Literature-linked results**

- *theorem, exact match* — Tychonoff separation of star-Rothberger/star-Menger spaces from strongly star-Menger/star-Rothberger spaces on the BCKM plank. (5 declarations; Bonanzinga, Cammaroto, Kočinac & Matveev 2009; Kočinac 1999)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Bonanzinga, Cammaroto, Kočinac & Matveev 2009](https://eudml.org/doc/230969), *On weaker forms of Menger, Rothberger and Hurewicz properties*; [Kočinac 1999](https://doi.org/10.5486/pmd.1999.2097), *Star-Menger and related spaces*


### Dominating Numbers, Baire-Space Thresholds, and Forcing Consequences

`PaperLib.Topology.SelectionPrinciples.BaireCardinals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/BaireCardinals.lean) · 38 public theorems · 6 definitions · 631 lines

Flags: 1 formalization caveat

Building on `Cardinal.boundingNumber` ($\mathfrak{b}$) from `PaperLib.SetTheory.Cardinal.ContinuumInvariants`, this module develops the dominating number $\mathfrak{d}$ (`Cardinal.dominatingNumber`) on $\mathbb{N}^{\mathbb{N}}$ in Lean with standard axioms, proves sharp `@[simp]` threshold characterizations and universe-polymorphic indexed-family consequences for both $\mathfrak{b}$ and $\mathfrak{d}$, establishes the unconditional inequalities $\aleph_0 < \mathfrak{b} \le \mathfrak{d} \le \mathfrak{c}$ together with collapses under the Continuum Hypothesis ($\mathrm{CH}$) and full Martin's Axiom ($\mathrm{MA}$) and global everywhere-dominating $\aleph_1$-families when $\mathfrak{d} = \aleph_1$, and proves Hechler's bounding theorem ($\aleph_1 < \mathfrak{b} \le \mathfrak{d}$) and Martin--Solovay almost-disjoint coding ($2^{\aleph_0} = 2^{\aleph_1}$) under $\mathrm{MA}(\aleph_1)$.

**Main declarations**

- `Topology.IsEventuallyBoundedSeq.of_countable`: dot-notation eventual boundedness of countable subsets of $\mathbb{N}^{\mathbb{N}}$.
- `Cardinal.unboundedSeqCards`, `Cardinal.dominatingSeqCards`, `Cardinal.boundingNumber_eq_sInf_unboundedSeqCards`, `Cardinal.dominatingNumber`: the dominating number $\mathfrak{d}$ on $\mathbb{N}^{\mathbb{N}}$, with `_def`, boundedness, nonemptiness, attainment, and upper-bound lemmas.
- `Cardinal.lt_boundingNumber_iff`, `Cardinal.boundingNumber_le_iff`, `Cardinal.lt_dominatingNumber_iff`, `Cardinal.dominatingNumber_le_iff`, `Cardinal.not_isDominatingSeq_of_card_lt_dominatingNumber`: sharp threshold characterizations.
- `Cardinal.exists_eventually_le_of_mk_lt_boundingNumber`, `Cardinal.exists_frequently_lt_of_mk_lt_dominatingNumber`, `Cardinal.exists_eventually_le_of_mk_lt_boundingNumber₀`, `Cardinal.exists_frequently_lt_of_mk_lt_dominatingNumber₀`: universe-polymorphic and `Type 0` indexed-family bounding and non-dominance lemmas.
- `Cardinal.aleph0_lt_boundingNumber`, `Cardinal.boundingNumber_le_dominatingNumber`, `Cardinal.dominatingNumber_le_continuum`, `Cardinal.ContinuumHypothesis.boundingNumber_eq_aleph_one`, `Cardinal.ContinuumHypothesis.dominatingNumber_eq_aleph_one`, `Cardinal.exists_forall_le_seq_of_dominatingNumber_eq_aleph_one`: unconditional cardinal bounds, $\mathrm{CH}$ collapses, and global everywhere-dominating $\aleph_1$-families.
- `Cardinal.MartinsAxiom.lt_boundingNumber`, `Cardinal.MartinsAxiom.lt_dominatingNumber`, `Cardinal.MartinsAxiom.aleph_one_lt_boundingNumber`, `Cardinal.MartinsAxiom.aleph_one_lt_dominatingNumber`, `Cardinal.MartinsAxiomFull.boundingNumber_eq_continuum`, `Cardinal.MartinsAxiomFull.dominatingNumber_eq_continuum`, `Cardinal.MartinsAxiom.two_power_aleph0_eq_two_power_aleph_one`: Hechler's bounding theorem and Martin--Solovay almost-disjoint coding under Martin's Axiom.

**Literature-linked results**

- *theorem, exact match* — ZFC inequalities aleph_0 &lt; b &lt;= d &lt;= 2^aleph_0 and CH / Martin's Axiom evaluations. (9 declarations; Blass 2009; Bartoszyński & Judah 1995; Martin & Solovay 1970)

**Sources**: [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Blass 2009](https://doi.org/10.1007/978-1-4020-5764-9_7), *Combinatorial Cardinal Characteristics of the Continuum*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal Cohen extensions*


### Bartoszyński's Eventually-Different Characterization of $\mathrm{cov}(\mathcal{M})$

`PaperLib.Topology.SelectionPrinciples.Bartoszynski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/Bartoszynski.lean) · 16 public theorems · 4 definitions · 623 lines

This module proves Bartoszyński's combinatorial characterization of the covering number of the meager ideal $\mathrm{cov}(\mathcal{M})$ (`Cardinal.covMeager`) as the minimum cardinality of an eventually-different family in Baire space $\mathbb{N} \to \mathbb{N}$ (`Topology.IsEventuallyDifferentFamily`), together with its consequences for the Cichoń-diagram inequality $\mathrm{cov}(\mathcal{M}) \le \mathfrak{d}$, infinitely-often guessing below $\mathrm{cov}(\mathcal{M})$, and joint strict separation above $\aleph_1$ under $\mathrm{MA} + \neg\mathrm{CH}$:

1. **Eventually-different families (`Topology.IsEventuallyDifferentFamily`)**: families $F \subseteq \mathbb{N}^{\mathbb{N}}$ such that for each $g \in \mathbb{N}^{\mathbb{N}}$ some $f \in F$ satisfies $f(n) \ne g(n)$ for all sufficiently large $n$, upward monotonicity, and implication from `Topology.IsDominatingSeq`.
2. **Bartoszyński's theorem (`Cardinal.covMeager_eq_sInf_isEventuallyDifferentFamily`)**: proved unconditionally via meager sets $\{g : \forall^\infty n,\; f(n) \ne g(n)\}$ in Baire space for the lower bound and two applications of Blass's interval-dominance lemma combined with an `Encodable`-packet greedy pigeonhole slalom on Cantor space $\mathbb{N} \to \mathrm{Bool}$ for the upper bound.
3. **Consequences and joint consistency / non-vacuity under $\mathrm{MA} + \neg\mathrm{CH}$**: $\mathrm{cov}(\mathcal{M}) \le \mathfrak{d}$ (`Cardinal.covMeager_le_dominatingNumber`), infinitely-often coincidence witness `Cardinal.exists_frequently_eq_of_card_lt_covMeager`, attainment `Cardinal.exists_isEventuallyDifferentFamily_card_eq_covMeager`, and joint strict uncountability $\aleph_1 < \mathrm{cov}(\mathcal{M}) \le \mathfrak{d}$ with $\mathrm{MA}({<}\mathfrak{d})$ under `Cardinal.MartinsAxiomFull` and `¬ Cardinal.ContinuumHypothesis`.

**Main declarations**

- `Topology.IsEventuallyDifferentFamily`, `Topology.isEventuallyDifferentFamily_def`, `Topology.isEventuallyDifferentFamily_iff`, `Topology.not_isEventuallyDifferentFamily_iff`, `Topology.IsEventuallyDifferentFamily.mono`, `Topology.IsDominatingSeq.isEventuallyDifferentFamily`, `Topology.isEventuallyDifferentFamily_univ`
- `Cardinal.bddBelow_setOf_card_isEventuallyDifferentFamily`, `Cardinal.nonempty_setOf_card_isEventuallyDifferentFamily`, `Cardinal.covMeager_eq_sInf_isEventuallyDifferentFamily`, `Cardinal.covMeager_le_of_isEventuallyDifferentFamily`, `Cardinal.exists_isEventuallyDifferentFamily_card_eq_covMeager`, `Cardinal.lt_covMeager_iff_not_isEventuallyDifferentFamily`, `Cardinal.not_isEventuallyDifferentFamily_of_card_lt_covMeager`, `Cardinal.exists_frequently_eq_of_card_lt_covMeager`, `Cardinal.covMeager_le_dominatingNumber`, `Cardinal.MartinsAxiom.lt_dominatingNumber`, `Cardinal.MartinsAxiomFull.aleph_one_lt_covMeager_and_dominatingNumber`

**Literature-linked results**

- *theorem, exact match* — Bartoszyński's characterization of cov(M) via eventually-different families and the Cichoń inequality cov(M) &lt;= d. (5 declarations; Bartoszyński 1987; Bartoszyński & Judah 1995; Blass 2009)

**Sources**: [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bartoszyński 1987](https://doi.org/10.4064/fm-127-3-225-239), *Combinatorial aspects of measure and category*; [Blass 2009](https://doi.org/10.1007/978-1-4020-5764-9_7), *Combinatorial Cardinal Characteristics of the Continuum*


### Topological Selection Principles and Core Covering Reductions

`PaperLib.Topology.SelectionPrinciples.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/Basic.lean) · 95 public theorems · 17 definitions · 1,271 lines

Flags: 1 formalization caveat

Selection principles $S_1$, $S_{\mathrm{fin}}$, $U_{\mathrm{fin}}$, $U_{\mathrm{fin}}^*$ (with guarded and sequence variants), `finMinFun`, core covering reductions for $\mathcal{O}$, $\Lambda$, $\Omega$, $\Gamma$, and the punctured $\beta\mathbb{N}$ separation.

**Main declarations**

- `Topology.finMinFun`, `Topology.HasSingleSelection`, `Topology.HasFinSelection`, `Topology.HasUnionFinSelection`, `Topology.HasMinFinSelection`, `Topology.HasMinFinOrZeroSelection`, `Topology.HasAbsMinFinOrUnifSelection`, `Topology.HasSeqSingleSelection`, `Topology.HasSeqFinSelection`, `Topology.HasSeqMinFinSelection`, `Topology.HasSeqAbsMinFinOrUnifSelection`.
- `Topology.hasSingleSelection_properCoversIn_iff_largeCoversIn`, `Topology.hasFinSelection_properCoversIn_iff_largeCoversIn`, `Topology.hasUnionFinSelection_properCoversIn_iff_largeCoversIn`, `Topology.hasSingleSelection_omegaCoversIn_gamma_iff_eventually_mem`, `Topology.hasFinSelection_omegaCoversIn_gamma_iff_eventually_mem`, `Topology.hasUnionFinSelection_omegaCoversIn_gamma_iff_eventually_mem`, `Topology.hasFinSelection_omegaCoversIn_gamma_iff_hasSingleSelection`, `Topology.hasFinSelection_gammaCoversIn_proper_iff_hasUnionFinSelection`, `Topology.hasUnionFinSelection_properCoversIn_iff_omegaCoversIn`, `Topology.hasUnionFinSelection_countable_properCoversIn_iff_gammaCoversIn`.
- `Topology.CountablyCompactSpace.hasUnionFinSelection_gammaOpenCovers_gamma`, `Topology.not_hasUnionFinSelection_properOpenCovers_of_not_compactSpace`, `Topology.PuncturedUltrafilterNat`, `Topology.exists_infinite_t2_zeroDim_gamma_not_omega_unionFinSelection`.

**Literature-linked results**

- *theorem, close match* — Core Scheepers reductions across O, Lambda, Omega, Gamma covers and punctured Stone-Čech remainder separation. (8 declarations; Scheepers 1996; Just, Miller, Scheepers & Szeptycki 1996; Babinkostova, Kočinac & Scheepers 2003; Scheepers 2009)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Scheepers 1996](https://doi.org/10.1016/0166-8641(95)00067-4), *Combinatorics of open covers I: Ramsey theory*; [Just, Miller, Scheepers & Szeptycki 1996](https://doi.org/10.1016/s0166-8641(96)00075-2), *The combinatorics of open covers II*; [Scheepers 2009](https://doi.org/10.1285/i15900932v22n2p3), *Selection principles and covering properties in Topology*; [Babinkostova, Kočinac & Scheepers 2003](https://doi.org/10.1016/j.topol.2003.08.019), *Combinatorics of open covers (VIII)*


### Continuum Cardinals $\mathfrak{d}$ and $\mathrm{cov}(\mathcal{M})$ and Martin's Axiom

`PaperLib.Topology.SelectionPrinciples.ContinuumCardinals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/ContinuumCardinals.lean) · 35 public theorems · 14 definitions · 876 lines

Flags: 1 formalization caveat

Building on `Cardinal.dominatingNumber` ($\mathfrak{d}$) from `PaperLib.Topology.SelectionPrinciples.BaireCardinals`, this module develops additional combinatorial characterizations of $\mathfrak{d}$, Martin's Axiom below a cardinal, and the covering number of the meager ideal $\mathrm{cov}(\mathcal{M})$:

1. **Further properties of $\mathfrak{d}$ (`Cardinal.dominatingNumber`)**: uncountability (`Cardinal.aleph_one_le_dominatingNumber`), infinitely-often non-dominance witnesses (`Cardinal.exists_frequently_le_of_card_lt_dominatingNumber`, `Cardinal.exists_frequently_lt_of_card_lt_dominatingNumber`), van Douwen's pointwise dominance equality (`Cardinal.dominatingNumber_eq_sInf_forall_le`), and Blass's interval-dominance lemma (`Cardinal.exists_strictMono_interval_dominating`).
2. **Martin's Axiom below a cardinal (`Cardinal.MartinsAxiomBelow`)**: the predicate $\forall \kappa < \lambda,\; \mathrm{MA}(\kappa)$, downward monotonicity, unconditional validity for $\lambda \le \aleph_1$, equivalence with full $\mathrm{MA}$ at $\mathfrak{c}$, and validity at $\mathfrak{d}$ under $\mathrm{MA}$ or $\mathrm{CH}$.
3. **Covering number of the meager ideal $\mathrm{cov}(\mathcal{M})$ (`Cardinal.covMeager`)**: minimum cardinality of a meager cover of $\mathbb{R}$, dense-subspace category transfer (`Topology.isMeagre_subtype_iff_image_val`), Polish-space invariance across $\mathbb{R}$, Cantor space $\mathbb{N} \to \mathrm{Bool}$, and Baire space $\mathbb{N} \to \mathbb{N}$, generic filter existence on countable preorders below $\mathrm{cov}(\mathcal{M})$ (`Order.exists_pfilter_isGeneric_of_lt_covMeager`), and the strict bound $\kappa < \mathrm{cov}(\mathcal{M})$ under $\mathrm{MA}(\kappa)$.

**Main declarations**

- `Cardinal.bddBelow_setOf_card_isDominatingSeq`, `Cardinal.nonempty_setOf_card_isDominatingSeq`, `Cardinal.exists_frequently_le_of_card_lt_dominatingNumber`, `Cardinal.exists_frequently_lt_of_card_lt_dominatingNumber`, `Cardinal.aleph0_lt_dominatingNumber`, `Cardinal.aleph_one_le_dominatingNumber`, `Cardinal.dominatingNumber_eq_sInf_forall_le`, `Cardinal.exists_strictMono_interval_dominating`
- `Cardinal.MartinsAxiomBelow`, `Cardinal.martinsAxiomBelow_def`, `Cardinal.martinsAxiomBelow_iff`, `Cardinal.MartinsAxiomBelow.anti`, `Cardinal.martinsAxiomBelow_continuum_iff_martinsAxiomFull`, `Cardinal.martinsAxiomBelow_of_le_aleph_one`, `Cardinal.martinsAxiomBelow_aleph_one`, `Cardinal.MartinsAxiomFull.martinsAxiomBelow_dominatingNumber`, `Cardinal.ContinuumHypothesis.martinsAxiomBelow_dominatingNumber`
- `Topology.isMeagre_preimage_subtype_val_of_dense`, `Topology.isMeagre_subtype_iff_image_val`, `Cardinal.covMeager`, `Cardinal.covMeager_def`, `Cardinal.bddBelow_setOf_card_meagre_cover`, `Cardinal.nonempty_setOf_card_meagre_cover`, `Cardinal.exists_meagre_cover_card_eq_covMeager`, `Cardinal.covMeager_le_of_meagre_cover`, `Cardinal.lt_covMeager_iff`, `Cardinal.exists_notMem_sUnion_of_card_lt_covMeager`, `Cardinal.aleph0_lt_covMeager`, `Cardinal.aleph_one_le_covMeager`, `Cardinal.covMeager_le_continuum`, `Cardinal.covMeager_eq_sInf_cantor`, `Cardinal.covMeager_eq_sInf_baire`, `Cardinal.lt_covMeager_iff_cantor`, `Cardinal.lt_covMeager_iff_baire`
- `Order.exists_pfilter_isGeneric_of_lt_covMeager`, `Order.exists_pfilter_isGeneric_of_card_lt_covMeager`, `Cardinal.MartinsAxiom.lt_covMeager`

**Literature-linked results**

- *theorem, exact match* — Cantor/Baire space equivalence for cov(M), Rasiowa-Sikorski generic filter below cov(M), and Martin's Axiom lower bounds. (8 declarations; Blass 2009; Martin & Solovay 1970; Bartoszyński & Judah 1995; Bartoszyński 1987)

**Sources**: [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Blass 2009](https://doi.org/10.1007/978-1-4020-5764-9_7), *Combinatorial Cardinal Characteristics of the Continuum*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal Cohen extensions*; [Bartoszyński 1987](https://doi.org/10.4064/fm-127-3-225-239), *Combinatorial aspects of measure and category*


### Cover Classes, Refinements, and Shrinkable Open Covers for Selection Principles

`PaperLib.Topology.SelectionPrinciples.Covers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/Covers.lean) · 113 public theorems · 25 definitions · 957 lines

Foundational hierarchy of cover classes for topological selection principles (Scheepers, Just--Miller--Scheepers--Szeptycki, Bukovský): proper ($o$-), large ($\lambda$-), $\omega$-, and $\gamma$-covers, unrestricted cover variants, relative cover collections $\Phi(\mathcal{A})$, countable subfamilies, set and closure refinements, and shrinkable open covers $\Phi^{\mathrm{sh}}$.

**Main declarations**

- `Topology.IsProperCover`, `Topology.IsLargeCover`, `Topology.IsOmegaCover`, `Topology.IsGammaCover`, `Topology.IsUnrestrictedCover`, `Topology.IsUnrestrictedOmegaCover`, `Topology.IsUnrestrictedGammaCover`: proper and unrestricted cover predicates (`_def`, `_iff`).
- `Topology.IsRefinement`, `Topology.IsClosureRefinement`, `Topology.IsShrinkableOpenCover`: set refinement, closure refinement, and shrinkable open cover predicates.
- `Topology.properCoversIn`, `Topology.largeCoversIn`, `Topology.omegaCoversIn`, `Topology.gammaCoversIn`, `Topology.unrestrictedCoversIn`, `Topology.unrestrictedOmegaCoversIn`, `Topology.unrestrictedGammaCoversIn`, `Topology.countableSubfamilies`, `Topology.properOpenCovers`, `Topology.largeOpenCovers`, `Topology.omegaOpenCovers`, `Topology.gammaOpenCovers`, `Topology.shrinkableProperOpenCovers`, `Topology.shrinkableOmegaOpenCovers`, `Topology.shrinkableGammaOpenCovers`: cover collections.
- `Topology.IsGammaCover.isOmegaCover`, `Topology.IsOmegaCover.isLargeCover`, `Topology.IsLargeCover.isProperCover`, `Topology.IsOmegaCover.infinite`, `Topology.IsLargeCover.diff_finite`, `Topology.IsOmegaCover.diff_finite`, `Topology.IsGammaCover.diff_finite`: hierarchy and finite-deletion stability.
- `Topology.IsGammaCover.exists_countable_subset`, `Topology.IsGammaCover.exists_injective_seq_eventually_mem`, `Topology.isGammaCover_range_of_eventually_mem`, `Topology.isGammaCover_range_of_injective_eventually_mem`, `Topology.isGammaCover_iff_exists_injective_seq_of_countable`: countable $\gamma$-subcovers and sequential characterizations.
- `Topology.exists_common_refinement_properCoversIn`, `Topology.exists_common_refinement_omegaCoversIn`, `Topology.exists_common_refinement_gammaCoversIn`, `Topology.exists_refining_seq_omegaCoversIn`, `Topology.exists_refining_seq_gammaCoversIn`: common refinements and refining chains.
- `Topology.shrinkableProperOpenCovers_eq_properOpenCovers`, `Topology.shrinkableOmegaOpenCovers_eq_omegaOpenCovers`: regular-space shrinkability.
- `Topology.exists_isGammaCover_nat`, `Topology.exists_isOmegaCover_not_isGammaCover_nat`, `Topology.exists_isLargeCover_not_isOmegaCover_nat`, `Topology.exists_isProperCover_not_isLargeCover_nat`, `Topology.exists_mem_shrinkableGammaOpenCovers_real`, `Topology.exists_isRefinement_not_isClosureRefinement_real`: `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Inclusions among cover classes, common refinement properties, and shrinkability equivalences. (9 declarations; Scheepers 1996; Just, Miller, Scheepers & Szeptycki 1996; Bukovský & Haleš 2007)

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Scheepers 1996](https://doi.org/10.1016/0166-8641(95)00067-4), *Combinatorics of open covers I: Ramsey theory*; [Just, Miller, Scheepers & Szeptycki 1996](https://doi.org/10.1016/s0166-8641(96)00075-2), *The combinatorics of open covers II*; [Bukovský & Haleš 2007](https://doi.org/10.1016/j.topol.2006.09.008), *QN-spaces, wQN-spaces and covering properties*


### Strong Countable Fan Tightness and Countable Fan Tightness

`PaperLib.Topology.SelectionPrinciples.FanTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/FanTightness.lean) · 72 public theorems · 5 definitions · 714 lines

Foundational theory of countable fan tightness (Arhangel'skii) and strong countable fan tightness (Sakai) at a point and globally on topological spaces, together with their selection-principle characterizations on point-closure families, cardinal-tightness bounds, structural stability, and separating witnesses under standard Lean axioms:

- **Point-closure families** (`Topology.closureFamiliesAt`): for $x \in X$, the grill $\Omega_x := \{A \subseteq X \mid x \in \overline{A}\}$ of subsets accumulating at $x$, closed under supersets, continuous images, and finite-union splitting.
- **Strong countable fan tightness and countable fan tightness** (`Topology.HasStrongCountableFanTightnessAt`, `Topology.HasCountableFanTightnessAt`, `Topology.HasStrongCountableFanTightness`, `Topology.HasCountableFanTightness`): local and global definitions, `Finset`-valued and nonempty-finite characterizations, countable-subset reductions, and Sakai--Scheepers equivalences with $S_1(\Omega_x, \Omega_x)$ and $S_{\mathrm{fin}}(\Omega_x, \Omega_x)$.
- **Hierarchy and cardinal bounds**: strong countable fan tightness implies countable fan tightness, countable fan tightness at $x$ bounds local tightness by $t(x, X) \le \aleph_0$ (`HasCountableFanTightnessAt.pointTightness_le_aleph0`), global countable fan tightness implies `TopologicalSpace.IsCountablyTight X` and $t(X) \le \aleph_0$, and countably generated neighborhood filters (hence first-countable, second-countable, and discrete spaces) satisfy strong countable fan tightness.
- **Structural stability and witnesses**: heredity along `Topology.IsInducing` maps and subspaces, forward transfer along continuous open maps, invariance under open embeddings, homeomorphisms, disjoint sums, and topological sigma types, positive witnesses on `Empty`, $\mathbb{N}$, $[0, 1]$, and $\mathbb{R}$, and negative witnesses for `TopologicalSpace.cocountableTopology` on uncountable types and on $\mathbb{R}$.

**Main declarations**

- `Topology.closureFamiliesAt`, `Topology.mem_closureFamiliesAt_iff`, `Topology.mem_closureFamiliesAt_union_iff`, `Topology.ContinuousAt.image_mem_closureFamiliesAt`, `Topology.IsInducing.mem_closureFamiliesAt_iff`.
- `Topology.HasStrongCountableFanTightnessAt`, `Topology.HasCountableFanTightnessAt`, `Topology.HasStrongCountableFanTightness`, `Topology.HasCountableFanTightness`, `Topology.hasCountableFanTightnessAt_iff_finset`, `Topology.hasCountableFanTightness_iff_finset`, `Topology.hasStrongCountableFanTightnessAt_iff_hasSingleSelection`, `Topology.hasCountableFanTightnessAt_iff_hasFinSelection`, `Topology.hasStrongCountableFanTightnessAt_iff_countable`, `Topology.hasCountableFanTightnessAt_iff_countable`.
- `Topology.HasStrongCountableFanTightnessAt.hasCountableFanTightnessAt`, `Topology.HasStrongCountableFanTightness.hasCountableFanTightness`, `Topology.HasCountableFanTightnessAt.exists_countable_subset_closure`, `Topology.HasCountableFanTightnessAt.pointTightness_le_aleph0`, `Topology.HasCountableFanTightness.isCountablyTight`, `Topology.HasCountableFanTightness.topologicalTightness_le_aleph0`, `Topology.hasStrongCountableFanTightnessAt_of_isCountablyGenerated`, `Topology.hasStrongCountableFanTightness_of_firstCountableTopology`.
- `Topology.IsInducing.hasStrongCountableFanTightnessAt`, `Topology.IsInducing.hasCountableFanTightnessAt`, `Topology.IsInducing.hasStrongCountableFanTightness`, `Topology.IsInducing.hasCountableFanTightness`, `Topology.HasStrongCountableFanTightness.subtype`, `Topology.HasCountableFanTightness.subtype`, `Topology.HasStrongCountableFanTightness.of_continuous_isOpenMap_surjective`, `Topology.HasCountableFanTightness.of_continuous_isOpenMap_surjective`, `Topology.Homeomorph.hasStrongCountableFanTightness_iff`, `Topology.Homeomorph.hasCountableFanTightness_iff`, `Topology.HasStrongCountableFanTightness.sum`, `Topology.HasCountableFanTightness.sum`, `Topology.hasStrongCountableFanTightness_sigma_iff`, `Topology.hasCountableFanTightness_sigma_iff`.
- `Topology.hasStrongCountableFanTightness_real`, `Topology.hasCountableFanTightness_real`, `Topology.not_hasCountableFanTightness_cocountableTopology`, `Topology.not_hasStrongCountableFanTightness_cocountableTopology`, `Topology.not_hasCountableFanTightness_cocountableTopology_real`, `Topology.not_hasStrongCountableFanTightness_cocountableTopology_real`.

**Literature-linked results**

- *theorem, close match* — Selection-principle equivalences for strong and countable fan tightness, tightness bounds, and open-map/subspace invariance. (7 declarations; Sakai 1988; Arhangel'skii & Bella 1996; Babinkostova, Kočinac & Scheepers 2003; Scheepers 1996)

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Arhangel'skii & Bella 1996](https://openalex.org/W1502822785), *Countable fan-tightness versus countable tightness*; [Sakai 1988](https://doi.org/10.1090/s0002-9939-1988-0964873-0), *Property C'' and Function Spaces*; [Babinkostova, Kočinac & Scheepers 2003](https://doi.org/10.1016/j.topol.2003.08.019), *Combinatorics of open covers (VIII)*; [Scheepers 1996](https://doi.org/10.1016/0166-8641(95)00067-4), *Combinatorics of open covers I: Ramsey theory*; [Arhangel'skii 1978](https://doi.org/10.1070/rm1978v033n06abeh003884), *Structure and classification of topological spaces and cardinal invariants*


### Measurable Function Families, Zero-Accumulation Properties, and Sublevel Covers

`PaperLib.Topology.SelectionPrinciples.FunctionFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/FunctionFamily.lean) · 115 public theorems · 29 definitions · 1,067 lines

Theory connecting set families $\mathcal{A} \subseteq \mathcal{P}(X)$ to $\mathcal{A}$-measurable and upper $\mathcal{A}$-semimeasurable real functions, Bukovský's zero-accumulation properties $(\mathcal{O}_{\mathbf{0}})$, $(\Omega_{\mathbf{0}})$, $(\Gamma_{\mathbf{0}})$, strict absolute sublevel covers $\mathcal{U}^\varepsilon(F)$, and sharp uniform-or-cover dichotomies.

**Main declarations**

- `Topology.HasEmptyAndUniv`, `Topology.openSets`, `Topology.measurableSets`, `MeasureTheory.IsSetAlgebra.hasEmptyAndUniv`, `Topology.prodZeroBasicNhds`, `Topology.mem_nhds_zero_pi_iff`, `Topology.nonnegFuns`, `Topology.absFunFamily`, `Topology.continuousRealFuns`, `Topology.upperSemicontinuousRealFuns`, `Topology.nonnegUpperSemicontinuousRealFuns`.
- `Topology.IsOpenRealInterval`, `Topology.IsFamilyMeasurable`, `Topology.familyMeasurableFuns`, `Topology.IsUpperFamilySemimeasurable`, `Topology.upperFamilySemimeasurableFuns`, `Topology.natCylinderSet`, `Topology.IsNatSeqFamilyMeasurable`, `Topology.realOpenBoxSet`, `Topology.IsRealSeqFamilyMeasurable`, `Topology.complIndicatorFun`, and canonical `openSets`/`measurableSets` bridges to `Continuous`, `UpperSemicontinuous`, and `Measurable`.
- `Topology.HasOZeroProp`, `Topology.HasOmegaZeroProp`, `Topology.HasGammaZeroProp`, `Topology.strictAbsSublevelSet`, `Topology.strictAbsSublevelCover`, `Topology.TendstoUniformlyToZero`, uniform-or-cover characterizations, and vanishing-radius dichotomies.

**Literature-linked results**

- *theorem, close match* — Zero-accumulation dichotomies between uniform convergence to zero on subsequences and open/omega/gamma strict sublevel covers. (7 declarations; Bukovský, Recław & Repický 1991; Bukovský & Haleš 2007; Chistyakov 2005; Gerlits & Nagy 1982)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Bukovský, Recław & Repický 1991](https://doi.org/10.1016/0166-8641(91)90098-7), *Spaces not distinguishing pointwise and quasinormal convergence of real functions*; [Bukovský & Haleš 2007](https://doi.org/10.1016/j.topol.2006.09.008), *QN-spaces, wQN-spaces and covering properties*; [Chistyakov 2005](https://doi.org/10.1016/j.jmaa.2005.02.028), *The optimal form of selection principles for functions of a real variable*; [Gerlits & Nagy 1982](https://doi.org/10.1016/0166-8641(82)90065-7), *Some properties of C(X), I*


### Topological Selection Games $G_1$, $G_{\mathrm{fin}}$, and $G_k$

`PaperLib.Topology.SelectionPrinciples.Games` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/Games.lean) · 77 public theorems · 29 definitions · 989 lines

Infinite two-player selection games associated with Scheepers' selection principles on arbitrary set families $\mathcal{A}, \mathcal{B} \subseteq \mathcal{P}(\alpha)$:

- **Single-selection game $G_1(\mathcal{A}, \mathcal{B})$**: in round $n \in \mathbb{N}$, Alice plays $A_n \in \mathcal{A}$ and Bob responds with $b_n \in A_n$; Bob wins if $\{b_n : n \in \mathbb{N}\} \in \mathcal{B}$, and Alice wins otherwise.
- **Finite-selection game $G_{\mathrm{fin}}(\mathcal{A}, \mathcal{B})$**: in round $n \in \mathbb{N}$, Alice plays $A_n \in \mathcal{A}$ and Bob responds with a finite subset $B_n \subseteq A_n$; Bob wins if $\bigcup_{n \in \mathbb{N}} B_n \in \mathcal{B}$, and Alice wins otherwise.
- **Exact-$k$ selection game $G_k(\mathcal{A}, \mathcal{B})$**: in round $n \in \mathbb{N}$, Alice plays $A_n \in \mathcal{A}$ and Bob responds with a finite subset $B_n \subseteq A_n$ of cardinality $|B_n| = k$; Bob wins if $\bigcup_{n \in \mathbb{N}} B_n \in \mathcal{B}$, and Alice wins otherwise.

**Main declarations**

- `Topology.SingleGameAliceStrategy`, `Topology.SingleGameAliceStrategy.IsWinning`, `Topology.AliceWinsSingleGame`, `Topology.SingleGameBobStrategy`, `Topology.SingleGameBobStrategy.IsWinning`, `Topology.BobWinsSingleGame`, `Topology.IsSingleGameIndeterminate`: strategies and outcomes for $G_1(\mathcal{A}, \mathcal{B})$.
- `Topology.FinGameAliceStrategy`, `Topology.FinGameAliceStrategy.IsWinning`, `Topology.AliceWinsFinGame`, `Topology.FinGameBobStrategy`, `Topology.FinGameBobStrategy.IsWinning`, `Topology.BobWinsFinGame`, `Topology.IsFinGameIndeterminate`: strategies and outcomes for $G_{\mathrm{fin}}(\mathcal{A}, \mathcal{B})$.
- `Topology.CardGameAliceStrategy`, `Topology.CardGameAliceStrategy.IsWinning`, `Topology.AliceWinsCardGame`, `Topology.CardGameBobStrategy`, `Topology.CardGameBobStrategy.IsWinning`, `Topology.BobWinsCardGame`, `Topology.IsCardGameIndeterminate`: strategies and outcomes for $G_k(\mathcal{A}, \mathcal{B})$.
- `Topology.BobWinsSingleGame.bobWinsFinGame`, `Topology.AliceWinsFinGame.aliceWinsSingleGame`, `Topology.not_aliceWinsFinGame_of_not_aliceWinsSingleGame`, `Topology.hasSingleSelection_of_not_aliceWinsSingleGame`, `Topology.BobWinsSingleGame.hasSingleSelection`, `Topology.hasFinSelection_of_not_aliceWinsFinGame`, `Topology.BobWinsFinGame.hasFinSelection`: Scheepers' game-to-selection hierarchy.
- `Topology.aliceWinsCardGame_zero_iff`, `Topology.bobWinsCardGame_zero_iff`, `Topology.aliceWinsCardGame_one_iff`, `Topology.bobWinsCardGame_one_iff`, `Topology.BobWinsCardGame.bobWinsFinGame`, `Topology.AliceWinsFinGame.aliceWinsCardGame`, `Topology.BobWinsSingleGame.bobWinsCardGame`, `Topology.AliceWinsCardGame.aliceWinsSingleGame`: $G_k$ boundary lemmas and block-padding reductions.
- `Topology.AreDualGameOutcomes`, `Topology.areDualGameOutcomes_cardGame_zero_compl`, `Topology.bobWinsSingleGame_singleton_univ_nat`, `Topology.aliceWinsCardGame_zero_and_not_one_singleton_univ_nat`, `Topology.exists_aliceWinsSingleGame_and_bobWinsCardGame_two_nat`: duality and witnesses on $\mathbb{N}$.

**Literature-linked results**

- *theorem, close match* — Determinacy exclusions, implications between G_1, G_fin, G_k, and selection-principle characterizations. (6 declarations; Scheepers 1996; Just, Miller, Scheepers & Szeptycki 1996; Scheepers & Tall 2010)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*; [Scheepers 1996](https://doi.org/10.1016/0166-8641(95)00067-4), *Combinatorics of open covers I: Ramsey theory*; [Just, Miller, Scheepers & Szeptycki 1996](https://doi.org/10.1016/s0166-8641(96)00075-2), *The combinatorics of open covers II*; [Scheepers & Tall 2010](https://doi.org/10.4064/fm210-1-1), *Lindelöf indestructibility, topological games and selection principles*; [Scheepers 2009](https://doi.org/10.1285/i15900932v22n2p3), *Selection principles and covering properties in Topology*


### Property $(\gamma)$, Rothberger Spaces, Absolute Measure Zero, and Galvin--Miller

`PaperLib.Topology.SelectionPrinciples.GammaSets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/GammaSets.lean) · 39 public theorems · 8 definitions · 882 lines

Layer 3 theory of topological $\gamma$-sets, Rothberger spaces, absolute measure zero sets on $\mathbb{R}$, Booth's lemma, and the Galvin--Miller theorem under Martin's Axiom:

- `Topology.HasGammaProperty`, `Topology.IsRothbergerSpace`, and `MeasureTheory.IsAbsoluteMeasureZero` with `_def`/`_iff` APIs, sequential $\gamma$-set characterization, $\sigma$-ideal closure, and Bukovský's Theorem 8.2 intrinsic characterization `MeasureTheory.isAbsoluteMeasureZero_iff_forall_subtype_measure_eq_zero`.
- **Gerlits--Nagy theorem**: `Topology.HasGammaProperty.frechetUrysohnSpace_continuousRealFuns` (for $T_1$ spaces) and `Topology.frechetUrysohnSpace_continuousRealFuns_iff_hasGammaProperty` (for $T_{3.5}$ spaces).
- **Covering and measure hierarchy**: `HasGammaProperty` $\Rightarrow$ `IsRothbergerSpace` $\Rightarrow$ `Descriptive.IsStrongMeasureZeroReal` $\Rightarrow$ `IsAbsoluteMeasureZero`.
- **Booth's lemma and Galvin--Miller**: `Forcing.HasStrongFinInter`, `Forcing.exists_pseudoIntersection_of_martinsAxiom`, `Topology.hasGammaProperty_of_martinsAxiom`, and `MA` / `MA + ¬CH` corollaries for subsets of $\mathbb{R}$ below $\mathfrak{c}$ and of size $\aleph_1$, plus `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `Topology.HasGammaProperty`, `Topology.hasGammaProperty_iff_exists_injective_seq`, `Topology.HasGammaProperty.of_countable`, `Topology.IsRothbergerSpace`, `Topology.IsRothbergerSpace.of_countable`, `Topology.not_isRothbergerSpace_empty`
- `MeasureTheory.IsAbsoluteMeasureZero`, `MeasureTheory.isAbsoluteMeasureZero_empty`, `MeasureTheory.isAbsoluteMeasureZero_singleton`, `MeasureTheory.IsAbsoluteMeasureZero.mono`, `MeasureTheory.IsAbsoluteMeasureZero.iUnion`, `Set.Countable.isAbsoluteMeasureZero`, `MeasureTheory.isAbsoluteMeasureZero_iff_forall_subtype_measure_eq_zero`
- `Topology.HasGammaProperty.frechetUrysohnSpace_continuousRealFuns`, `Topology.frechetUrysohnSpace_continuousRealFuns_imp_hasGammaProperty`, `Topology.frechetUrysohnSpace_continuousRealFuns_iff_hasGammaProperty`
- `Topology.HasGammaProperty.isRothbergerSpace`, `Topology.IsRothbergerSpace.isStrongMeasureZeroReal`, `Descriptive.IsStrongMeasureZeroReal.isAbsoluteMeasureZero`, `Topology.HasGammaProperty.isAbsoluteMeasureZero`, `Topology.frechetUrysohnSpace_continuousRealFuns_imp_isAbsoluteMeasureZero`
- `Forcing.HasStrongFinInter`, `Forcing.exists_pseudoIntersection_of_martinsAxiom`, `Topology.hasGammaProperty_of_martinsAxiom`, `Topology.hasGammaProperty_of_martinsAxiomFull`, `Topology.hasGammaProperty_and_frechetUrysohn_of_martinsAxiomFull`, `Topology.hasGammaProperty_of_martinsAxiomFull_not_ch`, `Topology.hasGammaProperty_and_frechetUrysohn_of_mk_eq_aleph_one`

**Literature-linked results**

- *theorem, exact match* — Gerlits-Nagy Fréchet-Urysohn characterization of C_p(X), Booth's lemma under MA, and Galvin-Miller uncountable gamma-sets. (8 declarations; Gerlits & Nagy 1982; Galvin & Miller 1984; Booth 1970; Martin & Solovay 1970)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Gerlits & Nagy 1982](https://doi.org/10.1016/0166-8641(82)90065-7), *Some properties of C(X), I*; [Galvin & Miller 1984](https://doi.org/10.1016/0166-8641(84)90038-5), *γ-sets and other singular sets of real numbers*; [Booth 1970](https://doi.org/10.1016/0003-4843(70)90005-7), *Ultrafilters on a countable set*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal Cohen extensions*


### Iterated Star Selection Principles and Hurewicz Covering Properties

`PaperLib.Topology.SelectionPrinciples.IteratedStarSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/IteratedStarSelection.lean) · 62 public theorems · 8 definitions · 621 lines

Hurewicz, star-Hurewicz, strongly star-Hurewicz, and selectively strongly star-Hurewicz properties (`Topology.IsHurewiczSpace`, `Topology.IsStarHurewiczSpace`, `Topology.IsStronglyStarHurewiczSpace`, `Topology.IsSelStronglyStarHurewicz`), iterated $n$-star Menger and Rothberger properties (`Topology.IsNStarMengerSpace`, `Topology.IsStronglyNStarMengerSpace`, `Topology.IsNStarRothbergerSpace`, `Topology.IsStronglyNStarRothbergerSpace`), `Set.IsOpenCover` and `Topology.coverStar` characterizations, base equivalences at $n = 0, 1$, the unconditional selection hierarchy, and homeomorphism invariance under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`isMengerSpace_iff_isOpenCover`, `isStarMengerSpace_iff_isOpenCover`, `isStronglyStarMengerSpace_iff_isOpenCover`, `isStarRothbergerSpace_iff_isOpenCover`, `isStronglyStarRothbergerSpace_iff_isOpenCover`, `isSelStronglyStarMenger_iff_coverStar`, `isRothbergerSpace_iff_isOpenCover`, `IsHurewiczSpace`, `isHurewiczSpace_def`, `isHurewiczSpace_iff`, `IsStarHurewiczSpace`, `isStarHurewiczSpace_def`, `isStarHurewiczSpace_iff`, `IsStronglyStarHurewiczSpace`, `isStronglyStarHurewiczSpace_def`, `isStronglyStarHurewiczSpace_iff`, `IsSelStronglyStarHurewicz`, `isSelStronglyStarHurewicz_def`, `isSelStronglyStarHurewicz_iff`, `IsNStarMengerSpace`, `isNStarMengerSpace_def`, `isNStarMengerSpace_iff`, `IsStronglyNStarMengerSpace`, `isStronglyNStarMengerSpace_def`, `isStronglyNStarMengerSpace_iff`, `IsNStarRothbergerSpace`, `isNStarRothbergerSpace_def`, `isNStarRothbergerSpace_iff`, `IsStronglyNStarRothbergerSpace`, `isStronglyNStarRothbergerSpace_def`, `isStronglyNStarRothbergerSpace_iff`, `isNStarMengerSpace_zero_iff`, `isNStarMengerSpace_one_iff`, `isStronglyNStarMengerSpace_one_iff`, `isNStarRothbergerSpace_zero_iff`, `isNStarRothbergerSpace_one_iff`, `isStronglyNStarRothbergerSpace_one_iff`, `IsHurewiczSpace.of_compactSpace`, `IsHurewiczSpace.isMengerSpace`, `IsHurewiczSpace.isSelStronglyStarHurewicz` …

**Literature-linked results**

- *theorem, close match* — Hierarchy of implications among Hurewicz, star-Hurewicz, and iterated n-star Menger/Rothberger spaces. (7 declarations; Bonanzinga, Cammaroto & Kočinac 2004; Kočinac 1999; Alas, Junqueira & Wilson 2011; Song 2013)

**Sources**: Engelking 1989, *General Topology*; [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Bonanzinga, Cammaroto & Kočinac 2004](https://doi.org/10.4995/agt.2004.1996), *Star-Hurewicz and related properties*; [Kočinac 1999](https://doi.org/10.5486/pmd.1999.2097), *Star-Menger and related spaces*; [Alas, Junqueira & Wilson 2011](https://doi.org/10.1016/j.topol.2010.12.012), *Countability and star covering properties*; [Casas-de la Rosa, García-Balán & Szeptycki 2018](https://doi.org/10.1016/j.topol.2017.11.034), *Some star and strongly star selection principles*; [Song 2013](https://doi.org/10.1016/j.topol.2012.12.006), *Absolutely strongly star-Menger spaces*


### Luzin Almost Disjoint Families, $\Psi$-Space Regularity, and Clopen Separation on $\omega_1$

`PaperLib.Topology.SelectionPrinciples.LuzinFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/LuzinFamily.lean) · 41 public theorems · 8 definitions · 705 lines

This module relates `Topology.IsMaximalAlmostDisjointFamily` to order-theoretic maximality (`Maximal Topology.IsAlmostDisjointFamily`), proves density of `Topology.PsiSpace.nat`, separability, regularity, and the Tychonoff ($T_{3.5}$) property for Mrówka–Isbell spaces $\Psi(\mathcal{A})$ of almost disjoint families, defines Luzin sequences (`Topology.IsLuzinSeq`) and Luzin almost disjoint families (`Topology.IsLuzinFamily`) indexed by the space of countable ordinals `TopologicalSpace.FirstUncountableOrdinal`, proves Luzin's 1947 existence theorem under standard Lean axioms via transfinite recursion on $\omega_1$, and establishes order-topological properties of `TopologicalSpace.FirstUncountableOrdinal` including equivalence of countability and boundedness above, non-disjointness of closed unbounded subsets, zero-dimensionality, and cofinality-preserving disjoint clopen separation of disjoint closed subsets.

**Main declarations**

- `Topology.maximal_isAlmostDisjointFamily_iff`, `Topology.isMaximalAlmostDisjointFamily_iff_maximal_and_infinite`, `Topology.IsMaximalAlmostDisjointFamily.maximal`: bridge between `Maximal IsAlmostDisjointFamily` and `IsMaximalAlmostDisjointFamily` (with finite singleton sharpness witness `Topology.maximal_isAlmostDisjointFamily_singleton_univ`).
- `Topology.denseRange_psiSpace_nat`, `Topology.separableSpace_psiSpace`, `Topology.completelyRegularSpace_psiSpace`, `Topology.regularSpace_psiSpace`, `Topology.t3Space_psiSpace`, `Topology.t35Space_psiSpace`: density of isolated natural numbers, separability, regularity, and the Tychonoff property for $\Psi(\mathcal{A})$.
- `Topology.IsLuzinSeq`, `Topology.IsLuzinFamily`, `Topology.isLuzinSeq_iff_Iic`, `Topology.IsLuzinFamily.isAlmostDisjointFamily`, `Topology.IsLuzinFamily.cardinal_mk_eq_aleph_one`, `Topology.IsLuzinFamily.infinite`, `Topology.not_isLuzinFamily_of_countable`: Luzin sequences and Luzin almost disjoint families of cardinality $\aleph_1$.
- `Topology.exists_isLuzinSeq`, `Topology.luzinSeq`, `Topology.isLuzinSeq_luzinSeq`, `Topology.luzinFamily`, `Topology.isLuzinFamily_luzinFamily`, `Topology.cardinal_mk_luzinFamily`: Luzin's 1947 existence theorem under standard Lean axioms.
- `TopologicalSpace.bddAbove_of_countable_firstUncountableOrdinal`, `TopologicalSpace.countable_iff_bddAbove_firstUncountableOrdinal`, `TopologicalSpace.not_disjoint_of_isClosed_not_bddAbove_firstUncountableOrdinal`, `TopologicalSpace.isClopen_Iic_firstUncountableOrdinal`, `TopologicalSpace.isCompact_Iic_firstUncountableOrdinal`, `TopologicalSpace.zeroDimensionalSpace_firstUncountableOrdinal`, `TopologicalSpace.exists_clopen_disjoint_superset_bddAbove_iff_firstUncountableOrdinal`: club intersection, zero-dimensionality, and cofinality-preserving clopen separation on `FirstUncountableOrdinal`.

**Literature-linked results**

- *theorem, close match* — Existence of Luzin families, Tychonoff regularity of Psi(A), and omega_1 pressing-down/clopen separation lemmas. (7 declarations; Hrušák 2014; Mrówka 1955; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Hrušák 2014, *Almost disjoint families and topology*; [Mrówka 1955](https://doi.org/10.4064/fm-41-1-105-106), *On completely regular spaces*


### Cofinality of the Meager Ideal $\mathrm{cof}(\mathcal{M})$

`PaperLib.Topology.SelectionPrinciples.MeagerCofinality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/MeagerCofinality.lean) · 11 public theorems · 1 definitions · 187 lines

Flags: 1 formalization caveat

This module defines the cofinality of the meager ideal $\mathrm{cof}(\mathcal{M})$ on $\mathbb{R}$ (`Cardinal.cofMeager`) as the minimum cardinality of a cofinal basis of meager subsets of $\mathbb{R}$, establishes attainment (`Cardinal.exists_meagre_basis_card_eq_cofMeager`) and threshold characterizations, and proves the standard Cichoń-diagram inequalities $\aleph_1 \le \mathrm{cov}(\mathcal{M}) \le \mathrm{cof}(\mathcal{M}) \le \mathfrak{c}$ together with $\mathrm{cof}(\mathcal{M}) = \aleph_1$ under the Continuum Hypothesis.

**Main declarations**

- `Cardinal.cofMeager`, `Cardinal.cofMeager_def`
- `Cardinal.bddBelow_setOf_card_meagre_basis`, `Cardinal.nonempty_setOf_card_meagre_basis`
- `Cardinal.exists_meagre_basis_card_eq_cofMeager`, `Cardinal.cofMeager_le_of_meagre_basis`
- `Cardinal.lt_cofMeager_iff`, `Cardinal.exists_meagre_not_subset_of_card_lt_cofMeager`
- `Cardinal.covMeager_le_cofMeager`, `Cardinal.aleph_one_le_cofMeager`, `Cardinal.cofMeager_le_continuum`
- `Cardinal.ContinuumHypothesis.cofMeager_eq_aleph_one`

**Literature-linked results**

- *theorem, exact match* — Attainment of cof(M), basic Cichoń inequalities aleph_1 &lt;= cov(M) &lt;= cof(M) &lt;= 2^aleph_0, and CH evaluation. (6 declarations; Blass 2009; Bartoszyński & Judah 1995)

**Sources**: [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Blass 2009](https://doi.org/10.1007/978-1-4020-5764-9_7), *Combinatorial Cardinal Characteristics of the Continuum*


### Menger Spaces and the Selection Hierarchy

`PaperLib.Topology.SelectionPrinciples.Menger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/Menger.lean) · 36 public theorems · 0 definitions · 708 lines

Further theory of Menger topological spaces (`Topology.IsMengerSpace` from `PaperLib.Topology.SelectionPrinciples.StarSelection`), developing explicit and `Finset`-indexed characterizations, selection-principle equivalences (`HasFinSelection` and `HasUnionFinSelection` on unrestricted and proper open covers), covering-hierarchy implications, structural stability, and separating witnesses:

- `Topology.isMengerSpace_iff_explicit`, `Topology.isMengerSpace_iff_finset`, and equivalences with `HasFinSelection` and `HasUnionFinSelection` on both unrestricted open covers and `properOpenCovers`, alongside the corresponding `HasSingleSelection` equivalences for `Topology.IsRothbergerSpace`.
- Covering hierarchy: `HasGammaProperty.isMengerSpace`, `IsMengerSpace.of_compactSpace`, `IsMengerSpace.of_sigmaCompactSpace`, `IsMengerSpace.toLindelofSpace`, `IsMengerSpace.of_isEmpty`, and `IsMengerSpace.of_countable`.
- Structural stability: continuous surjective images, homeomorphism invariance, closed embeddings and closed subspaces, quotients, disjoint sums, and countable topological sigma types.
- Separating witnesses: `Empty` (Menger but not Rothberger), `[0, 1]` and `ℝ` (compact and $\sigma$-compact Menger spaces that are not Rothberger), $\mathbb{N}^{\mathbb{N}}$ (Lindelöf but not Menger), and countable Rothberger-Menger spaces $\mathbb{N}$ and $\mathbb{Q}$.

**Main declarations**

- `Topology.isMengerSpace_iff_explicit`, `Topology.isMengerSpace_iff_finset`, `Topology.isMengerSpace_iff_hasFinSelection`, `Topology.isMengerSpace_iff_hasFinSelection_properOpenCovers`, `Topology.isMengerSpace_iff_hasUnionFinSelection`, `Topology.isMengerSpace_iff_hasUnionFinSelection_properOpenCovers`, `Topology.isRothbergerSpace_iff_hasSingleSelection`, `Topology.isRothbergerSpace_iff_hasSingleSelection_properOpenCovers`.
- `Topology.HasGammaProperty.isMengerSpace`, `Topology.IsMengerSpace.of_compactSpace`, `Topology.IsMengerSpace.of_sigmaCompactSpace`, `Topology.IsMengerSpace.toLindelofSpace`, `Topology.IsMengerSpace.of_isEmpty`, `Topology.IsMengerSpace.of_countable`.
- `Topology.IsMengerSpace.of_continuous_surjective`, `Topology.IsRothbergerSpace.of_continuous_surjective`, `Topology.Homeomorph.isMengerSpace_iff`, `Topology.Homeomorph.isRothbergerSpace_iff`, `Topology.IsClosedEmbedding.isMengerSpace`, `Topology.IsMengerSpace.of_isClosed`, `Topology.IsClosedEmbedding.isRothbergerSpace`, `Topology.IsRothbergerSpace.of_isClosed`, `Topology.IsMengerSpace.sum`, `Topology.IsMengerSpace.sigma`, `Topology.IsMengerSpace.quot`, `Topology.IsMengerSpace.quotient`.
- `Topology.isMengerSpace_empty`, `Topology.isMengerSpace_nat`, `Topology.isMengerSpace_rat`, `Topology.isMengerSpace_Icc_zero_one`, `Topology.not_isRothbergerSpace_Icc_zero_one`, `Topology.isMengerSpace_real`, `Topology.not_isRothbergerSpace_real`, `Topology.lindelofSpace_baire`, `Topology.not_isMengerSpace_baire`, `Topology.exists_nontrivial_menger_separations`.

**Literature-linked results**

- *theorem, exact match* — Selection-principle equivalences for Menger and Rothberger spaces, closed/image preservation, and real/Baire separations. (10 declarations; Kočinac 1999; Scheepers 1996; Just, Miller, Scheepers & Szeptycki 1996; Kočinac 2012)

**Sources**: Engelking 1989, *General Topology*; [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Kočinac 1999](https://doi.org/10.5486/pmd.1999.2097), *Star-Menger and related spaces*; [Scheepers 1996](https://doi.org/10.1016/0166-8641(95)00067-4), *Combinatorics of open covers I: Ramsey theory*; [Just, Miller, Scheepers & Szeptycki 1996](https://doi.org/10.1016/s0166-8641(96)00075-2), *The combinatorics of open covers II*; [Kočinac 2012](https://doi.org/10.48550/arxiv.1201.1576), *Selected results on selection principles*


### Almost Disjoint Families and Mrówka–Isbell $\Psi$-Spaces

`PaperLib.Topology.SelectionPrinciples.MrowkaIsbell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/MrowkaIsbell.lean) · 50 public theorems · 10 definitions · 489 lines

Almost disjoint and maximal almost disjoint (MAD) families on $\mathbb{N}$, Zorn extension of the canonical binary-tree almost disjoint family to a continuum-sized MAD family, and the Mrówka–Isbell space $\Psi(\mathcal{A})$ with its separation, zero-dimensionality, feeble compactness, pseudocompactness, and non-countable-compactness properties.

**Main declarations**

- `Topology.IsAlmostDisjointFamily`, `Topology.IsMaximalAlmostDisjointFamily`: almost disjoint and MAD families on $\mathbb{N}$ (with `_def`/`_iff` APIs).
- `Topology.treeBranchSet`, `Topology.treeBranchFamily`, `Topology.exists_madFamily_superset`, `Topology.continuumMadFamily`, `Topology.baireToContinuumMadFamily`: binary-tree almost disjoint family, Zorn extension to a MAD family, and an embedding $\mathbb{N}^{\mathbb{N}} \hookrightarrow \mathrm{continuumMadFamily}$.
- `Topology.PsiSpace`, `Topology.PsiSpace.nat`, `Topology.PsiSpace.rem`, `Topology.instTopologicalSpacePsiSpace`, `Topology.isClopen_singleton_nat`, `Topology.psiBasicNbhd`, `Topology.isClopen_psiBasicNbhd`: $\Psi(\mathcal{A})$ and its clopen neighborhood basis.
- `Topology.instInfinitePsiSpace`, `Topology.t2Space_psiSpace`, `Topology.zeroDimensionalSpace_psiSpace`, `Topology.isClosed_image_rem`, `Topology.feeblyCompactSpace_psiSpace`, `Topology.isPseudocompact_psiSpace`, `Topology.not_countablyCompactSpace_psiSpace`: topological properties of $\Psi(\mathcal{A})$.
- `Topology.exists_isAlmostDisjointFamily`, `Topology.exists_not_isAlmostDisjointFamily`, `Topology.exists_isMaximalAlmostDisjointFamily`, `Topology.exists_infinite_isAlmostDisjointFamily_not_maximal`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Zorn extension to continuum MAD families and separation/pseudocompactness/non-countable-compactness of Psi(A). (7 declarations; Mrówka 1955; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Mrówka 1955](https://doi.org/10.4064/fm-41-1-105-106), *On completely regular spaces*


### Network Selection Principles ($\mathrm{S}_1(\mathrm{Nw})$ and $\mathrm{S}_{\mathrm{fin}}$)

`PaperLib.Topology.SelectionPrinciples.NetworkSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/NetworkSelection.lean) · 16 public theorems · 5 definitions · 243 lines

Topological selection principles on the family $\mathrm{Nw}(X)$ of countable topological networks of a topological space $X$, introduced by Bonanzinga and Giacopello (*Atti Accad. Peloritana Pericolanti* 101(2), A11 (2023)):

- `Topology.countableNetworks`: the collection $\mathrm{Nw}(X)$ of all countable topological networks on $X$, nonempty if and only if $nw(X) \le \aleph_0$.
- `Topology.IsMNwSelective`: M-nw-selective spaces ($\mathrm{S}_{\mathrm{fin}}(\mathrm{Nw}(X), \mathrm{Nw}(X))$).
- `Topology.IsRNwSelective`: R-nw-selective spaces ($\mathrm{S}_1(\mathrm{Nw}(X), \mathrm{Nw}(X))$).
- `Topology.BgzRNwSelectiveCardBound`, `Topology.BgzMNwSelectiveCardBound`: explicit `Prop` statements of the two cardinality bounds for Hausdorff R-nw-selective and M-nw-selective spaces formulated in the preprint of Bonanzinga, Giacopello, and Zdomskyy (*On some selection principles with networks*).
- Sufficient conditions from countability and second-countability (`Topology.isRNwSelective_of_countable_of_secondCountable`, `Topology.isMNwSelective_of_countable_of_secondCountable`) and concrete witnesses on $\mathbb{Q}$.

**Main declarations**

- `Topology.countableNetworks`, `Topology.countableNetworks_def`, `Topology.mem_countableNetworks_iff`, `Topology.nonempty_countableNetworks_iff_networkWeight_le_aleph0`
- `Topology.IsMNwSelective`, `Topology.isMNwSelective_def`, `Topology.isMNwSelective_iff`
- `Topology.IsRNwSelective`, `Topology.isRNwSelective_def`, `Topology.isRNwSelective_iff`, `Topology.IsRNwSelective.isMNwSelective`
- `Topology.BgzRNwSelectiveCardBound`, `Topology.bgzRNwSelectiveCardBound_def`, `Topology.bgzRNwSelectiveCardBound_iff`
- `Topology.BgzMNwSelectiveCardBound`, `Topology.bgzMNwSelectiveCardBound_def`, `Topology.bgzMNwSelectiveCardBound_iff`
- `Topology.isRNwSelective_of_countable_of_secondCountable`, `Topology.isMNwSelective_of_countable_of_secondCountable`, `Topology.isRNwSelective_rat`, `Topology.isMNwSelective_rat`

**Literature-linked results**

- *theorem, exact match* — Countable network existence, implication R-Nw-selective => M-Nw-selective, and rational-line witnesses. (6 declarations; Bonanzinga & Giacopello 2023; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Bonanzinga & Giacopello 2023](https://doi.org/10.1478/aapp.1012a11), *A generalization of M-separability by networks*; [Bella, Bonanzinga & Matveev 2009](https://doi.org/10.1016/j.topol.2008.12.029), *Variations of selective separability*


### The Niemytzki Plane

`PaperLib.Topology.SelectionPrinciples.NiemytzkiPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/NiemytzkiPlane.lean) · 53 public theorems · 11 definitions · 851 lines

The Niemytzki plane (also known as the Moore plane or tangent disk plane) is the closed upper half-plane $\{(x, y) \in \mathbb{R}^2 : y \ge 0\}$ equipped with the topology in which open Euclidean balls contained in the open upper half-plane form a neighborhood basis at interior points, while open tangent disks together with their tangency point on the real axis form a neighborhood basis at boundary points.

**Main declarations**

- `Topology.NiemytzkiPlane`, `Topology.NiemytzkiPlane.boundaryPt`, `Topology.NiemytzkiPlane.axis`, `Topology.NiemytzkiPlane.openUpper`, `Topology.NiemytzkiPlane.upperBall`, `Topology.NiemytzkiPlane.tangentDisk`: carrier, boundary axis, open upper half-plane, and basic open neighborhoods (with `_def` and `@[simp, grind =] mem_*` APIs).
- `Topology.instTopologicalSpaceNiemytzkiPlane`, `Topology.isOpen_niemytzkiPlane_iff`, `Topology.isOpen_upperBall`, `Topology.isOpen_tangentDisk`: the Niemytzki topology and openness of its basic sets.
- `Topology.isClosed_closedUpperBall`, `Topology.isClosed_closedTangentDisk`, `Topology.t2Space_niemytzkiPlane`, `Topology.regularSpace_niemytzkiPlane`: closed neighborhoods, Hausdorffness, and regularity.
- `Topology.separableSpace_niemytzkiPlane`, `Topology.isClosed_axis`, `Topology.discreteTopology_axis`, `Topology.isOpen_openUpper`, `Topology.dense_openUpper`, `Topology.axis_union_openUpper`, `Topology.disjoint_axis_openUpper`: separability and the decomposition into the closed discrete boundary axis and dense open upper half-plane.
- `Topology.openUpperHomeomorph`, `Topology.secondCountableTopology_openUpper`, `Topology.sigmaCompactSpace_openUpper`: homeomorphism between `NiemytzkiPlane.openUpper` and the Euclidean open upper half-plane, yielding second-countability and $\sigma$-compactness.
- `Topology.card_axis_eq_continuum`, `Topology.not_normalSpace_niemytzkiPlane`: continuum cardinality of the boundary axis and failure of normality via Jones's lemma.

**Literature-linked results**

- *theorem, exact match* — Basic tangent-disk neighborhood properties, separability, uncountable closed discrete boundary, and Jones' non-normality proof. (7 declarations; Engelking 1989; Munkres 2000; Bourbaki 1966)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Sequence Dominance, Haleš's Monotone Bound, and Quasi-Normal Convergence

`PaperLib.Topology.SelectionPrinciples.QuasiNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/QuasiNormal.lean) · 65 public theorems · 10 definitions · 941 lines

Flags: 1 formalization caveat

This module develops Baire-space sequence dominance properties, Haleš's measurable and continuous monotone-decay bound, quasi-normal convergence (`TendstoQuasiNormally`), $QN$-spaces (`IsQNSpace`), and the unconditional Tsaban–Zdomskyy characterization on perfectly normal spaces.

**Main declarations**

- `Topology.IsDominatingSeq`, `Topology.IsFinitelyDominatingSeq`, `Topology.IsEventuallyBoundedSeq`, `Topology.isDominatingSeq_iff_le`, `Topology.not_isDominatingSeq_iff`, `Topology.isFinitelyDominatingSeq_iff_le`, `Topology.not_isFinitelyDominatingSeq_iff`, `Topology.isEventuallyBoundedSeq_iff_lt`, `Topology.not_isEventuallyBoundedSeq_iff`
- `Topology.realSeqToNatSeq`, `Topology.measurable_realSeqToNatSeq`, `Topology.forall_measurable_real_not_isDominatingSeq_iff_nat`, `Topology.forall_measurable_real_not_isFinitelyDominatingSeq_iff_nat`, `Topology.forall_measurable_real_isEventuallyBoundedSeq_iff_nat`
- `Topology.halesMonotoneSeries`, `Topology.halesMonotoneBound`, `Topology.lt_one_of_halesMonotoneBound_lt`, `Topology.measurable_halesMonotoneSeries`, `Topology.measurable_halesMonotoneBound`, `Topology.continuous_halesMonotoneSeries`, `Topology.continuous_halesMonotoneBound`, `Topology.exists_measurable_pos_bound_of_antitone_tendsto{_lt}`, `Topology.exists_continuous_pos_bound_of_antitone_tendsto{_lt}`
- `Topology.TendstoQuasiNormally`, `Topology.IsQNSpace`, `Topology.isQNSpace_of_countable`, `Topology.isQNSpace_of_forall_measurable_nat_isEventuallyBoundedSeq`, `Topology.isQNSpace_iff_forall_borelMeasurable_nat_isEventuallyBoundedSeq`, `Topology.isQNSpace_iff_forall_borelMeasurable_real_isEventuallyBoundedSeq`
- Positive/negative witnesses: `Topology.isDominatingSeq_univ_nat`, `Topology.exists_isFinitelyDominatingSeq_not_isDominatingSeq_nat`, `Topology.exists_not_isEventuallyBoundedSeq_not_isFinitelyDominatingSeq_nat`, `Topology.tendstoQuasiNormally_inv_nat_mul_min_one_abs_real`, `Topology.isQNSpace_nat`, `Topology.not_isQNSpace_baire`, `Topology.exists_continuous_tendsto_zero_not_tendstoQuasiNormally_baire`

**Literature-linked results**

- *theorem, exact match* — Haleš's monotone bound theorem, Borel sequence-dominance characterization of QN-spaces, and non-QN witness on Baire space. (7 declarations; Bukovský, Recław & Repický 1991; Bukovský & Haleš 2007; Bukovský 2008; Tsaban & Zdomskyy 2008)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Bukovský, Recław & Repický 1991](https://doi.org/10.1016/0166-8641(91)90098-7), *Spaces not distinguishing pointwise and quasinormal convergence of real functions*; [Bukovský & Haleš 2007](https://doi.org/10.1016/j.topol.2006.09.008), *QN-spaces, wQN-spaces and covering properties*; [Bukovský 2008](https://doi.org/10.1016/j.topol.2007.10.010), *On wQN_* and wQN^* spaces*; [Tsaban & Zdomskyy 2008](https://doi.org/10.4171/jems/132), *Scales, fields, and a problem of Hurewicz*


### Selective Separability, $H$-Separability, and $mH$-Separability

`PaperLib.Topology.SelectionPrinciples.SelectiveSeparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/SelectiveSeparability.lean) · 22 public theorems · 5 definitions · 598 lines

Definitions, hierarchy, homeomorphism invariance, and cardinal/sequential criteria for $M$-separable (selectively separable), $H$-separable, and $mH$-separable ($wH$-separable) topological spaces.

**Main declarations**

- `Topology.IsMSeparableSpace`, `Topology.IsHSeparableSpace`, `Topology.IsMHSeparableSpace`, `Topology.IsWHSeparableSpace`.
- `Topology.IsHSeparableSpace.isMHSeparableSpace`, `Topology.IsMHSeparableSpace.isMSeparableSpace`, `Topology.IsHSeparableSpace.isMSeparableSpace`, `Topology.IsMSeparableSpace.separableSpace`.
- `Homeomorph.isMSeparableSpace_iff`, `Homeomorph.isHSeparableSpace_iff`, `Homeomorph.isMHSeparableSpace_iff`, `Homeomorph.isWHSeparableSpace_iff`.
- `Topology.pseudointersectionNumber_le_boundingNumber`, `Topology.IsHSeparableSpace.of_countable_piWeight_lt_boundingNumber`, `Topology.IsMHSeparableSpace.of_countable_frechetUrysohnSpace`, `FrechetUrysohnSpace.of_countable_topologicalWeight_lt_pseudointersectionNumber`.
- `Topology.isHSeparableSpace_nat`, `Topology.not_isMSeparableSpace_firstUncountableOrdinal`.

**Literature-linked results**

- *theorem, exact match* — Selective separability hierarchy, cardinal-invariant criteria involving b and p, and ordinal space refutation. (8 declarations; Bella, Bonanzinga & Matveev 2009; Babinkostova 2009; Barman & Dow 2012; Scheepers 2000)

**Sources**: Engelking 1989, *General Topology*; [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Bella, Bonanzinga & Matveev 2009](https://doi.org/10.1016/j.topol.2008.12.029), *Variations of selective separability*; [Babinkostova 2009](https://doi.org/10.1002/malq.200810010), *On some questions about selective separability*; [Scheepers 2000](https://doi.org/10.1016/s0166-8641(98)00141-2), *Combinatorics of open covers (V): Pixley–Roy spaces of sets of reals, and ω-covers*; [Barman & Dow 2012](https://doi.org/10.1016/j.topol.2011.11.048), *Proper forcing axiom and selective separability*


### Set Star-Compact and Set Star-Lindelöf Topological Spaces

`PaperLib.Topology.SelectionPrinciples.SetStarCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/SetStarCovering.lean) · 27 public theorems · 7 definitions · 906 lines

Set-restricted star-covering properties introduced by Kočinac, Konca, and Singh: set starcompactness (`Topology.IsSetStarCompactSpace`), set strong starcompactness (`Topology.IsSetStronglyStarCompactSpace`), set star-Lindelöfness (`Topology.IsSetStarLindelofSpace`), set strong star-Lindelöfness (`Topology.IsSetStronglyStarLindelofSpace`), and the auxiliary preimage covering classes `Topology.IsNearlySetStarLindelofSpace` and `Topology.IsNearlySetStronglyStarLindelofSpace`, together with their implication diagram, $\mathrm{TFAE}$ characterizations on regular para-Lindelöf and meta-Lindelöf spaces, clopen subspace heredity, continuous surjective image invariance, preimage permanence under open closed finite-to-one and open perfect maps, and domain-authentic sharpness witnesses under standard Lean axioms.

**Main declarations**

- `Topology.IsSetStarCompactSpace`, `Topology.IsSetStronglyStarCompactSpace`, `Topology.IsSetStarLindelofSpace`, `Topology.IsSetStronglyStarLindelofSpace`, `Topology.IsNearlySetStarLindelofSpace`, `Topology.IsNearlySetStronglyStarLindelofSpace`: set star-covering and nearly set star-covering classes with `_iff` and `_iff_forall_nonempty` characterizations.
- `CountablyCompactSpace.toIsSetStronglyStarCompactSpace`, `CountablyCompactSpace.toIsSetStronglyStarLindelofSpace`, `LindelofSpace.toIsSetStronglyStarLindelofSpace`: diagram implications from countable compactness and Lindelöfness without extra separation axioms.
- `Topology.regularSpace_paraLindelofSpace_starLindelof_tfae`, `Topology.metaLindelofSpace_starLindelof_tfae`: `List.TFAE` characterizations collapsing the star-Lindelöf hierarchy in regular para-Lindelöf and meta-Lindelöf spaces.
- `IsClopen.isSetStarLindelofSpace`, `IsClopen.isSetStronglyStarLindelofSpace`, `Topology.not_isSetStarLindelofSpace_of_discreteTopology_of_not_countable`: clopen heredity and obstruction on uncountable discrete spaces.
- `Topology.IsSetStarLindelofSpace.of_continuous_surjective`, `Topology.IsSetStronglyStarLindelofSpace.of_continuous_surjective`, `Topology.IsPerfectMap`, `Topology.IsNearlySetStronglyStarLindelofSpace.of_open_closed_finite_to_one`, `Topology.IsNearlySetStarLindelofSpace.of_open_closed_compact_fibers`, `Topology.IsNearlySetStarLindelofSpace.of_open_isPerfectMap`: invariance under continuous surjections and preimages under open closed finite-to-one and open perfect maps.
- `Topology.isSetStronglyStarLindelofSpace_nat`, `Topology.not_isSetStarCompactSpace_nat`, `Topology.isStronglyStarLindelofSpace_psiSpace_treeBranchFamily`, `Topology.not_isSetStronglyStarLindelofSpace_psiSpace_treeBranchFamily`: sharpness witnesses on $\mathbb{N}$ and $\Psi(\mathcal{A})$.

**Literature-linked results**

- *theorem, close match* — Equivalences with para-/meta-Lindelöfness, open-perfect invariance, and Psi-space separation witness. (6 declarations; Alas, Junqueira & Wilson 2011; Xuan & Shi 2016; Song 2008; Bonanzinga, Cuzzupé & Sakai 2017)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Kočinac 1999](https://doi.org/10.5486/pmd.1999.2097), *Star-Menger and related spaces*; [Bonanzinga, Cuzzupé & Sakai 2017](https://doi.org/10.1016/j.topol.2017.02.006), *On selective absolute star-Lindelöfness*; [Bonanzinga & Giacopello 2025](https://doi.org/10.1515/ms-2025-0034), *On some selective star Lindelöf-type properties*; [Alas, Junqueira & Wilson 2011](https://doi.org/10.1016/j.topol.2010.12.012), *Countability and star covering properties*; [Xuan & Shi 2016](https://doi.org/10.1016/j.topol.2016.02.009), *Notes on star Lindelöf space*; [Song 2008](https://doi.org/10.4995/agt.2008.1808), *On σ-starcompact spaces*


### Star Operations, Open Covers, and Strongly Star Selection Principles

`PaperLib.Topology.SelectionPrinciples.Star` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/Star.lean) · 74 public theorems · 9 definitions · 869 lines

Theory of set and point stars with respect to cover families, the set-family open cover predicate `Topology.IsOpenCover`, and the six strongly star Menger and Rothberger selection principles: classical (`IsStronglyStarMenger`, `IsStronglyStarRothberger`), absolute (`IsAbsStronglyStarMenger`, `IsAbsStronglyStarRothberger`), and selective (`IsSelStronglyStarMenger`, `IsSelStronglyStarRothberger`).

**Main declarations**

- `Topology.starOf`, `Topology.starOfPoint`: star $\mathrm{St}(A, \mathcal{U})$ of a set and $\mathrm{St}(x, \mathcal{U})$ of a point with respect to a family $\mathcal{U}$, with `_def`, `@[simp, grind =] mem_*`, monotonicity, union, refinement, openness, and homeomorphism image/preimage laws.
- `Topology.IsOpenCover`: open cover predicate on `Set (Set X)`, with `_def`, `@[simp, grind =] isOpenCover_iff`, openness/union/membership projections, and homeomorphism preimage/image transfer.
- `Topology.IsStronglyStarMenger`, `Topology.IsStronglyStarRothberger`, `Topology.IsAbsStronglyStarMenger`, `Topology.IsAbsStronglyStarRothberger`, `Topology.IsSelStronglyStarMenger`, `Topology.IsSelStronglyStarRothberger`: the six strongly star selection principles with `_def`/`_iff` APIs, `IsOpenCover` range reformulations, topological-basis reductions, hierarchy implications, and homeomorphism invariances.
- `Topology.isSelStronglyStarRothberger_of_countable`, `Topology.isSelStronglyStarMenger_of_countable`, `Topology.isAbsStronglyStarRothberger_of_countable`, `Topology.isAbsStronglyStarMenger_of_countable`, `Topology.isStronglyStarRothberger_of_countable`, `Topology.isStronglyStarMenger_of_countable`, `Topology.isSelStronglyStarRothberger_nat`, `Topology.isSelStronglyStarRothberger_rat`, `Topology.not_isStronglyStarMenger_of_discrete_uncountable`, `Topology.not_isStronglyStarMenger_discrete_nat_fun_bool`, `Topology.not_isStronglyStarMenger_discrete_set_nat`: positive countable witnesses (including `ℕ` and `ℚ`) and negative uncountable discrete counterexamples.

**Literature-linked results**

- *theorem, close match* — Hierarchy among selective, absolute, and strongly star Menger/Rothberger principles and uncountable discrete refutations. (5 declarations; Kočinac 1999; Song 2013; Casas-de la Rosa, García-Balán & Szeptycki 2018)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Kočinac 1999](https://doi.org/10.5486/pmd.1999.2097), *Star-Menger and related spaces*; [Song 2013](https://doi.org/10.1016/j.topol.2012.12.006), *Absolutely strongly star-Menger spaces*; [Casas-de la Rosa, García-Balán & Szeptycki 2018](https://doi.org/10.1016/j.topol.2017.11.034), *Some star and strongly star selection principles*


### Iterated Cover Stars, Star Refinements, and Star-Covering Spaces

`PaperLib.Topology.SelectionPrinciples.StarCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/StarCovering.lean) · 80 public theorems · 15 definitions · 1,028 lines

Set-theoretic stars $\mathrm{St}(A, \mathcal{U})$ and iterated stars $\mathrm{St}^n(A, \mathcal{U})$, point-countable and locally countable indexed families (`PointCountable`, `LocallyCountable`), metaLindelöf and paraLindelöf spaces (`MetaLindelofSpace`, `ParaLindelofSpace`), Stone's open barycentric and star refinement theorems (for canonical `PaperLib.CoveringUniformity.IsBarycentricRefinement` and `PaperLib.CoveringUniformity.IsStarRefinement`) on paracompact $\mathrm{R}_1$ spaces (with `[R1Space X]` sharpness on `Fin 3`), and the hierarchy of iterated star-compact, star-Lindelöf, and absolutely strongly star-Lindelöf spaces under standard Lean axioms.

**Main declarations**

- `Topology.coverStar`, `Topology.iteratedCoverStar`: stars and iterated stars with union, monotonicity, refinement, subspace-preimage, and pairwise-disjoint stability APIs.
- `PointCountable`, `LocallyCountable`, `MetaLindelofSpace`, `ParaLindelofSpace`: point-countable and locally countable families, metaLindelöf and paraLindelöf spaces, and precise refinements.
- `Topology.exists_open_isBarycentricRefinement`, `Topology.exists_open_isStarRefinement`, `Topology.exists_open_iteratedCoverStar_refinement`, `Topology.exists_paracompactSpace_not_exists_open_isStarRefinement`: Stone's open star refinement theorem on paracompact $\mathrm{R}_1$ spaces and `Fin 3` counterexample without `[R1Space X]`.
- `Topology.IsNStarCompactSpace`, `Topology.IsStronglyNStarCompactSpace`, `Topology.IsStarCompactSpace`, `Topology.IsStronglyStarCompactSpace`, `Topology.IsNStarLindelofSpace`, `Topology.IsStronglyNStarLindelofSpace`, `Topology.IsStarLindelofSpace`, `Topology.IsStronglyStarLindelofSpace`, `Topology.IsAbsStronglyStarLindelofSpace`: star-compact and star-Lindelöf classes.
- `CountablyCompactSpace.isStronglyStarCompactSpace`, `Topology.countablyCompactSpace_iff_isStronglyStarCompactSpace`, `Topology.isStronglyStarCompactSpace_firstUncountableOrdinal`: Fleischman's theorem on Hausdorff spaces and strictness on $\Omega_0$.

**Literature-linked results**

- *theorem, close match* — Stone's barycentric and star refinement theorems and characterizations of star-compact and star-Lindelöf spaces. (7 declarations; Engelking 1989; Kočinac 1999; Alas, Junqueira & Wilson 2011)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Kočinac 1999](https://doi.org/10.5486/pmd.1999.2097), *Star-Menger and related spaces*; [Alas, Junqueira & Wilson 2011](https://doi.org/10.1016/j.topol.2010.12.012), *Countability and star covering properties*


### Star-Lindelöf Spaces under Dense Lindelöf Subspaces, Meta-Lindelöfness, and Para-Lindelöfness

`PaperLib.Topology.SelectionPrinciples.StarLindelofRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/StarLindelofRefinement.lean) · 10 public theorems · 0 definitions · 386 lines

Criteria and equivalences relating star-Lindelöf and strongly star-Lindelöf topological spaces to Lindelöfness under density and covering-refinement hypotheses, together with sharpness witnesses on the first uncountable ordinal $\Omega_0 = [0, \omega_1)$ under standard Lean axioms:

- **Song's dense Lindelöf subspace lemma** (Song 2013): every topological space containing a dense Lindelöf subspace is star-Lindelöf.
- **Xuan--Shi meta-Lindelöf equivalence** (Xuan and Shi 2016): a meta-Lindelöf topological space is Lindelöf if and only if it is strongly star-Lindelöf.
- **Song--Xuan regular para-Lindelöf theorem** (Song and Xuan 2019): a $\mathrm{T}_3$ (regular Hausdorff) para-Lindelöf topological space is Lindelöf if and only if it is star-Lindelöf.
- **Sharpness on $\Omega_0$**: `TopologicalSpace.FirstUncountableOrdinal` is $\mathrm{T}_3$ (hence regular) and strongly star-Lindelöf (hence star-Lindelöf), yet neither Lindelöf, meta-Lindelöf, nor para-Lindelöf, showing that neither `ParaLindelofSpace` nor `MetaLindelofSpace` can be omitted.

**Main declarations**

- `Topology.isStarLindelofSpace_of_exists_dense_isLindelof`, `Topology.isStarLindelofSpace_of_dense_lindelofSpace`: Song's dense Lindelöf subspace criteria for star-Lindelöfness.
- `Topology.lindelofSpace_of_metaLindelofSpace_isStronglyStarLindelofSpace`, `Topology.lindelofSpace_iff_isStronglyStarLindelofSpace_of_metaLindelofSpace`: Xuan--Shi equivalence of Lindelöfness and strong star-Lindelöfness in meta-Lindelöf spaces.
- `Topology.lindelofSpace_of_t3Space_paraLindelofSpace_isStarLindelofSpace`, `Topology.lindelofSpace_iff_isStarLindelofSpace_of_t3Space_paraLindelofSpace`: Song--Xuan equivalence of Lindelöfness and star-Lindelöfness in $\mathrm{T}_3$ para-Lindelöf spaces.
- `Topology.not_metaLindelofSpace_firstUncountableOrdinal`, `Topology.not_paraLindelofSpace_firstUncountableOrdinal`, `Topology.isStronglyStarLindelofSpace_firstUncountableOrdinal`, `Topology.exists_t3Space_isStronglyStarLindelofSpace_not_lindelofSpace`: sharpness witnesses on `TopologicalSpace.FirstUncountableOrdinal`.

**Literature-linked results**

- *theorem, exact match* — Dense Lindelöf subspace criterion, meta-/para-Lindelöf reductions to Lindelöfness, and [0, omega_1) sharpness witnesses. (6 declarations; Song 2013; Xuan & Shi 2016; Alas, Junqueira & Wilson 2011; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; Munkres 2000, *Topology*; [Song 2013](https://doi.org/10.2298/fil1301149s), *Remarks on neighborhood star-Lindelöf spaces*; [Xuan & Shi 2016](https://doi.org/10.1016/j.topol.2016.02.009), *Notes on star Lindelöf space*; [Alas, Junqueira & Wilson 2011](https://doi.org/10.1016/j.topol.2010.12.012), *Countability and star covering properties*


### Kočinac Star Selection Principles and Covering Property Hierarchy

`PaperLib.Topology.SelectionPrinciples.StarSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/StarSelection.lean) · 70 public theorems · 13 definitions · 720 lines

General theory of unrestricted open covers $\mathcal{O}_{\mathrm{all}}(X)$ (`Topology.openCovers`), set and point stars (`Topology.setStar`, `Topology.ptStar`), Kočinac's star selection principles $\mathrm{S}^*_1$, $\mathrm{S}^*_{\mathrm{fin}}$, $\mathrm{SS}^*_{\mathcal{K}}$, $\mathrm{SS}^*_1$, and $\mathrm{SS}^*_{\mathrm{fin}}$ (`Topology.HasStarSingleSelection`, `Topology.HasStarFinSelection`, `Topology.HasStronglyStarSelection`, `Topology.HasStronglyStarSingleSelection`, `Topology.HasStronglyStarFinSelection`), Menger and star/strongly-star Menger and Rothberger covering properties (`Topology.IsMengerSpace`, `Topology.IsStarMengerSpace`, `Topology.IsStronglyStarMengerSpace`, `Topology.IsStarRothbergerSpace`, `Topology.IsStronglyStarRothbergerSpace`), their complete unconditional implication hierarchy, compactness base case, and homeomorphism invariance.

**Main declarations**

- `Topology.openCovers`, `Topology.openCovers_def`, `Topology.mem_openCovers_iff`, `Topology.properOpenCovers_subset_openCovers`: unrestricted open covers $\mathcal{O}_{\mathrm{all}}(X)$.
- `Topology.setStar`, `Topology.ptStar`, `Topology.setStar_eq_starOf`, `Topology.ptStar_eq_starOfPoint`, `Topology.mem_setStar_iff`, `Topology.mem_ptStar_iff`, `Topology.setStar_eq_biUnion_ptStar`, `Topology.setStar_iUnion`, `Topology.setStar_biUnion`, `Topology.isOpen_setStar`, `Topology.isOpen_ptStar`: set and point stars with respect to a cover.
- `Topology.HasStarSingleSelection`, `Topology.HasStarFinSelection`, `Topology.HasStronglyStarSelection`, `Topology.HasStronglyStarSingleSelection`, `Topology.HasStronglyStarFinSelection`, `Topology.hasStronglyStarSingleSelection_iff_exists_seq`, `Topology.HasStarSingleSelection.hasStarFinSelection`, `Topology.HasStronglyStarSingleSelection.hasStronglyStarFinSelection`: Kočinac's star selection principles, monotonicity, and basic reductions.
- `Topology.IsMengerSpace`, `Topology.IsStarMengerSpace`, `Topology.IsStronglyStarMengerSpace`, `Topology.IsStarRothbergerSpace`, `Topology.IsStronglyStarRothbergerSpace`, `Topology.isStronglyStarMengerSpace_iff_isStronglyStarMenger`, `Topology.isStronglyStarRothbergerSpace_iff_isStronglyStarRothberger`, `Topology.hasSingleSelection_openCovers_iff_isRothbergerSpace`: star covering properties.
- `Topology.IsRothbergerSpace.isMengerSpace`, `Topology.IsRothbergerSpace.isStronglyStarRothbergerSpace`, `Topology.IsStronglyStarRothbergerSpace.isStarRothbergerSpace`, `Topology.IsMengerSpace.isStronglyStarMengerSpace`, `Topology.IsStronglyStarMengerSpace.isStarMengerSpace`, `Topology.IsStronglyStarRothbergerSpace.isStronglyStarMengerSpace`, `Topology.IsStarRothbergerSpace.isStarMengerSpace`, `Topology.isMengerSpace_of_compactSpace`, `Topology.isRothbergerSpace_iff_of_homeomorph`, `Topology.isMengerSpace_iff_of_homeomorph`, `Topology.isStarMengerSpace_iff_of_homeomorph`, `Topology.isStronglyStarMengerSpace_iff_of_homeomorph`, `Topology.isStarRothbergerSpace_iff_of_homeomorph`, `Topology.isStronglyStarRothbergerSpace_iff_of_homeomorph`: unconditional covering hierarchy, compactness base case, and homeomorphism invariance.

**Literature-linked results**

- *theorem, exact match* — Equivalences and hierarchical implications across classical, strongly star, and star Menger/Rothberger spaces. (6 declarations; Kočinac 1999; Kočinac 2012; Casas-de la Rosa, García-Balán & Szeptycki 2018)

**Sources**: Engelking 1989, *General Topology*; [Bartoszyński & Judah 1995](https://openalex.org/W2141123860), *Set Theory: On the Structure of the Real Line*; [Kočinac 1999](https://doi.org/10.5486/pmd.1999.2097), *Star-Menger and related spaces*; [Kočinac 2012](https://doi.org/10.48550/arxiv.1201.1576), *Selected results on selection principles*; [Casas-de la Rosa, García-Balán & Szeptycki 2018](https://doi.org/10.1016/j.topol.2017.11.034), *Some star and strongly star selection principles*


### Point Stars, $t$-Covers ($\tau$-Covers), and Subcover Selection Principles

`PaperLib.Topology.SelectionPrinciples.ThickCovers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SelectionPrinciples/ThickCovers.lean) · 47 public theorems · 5 definitions · 536 lines

Foundational theory of point stars (`Topology.pointStar`), Tsaban's $\tau$-covers / van der Zypen's $t$-covers (`Topology.IsTCover`, `Topology.tCoversIn`, `Topology.tOpenCovers`), the cover hierarchy $\Gamma \subseteq \mathrm{T} \subseteq \Omega \subseteq \Lambda \subseteq \mathcal{O}$ on nonempty carriers, sharpness of `[Nonempty X]`, finite-deletion stability, strictness witnesses on $\mathbb{N}$, the subcover selection principle $\binom{\mathcal{F}}{\mathcal{G}}$ (`Topology.HasSubcoverSelection`), and its bridge to Gerlits--Nagy property $(\gamma)$.

**Main declarations**

- `Topology.pointStar`, `Topology.isLargeCover_iff_pointStar`, `Topology.isGammaCover_iff_pointStar`: point stars and star characterizations of large and $\gamma$-covers.
- `Topology.IsTCover`, `Topology.tCoversIn`, `Topology.tOpenCovers`: $t$-cover ($\tau$-cover) predicate and cover collections (`_def`, `_iff` APIs).
- `Topology.IsTCover.isLargeCover`, `Topology.IsTCover.isProperCover`, `Topology.IsGammaCover.isLargeCover`, `Topology.IsGammaCover.pointStar_sdiff_finite`, `Topology.IsGammaCover.isTCover`, `Topology.IsTCover.infinite_supset_finset`, `Topology.IsTCover.isOmegaCover`, `Topology.isTCover_empty_of_isEmpty`, `Topology.not_isOmegaCover_empty`, `Topology.IsTCover.diff_finite`, `Topology.gammaCoversIn_subset_tCoversIn`, `Topology.tCoversIn_subset_omegaCoversIn`, `Topology.tCoversIn_subset_largeCoversIn`, `Topology.gammaOpenCovers_subset_tOpenCovers`, `Topology.tOpenCovers_subset_omegaOpenCovers`, `Topology.tOpenCovers_subset_largeOpenCovers`: cover hierarchy, Tsaban's inclusion $\mathrm{T} \subseteq \Omega$ on nonempty carriers, sharpness of nonemptiness, and finite-deletion stability.
- `Topology.exists_isTCover_not_isGammaCover_nat`, `Topology.exists_isOmegaCover_not_isTCover_nat`: strictness witnesses on $\mathbb{N}$.
- `Topology.HasSubcoverSelection`, `Topology.HasSubcoverSelection.refl`, `Topology.HasSubcoverSelection.of_subset`, `Topology.HasSubcoverSelection.trans`, `Topology.HasSubcoverSelection.mono`, `Topology.hasSubcoverSelection_empty_left`, `Topology.not_hasSubcoverSelection_of_nonempty_of_eq_empty`, `Topology.hasSubcoverSelection_omegaOpenCovers_gammaOpenCovers_iff`, `Topology.HasSubcoverSelection.omega_t_of_omega_gamma`, `Topology.HasGammaProperty.hasSubcoverSelection_omegaOpenCovers_tOpenCovers`, `Topology.hasSubcoverSelection_omegaOpenCovers_gammaOpenCovers_of_countable`, `Topology.hasSubcoverSelection_omegaOpenCovers_tOpenCovers_of_countable`, `Topology.not_hasSubcoverSelection_omegaOpenCovers_gammaOpenCovers_univ_real`: subcover selection principle, bridge to property $(\gamma)$, and negative witness on `Set.univ : Set ℝ`.

**Literature-linked results**

- *theorem, exact match* — Strict inclusion hierarchy Gamma subset T subset Omega subset Lambda and selection between omega- and tau-covers. (9 declarations; Tsaban 2007; Gerlits & Nagy 1982; Scheepers 1996)

**Sources**: Engelking 1989, *General Topology*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Tsaban 2007](https://doi.org/10.1285/i15900932v27supn1p47), *Several comments about the combinatorics of τ-covers*; [Scheepers 1996](https://doi.org/10.1016/0166-8641(95)00067-4), *Combinatorics of open covers I: Ramsey theory*; [Gerlits & Nagy 1982](https://doi.org/10.1016/0166-8641(82)90065-7), *Some properties of C(X), I*


