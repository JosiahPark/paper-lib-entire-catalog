# Category

Area `PaperLib.Topology.Category` of DeepMind's PaperLib: 10 modules, 401 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrownInverseLimit` | 42 | Near-Homeomorphisms and Morton Brown's Inverse Limit Approximation Theorem |
| `DirectedInverseLimit` | 60 | Directed Inverse Limits of Topological Spaces |
| `FiniteFiberLimit` | 24 | Finite-Fiber Lifting and Surjectivity of Inverse Limits |
| `InverseLimit` | 47 | Sequential Inverse Limits and Categorical Limit Cones |
| `InverseLimitCover` | 8 | Directed Inverse Limit Projections and Open-Cover Refinements |
| `InverseSeq` | 31 | Countable Inverse Sequences, Iterated Bonding Maps, and Cofiltered Pro-Objects |
| `LadderHom` | 41 | Ladder Morphisms and Induced Pro-Morphisms |
| `LimitMap` | 23 | Induced Sequential Limit Maps of Ladder Morphisms and Real Tower Limits |
| `ZigzagIso` | 70 | Morita Zigzag Pro-Isomorphisms and Categorical Pro-Isomorphisms |
| `ZigzagLimit` | 55 | Inverse Limit Homeomorphisms and Separation Witnesses for Zigzag Pro-Isomorphisms |

### Near-Homeomorphisms and Morton Brown's Inverse Limit Approximation Theorem

`PaperLib.Topology.Category.BrownInverseLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/BrownInverseLimit.lean) · 42 public theorems · 4 definitions · 861 lines

This module formalizes *near-homeomorphisms*—continuous maps uniformly approximable by homeomorphisms at every positive metric scale—together with Morton Brown's 1960 approximation theorem (*Proc. Amer. Math. Soc.* **11** (1960), Theorem 4) for countable sequential inverse limits and directed inverse systems possessing a cofinal countable spine.

**Main declarations**

- `Topology.IsNearHomeomorph`, `Homeomorph.isNearHomeomorph`, `Topology.IsNearHomeomorph.comp`, `Topology.IsNearHomeomorph.surjective`: near-homeomorphisms, uniform closure, composition, and surjectivity on compact spaces.
- `Topology.collapseHalfIcc`, `Topology.isNearHomeomorph_collapseHalfIcc`, `Topology.tentIcc`, `Topology.not_isNearHomeomorph_tentIcc`: nontrivial positive and negative witnesses on $[0, 1]$.
- `Topology.InverseLimit.surjective_proj`, `Topology.InverseLimit.exists_homeomorph_and_proj_isNearHomeomorph`, `Topology.InverseLimit.homeomorph_of_isNearHomeomorph`, `Topology.InverseLimit.exists_homeomorph_of_isNearHomeomorph_conj`: Brown's approximation theorem and coordinate surjectivity for sequential inverse limits.
- `Topology.DirectedInverseLimit.cofinalSeqHomeomorph`, `Topology.DirectedInverseLimit.exists_homeomorph_of_cofinal_isNearHomeomorph`: sequential reduction and Brown's theorem for cofinally countable directed inverse systems.

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; Engelking 1989, *General Topology*; [Brown 1960](https://doi.org/10.1090/s0002-9939-1960-0115157-4), *Some Applications of an Approximation Theorem for Inverse Limits*


### Directed Inverse Limits of Topological Spaces

`PaperLib.Topology.Category.DirectedInverseLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/DirectedInverseLimit.lean) · 60 public theorems · 13 definitions · 850 lines

This module develops concrete topological inverse limits $\varprojlim_{\gamma \in \Gamma} P_\gamma$ of inverse systems $(P_\gamma, f_{\gamma_1 \le \gamma_2})$ indexed by arbitrary preorders and directed preorders $\Gamma$, extending the sequential $\mathbb{N}$-indexed theory in `PaperLib.Topology.Category.InverseLimit`.

**Main declarations**

