# Combinatorics

Area `PaperLib.SetTheory.Combinatorics` of DeepMind's PaperLib: 13 modules, 593 public theorems, 103 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CantorIdeal/Basic` | 97 | Free Ideals, Almost Disjoint Families, and Ideal Convergence |
| `CantorIdeal/Talagrand` | 56 | Cantor Topology on Ideals, Sierpiński's Theorem, Talagrand's Criterion, and Plewik's Theorem |
| `Davies` | 47 | General-Position Linear Forms and Davies's Countable Section Theorem |
| `ErdosJacksonMauldin` | 74 | Finite-Mesh Set Families and the Erdős–Jackson–Mauldin Decomposition Theorem |
| `ErdosRadoPartition` | 4 | Erdős–Rado Partition Calculus and Sierpiński's Continuum Counterexample |
| `HajnalAronszajnWalk` | 40 | Set Mappings, Rational Aronszajn Trees, and Minimal Walks on $\omega_1$ |
| `ShaninDeltaSystem` | 40 | Shanin's $\Delta$-System Lemma, Topological Product Chain Conditions, and Cohen Forcing |
| `SierpinskiGrid` | 26 | Sierpiński–Kuratowski Rectangular Grid Decompositions and Two-Way Mesh Characterizations |
| `SimplexSpray` | 12 | The Euclidean Simplex Spray Conjecture and Dimension Descent |
| `SpecialAronszajnTree` | 49 | Special Aronszajn Trees, Todorčević's Minimal Walks, and Sierpiński's Coloring on $\omega_1$ |
| `SquarePrinciple/Mahlo` | 59 | Mahlo Cardinals, Relativized Mahlo Cardinals, and Devlin's Square Criterion |
| `SquarePrinciple/ParameterizedSquare` | 41 | Iterated Cardinal Successors and Parameterized Square $\square_\lambda(\sqsubseteq \chi)$ |
| `TodorcevicWalksTree` | 48 | Todorčević Minimal Walks, $\rho_0$ and $\rho_1$ Coherence, and the Tree $T(\rho_1)$ |

### Free Ideals, Almost Disjoint Families, and Ideal Convergence

`PaperLib.SetTheory.Combinatorics.CantorIdeal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/CantorIdeal/Basic.lean) · 97 public theorems · 14 definitions · 950 lines

Flags: 1 formalization caveat

Foundational theory of free ideals on infinite sets, coideals, dual filters, maximal free ideals and associated free ultrafilters, canonical free ideals on $\mathbb{N}$ (Fréchet, summable, and upper-density-zero ideals), $\mathcal{I}$-almost disjoint families and Cantor-tree continuum almost disjoint families, and $\mathcal{I}$-convergence with maximal-ideal limits.

**Main declarations**

- `PaperLib.SetTheory.CantorIdeal.IsFreeIdeal`, `PaperLib.SetTheory.CantorIdeal.coideal`, `PaperLib.SetTheory.CantorIdeal.idealDualFilter`, `PaperLib.SetTheory.CantorIdeal.IsFreeIdeal.dualFilter`, `PaperLib.SetTheory.CantorIdeal.isFreeIdeal_iInter`, `PaperLib.SetTheory.CantorIdeal.isFreeIdeal_sInter`.
- `PaperLib.SetTheory.CantorIdeal.IsMaximalFreeIdeal`, `PaperLib.SetTheory.CantorIdeal.isMaximalFreeIdeal_iff_mem_or_compl_mem`, `PaperLib.SetTheory.CantorIdeal.IsFreeIdeal.exists_subset_isMaximalFreeIdeal`, `PaperLib.SetTheory.CantorIdeal.IsFreeIdeal.exists_subset_isMaximalFreeIdeal_compl_mem`, `PaperLib.SetTheory.CantorIdeal.exists_isMaximalFreeIdeal`, `PaperLib.SetTheory.CantorIdeal.IsMaximalFreeIdeal.ultrafilter`.
- `PaperLib.SetTheory.CantorIdeal.frechetIdeal`, `PaperLib.SetTheory.CantorIdeal.summableIdeal`, `PaperLib.SetTheory.CantorIdeal.upperDensityZeroIdeal`, `PaperLib.SetTheory.CantorIdeal.isFreeIdeal_frechetIdeal`, `PaperLib.SetTheory.CantorIdeal.isFreeIdeal_summableIdeal`, `PaperLib.SetTheory.CantorIdeal.isFreeIdeal_upperDensityZeroIdeal`.
- `PaperLib.SetTheory.CantorIdeal.IsIdealAD`, `PaperLib.SetTheory.CantorIdeal.IsMaximalIdealAD`, `PaperLib.SetTheory.CantorIdeal.IsMaximalIdealAD.exists_inter_notMem`, `PaperLib.SetTheory.CantorIdeal.IsIdealAD.exists_subset_isMaximalIdealAD`, `PaperLib.SetTheory.CantorIdeal.IsIdealAD.exists_subset_isMaximalIdealAD_card_continuum`, `PaperLib.SetTheory.CantorIdeal.cantorBranchSet`, `PaperLib.SetTheory.CantorIdeal.exists_card_continuum_isIdealAD_frechetIdeal`.
- `PaperLib.SetTheory.CantorIdeal.TendstoIdeal`, `PaperLib.SetTheory.CantorIdeal.IsFreeIdeal.tendstoIdeal_iff_tendsto_dualFilter`, `PaperLib.SetTheory.CantorIdeal.IsMaximalFreeIdeal.existsUnique_tendstoIdeal_of_bdd`, `PaperLib.SetTheory.CantorIdeal.IsMaximalFreeIdeal.idealLim`.

**Literature-linked results**

- *theorem, exact match* — Free and maximal free ideals, dual filters and associated ultrafilter, Fréchet / summable / asymptotic-density-zero ideals, ideal almost-disjoint families, and I-convergence. (12 declarations; Farah 2000; Comfort & Negrepontis 1974)
- *theorem, exact match* — Ultrafilter-maximal free ideal correspondence, continuum-sized MAD families over Fréchet and free ideals, and convergence of bounded sequences along maximal free ideals. (6 declarations; Comfort & Negrepontis 1974; Farah 2000; Bartoszyński & Judah 1995)

**Sources**: [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Farah 2000](https://doi.org/10.1090/memo/0702), *Analytic quotients: theory of liftings for quotients over analytic ideals on the integers*; [Bartoszyński & Judah 1995](https://doi.org/10.1201/9781439863466), *Set Theory: On the Structure of the Real Line*


### Cantor Topology on Ideals, Sierpiński's Theorem, Talagrand's Criterion, and Plewik's Theorem

`PaperLib.SetTheory.Combinatorics.CantorIdeal.Talagrand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/CantorIdeal/Talagrand.lean) · 56 public theorems · 7 definitions · 934 lines

Topological and descriptive-set-theoretic theory of ideals on $\mathbb{N}$ via the Cantor space characteristic bijection $\chi : \mathcal{P}(\mathbb{N}) \xrightarrow{\sim} (\mathbb{N} \to \mathrm{Bool})$: coordinatewise complementation and flip homeomorphisms, Sierpiński's zero–one and meagreness theorem for Baire-property free ideals, non-Baire-measurability of maximal free ideals and nonprincipal ultrafilters, the Jalali-Naini–Talagrand finite-interval characterization of Baire-property free ideals with unbounded block lengths and continuum $\mathcal{I}$-almost disjoint families, boldface Borel complexity ($\boldsymbol{\Sigma}^0_2$ and $\boldsymbol{\Pi}^0_3$) of canonical ideals, and Plewik's countable intersection theorem.

**Main declarations**

- `PaperLib.SetTheory.CantorIdeal.charSeqEquiv`, `PaperLib.SetTheory.CantorIdeal.complHomeomorph`, `PaperLib.SetTheory.CantorIdeal.flipAt_charSeqEquiv`, `PaperLib.SetTheory.CantorIdeal.HasCantorBaireProperty`, `PaperLib.SetTheory.CantorIdeal.IsCantorMeagre`, `PaperLib.SetTheory.CantorIdeal.IsCantorComeagre`, `PaperLib.SetTheory.CantorIdeal.IsCantorBorel`.
- `PaperLib.SetTheory.CantorIdeal.isMeagre_or_mem_residual_of_forall_flipAt_mem`, `PaperLib.SetTheory.CantorIdeal.IsFreeIdeal.isCantorMeagre_of_hasCantorBaireProperty`, `PaperLib.SetTheory.CantorIdeal.IsFreeIdeal.hasCantorBaireProperty_iff_isCantorMeagre`, `PaperLib.SetTheory.CantorIdeal.IsMaximalFreeIdeal.not_hasCantorBaireProperty`.
- `PaperLib.SetTheory.CantorIdeal.IsFreeIdeal.hasCantorBaireProperty_iff_exists_strictMono_Ico`, `PaperLib.SetTheory.CantorIdeal.isIdealAD_image_biUnion_Ico`, unbounded Talagrand block lengths and continuum-sized $\mathcal{I}$-almost disjoint families (`IsFreeIdeal` extensions).
- `PaperLib.SetTheory.CantorIdeal.isBoldfaceSigma0_two_charSeqEquiv_frechetIdeal`, `PaperLib.SetTheory.CantorIdeal.isBoldfaceSigma0_two_charSeqEquiv_summableIdeal`, `PaperLib.SetTheory.CantorIdeal.isBoldfacePi0_three_charSeqEquiv_upperDensityZeroIdeal`, `PaperLib.SetTheory.CantorIdeal.not_hasCantorBaireProperty_iInter`, `PaperLib.SetTheory.CantorIdeal.not_hasCantorBaireProperty_sInter`.

