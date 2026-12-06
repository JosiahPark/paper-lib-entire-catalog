# Proximity

Area `PaperLib.Topology.Proximity` of DeepMind's PaperLib: 7 modules, 359 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cech` | 97 | Čech Proximity Spaces and Proximal Continuity |
| `Descriptive` | 41 | Descriptive Proximity Spaces, Descriptive Intersection, and Function Families |
| `Efremovic` | 45 | Efremovič Proximity Spaces |
| `Group` | 33 | Proximal Groups, Induced Topological Groups, and Quotient Proximities |
| `Primal` | 61 | Primal Structures and Primal Topologies |
| `PrimalDiamond` | 53 | Primal–Ideal Duality, Primal Local Function Calculus, and Basis of $\tau^\diamond$ |
| `Product` | 29 | Leader Product Proximities and Compact Hausdorff Identification |

### Čech Proximity Spaces and Proximal Continuity

`PaperLib.Topology.Proximity.Cech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Proximity/Cech.lean) · 97 public theorems · 19 definitions · 927 lines

This module develops Čech (basic) proximity spaces on a type $X$ (omitting the strong Efremovič separation axiom), their basic relation and finite-union calculus, proximity neighborhoods, the induced Čech closure operator $\mathrm{cl}_\zeta(A) = \{x \in X \mid \{x\}\,\zeta\,A\}$ and induced topology $\tau_\zeta$, separatedness and its equivalence with the $T_1$ axiom on $\tau_\zeta$, the forgetful bridge from `EfremovicProximity` together with the metric-gap Efremovič proximity on `PseudoEMetricSpace`, canonical Čech proximity constructors (`discrete`, `indiscrete`, `comap`, and `ofTopologicalSpace`), proximally continuous maps, proximal homeomorphisms, bundled proximal equivalences `ProximalEquiv`, and concrete separation witnesses on $\mathbb{R}$.

**Main declarations**

- `CechProximity`: bundled Čech proximity relation on `Set X` (symmetry, binary-union distributivity, nonemptiness of related sets, and proximity of intersecting sets), with `@[ext]` and finite-union calculus (`biUnion_finset_right_iff`, `biUnion_finset_left_iff`).
- `CechProximity.IsNhds`, `CechProximity.closure`, `CechProximity.isCechClosureOp_closure`, `CechProximity.toTopologicalSpace`, `CechProximity.IsSeparated`, `CechProximity.isSeparated_iff_t1Space`: proximity neighborhoods, the induced Čech closure operator and topology $\tau_\zeta$, and equivalence between separatedness of $\zeta$ and `@T1Space X ζ.toTopologicalSpace`.
- `EfremovicProximity.toCechProximity`, `EfremovicProximity.ofPseudoEMetricSpace`: forgetful embedding of Efremovič proximities into Čech proximities preserving closure and induced topology, and the zero-infimum-edist Efremovič proximity on any `PseudoEMetricSpace` inducing the ambient closure and topology.
- `CechProximity.discrete`, `CechProximity.indiscrete`, `CechProximity.comap`, `CechProximity.ofTopologicalSpace`: canonical Čech proximity constructors and topology recovery on $T_1$ spaces.
- `CechProximity.IsProximalContinuous`, `CechProximity.IsProximalHomeomorph`, `ProximalEquiv`: proximally continuous maps, unbundled proximal homeomorphisms, and bundled proximal equivalences inducing closure-preserving maps and topological homeomorphisms.
- `CechProximity.ofTopologicalSpace_ne_ofNormalSpace_real`, `CechProximity.ofTopologicalSpace_ne_discrete_real`: separation witnesses on $\mathbb{R}$.

**Sources**: [Naimpally & Warrack 1970](https://doi.org/10.1017/cbo9780511569364), *Proximity Spaces*; Engelking 1989, *General Topology*; [Thron 1973](https://doi.org/10.1007/bf01431527), *Proximity structures and grills*


### Descriptive Proximity Spaces, Descriptive Intersection, and Function Families

`PaperLib.Topology.Proximity.Descriptive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Proximity/Descriptive.lean) · 41 public theorems · 4 definitions · 456 lines

