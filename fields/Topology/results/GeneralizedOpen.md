# Generalized Open

Area `PaperLib.Topology.GeneralizedOpen` of DeepMind's PaperLib: 10 modules, 827 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AOpen` | 148 | Semi-Open, α-Open, b-Open, e-Open, Feebly Open, and a-Open Sets |
| `COpen` | 220 | F-Open and C-Open Sets, Associated Operators, and Covering Properties |
| `CSet` | 16 | $\alpha^*$-Sets and $C$-Sets in Topological Spaces |
| `DeltaOpen` | 73 | δ-Open Sets, δ-Closed Sets, and Semiregularization Operators |
| `DeltaPreopen` | 85 | δ-Preopen Sets, δ-Preclosed Sets, δ-Pre-Closure, and δ-Pre-Interior |
| `DeltaTopology` | 33 | Stone's Semiregularization Topology $\tau_\delta$ |
| `EStarOpen` | 113 | β-Open Sets, e*-Open Sets, and e*-Continuity |
| `GeneralizedClosed` | 60 | Generalized Closed Sets, Weakly Closed Sets, and g-Normal Spaces |
| `Preopen` | 61 | Preopen Sets, Preclosed Sets, Pre-Closure, and Pre-Interior |
| `SemiContinuity` | 18 | Semi-Open Subspace Stability, Decompositions, and Semi-Continuous Maps |

### Semi-Open, α-Open, b-Open, e-Open, Feebly Open, and a-Open Sets

`PaperLib.Topology.GeneralizedOpen.AOpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/AOpen.lean) · 148 public theorems · 18 definitions · 968 lines

This module develops classical generalizations of open sets in an arbitrary topological space $X$ (Levine 1963, Njåstad 1965, Andrijević 1996, Ekici 2008) together with their dual closed sets, hull/interior operators, hierarchy inclusions, and product stability:

1. **Semi-open, $\alpha$-open, $b$-open, and feebly open sets**: `TopologicalSpace.IsSemiOpen`, `TopologicalSpace.IsAlphaOpen`, `TopologicalSpace.IsBOpen`, `TopologicalSpace.IsFeeblyOpen`, their dual closed predicates, `TopologicalSpace.semiClosure`, `TopologicalSpace.semiInterior`, and the characterization $\mathrm{scl}(U) = U \cup \mathrm{int}(\overline{U})$ for open $U$.
2. **$e$-open and $e$-closed sets**: `TopologicalSpace.IsEOpen`, `TopologicalSpace.IsEClosed`, `TopologicalSpace.eClosure`, and `TopologicalSpace.eInterior`.
3. **$a$-open and $a$-closed sets**: `TopologicalSpace.IsAOpen` ($s \subseteq \mathrm{int}(\overline{\delta\text{-}\mathrm{int}(s)})$), `TopologicalSpace.IsAClosed`, `TopologicalSpace.aClosure`, `TopologicalSpace.aInterior`, closure under finite intersections and arbitrary unions (forming the topology $\tau^a$), complement duality, intersection stability with $e$-open sets, product stability ($A \in aO(X), B \in aO(Y) \implies A \times B \in aO(X \times Y)$), and coincidence with $\alpha$-openness on semiregular spaces.

**Main declarations**

- `TopologicalSpace.IsSemiOpen`, `TopologicalSpace.IsSemiClosed`, `TopologicalSpace.semiClosure`, `TopologicalSpace.semiInterior`: semi-open/semi-closed subsets and their closure/interior operators.
- `TopologicalSpace.IsAlphaOpen`, `TopologicalSpace.IsAlphaClosed`, `TopologicalSpace.IsBOpen`, `TopologicalSpace.IsBClosed`, `TopologicalSpace.IsFeeblyOpen`, `TopologicalSpace.IsFeeblyClosed`: $\alpha$-open, $b$-open, and feebly open subsets and their closed duals.
- `TopologicalSpace.IsEOpen`, `TopologicalSpace.IsEClosed`, `TopologicalSpace.eClosure`, `TopologicalSpace.eInterior`: Ekici's $e$-open/closed subsets and their closure/interior operators.
- `TopologicalSpace.IsAOpen`, `TopologicalSpace.IsAClosed`, `TopologicalSpace.aClosure`, `TopologicalSpace.aInterior`: Ekici's $a$-open/closed subsets, lattice/topology calculus, complement duality, $e$-open intersection stability, product stability, and semiregular coincidence.

**Literature-linked results**

- *theorem, close match* — Union/intersection stability, complement duality, and closure-interior identities for Levine's semi-open and semi-closed sets. (25 declarations; Levine 1963)
- *theorem, close match* — Equivalence of α-open and feebly open sets, finite-intersection and arbitrary-union topology axioms, and semi-open/preopen characterizations. (15 declarations; Njåstad 1965)
- *theorem, close match* — Complement duality, union/intersection closure, and hierarchy relations placing b-open sets above semi-open and preopen sets. (10 declarations; Andrijević 1996)
- *theorem, close match* — Duality, operator formulas, hierarchy inclusions, product stability, and coincidence of a-open sets with α-open sets in semiregular spaces. (98 declarations; Ekici 2008; Ekici 2008)

**Sources**: [Levine 1963](https://doi.org/10.1080/00029890.1963.11990039), *Semi-Open Sets and Semi-Continuity in Topological Spaces*; [Njåstad 1965](https://doi.org/10.2140/pjm.1965.15.961), *On some classes of nearly open sets*; [Andrijević 1996](https://openalex.org/W2954523392), *On b-open sets*; [Ekici 2008](https://openalex.org/W2184489142), *On e-open sets, DP*-sets and DPE*-sets and decompositions of continuity*; [Ekici 2008](https://doi.org/10.2298/fil0801087e), *A note on a-open sets and e*-open sets*; Engelking 1989, *General Topology*; Bourbaki 1966, *Elements of Mathematics. General Topology. Chapters 1–4*


### F-Open and C-Open Sets, Associated Operators, and Covering Properties

`PaperLib.Topology.GeneralizedOpen.COpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/COpen.lean) · 220 public theorems · 30 definitions · 1,474 lines