**Literature-linked results**

- *theorem, exact match* — Cantor-space characteristic identification P(N) ~= 2^N, complement homeomorphism, and Baire-property / meagre / Borel predicates on subsets of P(N). (6 declarations; Talagrand 1980; Kechris 1995)
- *theorem, exact match* — Zero-one dichotomy for tail-invariant sets, Baire-iff-meagre theorem for free ideals, and Sierpinski-Talagrand theorem that maximal free ideals and free ultrafilters lack the Baire property. (4 declarations; Sierpiński 1938; Talagrand 1980; Bartoszyński & Judah 1995)
- *theorem, exact match* — Jalali-Naini-Talagrand interval-partition characterization of free ideals with the Baire property and non-Baireness of countable intersections of maximal free ideals. (5 declarations; Talagrand 1980; Farah 2000; Bartoszyński & Judah 1995)
- *theorem, exact match* — Exact projective/Borel hierarchy complexity (Sigma^0_2 and Pi^0_3) and meagreness in 2^N of the Fréchet, summable, and asymptotic-density-zero ideals. (6 declarations; Farah 2000; Kechris 1995; Talagrand 1980)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Talagrand 1980](https://doi.org/10.4064/sm-67-1-13-43), *Compacts de fonctions mesurables et filtres non mesurables*; [Sierpiński 1938](https://doi.org/10.4064/fm-30-1-96-99), *Fonctions additives non complètement additives et fonctions non mesurables*; [Bartoszyński & Judah 1995](https://doi.org/10.1201/9781439863466), *Set Theory: On the Structure of the Real Line*; [Farah 2000](https://doi.org/10.1090/memo/0702), *Analytic quotients: theory of liftings for quotients over analytic ideals on the integers*


### General-Position Linear Forms and Davies's Countable Section Theorem

`PaperLib.SetTheory.Combinatorics.Davies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/Davies.lean) · 47 public theorems · 5 definitions · 978 lines

This module develops coordinate-free linear general position for indexed vector families over division rings, sound bridges to coordinate-space `TauCeti.InGeneralPosition` and Vandermonde moment-curve families over arbitrary fields, joint-kernel triviality and transfinite functional closure for linear forms in general position, and Davies's countable hyperplane-section covering theorem:

1. **Linear general position, coordinate bridges, and Vandermonde moment vectors** (`PaperLib.Module.IsInLinearGeneralPosition`, `PaperLib.Module.isInLinearGeneralPosition_pi_iff`): an indexed family `u : I → V` in a left `K`-module over a division ring `K` is in `K`-linear general position if every finite subfamily of cardinality at most `Module.finrank K V` is `K`-linearly independent. We establish permanence under injective reindexing (`PaperLib.Module.IsInLinearGeneralPosition.comp_injective`), nonzero scalar rescaling (`PaperLib.Module.IsInLinearGeneralPosition.smul_of_ne_zero`), and `K`-linear equivalences (`PaperLib.Module.IsInLinearGeneralPosition.map_linearEquiv`), nonvanishing and injectivity in dimensions `≥ 1` and `≥ 2`, bridges to `TauCeti.InGeneralPosition` on `Fin d → K` (`PaperLib.Module.IsInLinearGeneralPosition.inGeneralPosition`, `PaperLib.Module.isInLinearGeneralPosition_pi_iff_of_exists_injective`, `PaperLib.Module.isInLinearGeneralPosition_pi_iff_of_card_le`, `PaperLib.Module.isInLinearGeneralPosition_pi_iff`), and general position of `TauCeti.vandermondeVec` along any injective parameter family over any field (`PaperLib.Module.isInLinearGeneralPosition_vandermondeVec`), yielding sequences of dual functionals in general position on every finite-dimensional space over an infinite field (`PaperLib.Module.exists_nat_isInLinearGeneralPosition_dual`).
2. **Joint-kernel triviality and functional closure** (`PaperLib.Module.evalLinearEquivOfCardEq`, `PaperLib.Module.functionalStep`, `PaperLib.Module.functionalClosure`, `PaperLib.Module.functionalCollisionSet`): for a family `φ : I → Module.Dual K V` in `K`-linear general position on a finite-dimensional `K`-vector space `V`, every `(Module.finrank K V)`-element subset `J` induces a `K`-linear evaluation equivalence `V ≃ₗ[K] (J → K)`, trivial joint kernel, and unique interpolation. When `I = ℕ` and `1 ≤ Module.finrank K V`, the iterated functional closure fixes `∅`, is closed under `PaperLib.Module.functionalStep`, satisfies `#(functionalClosure K φ Y) ≤ max (#Y) ℵ₀` across independent scalar and vector universes, and bounds the collision index set of any point outside `functionalStep K φ Y` to at most `Module.finrank K V - 1` indices.
3. **Davies's countable hyperplane-section theorem and sharpness**: for `1 ≤ Module.finrank K V` and `φ : ℕ → Module.Dual K V` in `K`-linear general position, every subset `X ⊆ V` admits a countable cover `X = ⋃ m, B m` such that `φ m` is injective on `B m` (equivalently every hyperplane fiber `{x ∈ B m | φ m x = c}` is a subsingleton) (`PaperLib.Module.exists_countable_cover_injOn_of_isInLinearGeneralPosition`), `V` admits simultaneous even-index and odd-index injective-section covers (`PaperLib.Module.exists_even_odd_countable_cover_injOn_of_isInLinearGeneralPosition`), and on `ℝ × ℝ` the constant first-coordinate projection fails general position and admits no such countable injective-section cover (`PaperLib.Module.not_isInLinearGeneralPosition_const_fst`, `PaperLib.Module.not_exists_countable_cover_injOn_const_fst`).

**Main declarations**

- `PaperLib.Module.IsInLinearGeneralPosition`, `PaperLib.Module.isInLinearGeneralPosition_def`, `PaperLib.Module.isInLinearGeneralPosition_iff`
- `PaperLib.Module.IsInLinearGeneralPosition.linearIndependent_of_card_eq`, `PaperLib.Module.IsInLinearGeneralPosition.comp_injective`, `PaperLib.Module.IsInLinearGeneralPosition.smul_of_ne_zero`, `PaperLib.Module.IsInLinearGeneralPosition.map_linearEquiv`, `PaperLib.Module.IsInLinearGeneralPosition.ne_zero`, `PaperLib.Module.IsInLinearGeneralPosition.injective`
- `PaperLib.Module.IsInLinearGeneralPosition.inGeneralPosition`, `PaperLib.Module.isInLinearGeneralPosition_pi_iff_of_exists_injective`, `PaperLib.Module.isInLinearGeneralPosition_pi_iff_of_card_le`, `PaperLib.Module.isInLinearGeneralPosition_pi_iff`, `PaperLib.Module.isInLinearGeneralPosition_vandermondeVec`, `PaperLib.Module.exists_nat_isInLinearGeneralPosition_dual`
- `PaperLib.Module.IsInLinearGeneralPosition.eq_zero_of_forall_apply_eq_zero`, `PaperLib.Module.IsInLinearGeneralPosition.biInf_ker_eq_bot`, `PaperLib.Module.evalLinearEquivOfCardEq`, `PaperLib.Module.evalLinearEquivOfCardEq_apply`, `PaperLib.Module.apply_evalLinearEquivOfCardEq_symm`, `PaperLib.Module.IsInLinearGeneralPosition.existsUnique_eval_eq`, `PaperLib.Module.IsInLinearGeneralPosition.existsUnique_eval_comp_eq`
- `PaperLib.Module.functionalStep`, `PaperLib.Module.functionalClosure`, `PaperLib.Module.functionalCollisionSet`, `PaperLib.Module.functionalStep_empty`, `PaperLib.Module.functionalClosure_empty`, `PaperLib.Module.functionalStep_functionalClosure`, `PaperLib.Module.card_functionalClosure_le`, `PaperLib.Module.finite_functionalCollisionSet_of_notMem`, `PaperLib.Module.ncard_functionalCollisionSet_le`
- `PaperLib.Module.exists_countable_cover_injOn_of_isInLinearGeneralPosition`, `PaperLib.Module.exists_countable_cover_fiber_subsingleton_of_isInLinearGeneralPosition`, `PaperLib.Module.exists_countable_univ_cover_injOn_of_isInLinearGeneralPosition`, `PaperLib.Module.exists_even_odd_countable_cover_injOn_of_isInLinearGeneralPosition`, `PaperLib.Module.not_isInLinearGeneralPosition_const_fst`, `PaperLib.Module.not_exists_countable_cover_injOn_const_fst`

**Literature-linked results**

- *theorem, broader than source* — Davies's countable hyperplane-section theorem (generalized from ℝ^n to any finite-dimensional vector space over a field): given a countable family of linear forms in linear general position, every subset X is covered by countably many sets B_m on each of which φ_m is injective (each hyperplane section is a subsingleton). (4 declarations; Davies 1974)

**Sources**: [Davies 1963](https://doi.org/10.1112/jlms/s1-38.1.433), *Covering the Plane with Denumerably Many Curves*; [Davies 1974](https://doi.org/10.1112/blms/6.2.189), *Covering Space with Denumerably many Curves*; [Komjáth & Totik 2006](https://doi.org/10.1007/0-387-36219-3), *Problems and Theorems in Classical Set Theory*


### Finite-Mesh Set Families and the Erdős–Jackson–Mauldin Decomposition Theorem

`PaperLib.SetTheory.Combinatorics.ErdosJacksonMauldin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/ErdosJacksonMauldin.lean) · 74 public theorems · 9 definitions · 1,365 lines

This module develops the combinatorial theory of degree-bounded (locally finite) indexed set families and finite $r$-tuple intersections across distinct index classes, establishes the cardinal-preserving and directed-continuity properties of the associated $\omega$-iterated $r$-intersection closure operator on $s$-heavy subfamilies, and proves the transfinite covering theorem of Erdős, Jackson, and Mauldin for sets of cardinality at most $\aleph_{\delta + n}$.

**Main declarations**

- `PaperLib.Set.IsDegreeBoundedFamily`, `PaperLib.Set.isDegreeBoundedFamily_def`, `PaperLib.Set.isDegreeBoundedFamily_iff`, `PaperLib.Set.IsDegreeBoundedFamily.one_le`, `PaperLib.Set.IsDegreeBoundedFamily.comp_injective`, `PaperLib.Set.IsDegreeBoundedFamily.preimage_image`, `PaperLib.Set.IsDegreeBoundedFamily.trace`, `PaperLib.Set.isDegreeBoundedFamily_iff_iUnion_of_pairwise_disjoint`, `PaperLib.Set.isDegreeBoundedFamily_iff_iUnion_of_finite`: $s$-degree-bounded indexed hypergraphs, their permanence under injective reindexing and injective preimage traces, and characterizations via $\bigcup_i \mathcal{H}_i$ under pairwise disjointness or finite index sets.
- `PaperLib.Set.IsLocallyFiniteHypergraph`, `PaperLib.Set.isLocallyFiniteHypergraph_def`, `PaperLib.Set.isLocallyFiniteHypergraph_iff`, `PaperLib.Set.IsLocallyFiniteHypergraph.comp_injective`, `PaperLib.Set.IsLocallyFiniteHypergraph.preimage_image`, `PaperLib.Set.IsLocallyFiniteHypergraph.trace`: locally finite indexed hypergraphs (existence of some degree bound $s \ge 1$).
- `PaperLib.Set.HasFiniteTupleIntersections`, `PaperLib.Set.hasFiniteTupleIntersections_def`, `PaperLib.Set.hasFiniteTupleIntersections_iff`, `PaperLib.Set.HasFiniteTupleIntersections.comp_injective`, `PaperLib.Set.HasFiniteTupleIntersections.mono`, `PaperLib.Set.HasFiniteTupleIntersections.preimage_image`, `PaperLib.Set.HasFiniteTupleIntersections.trace`: finiteness of all $r$-fold intersections across $r$ distinct index classes.
- `PaperLib.Set.HasMesh`, `PaperLib.Set.hasMesh_def`, `PaperLib.Set.hasMesh_iff`, `PaperLib.Set.HasMesh.two_le`, `PaperLib.Set.HasMesh.hasFiniteTupleIntersections`, `PaperLib.Set.HasMesh.exists_infinite_iInter`, `PaperLib.Set.HasMesh.eq_of_hasMesh`, `PaperLib.Set.hasMesh_two_iff`: exact mesh $r \ge 2$ of an indexed set family and uniqueness of the mesh invariant.
- `PaperLib.Set.heavySubfamily`, `PaperLib.Set.tupleInterStep`, `PaperLib.Set.tupleInterClosure`, `PaperLib.Set.heavyIndexSet`: $s$-heavy subfamilies $\mathcal{G}_i(Y)$, one-step $r$-intersection closure $\mathrm{cl}(Y)$, $\omega$-closure $\mathrm{cl}^\omega(Y)$, and heavy index sets $B_Y(x)$, together with infinite cardinal bounds (`PaperLib.Set.mk_heavySubfamily_le`, `PaperLib.Set.mk_tupleInterStep_le`, `PaperLib.Set.mk_tupleInterClosure_le`), closure axioms (`PaperLib.Set.subset_tupleInterClosure`, `PaperLib.Set.tupleInterClosure_mono`, `PaperLib.Set.tupleInterStep_tupleInterClosure_eq`), directed-union and limit-ordinal continuity (`PaperLib.Set.tupleInterStep_iUnion_eq_of_directed`, `PaperLib.Set.tupleInterClosure_empty_eq`, `PaperLib.Set.tupleInterClosure_image_Iio_eq_biUnion_of_isSuccLimit`), and the heavy-index bound `Nat.card (PaperLib.Set.heavyIndexSet s ℋ Y x) ≤ r - 1` outside $\mathrm{cl}(Y)$ (`PaperLib.Set.natCard_heavyIndexSet_le_sub_one`, `PaperLib.Set.mk_heavyIndexSet_le_sub_one`).
- `PaperLib.Set.exists_cover_card_inter_lt_aleph_of_hasFiniteTupleIntersections`, `PaperLib.Set.exists_cover_card_inter_lt_aleph_of_hasMesh`: the Erdős–Jackson–Mauldin decomposition theorem covering any set $X$ with $\#X \le \aleph_{\delta + n}$ by $(n + 1)(r - 1) + 1$ pieces whose intersections with every member of the corresponding family have cardinality strictly below $\aleph_\delta$.
- `PaperLib.Set.prodLineFamily`, `PaperLib.Set.isDegreeBoundedFamily_one_prodLineFamily`, `PaperLib.Set.hasMesh_two_prodLineFamily`, `PaperLib.Set.not_hasFiniteTupleIntersections_one_prodLineFamily`, `PaperLib.Set.exists_finite_fiber_cover_nat_prod`: unconditional benchmark witness under standard Lean axioms of mesh $2$ and $1$-degree-boundedness formed by vertical and horizontal fibers on product spaces and $\mathbb{N} \times \mathbb{N}$.

**Literature-linked results**

- *theorem, close match* — The Erdős–Jackson–Mauldin Decomposition Theorem: if #X ≤ ℵ_{δ + n} and ℋ is a locally finite family of (n + 1)(r - 1) + 1 classes of subsets with finite r-intersections (mesh r), then X is covered by pieces A_i meeting every H ∈ ℋ_i in fewer than ℵ_δ points. (2 declarations; Erdős, Jackson & Mauldin 1997)

**Sources**: [Erdős, Jackson & Mauldin 1994](https://openalex.org/W842721834), *On partitions of lines and space*; [Erdős, Jackson & Mauldin 1997](https://openalex.org/W321930170), *On infinite partitions of lines and space*; [Komjáth & Totik 2006](https://doi.org/10.1007/0-387-36219-3), *Problems and Theorems in Classical Set Theory*


### Erdős–Rado Partition Calculus and Sierpiński's Continuum Counterexample

`PaperLib.SetTheory.Combinatorics.ErdosRadoPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/ErdosRadoPartition.lean) · 4 public theorems · 0 definitions · 287 lines

This module develops cardinal partition relations on the canonical carrier `Cardinal.CardPartitionArrow` (and finite-color `Cardinal.PartitionArrow`), proving the regular-cardinal pigeonhole principle $\theta \to (\theta)^1_\kappa$ for arbitrary regular $\theta > \kappa$, the Erdős–Rado partition theorem $(2^\kappa)^+ \to (\kappa^+)^2_\kappa$ for every infinite cardinal $\kappa \ge \aleph_0$, and Sierpiński's negative partition relation $2^{\aleph_0} \not\to (\aleph_1)^2_2$ via lexicographic versus well-order comparison. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.SetTheory.Combinatorics.cardinalPartitionArrow_pigeonhole`: regular-cardinal pigeonhole relation $\theta \to (\theta)^1_\kappa$ for any regular cardinal $\theta$ and $\kappa < \theta$.
- `PaperLib.SetTheory.Combinatorics.erdosRado_succExp_partitionRelation`: for every infinite cardinal $\kappa \ge \aleph_0$, $(2^\kappa)^+ \to (\kappa^+)^2_\kappa$.
- `PaperLib.SetTheory.Combinatorics.sierpinski_not_partitionRelation_continuum` and `PaperLib.SetTheory.Combinatorics.sierpinski_not_partitionArrow_continuum`: Sierpiński's negative partition relation $2^{\aleph_0} \not\to (\aleph_1)^2_2$ in both `Cardinal.CardPartitionArrow` and finite-color `Cardinal.PartitionArrow` form.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Set Mappings, Rational Aronszajn Trees, and Minimal Walks on $\omega_1$

`PaperLib.SetTheory.Combinatorics.HajnalAronszajnWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/HajnalAronszajnWalk.lean) · 40 public theorems · 17 definitions · 1,499 lines

Flags: 2 formalization caveats

Universe-polymorphic development under standard Lean axioms of:

1. **Lázár & Fodor–Hajnal Free-Set Theorem** (`namespace PaperLib.Set`, extending `Set.IsFreeFor`): `PaperLib.Set.lazar_isFreeFor_finite`, `PaperLib.Set.erdosHajnal_listColoring`, `PaperLib.Set.hajnal_isFreeFor` (both regular and singular cardinals), and sharpness `PaperLib.Set.not_exists_isFreeFor_card_two_Iio`.
2. **Rational Aronszajn Tree on $\omega_1$** (`namespace PaperLib.Order`, extending `Order.EndExtensionTree`): `PaperLib.Order.aronszajnRatSubtree`, root/successor membership (`PaperLib.Order.empty_mem_aronszajnRatSubtree`, `PaperLib.Order.snoc_mem_aronszajnRatSubtree`), `PaperLib.Order.isAronszajnTree_aronszajnRatSubtree`, and `PaperLib.Order.exists_injective_rat_aronszajnTree`.
3. **Todorčević Minimal Walks & `ρ₂` Oscillation on $\omega_1$** (`namespace PaperLib.SetTheory.MinimalWalk`): `IsLadderSystem`, `exists_ladderSystem_omega1`, `walkStep`, `walkTrace`, `walkRho2`, `walkRho2_add_of_mem_walkTrace`, `exists_threshold_walkRho2_add`, and `exists_pair_walkRho2_ge_of_uncountable`.

**Public declarations** (extracted from source; the module docstring lists none)

`isFreeFor_empty`, `isFreeFor_singleton_iff`, `isFreeFor_equiv_iff`, `lazar_isFreeFor_finite`, `erdosHajnal_listColoring`, `hajnal_isFreeFor`, `not_exists_isFreeFor_card_two_Iio`, `aronszajnRatSubtree`, `empty_mem_aronszajnRatSubtree`, `snoc_mem_aronszajnRatSubtree`, `strictMono_aronszajnRatSubtree`, `injective_aronszajnRatSubtree`, `bddAbove_aronszajnRatSubtree`, `restrict_mem_aronszajnRatSubtree`, `exists_extend_aronszajnRatSubtree`, `isAronszajnTree_aronszajnRatSubtree`, `exists_injective_rat_aronszajnTree`, `IsLadderSystem`, `isLadderSystem_def`, `isLadderSystem_iff`, `IsLadderSystem.eq_empty_of_isMin`, `exists_ladderSystem_omega1`, `walkStep`, `walkTrace`, `walkRho2`, `walkStep_mem`, `le_walkStep`, `walkStep_lt`, `walkStep_le_of_mem`, `walkTrace_of_lt`, `walkTrace_of_not_lt`, `walkRho2_of_lt`, `walkRho2_of_not_lt`, `walkTrace_self`, `walkRho2_self`, `walkTrace_length_eq_walkRho2_succ`, `walkTrace_ne_nil`, `walkTrace_head`, `walkRho2_eq_zero_iff`, `walkTrace_getLast` …

**Literature-linked results**

- *theorem, exact match* — Lázár's (1936) free-set theorem for set mappings with bounded finite image sizes. (1 declaration; Lázár 1936)
- *theorem, close match* — Erdős–Hajnal transfinite coloring / list-coloring step for set mappings on well-ordered sets. (1 declaration; Erdős & Hajnal 1966)
- *theorem, exact match* — Hajnal's (1961) general free-set theorem for arbitrary infinite cardinals κ > μ, plus sharpness via initial-segment mappings. (2 declarations; Hajnal 1961)
- *theorem, exact match* — Aronszajn–Specker construction of an ω₁-Aronszajn tree of bounded strictly increasing rational sequences. (3 declarations; Specker 1949)
- *theorem, exact match* — Todorčević's (1987) minimal-walk additivity along traces and unboundedness of ρ₂(α, β) on every uncountable subset of ω₁. (5 declarations; Todorčević 1987)

**Sources**: [Erdős, Hajnal, Máté & Rado 1984](https://doi.org/10.1016/s0049-237x(08)x7083-1), *Combinatorial Set Theory: Partition Relations for Cardinals*; [Todorčević 2007](https://doi.org/10.1007/978-3-7643-8529-3), *Walks on Ordinals and Their Characteristics*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Lázár 1936](https://openalex.org/W7005260970), *On a problem in the theory of aggregates*; [Erdős & Hajnal 1966](https://doi.org/10.1007/bf02020444), *On chromatic number of graphs and set-systems*; [Hajnal 1961](https://doi.org/10.4064/fm-50-2-123-128), *Proof of a conjecture of S. Ruziewicz*; [Specker 1949](https://doi.org/10.4064/cm-2-1-9-12), *Sur un problème de Sikorski*; [Todorčević 1987](https://doi.org/10.1007/bf02392561), *Partitioning pairs of countable ordinals*


### Shanin's $\Delta$-System Lemma, Topological Product Chain Conditions, and Cohen Forcing

`PaperLib.SetTheory.Combinatorics.ShaninDeltaSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/ShaninDeltaSystem.lean) · 40 public theorems · 6 definitions · 1,356 lines