This module develops descriptive proximity spaces induced by a feature map $\Phi : X \to F$ (Peters, 2007; Peters, İs, and Karaca), where two subsets $A, B \subseteq X$ are descriptively near whenever their feature images $\Phi(A)$ and $\Phi(B)$ intersect. Both the Čech proximity `CechProximity.ofFeature Φ` and the stronger Efremovič proximity `EfremovicProximity.ofFeature Φ` are constructed, along with the descriptive intersection $A \mathop{\cap_\Phi} B$, the Lodato transitivity property, characterizations of descriptive proximal continuity, pullbacks and subspaces, Cartesian-rectangle behavior under Leader products, the Peters–İs–Karaca proximity relation on families of maps, and a non-vacuity witness on $\mathbb{R}$ via the integer floor feature map.

**Main declarations**

- `CechProximity.ofFeature`, `CechProximity.ofFeature_def`, `CechProximity.rel_ofFeature_iff`: the feature-induced Čech descriptive proximity `(CechProximity.discrete F).comap Φ` with $A\,\delta_\Phi\,B \iff \Phi(A) \cap \Phi(B) \neq \emptyset$.
- `EfremovicProximity.ofFeature`, `EfremovicProximity.ofFeature_def`, `EfremovicProximity.rel_ofFeature_iff`, `EfremovicProximity.toCechProximity_ofFeature`: the feature-induced Efremovič descriptive proximity whose underlying Čech proximity agrees with `CechProximity.ofFeature Φ`.
- `CechProximity.descriptiveInter`, `CechProximity.descriptiveInter_def`, `CechProximity.mem_descriptiveInter_iff`, `CechProximity.nonempty_descriptiveInter_iff`, `CechProximity.rel_ofFeature_of_descriptiveInter_nonempty`: the descriptive intersection $A \mathop{\cap_\Phi} B = \{x \in A \cup B \mid \Phi(x) \in \Phi(A) \cap \Phi(B)\}$ and its nonemptiness equivalence with $A\,\delta_\Phi\,B$.
- `CechProximity.rel_ofFeature_lodato`: Lodato transitivity for feature-induced descriptive proximities.
- `CechProximity.isProximalContinuous_ofFeature_iff`, `CechProximity.isProximalContinuous_ofFeature_iff_forall_eq`, `CechProximity.comap_ofFeature`, `CechProximity.rel_prod_ofFeature_prod`: descriptive proximal continuity via feature-image nearness and fiber preservation, pullback and subspace descriptive proximities, and factorization on Cartesian rectangles under Leader products.
- `CechProximity.descriptiveMapRel`, `CechProximity.descriptiveMapRel_def`, `CechProximity.descriptiveMapRel_iff`: the descriptive proximity relation between families of maps $\Gamma_1, \Gamma_2 \subseteq Y^X$.
- `CechProximity.rel_ofFeature_intFloor_real`, `CechProximity.descriptiveInter_intFloor_real`, `CechProximity.ofFeature_intFloor_ne_discrete_real`: non-vacuity witnesses on $\mathbb{R}$ using $\lfloor \cdot \rfloor : \mathbb{R} \to \mathbb{Z}$.