- `Topology.DirectedInverseLimitSet` and `Topology.DirectedInverseLimit`: the coherent thread subset of $\prod_{\gamma \in \Gamma} P_\gamma$ and its subtype carrier with inherited subspace topology and Hausdorff separation (`Topology.DirectedInverseLimit.instTopologicalSpace`, `Topology.DirectedInverseLimit.instT2Space`).
- `Topology.DirectedInverseLimit.bond`, `Topology.DirectedInverseLimit.proj`, `Topology.DirectedInverseLimit.isInducing_val`, `Topology.DirectedInverseLimit.isEmbedding_val`, and `Topology.DirectedInverseLimit.continuous_proj`: coherence, coordinate projections, and embedding into the product space.
- `Topology.isClosed_directedInverseLimitSet`, `Topology.compactSpace_directedInverseLimit`, and `Topology.nonempty_directedInverseLimit`: closedness in the product, Tychonoff compactness, and nonemptiness for continuous inverse systems of compact Hausdorff spaces.
- `Topology.DirectedInverseLimit.restrict`, `Topology.DirectedInverseLimit.cofinalExtend`, `Topology.DirectedInverseLimit.cofinalEquiv`, and `Topology.DirectedInverseLimit.cofinalHomeomorph`: cofinal restriction homeomorphism for arbitrary topological inverse systems over directed preorders.
- `Topology.DirectedInverseLimit.lift`, `Topology.DirectedInverseLimit.lift_unique`, `Topology.DirectedInverseLimit.existsUnique_lift`, `Topology.DirectedInverseLimit.continuous_lift_iff`, `Topology.DirectedInverseLimit.continuous_lift`, `Topology.DirectedInverseLimit.surjective_lift`, and `Topology.DirectedInverseLimit.liftHomeomorph`: universal cone lifts from a space $Z$, surjectivity from a compact space via the finite intersection property, and induced homeomorphisms.
- `Topology.quotientKerHomeomorphOfSurjective` and `Topology.DirectedInverseLimit.quotientKerHomeomorph`: compact-to-Hausdorff fibre-quotient homeomorphisms `Quotient (Setoid.ker g) ≃ₜ Y` and their specialization to compatible lifts.
- `Topology.DirectedInverseLimit.equivConst`, `Topology.DirectedInverseLimit.homeomorphConst`, `Topology.DirectedInverseLimit.instNontrivialConst`, and concrete positive and sharpness witnesses on `Bool` and `ℕ`.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Stone 1979](https://doi.org/10.1016/0016-660x(79)90008-4), *Inverse limits of compact spaces*


### Finite-Fiber Lifting and Surjectivity of Inverse Limits

`PaperLib.Topology.Category.FiniteFiberLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/FiniteFiberLimit.lean) · 24 public theorems · 6 definitions · 637 lines

This module establishes König-type lifting and Mittag–Leffler finite-fiber surjectivity criteria for morphisms of inverse systems and inverse limits across three layers, universe-polymorphically and strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Sequential finite-fiber lifting**: coherent lifting of threads and surjectivity of induced maps between countable inverse sequences of arbitrary types (`exists_coherent_lift_of_finite_fibers`, `surjective_limit_of_finite_fibers`), together with induced maps `InverseLimit.liftMap` on `_root_.Topology.InverseLimit` and finite-fiber / finite-stage surjectivity theorems.
2. **Directed-preorder finite-fiber lifting**: induced maps `DirectedInverseLimit.liftMap` between inverse systems over arbitrary preorders and surjectivity theorems for directed preorders (`DirectedInverseLimit.exists_lift_of_finite_fibers`, `DirectedInverseLimit.surjective_liftMap_of_finite_fibers`, `DirectedInverseLimit.surjective_liftMap_of_finite`).
3. **Sequential `R`-linear projective limits and sharpness**: `SeqProjLim` as an `R`-submodule of coherent threads over an arbitrary semiring `R`, coordinate evaluation `SeqProjLim.eval`, induced linear maps `SeqProjLim.map`, injectivity, the fiber–kernel equivalence `finite_fiber_iff_finite_ker`, finite-kernel and finite-level surjectivity, and an unconditional infinite-kernel counterexample `not_surjective_seqProjLim_intDouble_zmodThree`.

**Main definitions**

- `PaperLib.Topology.InverseLimit.liftMap`: induced map between sequential inverse limits `InverseLimit C → InverseLimit D`.
- `PaperLib.Topology.DirectedInverseLimit.liftMap`: induced map between directed inverse limits `DirectedInverseLimit P f → DirectedInverseLimit Q g`.
- `PaperLib.Topology.SeqProjLim`: sequential `R`-linear projective limit submodule of coherent threads.
- `PaperLib.Topology.SeqProjLim.eval`: coordinate evaluation `SeqProjLim M f →ₗ[R] M n`.
- `PaperLib.Topology.SeqProjLim.map`: induced `R`-linear map `SeqProjLim M f →ₗ[R] SeqProjLim N g`.

**Main results**

- `PaperLib.Topology.exists_coherent_lift_of_finite_fibers` and `PaperLib.Topology.surjective_limit_of_finite_fibers`: sequential lifting and surjectivity on coherent-thread subtypes.
- `PaperLib.Topology.InverseLimit.exists_lift_of_finite_fibers`, `PaperLib.Topology.InverseLimit.surjective_liftMap_of_finite_fibers`, and `PaperLib.Topology.InverseLimit.surjective_liftMap_of_finite`: finite-fiber and finite-stage surjectivity on `InverseLimit`.
- `PaperLib.Topology.DirectedInverseLimit.exists_lift_of_finite_fibers`, `PaperLib.Topology.DirectedInverseLimit.surjective_liftMap_of_finite_fibers`, and `PaperLib.Topology.DirectedInverseLimit.surjective_liftMap_of_finite`: finite-fiber and finite-stage surjectivity on `DirectedInverseLimit`.
- `PaperLib.Topology.SeqProjLim.map_injective`, `PaperLib.Topology.finite_fiber_iff_finite_ker`, `PaperLib.Topology.SeqProjLim.map_surjective_of_finite_ker`, and `PaperLib.Topology.SeqProjLim.map_surjective_of_finite`: injectivity, fiber–kernel equivalence, and finite-kernel surjectivity for `SeqProjLim`.
- `PaperLib.Topology.not_surjective_seqProjLim_intDouble_zmodThree`: unconditional counterexample on `(ℤ, 2 * ·) → (ZMod 3, 2 * ·)` showing that finite-fiber / finite-kernel hypotheses cannot be omitted.

**Literature-linked results**

- *theorem, close match* — Proves sequential and directed finite-fiber König lifting and Mittag-Leffler surjectivity, R-linear projective limit injectivity and finite-kernel surjectivity, and the infinite-kernel counterexample from the ℤ-doubling tower to ZMod 3. (24 declarations; Engelking 1989; Bourbaki 1966; Mardešić & Segal 1982)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*


### Sequential Inverse Limits and Categorical Limit Cones

`PaperLib.Topology.Category.InverseLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/InverseLimit.lean) · 47 public theorems · 15 definitions · 558 lines