This module develops $F$-open, $F$-closed, $C$-open, and $C$-closed subsets of an arbitrary topological space $X$, together with the associated $C$-operators, $F$- and $C$-maps, $C$-homeomorphisms, $F$- and $C$-covering classes, and separation witnesses.

**Main declarations**

- `IsFOpen`, `IsFClosed`, `IsCOpen`, `IsCClosed`: frontier-bounded open and closed subsets, complement duality, inclusion hierarchy, finite lattice closure, and `Homeomorph` invariance.
- `cInterior`, `cClosure`, `cDerivedSet`, `cBorder`, `cFrontier`, `cExterior`: $C$-operators and their Kuratowski/duality calculus.
- `FContinuous`, `CContinuous`, `IsFOpenMap`, `IsCOpenMap`, `IsFClosedMap`, `IsCClosedMap`, `CHomeomorph`: maps and equivalences preserving $F$- and $C$-structure.
- `FCompactSpace`, `CCompactSpace`, `FLindelofSpace`, `CLindelofSpace`, `FCountablyCompactSpace`, `CCountablyCompactSpace`, `IsCCompact`: covering classes, hierarchy, and preservation under surjective $C$- and $F$-maps.
- `isFOpen_Ioo_zero_one_real`, `isCOpen_compl_range_intCast_real`, `not_isFOpen_compl_range_intCast_real`, `fortissimoSumTopology`, `cBorder_range_inl_fortissimoSum`, `not_isCOpen_range_inl_fortissimoSum`: witnesses.

**Literature-linked results**

- *theorem, close match* — Complement duality, finite lattice stability, Kuratowski C-operator identities, covering-class implications, preservation under surjective F/C-maps, and Fortissimo-sum separation witnesses. (220 declarations; Alqahtani & Saleh 2023)

**Sources**: [Alqahtani & Saleh 2023](https://doi.org/10.3390/math11234729), *A Novel Class of Separation Axioms, Compactness, and Continuity via C-Open Sets*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### $\alpha^*$-Sets and $C$-Sets in Topological Spaces

`PaperLib.Topology.GeneralizedOpen.CSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/CSet.lean) · 16 public theorems · 2 definitions · 148 lines

This module develops Hatir–Noiri–Yüksel's $\alpha^*$-sets and $C$-sets (1996) in an arbitrary topological space $X$:

1. **$\alpha^*$-sets (`TopologicalSpace.IsAlphaStarSet`)**: subsets $s \subseteq X$ satisfying $\mathrm{int}(\overline{\mathrm{int}(s)}) = \mathrm{int}(s)$, equivalently subsets whose topological interior is regular open (`isAlphaStarSet_iff_isRegularOpen_interior`), including closed sets, regular open sets, and subsets with empty interior.
2. **$C$-sets (`TopologicalSpace.IsCSet`)**: subsets $s \subseteq X$ expressible as $s = U \cap V$ with $U$ open and $V$ an $\alpha^*$-set, including open sets, closed sets, $\alpha^*$-sets, arbitrary singletons `{x}` in any topological space (`isCSet_singleton`), and stability under intersection with open sets (`IsCSet.inter_isOpen`).
3. **Example on $\mathbb{R}$**: `{0}` is a $C$-set (`isCSet_singleton_zero_real`).

**Main declarations**

- `TopologicalSpace.IsAlphaStarSet`, `TopologicalSpace.isAlphaStarSet_def`, `TopologicalSpace.isAlphaStarSet_iff`, `TopologicalSpace.isAlphaStarSet_iff_isRegularOpen_interior`: $\alpha^*$-sets and their regular-open interior characterization.
- `IsClosed.isAlphaStarSet`, `TopologicalSpace.IsRegularOpen.isAlphaStarSet`, `TopologicalSpace.isAlphaStarSet_of_interior_eq_empty`, `TopologicalSpace.isAlphaStarSet_univ`, `TopologicalSpace.isAlphaStarSet_empty`: canonical classes of $\alpha^*$-sets.
- `TopologicalSpace.IsCSet`, `TopologicalSpace.isCSet_def`, `TopologicalSpace.isCSet_iff`, `IsOpen.isCSet`, `TopologicalSpace.IsAlphaStarSet.isCSet`, `IsClosed.isCSet`, `TopologicalSpace.isCSet_singleton`, `TopologicalSpace.IsCSet.inter_isOpen`: $C$-sets and their singleton and open-intersection calculus.
- `TopologicalSpace.isCSet_singleton_zero_real`: concrete example on Euclidean $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Regular-open interior characterization of α*-sets, inclusion of open, closed, regular open, and singleton subsets in C-sets, and stability under open intersections. (16 declarations; Hatir, Noiri & Yüksel 1996; Njåstad 1965)

**Sources**: [Hatir, Noiri & Yüksel 1996](https://doi.org/10.1007/bf00113919), *A decomposition of continuity*; [Njåstad 1965](https://doi.org/10.2140/pjm.1965.15.961), *On some classes of nearly open sets*; Engelking 1989, *General Topology*


### δ-Open Sets, δ-Closed Sets, and Semiregularization Operators

`PaperLib.Topology.GeneralizedOpen.DeltaOpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/DeltaOpen.lean) · 73 public theorems · 4 definitions · 580 lines

This module develops Veličko's $\delta$-open and $\delta$-closed subsets and the associated semiregularization closure and interior operators in an arbitrary topological space $X$:

1. **Regular open–closed complement duality**: $U \subseteq X$ is regular open if and only if $U^c$ is regular closed (`TopologicalSpace.isRegularOpen_compl_iff_isRegularClosed`, `TopologicalSpace.isRegularClosed_compl_iff_isRegularOpen`).
2. **$\delta$-open and $\delta$-closed sets**: `TopologicalSpace.IsDeltaOpen s` (every $x \in s$ admits a regular open neighborhood $U$ with $x \in U \subseteq s$) and `TopologicalSpace.IsDeltaClosed s` ($s^c$ is $\delta$-open), together with the openness/closedness hierarchy, stability under $\emptyset$, $X$, clopen sets, discrete spaces, finite intersections and arbitrary unions of $\delta$-open sets, finite unions and arbitrary intersections of $\delta$-closed sets, and characterization as arbitrary unions of regular open sets (respectively intersections of regular closed sets).
3. **Semiregularization operators**: `TopologicalSpace.deltaClosure A` (intersection of regular closed supersets of $A$) and `TopologicalSpace.deltaInterior A` (union of regular open subsets of $A$), complement duality, pointwise neighborhood characterizations, Kuratowski closure properties, idempotence, and lattice preservation.
4. **Semiregular coincidence and witnesses**: coincidence of $\delta$-openness, $\delta$-closure, and $\delta$-interior with openness, closure, and interior on semiregular spaces (`TopologicalSpace.IsSemiregularSpace.isDeltaOpen_iff_isOpen`, `TopologicalSpace.IsSemiregularSpace.deltaInterior_eq_interior`, `TopologicalSpace.IsSemiregularSpace.deltaClosure_eq_closure`), and separating witnesses on Euclidean $\mathbb{R}$ and Sierpiński space `Prop`.

**Main declarations**

- `TopologicalSpace.isRegularOpen_compl_iff_isRegularClosed`, `TopologicalSpace.isRegularClosed_compl_iff_isRegularOpen`: complement duality between regular open and regular closed subsets.
- `TopologicalSpace.IsDeltaOpen`, `TopologicalSpace.isDeltaOpen_def`, `TopologicalSpace.isDeltaOpen_iff`: $\delta$-open subsets and their stability/hierarchy API.
- `TopologicalSpace.IsDeltaClosed`, `TopologicalSpace.isDeltaClosed_def`, `TopologicalSpace.isDeltaClosed_iff`: $\delta$-closed subsets and their duality/lattice API.
- `TopologicalSpace.deltaClosure`, `TopologicalSpace.deltaClosure_def`: semiregularization closure $\delta\text{-}\mathrm{cl}(A)$, Kuratowski axioms, and pointwise neighborhood characterizations.
- `TopologicalSpace.deltaInterior`, `TopologicalSpace.deltaInterior_def`: semiregularization interior $\delta\text{-}\mathrm{int}(A)$, complement duality, and intersection preservation.
- `TopologicalSpace.IsSemiregularSpace.isDeltaOpen_iff_isOpen`, `TopologicalSpace.IsSemiregularSpace.deltaInterior_eq_interior`, `TopologicalSpace.IsSemiregularSpace.deltaClosure_eq_closure`: coincidence on semiregular spaces.
- `TopologicalSpace.isDeltaOpen_Ioo_union_Ioo_real`, `TopologicalSpace.deltaClosure_Ioo_zero_one_real`, `TopologicalSpace.not_isDeltaOpen_singleton_true_prop`, `TopologicalSpace.deltaInterior_singleton_true_prop`, `TopologicalSpace.deltaClosure_singleton_true_prop`: separation witnesses on $\mathbb{R}$ and Sierpiński space `Prop`.

**Literature-linked results**

- *theorem, close match* — Regular open-closed duality, topological axioms for δ-open sets, Kuratowski operator properties of δ-closure and δ-interior, and semiregular space characterizations. (73 declarations; Veličko 1968; Stone 1937)

