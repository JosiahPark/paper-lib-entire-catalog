# Sofic

Area `PaperLib.GroupTheory.Sofic` of DeepMind's PaperLib: 14 modules, 557 public theorems, 134 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmalgamatedProduct` | 9 | Pullback-Square Embeddings and Soficity of Amalgamated Free Products |
| `AmenableConjugacy` | 21 | Reduced-Word Fixed-Point Counting and Elek–Szabó Approximate Conjugacy for Amenable Groups |
| `ApproxSeq` | 10 | Sofic Approximation Sequences for Countable Groups |
| `Character` | 34 | Permutation-Character Convex Hulls and Regular-Character Characterization of Sofic Groups |
| `CosetTrace` | 50 | Normalized Coset Transversals, Wreath Induction, and Fixed-Point Group Traces |
| `Defs` | 101 | Normalized Hamming Geometry, Cut Traces, and Intrinsic Sofic Approximations |
| `DirectFiniteness` | 2 | Direct and Stable Finiteness of Sofic Group Algebras |
| `LocallyCompact` | 43 | Locally Compact Sofic Groups, Sofic Approximation Sequences, and Unimodularity |
| `MetricTheory` | 54 | Continuous First-Order Logic and Metric Theory of Universal Sofic Groups |
| `PStability` | 26 | Permutation Stability, Free-Cover Criteria, and Residual Finiteness |
| `PStabilityPermanence` | 9 | Glebsky–Rivera Finite P-Stability, Free-Product Permanence, and Solvable Counterexample |
| `PartialAction` | 57 | Partial Left Actions, Homogeneous Local $G$-Spaces, and Canonical Local Measures |
| `Permanence` | 31 | Permanence of Sofic Groups, the Elek–Szabó Extension Theorem, and Class Separation |
| `Ultraproduct` | 110 | Universal Sofic Ultraproducts and Free-Trace Sofic Representations |

### Pullback-Square Embeddings and Soficity of Amalgamated Free Products

`PaperLib.GroupTheory.Sofic.AmalgamatedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/AmalgamatedProduct.lean) · 9 public theorems · 13 definitions · 1,472 lines

This module establishes a general normal-form injectivity criterion for morphisms between indexed amalgamated free products `Monoid.PushoutI` induced by pullback squares, and proves the Elek–Szabó theorem (2011, Theorem 1) that amalgamated free products of arbitrary families of sofic groups over a common subgroup admitting Følner sets (in particular, any discrete amenable subgroup) are sofic.

**Main declarations**

- `Monoid.PushoutI.lift_injective_of_pullback`: general pullback-square embedding criterion for maps between indexed amalgamated free products `PushoutI φ →* PushoutI ψ`.
- `Monoid.PushoutI.mapIndex`, `Monoid.PushoutI.mapIndex_def`, `Monoid.PushoutI.mapIndex_of`, `Monoid.PushoutI.mapIndex_base`, `Monoid.PushoutI.mapIndex_injective`: reindexing homomorphism for `Monoid.PushoutI` and its injectivity along injective index maps.
- `Monoid.PushoutI.isSofic_bool_of_hasFoelnerSets`, `Monoid.PushoutI.isSofic_bool_of_amenable`: binary Elek–Szabó theorem for amalgamated free products $G_1 *_H G_2$ over a subgroup $H$ admitting Følner sets or discrete amenable.
- `Monoid.PushoutI.isSofic_of_hasFoelnerSets`, `Monoid.PushoutI.isSofic_of_amenable`: Elek–Szabó theorem for arbitrary indexed amalgamated free products $*_{H, i \in \iota} G_i$ of sofic groups over a subgroup $H$ admitting Følner sets or discrete amenable.

**Literature-linked results**

- *theorem, exact match* — Proves pullback-square normal-form injectivity and the Elek–Szabó theorem (2011, Theorem 1) that amalgamated free products of sofic groups over amenable subgroups are sofic. (9 declarations; Elek & Szabó 2011; Elek & Szabó 2006)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Elek & Szabó 2011](https://doi.org/10.1090/s0002-9939-2011-11222-x), *Sofic representations of amenable groups*; [Elek & Szabó 2006](https://doi.org/10.1515/jgt.2006.011), *On sofic groups*


### Reduced-Word Fixed-Point Counting and Elek–Szabó Approximate Conjugacy for Amenable Groups

`PaperLib.GroupTheory.Sofic.AmenableConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/AmenableConjugacy.lean) · 21 public theorems · 11 definitions · 1,043 lines

This module establishes two core tools in the theory of sofic group approximations:

1. **Random permutation reduced-word fixed-point counting**: for a nonempty reduced signed word $w$ of length $L < N$ in $m$ generators, double counting via explicit transposition twists bounds the number of $m$-tuples $\tau \in \mathrm{Sym}(N)^m$ fixing any basepoint $x_0$ under $w(\tau)$ by $\frac{L^2}{N - L} (N!)^m$, yielding an explicit upper bound on the sum of normalized permutation traces $\sum_\tau \mathrm{Tr}(w(\tau))$.
2. **Tile-lift approximate commutation and Elek–Szabó approximate conjugacy**: given a multiscale sofic quasitiling $\mathcal{Q}$, lifting independent fiber permutations on each tile produces a permutation `Equiv.Perm.tileLift` that almost commutes with the amplified sofic approximation; moreover, any two sufficiently good sofic approximations of a group admitting Følner sets (in particular, any discrete amenable group) become arbitrarily close in normalized Hamming distance after tensor amplification and conjugation (Elek–Szabó, 2011, Theorem 2).

**Main declarations**