This module formalizes concrete sequential inverse limits $\varprojlim C$ of countable inverse sequences $C = (C_n, f_n)_{n \in \mathbb{N}}$, coordinate projections, universal cone lifts, explicit categorical limit cones in `Type u` and `TopCat.{u}`, canonical equivalences and homeomorphisms with sections, categorical limits, and constant towers, and Hausdorff, compactness, and nonemptiness theorems for sequential inverse limits of compact Hausdorff spaces and finite types.

**Main declarations**

- `Topology.InverseLimit`: the sequential inverse limit $\varprojlim C$ of coherent threads $x \in \prod_{n \in \mathbb{N}} C_n$ satisfying $f_n(x_{n+1}) = x_n$ for all $n \in \mathbb{N}$.
- `Topology.InverseLimit.proj`, `Topology.InverseLimit.bond_proj`, `Topology.InverseLimit.bondingMap_proj`, and `Topology.InverseLimit.forall_bond_eq_iff_forall_bondingMap_eq`: coordinate projections and the equivalence between single-step coherence and multi-step coherence over $(\mathbb{N}, \le)$.
- `Topology.InverseLimit.lift`, `Topology.InverseLimit.lift_unique`, and `Topology.InverseLimit.existsUnique_lift`: universal cone lifts into `Topology.InverseLimit` and their existence and uniqueness.
- `Topology.InverseLimit.equivSections`, `Topology.InverseLimit.typeCone`, `Topology.InverseLimit.isLimitTypeCone`, `Topology.InverseLimit.equivOfIsLimit`, and `Topology.InverseLimit.equivTypeLimit`: canonical bijections with `C.typeDiagram.sections` and categorical limits of `C.typeDiagram` in `Type u`.
- `Topology.InverseLimit.instTopologicalSpace`, `Topology.InverseLimit.isInducing_val`, `Topology.InverseLimit.isEmbedding_val`, `Topology.InverseLimit.continuous_proj`, `Topology.InverseLimit.continuous_lift_iff`, `Topology.InverseLimit.continuous_lift`, and `Topology.InverseLimit.homeomorphSections`: subspace topology, embedding into the countable product, universal continuity property, and homeomorphism with sections of `C.typeDiagram`.
- `Topology.InverseLimit.topCone`, `Topology.InverseLimit.isLimitTopCone`, `Topology.InverseLimit.homeomorphOfIsLimit`, and `Topology.InverseLimit.homeomorphTopLimit`: explicit categorical limit cone in `TopCat.{u}` and canonical homeomorphisms with categorical limits of `C.topDiagram hC`.
- `Topology.InverseLimit.equivConst`, `Topology.InverseLimit.instNontrivialConst`, and `Topology.InverseLimit.homeomorphConst`: canonical bijection, nontriviality witness, and homeomorphism for constant inverse sequences `Topology.InverseSeq.const X`.
- `Topology.InverseLimit.instT2Space`, `Topology.InverseLimit.isClosed_setOf_forall_bond_eq`, `Topology.InverseLimit.compactSpace_of_compact_t2`, `Topology.InverseLimit.nonempty_of_compact_t2`, and `Topology.InverseLimit.nonempty_of_finite`: Hausdorffness, closedness in the product, compactness, and Kőnig-type nonemptiness of sequential inverse limits.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Stone 1979](https://doi.org/10.1016/0016-660x(79)90008-4), *Inverse limits of compact spaces*


### Directed Inverse Limit Projections and Open-Cover Refinements

`PaperLib.Topology.Category.InverseLimitCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/InverseLimitCover.lean) · 8 public theorems · 0 definitions · 406 lines

This module proves surjectivity of coordinate projections for surjective compact Hausdorff directed inverse systems, establishes Goodwyn's open-cover preimage refinement lemma (Goodwyn 1971, Lemma 3) for directed inverse limits of compact Hausdorff spaces, and gives Waterhouse's non-Hausdorff counterexample showing that the Hausdorff hypothesis cannot be omitted.

**Main declarations**

- `Topology.DirectedInverseLimit.self_eq_id_of_surjective`: in a composable inverse system, any surjective self-bonding map $f_{\gamma \le \gamma}$ equals the identity.
- `Topology.DirectedInverseLimit.surjective_proj`: every coordinate projection $\pi_\gamma$ of a continuous composable inverse system of compact Hausdorff spaces over a directed preorder with surjective bonding maps is surjective.
- `Topology.DirectedInverseLimit.exists_openCover_preimage_refinement`, `Topology.DirectedInverseLimit.exists_openCover_preimage_refinement_of_nonempty`, `Topology.DirectedInverseLimit.exists_openCover_preimage_refinement_of_surjective`, `Topology.DirectedInverseLimit.exists_openCover_preimage_refinement_finset`, and `Topology.DirectedInverseLimit.exists_openCover_preimage_refinement_finset_of_surjective`: Goodwyn's open-cover preimage refinement theorem, lifting any open cover of $\varprojlim_{\gamma \in \Gamma} P_\gamma$ to a finite open cover of a single stage $P_\gamma$.
- `Topology.DirectedInverseLimit.exists_not_surjective_proj_non_t2`: Waterhouse's non-Hausdorff counterexample on $\Gamma = \mathrm{Finset}(\mathbb{R})$ and $P_F = (F \hookrightarrow \mathbb{N})$ with the indiscrete topology, showing that dropping $T_2$ allows surjective continuous functorial bonding maps between nonempty compact spaces whose inverse limit is empty.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Goodwyn 1971](https://doi.org/10.1090/s0002-9947-1971-0283782-8), *The Product Theorem for Topological Entropy*; [Waterhouse 1972](https://doi.org/10.1090/s0002-9939-1972-0309047-x), *An empty inverse limit*; [Stone 1979](https://doi.org/10.1016/0016-660x(79)90008-4), *Inverse limits of compact spaces*


### Countable Inverse Sequences, Iterated Bonding Maps, and Cofiltered Pro-Objects

`PaperLib.Topology.Category.InverseSeq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/InverseSeq.lean) · 31 public theorems · 12 definitions · 383 lines