This module develops the theory of $\Delta$-systems (sunflowers), Shanin's uncountable and general regular-cardinal $\Delta$-system lemmas, topological chain conditions (`ccc` via `TopologicalSpace.HasSuslinProperty` and precaliber $\aleph_1$) for arbitrary topological products and Cohen forcing posets. All results are proved under standard Lean axioms.

**Main declarations**

- **$\Delta$-Systems and Basic API**:
- `PaperLib.SetTheory.DeltaSystem.IsDeltaSystem` and `PaperLib.SetTheory.DeltaSystem.IsDeltaSystemFamily`: pairwise constant-intersection families of sets, with `isDeltaSystem_def`, `isDeltaSystem_iff`, `IsDeltaSystem.mono`, `IsDeltaSystem.pairwise_disjoint_sdiff`, `IsDeltaSystem.root_subset_of_nontrivial`, `isDeltaSystem_image_equiv`, `isDeltaSystem_iff_isSunflowerWithCore`, and concrete positive and negative witnesses.
- **Shanin's $\Delta$-System Lemmas**:
- `PaperLib.SetTheory.DeltaSystem.shanin_deltaSystem_alephOne` and `PaperLib.SetTheory.DeltaSystem.shanin_deltaSystem_finite_uncountable`: every uncountable family of finite sets contains an $\aleph_1$-sized $\Delta$-system with finite root.
- `PaperLib.SetTheory.DeltaSystem.shanin_erdosRado_deltaSystemLemma`: for any regular cardinal $\theta$, cardinal $\kappa < \theta$ satisfying $\forall \alpha < \theta,\, \alpha^{<\kappa} < \theta$, and family $\mathcal{F}$ of cardinality $\ge \theta$ whose members satisfy $\#A < \kappa$, there exist $\mathcal{G} \subseteq \mathcal{F}$ and $R$ with $\#\mathcal{G} = \theta$, $\#R < \kappa$, and `IsDeltaSystem 𝒢 R`.
- `PaperLib.SetTheory.DeltaSystem.shanin_erdosRado_deltaSystem_succ`: successor-cardinal specialization for $\theta = (\lambda^{<\kappa})^+$ when $\kappa$ is regular, with sharpness witness at $\theta = \aleph_1$.
- **Topological Chain Conditions, Product Spaces, and Cohen Forcing**:
- `PaperLib.SetTheory.DeltaSystem.HasPrecaliberAlephOne`: precaliber $\aleph_1$ on topological spaces, with implications from separability and from precaliber $\aleph_1$ to canonical `TopologicalSpace.HasSuslinProperty` (`ccc`).
- `PaperLib.SetTheory.DeltaSystem.hasPrecaliberAlephOne_pi_of_deltaSystem` and `PaperLib.SetTheory.DeltaSystem.ccc_arbitraryProduct_of_deltaSystem`: preservation of precaliber $\aleph_1$ and `TopologicalSpace.HasSuslinProperty` under arbitrary topological products (and compact separable products), plus discrete uncountable counterexamples.
- `PaperLib.SetTheory.DeltaSystem.cohenForcing_knaster` and `PaperLib.SetTheory.DeltaSystem.cohenForcing_ccc`: Knaster property and countable chain condition for Cohen forcing `Order.FinPartialFun I J` with countable `J`.

