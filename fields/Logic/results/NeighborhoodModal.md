# Neighborhood Modal

Area `PaperLib.Logic.NeighborhoodModal` of DeepMind's PaperLib: 11 modules, 1,215 public theorems, 235 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActionModel` | 31 | Multimodal Kripke Isomorphisms, Action Structures, and Restricted Product Updates |
| `Augmented` | 71 | Augmented Neighborhood Frames, Non-Monotonic Cores, and Relational Representation |
| `Canonical` | 123 | Classical Modal Logics, Maximally Consistent Sets, and Canonical Neighborhood Models |
| `CanonicalModel` | 116 | Multimodal Canonical Models, Completeness, Filtrations, and Finite Model Property |
| `Defs` | 111 | Neighborhood Frames, Models, Operations, and Frame Correspondence |
| `Filtration` | 35 | Neighborhood Filtrations and Finite Quotients |
| `Products` | 112 | Products and Full Products of Neighborhood and Kripke Frames |
| `Semantics` | 160 | Multimodal Kripke and Filter-Neighborhood Semantics |
| `Syntax` | 170 | Multimodal Propositional Syntax, Tautologies, and Normal Multimodal Logics |
| `Tense` | 210 | Normal Tense Logics, Bounded Neighborhoods, Frames, and Canonical Tense Models |
| `UltrafilterExtension` | 76 | Multimodal Kripke Ultrafilter Extensions, Saturation, and Subframes/Disjoint Unions |

### Multimodal Kripke Isomorphisms, Action Structures, and Restricted Product Updates