This module formalizes countable inverse sequences (towers) $C = (C_n, f_n)_{n \in \mathbb{N}}$ of types and topological spaces, iterated multi-step bonding maps $f_{n,m} \colon C_m \to C_n$ for $n \le m$, constant, truncated, and telescoped inverse sequences, and canonical bridges to Mathlib's `InverseSystem` over $(\mathbb{N}, \le)$, cofiltered diagrams in `Type u` and `TopCat.{u}` indexed by $\mathbb{N}^{\mathrm{op}}$ and `AsSmall.{u} ℕᵒᵖ`, and pro-objects in `TauCeti.Pro (Type u)` and `TauCeti.Pro TopCat.{u}`.

**Main declarations**

- `Topology.InverseSeq`: countable inverse sequences $(C_n, f_n)_{n \in \mathbb{N}}$ of `Type u` objects with single-step bonding maps, together with `Topology.InverseSeq.const` and `Topology.InverseSeq.instNontrivial`.
- `Topology.InverseSeq.bondingMap`: iterated multi-step bonding maps $f_{n,m} \colon C_m \to C_n$ for $n \le m$, satisfying `Topology.InverseSeq.bondingMap_self`, `Topology.InverseSeq.bondingMap_succ_right`, `Topology.InverseSeq.bondingMap_succ`, `Topology.InverseSeq.bondingMap_comp`, `Topology.InverseSeq.bondingMap_succ_left`, and `Topology.InverseSeq.const_bondingMap`.
- `Topology.InverseSeq.instInverseSystem`: every `Topology.InverseSeq` forms a Mathlib `InverseSystem` over $(\mathbb{N}, \le)$ via `Topology.InverseSeq.bondingMap`.
- `Topology.InverseSeq.continuous_bondingMap` and `Topology.InverseSeq.continuousBondingMap`: continuity and bundled `ContinuousMap` multi-step bonding maps when all single-step bonding maps are continuous.
- `Topology.InverseSeq.typeDiagram`, `Topology.InverseSeq.smallTypeDiagram`, and `Topology.InverseSeq.toProType`: cofiltered diagrams $\mathbb{N}^{\mathrm{op}} \to \mathsf{Type}_u$ and $\mathrm{AsSmall}_u(\mathbb{N}^{\mathrm{op}}) \to \mathsf{Type}_u$ and the associated pro-object in `TauCeti.Pro (Type u)`.
- `Topology.InverseSeq.topDiagram`, `Topology.InverseSeq.smallTopDiagram`, and `Topology.InverseSeq.toProTop`: cofiltered diagrams $\mathbb{N}^{\mathrm{op}} \to \mathsf{Top}_u$ and $\mathrm{AsSmall}_u(\mathbb{N}^{\mathrm{op}}) \to \mathsf{Top}_u$ and the associated pro-object in `TauCeti.Pro TopCat.{u}`.
- `Topology.InverseSeq.truncate` and `Topology.InverseSeq.telescope`: index-shifted truncation and strictly monotone telescoping of inverse sequences, together with multi-step bonding map formulas and continuity preservation.

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; Engelking 1989, *General Topology*