**Sources**: [Veličko 1968](https://doi.org/10.1090/trans2/078/05), *H-closed topological spaces*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*; Engelking 1989, *General Topology*; Bourbaki 1966, *Elements of Mathematics. General Topology. Chapters 1–4*


### δ-Preopen Sets, δ-Preclosed Sets, δ-Pre-Closure, and δ-Pre-Interior

`PaperLib.Topology.GeneralizedOpen.DeltaPreopen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/DeltaPreopen.lean) · 85 public theorems · 4 definitions · 742 lines

This module develops Sivaraj and Raychaudhuri–Mukherjee $\delta$-preopen ($\delta\mathbb{P}$-open) and $\delta$-preclosed ($\delta\mathbb{P}$-closed) subsets of an arbitrary topological space $X$, together with the $\delta$-pre-closure and $\delta$-pre-interior operators, the Raychaudhuri–Mukherjee closed-form identities, semiregular coincidence, and strict separation witnesses:

1. **$\delta$-preopen and $\delta$-preclosed sets**: `TopologicalSpace.IsDeltaPreopen s` ($s \subseteq \mathrm{int}(\delta\text{-}\mathrm{cl}(s))$) and `TopologicalSpace.IsDeltaPreclosed s` ($s^c$ is $\delta$-preopen, equivalently $\overline{\delta\text{-}\mathrm{int}(s)} \subseteq s$), hierarchy inclusions $\mathrm{preopen} \implies \delta\text{-}\mathrm{preopen} \implies e^*\text{-}\mathrm{open}$, stability under arbitrary unions (for $\delta$-preopen) and arbitrary intersections (for $\delta$-preclosed), and preservation under intersection with a $\delta$-open set (dually union with a $\delta$-closed set).
2. **$\delta$-pre-closure, $\delta$-pre-interior, and Raychaudhuri–Mukherjee identities**: `TopologicalSpace.deltaPreClosure A` and `TopologicalSpace.deltaPreInterior A`, complement duality, pointwise neighborhood characterizations, idempotence, and the four identities $\mathbb{P}\mathrm{cl}_\delta(S) = S \cup \overline{\delta\text{-}\mathrm{int}(S)}$, $\mathbb{P}\mathrm{int}_\delta(S) = S \cap \mathrm{int}(\delta\text{-}\mathrm{cl}(S))$, $\mathbb{P}\mathrm{cl}_\delta(\mathbb{P}\mathrm{int}_\delta(S)) = \mathbb{P}\mathrm{int}_\delta(S) \cup \overline{\delta\text{-}\mathrm{int}(S)}$, and $\mathbb{P}\mathrm{int}_\delta(\mathbb{P}\mathrm{cl}_\delta(S)) = \mathbb{P}\mathrm{cl}_\delta(S) \cap \mathrm{int}(\delta\text{-}\mathrm{cl}(S))$, together with $\delta$-interior/$\delta$-closure distributivity and clopen split identities.
3. **Semiregular coincidence and witnesses**: coincidence of $\delta$-preopenness, $\delta$-preclosedness, $\delta$-pre-interior, and $\delta$-pre-closure with their preopen counterparts on semiregular spaces (`TopologicalSpace.IsSemiregularSpace`), separation from preopenness on `WithTopology (Fin 4) fin4ChainTopology`, separation from $e^*$-openness on Euclidean $\mathbb{R}$, and failure of binary intersection closure of $\delta$-preopen sets.

**Main declarations**

- `TopologicalSpace.mem_deltaClosure_iff_forall_isOpen`: open-neighborhood characterization of $\delta$-closure.
- `TopologicalSpace.IsDeltaPreopen`, `TopologicalSpace.isDeltaPreopen_def`, `TopologicalSpace.isDeltaPreopen_iff`: $\delta$-preopen subsets and union/hierarchy API.
- `TopologicalSpace.IsDeltaPreclosed`, `TopologicalSpace.isDeltaPreclosed_def`, `TopologicalSpace.isDeltaPreclosed_iff`, `TopologicalSpace.isDeltaPreclosed_iff_closure_deltaInterior_subset`: $\delta$-preclosed subsets and intersection/duality API.
- `TopologicalSpace.deltaPreClosure`, `TopologicalSpace.deltaPreClosure_def`, `TopologicalSpace.deltaPreInterior`, `TopologicalSpace.deltaPreInterior_def`: $\delta$-pre-closure and $\delta$-pre-interior operators.
- `TopologicalSpace.deltaPreClosure_eq_union_closure_deltaInterior`, `TopologicalSpace.deltaPreInterior_eq_inter_interior_deltaClosure`, `TopologicalSpace.deltaPreClosure_deltaPreInterior`, `TopologicalSpace.deltaPreInterior_deltaPreClosure`: Raychaudhuri–Mukherjee identities.
- `TopologicalSpace.IsDeltaOpen.inter_isDeltaPreopen`, `TopologicalSpace.IsDeltaClosed.union_isDeltaPreclosed`, `TopologicalSpace.deltaPreInterior_deltaInterior_inter`, `TopologicalSpace.deltaPreClosure_deltaClosure_union`, `IsClopen.deltaPreInterior_union`, `IsClopen.deltaPreClosure_inter`: $\delta$-open/clopen interaction laws.
- `TopologicalSpace.IsSemiregularSpace.isDeltaPreopen_iff_isPreopen`, `TopologicalSpace.IsSemiregularSpace.deltaPreInterior_eq_preInterior`, `TopologicalSpace.IsSemiregularSpace.deltaPreClosure_eq_preClosure`: semiregular coincidence.
- `TopologicalSpace.isDeltaPreopen_singleton_one_fin4`, `TopologicalSpace.not_isDeltaPreopen_Icc_zero_one_real`, `TopologicalSpace.isDeltaPreopen_rat_real`, `TopologicalSpace.isDeltaPreopen_irrational_insert_zero_real`, `TopologicalSpace.not_isDeltaPreopen_singleton_zero_real`: strict separation witnesses.

**Literature-linked results**

- *theorem, close match* — Hierarchy inclusions between preopen, δ-open, δ-preopen, and e*-open sets, closed-form identities for δ-pre-closure and δ-pre-interior, semiregular coincidence, and separation witnesses. (85 declarations; Raychaudhuri & Mukherjee 1993; Noiri 2003)

**Sources**: [Raychaudhuri & Mukherjee 1993](https://zbmath.org/?q=an%3A0808.54010), *On δ-almost continuity and δ-preopen sets*; [Noiri 2003](https://doi.org/10.1515/dema-2003-0424), *Remarks on δ-semi-open sets and δ-preopen sets*; Engelking 1989, *General Topology*


### Stone's Semiregularization Topology $\tau_\delta$

`PaperLib.Topology.GeneralizedOpen.DeltaTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/DeltaTopology.lean) · 33 public theorems · 2 definitions · 552 lines

This module develops Stone's semiregularization topology $\tau_\delta$ (`TopologicalSpace.deltaTopology`) on an arbitrary topological space $(X, \tau)$, together with Veličko neighborhood characterizations, comparisons with Veličko's $\theta$-open topology $\tau_\theta$, preservation of regular open and regular closed subsets, idempotence, and strict separation witnesses:

1. **Hierarchy and Veličko characterizations**: $\theta$-open $\implies \delta$-open $\implies$ open (and dually for closed sets), continuous open preimage invariance of $\delta$-open sets (`TopologicalSpace.IsDeltaOpen.preimage`), Veličko's open-neighborhood characterization of $\delta\text{-}\mathrm{int}(A)$ (`TopologicalSpace.mem_deltaInterior_iff_exists_isOpen`), and coincidence $\delta\text{-}\mathrm{cl}(U) = \overline{U}$ for open $U$ and $\delta\text{-}\mathrm{int}(F) = \mathrm{int}(F)$ for closed $F$.
2. **Stone's semiregularization topology (`deltaTopology`)**: `TopologicalSpace.deltaTopology` induced via `TopologicalSpace.cechClosureTopology` by `TopologicalSpace.deltaClosure`, the refinement chain $t \le \tau_\delta \le \tau_\theta$, the regular-open basis theorem (`TopologicalSpace.isTopologicalBasis_isRegularOpen_deltaTopology`), invariance of regular open and regular closed subsets (`TopologicalSpace.isRegularOpen_deltaTopology_iff`, `TopologicalSpace.isRegularClosed_deltaTopology_iff`), semiregularity of `(X, deltaTopology)` (`TopologicalSpace.isSemiregularSpace_deltaTopology`), and the fixed-point characterization `IsSemiregularSpace X ↔ deltaTopology = t` (`TopologicalSpace.deltaTopology_idem`).
3. **Separation witnesses**: Smirnov's $K$-topology witness (`realKTopology < @deltaTopology ℝ realKTopology` with both `deltaTopology` and `thetaTopology` equal to the Euclidean topology on $\mathbb{R}$), the countable semiregular three-ray witness (`deltaTopology = threeRayTopology < thetaTopology`), and their product witnessing simultaneous strictness $t < \tau_\delta < \tau_\theta$ (`TopologicalSpace.exists_strict_chain_deltaTopology_thetaTopology`).