**Literature-linked results**

- *theorem, exact match* — Shanin's (1946) and Erdős–Rado's (1960) Δ-system lemmas for families of finite sets of size ℵ₁ and regular/successor cardinals. (5 declarations; Erdős & Rado 1960)
- *theorem, exact match* — Marczewski's theorem / precaliber ℵ₁ and ccc for arbitrary products of separable spaces via Δ-systems, and Knaster/ccc property of Cohen forcing. (8 declarations; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Engelking 1989, *General Topology*; [Erdős & Rado 1960](https://doi.org/10.1112/jlms/s1-35.1.85), *Intersection Theorems for Systems of Sets*


### Sierpiński–Kuratowski Rectangular Grid Decompositions and Two-Way Mesh Characterizations

`PaperLib.SetTheory.Combinatorics.SierpinskiGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/SierpinskiGrid.lean) · 26 public theorems · 1 definitions · 766 lines

This module formalizes the Sierpiński–Kuratowski rectangular product decomposition theorem for infinite aleph cardinals `ℵ_δ`, Kuratowski's `(n + 2)`-dimensional coordinate-box bound, and the two-way Erdős–Jackson–Mauldin mesh characterization of `#X ≤ ℵ_{δ + n}`, with concrete instantiations on `ℕ × ℕ`, `ℝ × ℝ`, `Fin (n + 2) → ℝ`, and `Fin 3 → ℝ`:

1. **Rectangular product bounds and square equivalences (`PaperLib.Set`)**: covering `α × β` (`ℵ_δ ≤ #α`) by `A₁ ∪ A₂` with vertical fibers in `A₁` and horizontal fibers in `A₂` of size `< ℵ_δ` forces `#β ≤ ℵ_δ` (`PaperLib.Set.card_le_aleph_of_prod_cover_lt_aleph`, subset forms `PaperLib.Set.card_le_aleph_of_prod_subset_cover_inter_lt_aleph`, `PaperLib.Set.card_le_aleph_of_prod_subset_cover_lt_aleph`, and `PaperLib.Set.exists_mem_prod_notMem_union_of_aleph_lt`). Combined with `PaperLib.Set.exists_prod_cover_lt_aleph_of_card_le_aleph`, this yields `PaperLib.Set.card_le_aleph_iff_exists_prod_cover_lt_aleph` and `PaperLib.Set.card_eq_aleph_iff_exists_prod_cover_lt_aleph`.
2. **Concrete `ℕ × ℕ` and `ℝ × ℝ` decompositions (`PaperLib.Set`, `PaperLib.Cardinal`)**: explicit finite-fiber diagonal partition on `ℕ × ℕ` (`PaperLib.Set.prod_nat_partition_finite_fibers`), single-piece impossibility (`PaperLib.Set.not_forall_finite_verticalFiber_univ_nat`, `PaperLib.Set.not_forall_finite_horizontalFiber_univ_nat`), Sierpiński's `CH` equivalence on `ℝ × ℝ` (`PaperLib.Cardinal.continuumHypothesis_iff_exists_prod_real_countable_fibers`, `PaperLib.Cardinal.ContinuumHypothesis.exists_disjoint_prod_real_countable_fibers`), and impossibility of two-piece finite-fiber covers (`PaperLib.Set.not_exists_prod_cover_finite_fibers`, `PaperLib.Set.not_exists_prod_real_finite_fibers`).
3. **Kuratowski coordinate-box bound and two-way mesh characterizations (`PaperLib.Set`, `PaperLib.Cardinal`)**: `PaperLib.Set.kuratowskiLineFamily X m` on `Fin m → X` is `1`-degree-bounded, locally finite, of mesh `2`, and pairwise disjoint under `[Nontrivial X]`. Induction on `n` yields Kuratowski's box bound `PaperLib.Set.card_le_aleph_add_of_pi_cover_lt_aleph`, the coordinate-line equivalence `PaperLib.Set.card_le_aleph_add_iff_exists_pi_cover_lt_aleph`, the two-way Erdős–Jackson–Mauldin characterizations `PaperLib.Set.card_le_aleph_add_iff_forall_hasMesh_exists_cover` and `PaperLib.Set.card_le_aleph_add_iff_forall_hasMesh_exists_cover_of_isLocallyFiniteHypergraph`, and the Euclidean corollaries `PaperLib.Cardinal.continuum_le_aleph_iff_exists_pi_real_finite_fibers` and `PaperLib.Cardinal.continuumHypothesis_iff_exists_fin_three_real_finite_fibers`.

**Main definitions**

- `PaperLib.Set.kuratowskiLineFamily`, `PaperLib.Set.kuratowskiLineFamily_def`, `PaperLib.Set.kuratowskiLineFamily_apply`.

**Main results**

- `PaperLib.Set.card_le_aleph_of_prod_cover_lt_aleph`, `PaperLib.Set.card_le_aleph_of_prod_subset_cover_inter_lt_aleph`, `PaperLib.Set.card_le_aleph_of_prod_subset_cover_lt_aleph`, `PaperLib.Set.exists_mem_prod_notMem_union_of_aleph_lt`, `PaperLib.Set.exists_prod_cover_lt_aleph_of_card_le_aleph`, `PaperLib.Set.card_le_aleph_iff_exists_prod_cover_lt_aleph`, `PaperLib.Set.card_eq_aleph_iff_exists_prod_cover_lt_aleph`.
- `PaperLib.Set.prod_nat_partition_finite_fibers`, `PaperLib.Set.not_forall_finite_verticalFiber_univ_nat`, `PaperLib.Set.not_forall_finite_horizontalFiber_univ_nat`, `PaperLib.Cardinal.continuumHypothesis_iff_exists_prod_real_countable_fibers`, `PaperLib.Cardinal.ContinuumHypothesis.exists_disjoint_prod_real_countable_fibers`, `PaperLib.Set.not_exists_prod_cover_finite_fibers`, `PaperLib.Set.not_exists_prod_real_finite_fibers`.
- `PaperLib.Set.isDegreeBoundedFamily_one_kuratowskiLineFamily`, `PaperLib.Set.isLocallyFiniteHypergraph_kuratowskiLineFamily`, `PaperLib.Set.hasMesh_two_kuratowskiLineFamily`, `PaperLib.Set.pairwise_disjoint_kuratowskiLineFamily`.
- `PaperLib.Set.card_le_aleph_add_of_pi_cover_lt_aleph`, `PaperLib.Set.card_le_aleph_add_iff_exists_pi_cover_lt_aleph`, `PaperLib.Set.card_le_aleph_add_iff_forall_hasMesh_exists_cover`, `PaperLib.Set.card_le_aleph_add_iff_forall_hasMesh_exists_cover_of_isLocallyFiniteHypergraph`, `PaperLib.Cardinal.continuum_le_aleph_iff_exists_pi_real_finite_fibers`, `PaperLib.Cardinal.continuumHypothesis_iff_exists_fin_three_real_finite_fibers`.

**Literature-linked results**

- *theorem, close match* — Sierpiński's planar (1919) and 3-dimensional (1951) characterizations of the Continuum Hypothesis: 2^{ℵ_0} = ℵ_1 iff ℝ^2 is covered by 2 sets with countable vertical/horizontal sections, and iff ℝ^3 is covered by 3 sets with finite coordinate-line sections. (3 declarations; Sierpiński 1951)
- *theorem, broader than source* — Kuratowski's (n + 2)-dimensional coordinate-line characterization of 2^{ℵ_0} ≤ ℵ_n (and more generally #X ≤ ℵ_{δ + n} for arbitrary aleph ℵ_δ). (3 declarations; Kuratowski 1951)
- *theorem, close match* — Two-way Erdős–Jackson–Mauldin mesh characterization: #X ≤ ℵ_{δ + n} holds if and only if every locally finite mesh-r family on X admits a cover with &lt; ℵ_δ intersections. (2 declarations; Erdős, Jackson & Mauldin 1997)
- *theorem, close match* — Sierpiński–Kuratowski rectangular product equivalence: for ℵ_δ ≤ #X, #X ≤ ℵ_δ iff X × X is covered by two sets with vertical/horizontal fibers of size &lt; ℵ_δ. (4 declarations; Komjáth & Totik 2006)