`PaperLib.Logic.NeighborhoodModal.ActionModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/ActionModel.lean) · 31 public theorems · 12 definitions · 549 lines

This module formalizes multimodal Kripke model isomorphisms (`KripkeIso`), action-structure bisimilarity and $G$-bisimilarity (`IsActionBisimulationBetween`, `ActionBisimilarBetween`, `ActionGroupBisimilarBetween`), and the restricted modal product update $\mathcal{M} \otimes \mathcal{U}$ (`ProdUpdateWorld`, `prodUpdateRel`, `prodUpdateVal`, `prodUpdateFrame`, `prodUpdatePoint`) directly on unbundled relational carriers $(R : I \to \mathrm{SetRel}\, W\, W, V : P \to \mathcal{P}(W))$ and $(Q : I \to \mathrm{SetRel}\, E\, E, \mathrm{pre} : E \to \mathrm{Formula}\, I\, P)$ as well as `MultiModal.KripkeFrame`. It proves bisimilarity invariance of Kripke model isomorphisms and preservation of both bisimilarity and $G$-bisimilarity under product updates.

**Main declarations**

- `MultiModal.KripkeIso`: Kripke model isomorphism between relational Kripke structures $(R_1, V_1)$ and $(R_2, V_2)$, with bisimulation graph and satisfaction invariance.
- `MultiModal.IsActionBisimulationBetween`, `MultiModal.ActionBisimilarBetween`, `MultiModal.ActionGroupBisimilarBetween`: bisimilarity and $G$-bisimilarity for relational action structures $(Q : I \to \mathrm{SetRel}\, E\, E, \mathrm{pre} : E \to \mathrm{Formula}\, I\, P)$.
- `MultiModal.ProdUpdateWorld`, `MultiModal.prodUpdateRel`, `MultiModal.prodUpdateVal`, `MultiModal.prodUpdateFrame`, `MultiModal.prodUpdatePoint`: restricted modal product update $\mathcal{M} \otimes \mathcal{U}$.
- `MultiModal.prodUpdate_bisimilarBetween`, `MultiModal.prodUpdate_groupBisimilarBetween`: preservation of bisimilarity and $G$-bisimilarity under product updates.

**Literature-linked results**

- *theorem, exact match* — Graph of a Kripke model isomorphism is a multimodal bisimulation, yielding bisimilarity and modal satisfaction invariance. (3 declarations; Blackburn, de Rijke & Venema 2001)
- *theorem, exact match* — Preservation of multimodal bisimilarity and group G-bisimilarity under restricted modal product updates. (3 declarations; Baltag, Moss & Solecki 2023; van Ditmarsch, van der Hoek & Kooi 2007)

**Sources**: [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Baltag, Moss & Solecki 2023](https://doi.org/10.3390/logics1020006), *Logics for Epistemic Actions: Completeness, Decidability, Expressivity*; [van Ditmarsch, van der Hoek & Kooi 2007](https://doi.org/10.1007/978-1-4020-5839-4), *Dynamic Epistemic Logic*


### Augmented Neighborhood Frames, Non-Monotonic Cores, and Relational Representation

`PaperLib.Logic.NeighborhoodModal.Augmented` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/Augmented.lean) · 71 public theorems · 10 definitions · 716 lines

This module develops the Scott–Montague, Chellas, and Pacuit theory of local neighborhood cores, closure conditions, augmented frames, non-monotonic cores, core-completeness, and the canonical equivalence between augmented neighborhood frames and relational Kripke frames (`SetRel W W`):

- **Local neighborhood cores**: for any neighborhood frame $F = (W, \bm{\Box})$ and world $w \in W$, `NeighborhoodFrame.core F w` is the intersection $\bigcap N_F(w)$ of all neighborhoods of $w$, satisfying $v \in c_F(w) \iff \forall X \subseteq W,\; w \in \bm{\Box} X \to v \in X$ and transporting naturally along bijections `e : W₁ ≃ W₂`.
- **Closure properties and augmented frames**: binary and nonempty finite union closure (`NeighborhoodFrame.IsUnionClosed`), complement closure (`NeighborhoodFrame.IsComplClosed`), core containment (`NeighborhoodFrame.ContainsCore`) together with automatic core containment on finite regular frames validating $\Box \top$ (`NeighborhoodFrame.ContainsCore.of_finite`), and augmented frames (`NeighborhoodFrame.IsAugmented`) characterized by $w \in \bm{\Box} X \iff c_F(w) \subseteq X$.
- **Non-monotonic cores and core-completeness**: Pacuit's minimal-neighborhood core `NeighborhoodFrame.nonMonotonicCore F w` consisting of the $\subseteq$-minimal elements of $N_F(w)$, its $\subseteq$-antichain property (`NeighborhoodFrame.isAntichain_nonMonotonicCore`), collapse to `{F.core w}` under core containment, and `NeighborhoodFrame.IsCoreComplete` (holding for all finite frames and all augmented frames).
- **Relational equivalence and modal invariance**: the core-induced accessibility relation `NeighborhoodFrame.toSetRel`, the bijection `NeighborhoodFrame.equivAugmentedSetRel` between `{F : NeighborhoodFrame W // F.IsAugmented}` and `SetRel W W`, relational reflexivity and transitivity preservation, and truth-set / satisfaction coincidence (`NeighborhoodFrame.IsAugmented.nbhdTruthSet_eq_truthSet`, `NeighborhoodFrame.IsAugmented.nbhdSatisfies_iff_satisfies`).
- **Sharpness on infinite carriers**: the cofinite neighborhood frame `NeighborhoodFrame.cofiniteFrame` on $\mathbb{N}$ is monotonic, regular, and union-closed with $\bm{\Box} \mathbb{N} = \mathbb{N}$, yet fails core containment, augmentedness, and core-completeness, showing that `[Finite W]` in `ContainsCore.of_finite` and `isCoreComplete_of_finite` cannot be omitted.

**Main declarations**

- `NeighborhoodFrame.core`, `NeighborhoodFrame.mem_core_iff`, `NeighborhoodFrame.core_subset_of_mem_box`, `NeighborhoodFrame.core_mapEquiv`: local neighborhood core and basic properties.
- `NeighborhoodFrame.IsUnionClosed`, `NeighborhoodFrame.IsComplClosed`, `NeighborhoodFrame.ContainsCore`, `NeighborhoodFrame.ContainsCore.of_finite`, `NeighborhoodFrame.IsAugmented`, `NeighborhoodFrame.IsAugmented.mem_box_iff_core_subset`, `NeighborhoodFrame.isAugmented_iff_forall_mem_box_iff_core_subset`: closure conditions and augmented frames.
- `NeighborhoodFrame.nonMonotonicCore`, `NeighborhoodFrame.isAntichain_nonMonotonicCore`, `NeighborhoodFrame.IsAugmented.nonMonotonicCore_eq_singleton_core`, `NeighborhoodFrame.IsCoreComplete`, `NeighborhoodFrame.isCoreComplete_of_finite`, `NeighborhoodFrame.IsAugmented.isCoreComplete`: non-monotonic cores and core-completeness.
- `NeighborhoodFrame.toSetRel`, `NeighborhoodFrame.equivAugmentedSetRel`, `NeighborhoodFrame.IsAugmented.nbhdTruthSet_eq_truthSet`, `NeighborhoodFrame.IsAugmented.nbhdSatisfies_iff_satisfies`: Chellas–Pacuit equivalence between augmented neighborhood frames and binary accessibility relations.
- `NeighborhoodFrame.cofiniteFrame`, `NeighborhoodFrame.not_containsCore_cofiniteFrame`, `NeighborhoodFrame.not_isAugmented_cofiniteFrame`, `NeighborhoodFrame.not_isCoreComplete_cofiniteFrame`: infinite cofinite sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Automatic core containment on finite regular frames with □⊤, principal-filter characterization of augmented frames, and modal frame correspondences for union and complement closure. (4 declarations; Chellas 1980; Pacuit 2017)
- *theorem, exact match* — Antichain property of non-monotonic cores, collapse to {c_F(w)} under core containment, core-completeness of finite frames, and characterization of monotonic core-complete frames. (4 declarations; Pacuit 2017)
- *theorem, exact match* — Bijective correspondence and truth preservation between augmented neighborhood frames and relational Kripke frames, plus separation via the cofinite filter frame. (5 declarations; Chellas 1980; Pacuit 2017)

**Sources**: Chellas 1980, *Modal Logic: An Introduction*; [Pacuit 2017](https://doi.org/10.1007/978-3-319-67149-9), *Neighborhood Semantics for Modal Logic*


### Classical Modal Logics, Maximally Consistent Sets, and Canonical Neighborhood Models

`PaperLib.Logic.NeighborhoodModal.Canonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/Canonical.lean) · 123 public theorems · 32 definitions · 1,370 lines

Flags: 1 formalization caveat

This module develops classical (non-normal) propositional modal logics, syntactic consequence, Lindenbaum's extension lemma, canonical neighborhood frames and models, the Truth Lemma, and strong completeness for classical modal systems over an arbitrary propositional-variable type $K$:

- **Classical modal logics**: `ModalLogic.IsClosed` characterizes sets of modal formulas containing all classical Boolean tautologies and closed under modus ponens `(MP)`, uniform substitution `(Sub)`, and congruence `(RE)`. The smallest classical modal logic containing an axiom set $A$ is defined inductively as `ModalLogic.Generated A` (`ofAxioms A`), with `ModalLogic.add L Γ` for extensions $L + \Gamma$.
- **Classical tautologies and syntactic consequence**: propositional Boolean evaluations of modal formulas (`ModalFormula.propEval`), classical propositional tautologies (`ModalFormula.IsTautology`), and local syntactic consequence `ModalLogic.Derives L Γ φ` ($\Gamma \vdash_L \varphi$) with the Deduction Theorem and soundness.
- **Consistency, Lindenbaum's lemma, and canonical frames**: `ModalLogic.IsConsistent`, `ModalLogic.IsConsistentLogic`, `ModalLogic.IsMCS`, `ModalLogic.exists_mcs_superset`, `ModalLogic.MCS L`, proof sets `ModalLogic.proofSet L φ` ($|\varphi|_L$), `ModalLogic.IsCanonicalFrame`, the minimal canonical frame `ModalLogic.minCanonicalFrame`, its supplementation for monotonic logics (`ModalLogic.isCanonicalFrame_supplement_minCanonicalFrame`), and the Truth Lemma `ModalLogic.truthLemma`.
- **Standard systems and strong completeness**: `E`, `E4`, `EC`, `ET`, `EM`, `EMC4`, `EK4`, `S04`, canonical frame transitivity/regularity/reflexivity/monotonicity, strong completeness of every canonical logic, and the strict inclusion $\mathrm{EK4} \subsetneq \mathrm{EMC4}$.

**Main declarations**

- `ModalFormula.IsTautology`, `ModalLogic.IsClosed`, `ModalLogic.Generated`, `ModalLogic.ofAxioms`, `ModalLogic.add`, `ModalLogic.Derives`, `ModalLogic.IsConsistent`, `ModalLogic.IsConsistentLogic`, `ModalLogic.IsMCS`, `ModalLogic.MCS`, `ModalLogic.proofSet`.
- `ModalLogic.exists_mcs_superset`: Lindenbaum's extension lemma.
- `ModalLogic.proofSet_and`, `ModalLogic.proofSet_neg`, `ModalLogic.proofSet_or`, `ModalLogic.proofSet_subset_iff`, `ModalLogic.proofSet_eq_iff`, `ModalLogic.IsMCS.mp`, `ModalLogic.IsMCS.mem_of_mem_logic`: canonical MCS lemma.
- `ModalLogic.IsCanonicalFrame`, `ModalLogic.canonicalVal`, `ModalLogic.truthLemma`, `ModalLogic.IsCanonical`, `ModalLogic.IsStronglyComplete`, `ModalLogic.IsDeterminedBy`, `ModalLogic.HasFMP`, `ModalLogic.stronglyComplete_of_isCanonical`.
- `ModalLogic.minCanonicalFrame`, `ModalLogic.isCanonicalFrame_minCanonicalFrame`, `ModalLogic.isCanonicalFrame_supplement_minCanonicalFrame`, `ModalLogic.isTransitive_minCanonicalFrame`, `ModalLogic.isRegular_minCanonicalFrame`, `ModalLogic.isReflexive_minCanonicalFrame`.
- `ModalLogic.axFour`, `ModalLogic.axT`, `ModalLogic.axM`, `ModalLogic.axC`, `ModalLogic.axK`, `ModalLogic.logicE`, `ModalLogic.logicE4`, `ModalLogic.logicEC`, `ModalLogic.logicET`, `ModalLogic.logicEM`, `ModalLogic.logicEMC4`, `ModalLogic.logicEK4`, `ModalLogic.logicS04`, `ModalLogic.logicEK4_subset_logicEMC4`, `ModalLogic.not_axM_mem_logicEK4`, `ModalLogic.not_axC_mem_logicEK4`.

**Literature-linked results**

- *theorem, exact match* — Lindenbaum's lemma, Truth Lemma for canonical neighborhood models, canonicity of the minimal canonical frame and its supplementation, and strong completeness for canonical classical modal logics. (6 declarations; Chellas 1980; Pacuit 2017)
- *theorem, exact match* — Canonicity of transitivity, regularity, and reflexivity on the minimal canonical neighborhood frame, and separation of EK4 from axioms (M) and (C). (5 declarations; Chellas 1980; Hansen 2003)

**Sources**: Chellas 1980, *Modal Logic: An Introduction*; [Pacuit 2017](https://doi.org/10.1007/978-3-319-67149-9), *Neighborhood Semantics for Modal Logic*; [Hansen 2003](https://openalex.org/W289783505), *Monotonic Modal Logics*


### Multimodal Canonical Models, Completeness, Filtrations, and Finite Model Property

`PaperLib.Logic.NeighborhoodModal.CanonicalModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/CanonicalModel.lean) · 116 public theorems · 20 definitions · 1,484 lines

Canonical Kripke models, Lindenbaum's extension lemma, the Existence Lemma, the Truth Lemma, canonical frame completeness, canonicity of axioms $(\mathrm{T}_i)$, $(\mathrm{D}_i)$, and $(\mathrm{mix})$, multimodal filtrations, cardinality bounds, $\mathrm{mix}$-augmented filtrations, and the finite model property for $\mathbf{T}$, $\mathbf{D}$, $\mathbf{K}_{\{0,1,2\}} + (\mathrm{mix})$, $(\mathbf{D} \otimes \mathbf{D} \otimes \mathbf{D}) + (\mathrm{mix})$, and $(\mathbf{T} \otimes \mathbf{T} \otimes \mathbf{T}) + (\mathrm{mix})$.

**Main declarations**

- `MultiModal.Consistent`, `MultiModal.Derives`, `MultiModal.IsMaxConsistent`, `MultiModal.MaxConsistent`, `MultiModal.boxPreimage`, `MultiModal.canonicalRel`, `MultiModal.canonicalVal`, `MultiModal.canonicalKripkeFrame`: canonical model primitives.
- `MultiModal.MaxConsistent.*`, `MultiModal.lindenbaum`, `MultiModal.existence_lemma`, `MultiModal.truth_lemma`, `MultiModal.canonical_completeness`, `MultiModal.kripkeClassLogic_eq_of_canonicalFrame_mem`, `MultiModal.kripkeFrameLogic_canonical_eq`: Lindenbaum, Truth Lemma, canonical completeness.
- `MultiModal.canonicalRel_refl_of_forall_axiomT`, `MultiModal.canonicalRel_refl_of_axiomT`, `MultiModal.canonicalRel_serial_of_forall_axiomD`, `MultiModal.canonicalRel_serial_of_axiomD`, `MultiModal.canonicalRel_mix_of_forall_axiomMix`, `MultiModal.canonicalRel_mix_of_axiomMix`: canonicity of $(\mathrm{T}_i)$, $(\mathrm{D}_i)$, and $(\mathrm{mix})$.
- `MultiModal.filtrationEquiv`, `MultiModal.FiltrationQuotient`, `MultiModal.filtrationProj`, `MultiModal.IsFiltration`, `MultiModal.minFiltrationRel`, `MultiModal.filtrationVal`, `MultiModal.isFiltration_minFiltration`, `MultiModal.IsFiltration.satisfies_iff`, `MultiModal.finite_filtrationQuotient`, `MultiModal.card_filtrationQuotient_le`, `MultiModal.IsFiltration.refl`, `MultiModal.IsFiltration.serial`, `MultiModal.mixAugmentRel`, `MultiModal.mixAugmentRelFamily`, `MultiModal.IsMixClosed`, `MultiModal.isFiltration_mixAugmentRelFamily`, `MultiModal.mixAugmentRelFamily_comp_subset`, `MultiModal.exists_finite_subformulaClosed_mixClosed`: filtrations & $\mathrm{mix}$-augmentation.
- `MultiModal.exists_finite_countermodel_logicUniT`, `MultiModal.mem_logicUniT_iff_*`, `MultiModal.exists_finite_countermodel_logicUniD`, `MultiModal.mem_logicUniD_iff_*`, `MultiModal.exists_finite_countermodel_trimodalK_mix`, `MultiModal.mem_trimodalK_mix_iff_*`, `MultiModal.exists_finite_countermodel_trimodalD_mix`, `MultiModal.mem_trimodalD_mix_iff_*`, `MultiModal.exists_finite_countermodel_trimodalT_mix`, `MultiModal.mem_trimodalT_mix_iff_*`: finite model property.

**Literature-linked results**

- *theorem, exact match* — Lindenbaum extension lemma, Existence Lemma, Truth Lemma, and canonical Kripke completeness for normal multimodal logics. (5 declarations; Makinson 1966; Blackburn, de Rijke & Venema 2001; Chagrov & Zakharyaschev 1997)
- *theorem, exact match* — Canonicity of reflexivity (T), seriality (D), and product-composition interaction axiom (mix) on canonical multimodal Kripke frames. (3 declarations; Blackburn, de Rijke & Venema 2001; Gabbay, Kurucz, Wolter & Zakharyaschev 2003)
- *theorem, exact match* — Multimodal Filtration Theorem, exponential finite-quotient bound |W/~_Γ| ≤ 2^{|Γ|}, and finite model property for T, D, and trimodal K/D/T + (mix). (9 declarations; Blackburn, de Rijke & Venema 2001; Chagrov & Zakharyaschev 1997; Kudinov 2014)

**Sources**: [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*; [Makinson 1966](https://doi.org/10.1002/malq.19660120131), *On Some Completeness Theorems in Modal Logic*; [Gabbay, Kurucz, Wolter & Zakharyaschev 2003](https://doi.org/10.1016/s0049-237x(03)x8001-5), *Many-Dimensional Modal Logics - Theory and Applications*; [Gabbay 1972](https://doi.org/10.1007/bf00649988), *A general filtration method for modal logics*; [Kudinov 2014](https://doi.org/10.48550/arxiv.1405.6699), *Modal logic of some products of neighborhood frames*


### Neighborhood Frames, Models, Operations, and Frame Correspondence

`PaperLib.Logic.NeighborhoodModal.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/Defs.lean) · 111 public theorems · 22 definitions · 1,031 lines

This module develops Scott–Montague neighborhood semantics for classical unimodal propositional logic over an arbitrary propositional-variable type $K$ and an arbitrary world carrier $W$ (equipped with `[Nonempty W]` where frames are required to be nonempty):

- **Neighborhood frames and models**: a neighborhood frame is given by a global necessity operator $\Box : \mathcal{P}(W) \to \mathcal{P}(W)$ (`NeighborhoodFrame W`), together with the canonical equivalence `NeighborhoodFrame.equivLocal` between global box operators $\mathcal{P}(W) \to \mathcal{P}(W)$ and local neighborhood functions $W \to \mathcal{P}(\mathcal{P}(W))$.
- **Truth sets, satisfaction, validity, and logical consequence**: recursive neighborhood truth sets `ModalFormula.nbhdTruthSet`, pointwise satisfaction `ModalFormula.NbhdSatisfies`, frame validity `ModalFormula.NbhdValidOnFrame`, class-based local logical consequence `ModalFormula.NbhdEntails`, and finite-frame determination.
- **Frame properties and correspondence**: reflexivity (`NeighborhoodFrame.IsReflexive`), regularity (`NeighborhoodFrame.IsRegular`), monotonicity (`NeighborhoodFrame.IsMonotonic`), and transitivity (`NeighborhoodFrame.IsTransitive`), finite-intersection regularity, and exact frame correspondence for the axioms $\mathrm{T}$, $\mathrm{C}$, $\mathrm{M}$, and $4$.
- **Frame closures**: supplementation (`NeighborhoodFrame.supplement`), intersection closure (`NeighborhoodFrame.interClosure`), and their commuting composition (`NeighborhoodFrame.rmClosure`) together with preservation of reflexivity, regularity, monotonicity, and transitivity.

**Main declarations**

- `NeighborhoodFrame`, `NeighborhoodFrame.toLocal`, `NeighborhoodFrame.ofLocal`, `NeighborhoodFrame.equivLocal`: Scott–Montague neighborhood frames and global/local bijection.
- `ModalFormula.nbhdTruthSet`, `ModalFormula.NbhdSatisfies`, `ModalFormula.NbhdValidInModel`, `ModalFormula.NbhdValidOnFrame`, `ModalFormula.NbhdEntails`: neighborhood semantics.
- `ModalFormula.subst`: simultaneous formula substitution $\overline{\sigma}$ and substitution lemma `ModalFormula.nbhdTruthSet_subst`.
- `NeighborhoodFrame.IsReflexive`, `NeighborhoodFrame.IsRegular`, `NeighborhoodFrame.IsMonotonic`, `NeighborhoodFrame.IsTransitive`, `NeighborhoodFrame.IsRegular.biInter_subset`, `NeighborhoodFrame.IsRegular.iInter_fin_subset`: frame properties and finite-intersection regularity.
- `NeighborhoodFrame.isReflexive_iff_valid_axiomT`, `NeighborhoodFrame.isRegular_iff_valid_axiomC`, `NeighborhoodFrame.isMonotonic_iff_valid_axiomM`, `NeighborhoodFrame.isTransitive_iff_valid_axiomFour`: modal frame correspondence.
- `NeighborhoodFrame.supplement`, `NeighborhoodFrame.interClosure`, `NeighborhoodFrame.rmClosure`, `NeighborhoodFrame.supplement_interClosure_eq`: supplementation, intersection closure, rm-closure, and property preservation.

**Literature-linked results**

- *theorem, exact match* — Neighborhood frame correspondence theorems for modal axioms (T), (C), (M), and (4), and commutativity of supplementation and intersection closure. (7 declarations; Chellas 1980; Pacuit 2017; Hansen 2003)

**Sources**: Chellas 1980, *Modal Logic: An Introduction*; [Pacuit 2017](https://doi.org/10.1007/978-3-319-67149-9), *Neighborhood Semantics for Modal Logic*; [Hansen 2003](https://openalex.org/W289783505), *Monotonic Modal Logics*


### Neighborhood Filtrations and Finite Quotients

`PaperLib.Logic.NeighborhoodModal.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/Filtration.lean) · 35 public theorems · 9 definitions · 581 lines

Flags: 1 formalization caveat

This module develops Scott–Montague neighborhood filtrations over an arbitrary propositional variable type $K$ and world carrier $W$, reusing `ModalFormula.IsSubformulaClosed` from `PaperLib.Logic.Modal.Correspondence`:

- **Filtration quotient**: the equivalence relation $w \sim_\Sigma v \iff \forall \varphi \in \Sigma,\; ((F, V), w \models \varphi \iff (F, V), v \models \varphi)$ (`NeighborhoodFrame.filtrationSetoid`), the quotient world type `NeighborhoodFrame.FiltrationQuotient`, projection `NeighborhoodFrame.filtrationProj`, subset image $\widetilde{X}_\Sigma = \pi_\Sigma '' X$ (`NeighborhoodFrame.filtrationImage`), quotient valuation `NeighborhoodFrame.filtrationVal`, and finite cardinality bound $|W / {\sim_\Sigma}| \le 2^{|\Sigma|}$ (`NeighborhoodFrame.card_filtrationQuotient_le`).
- **General filtrations and the Filtration Theorem**: `NeighborhoodFrame.IsFiltration`, the Filtration Theorem `NeighborhoodFrame.IsFiltration.truthSet_eq` ($|\varphi|_{M_f} = \widetilde{|\varphi|}_M$ for every $\varphi \in \Sigma$), and the subformula-agreement technical lemmas (`NeighborhoodFrame.filtrationImage_truthSet_subset_iff`, `NeighborhoodFrame.filtrationImage_truthSet_eq_iff`, `NeighborhoodFrame.IsFiltration.filtrationImage_box_eq_of_eq`).
- **Minimal filtration**: `NeighborhoodFrame.minFiltration` ($F^-_f$), its well-definedness and evaluation lemmas `NeighborhoodFrame.minFiltration_wellDefined_box` and `NeighborhoodFrame.minFiltration_box_truthSet`, and proof that `NeighborhoodFrame.minFiltration` is a filtration (`NeighborhoodFrame.isFiltration_minFiltration`).

**Main declarations**

- `NeighborhoodFrame.filtrationSetoid`, `NeighborhoodFrame.FiltrationQuotient`, `NeighborhoodFrame.filtrationProj`, `NeighborhoodFrame.filtrationImage`, `NeighborhoodFrame.filtrationVal`: neighborhood filtration quotient and valuation.
- `NeighborhoodFrame.IsFiltration`, `NeighborhoodFrame.IsFiltration.truthSet_eq`, `NeighborhoodFrame.IsFiltration.satisfies_iff`: general neighborhood filtrations and the Filtration Theorem.
- `NeighborhoodFrame.filtrationImage_truthSet_subset_iff`, `NeighborhoodFrame.filtrationImage_truthSet_eq_iff`, `NeighborhoodFrame.IsFiltration.filtrationImage_box_eq_of_eq`: technical lemmas relating truth sets and their quotient images on subformula-closed sets.
- `NeighborhoodFrame.finite_filtrationQuotient_of_finite`, `NeighborhoodFrame.card_filtrationQuotient_le`: finiteness and $2^{|\Sigma|}$ cardinality bound.
- `NeighborhoodFrame.minFiltration`, `NeighborhoodFrame.minFiltration_wellDefined_box`, `NeighborhoodFrame.minFiltration_box_truthSet`, `NeighborhoodFrame.isFiltration_minFiltration`: minimal neighborhood filtration.

**Literature-linked results**

- *theorem, exact match* — Neighborhood Filtration Theorem, exponential finite quotient bound |W/~_S| ≤ 2^{|S|}, and validity of the minimal neighborhood filtration. (4 declarations; Chellas 1980; Pacuit 2017; Gabbay 1972)

**Sources**: Chellas 1980, *Modal Logic: An Introduction*; [Pacuit 2017](https://doi.org/10.1007/978-3-319-67149-9), *Neighborhood Semantics for Modal Logic*; [Gabbay 1972](https://doi.org/10.1007/bf00649988), *A general filtration method for modal logics*


### Products and Full Products of Neighborhood and Kripke Frames

`PaperLib.Logic.NeighborhoodModal.Products` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/Products.lean) · 112 public theorems · 14 definitions · 1,354 lines

Bimodal products (`nhdProdMap`, `NeighborhoodFrame.prod`, `kripkeProdRel`, `KripkeFrame.prod`) indexed by `Fin 2` (`0` = horizontal, `1` = vertical), and trimodal full products (`nhdFullProdMap`, `NeighborhoodFrame.fullProd`, `kripkeFullProdRel`, `KripkeFrame.fullProd`) indexed by `Fin 3` (`0` = product $\Box$, `1` = horizontal $\Box_1$, `2` = vertical $\Box_2$), together with product logics (`nhdProdLogic`, `nhdFullProdLogic`), bounded-morphism invariance under equivalences and universe lifting (`nhdMapEquiv`, `kripkeMapEquiv`, `NeighborhoodFrame.ulift`, `KripkeFrame.ulift`), Kripke-to-neighborhood embedding compatibility, and validity/preservation theorems for $(\mathrm{mix})$, $(\mathrm{sub})$, $(\mathrm{T})$, and $(\mathrm{D})$.

**Main declarations**

- `MultiModal.nhdProdMap`, `MultiModal.NeighborhoodFrame.prod`, `MultiModal.nhdFullProdMap`, `MultiModal.NeighborhoodFrame.fullProd`: horizontal, vertical, and product filter-neighborhood maps and bundled product frames.
- `MultiModal.kripkeProdRel`, `MultiModal.KripkeFrame.prod`, `MultiModal.kripkeFullProdRel`, `MultiModal.KripkeFrame.fullProd`: horizontal, vertical, and synchronous product Kripke relations and bundled product frames.
- `MultiModal.nhdProdMap_kripkeToNhd`, `MultiModal.nhdFullProdMap_kripkeToNhd`, `MultiModal.KripkeFrame.toNeighborhood_prod`, `MultiModal.KripkeFrame.toNeighborhood_fullProd`: compatibility of products and full products with `kripkeToNhd`.
- `MultiModal.nhdMapEquiv`, `MultiModal.kripkeMapEquiv`, `MultiModal.NeighborhoodFrame.ulift`, `MultiModal.KripkeFrame.ulift`, `MultiModal.IsNhdBoundedMorphism.prod`, `MultiModal.IsNhdBoundedMorphism.fullProd`: frame transport, universe lifting, and product bounded morphisms.
- `MultiModal.nhdProdLogic`, `MultiModal.nhdFullProdLogic`, `MultiModal.isNormalLogic_nhdProdLogic`, `MultiModal.isNormalLogic_nhdFullProdLogic`, `MultiModal.logicFusion_subset_nhdProdLogic`: neighborhood product and full product logics, normality, and heterogeneous-universe validity.
- `MultiModal.Formula.nhdValidOnFrame_nhdFullProdMap_axiomMix`, `MultiModal.Formula.nhdValidOnFrame_nhdFullProdMap_axiomT`, `MultiModal.Formula.nhdValidOnFrame_nhdFullProdMap_axiomSub`, `MultiModal.Formula.nhdValidOnFrame_nhdFullProdMap_axiomD`, `MultiModal.logicFusion_T_add_axiomMix_subset_nhdFullProdLogic`, `MultiModal.logicFusion_D_add_axiomMix_subset_nhdFullProdLogic`: universal validity of $(\mathrm{mix})$, preservation of $(\mathrm{T})$ and $(\mathrm{D})$, validity of $(\mathrm{sub})$ over $(\mathrm{T})$-frames, and lower bounds on full product logics.
- `MultiModal.exists_nontrivial_fullProd_logicUniT_not_kripke`, `MultiModal.exists_nontrivial_kripkeFullProd_logicUniD_not_axiomSub`, `MultiModal.axiomSub_notMem_nhdFullProdLogic_D`: non-Kripke nontrivial full product witnesses and failure of $(\mathrm{sub})$ over $\mathbf{D} \times_n^+ \mathbf{D}$ via 2-cycle Kripke frames.

**Literature-linked results**

- *theorem, exact match* — Compatibility of products and full products with the Kripke-to-neighborhood embedding and preservation of bounded morphisms under products. (8 declarations; Kudinov 2014; Gabbay, Kurucz, Wolter & Zakharyaschev 2003)
- *theorem, exact match* — Validity of interaction axioms (mix) and (sub) on full neighborhood and Kripke products, soundness of fusion extensions, and failure of (sub) in the full product logic of D. (7 declarations; Kudinov 2014; Kurucz 2000)

**Sources**: [Gabbay & Shehtman 1998](https://doi.org/10.1093/jigpal/6.1.73), *Products of modal logics, part 1*; [Gabbay, Kurucz, Wolter & Zakharyaschev 2003](https://doi.org/10.1016/s0049-237x(03)x8001-5), *Many-Dimensional Modal Logics - Theory and Applications*; [Kudinov 2014](https://doi.org/10.48550/arxiv.1405.6699), *Modal logic of some products of neighborhood frames*; [Kurucz 2000](https://doi.org/10.2307/2586578), *On axiomatising products of Kripke frames*; [Pacuit 2017](https://doi.org/10.1007/978-3-319-67149-9), *Neighborhood Semantics for Modal Logic*


### Multimodal Kripke and Filter-Neighborhood Semantics

`PaperLib.Logic.NeighborhoodModal.Semantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/Semantics.lean) · 160 public theorems · 22 definitions · 1,413 lines

Relational Kripke semantics (`Formula.kripkeTruthSet`, `Formula.KripkeSatisfies`, `Formula.KripkeValidOnFrame`, `kripkeFrameLogic`) and filter-neighborhood semantics (`Formula.nhdTruthSet`, `Formula.NhdSatisfies`, `Formula.NhdValidOnFrame`, `nhdFrameLogic`) for multimodal propositional logic over arbitrary modality index type $I$ and variable type $P$. Includes the canonical embedding `kripkeToNhd` of Kripke frames into filter-neighborhood frames, bundled nonempty frames (`KripkeFrame`, `NeighborhoodFrame`) and frame-class logics (`kripkeClassLogic`, `nhdClassLogic`, `kripkeFrameClass`, `nhdFrameClass`), soundness of normal multimodal logics, semantic frame correspondence for $(\mathrm{T})$, $(\mathrm{D})$, $(4)$, $(\mathrm{sub})$, and $(\mathrm{mix})$, and bounded morphisms (`IsKripkeBoundedMorphism`, `IsNhdBoundedMorphism`) with satisfaction invariance and logic inclusion under surjections.

**Main declarations**

- `MultiModal.Formula.kripkeTruthSet`, `MultiModal.Formula.KripkeSatisfies`, `MultiModal.Formula.KripkeValidInModel`, `MultiModal.Formula.KripkeValidOnFrame`, `MultiModal.kripkeFrameLogic`: multimodal Kripke satisfaction, validity, and frame logic.
- `MultiModal.Formula.nhdTruthSet`, `MultiModal.Formula.NhdSatisfies`, `MultiModal.Formula.NhdValidInModel`, `MultiModal.Formula.NhdValidOnFrame`, `MultiModal.nhdFrameLogic`, `MultiModal.isNormalLogic_nhdFrameLogic`: filter-neighborhood satisfaction, validity, frame logic, and soundness for normal multimodal logics.
- `MultiModal.kripkeToNhd`, `MultiModal.Formula.nhdTruthSet_kripkeToNhd`, `MultiModal.nhdFrameLogic_kripkeToNhd`, `MultiModal.isNormalLogic_kripkeFrameLogic`: principal neighborhood embedding of Kripke frames preserving truth sets, validity, and frame logic.
- `MultiModal.KripkeFrame`, `MultiModal.NeighborhoodFrame`, `MultiModal.KripkeFrame.toNeighborhood`, `MultiModal.kripkeClassLogic`, `MultiModal.nhdClassLogic`, `MultiModal.kripkeFrameClass`, `MultiModal.nhdFrameClass`: bundled nonempty frames and logics/classes of frames.
- `MultiModal.Formula.nhdValidOnFrame_axiomT_iff`, `MultiModal.Formula.nhdValidOnFrame_axiomD_iff`, `MultiModal.Formula.nhdValidOnFrame_axiomFour_iff`, `MultiModal.Formula.nhdValidOnFrame_axiomSub_iff`, `MultiModal.Formula.nhdValidOnFrame_axiomMix_iff`, `MultiModal.Formula.kripkeValidOnFrame_axiomT_iff`, `MultiModal.Formula.kripkeValidOnFrame_axiomD_iff`, `MultiModal.Formula.kripkeValidOnFrame_axiomFour_iff`, `MultiModal.Formula.kripkeValidOnFrame_axiomSub_iff`, `MultiModal.Formula.kripkeValidOnFrame_axiomMix_iff`: semantic frame correspondence.
- `MultiModal.IsKripkeBoundedMorphism`, `MultiModal.IsNhdBoundedMorphism`, `MultiModal.isNhdBoundedMorphism_iff_map_eq`, `MultiModal.isNhdBoundedMorphism_kripkeToNhd_iff`, `MultiModal.IsNhdBoundedMorphism.satisfies_iff`, `MultiModal.IsNhdBoundedMorphism.logic_subset_of_surjective`, `MultiModal.IsKripkeBoundedMorphism.satisfies_iff`, `MultiModal.IsKripkeBoundedMorphism.logic_subset_of_surjective`: bounded morphisms and modal invariance.

**Literature-linked results**

- *theorem, exact match* — Soundness of normal multimodal logics for Kripke and filter-neighborhood frames, Kripke-embedding equivalence, and frame correspondence for (T), (D), (4), (sub), and (mix). (11 declarations; Blackburn, de Rijke & Venema 2001; Chagrov & Zakharyaschev 1997; Kudinov 2014)
- *theorem, exact match* — Satisfaction invariance and surjective frame-logic preservation for Kripke and filter-neighborhood bounded morphisms. (4 declarations; Blackburn, de Rijke & Venema 2001; Pacuit 2017; Chagrov & Zakharyaschev 1997)

**Sources**: [Kripke 1963](https://doi.org/10.1002/malq.19630090502), *Semantical Analysis of Modal Logic I Normal Modal Propositional Calculi*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; Chellas 1980, *Modal Logic: An Introduction*; [Pacuit 2017](https://doi.org/10.1007/978-3-319-67149-9), *Neighborhood Semantics for Modal Logic*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*; [Kudinov 2014](https://doi.org/10.48550/arxiv.1405.6699), *Modal logic of some products of neighborhood frames*


### Multimodal Propositional Syntax, Tautologies, and Normal Multimodal Logics

`PaperLib.Logic.NeighborhoodModal.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/Syntax.lean) · 170 public theorems · 37 definitions · 1,386 lines

Multimodal propositional syntax over an arbitrary modality index type $I$ and variable type $P$, uniform substitution, modality relabelling, modal depth, subformula closure, classical propositional tautologies, standard modal axiom schemas ($\mathrm{K}$, $\mathrm{T}$, $\mathrm{D}$, $4$, $\mathrm{sub}$, $\mathrm{mix}$, $\mathrm{com}$, $\mathrm{chr}$), and normal multimodal logics (`IsNormalLogic`, `normalLogicClosure`, `logicK`, `logicAdd`, `logicAddSet`, `logicFusion`, and unimodal $\mathbf{K}, \mathbf{T}, \mathbf{D}, \mathbf{K4}, \mathbf{S4}$).

**Main declarations**

- `MultiModal.Formula`: inductive multimodal syntax over $I$ and $P$, with derived connectives `top`, `or`, `imp`, `iff`, `dia`, `conjList`, and `disjList`.
- `MultiModal.Formula.mapModality`, `MultiModal.Formula.subst`, `MultiModal.Formula.substSingle`, `MultiModal.Formula.modalDepth`, `MultiModal.Formula.subformulaList`, `MultiModal.Formula.IsSubformulaClosed`: syntax operations, simultaneous and single-variable substitution, modal depth, and finite subformula closure.
- `MultiModal.Formula.propEval`, `MultiModal.Formula.IsPropositionalTautology`: propositional evaluation treating atoms and boxed formulas as letters, and classical propositional tautologies.
- `MultiModal.Formula.axiomK`, `axiomT`, `axiomD`, `axiomFour`, `axiomSub`, `axiomMix`, `axiomCom`, `axiomChr`: standard normal and interaction modal axiom schemas.
- `MultiModal.IsNormalLogic`, `MultiModal.NormalLogicClosure`, `MultiModal.normalLogicClosure`, `MultiModal.logicK`, `MultiModal.logicAdd`, `MultiModal.logicAddSet`, `MultiModal.logicFusion`, `MultiModal.logicUniK`, `MultiModal.logicUniT`, `MultiModal.logicUniD`, `MultiModal.logicUniK4`, `MultiModal.logicUniS4`: normal multimodal logics, closure operator, extensions, fusions, and standard unimodal logics.
- `MultiModal.IsNormalLogic.of_substSingle_closed`, `MultiModal.IsNormalLogic.of_axiomK_var`, `MultiModal.IsNormalLogic.mem_axiomSub_of_axiomMix_axiomT`, `MultiModal.IsNormalLogic.mem_axiomMix_of_axiomSub_axiomFour`, `MultiModal.logicFusion_S4_add_axiomSub_eq_add_axiomMix`: equivalence with single-variable substitution over infinite $P$ and syntactic comparison of $(\mathrm{sub})$ and $(\mathrm{mix})$.

**Literature-linked results**

- *theorem, exact match* — Syntactic interderivability between interaction axioms (sub) and (mix) over fusions of T, K4, and S4. (3 declarations; Gabbay, Kurucz, Wolter & Zakharyaschev 2003; Kudinov 2014)

**Sources**: [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*; [Gabbay, Kurucz, Wolter & Zakharyaschev 2003](https://doi.org/10.1016/s0049-237x(03)x8001-5), *Many-Dimensional Modal Logics - Theory and Applications*; [Gabbay & Shehtman 1998](https://doi.org/10.1093/jigpal/6.1.73), *Products of modal logics, part 1*; [Kudinov 2014](https://doi.org/10.48550/arxiv.1405.6699), *Modal logic of some products of neighborhood frames*


### Normal Tense Logics, Bounded Neighborhoods, Frames, and Canonical Tense Models

`PaperLib.Logic.NeighborhoodModal.Tense` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/Tense.lean) · 210 public theorems · 41 definitions · 1,441 lines

Gödel-numbering (`Primcodable`) and primitive recursiveness for `MultiModal.Formula`, variable support (`Formula.varsOf`) and renaming (`Formula.mapVar`), tense operators (`futBox`, `futDia`, `pastBox`, `pastDia`, iterated modalities, `deltaIter`, `nablaIter`, `tenseRel`, `tenseSharp`, `relPow`), `logicKt` ($\mathbf{K}_t$) and `logicK4t` ($\mathbf{K4}_t$), `TenseKripkeFrame`, `TenseGeneralFrame`, and `canonicalTenseFrame`.

**Public declarations** (extracted from source; the module docstring lists none)

`encodeNat`, `decodeNatAux`, `decodeVal`, `decodeVal_encodeNat`, `primrec_bot`, `primrec_var`, `primrec_neg`, `primrec₂_and`, `primrec₂_box`, `primrec_top`, `primrec₂_or`, `primrec₂_imp`, `primrec₂_iff`, `primrec₂_dia`, `primrec_conjList`, `primrec_disjList`, `substList`, `substList_bot`, `substList_var`, `substList_neg`, `substList_and`, `substList_box`, `primrec₂_substList`, `primrec_substSingle`, `primrec₂_substFin`, `varsOf`, `varsOf_bot`, `varsOf_var`, `varsOf_neg`, `varsOf_and`, `varsOf_box`, `varsOf_top`, `varsOf_or`, `varsOf_imp`, `varsOf_iff`, `varsOf_dia`, `kripkeTruthSet_congr_varsOf`, `kripkeSatisfies_congr_varsOf`, `mapVar`, `mapVar_bot` …

**Literature-linked results**

- *theorem, close match* — Round-trip Gödel coding and primitive recursiveness of single-variable and finitary simultaneous substitution on multimodal formulas. (4 declarations; Odifreddi 1989)
- *theorem, exact match* — Past/future adjunction laws in K_t, soundness and transitivity correspondence for K4_t, inverse relation identity R_1^L = (R_0^L)^{-1}, and canonical tense frame completeness. (7 declarations; Thomason 1972; Segerberg 1970; Kracht 1999; Makinson 1970)

**Sources**: [Odifreddi 1989](https://doi.org/10.2307/2274492), *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Thomason 1972](https://doi.org/10.2307/2272558), *Semantic analysis of tense logics*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Kracht 1999](https://doi.org/10.1016/s0049-237x(99)x8001-3), *Tools and Techniques in Modal Logic*; [Segerberg 1970](https://doi.org/10.1111/j.1755-2567.1970.tb00429.x), *Modal logics with linear alternative relations*; [Makinson 1970](https://doi.org/10.1111/j.1755-2567.1970.tb00431.x), *A generalisation of the concept of a relational model for modal logic*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*


### Multimodal Kripke Ultrafilter Extensions, Saturation, and Subframes/Disjoint Unions

`PaperLib.Logic.NeighborhoodModal.UltrafilterExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/NeighborhoodModal/UltrafilterExtension.lean) · 76 public theorems · 16 definitions · 884 lines

Ultrafilter extensions of multimodal Kripke frames, modal equivalence and saturation, generated subframes, and arbitrary disjoint unions over arbitrary modality index type $I$ and variable type $P$, working with standard Lean axioms.

**Main declarations**

- `MultiModal.ultrafilterRel`, `MultiModal.ultrafilterVal`, `MultiModal.KripkeFrame.ultrafilterExtension`: ultrafilter accessibility, valuation, and frame.
- `MultiModal.Formula.kripkeTruthSet_ultrafilterRel`, `MultiModal.Formula.kripkeSatisfies_ultrafilterRel_iff`, `MultiModal.Formula.kripkeSatisfies_ultrafilterRel_pure_iff`, `MultiModal.KripkeFrame.kripkeSatisfies_ultrafilterExtension_iff`: Ultrafilter Truth Lemma.
- `MultiModal.Formula.kripkeValidOnFrame_of_ultrafilterRel`, `MultiModal.KripkeFrame.validOnFrame_of_ultrafilterExtension`, `MultiModal.KripkeFrame.logic_ultrafilterExtension_subset`: reflection of validity and logics.
- `MultiModal.Formula.KripkeModalEquiv`, `MultiModal.IsKripkeBoundedMorphism.kripkeModalEquiv`, `MultiModal.Formula.KripkeSatisfiableIn`, `MultiModal.Formula.KripkeFinitelySatisfiableIn`, `MultiModal.IsKripkeModallySaturated`, `MultiModal.isKripkeModallySaturated_ultrafilterRel`, `MultiModal.KripkeFrame.isKripkeModallySaturated_ultrafilterExtension`: modal equivalence and saturation of ultrafilter extensions.
- `MultiModal.IsKripkeUpwardClosed`, `MultiModal.induceRel`, `MultiModal.restrictVal`, `MultiModal.KripkeFrame.induce`, `MultiModal.IsKripkeUpwardClosed.satisfies_induceRel_iff`, `MultiModal.KripkeFrame.validOnFrame_induce`: generated subframes and validity preservation.
- `MultiModal.sigmaRel`, `MultiModal.sigmaVal`, `MultiModal.KripkeFrame.sigma`, `MultiModal.sigmaRel_isKripkeBoundedMorphism_sigma_mk`, `MultiModal.Formula.kripkeSatisfies_sigmaRel_iff`, `MultiModal.Formula.kripkeValidOnFrame_sigmaRel_iff`, `MultiModal.KripkeFrame.validOnFrame_sigma_iff`: arbitrary disjoint unions.
- `MultiModal.Formula.axiomLob`, `MultiModal.natGtKripkeFrame`, `MultiModal.not_logic_natGtKripkeFrame_subset_ultrafilterExtension`, `MultiModal.exists_nontrivial_isKripkeModallySaturated_ultrafilterRel`, `MultiModal.exists_nontrivial_validOnFrame_sigma_iff`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Ultrafilter Truth Lemma, reflection of modal frame validity from ue(F) down to F, and modal saturation of ultrafilter extensions. (5 declarations; van Benthem 1979; Fine 1975; Blackburn, de Rijke & Venema 2001)
- *theorem, exact match* — Preservation of modal satisfaction and frame validity under generated subframes and arbitrary disjoint unions. (4 declarations; Blackburn, de Rijke & Venema 2001; Chagrov & Zakharyaschev 1997)
- *theorem, exact match* — Non-preservation of modal validity under ultrafilter extensions witnessed by Löb's axiom holding on (ℕ, >) yet failing at a reflexive nonprincipal ultrafilter in ue(ℕ, >). (4 declarations; van Benthem 1979; Blackburn, de Rijke & Venema 2001; Chagrov & Zakharyaschev 1997)

**Sources**: [Goldblatt & Thomason 1975](https://doi.org/10.1007/bfb0062855), *Axiomatic classes in propositional modal logic*; [Fine 1975](https://doi.org/10.1016/s0049-237x(08)70723-7), *Some Connections Between Elementary and Modal Logic*; [van Benthem 1979](https://doi.org/10.2307/2273696), *Canonical modal logics and ultrafilter extensions*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*; [Löb 1955](https://doi.org/10.2307/2266895), *Solution of a problem of Leon Henkin*; [Solovay 1976](https://doi.org/10.1007/bf02757006), *Provability interpretations of modal logic*