**Main declarations**

- `TopologicalSpace.IsThetaOpen.isDeltaOpen`, `TopologicalSpace.IsThetaClosed.isDeltaClosed`, `TopologicalSpace.IsDeltaOpen.preimage`: $\theta$-hierarchy and continuous open preimages.
- `TopologicalSpace.deltaClosure_eq_closure_of_isOpen`, `TopologicalSpace.deltaClosure_subset_thetaClosure`, `TopologicalSpace.mem_deltaInterior_iff_exists_isOpen`, `TopologicalSpace.deltaInterior_eq_interior_of_isClosed`, `TopologicalSpace.deltaInterior_closure`, `TopologicalSpace.thetaInterior_subset_deltaInterior`: Veličko characterizations and comparisons.
- `TopologicalSpace.isKuratowskiClosureOp_deltaClosure`, `TopologicalSpace.deltaTopology`, `TopologicalSpace.deltaTopology_def`, `TopologicalSpace.isOpen_deltaTopology_iff`, `TopologicalSpace.isClosed_deltaTopology_iff`, `TopologicalSpace.closure_deltaTopology_eq`, `TopologicalSpace.interior_deltaTopology_eq`, `TopologicalSpace.le_deltaTopology`, `TopologicalSpace.deltaTopology_le_thetaTopology`, `TopologicalSpace.isTopologicalBasis_isRegularOpen_deltaTopology`, `TopologicalSpace.closure_deltaTopology_eq_closure_of_isOpen`, `TopologicalSpace.interior_deltaTopology_eq_interior_of_isClosed`, `TopologicalSpace.isRegularOpen_deltaTopology_iff`, `TopologicalSpace.isRegularClosed_deltaTopology_iff`, `TopologicalSpace.isSemiregularSpace_deltaTopology`, `TopologicalSpace.isSemiregularSpace_iff_deltaTopology_eq_self`, `TopologicalSpace.deltaTopology_eq_self`, `TopologicalSpace.deltaTopology_idem`, `TopologicalSpace.deltaTopology_eq_self_of_regularSpace`: Stone's semiregularization topology.
- `TopologicalSpace.realKTopology_lt_deltaTopology`, `TopologicalSpace.deltaTopology_realKTopology_eq`, `TopologicalSpace.thetaTopology_realKTopology_eq`, `TopologicalSpace.deltaTopology_threeRayTopology_eq`, `TopologicalSpace.deltaTopology_lt_thetaTopology_threeRay`, `TopologicalSpace.exists_strict_chain_deltaTopology_thetaTopology`: separation witnesses.

**Literature-linked results**

- *theorem, close match* — Coarseness, idempotence, preservation of regular open/closed sets, comparison between Stone's τ_δ and Veličko's θ-topology τ_θ, and strict chain witnesses. (33 declarations; Stone 1937; Veličko 1968)