**Sources**: [Naimpally & Warrack 1970](https://doi.org/10.1017/cbo9780511569364), *Proximity Spaces*; Engelking 1989, *General Topology*; [Di Concilio, Guadagni, Peters & Ramanna 2018](https://doi.org/10.1007/s11786-017-0328-y), *Descriptive Proximities. Properties and Interplay Between Classical Proximities and Overlap*; [Peters & Naimpally 2012](https://doi.org/10.1090/noti817), *Applications of Near Sets*; [Leader 1964](https://doi.org/10.1007/bf01360891), *On products of proximity spaces*


### Efremovič Proximity Spaces

`PaperLib.Topology.Proximity.Efremovic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Proximity/Efremovic.lean) · 45 public theorems · 8 definitions · 473 lines

This module develops Efremovič proximity spaces on a type $X$, their basic relation calculus and Efremovič splitting properties, proximity neighborhoods and the induced Kuratowski closure operator and topology $\tau_\delta$, the primal local function $A^\diamond(\delta, \mathcal{P})$ relative to a proximity and its agreement with the primal local function of the induced topology, canonical discrete and normal-space proximity instances, and separation witnesses on $\mathbb{R}$.

**Main declarations**

- `EfremovicProximity`: bundled Efremovič proximity relation on `Set X` (symmetry, finite-union distributivity, nonemptiness of related sets, proximity of intersecting sets, and Efremovič separation), with `@[ext]` and core calculus (`symm`, `union_iff`, `Rel.mono`, `empty_left`, `empty_right`, `exists_split`, `rel_of_rel_singleton_of_singleton_rel`).
- `EfremovicProximity.IsNhds`, `EfremovicProximity.closure`, `EfremovicProximity.isKuratowskiClosureOp_closure`, `EfremovicProximity.toTopologicalSpace`, `EfremovicProximity.isNhds_iff_mem_nhds`: proximity neighborhoods $\{x\} \not\delta U^c$, the induced Kuratowski closure operator $\mathrm{cl}_\delta(A) = \{x \in X \mid \{x\} \delta A\}$, and the induced topology $\tau_\delta$ whose neighborhood filters coincide with `EfremovicProximity.IsNhds`.
- `EfremovicProximity.IsLocallyInPrimal`, `EfremovicProximity.primalLocalFun`, `EfremovicProximity.primalLocalFun_eq_localFun`: the primal local function $A^\diamond(\delta, \mathcal{P})$ with respect to a proximity $\delta$ and primal $\mathcal{P}$, and its equality with `@Primal.localFun X δ.toTopologicalSpace P A`.
- `EfremovicProximity.discrete`, `EfremovicProximity.toTopologicalSpace_discrete`, `EfremovicProximity.ofNormalSpace`, `EfremovicProximity.toTopologicalSpace_ofNormalSpace_of_regularSpace`: canonical discrete and normal-space Efremovič proximities inducing the discrete and ambient topologies respectively (the latter under `[RegularSpace X]`).
- `EfremovicProximity.ofNormalSpace_ne_discrete_real`, `EfremovicProximity.primalLocalFun_ofNormalSpace_proper_real`: concrete separation and primal-local-function witnesses on $\mathbb{R}$.

**Sources**: [Naimpally & Warrack 1970](https://doi.org/10.1017/cbo9780511569364), *Proximity Spaces*; Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Janković & Hamlett 1990](https://doi.org/10.2307/2324512), *New Topologies from Old via Ideals*; [Thron 1973](https://doi.org/10.1007/bf01431527), *Proximity structures and grills*


### Proximal Groups, Induced Topological Groups, and Quotient Proximities

`PaperLib.Topology.Proximity.Group` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Proximity/Group.lean) · 33 public theorems · 6 definitions · 875 lines

This module develops **proximal groups** (and additive proximal groups) in the sense of Leader (1964) and Naimpally–Warrack: groups $G$ equipped with a Čech proximity $\zeta$ for which multiplication $G \times G \to G$ (with respect to the Leader binary product proximity $\zeta \times \zeta$) and inversion $G \to G$ are proximally continuous. We prove nearness preservation under pointwise set multiplication and inversion, construct bundled proximal equivalences for left and right translations and inversion, establish closure under subgroups, binary products, finite discrete, indiscrete, and compact Hausdorff normal-space proximities, prove that for Efremovič proximities the induced topology on a binary product agrees with the product topology so that every Efremovič proximal group is a topological group whose Hausdorff separation is characterized by $\{1\}\,\delta\,\{y\} \implies y = 1$, and construct surjective quotient proximities together with the quotient proximal group structure and the Third Isomorphism Theorem for proximal groups.

**Main declarations**

- `CechProximity.IsProximalGroup`, `CechProximity.IsAddProximalGroup`, `CechProximity.isProximalGroup_def`, `CechProximity.isProximalGroup_iff`, `CechProximity.IsProximalGroup.isProximalContinuous_mul`, `CechProximity.IsProximalGroup.isProximalContinuous_inv`, `CechProximity.IsProximalGroup.rel_mul`, `CechProximity.IsProximalGroup.rel_inv`: proximal groups, additive proximal groups, and nearness preservation under pointwise multiplication and inversion.
- `CechProximity.IsProximalGroup.proximalEquivMulLeft`, `CechProximity.IsProximalGroup.proximalEquivMulRight`, `CechProximity.IsProximalGroup.proximalEquivInv`: left and right translations and inversion as bundled `ProximalEquiv` self-equivalences.
- `CechProximity.IsProximalGroup.subgroup`, `CechProximity.IsProximalGroup.prod`, `CechProximity.IsProximalGroup.discrete`, `CechProximity.IsProximalGroup.indiscrete`, `CechProximity.IsProximalGroup.ofNormalSpace`: subgroup, product, finite discrete, indiscrete, and compact Hausdorff normal-space proximal groups.
- `EfremovicProximity.toTopologicalSpace_prod`, `CechProximity.IsProximalGroup.isTopologicalGroup`, `CechProximity.IsProximalGroup.t2Space_iff_rel_singleton_one`: agreement of the topology induced by the Leader binary product of Efremovič proximities with the topological product, the induced `IsTopologicalGroup` structure, and the $\{1\}$-nearness criterion for Hausdorffness.
- `CechProximity.quotient`, `CechProximity.isProximalContinuous_quotient`, `CechProximity.isProximalContinuous_quotient_iff`, `CechProximity.IsProximalGroup.quotient`, `CechProximity.IsProximalGroup.quotientQuotientProximalEquiv`: quotient Čech proximities along surjective maps, universal property, quotient proximal groups, and the Third Isomorphism Theorem for proximal groups.
- `CechProximity.not_isAddProximalGroup_ofNormalSpace_real`, `CechProximity.not_isAddProximalGroup_discrete_int`: counterexamples on $\mathbb{R}$ and $\mathbb{Z}$ showing that `EfremovicProximity.ofNormalSpace` fails without compactness and `CechProximity.discrete` fails without finiteness.

**Sources**: [Naimpally & Warrack 1970](https://doi.org/10.1017/cbo9780511569364), *Proximity Spaces*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Leader 1964](https://doi.org/10.1007/bf01360891), *On products of proximity spaces*


### Primal Structures and Primal Topologies

`PaperLib.Topology.Proximity.Primal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Proximity/Primal.lean) · 61 public theorems · 12 definitions · 686 lines