- `Equiv.Perm.evalSignedWord`, `Equiv.Perm.evalSignedWord_def`, `Equiv.Perm.evalSignedWord_nil`, `Equiv.Perm.evalSignedWord_cons`, `Equiv.Perm.evalSignedWord_append`: evaluation of signed words on permutation tuples.
- `Equiv.Perm.IsReducedSignedWord`, `Equiv.Perm.isReducedSignedWord_def`, `Equiv.Perm.isReducedSignedWord_iff`, `Equiv.Perm.isReducedSignedWord_nil`, `Equiv.Perm.isReducedSignedWord_singleton`, `Equiv.Perm.isReducedSignedWord_cons_cons`, `Equiv.Perm.isReducedSignedWord_reverse`: reduced signed words and closure under reversal.
- `Equiv.Perm.card_fixedPoint_evalSignedWord_le`, `Equiv.Perm.sum_permTrace_evalSignedWord_le`: fixed-point counting and normalized trace-sum bounds for reduced signed words in random permutations.
- `Equiv.Perm.tileLift`, `Equiv.Perm.tileLift_apply_tile`, `Equiv.Perm.tileLift_apply_notMem`, `Equiv.Perm.tileLift_one`, `Equiv.Perm.tileLift_mul`, `Equiv.Perm.tileLift_inv`, `Equiv.Perm.normHammingDist_conj_tileLift_le`: fiberwise tile-lift permutations and their approximate commutation with amplified sofic models.
- `Group.exists_isSoficApprox_card_sdiff_soficGoodSet_le`: uniform bad-center fraction bound for single $(F', \eta)$-sofic approximations.
- `Group.exists_conj_normHammingDist_lt_of_hasFoelnerSets`, `Group.exists_conj_normHammingDist_lt_of_amenable`: Elek–Szabó approximate conjugacy for groups admitting Følner sets and discrete amenable groups.

**Literature-linked results**

- *theorem, exact match* — Proves reduced-word fixed-point counting bounds and the Elek–Szabó approximate conjugacy theorem (2011, Theorem 2) for amenable groups. (21 declarations; Elek & Szabó 2011; Elek & Szabó 2005)

**Sources**: [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Elek & Szabó 2011](https://doi.org/10.1090/s0002-9939-2011-11222-x), *Sofic representations of amenable groups*; [Elek & Szabó 2005](https://doi.org/10.1007/s00208-005-0640-8), *Hyperlinearity, essentially free actions and L2-invariants. The sofic property*


### Sofic Approximation Sequences for Countable Groups

`PaperLib.GroupTheory.Sofic.ApproxSeq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/ApproxSeq.lean) · 10 public theorems · 2 definitions · 385 lines

This module defines bundled countable-index sofic approximation sequences `Group.SoficApproxSeq`, establishes their basic asymptotic Hamming-distance and trace properties, proves equivalence with the intrinsic finitary definition `Group.IsSofic` for countable groups, and provides concrete positive and negative witnesses on `Multiplicative ℤ`.

**Main declarations**

- `Group.SoficApproxSeq`: bundled sequence of finite permutation approximations `deg : ℕ → ℕ` and `map i : G → Equiv.Perm (Fin (deg i))` with asymptotic multiplicativity, asymptotic freeness, and diverging degrees.
- `Group.SoficApproxSeq.eventually_deg_pos`, `Group.SoficApproxSeq.tendsto_normHammingDist_mul`, `Group.SoficApproxSeq.tendsto_normHammingDist_one`, `Group.SoficApproxSeq.tendsto_permTrace_ne_one`: asymptotic degree positivity, Hamming-distance multiplicativity and unitality, and trace vanishing on non-identity elements.
- `Group.SoficApproxSeq.isSofic`, `Group.IsSofic.exists_soficApproxSeq`, `Group.isSofic_iff_nonempty_soficApproxSeq`: equivalence between `Group.IsSofic` and `Nonempty (Group.SoficApproxSeq G)` for countable groups.
- `Group.intSoficApproxSeq`, `Group.intSoficApproxSeq_deg`, `Group.intSoficApproxSeq_map`, `Group.not_tendsto_free_const_one`, `Group.not_isFree_const_int_soficApprox`: translation-mod-`(i + 1)` sofic approximation sequence for `Multiplicative ℤ` and failure of asymptotic freeness for the constant identity sequence.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between intrinsic finitary soficity and existence of countable sofic approximation sequences. (10 declarations; Pestov 2008; Weiss 2000; Bowen 2009)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Pestov 2008](https://doi.org/10.2178/bsl/1231081461), *Hyperlinear and Sofic Groups: A Brief Guide*; [Weiss 2000](https://openalex.org/W157806836), *Sofic Groups and Dynamical Systems*; [Bowen 2009](https://doi.org/10.1090/s0894-0347-09-00637-7), *Measure conjugacy invariants for actions of countable sofic groups*


### Permutation-Character Convex Hulls and Regular-Character Characterization of Sofic Groups

`PaperLib.GroupTheory.Sofic.Character` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/Character.lean) · 34 public theorems · 4 definitions · 1,018 lines

This module develops exact finite permutation character sets `PaperLib.Group.permCharSet`, finite-index coset character sets `PaperLib.Group.cosetCharSet`, and sofic characters `PaperLib.Group.IsSoficCharacter` inside the pointwise-convergence space `G → ℂ` of conjugation-invariant positive-definite group traces `Group.groupTraceSet`. Using orbit decompositions, block amplifications, disjoint-union sums, and Nielsen–Schreier subgroup freeness, it establishes convex-hull and pointwise-closure identities together with the free-cover regular-character characterization of sofic groups (`Group.IsSofic`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Group.permCharSet`: the set $\mathcal{P}_{\mathrm{perm}}(G) \subseteq (G \to \mathbb{C})$ of exact normalized permutation characters $g \mapsto (\mathrm{Tr}(\rho(g)) : \mathbb{C})$ of homomorphisms $\rho : G \to* \mathrm{Equiv.Perm}(\mathrm{Fin}\,n)$ with $0 < n$.
- `PaperLib.Group.cosetCharSet`: the set $\mathcal{P}_{\mathrm{coset}}(G) \subseteq (G \to \mathbb{C})$ of finite-index coset fixed-point traces `PaperLib.Subgroup.cosetFixedTrace H`.
- `PaperLib.Group.IsSoficCharacter`: sofic characters $\varphi : G \to \mathbb{C}$ admitting a group surjection $\pi : K \twoheadrightarrow G$ with $\varphi \circ \pi \in \overline{\mathcal{P}_{\mathrm{perm}}(K)}$.

**Main results**

- `PaperLib.Group.one_mem_permCharSet`, `PaperLib.Group.one_mem_cosetCharSet`, `PaperLib.MulAction.fixedPointTrace_mem_permCharSet`, `PaperLib.Group.cosetCharSet_subset_permCharSet`, `PaperLib.Group.permCharSet_subset_groupTraceSet`, `PaperLib.Group.convexHull_cosetCharSet_subset_groupTraceSet`: unit characters, realization of nonempty finite $G$-set fixed-point traces in `PaperLib.Group.permCharSet`, and inclusions into `Group.groupTraceSet`.
- `PaperLib.Group.comp_mem_permCharSet`, `PaperLib.Group.comp_mem_closure_permCharSet`, `PaperLib.Group.mul_mem_permCharSet`, `PaperLib.Group.mul_mem_closure_permCharSet`, `PaperLib.Subgroup.coinducedTrace_mem_permCharSet`, `PaperLib.Subgroup.coinducedTrace_mem_closure_permCharSet`: closure of `PaperLib.Group.permCharSet` and its pointwise closure under homomorphism pullbacks, pointwise products, and finite-index subgroup coinduction `PaperLib.Subgroup.coinducedTrace`.
- `PaperLib.Group.permCharSet_subset_convexHull_cosetCharSet`, `PaperLib.Group.convexHull_permCharSet_eq_convexHull_cosetCharSet`, `PaperLib.Group.convex_closure_permCharSet`, `PaperLib.Group.closure_convexHull_cosetCharSet_eq_closure_permCharSet`: orbit convex-hull equality, $\mathbb{R}$-convexity of `closure (PaperLib.Group.permCharSet G)`, and coincidence of $\overline{\mathrm{conv}_{\mathbb{R}}(\mathcal{P}_{\mathrm{coset}}(G))}$ with $\overline{\mathcal{P}_{\mathrm{perm}}(G)}$.
- `PaperLib.Group.isSoficCharacter_const_one`, `PaperLib.Group.not_isSoficCharacter_const_two`, `PaperLib.Group.exists_nontrivial_isSoficCharacter`, `PaperLib.Group.exists_nontrivial_not_isSoficCharacter`, `PaperLib.Group.isSoficCharacter_iff_forall_freeGroup_surjective`, `PaperLib.Group.IsSoficCharacter.comp_monoidHom`: nontrivial witnesses, universal free-cover characterization, and pullback functoriality along arbitrary group homomorphisms.
- `PaperLib.Group.IsSofic.isSoficCharacter_diracIndicator`, `PaperLib.Group.isSofic_of_isSoficCharacter_diracIndicator`, `PaperLib.Group.isSofic_iff_isSoficCharacter_diracIndicator`, `PaperLib.Group.isSofic_iff_forall_freeGroup_diracIndicator_mem_closure_permCharSet`, `PaperLib.Group.isSofic_iff_forall_freeGroup_diracIndicator_mem_closure_convexHull`: characterization of soficity of $G$ via its Dirac regular trace `Group.diracIndicator G` on free group covers.

**Literature-linked results**

- *theorem, exact match* — Proves convex-hull equality for permutation/coset characters and the regular-character characterization of sofic groups. (34 declarations; Becker, Lubotzky & Thom 2019; Pestov 2008; Elek & Szabó 2005)

**Sources**: [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Becker, Lubotzky & Thom 2019](https://doi.org/10.1215/00127094-2019-0024), *Stability and invariant random subgroups*; [Pestov 2008](https://doi.org/10.2178/bsl/1231081461), *Hyperlinear and Sofic Groups: A Brief Guide*; [Elek & Szabó 2005](https://doi.org/10.1007/s00208-005-0640-8), *Hyperlinearity, essentially free actions and L2-invariants. The sofic property*


### Normalized Coset Transversals, Wreath Induction, and Fixed-Point Group Traces

`PaperLib.GroupTheory.Sofic.CosetTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/CosetTrace.lean) · 50 public theorems · 9 definitions · 780 lines

Flags: 3 formalization caveats

This module develops normalized left-coset transversals $t : G / N \to G$ with $t(1 N) = 1$, transversal 1-cocycles $c_t(g, q) = t(g \cdot q)^{-1} g t(q) \in N$, wreath-induced coset permutations $\mathrm{Ind}_t(\sigma_0)(g) \in \mathrm{Perm}((G / N) \times X)$ and homomorphisms, compatibility bridges to `Subgroup.LeftTransversal`, `TauCeti.lWord`, and `TauCeti.WreathProduct`, normalized fixed-point group traces $\chi_X(g) = |\mathrm{Fix}_X(g)| / |X|$ (`Group.IsPositiveType` and `Group.IsGroupTrace`), transitive coset traces $\chi_{G / H}$, orbit decompositions over $X / G$, and coinduced subgroup traces $\mathrm{Ind}_{N, t}^G(\varphi)$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.Subgroup.IsNormalizedCosetTransversal`, `PaperLib.Subgroup.normalizedCosetTransversal`, `PaperLib.Subgroup.exists_isNormalizedCosetTransversal`: normalized left-coset sections $t : G / N \to G$ and existence.
- `PaperLib.Subgroup.cosetTransversalCocycle`, `PaperLib.Subgroup.cosetTransversalCocycle_one`, `PaperLib.Subgroup.cosetTransversalCocycle_mul`: the transversal 1-cocycle $c_t(g, q) = t(g \cdot q)^{-1} g t(q) \in N$ for any left-coset section $t$.
- `PaperLib.Subgroup.inducedCosetPerm`, `PaperLib.Subgroup.inducedCosetPermHom`: wreath-induced coset permutations and homomorphisms.
- `PaperLib.Subgroup.IsNormalizedCosetTransversal.toLeftTransversal`, `PaperLib.Subgroup.leftTransversalRep_toLeftTransversal`, `PaperLib.Subgroup.coe_cosetTransversalCocycle_eq_lWord`, `PaperLib.Subgroup.inducedCosetPermHom_apply_eq_monomialHom_smul`, `PaperLib.Subgroup.inducedCosetPermHom_eq_imprimitiveToPerm_comp`: compatibility bridges to `Subgroup.LeftTransversal`, `TauCeti.lWord`, `TauCeti.WreathProduct`, and `Subgroup.monomialHom`.
- `PaperLib.MulAction.fixedPointTrace`, `PaperLib.MulAction.isPositiveType_fixedPointTrace`, `PaperLib.MulAction.isGroupTrace_fixedPointTrace`: normalized fixed-point traces and positive definiteness.
- `PaperLib.Subgroup.cosetFixedTrace`, `PaperLib.MulAction.fixedPointTrace_eq_sum_orbits`: transitive coset fixed-point traces $\chi_{G / H}$ and orbit decomposition over $X / G$.
- `PaperLib.Subgroup.coinducedTrace`, `PaperLib.Subgroup.coinducedTrace_eq_sum_div`, `PaperLib.Subgroup.coinducedTrace_one`, `PaperLib.Subgroup.coinducedTrace_const_one`: coinduced subgroup traces $\mathrm{Ind}_{N, t}^G(\varphi) : G \to \mathbb{C}$.

**Literature-linked results**

- *theorem, close match* — Proves cocycle identities, positive-definiteness of fixed-point traces, orbit decompositions, and coinduced trace formulas. (50 declarations; Elek & Szabó 2006; Becker, Lubotzky & Thom 2019; Pestov 2008)

**Sources**: [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Elek & Szabó 2006](https://doi.org/10.1515/jgt.2006.011), *On sofic groups*; [Becker, Lubotzky & Thom 2019](https://doi.org/10.1215/00127094-2019-0024), *Stability and invariant random subgroups*; [Pestov 2008](https://doi.org/10.2178/bsl/1231081461), *Hyperlinear and Sofic Groups: A Brief Guide*


### Normalized Hamming Geometry, Cut Traces, and Intrinsic Sofic Approximations

`PaperLib.GroupTheory.Sofic.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/Defs.lean) · 101 public theorems · 13 definitions · 954 lines

Flags: 3 formalization caveats

This module develops the normalized Hamming metric and normalized fixed-point trace on finite permutation groups `Equiv.Perm α`, bridges them to `Equiv.Perm.movedNorm` and `Equiv.Perm.distErr` from `TauCeti`, constructs tensor, disjoint-sum, and amplification block homomorphisms on `Fin`-indexed symmetric groups, formalizes invariant cutting subsets and cut traces on general carriers, and defines intrinsic `(F, ε)`-sofic approximations (`Group.IsSoficApprox`) and the sofic group typeclass (`Group.IsSofic`) together with its weak-inequality and universe-polymorphic finite-set characterizations.

**Main declarations**

- `Equiv.Perm.normHammingDist`, `Equiv.Perm.normHammingDist_eq_zero_iff`, `Equiv.Perm.normHammingDist_eq_movedNorm_div`, `Equiv.Perm.normHammingDist_eq_distErr`, `Equiv.Perm.normHammingDist_triangle`, `Equiv.Perm.normHammingDist_mul_le_add`, `Equiv.Perm.normHammingDist_permCongr`, `Equiv.Perm.normHammingDist_one_finRotate`: normalized Hamming distance on `Equiv.Perm α`, point-separation, bridges to `TauCeti` moved-point norms and cross-degree distances, bi-invariance, subadditivity, transport invariance, and cyclic witness.
- `Equiv.Perm.permTrace`, `Equiv.Perm.one_sub_permTrace_inv_mul_eq_normHammingDist`, `Equiv.Perm.permTrace_eq_card_fixed_div`, `Equiv.Perm.card_fixed_eq_card_mul_permTrace`: normalized permutation trace and fixed-point ratio formulas.
- `Equiv.Perm.finTensor`, `Equiv.Perm.finTensorHom`, `Equiv.Perm.permTrace_finTensor`, `Equiv.Perm.finDisjointSum`, `Equiv.Perm.finDisjointSumHom`, `Equiv.Perm.mul_permTrace_finDisjointSum`, `Equiv.Perm.finAmplify`, `Equiv.Perm.finAmplifyHom`, `Equiv.Perm.normHammingDist_finAmplify`, `Equiv.Perm.permTrace_finAmplify`: tensor product, disjoint-union sum, and amplification homomorphisms on `Equiv.Perm (Fin n)` with trace and Hamming-distance laws.
- `Equiv.Perm.IsInvariantFinset`, `Equiv.Perm.IsInvariantFinset.sdiff`, `Equiv.Perm.cutEquiv`, `Equiv.Perm.cutTrace`, `Equiv.Perm.cutTrace_eq_permTrace_cutEquiv`, `Equiv.Perm.cutTrace_eq_permTrace_cutEquiv_self`, `Equiv.Perm.cutTrace_disjoint_union`, `Equiv.Perm.permTrace_eq_convexComb_cutTrace`: invariant finite cutting subsets, Boolean closure, restricted permutations, cut traces, and convex-combination decomposition.
- `Group.IsSoficApprox`, `Group.isSoficApprox_iff_normHammingDist`, `Group.IsSofic`, `Group.isSofic_iff_le`, `Group.isSofic_iff_normHammingDist_le`, `Group.isSofic_iff_forall_exists_fintype_perm`, `Group.isSofic_iff_forall_exists_fintype_perm_le`, `Group.isSofic_iff_forall_exists_fintype_card_lt`: intrinsic `(F, ε)`-sofic approximations, the `Prop`-valued class of sofic groups, non-vacuity and non-tautology witnesses on `Equiv.Perm (Fin 2)`, and equivalent characterizations.

**Literature-linked results**

- *theorem, exact match* — Proves bi-invariance, triangle inequalities, trace identities, block amplification bounds, and cut-trace lemmas for sofic approximations. (101 declarations; Gromov 1999; Weiss 2000; Pestov 2008; Elek & Szabó 2005)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Gromov 1999](https://doi.org/10.1007/pl00011162), *Endomorphisms of symbolic algebraic varieties*; [Weiss 2000](https://openalex.org/W157806836), *Sofic Groups and Dynamical Systems*; [Pestov 2008](https://doi.org/10.2178/bsl/1231081461), *Hyperlinear and Sofic Groups: A Brief Guide*; [Elek & Szabó 2005](https://doi.org/10.1007/s00208-005-0640-8), *Hyperlinearity, essentially free actions and L2-invariants. The sofic property*


### Direct and Stable Finiteness of Sofic Group Algebras

`PaperLib.GroupTheory.Sofic.DirectFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/DirectFiniteness.lean) · 2 public theorems · 1 definitions · 699 lines

This module proves the Elek–Szabó theorem (2004, *J. Algebra* 280(2)) that for any sofic group $G$ (`Group.IsSofic G`) and any division ring $D$ (`DivisionRing D`), the group algebra `MonoidAlgebra D G` is stably finite (`IsStablyFiniteRing`) and in particular Dedekind-finite (directly finite, `IsDedekindFiniteMonoid`).

**Main declarations**

- `Ring.not_isDedekindFiniteMonoid_of_mul_eq_one_mul_eq_zero`: in any monoid with zero `R`, elements `a * b = 1` and `a * c = 0` with `c ≠ 0` imply `b * a ≠ 1` and `¬ IsDedekindFiniteMonoid R`.
- `Group.IsSofic.isStablyFiniteRing_monoidAlgebra`, `Group.IsSofic.instIsStablyFiniteRingMonoidAlgebra`: Elek–Szabó stable finiteness of `MonoidAlgebra D G` for any `[DivisionRing D]` and `[Group G] [Group.IsSofic G]`.
- `Group.IsSofic.isDedekindFiniteMonoid_monoidAlgebra`, `Group.IsSofic.instIsDedekindFiniteMonoidMonoidAlgebra`: direct (Dedekind) finiteness of `MonoidAlgebra D G` for any `[DivisionRing D]` and `[Group G] [Group.IsSofic G]`.
- `Group.not_isSofic_of_not_isStablyFiniteRing_monoidAlgebra`, `Group.not_isSofic_of_not_isDedekindFiniteMonoid_monoidAlgebra`, `Group.not_isSofic_of_exists_mul_eq_one_mul_eq_zero`: contrapositive non-soficity criteria from failure of stable/direct finiteness or one-sided units with nonzero right zero-divisors in `MonoidAlgebra D G`.
- `Group.isStablyFiniteRing_monoidAlgebra_rat_freeGroup_fin_two`, `Group.isDedekindFiniteMonoid_monoidAlgebra_zmod_freeGroup_fin_two`: concrete nontrivial witnesses over $\mathbb{Q}$ and $\mathbb{Z}/3\mathbb{Z}$ for the non-abelian free group $F_2$.

**Literature-linked results**

- *theorem, exact match* — Proves the Elek–Szabó theorem (2004) that group algebras D[G] of sofic groups over division rings are stably and directly finite. (8 declarations; Elek & Szabó 2004; Pestov 2008)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Elek & Szabó 2004](https://doi.org/10.1016/j.jalgebra.2004.06.023), *Sofic groups and direct finiteness*; [Pestov 2008](https://doi.org/10.2178/bsl/1231081461), *Hyperlinear and Sofic Groups: A Brief Guide*


### Locally Compact Sofic Groups, Sofic Approximation Sequences, and Unimodularity

`PaperLib.GroupTheory.Sofic.LocallyCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/LocallyCompact.lean) · 43 public theorems · 11 definitions · 938 lines

Following Bowen and Burton (2023) and Bowen (2024, Section 2), this module builds on `PaperLib.GroupTheory.Sofic.PartialAction` to develop local sofic approximations and locally compact sofic groups, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Good-point loci and interior shrinkage**: good-point sets `M[U]` with antitonicity and open-interior shrinkage (`PartialLeftAction.goodSet`, `PartialLeftAction.goodSet_anti`, `PartialLeftAction.goodSet_subset_interior_goodSet`, `LocalGSpace.goodSet`).
2. **Local sofic approximations and sequences**: `(U, ε)`-sofic approximations and bundled approximation sequences (`PartialLeftAction.IsLocalSoficApprox`, `LcSoficApprox`, `Group.IsLcSofic`), independence of the choice of right-Haar measure, and volume divergence for non-compact Hausdorff groups (`LcSoficApprox.tendsto_vol_atTop_of_not_compactSpace`).
3. **Bowen–Burton unimodularity theorem**: every locally compact second-countable Hausdorff sofic group has trivial modular character and equal left and right Haar measures (`LcSoficApprox.modularCharacter_eq_one`, `Group.unimodular_of_isLcSofic`).
4. **Positive and negative witnesses**: compact second-countable Hausdorff groups (in particular `Circle`) are locally compact sofic, whereas the `1`-dimensional real affine (`ax + b`) group is non-unimodular and hence not locally compact sofic (`Group.isLcSofic_of_compactSpace`, `Group.isLcSofic_circle`, `Group.not_isLcSofic_affineGroup`).

**Main definitions**

- `PartialLeftAction.goodSet`, `LocalGSpace.goodSet`: good-point locus `M[U]`.
- `PartialLeftAction.IsLocalSoficApprox`: `(U, ε)`-sofic approximation predicate (requiring `Nonempty M`, i.e., `0 < vol(M)`).
- `LcSoficApprox`, `LcSoficApprox.changeHaar`: bundled sofic approximation sequence and transport between right-Haar measures.
- `Group.IsLcSofic`: locally compact sofic group predicate.
- `PartialLeftAction.affineTwist`, `PartialLeftAction.affineGroup`, `PartialLeftAction.prodHomeomorphAffineGroup`, `PartialLeftAction.affineRightHaar`: the `1`-dimensional real affine group and its explicit right-Haar measure.

**Main results**

- `PartialLeftAction.goodSet_anti`, `PartialLeftAction.goodSet_subset_interior_goodSet`, `LocalGSpace.goodSet_anti`, `LocalGSpace.goodSet_subset_interior_goodSet`: antitonicity and open-interior shrinkage for good-point loci.
- `PartialLeftAction.isLocalSoficApprox_iff_of_rightHaar`, `Group.isLcSofic_iff_nonempty_lcSoficApprox`: invariance under changing right-Haar measure.
- `LcSoficApprox.eventually_compact_subset_U`, `LcSoficApprox.eventually_interior_goodSet`, `LcSoficApprox.tendsto_vol_atTop_of_not_compactSpace`: asymptotic exhaustion, interior good-point concentration, and volume divergence in the non-compact case.
- `LcSoficApprox.modularCharacter_eq_one`, `LcSoficApprox.isMulLeftInvariant`, `Group.IsLcSofic.modularCharacter_eq_one`, `Group.IsLcSofic.isMulRightInvariant`, `Group.IsLcSofic.isMulLeftInvariant_of_rightHaar`, `Group.unimodular_of_isLcSofic`: Bowen–Burton unimodularity for locally compact sofic groups.
- `Group.isLcSofic_of_compactSpace`, `Group.isLcSofic_circle`, `PartialLeftAction.circle_isLocalSoficApprox`, `Group.not_isLcSofic_affineGroup`: compact and non-unimodular witnesses.

**Literature-linked results**

- *theorem, broader than source* — Proves interior shrinkage, volume divergence for noncompact groups, unimodularity of locally compact sofic groups, and non-soficity of the affine group. (43 declarations; Bowen 2009; Pestov 2008; Gromov 1999)

**Sources**: [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Bowen 2009](https://doi.org/10.1090/s0894-0347-09-00637-7), *Measure conjugacy invariants for actions of countable sofic groups*; [Pestov 2008](https://doi.org/10.2178/bsl/1231081461), *Hyperlinear and Sofic Groups: A Brief Guide*; [Gromov 1999](https://doi.org/10.1007/pl00011162), *Endomorphisms of symbolic algebraic varieties*


### Continuous First-Order Logic and Metric Theory of Universal Sofic Groups

`PaperLib.GroupTheory.Sofic.MetricTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/MetricTheory.lean) · 54 public theorems · 16 definitions · 950 lines

This module develops continuous first-order model theory for metric groups with bi-invariant diameter-`≤ 1` metrics, specializing to finite symmetric groups equipped with normalized Hamming distance (`Group.HammingPerm`) and universal sofic metric ultraproducts (`UniversalSoficGroup ω n`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Group.IsBiInvariantBoundedMetric`: typeclass for metric groups of diameter `≤ 1` with left- and right-translation-invariant distance.
- `Group.HammingPerm`, `Group.HammingPerm.ofPerm`, `Group.HammingPerm.permCongr`: wrapper type for `Equiv.Perm α` equipped with the normalized Hamming metric and group-isometric transport along bijections.
- `Group.MetricGroupTerm`, `Group.MetricGroupTerm.eval`, `Group.MetricGroupTerm.lipConst`: `n`-ary de Bruijn group terms, term evaluation, and word-length Lipschitz constants.
- `Group.MetricGroupFormula`, `Group.MetricGroupSentence`, `Group.MetricGroupFormula.eval`, `Group.MetricGroupSentence.eval`, `Group.MetricGroupFormula.evalBound`: continuous first-order formulas and sentences, group evaluations, and uniform evaluation bounds.
- `Group.MetricGroupElemEquiv`: elementary equivalence of metric groups with respect to continuous metric-group sentences.
- `UniversalSoficGroup.HasNonElemEquivUltraproducts`: Alekseev–Thom non-elementary-equivalence predicate asserting the existence of free ultrafilters on `ℕ` with distinct continuous theories for `UniversalSoficGroup ω (fun m ↦ m + 1)`.

**Main results**

- `Group.IsBiInvariantBoundedMetric.dist_inv`, `Group.IsBiInvariantBoundedMetric.dist_conj`, `Group.IsBiInvariantBoundedMetric.dist_mul_le_add`, `Group.HammingPerm.instIsBiInvariantBoundedMetric`, `UniversalSoficGroup.instIsBiInvariantBoundedMetric`, `Group.HammingPerm.isometry_permCongr`, `Group.HammingPerm.dist_one_swap_finTwo`: bi-invariant metric calculus, instances for finite Hamming symmetric groups and universal sofic ultraproducts, isometric conjugation, and separation witness on `Fin 2`.
- `Group.MetricGroupTerm.map_eval`, `Group.MetricGroupTerm.equiv_eval`, `Group.MetricGroupTerm.dist_eval_eval_le`, `Group.MetricGroupFormula.evalBound_nonneg`, `Group.MetricGroupFormula.abs_eval_le_evalBound`, `Group.MetricGroupFormula.exists_delta_eval_sub_lt`, `Group.MetricGroupFormula.exists_delta_eval_sub_le`, `Group.MetricGroupFormula.uniformContinuous_eval`, `Group.MetricGroupFormula.eval_mulEquiv_isometry`, `Group.MetricGroupSentence.eval_mulEquiv_isometry`: homomorphism preservation, term Lipschitz bounds, uniform formula bounds, uniform continuity, and isometric isomorphism invariance.
- `Group.MetricGroupFormula.tendsto_eval_universalSoficGroup`, `Group.MetricGroupFormula.eval_universalSoficGroup`, `Group.MetricGroupSentence.tendsto_eval_universalSoficGroup`, `Group.MetricGroupSentence.eval_universalSoficGroup`: **Łoś's theorem** for `UniversalSoficGroup ω n`.
- `UniversalSoficGroup.elemEquiv_pure`, `Group.not_metricGroupElemEquiv_hammingPerm_fin_one_two`, `UniversalSoficGroup.exists_sentence_oscillation_of_hasNonElemEquivUltraproducts`: principal ultraproduct elementary equivalence, non-equivalence of `HammingPerm (Fin 1)` and `HammingPerm (Fin 2)`, and asymptotic finite-symmetric sentence oscillation from `UniversalSoficGroup.HasNonElemEquivUltraproducts`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*


### Permutation Stability, Free-Cover Criteria, and Residual Finiteness

`PaperLib.GroupTheory.Sofic.PStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/PStability.lean) · 26 public theorems · 6 definitions · 842 lines

Flags: 2 formalization caveats

This module develops permutation stability (P-stability) and linear P-stability for discrete groups, establishing:

1. **Hamming sum distance, relator defect, P-stability, and linear P-stability** (`Equiv.Perm.hammingSumDist`, `Group.relatorDefect`, `Group.IsPStable`, `Group.IsLinearlyPStableWith`, `Group.IsLinearlyPStable`).
2. **Equivalent formulations and residual finiteness of sofic P-stable groups** (`Group.isPStable_iff_forall_fintype`, `Group.IsPStable.of_mulEquiv`, `MulEquiv.isPStable_iff`, `Group.isPStable_iff_freeGroup_surjective`, `Group.isPStable_iff_freeGroup_normalClosure`, `Group.IsLinearlyPStableWith.of_normalClosure_eq`, `Group.IsLinearlyPStable.isPStable`, `Group.IsPStable.residuallyFinite_of_isSofic`).
3. **Free-group P-stability** (`Group.isLinearlyPStable_freeGroup`, `Group.isPStable_freeGroup`, `Group.isPStable_multiplicative_int`).

**Main declarations**

- `Equiv.Perm.hammingSumDist`, `Group.relatorDefect`, `Group.IsPStable`, `Group.IsLinearlyPStableWith`, `Group.IsLinearlyPStable`.
- `Group.isPStable_iff_forall_fintype`, `Group.IsPStable.of_mulEquiv`, `MulEquiv.isPStable_iff`, `Group.isPStable_iff_freeGroup_surjective`, `Group.isPStable_iff_freeGroup_normalClosure`, `Group.IsLinearlyPStableWith.of_normalClosure_eq`, `Group.IsLinearlyPStable.isPStable`, `Group.IsPStable.residuallyFinite_of_isSofic`.
- `Group.isLinearlyPStable_freeGroup`, `Group.isPStable_freeGroup`, `Group.isPStable_multiplicative_int`.

**Literature-linked results**

- *theorem, exact match* — Proves free-cover characterizations of P-stability, stability of free groups, and residual finiteness of finitely generated sofic P-stable groups. (26 declarations; Arzhantseva & Păunescu 2015; Becker, Lubotzky & Thom 2019; Glebsky & Rivera 2009)

**Sources**: [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Arzhantseva & Păunescu 2015](https://doi.org/10.1016/j.jfa.2015.02.013), *Almost commuting permutations are near commuting permutations*; [Becker, Lubotzky & Thom 2019](https://doi.org/10.1215/00127094-2019-0024), *Stability and invariant random subgroups*; [Glebsky & Rivera 2009](https://doi.org/10.11650/twjm/1500405351), *Almost Solutions of Equations in Permutations*


### Glebsky–Rivera Finite P-Stability, Free-Product Permanence, and Solvable Counterexample

`PaperLib.GroupTheory.Sofic.PStabilityPermanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/PStabilityPermanence.lean) · 9 public theorems · 6 definitions · 1,147 lines

This module continues `PaperLib.GroupTheory.Sofic.PStability`, establishing unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Glebsky–Rivera linear and uniform P-stability of finite groups**: every finite group `G` is linearly P-stable with respect to its multiplication-table presentation on `FreeGroup G`, and hence linearly P-stable and P-stable.
2. **Free-product permanence**: binary and finite indexed free products preserve linear P-stability and (for finitely generated factors) P-stability.
3. **Philip Hall's finitely generated three-step solvable non-P-stable witness**: every sofic group that is not residually finite fails to be P-stable, and Philip Hall's finitely generated three-step solvable group quotient furnishes a finitely generated solvable (hence sofic) non-P-stable group.

**Main results**

- `Group.isLinearlyPStableWith_finite_mulTable`, `Group.isLinearlyPStable_of_finite`, `Group.isPStable_of_finite`: Glebsky–Rivera linear P-stability and P-stability of finite groups.
- `Group.isLinearlyPStable_coprod`, `Group.isPStable_coprod`, `Group.isLinearlyPStable_coprodI`, `Group.isPStable_coprodI`: binary and finite indexed free-product permanence.
- `Group.not_isPStable_of_isSofic_not_residuallyFinite`, `Group.exists_fg_isSolvable_isSofic_not_isPStable`: non-P-stability of non-residually-finite sofic groups and Philip Hall's three-step solvable witness.

**Literature-linked results**

- *theorem, exact match* — Proves Glebsky–Rivera linear P-stability of finite groups, free-product permanence of P-stability, and Philip Hall's solvable sofic non-P-stable witness. (9 declarations; Glebsky & Rivera 2009; Arzhantseva & Păunescu 2015; Becker, Lubotzky & Thom 2019; Hall 1954)

**Sources**: [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Glebsky & Rivera 2009](https://doi.org/10.11650/twjm/1500405351), *Almost Solutions of Equations in Permutations*; [Arzhantseva & Păunescu 2015](https://doi.org/10.1016/j.jfa.2015.02.013), *Almost commuting permutations are near commuting permutations*; [Becker, Lubotzky & Thom 2019](https://doi.org/10.1215/00127094-2019-0024), *Stability and invariant random subgroups*; [Hall 1954](https://doi.org/10.1112/plms/s3-4.1.419), *Finiteness conditions for soluble groups*


### Partial Left Actions, Homogeneous Local $G$-Spaces, and Canonical Local Measures

`PaperLib.GroupTheory.Sofic.PartialAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/PartialAction.lean) · 57 public theorems · 19 definitions · 947 lines

Following Bowen and Burton (2023) and Bowen (2024, Section 2), this module develops homogeneous local $G$-spaces (`PartialLeftAction`, `PartialLeftAction.Chart`, `PartialLeftAction.IsHomogeneous`), canonical Borel volumes (`PartialLeftAction.canonicalVol`), the bundled carrier `LocalGSpace`, and positive/negative witnesses.

**Main declarations**

- `PartialLeftAction`, `PartialLeftAction.sliceDom`, `PartialLeftAction.sliceHomeomorph`, `PartialLeftAction.ofMulAction`, `PartialLeftAction.restrictOpen`, `PartialLeftAction.act_restrictOpen_coe`, `PartialLeftAction.Chart`, `PartialLeftAction.Chart.restrict`, `PartialLeftAction.IsHomogeneous`, `PartialLeftAction.isHomogeneous_iff`, `PartialLeftAction.IsHomogeneous.locallyCompactSpace`, `PartialLeftAction.isHomogeneous_ofMulAction_self`, `PartialLeftAction.chartMeasure`, `PartialLeftAction.canonicalVol`, `PartialLeftAction.canonicalVol_chart_apply`, `PartialLeftAction.canonicalVol_chart_apply_act`, `PartialLeftAction.eq_canonicalVol_of_chart_eq`, `PartialLeftAction.canonicalVol_smul`, `PartialLeftAction.isFiniteMeasureOnCompacts_canonicalVol`, `PartialLeftAction.canonicalVol_univ_pos_of_nonempty`, `PartialLeftAction.canonicalVol_singleton_eq_zero`, `PartialLeftAction.isAtomless_canonicalVol`, `PartialLeftAction.canonicalVol_act_image_eq_smul`, `PartialLeftAction.canonicalVol_act_image`, `PartialLeftAction.canonicalVol_ofMulAction_self`, `LocalGSpace`, `LocalGSpace.dom`, `LocalGSpace.act`, `LocalGSpace.sliceDom`, `LocalGSpace.vol`, `LocalGSpace.vol_univ_pos`, `LocalGSpace.isAtomless_vol`, `LocalGSpace.vol_act_image`, `LocalGSpace.ofGroup`, `PartialLeftAction.unitIntervalPartialAction`, `PartialLeftAction.isHomogeneous_unitIntervalPartialAction`, `PartialLeftAction.not_global_unitIntervalPartialAction`, `PartialLeftAction.trivialCircleAction`, `PartialLeftAction.not_isHomogeneous_trivialCircleAction`.

**Literature-linked results**

- *theorem, broader than source* — Proves slice homeomorphism, open restriction, local compactness, and invariance properties of canonical local volumes. (57 declarations; Exel 1998; Kellendonk & Lawson 2004; Bowen 2009)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Exel 1998](https://doi.org/10.1090/s0002-9939-98-04575-4), *Partial actions of groups and actions of inverse semigroups*; [Kellendonk & Lawson 2004](https://doi.org/10.1142/s0218196704001657), *Partial actions of groups*; [Bowen 2009](https://doi.org/10.1090/s0894-0347-09-00637-7), *Measure conjugacy invariants for actions of countable sofic groups*


### Permanence of Sofic Groups, the Elek–Szabó Extension Theorem, and Class Separation

`PaperLib.GroupTheory.Sofic.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/Permanence.lean) · 31 public theorems · 3 definitions · 959 lines

This module establishes the fundamental permanence properties of the class of sofic groups (`Group.IsSofic`), proves the Elek–Szabó extension theorem for finite-index subgroups and normal subgroups with Følner or discrete amenable quotients, deduces the Gromov–Weiss theorem that every group admitting Følner sets and every discrete amenable group (hence every commutative group) is sofic, and separates the class of sofic groups strictly from both discrete amenable groups and residually finite groups via $\mathbb{Q}_{\mathrm{mult}} \times F_2$.

**Main declarations**

- `Group.IsSofic.of_injective`, `Group.IsSofic.subgroup`, `Subgroup.instIsSofic`, `MulEquiv.isSofic`, `MulEquiv.isSofic_iff`, `Group.isSofic_of_forall_fg_subgroup`: injective-homomorphism, subgroup, isomorphism, and local finitely-generated subgroup permanence.
- `Group.IsSofic.prod`, `Group.instIsSoficProd`, `Group.IsSofic.pi`, `Group.instIsSoficPi`, `Group.isSofic_of_forall_ne_one_exists_monoidHom`: binary direct products, finite indexed direct products, and residual soficity.
- `Group.isSofic_of_finite`, `Group.instIsSoficOfFinite`, `Group.isSofic_of_residuallyFinite`, `Group.instIsSoficOfResiduallyFinite`, `FreeGroup.instIsSofic`, `IsFreeGroup.isSofic`, `Group.instIsSoficOfIsFreeGroup`: soficity of finite groups, residually finite groups, and free groups of arbitrary rank.
- `Group.IsSofic.of_finiteIndex`, `Group.isSofic_iff_of_finiteIndex`, `Group.isSofic_of_finite_quotient`: finite-index subgroup equivalence for soficity without normality assumptions.
- `Group.isSofic_of_normal_hasFoelnerSets_quotient`, `Group.isSofic_of_normal_amenable_quotient`, `Group.isSofic_of_shortExact_hasFoelnerSets`, `Group.isSofic_of_shortExact_amenable`, `Group.isSofic_of_shortExact_finite`: Elek–Szabó quotient and short-exact-sequence extension theorems for Følner, discrete amenable, and finite quotients.
- `SemidirectProduct.finiteIndex_range_inl`, `SemidirectProduct.disjoint_range_inl_range_inr`, `SemidirectProduct.isSofic_of_hasFoelnerSets`, `SemidirectProduct.isSofic_of_amenable`, `SemidirectProduct.isSofic`, `SemidirectProduct.instIsSoficOfFinite`: structural subgroup properties and soficity of semidirect products $N \rtimes_\varphi H$.
- `Group.isSofic_of_hasFoelnerSets`, `Group.isSofic_of_amenable`, `Group.instIsSoficOfCommGroup`, `Group.isSofic_multiplicative_int`, `Group.isSofic_multiplicative_rat`: soficity of groups admitting Følner sets, discrete amenable groups, and commutative groups.
- `Group.isSofic_prod_multiplicative_rat_freeGroup_fin_two`, `Group.not_amenable_prod_multiplicative_rat_freeGroup_fin_two`, `Group.not_residuallyFinite_prod_multiplicative_rat_freeGroup_fin_two`, `Group.exists_isSofic_not_amenable_not_residuallyFinite`: strict class separation witnessing a discrete group that is sofic yet neither amenable nor residually finite.

**Literature-linked results**

- *theorem, exact match* — Proves subgroup/product/residual/local permanence, the Elek–Szabó amenable-quotient extension theorem, Gromov–Weiss soficity of amenable groups, and class separation. (31 declarations; Elek & Szabó 2006; Gromov 1999; Weiss 2000; Pestov 2008)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Elek & Szabó 2006](https://doi.org/10.1515/jgt.2006.011), *On sofic groups*; [Gromov 1999](https://doi.org/10.1007/pl00011162), *Endomorphisms of symbolic algebraic varieties*; [Weiss 2000](https://openalex.org/W157806836), *Sofic Groups and Dynamical Systems*; [Pestov 2008](https://doi.org/10.2178/bsl/1231081461), *Hyperlinear and Sofic Groups: A Brief Guide*


### Universal Sofic Ultraproducts and Free-Trace Sofic Representations

`PaperLib.GroupTheory.Sofic.Ultraproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/Ultraproduct.lean) · 110 public theorems · 20 definitions · 987 lines

This module develops compact-interval real ultralimit calculus over arbitrary index types, constructs the metric ultraproduct `UniversalSoficGroup ω n` of finite symmetric groups `Equiv.Perm (Fin (n i))` along an ultrafilter `ω : Ultrafilter ι` with its bi-invariant Hamming metric, normalized trace, and isometric amplification homomorphisms, and formalizes free-trace homomorphisms (`UniversalSoficGroup.IsFreeTraceHom`), bundled free-trace sofic representations (`SoficRep`), their amplification-conjugation quotient space (`SoficRepSpace`), and the ultraproduct characterization of countable sofic groups.

**Main declarations**

- `Ultrafilter.tendsto_limUnder_of_eventually_mem_Icc`, `Ultrafilter.limUnder_mem_Icc_of_eventually_mem_Icc`, `Ultrafilter.limUnder_const`, `Ultrafilter.limUnder_congr`, `Ultrafilter.limUnder_eq_iff_tendsto`, `Ultrafilter.limUnder_add`, `Ultrafilter.limUnder_sub`, `Ultrafilter.limUnder_mul`, `Ultrafilter.limUnder_const_mul`, `Ultrafilter.limUnder_le_of_eventually_mem_Icc`, `Ultrafilter.exists_isFree_nat`, `Ultrafilter.exists_not_isFree_nat`: compact-interval real ultralimit calculus and free/principal ultrafilter witnesses on `ℕ`.
- `PermSeq`, `UniversalSoficGroup`, `UniversalSoficGroup.seqDist`, `UniversalSoficGroup.instGroup`, `UniversalSoficGroup.instMetricSpace`, `UniversalSoficGroup.tr`, `UniversalSoficGroup.one_sub_tr_inv_mul_eq_dist`, `UniversalSoficGroup.tr_mk_eq_limUnder`, `UniversalSoficGroup.amplifyHom`, `UniversalSoficGroup.isometry_amplifyHom`, `UniversalSoficGroup.amplifyHom_injective`, `UniversalSoficGroup.nontrivial_of_eventually_two_le`: the universal sofic group, its diameter-`≤ 1` bi-invariant metric and trace, isometric amplification, and nontriviality.
- `UniversalSoficGroup.IsFreeTraceHom`, `SoficRep`, `SoficRep.amplify`, `SoficRep.conj`, `SoficRep.AmplificationStep`, `SoficRep.AmplificationEquiv`, `SoficRepSpace`, `SoficRepSpace.mk_eq_of_amplificationEquiv`: free-trace homomorphisms, bundled sofic representations, amplification-conjugation steps/equivalence, and quotient space.
- `permTwoDiagHom`, `permTwoSoficRep`, `UniversalSoficGroup.IsFreeTraceHom.isSofic`, `SoficRep.isSofic`, `Group.isSofic_of_nonempty_soficRep`, `Group.IsSofic.nonempty_soficRep`, `Group.isSofic_iff_nonempty_soficRep`: nontrivial `Equiv.Perm (Fin 2)` witnesses and the ultraproduct soficity criterion.

**Literature-linked results**

- *theorem, exact match* — Proves bounded ultralimit calculus, bi-invariant Hamming metric axioms on UniversalSoficGroup, and the ultraproduct embedding criterion for soficity. (110 declarations; Elek & Szabó 2005; Pestov 2008)

**Sources**: [Capraro & Lupini 2015](https://doi.org/10.1007/978-3-319-19333-5), *Introduction to Sofic and Hyperlinear Groups and Connes' Embedding Conjecture*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Elek & Szabó 2005](https://doi.org/10.1007/s00208-005-0640-8), *Hyperlinearity, essentially free actions and L2-invariants. The sofic property*; [Pestov 2008](https://doi.org/10.2178/bsl/1231081461), *Hyperlinear and Sofic Groups: A Brief Guide*