**Sources**: [Komjáth & Totik 2006](https://doi.org/10.1007/0-387-36219-3), *Problems and Theorems in Classical Set Theory*; [Sierpiński 1951](https://doi.org/10.4064/fm-38-1-1-13), *Sur quelques propositions concernant la puissance du continu*; [Kuratowski 1951](https://doi.org/10.4064/fm-38-1-14-17), *Sur une caractérisation des alephs*; [Erdős, Jackson & Mauldin 1997](https://openalex.org/W321930170), *On infinite partitions of lines and space*


### The Euclidean Simplex Spray Conjecture and Dimension Descent

`PaperLib.SetTheory.Combinatorics.SimplexSpray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/SimplexSpray.lean) · 12 public theorems · 3 definitions · 315 lines

Flags: states conjecture(s)

A *spray* in $\mathbb{R}^d$ centered at $c \in \mathbb{R}^d$ is a subset $X \subseteq \mathbb{R}^d$ whose intersection with every sphere $\{x \in \mathbb{R}^d \mid \|x - c\| = r\}$ is finite. J. H. Schmerl proved in ZFC that $\mathbb{R}^2$ is covered by three sprays centered at any three non-collinear points, whereas in dimensions $d \ge 3$ it remains open in ZFC whether $\mathbb{R}^d$ is always covered by $d + 1$ sprays centered at the vertices of any non-degenerate $d$-simplex.

**Main definitions**

- `PaperLib.EuclideanSpace.SimplexSprayConjectureAt`, `PaperLib.EuclideanSpace.simplexSprayConjectureAt_def`, `PaperLib.EuclideanSpace.simplexSprayConjectureAt_iff`.
- `PaperLib.EuclideanSpace.SimplexSprayConjecture`, `PaperLib.EuclideanSpace.simplexSprayConjecture_def`, `PaperLib.EuclideanSpace.simplexSprayConjecture_iff`.

**Main results**

- `PaperLib.EuclideanSpace.simplexSprayConjectureAt_zero`, `PaperLib.EuclideanSpace.simplexSprayConjectureAt_one`, `PaperLib.EuclideanSpace.SimplexSprayConjectureAt.of_succ`, `PaperLib.EuclideanSpace.SimplexSprayConjectureAt.of_le`, `PaperLib.EuclideanSpace.SimplexSprayConjecture.simplexSprayConjectureAt_two`, `PaperLib.EuclideanSpace.SimplexSprayConjecture.simplexSprayConjectureAt`.
- `PaperLib.EuclideanSpace.not_exists_single_spray_cover_fin_two`, `PaperLib.EuclideanSpace.not_exists_constant_spray_cover_fin_two`.

**Literature-linked results**

- *conjecture, close match* — The Euclidean Simplex Spray Conjecture (for d ≥ 3): whether ℝ^d is always covered by d + 1 sprays centered at the vertices of any non-degenerate d-simplex. (2 declarations; Andretta & Izmestiev 2024)

**Sources**: [Komjáth & Totik 2006](https://doi.org/10.1007/0-387-36219-3), *Problems and Theorems in Classical Set Theory*; [Schmerl 2003](https://doi.org/10.4064/fm177-3-2), *How many clouds cover the plane?*; [Schmerl 2010](https://doi.org/10.4064/fm208-3-3), *Covering the plane with sprays*; [Andretta & Izmestiev 2024](https://doi.org/10.34726/8059), *How many sprays cover the space?*


### Special Aronszajn Trees, Todorčević's Minimal Walks, and Sierpiński's Coloring on $\omega_1$

`PaperLib.SetTheory.Combinatorics.SpecialAronszajnTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/SpecialAronszajnTree.lean) · 49 public theorems · 23 definitions · 1,392 lines

Flags: 3 formalization caveats

Develops (under standard Lean axioms) the classical theory of special Aronszajn trees, Todorčević's method of minimal walks along a ladder system (`PaperLib.SetTheory.MinimalWalk.IsLadderSystem`) on $\omega_1$, the comparison hierarchy among special Aronszajn, Suslin, and Kurepa trees, and Sierpiński's explicit non-Ramsey coloring witnessing $\omega_1 \not\to (\omega_1)^2_2$:

1. **Special trees and Aronszajn's rational construction**: `IsSpecialTree`, `IsSpecialAronszajnTree`, rational embedding characterization, non-Suslinity, the concrete bounded rational sequence tree `aronszajnRatSubtree`, `aronszajn_existsSpecialOmega1Tree_inZFC`, and `not_hasTreeProperty_aleph_one`.
2. **Todorčević minimal walks on $\omega_1$**: building on `PaperLib.SetTheory.MinimalWalk.IsLadderSystem`, `walkStep`, and `walkRho2`, defines the endpoint-free walk `minimalWalk`, `stepWeight`, `rhoZero`, `rhoOne`, prefix factorization, finite-to-one and mod-finite coherence (`todorcevicMinimalWalk_rhoZero_coherence`), and the minimal-walk Aronszajn tree `minimalWalkTree`.
3. **Tree hierarchy comparisons**: `kurepaSuslin_treeHierarchy_comparisons`.
4. **Sierpiński's coloring**: `sierpinskiColoring`, countable monochromatic sets, and `sierpinskiColoring_omega1_nonRamsey`.

**Public declarations** (extracted from source; the module docstring lists none)

`Omega1`, `IsSpecialTree`, `isSpecialTree_def`, `IsSpecialAronszajnTree`, `isSpecialAronszajnTree_def`, `isSpecialTree_iff`, `isSpecialTree_iff_exists_nat_ne_of_lt`, `isSpecialTree_of_strictMono_rat`, `IsSpecialTree.countable_of_isTreeChain`, `isSpecialTree_iff_exists_strictMono_rat`, `isSpecialAronszajnTree_iff`, `IsSpecialAronszajnTree.isAronszajnTree`, `IsSpecialAronszajnTree.isSpecialTree`, `IsSpecialAronszajnTree.isOmega1Tree`, `IsSpecialAronszajnTree.isSetTheoreticTree`, `IsSpecialAronszajnTree.not_isSuslinTree`, `aronszajnRatSubtree`, `restrict_mem_aronszajnRatSubtree`, `exists_extend_aronszajnRatSubtree`, `aronszajnRatSubtreeLast`, `strictMono_aronszajnRatSubtreeLast`, `isSpecialTree_aronszajnRatSubtree`, `isSpecialAronszajnTree_aronszajnRatSubtree`, `aronszajn_existsSpecialOmega1Tree_inZFC`, `not_hasTreeProperty_aleph_one`, `walkStep_eq_of_lt_inter`, `minimalWalk`, `minimalWalk_of_le`, `minimalWalk_of_lt`, `mem_minimalWalk_bounds`, `length_minimalWalk_eq_walkRho2`, `stepWeight`, `stepWeight_def`, `rhoZero`, `rhoZero_def`, `rhoZero_of_le`, `rhoZero_of_lt`, `rhoOne`, `rhoOne_def`, `rhoOne_of_le` …

**Literature-linked results**

- *theorem, exact match* — Aronszajn–Specker ZFC construction of a special ω₁-Aronszajn tree of strictly increasing rational sequences, showing ℵ₁ fails the tree property (Kurepa 1935; Specker 1949). (7 declarations; Specker 1949)
- *theorem, exact match* — Prefix factorization, finite-to-one property and coherence of ρ₀ and ρ₁, and proof that T(ρ₀) is an ω₁-Aronszajn tree (Todorčević 1987, 2007). (8 declarations; Todorčević 2007)
- *theorem, close match* — Structural comparisons between special Aronszajn, Suslin, and Kurepa ω₁-trees. (4 declarations; Kurepa 1935)
- *theorem, exact match* — Sierpiński's (1933) explicit 2-coloring of [ω₁]² comparing the well-order and a real embedding, proving ℵ₁ ↛ (ℵ₁)²₂. (4 declarations; Erdős, Hajnal, Máté & Rado 1984)