This module develops primal structures on a type $X$, their lattice structure and exact duality with `Filter X`, canonical cardinality-based primal instances, the primal local function $A^\diamond$ on a topological space, the induced Kuratowski closure operator and primal topology $\tau^\diamond$, and `[Nontrivial]` separation witnesses on $\mathbb{R}$.

**Main declarations**

- `Primal`: bundled primal collection on $X$ (`Set.univ ∉ P`, downward closure under `⊆`, and binary-intersection splitting `A ∩ B ∈ P → A ∈ P ∨ B ∈ P`), with `SetLike`, `PartialOrder`, `BoundedOrder` (`⊥ := empty X`, `⊤ := proper X`), `SemilatticeSup` (`P₁ ⊔ P₂ = P₁ ∪ P₂`), `Primal.ofNotMem`, and `Primal.iff_notMem`.
- `Primal.ofFilter`, `Primal.toFilter`, `Primal.orderIsoFilter`: complementation duality between `Primal X` and `Filter X` (note that Mathlib orders `Filter X` by reverse inclusion, so complementation is an order isomorphism `Primal X ≃o Filter X`).
- `Primal.proper`, `Primal.infiniteCompl`, `Primal.uncountableCompl`: proper-subset, infinite-complement, and uncountable-complement primals with cardinal characterizations.
- `Primal.localFun`, `Primal.closure`, `Primal.isKuratowskiClosureOp_closure`, `Primal.topology`: the primal local function $A^\diamond = \{x \in X \mid \forall U \ni x \text{ open}, (U \cap A)^c \in P\}$, the Kuratowski closure $A \cup A^\diamond$, and the induced topology $\tau^\diamond \le \tau$ recovering $\tau$ at `Primal.proper X` (and at `Primal.infiniteCompl X` whenever $X$ is $T_1$).
- `Primal.infiniteCompl_ne_proper_real`, `Primal.infiniteCompl_ne_bot_real`, `Primal.uncountableCompl_ne_bot_real`, `Primal.uncountableCompl_ne_infiniteCompl_real`, `Primal.topology_infiniteCompl_eq_of_t1Space`, `Primal.topology_uncountableCompl_lt_real`: separation and strict-refinement witnesses on $\mathbb{R}$.

**Sources**: [Kuratowski 1966](https://doi.org/10.1016/c2013-0-11022-7), *Topology. Vol. I*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Naimpally & Warrack 1970](https://doi.org/10.1017/cbo9780511569364), *Proximity Spaces*; [Thron 1973](https://doi.org/10.1007/bf01431527), *Proximity structures and grills*; [Janković & Hamlett 1990](https://doi.org/10.2307/2324512), *New Topologies from Old via Ideals*


### Primal–Ideal Duality, Primal Local Function Calculus, and Basis of $\tau^\diamond$

`PaperLib.Topology.Proximity.PrimalDiamond` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Proximity/PrimalDiamond.lean) · 53 public theorems · 5 definitions · 500 lines