**Sources**: [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*; [Veličko 1968](https://doi.org/10.1090/trans2/078/05), *H-closed topological spaces*; Engelking 1989, *General Topology*; Bourbaki 1966, *Elements of Mathematics. General Topology. Chapters 1–4*


### β-Open Sets, e*-Open Sets, and e*-Continuity

`PaperLib.Topology.GeneralizedOpen.EStarOpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/EStarOpen.lean) · 113 public theorems · 10 definitions · 891 lines

This module develops Abd El-Monsef–El-Deeb–Mahmoud $\beta$-open (semi-preopen) subsets, Ekici's $e^*$-open subsets, their dual closedness/closure/interior operators, $e^*$-continuous maps, and strict separation witnesses in an arbitrary topological space $X$:

1. **$\beta$-open and $\beta$-closed sets, $\beta$-closure, and $\beta$-interior**: `TopologicalSpace.IsBetaOpen s` ($s \subseteq \overline{\mathrm{int}(\overline{s})}$) and `TopologicalSpace.IsBetaClosed s` ($s^c$ is $\beta$-open), stability under openness/closedness, discrete spaces, arbitrary unions (for $\beta$-open) and arbitrary intersections (for $\beta$-closed), the interior-closure-interior characterization of $\beta$-closedness, and the operators `TopologicalSpace.betaClosure` and `TopologicalSpace.betaInterior` with complement duality, pointwise characterizations, monotonicity, and idempotence.
2. **$e^*$-open and $e^*$-closed sets, $e^*$-closure, and $e^*$-interior**: `TopologicalSpace.IsEStarOpen s` ($s \subseteq \overline{\mathrm{int}(\delta\text{-}\mathrm{cl}(s))}$) and `TopologicalSpace.IsEStarClosed s` ($s^c$ is $e^*$-open), hierarchy inclusions $\mathrm{open} \implies \beta\text{-open} \implies e^*\text{-open}$, the characterization $A \text{ is } e^*\text{-closed} \iff$ $\mathrm{int}(\overline{\delta\text{-}\mathrm{int}(A)}) \subseteq A$, arbitrary union/intersection stability, and the operators `TopologicalSpace.eStarClosure` and `TopologicalSpace.eStarInterior` with complement duality, pointwise neighborhood characterizations, inclusion chain, minimality/maximality, and idempotence.
3. **$e^*$-continuity**: `TopologicalSpace.EStarContinuous f` ($f^{-1}(V)$ is $e^*$-open for every open $V \subseteq Y$), implication from ordinary continuity, closed-set preimage characterization, pointwise $e^*$-open neighborhood characterization, and closure-image characterization $f(e^*\text{-}\mathrm{cl}(A)) \subseteq \overline{f(A)}$.
4. **Strict separation witnesses**: on Euclidean $\mathbb{R}$, $\mathbb{Q}$ is $\beta$-open (hence $e^*$-open) without being open; on the four-point chain space `WithTopology (Fin 4) fin4ChainTopology` with open sets $\{\emptyset, \{0\}, \{0, 1\}, \mathrm{univ}\}$, $\{1\}$ is $e^*$-open without being $\beta$-open.

**Main declarations**

- `TopologicalSpace.IsBetaOpen`, `TopologicalSpace.isBetaOpen_def`, `TopologicalSpace.isBetaOpen_iff`: $\beta$-open (semi-preopen) subsets and union/hierarchy API.
- `TopologicalSpace.IsBetaClosed`, `TopologicalSpace.isBetaClosed_def`, `TopologicalSpace.isBetaClosed_iff`, `TopologicalSpace.isBetaClosed_iff_interior_closure_interior_subset`: $\beta$-closed subsets and intersection/duality API.
- `TopologicalSpace.betaClosure`, `TopologicalSpace.betaClosure_def`, `TopologicalSpace.betaInterior`, `TopologicalSpace.betaInterior_def`: $\beta$-closure and $\beta$-interior operators, complement duality, and pointwise characterizations.
- `TopologicalSpace.IsEStarOpen`, `TopologicalSpace.isEStarOpen_def`, `TopologicalSpace.isEStarOpen_iff`: $e^*$-open subsets and union/hierarchy API.
- `TopologicalSpace.IsEStarClosed`, `TopologicalSpace.isEStarClosed_def`, `TopologicalSpace.isEStarClosed_iff`, `TopologicalSpace.isEStarClosed_iff_interior_closure_deltaInterior_subset`: $e^*$-closed subsets and intersection/duality API.
- `TopologicalSpace.eStarClosure`, `TopologicalSpace.eStarClosure_def`, `TopologicalSpace.eStarInterior`, `TopologicalSpace.eStarInterior_def`: $e^*$-closure and $e^*$-interior operators, complement duality, inclusion chain, and minimality/maximality.
- `TopologicalSpace.EStarContinuous`, `TopologicalSpace.eStarContinuous_def`, `TopologicalSpace.eStarContinuous_iff`, `Continuous.eStarContinuous`, `TopologicalSpace.eStarContinuous_iff_isClosed`, `TopologicalSpace.eStarContinuous_iff_forall_exists`, `TopologicalSpace.eStarContinuous_iff_eStarClosure_preimage`: $e^*$-continuous maps and characterizations.
- `TopologicalSpace.isBetaOpen_rat_real`, `TopologicalSpace.not_isOpen_rat_real`, `TopologicalSpace.fin4ChainTopology`, `TopologicalSpace.isEStarOpen_singleton_one_fin4`, `TopologicalSpace.not_isBetaOpen_singleton_one_fin4`: strict separation witnesses.

**Literature-linked results**

- *theorem, close match* — Union/intersection stability, complement duality, and operator identities for β-open and β-closed sets. (50 declarations; Abd El-Monsef, El-Deeb & Mahmoud 1983; Andrijević 1986)
- *theorem, close match* — Duality, operator characterizations, hierarchy relations between β-open and e*-open sets, e*-continuity properties, and strict separation on Fin 4. (63 declarations; Ekici 2009; Ekici 2008)

**Sources**: [Abd El-Monsef, El-Deeb & Mahmoud 1983](https://zbmath.org/?q=an%3A0577.54008), *β-open sets and β-continuous mapping*; [Andrijević 1986](https://openalex.org/W2282005585), *Semi-preopen sets*; [Ekici 2009](https://doi.org/10.5937/matmor0901029e), *On e*-open sets and (D, S)*-sets*; [Ekici 2008](https://doi.org/10.2298/fil0801087e), *A note on a-open sets and e*-open sets*; Engelking 1989, *General Topology*


### Generalized Closed Sets, Weakly Closed Sets, and g-Normal Spaces

`PaperLib.Topology.GeneralizedOpen.GeneralizedClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/GeneralizedClosed.lean) · 60 public theorems · 7 definitions · 687 lines

This module develops Levine's generalized closed and open sets ($g$-closed and $g$-open), Sundaram's weakly closed and open sets ($w$-closed and $w$-open) together with their singleton structural theory, and $g$-normal topological spaces:

1. **Generalized closed and open sets (Levine 1970)**: `TopologicalSpace.IsGClosed s` ($\overline{s} \subseteq U$ whenever $s \subseteq U$ and $U$ is open) and `TopologicalSpace.IsGOpen s` ($s^c$ is $g$-closed), complement duality, interior characterization ($F \subseteq \mathrm{int}(s)$ for every closed $F \subseteq s$), inclusion of closed/open sets, discrete spaces, binary unions of $g$-closed sets, and binary intersections of $g$-open sets.
2. **Weakly closed and open sets (Sundaram 2000)**: `TopologicalSpace.IsWClosed s` ($\overline{s} \subseteq U$ whenever $s \subseteq U$ and $U$ is semi-open) and `TopologicalSpace.IsWOpen s` ($s^c$ is $w$-closed), complement duality, semi-closed interior characterization, hierarchy $\mathrm{closed} \implies w\text{-closed} \implies g\text{-closed}$ and $\mathrm{open} \implies w\text{-open} \implies g\text{-open}$, discrete spaces, binary unions/intersections, and general singleton structural theorems (closure in $T_0$ spaces, clopenness of $\overline{\{x\}}$ when $\{x\}$ is $w$-closed and non-closed, transfer along points of $\overline{\{x\}}$, $C$-set property of $\{y\}^c$, and maximality for $w$-open supersets of $\{x\}^c$ when $\{x\}$ is not $w$-closed).
3. **$g$-normal spaces**: `TopologicalSpace.IsGNormalSpace X` (disjoint closed subsets admit disjoint $g$-open neighborhoods), the instance from `NormalSpace`, and the equivalence `TopologicalSpace.isGNormalSpace_iff_normalSpace : IsGNormalSpace X ↔ NormalSpace X`.
4. **Separation witnesses**: Sierpiński space `Prop` (`not_isGClosed_singleton_true_prop`, `not_isWClosed_singleton_true_prop`, `not_isClosed_singleton_true_prop`), the 3-point space `fin3SingleOpenTopology` separating `IsGClosed` from `IsWClosed` and `IsClosed`, indiscrete `Bool` separating `IsWClosed` from `IsClosed`, discrete `Bool` witnessing `IsGNormalSpace`, and `fin3VeeTopology` on `Fin 3` witnessing failure of `IsGNormalSpace`.

**Main declarations**

- `TopologicalSpace.IsGClosed`, `TopologicalSpace.isGClosed_def`, `TopologicalSpace.isGClosed_iff`, `TopologicalSpace.IsGOpen`, `TopologicalSpace.isGOpen_def`, `TopologicalSpace.isGOpen_iff`: $g$-closed and $g$-open subsets and their basic API.
- `TopologicalSpace.IsWClosed`, `TopologicalSpace.isWClosed_def`, `TopologicalSpace.isWClosed_iff`, `TopologicalSpace.IsWOpen`, `TopologicalSpace.isWOpen_def`, `TopologicalSpace.isWOpen_iff`: $w$-closed and $w$-open subsets, hierarchy, and singleton structural theorems.
- `TopologicalSpace.IsGNormalSpace`, `TopologicalSpace.isGNormalSpace_def`, `TopologicalSpace.isGNormalSpace_iff`, `NormalSpace.toIsGNormalSpace`, `TopologicalSpace.isGNormalSpace_iff_normalSpace`: $g$-normal topological spaces and equivalence with `NormalSpace`.
- `TopologicalSpace.not_isGClosed_singleton_true_prop`, `TopologicalSpace.not_isWClosed_singleton_true_prop`, `TopologicalSpace.not_isClosed_singleton_true_prop`, `TopologicalSpace.fin3SingleOpenTopology`, `TopologicalSpace.isGClosed_singleton_one_fin3SingleOpen`, `TopologicalSpace.not_isWClosed_singleton_one_fin3SingleOpen`, `TopologicalSpace.not_isClosed_singleton_one_fin3SingleOpen`, `TopologicalSpace.isWClosed_singleton_true_indiscrete_bool`, `TopologicalSpace.not_isClosed_singleton_true_indiscrete_bool`, `TopologicalSpace.isGNormalSpace_bool`, `TopologicalSpace.fin3VeeTopology`, `TopologicalSpace.not_isGNormalSpace_fin3Vee`: concrete separation witnesses.

**Literature-linked results**

- *theorem, close match* — Complement duality, interior characterization, binary union/intersection closure for g-closed and g-open sets, and normality vs g-normality separation. (31 declarations; Levine 1970; Noiri 2003)
- *theorem, close match* — Duality, singleton characterizations, and strict hierarchy inclusions Closed ⟹ w-Closed ⟹ g-Closed. (29 declarations; Fukutake, Sundaram & Sheik John 2002; Levine 1970)

**Sources**: [Levine 1970](https://doi.org/10.1007/bf02843888), *Generalized closed sets in topology*; [Noiri 2003](https://doi.org/10.1016/j.chaos.2003.09.025), *Mildly generalized closed sets, almost normal and mildly normal spaces*; [Fukutake, Sundaram & Sheik John 2002](https://zbmath.org/?q=an%3A1072.54512), *ω-closed sets, ω-open sets and ω-continuity in bitopological spaces*; Engelking 1989, *General Topology*; Munkres 2000, *Topology*


### Preopen Sets, Preclosed Sets, Pre-Closure, and Pre-Interior

`PaperLib.Topology.GeneralizedOpen.Preopen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/Preopen.lean) · 61 public theorems · 4 definitions · 448 lines

This module develops Mashhour–Abd El-Monsef–El-Deeb preopen and preclosed subsets of an arbitrary topological space $X$, together with the pre-closure and pre-interior operators, their closed-form interior/closure expressions, complement duality, hierarchy inclusions into $\beta$-open sets, and strict separation witnesses:

1. **Preopen and preclosed sets**: `TopologicalSpace.IsPreopen s` ($s \subseteq \mathrm{int}(\overline{s})$) and `TopologicalSpace.IsPreclosed s` ($s^c$ is preopen, equivalently $\overline{\mathrm{int}(s)} \subseteq s$), stability under openness, closedness, discrete spaces, arbitrary unions (for preopen) and arbitrary intersections (for preclosed), preservation under intersection with an open set (dually union with a closed set), and inclusion into $\beta$-open and $\beta$-closed sets.
2. **Pre-closure and pre-interior**: `TopologicalSpace.preClosure A` (intersection of preclosed supersets of $A$) and `TopologicalSpace.preInterior A` (union of preopen subsets of $A$), explicit formulas $\mathbb{P}\mathrm{cl}(A) = A \cup \overline{\mathrm{int}(A)}$ and $\mathbb{P}\mathrm{int}(A) = A \cap \mathrm{int}(\overline{A})$, complement duality, pointwise neighborhood characterizations, monotonicity, and idempotence.
3. **Strict separation witnesses**: on Euclidean $\mathbb{R}$, $\mathbb{Q}$ is preopen without being open and $[0, 1]$ is $\beta$-open without being preopen; on the four-point chain space `WithTopology (Fin 4) fin4ChainTopology`, $\{1\}$ is $e^*$-open without being preopen.

**Main declarations**

- `TopologicalSpace.IsPreopen`, `TopologicalSpace.isPreopen_def`, `TopologicalSpace.isPreopen_iff`: preopen subsets and union/open-intersection/hierarchy API.
- `TopologicalSpace.IsPreclosed`, `TopologicalSpace.isPreclosed_def`, `TopologicalSpace.isPreclosed_iff`, `TopologicalSpace.isPreclosed_iff_closure_interior_subset`: preclosed subsets and intersection/duality API.
- `TopologicalSpace.preClosure`, `TopologicalSpace.preClosure_def`, `TopologicalSpace.preClosure_eq_union_closure_interior`: pre-closure operator and closed form.
- `TopologicalSpace.preInterior`, `TopologicalSpace.preInterior_def`, `TopologicalSpace.preInterior_eq_inter_interior_closure`: pre-interior operator and closed form.
- `TopologicalSpace.isPreopen_rat_real`, `TopologicalSpace.isBetaOpen_Icc_zero_one_real`, `TopologicalSpace.not_isPreopen_Icc_zero_one_real`, `TopologicalSpace.not_isPreopen_singleton_one_fin4`: strict separation witnesses on $\mathbb{R}$ and the four-point chain space.

**Literature-linked results**

- *theorem, close match* — Union/intersection stability, open-intersection preservation, closed-form formulas for pre-closure and pre-interior, inclusion into β-open sets, and separation witnesses. (61 declarations; Mashhour, Abd El-Monsef & El-Deeb 1982; Ganster 1987)

**Sources**: [Mashhour, Abd El-Monsef & El-Deeb 1982](https://openalex.org/W2970613015), *On precontinuous and weak precontinuous mappings*; [Ganster 1987](https://openalex.org/W2971248116), *Preopen sets and resolvable spaces*; Engelking 1989, *General Topology*


### Semi-Open Subspace Stability, Decompositions, and Semi-Continuous Maps

`PaperLib.Topology.GeneralizedOpen.SemiContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeneralizedOpen/SemiContinuity.lean) · 18 public theorems · 2 definitions · 318 lines

This module extends the theory of Levine's semi-open sets (`TopologicalSpace.IsSemiOpen`) in arbitrary topological spaces $X$ and $Y$ with nowhere-dense frontier decompositions, subspace heredity, connected extensions via derived sets, and semi-continuous maps:

1. **Nowhere dense characterizations and the included boundary**: characterization of `IsNowhereDense A` by open neighborhoods containing nonempty disjoint open subsets, nowhere denseness of the frontier of any open set, and the included boundary `TopologicalSpace.includedBoundary A := A ∩ frontier A`, which is nowhere dense whenever $A$ is semi-open.
2. **Subspace heredity, decomposition, and connected unions**: stability of semi-openness under restriction to an intermediate subspace $A \subseteq Y \subseteq X$ (`TopologicalSpace.IsSemiOpen.preimage_subtypeVal`), decomposition of a semi-open set as a disjoint union of an open set and a nowhere dense set (`TopologicalSpace.IsSemiOpen.exists_open_union_nowhereDense`), and sufficiency of connectedness with an empty-derived-set boundary (`TopologicalSpace.IsSemiOpen.of_open_union_derivedSet_empty`).
3. **Semi-continuous maps and continuity sets**: `TopologicalSpace.IsSemiContinuous f` ($f^{-1}(O)$ is semi-open for every open $O \subseteq Y$), pointwise semi-open neighborhood and discrete-codomain characterizations, meagreness of the discontinuity locus when $Y$ is second-countable (`TopologicalSpace.isMeagre_not_continuousAt_of_isSemiContinuous`), and nowhere denseness of the discontinuity locus when $Y$ is finite (`TopologicalSpace.isNowhereDense_not_continuousAt_of_isSemiContinuous_finite`).

**Main declarations**

- `TopologicalSpace.isNowhereDense_iff_forall_open_exists_nonempty_disjoint`, `TopologicalSpace.isNowhereDense_frontier_of_isOpen`: open-subset characterization of nowhere dense sets and nowhere denseness of open frontiers.
- `TopologicalSpace.includedBoundary`, `TopologicalSpace.includedBoundary_def`, `TopologicalSpace.mem_includedBoundary`, `TopologicalSpace.includedBoundary_subset`, `TopologicalSpace.includedBoundary_subset_frontier`, `TopologicalSpace.isNowhereDense_includedBoundary_of_isSemiOpen`: the included boundary of a subset and its nowhere denseness for semi-open sets.
- `TopologicalSpace.IsSemiOpen.preimage_subtypeVal`, `TopologicalSpace.IsSemiOpen.eq_interior_union_includedBoundary`, `TopologicalSpace.IsSemiOpen.exists_open_union_nowhereDense`, `TopologicalSpace.IsSemiOpen.of_open_union_derivedSet_empty`: subspace inheritance, nowhere-dense decomposition, and connected union criterion for semi-open sets.
- `TopologicalSpace.IsSemiContinuous`, `TopologicalSpace.isSemiContinuous_def`, `TopologicalSpace.isSemiContinuous_iff`, `Continuous.isSemiContinuous`, `TopologicalSpace.isSemiContinuous_iff_exists_isSemiOpen_image_subset`, `TopologicalSpace.isSemiContinuous_iff_forall_mem_isSemiOpen_preimage_singleton`: semi-continuity and its neighborhood and discrete characterizations.
- `TopologicalSpace.isMeagre_not_continuousAt_of_isSemiContinuous`, `TopologicalSpace.isNowhereDense_not_continuousAt_of_isSemiContinuous_finite`: smallness of the discontinuity locus of a semi-continuous map.

**Literature-linked results**

- *theorem, close match* — Nowhere-dense included-boundary decomposition and subspace heredity of semi-open sets, characterizations of semi-continuity, and meagre discontinuity locus theorems. (18 declarations; Levine 1963)

**Sources**: [Levine 1963](https://doi.org/10.1080/00029890.1963.11990039), *Semi-Open Sets and Semi-Continuity in Topological Spaces*; Engelking 1989, *General Topology*; Bourbaki 1966, *Elements of Mathematics. General Topology. Chapters 1–4*