**Sources**: [Todorčević 2007](https://doi.org/10.1007/978-3-7643-8529-3), *Walks on Ordinals and Their Characteristics*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Specker 1949](https://doi.org/10.4064/cm-2-1-9-12), *Sur un problème de Sikorski*; [Todorčević 1987](https://doi.org/10.1007/bf02392561), *Partitioning pairs of countable ordinals*; [Kurepa 1935](https://openalex.org/W2460367270), *Ensembles ordonnés et ramifiés*; [Erdős, Hajnal, Máté & Rado 1984](https://doi.org/10.1016/s0049-237x(08)x7083-1), *Combinatorial Set Theory: Partition Relations for Cardinals*


### Mahlo Cardinals, Relativized Mahlo Cardinals, and Devlin's Square Criterion

`PaperLib.SetTheory.Combinatorics.SquarePrinciple.Mahlo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/SquarePrinciple/Mahlo.lean) · 59 public theorems · 9 definitions · 1,499 lines

This module develops the theory (under standard Lean axioms) of ambient weakly Mahlo and Mahlo cardinals, relativized inner-model weakly Mahlo and Mahlo cardinals inside classes `M : ZFClass.{u}`, and Devlin's fine-structural theorem deducing that $\kappa^+$ is Mahlo in Gödel's constructible universe $L$ whenever Jensen's square principle $\Box_\kappa$ fails:

1. **Regular initial ordinals, weakly Mahlo cardinals, and Mahlo cardinals**: `PaperLib.Ordinal.IsRegularInitial`, `PaperLib.Cardinal.IsWeaklyMahlo`, and `PaperLib.Cardinal.IsMahlo`, establishing that every weakly Mahlo cardinal is a limit cardinal, every Mahlo cardinal is strongly inaccessible and a stationary limit of strongly inaccessible cardinals, and refuting `IsWeaklyMahlo` and `IsMahlo` on `0`, finite cardinals, `ℵ₀`, successor cardinals `Order.succ μ`, `ℵ₁`, and singular cardinals. (Existence of a weakly Mahlo or Mahlo cardinal is a large-cardinal hypothesis strictly stronger in consistency strength than $\mathrm{ZFC}$, so no unconditional positive witness for `IsWeaklyMahlo` or `IsMahlo` is provable in $\mathrm{ZFC}$, while unconditional positive and negative witnesses are proved for `PaperLib.Ordinal.IsRegularInitial`.)
2. **Relativized inner-model weakly Mahlo and Mahlo cardinals (`PaperLib.ZFClass.IsInnerModelWeaklyMahlo`, `PaperLib.ZFClass.IsInnerModelMahlo`)**: exact bridges to `Set.univ` (`isInnerModelWeaklyMahlo_univ_iff`, `isInnerModelMahlo_univ_iff`), downward absoluteness of weakly Mahlo cardinals to inner models (`IsInnerModelWeaklyMahlo.of_subset`), automatic upgrade from weakly Mahlo to Mahlo under `M.SatisfiesGCH` (`IsInnerModelWeaklyMahlo.isInnerModelMahlo_of_satisfiesGCH`), and equivalence in $L$ (`isInnerModelMahlo_constructibleClass_iff_isInnerModelWeaklyMahlo`).
3. **Bounded coherent small clubs and Devlin's theorem**:
- `PaperLib.Cardinal.exists_coherent_clubs_le`: every ordinal `δ < (Order.succ κ).ord` (`ℵ₀ ≤ κ`) carries a coherent system of clubs of order type `≤ κ.ord` on all limit ordinals `γ ≤ δ`.
- `PaperLib.ZFSet.not_isInnerModelWeaklyMahlo_constructibleClass_imp_hasSquare` and its contrapositives `PaperLib.ZFSet.isInnerModelWeaklyMahlo_constructibleClass_of_not_hasSquare`, `PaperLib.ZFSet.isInnerModelMahlo_constructibleClass_of_not_hasSquare`, and `PaperLib.ZFSet.isInnerModelMahlo_constructibleClass_aleph_two_of_not_hasSquare_aleph_one`: for every infinite cardinal `κ`, if $\Box_\kappa$ fails in $V$, then $(\kappa^+)^V$ is Mahlo in $L$ (in particular, $\neg \Box_{\aleph_1} \implies \omega_2^V$ is Mahlo in $L$).

**Main declarations**

- `PaperLib.Ordinal.IsRegularInitial`, `PaperLib.Ordinal.isRegularInitial_ord_iff`, `PaperLib.Ordinal.isRegularInitial_omega0`, `PaperLib.Ordinal.isRegularInitial_omega_add_one`, `PaperLib.Ordinal.not_isRegularInitial_zero`, `PaperLib.Ordinal.not_isRegularInitial_add_one`.
- `PaperLib.Cardinal.IsWeaklyMahlo`, `PaperLib.Cardinal.IsWeaklyMahlo.isSuccLimit`, `PaperLib.Cardinal.not_isWeaklyMahlo_zero`, `PaperLib.Cardinal.not_isWeaklyMahlo_natCast`, `PaperLib.Cardinal.not_isWeaklyMahlo_aleph0`, `PaperLib.Cardinal.not_isWeaklyMahlo_succ`, `PaperLib.Cardinal.not_isWeaklyMahlo_aleph_one`, `PaperLib.Cardinal.not_isWeaklyMahlo_of_isSingular`.
- `PaperLib.Cardinal.IsMahlo`, `PaperLib.Cardinal.IsMahlo.isInaccessible`, `PaperLib.Cardinal.IsMahlo.isStationary_isInaccessible`, `PaperLib.Cardinal.not_isMahlo_zero`, `PaperLib.Cardinal.not_isMahlo_natCast`, `PaperLib.Cardinal.not_isMahlo_aleph0`, `PaperLib.Cardinal.not_isMahlo_succ`, `PaperLib.Cardinal.not_isMahlo_aleph_one`, `PaperLib.Cardinal.not_isMahlo_of_isSingular`.
- `PaperLib.ZFClass.isInnerModelRegularCardinal_of_subset`, `PaperLib.ZFClass.isInnerModelRegularCardinal_ord_of_isRegular`, `PaperLib.ZFClass.IsInnerModelWeaklyMahlo`, `PaperLib.ZFClass.isInnerModelWeaklyMahlo_univ_iff`, `PaperLib.ZFClass.IsInnerModelWeaklyMahlo.of_subset`, `PaperLib.ZFClass.IsInnerModelWeaklyMahlo.innerModelOrdSucc_lt`, `PaperLib.ZFClass.not_isInnerModelWeaklyMahlo_zero`, `PaperLib.ZFClass.not_isInnerModelWeaklyMahlo_omega0`, `PaperLib.ZFClass.not_isInnerModelWeaklyMahlo_innerModelOrdSucc`, `PaperLib.ZFClass.IsInnerModelMahlo`, `PaperLib.ZFClass.isInnerModelMahlo_univ_iff`, `PaperLib.ZFClass.IsInnerModelWeaklyMahlo.isInnerModelMahlo_of_satisfiesGCH`, `PaperLib.ZFClass.isInnerModelMahlo_iff_isInnerModelWeaklyMahlo_of_satisfiesGCH`, `PaperLib.ZFClass.isInnerModelMahlo_constructibleClass_iff_isInnerModelWeaklyMahlo`, `PaperLib.Cardinal.IsWeaklyMahlo.isInnerModelMahlo_constructibleClass`, `PaperLib.ZFClass.not_isInnerModelMahlo_zero`, `PaperLib.ZFClass.not_isInnerModelMahlo_omega0`, `PaperLib.ZFClass.not_isInnerModelMahlo_innerModelOrdSucc`.
- `PaperLib.Cardinal.exists_coherent_clubs_le`, `PaperLib.ZFSet.not_isInnerModelWeaklyMahlo_constructibleClass_imp_hasSquare`, `PaperLib.ZFSet.isInnerModelWeaklyMahlo_constructibleClass_of_not_hasSquare`, `PaperLib.ZFSet.isInnerModelMahlo_constructibleClass_of_not_hasSquare`, `PaperLib.ZFSet.isInnerModelMahlo_constructibleClass_aleph_two_of_not_hasSquare_aleph_one`, `PaperLib.ZFSet.isInnerModelMahlo_constructibleClass_omega_two_of_not_hasSquare_aleph_one`.

**Literature-linked results**

- *theorem, exact match* — Limit-cardinal and strong-inaccessibility properties of Mahlo cardinals, stationary inaccessibles below a Mahlo cardinal, downward absoluteness of weak Mahloness to inner models, and equivalence of weak and strong Mahloness under GCH and in Gödel's L. (13 declarations; Kanamori 1997; Jech 2003)
- *theorem, exact match* — Bounded coherent club systems below κ⁺ and Jensen–Devlin's square theorem: for every infinite cardinal κ, if □_κ fails in V then (κ⁺)^V is Mahlo in L (in particular, ¬□_{ℵ₁} implies ω₂^V is Mahlo in L). (6 declarations; Jensen 1972; Devlin 1973; Devlin 1984)

**Sources**: [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Jensen 1972](https://doi.org/10.1016/0003-4843(72)90001-0), *The fine structure of the constructible hierarchy*; [Devlin 1973](https://doi.org/10.1007/bfb0059290), *Aspects of Constructibility*


### Iterated Cardinal Successors and Parameterized Square $\square_\lambda(\sqsubseteq \chi)$

`PaperLib.SetTheory.Combinatorics.SquarePrinciple.ParameterizedSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/SquarePrinciple/ParameterizedSquare.lean) · 41 public theorems · 2 definitions · 754 lines

This module develops the theory (under standard Lean axioms) of iterated cardinal successors `(Order.succ)^[n] κ`, full-domain coherent $\Box_\lambda$-sequences below `(Order.succ λ).ord`, and the Brodsky--Rinot parameterized square principle $\square_\lambda(\sqsubseteq \chi)$ (`PaperLib.Cardinal.HasSquareSub`):