This module extends `PaperLib.Topology.Proximity.Primal` with subset-complementation duality between `Primal X` and `Order.Ideal (Set X)`, point- and set-avoiding primal constructors, the diamond operator (`Primal.localFun`) calculus and bridge to `PaperLib.TopologicalSpace.localFunction`, and the canonical topological basis of the induced primal topology `Primal.topology`:

1. **Lattice coercions and primal–ideal duality**: carrier coercions for `⊥`, `⊤`, and `P₁ ⊔ P₂`, and the order isomorphism `Primal.orderIsoIdealOp : Primal X ≃o (Order.Ideal (Set X))ᵒᵈ` sending `P` to `{S : Set X | Sᶜ ∉ P}` with inverse `{A : Set X | Aᶜ ∉ I}`.
2. **Point-avoiding and set-avoiding primals**: `Primal.avoidPoint x` (`{A | x ∉ A}`) and `Primal.avoidSet S` (`{A | ¬ S ⊆ A}`), together with dual-ideal identifications for `Primal.infiniteCompl` and `Primal.uncountableCompl`.
3. **Primal local function (`Primal.localFun`) calculus**: De Morgan union characterization, bridge `Primal.localFun_eq_localFunction` to `PaperLib.TopologicalSpace.localFunction P.toIdeal`, ambient closedness, open-intersection rule (`Primal.inter_localFun_subset_of_isOpen`), set-difference identity (`Primal.localFun_sdiff_eq`), and primal-complement invariance (`Primal.localFun_union_of_compl_notMem`, `Primal.localFun_sdiff_of_compl_notMem`).
4. **Primal closure, primal topology basis, and strict-iteration witness**: Kuratowski lemmas for `Primal.closure`, bridge `Primal.topology_eq_idealTopology` to `PaperLib.TopologicalSpace.idealTopology`, neighborhood openness criterion (`Primal.isOpen_topology_iff_forall_exists_isOpen`), canonical basis $\{T \cap P' \mid T \text{ open},\, P' \notin P\}$ (`Primal.isTopologicalBasis_topology`), and strict diamond sub-idempotence on $\mathbb{R}$ (`Primal.exists_localFun_strict_idem_real`).

**Main declarations**

- `Primal.coe_bot`, `Primal.coe_top`, `Primal.coe_top_eq_sdiff`, `Primal.coe_sup`: carrier coercion lemmas for lattice operations on `Primal X`.
- `Primal.toIdeal`, `Primal.toIdeal_def`, `Primal.mem_toIdeal_iff`, `Primal.ofIdeal`, `Primal.ofIdeal_def`, `Primal.mem_ofIdeal_iff`, `Primal.ofIdeal_toIdeal`, `Primal.toIdeal_ofIdeal`, `Primal.toIdeal_le_toIdeal_iff`, `Primal.orderIsoIdealOp`, `Primal.orderIsoIdealOp_apply`, `Primal.orderIsoIdealOp_symm_apply`, `Primal.toIdeal_bot`, `Primal.toIdeal_top`, `Primal.toIdeal_proper`: subset-complementation duality with `Order.Ideal (Set X)`.
- `Primal.toIdeal_infiniteCompl`, `Primal.toIdeal_uncountableCompl`, `Primal.avoidPoint`, `Primal.avoidPoint_def`, `Primal.mem_avoidPoint_iff`, `Primal.avoidSet`, `Primal.avoidSet_def`, `Primal.mem_avoidSet_iff`, `Primal.avoidSet_empty`, `Primal.empty_mem_avoidSet_iff`, `Primal.avoidSet_singleton`: dual-ideal evaluations and avoiding primal constructors.
- `Primal.mem_localFun_iff_compl_union`, `Primal.localFun_eq_localFunction`, `Primal.localFun_mono_primal`, `Primal.isClosed_localFun`, `Primal.closure_localFun_eq`, `Primal.localFun_subset_closure`, `Primal.localFun_subset_of_isClosed`, `Primal.inter_localFun_subset_of_isOpen`, `Primal.compl_mem_of_localFun_nonempty`, `Primal.localFun_sdiff_eq`, `Primal.localFun_union_of_compl_notMem`, `Primal.localFun_sdiff_of_compl_notMem`, `Primal.localFun_bot`, `Primal.localFun_top`: primal local function calculus.
- `Primal.closure_eq_localClosure`, `Primal.closure_empty`, `Primal.closure_univ`, `Primal.closure_mono`, `Primal.closure_union`, `Primal.closure_idem`, `Primal.isOpen_topology_iff_localFun_compl_subset`, `Primal.topology_eq_idealTopology`, `Primal.isOpen_topology_iff_forall_exists_isOpen`, `Primal.isOpen_topology_of_notMem`, `Primal.topology_bot`, `Primal.topology_top`, `Primal.isTopologicalBasis_topology`, `Primal.exists_localFun_strict_idem_real`: primal closure, topology basis, and separation witness.