### Ladder Morphisms and Induced Pro-Morphisms

`PaperLib.Topology.Category.LadderHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/LadderHom.lean) · 41 public theorems · 10 definitions · 653 lines

This module formalizes ladder morphisms $L = (m, n, d) \colon C \to D$ between countable inverse sequences, their identity and composition laws, canonical cone lifts and functorial induced morphisms in `TauCeti.Pro (Type u)` and `TauCeti.Pro TopCat.{u}`, and concrete non-identity integer tower witnesses.

**Main declarations**

- `Topology.LadderHom`: ladder morphisms $L = (m, n, d)$ between inverse sequences `C` and `D`, with strictly increasing index sequences $m, n \colon \mathbb{N} \to \mathbb{N}$ and commuting level maps $d_k \colon C_{m(k)} \to D_{n(k)}$.
- `Topology.LadderHom.d_comp_bondingMap`: multi-step ladder square commutativity $d_j \circ f_{m(j), m(k)} = g_{n(j), n(k)} \circ d_k$ for $j \le k$.
- `Topology.LadderHom.id` and `Topology.LadderHom.comp`: identity and composition of ladder morphisms, together with `Topology.LadderHom.id_comp`, `Topology.LadderHom.comp_id_m`, `Topology.LadderHom.comp_id_n`, `Topology.LadderHom.comp_id_d`, and `Topology.LadderHom.continuous_comp_d`.
- `Topology.LadderHom.proTypeCone` and `Topology.LadderHom.toProTypeHom`: canonical cone and induced pro-morphism in `TauCeti.Pro (Type u)`, satisfying `Topology.LadderHom.toProTypeHom_π`, `Topology.LadderHom.id_toProTypeHom`, and `Topology.LadderHom.comp_toProTypeHom`.
- `Topology.LadderHom.proTopCone` and `Topology.LadderHom.toProTopHom`: canonical cone and induced pro-morphism in `TauCeti.Pro TopCat.{u}` for continuous inverse sequences and continuous level maps, satisfying `Topology.LadderHom.toProTopHom_π`, `Topology.LadderHom.id_toProTopHom`, and `Topology.LadderHom.comp_toProTopHom`.
- `Topology.dyadicIntSeq`, `Topology.quadricIntSeq`, `Topology.dyadicIntSeq_ne_quadricIntSeq`, and `Topology.dyadicToQuadricLadder`: distinct integer towers on $\mathbb{Z}$ and a non-identity ladder morphism between them.

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Morita 1975](https://doi.org/10.4064/fm-86-3-251-259), *On shapes of topological spaces*


### Induced Sequential Limit Maps of Ladder Morphisms and Real Tower Limits

`PaperLib.Topology.Category.LimitMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/LimitMap.lean) · 23 public theorems · 4 definitions · 302 lines