1. **Iterated cardinal successors (`(Order.succ)^[n] κ`)**: unfolding, monotonicity, strict growth, regularity preservation, and closed-form evaluation on the $\aleph$-hierarchy (`PaperLib.Cardinal.iterate_succ_aleph`, `PaperLib.Cardinal.iterate_succ_aleph0`).
2. **Cofinal fundamental clubs (`PaperLib.Ordinal.exists_club_subset_Iio_ord_cof`)**: every limit ordinal `α` admits a closed unbounded subset `S ⊆ Set.Iio α` of exact order type `α.cof.ord` whose limit points `β < α` all satisfy `β.cof < α.cof`.
3. **Full-domain coherence for $\Box_\lambda$** (`PaperLib.Cardinal.hasSquare_iff_forall_lt_ord_succ`): equivalence between `Cardinal.HasSquare lam` on `(lam.ord, (Order.succ lam).ord)` and coherent club sequences defined at all limit ordinals `< (Order.succ lam).ord`.
4. **Parameterized square $\square_\lambda(\sqsubseteq \chi)$** (`PaperLib.Cardinal.IsSquareSubSeq`, `PaperLib.Cardinal.HasSquareSub`): monotonicity in `χ`, equivalence $\square_\lambda(\sqsubseteq \aleph_0) \iff \Box_\lambda$, unconditional $\mathrm{ZFC}$ witnesses $\Box_{\aleph_0}$ (`PaperLib.Cardinal.hasSquare_aleph0`) and $\square_\lambda(\sqsubseteq \lambda)$ (`PaperLib.Cardinal.hasSquareSub_self`), constructibility consequences under $V = L$, and unconditional positive and negative witnesses on `PaperLib.Cardinal.IsSquareSubSeq`.

**Main declarations**

- `PaperLib.Cardinal.iterate_succ_zero`, `PaperLib.Cardinal.iterate_succ_succ_apply`, `PaperLib.Cardinal.iterate_succ_add_apply`, `PaperLib.Cardinal.le_iterate_succ`, `PaperLib.Cardinal.lt_iterate_succ_of_pos`, `PaperLib.Cardinal.iterate_succ_strictMono`, `PaperLib.Cardinal.iterate_succ_strictMono_left`, `PaperLib.Cardinal.iterate_succ_lt_iterate_succ_iff`, `PaperLib.Cardinal.iterate_succ_le_iterate_succ_iff`, `PaperLib.Cardinal.aleph0_le_iterate_succ`, `PaperLib.Cardinal.aleph0_lt_iterate_succ_of_pos`, `PaperLib.Cardinal.iterate_succ_aleph`, `PaperLib.Cardinal.iterate_succ_aleph0`, `PaperLib.Cardinal.isRegular_iterate_succ_of_pos`, `PaperLib.Cardinal.isRegular_iterate_succ`.
- `PaperLib.Ordinal.exists_club_subset_Iio_ord_cof`.
- `PaperLib.Cardinal.hasSquare_iff_forall_lt_ord_succ`, `PaperLib.Cardinal.HasSquare.exists_full_club_seq`, `PaperLib.Cardinal.hasSquare_aleph0`.
- `PaperLib.Cardinal.IsSquareSubSeq`, `PaperLib.Cardinal.HasSquareSub`, `PaperLib.Cardinal.hasSquareSub_iff_of_aleph0_le`, `PaperLib.Cardinal.hasSquareSub_iff_Ioo`, `PaperLib.Cardinal.HasSquareSub.mono_right`, `PaperLib.Cardinal.hasSquareSub_aleph0_iff_hasSquare`, `PaperLib.Cardinal.hasSquareSub_of_le_aleph0_iff_hasSquare`, `PaperLib.Cardinal.HasSquare.hasSquareSub`, `PaperLib.Cardinal.hasSquareSub_aleph0_left`, `PaperLib.Cardinal.hasSquareSub_self`, `PaperLib.Cardinal.hasSquareSub_of_le`, `PaperLib.Cardinal.hasSquareSub_of_succ_le`, `PaperLib.Cardinal.hasSquareSub_natCast`, `PaperLib.Cardinal.isSquareSubSeq_zero_empty`, `PaperLib.Cardinal.not_isSquareSubSeq_aleph0_empty`, `PaperLib.Cardinal.not_isSquareSubSeq_aleph_one_Iio`, `PaperLib.Cardinal.not_hasSquareSub_aleph0_of_not_hasSquare`.
- `PaperLib.ZFSet.hasSquare_of_constructibleClass_eq_univ'`, `PaperLib.ZFSet.hasSquareSub_of_constructibleClass_eq_univ`.

**Literature-linked results**

- *theorem, exact match* — Arithmetic and regularity of n-fold cardinal successors κ^{+n} (including (ℵ_α)^{+n} = ℵ_{α+n}) and existence of cofinal closed unbounded subsets of exact order type cof(α) with strictly smaller limit cofinalities. (5 declarations; Jech 2003; Kunen 1980)
- *theorem, exact match* — Equivalence of Jensen's □_λ on (λ, λ⁺) with full-domain coherent club sequences below λ⁺, unconditional ZFC validity of □_{ℵ₀}, and validity of □_κ for all κ under V = L. (4 declarations; Jensen 1972; Devlin 1984)
- *theorem, exact match* — Domain equivalences on (λ, λ⁺), upward monotonicity of □_λ(⊑ χ) in χ, equivalence □_λ(⊑ ℵ₀) ↔ □_λ, unconditional ZFC validity of □_λ(⊑ λ), and universal validity under V = L. (11 declarations; Brodsky & Rinot 2017; Brodsky & Rinot 2019)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*; [Todorčević 2007](https://doi.org/10.1007/978-3-7643-8529-3), *Walks on Ordinals and Their Characteristics*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jensen 1972](https://doi.org/10.1016/0003-4843(72)90001-0), *The fine structure of the constructible hierarchy*; [Brodsky & Rinot 2017](https://doi.org/10.1016/j.apal.2017.05.003), *A microscopic approach to Souslin-tree constructions, Part I*; [Brodsky & Rinot 2019](https://doi.org/10.4064/fm542-4-2018), *Distributive Aronszajn trees*


### Todorčević Minimal Walks, $\rho_0$ and $\rho_1$ Coherence, and the Tree $T(\rho_1)$

`PaperLib.SetTheory.Combinatorics.TodorcevicWalksTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Combinatorics/TodorcevicWalksTree.lean) · 48 public theorems · 7 definitions · 1,018 lines

Constructs Todorčević's upper trace `walkUpperTrace`, minimal-walk step weight `walkStepWeight`, full step-weight code $\rho_0$ (`walkRho0`), maximum step-weight invariant $\rho_1$ (`walkRho1`), exact modulo-finite coherence for $\rho_1$ and bounded finite-error coherence for $\rho_2$, and the canonical Aronszajn tree $T(\rho_1)$ (`todorcevicRho1Tree`) under standard Lean axioms (universe-polymorphic in `u`), building directly on `PaperLib.SetTheory.MinimalWalk` and `Order.EndExtensionTree`:

**Main definitions**

- `PaperLib.SetTheory.MinimalWalk.walkUpperTrace`: the upper trace set `{γ | γ ∈ walkTrace C hC α β}`.
- `PaperLib.SetTheory.MinimalWalk.walkStepWeight`: the step weight `|C β ∩ Set.Iio α|` of the minimal walk step from `β` toward `α < β`.
- `PaperLib.SetTheory.MinimalWalk.walkRho0`: Todorčević's full step-weight code `ρ₀(α, β) : List ℕ`.
- `PaperLib.SetTheory.MinimalWalk.walkRho1`: Todorčević's maximum step-weight invariant `ρ₁(α, β) : ℕ`.
- `PaperLib.SetTheory.MinimalWalk.todorcevicRho1Tree`: Todorčević's canonical Aronszajn tree $T(\rho_1) \subseteq \mathbb{N}^{<\omega_1}$.

**Main results**

- `PaperLib.SetTheory.MinimalWalk.todorcevicCSequence_minimalWalk_traceFinite`: finiteness and structural invariants of `walkUpperTrace` and `walkTrace`.
- `PaperLib.SetTheory.MinimalWalk.walkStepWeight_lt_iff_walkStep_lt`, `PaperLib.SetTheory.MinimalWalk.walkRho0_injOn_Iic`: step determination and injectivity of `walkRho0 C hC · β` on `Set.Iic β`.
- `PaperLib.SetTheory.MinimalWalk.finite_setOf_walkRho1_le`: the finite-to-one property `{α < β | walkRho1 C hC α β ≤ n}.Finite`.
- `PaperLib.SetTheory.MinimalWalk.finite_setOf_walkRho1_ne`, `PaperLib.SetTheory.MinimalWalk.todorcevicRhoTwo_subadditive_coherentModFin`: exact modulo-finite coherence of `ρ₁`, bounded finite-error coherence of `ρ₁` and `ρ₂`, and trace (sub)additivity of `ρ₁` and `ρ₂`.
- `PaperLib.SetTheory.MinimalWalk.todorcevicAronszajn_fromRhoOne_noUncountBranch`: `todorcevicRho1Tree C hC` is an `Order.IsAronszajnTree` for every ladder system `(C, hC)`.

**Sources**: [Todorčević 2007](https://doi.org/10.1007/978-3-7643-8529-3), *Walks on Ordinals and Their Characteristics*