**Sources**: [Kuratowski 1966](https://doi.org/10.1016/c2013-0-11022-7), *Topology. Vol. I*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Janković & Hamlett 1990](https://doi.org/10.2307/2324512), *New Topologies from Old via Ideals*


### Leader Product Proximities and Compact Hausdorff Identification

`PaperLib.Topology.Proximity.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Proximity/Product.lean) · 29 public theorems · 5 definitions · 682 lines

This module constructs the Leader binary and arbitrary indexed product Čech proximities on Cartesian products $X \times Y$ and $\prod_{j \in J} X_j$, establishes proximal continuity of coordinate projections together with the categorical universal properties of binary and indexed products, proves product functoriality, coordinate-swap proximal equivalence, and preservation of separatedness, characterizes proximity of Cartesian rectangles $(W_1 \times W_2)\,(\zeta_X \times \zeta_Y)\,(K_1 \times K_2)$ via ultrafilters in grills, and identifies proximally continuous maps and Leader binary products with continuous maps and normal-space Efremovič proximities on compact Hausdorff spaces.

**Main declarations**

- `CechProximity.prod`, `CechProximity.prod_def`, `CechProximity.rel_prod_iff`: the Leader binary product Čech proximity $\zeta_X \times \zeta_Y$ on $X \times Y$ defined via finite subset covers.
- `CechProximity.pi`, `CechProximity.pi_def`, `CechProximity.rel_pi_iff`: the Leader indexed product Čech proximity $\prod_{j \in J} \zeta_j$ on $\prod_{j \in J} X_j$ defined via finite subset covers with nonempty witnessing pieces.
- `CechProximity.isProximalContinuous_fst`, `CechProximity.isProximalContinuous_snd`, `CechProximity.IsProximalContinuous.prodMk`, `CechProximity.isProximalContinuous_prodMk_iff`, `CechProximity.isProximalContinuous_prod_iff`, `CechProximity.isProximalContinuous_eval`, `CechProximity.IsProximalContinuous.piMk`, `CechProximity.isProximalContinuous_pi_iff`: proximal continuity of projections and categorical universal properties of binary and indexed Leader products.
- `CechProximity.IsProximalContinuous.prodMap`, `CechProximity.IsProximalContinuous.piMap`, `ProximalEquiv.prodMap`, `ProximalEquiv.piMap`, `ProximalEquiv.prodComm`, `CechProximity.isProximalHomeomorph_swap`, `CechProximity.IsSeparated.prod`, `CechProximity.IsSeparated.pi`: product functoriality, coordinate-swap proximal equivalence, and preservation of separatedness under products.
- `CechProximity.rel_prod_prod`: exact characterization of Leader product proximity on Cartesian rectangles $(W_1 \times W_2)\,(\zeta_X \times \zeta_Y)\,(K_1 \times K_2) \iff W_1\,\zeta_X\,K_1 \land W_2\,\zeta_Y\,K_2$.
- `EfremovicProximity.isProximalContinuous_ofNormalSpace_iff_continuous`, `EfremovicProximity.prod_toCechProximity_ofNormalSpace`: equivalence of continuity and proximal continuity between compact Hausdorff spaces, and agreement of the Leader binary product with the normal-space Efremovič proximity on $X \times Y$.

**Sources**: [Naimpally & Warrack 1970](https://doi.org/10.1017/cbo9780511569364), *Proximity Spaces*; Engelking 1989, *General Topology*; [Leader 1964](https://doi.org/10.1007/bf01360891), *On products of proximity spaces*; [Thron 1973](https://doi.org/10.1007/bf01431527), *Proximity structures and grills*