This module formalizes the induced maps $\Phi_L \colon \varprojlim C \to \varprojlim D$ on sequential inverse limits associated to ladder morphisms $L = (m, n, d) \colon C \to D$, their target-index evaluations and functoriality with respect to identity and composition, their continuity and bundled `ContinuousMap` lifts for continuous bonding and level maps, and concrete sequential inverse limit witnesses on the halving and quartering real towers $(\mathbb{R}, x \mapsto x / 2)$ and $(\mathbb{R}, y \mapsto y / 4)$ as well as the dyadic and quadric integer towers and constant towers.

**Main declarations**

- `Topology.LadderHom.toLimitMap`: the induced map $\Phi_L \colon \varprojlim C \to \varprojlim D$ of a ladder morphism `L : LadderHom C D`, sending $x \in \varprojlim C$ coordinatewise to $j \mapsto g_{j, n(j)}(d_j(x_{m(j)}))$, together with `Topology.LadderHom.toLimitMap_apply`, `Topology.LadderHom.proj_comp_toLimitMap`, and `Topology.LadderHom.toLimitMap_apply_n`.
- `Topology.LadderHom.id_toLimitMap` and `Topology.LadderHom.comp_toLimitMap`: identity and composition functoriality of `Topology.LadderHom.toLimitMap`, together with pointwise forms `Topology.LadderHom.id_toLimitMap_apply` and `Topology.LadderHom.comp_toLimitMap_apply`.
- `Topology.LadderHom.continuous_toLimitMap` and `Topology.LadderHom.toContinuousLimitMap`: continuity and bundled `C(InverseLimit C, InverseLimit D)` induced limit map when all bonding maps of `D` and level maps of `L` are continuous, together with `Topology.LadderHom.id_toContinuousLimitMap` and `Topology.LadderHom.comp_toContinuousLimitMap`.
- `Topology.halvingRealSeq` and `Topology.quarteringRealSeq`: the halving and quartering real towers $(\mathbb{R}, x \mapsto x / 2)_{n \in \mathbb{N}}$ and $(\mathbb{R}, y \mapsto y / 4)_{n \in \mathbb{N}}$, shown distinct in `Topology.halvingRealSeq_ne_quarteringRealSeq` with continuous bonding maps and nontrivial sequential inverse limits `Topology.nontrivial_inverseLimit_halvingRealSeq` and `Topology.nontrivial_inverseLimit_quarteringRealSeq`.
- `Topology.subsingleton_inverseLimit_dyadicIntSeq`, `Topology.subsingleton_inverseLimit_quadricIntSeq`, `Topology.nontrivial_inverseLimit_const_bool`, and `Topology.nontrivial_inverseLimit_const_int`: single-point sequential inverse limits of the dyadic and quadric integer towers on $\mathbb{Z}$ contrasted with nontrivial sequential inverse limits of the constant towers on $\mathrm{Bool}$ and $\mathbb{Z}$.

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; Engelking 1989, *General Topology*


### Morita Zigzag Pro-Isomorphisms and Categorical Pro-Isomorphisms

`PaperLib.Topology.Category.ZigzagIso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/ZigzagIso.lean) · 70 public theorems · 13 definitions · 881 lines

This module formalizes Morita zigzag pro-isomorphisms $Z = (m, n, d, u)$ between countable inverse sequences, their underlying ladder morphisms, reflexivity, shifted symmetry, and interleaved transitivity, canonical truncation and telescoping zigzags, continuity preservation, the pro-isomorphism and topological pro-isomorphism relations, and induced categorical isomorphisms in `TauCeti.Pro (Type u)` and `TauCeti.Pro TopCat.{u}`.

**Main declarations**

- `Topology.ZigzagIso`: Morita zigzag pro-isomorphisms $Z = (m, n, d, u)$ between countable inverse sequences `C` and `D`, with strictly increasing index maps $m, n \colon \mathbb{N} \to \mathbb{N}$, downwards maps $d_k \colon C_{m(k)} \to D_{n(k)}$, and upwards maps $u_k \colon D_{n(k+1)} \to C_{m(k)}$ making every adjacent upper and lower triangle commute.
- `Topology.ZigzagIso.toLadderHom`, `Topology.ZigzagIso.d_comp_bondingMap`, and `Topology.ZigzagIso.u_comp_bondingMap`: underlying ladder morphism obtained by forgetting `u`, and multi-step commutativity of the downwards and upwards level maps.
- `Topology.ZigzagIso.refl`, `Topology.ZigzagIso.symm`, `Topology.ZigzagIso.transTargetStep`, and `Topology.ZigzagIso.trans`: identity, shifted symmetry, and interleaved composition of zigzag pro-isomorphisms.
- `Topology.ZigzagIso.truncate` and `Topology.ZigzagIso.telescope`: canonical zigzag pro-isomorphisms from `C` to its $p$-truncation `C.truncate p` and to any telescoping `C.telescope m hm`.
- `Topology.ZigzagIso.IsContinuous`: continuity predicate for a zigzag pro-isomorphism between topological inverse sequences, together with closure under `refl`, `symm`, `trans`, `truncate`, and `telescope`.
- `Topology.ZigzagIso.proTypeIso` and `Topology.ZigzagIso.proTopIso`: canonical categorical isomorphisms in `TauCeti.Pro (Type u)` and `TauCeti.Pro TopCat.{u}` induced by a (continuous) zigzag pro-isomorphism.
- `Topology.IsProIso` and `Topology.IsTopProIso`: set-theoretic and topological pro-isomorphism relations on countable inverse sequences, their equivalence properties, truncation and telescoping invariance, and induced categorical pro-isomorphisms.

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Morita 1975](https://doi.org/10.4064/fm-86-3-251-259), *On shapes of topological spaces*


### Inverse Limit Homeomorphisms and Separation Witnesses for Zigzag Pro-Isomorphisms

`PaperLib.Topology.Category.ZigzagLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Category/ZigzagLimit.lean) · 55 public theorems · 10 definitions · 530 lines

This module formalizes the induced bijections and homeomorphisms between sequential inverse limits associated to Morita zigzag pro-isomorphisms $Z = (m, n, d, u)$ between countable inverse sequences, the resulting sequential limit bijections and homeomorphisms for index-shifted truncations and strictly monotone telescopings, and concrete nontrivial positive and negative separation witnesses for set-theoretic and topological pro-isomorphism.

**Main declarations**

- `Topology.ZigzagIso.toLimitMap` and `Topology.ZigzagIso.invLimitMap`: forward and inverse sequential limit maps $\Phi_Z \colon \varprojlim C \to \varprojlim D$ and $\Psi_Z \colon \varprojlim D \to \varprojlim C$, shown mutually inverse in `Topology.ZigzagIso.invLimitMap_toLimitMap` and `Topology.ZigzagIso.toLimitMap_invLimitMap`.
- `Topology.ZigzagIso.limitEquiv` and `Topology.ZigzagIso.limitHomeomorph`: canonical bijection $\varprojlim C \simeq \varprojlim D$ and continuous homeomorphism $\varprojlim C \simeq_{\mathrm{t}} \varprojlim D$, with `refl`, `symm`, and `trans` laws.
- `Topology.IsProIso.nonempty_limitEquiv` and `Topology.IsTopProIso.nonempty_limitHomeomorph`: (topologically) pro-isomorphic inverse sequences have bijective (homeomorphic) inverse limits.
- `Topology.InverseLimit.equivTruncate`, `Topology.InverseLimit.homeomorphTruncate`, `Topology.InverseLimit.equivTelescope`, and `Topology.InverseLimit.homeomorphTelescope`: sequential limit bijections and homeomorphisms for `C.truncate p` and `C.telescope m hm`.
- `Topology.halvingQuarteringZigzag` and `Topology.halvingQuarteringHomeomorph`: non-identity continuous zigzag pro-isomorphism between `Topology.halvingRealSeq` and `Topology.quarteringRealSeq` and the induced homeomorphism between their inverse limits.
- `Topology.not_isProIso_const_of_finite_of_infinite`, `Topology.not_isTopProIso_const_of_finite_of_infinite`, `Topology.not_isProIso_const_fin_int`, `Topology.not_isTopProIso_const_fin_int`, `Topology.exists_nontrivial_isProIso_ne`, `Topology.exists_nontrivial_not_isProIso`, `Topology.exists_nontrivial_isTopProIso_ne`, and `Topology.exists_nontrivial_not_isTopProIso`: cardinality obstructions and joint nontrivial positive and negative separation witnesses for `Topology.IsProIso` and `Topology.IsTopProIso`.

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; Engelking 1989, *General Topology*; [Morita 1975](https://doi.org/10.4064/fm-86-3-251-259), *On shapes of topological spaces*


