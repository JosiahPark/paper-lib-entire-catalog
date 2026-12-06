# Group

Area `PaperLib.Geometry.Group` of DeepMind's PaperLib: 15 modules, 489 public theorems, 78 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Acylindrical` | 87 | Stable Translation Length, Loxodromic Elements, Acylindrical Actions, and WPD |
| `AcylindricalBoundary` | 29 | Non-Elementary Acylindrical Actions, Hamann Density, and DGO's Maximal Finite Normal Subgroup |
| `AcylindricalBoundaryRay` | 13 | Acylindrical Actions on Gromov Boundaries, Quasi-Fixing Rays, and Bounded Elliptic Order |
| `AcylindricalOrbit` | 15 | Acylindrical Orbital Dichotomy, Fixed-Point Disjointness, and Pair Stabilizers |
| `AcylindricalTrichotomy` | 21 | Osin's Acylindrical Classification Trichotomy and Acylindrically Hyperbolic Groups |
| `CayleyAction` | 20 | Isometric Cayley Graph Actions, Acylindrical Hyperbolicity, and Finite Quotients |
| `CoarseMap` | 27 | Metric Coarse Geometry, Quasi-Isometry Bridges, and Length Spaces |
| `HyperbolicBoundaryAction` | 56 | Isometric Actions on Gromov Boundaries and North–South Dynamics |
| `HyperbolicCentralizers` | 18 | Finite Subgroups, Centralizers, and Infinite-Order Bases in Word-Hyperbolic Groups |
| `HyperbolicCommutatorBound` | 14 | Hyperbolic Interior Orbit Preservation and Commutator Displacement Bound |
| `HyperbolicConeAction` | 45 | Hyperbolic Cone-Point Actions, Bootstraps, and Quotient Approximations |
| `HyperbolicInvariants` | 71 | Geometric Action Invariants and Homomorphism Energies on Hyperbolic Spaces |
| `HyperbolicLengthAction` | 4 | Roughly Geodesic Chains and Non-Elementary Subgroups on Hyperbolic Length Spaces |
| `MargulisAcylindricity` | 6 | Margulis Acylindricity Lemma for Hyperbolic Length Spaces |
| `WordMetric` | 63 | Cayley Graphs, Word Metrics, Closed-Ball Finiteness, and Generating-Family Invariance |

### Stable Translation Length, Loxodromic Elements, Acylindrical Actions, and WPD

`PaperLib.Geometry.Group.Acylindrical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/Acylindrical.lean) · 87 public theorems · 5 definitions · 964 lines

For an isometric action of a group $G$ on a pseudometric space $(X, d)$, Fekete subadditivity of orbital displacements $n \mapsto d(x_0, g^n \cdot x_0)$ yields a canonical basepoint- and conjugation-invariant asymptotic speed $\tau(g) \ge 0$, the *stable translation length*. Elements with $\tau(g) > 0$ are *loxodromic*, characterized on nonempty spaces by quasi-isometric orbit embeddings $\mathbb{Z} \to X$. Bowditch's *acylindricity* condition uniformly bounds coarse double-stabilizers of distant point pairs, implying Bestvina–Fujiwara *weak proper discontinuity* (WPD) and bounded-displacement centralizer finiteness for every loxodromic element.

**Main declarations**

- `MulAction.stableTranslationLength`: $\tau_{x_0}(g) = \inf_{n \ge 1} d(x_0, g^n \cdot x_0) / n$ (indexed over $n + 1$ so division by $0$ never occurs).
- `MulAction.subadditive_dist_pow_smul`, `MulAction.tendsto_stableTranslationLength`: subadditivity and Fekete convergence $\lim_{n \to \infty} d(x_0, g^n \cdot x_0) / n = \tau_{x_0}(g)$.
- `MulAction.stableTranslationLength_indep_basepoint`, `MulAction.stableTranslationLength_one`, `MulAction.stableTranslationLength_inv`, `MulAction.stableTranslationLength_conj`, `MulAction.stableTranslationLength_pow`, `MulAction.stableTranslationLength_zpow`, `MulAction.stableTranslationLength_eq_zero_of_isOfFinOrder`: algebraic and metric invariance laws.
- `MulAction.IsLoxodromic`: loxodromic predicate ($\exists x_0 \in X,\; \tau_{x_0}(g) > 0$), with infinite-order consequences (`MulAction.IsLoxodromic.not_isOfFinOrder`, `MulAction.IsLoxodromic.orderOf_eq_zero`), conjugation/power equivalences, and cyclic-orbit quasi-isometric embedding characterizations (`MulAction.isLoxodromic_iff_exists_isQuasiIsometricEmbedding_zpow`, `MulAction.isLoxodromic_iff_isQuasiIsometricEmbedding_zpow`).
- `MulAction.coarseDoubleStabilizer`: $\varepsilon$-coarse double-stabilizer $\mathrm{Stab}_\varepsilon(x, y)$, with symmetry, monotonicity, inversion, conjugation, and sharp $2D$-perturbation inclusion (`MulAction.coarseDoubleStabilizer_subset_of_dist`).
- `MulAction.IsAcylindrical`: Bowditch–Osin acylindricity `Prop` mixin (requiring both `.Finite` and `.ncard ≤ N`), with subgroup inheritance (`Subgroup.instIsAcylindrical`), finite-group automaticity (`MulAction.isAcylindrical_of_finite`, `MulAction.instIsAcylindricalOfFinite`), and equivariant isometric transfer (`IsometryEquiv.isAcylindrical_iff`).
- `MulAction.IsWPD`: Bestvina–Fujiwara weak proper discontinuity predicate, with conjugation and inversion invariance, positive-power descent (`MulAction.IsWPD.of_pow`), and infinite-stabilizer obstructions (`MulAction.not_isWPD_of_infinite_stabilizer`, `MulAction.not_isWPD_of_infinite_commute_stabilizer`).
- `MulAction.IsAcylindrical.isWPD_of_isLoxodromic`, `MulAction.IsAcylindrical.finite_centralizer_displacement_le`: Bowditch–Osin WPD theorem and bounded-displacement centralizer finiteness.
- `MulAction.isAcylindrical_int_real`, `MulAction.isLoxodromic_ofAdd_one_real`, `MulAction.isWPD_ofAdd_one_real`, `MulAction.not_isLoxodromic_ofAdd_zero_real`, `MulAction.isLoxodromic_prod_ofAdd_one_real`, `MulAction.not_isWPD_prod_ofAdd_one_real`, `MulAction.not_isAcylindrical_prod_int_real`, `MulAction.not_isAcylindrical_multiplicative_real`: concrete witnesses on $\mathbb{R}$ and $\mathbb{Z}$.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*; [Dahmani, Guirardel & Osin 2016](https://doi.org/10.1090/memo/1156), *Hyperbolically embedded subgroups and rotating families in groups acting on hyperbolic spaces*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Non-Elementary Acylindrical Actions, Hamann Density, and DGO's Maximal Finite Normal Subgroup

`PaperLib.Geometry.Group.AcylindricalBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/AcylindricalBoundary.lean) · 29 public theorems · 3 definitions · 1,244 lines

This module develops the topological boundary dynamics and normal-subgroup structure of non-elementary acylindrical isometric group actions on arbitrary (possibly non-proper) Gromov hyperbolic geodesic pseudometric spaces $(X, d)$:

- **Non-elementary actions** (`PaperLib.MulAction.IsNonelementary`): an isometric action $G \curvearrowright X$ is non-elementary if its limit set $\Lambda G \subseteq \partial_\infty X$ is infinite. For acylindrical actions on Gromov hyperbolic geodesic spaces, this agrees with containing two independent loxodromic elements; by contrast, general non-acylindrical actions (e.g., focal/quasi-parabolic actions fixing a boundary point) can have infinite limit sets without admitting independent loxodromic pairs.
- **Independent loxodromic pairs** (`PaperLib.MulAction.IsAcylindrical.exists_independent_loxodromic`, `PaperLib.MulAction.IsAcylindrical.exists_independent_loxodromic_of_three_le`): if $|\Lambda G| \ge 3$ (in particular, if $G \curvearrowright X$ is non-elementary), there exist independent loxodromic elements $g, h \in G$ with $\mathrm{Fix}_\partial(g) \cap \mathrm{Fix}_\partial(h) = \emptyset$.
- **Hamann density** (`PaperLib.MulAction.IsAcylindrical.exists_isLoxodromic_mem_open`): for any nonempty relatively open subsets $U \cap \Lambda G$ and $V \cap \Lambda G$, there exists a loxodromic element $g \in G$ with $g^\infty \in U$ and $g^{-\infty} \in V$.
- **Perfectness of the limit set** (`PaperLib.MulAction.IsAcylindrical.preperfect_limitSet`, `PaperLib.MulAction.IsAcylindrical.perfect_limitSet`, `PaperLib.MulAction.IsAcylindrical.perfectSpace_limitSet`, `PaperLib.MulAction.IsAcylindrical.noIsolatedPoints_limitSet`): for a non-elementary acylindrical action, $\Lambda G$ has no isolated points and is a nonempty perfect set.
- **Pointwise boundary stabilizers and Dahmani–Guirardel–Osin Theorem 6.14** (`PaperLib.MulAction.boundaryPointwiseStabilizer`, `PaperLib.MulAction.limitSetPointwiseStabilizer`, `PaperLib.MulAction.IsAcylindrical.finite_boundaryPointwiseStabilizer`, `PaperLib.MulAction.IsAcylindrical.finite_limitSetPointwiseStabilizer`, `PaperLib.MulAction.IsAcylindrical.le_limitSetPointwiseStabilizer_of_finite_normal`, `PaperLib.MulAction.IsAcylindrical.finite_normal_iff_le_limitSetPointwiseStabilizer`): the pointwise fixator of $\Lambda G$ is finite and contains every finite normal subgroup of $G$, hence is the unique maximal finite normal subgroup of $G$.

**Main declarations**

- `PaperLib.MulAction.IsNonelementary`, `PaperLib.MulAction.isNonelementary_iff`, `PaperLib.MulAction.IsNonelementary.exists_three_distinct`, `PaperLib.MulAction.IsNonelementary.exists_mem_limitSet_ne_pair`
- `PaperLib.MulAction.IsAcylindrical.exists_isLoxodromic_of_nonempty_limitSet`, `PaperLib.MulAction.IsAcylindrical.exists_independent_loxodromic_of_three_le`, `PaperLib.MulAction.IsAcylindrical.exists_independent_loxodromic`
- `PaperLib.MulAction.IsAcylindrical.exists_isLoxodromic_mem_open`
- `PaperLib.MulAction.IsAcylindrical.preperfect_limitSet`, `PaperLib.MulAction.IsAcylindrical.perfect_limitSet`, `PaperLib.MulAction.IsAcylindrical.perfectSpace_limitSet`, `PaperLib.MulAction.IsAcylindrical.noIsolatedPoints_limitSet`
- `PaperLib.MulAction.boundaryPointwiseStabilizer`, `PaperLib.MulAction.boundaryPointwiseStabilizer_def`, `PaperLib.MulAction.mem_boundaryPointwiseStabilizer_iff`, `PaperLib.MulAction.normal_boundaryPointwiseStabilizer`
- `PaperLib.MulAction.limitSetPointwiseStabilizer`, `PaperLib.MulAction.limitSetPointwiseStabilizer_def`, `PaperLib.MulAction.mem_limitSetPointwiseStabilizer_iff`, `PaperLib.MulAction.normal_limitSetPointwiseStabilizer`, `PaperLib.MulAction.boundaryPointwiseStabilizer_le_limitSetPointwiseStabilizer`
- `PaperLib.MulAction.IsAcylindrical.finite_of_forall_smul_eq_three`, `PaperLib.MulAction.IsAcylindrical.finite_boundaryPointwiseStabilizer`, `PaperLib.MulAction.IsAcylindrical.finite_boundaryPointwiseStabilizer_of_three_le`, `PaperLib.MulAction.IsAcylindrical.finite_limitSetPointwiseStabilizer`, `PaperLib.MulAction.IsAcylindrical.le_limitSetPointwiseStabilizer_of_finite_normal`, `PaperLib.MulAction.IsAcylindrical.finite_normal_iff_le_limitSetPointwiseStabilizer`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*; [Dahmani, Guirardel & Osin 2016](https://doi.org/10.1090/memo/1156), *Hyperbolically embedded subgroups and rotating families in groups acting on hyperbolic spaces*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Acylindrical Actions on Gromov Boundaries, Quasi-Fixing Rays, and Bounded Elliptic Order

`PaperLib.Geometry.Group.AcylindricalBoundaryRay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/AcylindricalBoundaryRay.lean) · 13 public theorems · 0 definitions · 511 lines

This module develops ray-level coarse geometry for isometric and acylindrical group actions on arbitrary (possibly non-proper) Gromov $\delta$-hyperbolic geodesic spaces:

- Quasi-fixing along rays: if an isometry $g$ fixes $p \in \partial_\infty X$ and moves $x \in X$ by at most $K$, then $g$ moves every point of any $(\lambda, c)$-quasi-geodesic ray from $x$ to $p$ by at most $M(\delta, \lambda, c, K)$.
- Local finiteness of boundary fixed-point sets: for an acylindrical action $G \curvearrowright X$ and any subset $B \subseteq G$ with bounded orbit $B \cdot x$, there is a uniform $N \in \mathbb{N}$ such that every $p \in \partial_\infty X$ has an open neighborhood meeting at most $N$ sets $\mathrm{Fix}_\partial(b)$ ($b \in B$); consequently the family is locally finite, and if each $\mathrm{Fix}_\partial(b)$ is discrete then so is $\bigcup_{b \in B} \mathrm{Fix}_\partial(b)$.
- Almost-circumcenters and bounded elliptic order: any nonempty bounded set in a $\delta$-hyperbolic geodesic space admits $(4\delta + \varepsilon)$-quasi-fixed points for every isometry preserving it, yielding a uniform finite bound $N \ge 1$ on the cardinality of bounded-orbit subgroups fixing a boundary point and on the order of elliptic elements fixing a boundary point.

**Main declarations**

- `MulAction.isQuasiGeodesicRay_smul`, `MulAction.limit_smul_ray`: isometric group actions preserve quasi-geodesic rays and act equivariantly on their boundary limits.
- `Metric.IsGromovHyperbolicWith.dist_smul_le_of_mem_ray`, `Metric.IsGromovHyperbolic.exists_dist_smul_le_of_mem_ray`: uniform displacement bound along a $(\lambda, c)$-quasi-geodesic ray toward a boundary fixed point.
- `MulAction.IsAcylindrical.exists_nhds_ncard_boundaryFixSet_inter_le_of_dist_le`, `MulAction.IsAcylindrical.exists_nhds_ncard_boundaryFixSet_inter_le`, `MulAction.IsAcylindrical.finite_boundaryFixSet_inter_nhds`, `MulAction.IsAcylindrical.locallyFinite_boundaryFixSet`, `MulAction.IsAcylindrical.discrete_iUnion_boundaryFixSet`: uniform local-intersection finiteness, local finiteness, and discreteness of unions of boundary fixed-point sets for subsets $B \subseteq G$ with bounded orbit.
- `Metric.IsGromovHyperbolicWith.exists_dist_smul_le_of_isBounded_invariant`, `Metric.IsGromovHyperbolicWith.exists_dist_smul_le_of_isBounded_orbit`, `MulAction.IsAcylindrical.exists_ncard_le_of_isBounded_orbit`, `MulAction.IsAcylindrical.exists_orderOf_le_of_isBounded_orbit`: almost-circumcenter displacement bounds for bounded invariant sets and bounded-orbit subgroups, and uniform finiteness / bounded order of elliptic elements with nonempty boundary fixed set.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Acylindrical Orbital Dichotomy, Fixed-Point Disjointness, and Pair Stabilizers

`PaperLib.Geometry.Group.AcylindricalOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/AcylindricalOrbit.lean) · 15 public theorems · 1 definitions · 1,384 lines

This module establishes the orbital and subgroup classification theorems of Bowditch and Osin for acylindrical isometric group actions on arbitrary (possibly non-proper) Gromov hyperbolic geodesic pseudometric spaces $(X, d)$:

- **Bowditch Lemma 2.2** (`MulAction.IsAcylindrical.isBounded_orbit_or_isLoxodromic`): every element of $G$ either has bounded cyclic orbits or is loxodromic.
- **Osin Lemma 6.5** (`MulAction.IsAcylindrical.isBounded_orbit_of_forall_not_isLoxodromic`, `MulAction.IsAcylindrical.exists_isLoxodromic_of_unbounded_orbit`): if an acylindrical action has no loxodromic elements, then every group orbit $G \cdot o$ is bounded.
- **Loxodromic Commensurability and Fixed-Point Dichotomy** (`MulAction.IsAcylindrical.exists_zpow_eq_of_mem_boundaryFixSet`, `MulAction.IsAcylindrical.boundaryFixSet_disjoint_or_eq`): two loxodromic elements sharing a boundary fixed point have a common nonzero power, and consequently their fixed-point sets $\mathrm{Fix}_\partial(g), \mathrm{Fix}_\partial(h) \subseteq \partial_\infty X$ are either disjoint or equal.
- **Pair Stabilizer Classification** (`MulAction.pairStabilizer`, `MulAction.IsAcylindrical.pairStabilizer_virtuallyCyclic_or_finite`): for any two distinct boundary points $p \neq q$, the setwise stabilizer $\mathrm{Stab}_G(\{p, q\})$ is either virtually cyclic containing a loxodromic element or finite.

**Main declarations**

- `MulAction.IsAcylindrical.isBounded_orbit_or_isLoxodromic`
- `MulAction.IsAcylindrical.isBounded_orbit_of_forall_not_isLoxodromic`, `MulAction.IsAcylindrical.exists_isLoxodromic_of_unbounded_orbit`
- `MulAction.IsAcylindrical.exists_zpow_eq_of_mem_boundaryFixSet`, `MulAction.IsAcylindrical.boundaryFixSet_disjoint_or_eq`
- `MulAction.pairStabilizer`, `MulAction.pairStabilizer_def`, `MulAction.mem_pairStabilizer_iff`, `MulAction.mem_pairStabilizer_iff_or`, `MulAction.pairStabilizer_comm`, `MulAction.pairStabilizer_self`, `MulAction.isLoxodromic_mem_pairStabilizer`, `MulAction.IsAcylindrical.pairStabilizer_virtuallyCyclic_or_finite`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*; [Dahmani, Guirardel & Osin 2016](https://doi.org/10.1090/memo/1156), *Hyperbolically embedded subgroups and rotating families in groups acting on hyperbolic spaces*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Osin's Acylindrical Classification Trichotomy and Acylindrically Hyperbolic Groups

`PaperLib.Geometry.Group.AcylindricalTrichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/AcylindricalTrichotomy.lean) · 21 public theorems · 0 definitions · 752 lines

This module establishes Osin's classification trichotomy for acylindrical isometric group actions on arbitrary (possibly non-proper) Gromov hyperbolic geodesic pseudometric spaces $(X, d)$, together with its core consequences for acylindrically hyperbolic groups:

- **Infinitely many pairwise independent loxodromic elements** (`MulAction.IsAcylindrical.pairwise_disjoint_boundaryFixSet_conj_pow`, `MulAction.IsAcylindrical.exists_pairwise_independent_loxodromic`): from a single pair of independent loxodromic elements $a, b \in G$, the conjugates $b^n a b^{-n}$ ($n \in \mathbb{N}$) form an infinite family of pairwise independent loxodromic elements.
- **Characterization of non-elementarity** (`MulAction.IsAcylindrical.isNonelementary_iff_exists_independent_loxodromic`, `MulAction.IsAcylindrical.isNonelementary_iff_exists_pairwise_independent_loxodromic`, `MulAction.IsAcylindrical.isNonelementary_iff_not_isBounded_and_not_isVirtuallyCyclic`): an acylindrical action is non-elementary if and only if it admits two (equivalently, infinitely many pairwise) independent loxodromic elements, if and only if it has unbounded orbits and $G$ is not virtually cyclic.
- **Osin's classification trichotomy** (`MulAction.IsAcylindrical.osin_trichotomy`): every acylindrical isometric action $G \curvearrowright X$ on a Gromov hyperbolic geodesic space falls into exactly one of three regimes: bounded orbits, $G$ is virtually cyclic and contains a loxodromic element, or $G$ contains infinitely many pairwise independent loxodromic elements.
- **Structural consequences for acylindrically hyperbolic groups** (`Group.IsAcylindricallyHyperbolic.not_isVirtuallyCyclic`, `Group.not_isAcylindricallyHyperbolic_of_isMulCommutative`, `Group.not_isAcylindricallyHyperbolic_of_mem_center_of_not_isOfFinOrder`, `Group.IsAcylindricallyHyperbolic.exists_countable_subgroup_containing`, `Group.IsAcylindricallyHyperbolic.exists_maximal_finite_normal`, `Group.IsAcylindricallyHyperbolic.existsUnique_maximal_finite_normal`): no acylindrically hyperbolic group is virtually cyclic, commutative, or contains a central element of infinite order; every finite subset embeds in a countable acylindrically hyperbolic subgroup; and every acylindrically hyperbolic group admits a unique maximal finite normal subgroup.
- **Concrete witnesses** (`Group.hasHyperbolicAcylindricalCayley_freeGroup_fin`, `Group.isAcylindricallyHyperbolic_freeGroup_fin`, `Group.not_isVirtuallyCyclic_freeGroup_fin_two`, `Group.not_isAcylindricallyHyperbolic_int`, `Group.exists_acylindrical_pairwise_independent_loxodromic_freeGroup_fin_two`, `MulAction.osin_trichotomy_witness_int_real`): separation on the nontrivial groups `FreeGroup (Fin n)` ($n \ge 2$) and `Multiplicative ℤ`.

**Main declarations**

- `MulAction.isBounded_orbit_iff`, `MulAction.not_isBounded_orbit_of_isLoxodromic`
- `MulAction.not_isVirtuallyCyclic_of_exists_independent_loxodromic`
- `MulAction.IsAcylindrical.pairwise_disjoint_boundaryFixSet_conj_pow`, `MulAction.IsAcylindrical.exists_pairwise_independent_loxodromic`
- `MulAction.IsAcylindrical.isNonelementary_iff_exists_independent_loxodromic`, `MulAction.IsAcylindrical.isNonelementary_iff_exists_pairwise_independent_loxodromic`, `MulAction.IsAcylindrical.osin_trichotomy`, `MulAction.IsAcylindrical.isNonelementary_iff_not_isBounded_and_not_isVirtuallyCyclic`
- `Group.IsAcylindricallyHyperbolic.not_isVirtuallyCyclic`, `Group.not_isAcylindricallyHyperbolic_of_isMulCommutative`, `Group.not_isAcylindricallyHyperbolic_of_mem_center_of_not_isOfFinOrder`, `Group.IsAcylindricallyHyperbolic.exists_countable_subgroup_containing`, `Group.IsAcylindricallyHyperbolic.exists_maximal_finite_normal`, `Group.IsAcylindricallyHyperbolic.existsUnique_maximal_finite_normal`
- `Group.hasHyperbolicAcylindricalCayley_freeGroup_fin`, `Group.isAcylindricallyHyperbolic_freeGroup_fin`, `Group.not_isVirtuallyCyclic_freeGroup_fin_two`, `Group.not_isAcylindricallyHyperbolic_int`, `Group.exists_acylindrical_pairwise_independent_loxodromic_freeGroup_fin_two`, `MulAction.osin_trichotomy_witness_int_real`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*; [Dahmani, Guirardel & Osin 2016](https://doi.org/10.1090/memo/1156), *Hyperbolically embedded subgroups and rotating families in groups acting on hyperbolic spaces*


### Isometric Cayley Graph Actions, Acylindrical Hyperbolicity, and Finite Quotients

`PaperLib.Geometry.Group.CayleyAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/CayleyAction.lean) · 20 public theorems · 6 definitions · 981 lines

This module constructs the canonical isometric left-multiplication action of a group $G$ on the unit-edge metric realization `(SimpleGraph.mulCayley S).toUnitMetricGraph.Point` of its Cayley graph, defines universe-polymorphic acylindrical hyperbolicity (`Group.IsAcylindricallyHyperbolic`) and its Cayley-graph specialization (`Group.HasHyperbolicAcylindricalCayley`), proves Minasyan–Osin quotient stability under finite normal subgroups (`Group.HasHyperbolicAcylindricalCayley.quotient_of_finite`), and exhibits (Lean with standard axioms) positive and negative witnesses on `FreeGroup (Fin 2)` and finite groups.

**Main declarations**

- `SimpleGraph.Iso.toUnitMetricGraphCombIso`, `SimpleGraph.instMulActionUnitMetricGraphMulCayley`, `SimpleGraph.instIsIsometricSMulUnitMetricGraphMulCayley`, `SimpleGraph.smul_mulCayley_vertex`, `SimpleGraph.smul_toUnitMetricGraphVertex_mulCayley`, `SimpleGraph.exists_smul_vertex_one_dist_le_half`, `SimpleGraph.limitSet_mulCayley_eq_univ`: isometric left action of $G$ on `(SimpleGraph.mulCayley S).toUnitMetricGraph.Point` and full orbital limit set when `Subgroup.closure S = ⊤`.
- `Group.IsAcylindricallyHyperbolic`, `Group.isAcylindricallyHyperbolic_def`, `Group.isAcylindricallyHyperbolic_iff`, `Group.isAcylindricallyHyperbolic_congr`: universe-polymorphic acylindrical hyperbolicity predicate and isomorphism invariance.
- `Group.HasHyperbolicAcylindricalCayley`, `Group.hasHyperbolicAcylindricalCayley_def`, `Group.hasHyperbolicAcylindricalCayley_iff`, `Group.hasHyperbolicAcylindricalCayley_congr`, `Group.HasHyperbolicAcylindricalCayley.isAcylindricallyHyperbolic`: Cayley-graph acylindrical hyperbolicity and bridge to `Group.IsAcylindricallyHyperbolic`.
- `Group.HasHyperbolicAcylindricalCayley.quotient_of_finite`: Minasyan–Osin stability of `Group.HasHyperbolicAcylindricalCayley` under quotients by finite normal subgroups.
- `Group.Generators.isAcylindrical_mulCayley_of_finite`, `Group.hasHyperbolicAcylindricalCayley_freeGroup_fin_two`, `Group.isAcylindricallyHyperbolic_freeGroup_fin_two`, `Group.not_isAcylindricallyHyperbolic_of_finite`: finite-generator acylindricity and concrete witnesses on `FreeGroup (Fin 2)` and finite groups.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*


### Metric Coarse Geometry, Quasi-Isometry Bridges, and Length Spaces

`PaperLib.Geometry.Group.CoarseMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/CoarseMap.lean) · 27 public theorems · 2 definitions · 533 lines

This module develops the metric-specific bridges between `CoarseSpace.ofPseudoMetricSpace` (from `PaperLib.Topology.Coarse.Maps`), quasi-isometric geometry (`PaperLib.Topology.MetricSpace.QuasiIsometry`), and length spaces (`TauCeti.Topology.MetricSpace.Length`) on arbitrary pseudometric spaces (empty or nonempty):

- **Coarse-closeness stability and Lipschitz/quasi-isometry bridges**: preservation of quasi-isometric embeddings and quasi-isometries under `CoarseSpace.IsCoarselyClose` (preserving the multiplicative constant $L$), bridges from `LipschitzWith`, `AntilipschitzWith`, `BiLipschitzWith`, `Isometry`, `IsometryEquiv`, `Metric.IsQuasiIsometricEmbedding`, `Metric.IsQuasiIsometry`, and `Metric.IsQuasiIsometric` to the metric coarse morphism hierarchy, and `BoundedSpace` invariance under metric coarse embeddings and coarse equivalences.
- **Length spaces**: affine upper growth of bornologous maps out of length spaces and collapse of coarse equivalence onto quasi-isometry between length spaces.
- **Concrete `[Nontrivial]` separation witness**: $n^3 \mapsto n^2$ on $\{n^3 \mid n \in \mathbb{N}\} \subseteq \mathbb{R}$, which is a coarse embedding for `CoarseSpace.ofPseudoMetricSpace` yet not an $(L, C)$-quasi-isometric embedding for any $L, C \in \mathbb{R}$.

**Main declarations**

- `CoarseSpace.IsCoarselyClose.exists_isQuasiIsometricEmbedding`, `CoarseSpace.IsCoarselyClose.exists_isQuasiIsometry`: stability of quasi-isometric embeddings and quasi-isometries under metric coarse closeness.
- `LipschitzWith.isBornologous`, `AntilipschitzWith.isCoarselyProper`, `BiLipschitzWith.isCoarseMap`, `Metric.IsQuasiIsometricEmbedding.isBornologous`, `Metric.IsQuasiIsometricEmbedding.isCoarseEmbedding`, `Metric.IsQuasiIsometricEmbedding.isCoarselyProper`, `Metric.IsQuasiIsometricEmbedding.isCoarseMap`, `Isometry.isCoarseEmbedding`, `Metric.IsQuasiIsometry.isCoarseEquiv`, `IsometryEquiv.isCoarseEquiv`, `Metric.IsQuasiIsometric.isCoarselyEquivalent`, `IsometryEquiv.isCoarselyEquivalent`: bridges from Lipschitz, isometric, and quasi-isometric maps into `CoarseSpace.ofPseudoMetricSpace`.
- `CoarseSpace.IsCoarseEmbedding.boundedSpace`, `CoarseSpace.IsCoarseEquiv.boundedSpace_iff`, `CoarseSpace.IsCoarselyEquivalent.boundedSpace_iff`: bounded-space permanence for metric coarse maps.
- `CoarseSpace.IsBornologous.exists_linear_bound_of_isLengthSpace`, `CoarseSpace.IsCoarseEquiv.exists_isQuasiIsometry_of_isLengthSpace`, `Metric.isCoarselyEquivalent_iff_isQuasiIsometric_of_isLengthSpace`: affine growth and equivalence with quasi-isometry on length spaces.
- `Metric.natCubeSet`, `Metric.natCubeToSq`, `Metric.isCoarseEmbedding_natCubeToSq`, `Metric.not_isQuasiIsometricEmbedding_natCubeToSq`: separation of coarse embeddings from quasi-isometric embeddings on $\{n^3 \mid n \in \mathbb{N}\}$.

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*


### Isometric Actions on Gromov Boundaries and North–South Dynamics

`PaperLib.Geometry.Group.HyperbolicBoundaryAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/HyperbolicBoundaryAction.lean) · 56 public theorems · 6 definitions · 1,033 lines

This module develops the topological dynamics of isometric group actions on sequential Gromov boundaries $\partial_\infty X$ and compactifications $\overline{X} = X \sqcup \partial_\infty X$ of arbitrary (possibly non-proper) Gromov hyperbolic pseudometric and geodesic spaces. It builds induced actions by homeomorphisms, boundary fixed-point sets, orbital limit sets, the double-step loxodromic criterion, loxodromic endpoints $g^{\pm\infty}$, North–South contraction, and the loxodromic product lemma.

**Main declarations**

- `MulAction.instMulActionGromovBoundary`, `MulAction.instMulActionGromovCompactification`, `MulAction.gromovBoundaryHomeomorph`, `MulAction.gromovCompactificationHomeomorph`, `MulAction.extGromovProduct_le_smul`, `MulAction.extGromovProduct_smul_le`: induced isometric group actions by homeomorphisms on `Metric.GromovBoundary o` and `Metric.GromovCompactification o`, and quasi-invariance of `Metric.extGromovProduct`.
- `MulAction.boundaryFixSet`, `MulAction.limitSet`, `MulAction.limitSet_eq_univ_of_cobounded`: boundary fixed-point sets and the orbital limit set $\Lambda G \subseteq \partial_\infty X$.
- `MulAction.isLoxodromic_of_dist_sq_gt_two_mul`, `MulAction.isLoxodromic_of_dist_sq_gt`, `MulAction.IsLoxodromic.isGromovSeq_pow`, `MulAction.IsLoxodromic.posFix`, `MulAction.IsLoxodromic.negFix`, `MulAction.IsLoxodromic.posFix_ne_negFix`, `MulAction.IsLoxodromic.exists_forall_smul_mem_gromovNbhd`, `MulAction.IsLoxodromic.exists_forall_smul_mem_open`, `MulAction.IsLoxodromic.boundaryFixSet_eq_pair`, `MulAction.boundaryFixSet_zpow_of_ne_zero`, `MulAction.IsLoxodromic.exists_isLoxodromic_mul_pow`: double-step loxodromic criteria, attracting/repelling endpoints $g^{\pm\infty}$, North–South contraction on $\overline{X}$, fixed-point classification, and loxodromic products $h g^n$.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*


### Finite Subgroups, Centralizers, and Infinite-Order Bases in Word-Hyperbolic Groups

`PaperLib.Geometry.Group.HyperbolicCentralizers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/HyperbolicCentralizers.lean) · 18 public theorems · 7 definitions · 1,469 lines

This module establishes core subgroup, centralizer, and generating-set theorems for word-hyperbolic and non-elementary word-hyperbolic groups, together with sharp counterexamples demonstrating the exact scope of each hypothesis:

1. **Uniform finite subgroup cardinality bound (`\label{eq:finite}`, Bridson–Haefliger III.$\Gamma$.3.2)** (`TauCeti.IsWordHyperbolicGroup.exists_card_le_of_finite`): every word-hyperbolic group $G$ admits an explicit uniform upper bound $M \ge 1$ on $|F|$ over all finite subgroups $F \le G$, obtained via almost-circumcenters in the unit-edge Cayley graph and finiteness of Cayley word balls.
2. **Osin's centralizer theorem (`\label{l: centralizers_in_hyp_groups}`)** (`MulAction.IsAcylindrical.isVirtuallyCyclic_centralizer_of_isLoxodromic`, `TauCeti.IsWordHyperbolicGroup.isVirtuallyCyclic_centralizer`, `TauCeti.IsWordHyperbolicGroup.centralizerMulEquivIntProd`, `TauCeti.IsWordHyperbolicGroup.centralizer_eq_zpowers_sup_finite_of_hom_int`, `TauCeti.IsWordHyperbolicGroup.centralizer_eq_zpowers_sup_finite_of_exists_hom_int`): the centralizer $C_G(g)$ of any infinite-order element $g$ in a word-hyperbolic group is virtually cyclic; moreover, when $g$ is abelian-primitive in the sense that there exists $\varphi : G \to \mathbb{Z}$ with $\varphi(g) = 1$, letting $T = C_G(g) \cap \ker \varphi$, $T$ is finite, commutes elementwise with $g$, satisfies $\langle g \rangle \cap T = \{1\}$, and yields $C_G(g) = \langle g \rangle \sqcup T \cong \mathbb{Z} \times T$.
3. **Generating sets of infinite-order elements (`\label{lem:basis_hyp}`) and abelianization rank** (`Group.IsNonElementaryWordHyperbolic.isNonelementary_mulCayley`, `Group.isNonElementaryWordHyperbolic_of_isNonelementary_mulCayley`, `Group.isNonElementaryWordHyperbolic_iff_isNonelementary_mulCayley`, `Group.IsNonElementaryWordHyperbolic.exists_generators_not_isOfFinOrder`, `Group.IsNonElementaryWordHyperbolic.exists_finite_closure_eq_top_not_isOfFinOrder`, `Group.isNonElementaryWordHyperbolic_of_exists_rank_two_ab`): every non-elementary word-hyperbolic group acts non-elementarily on its unit-edge Cayley graph and is generated by finitely many loxodromic (hence infinite-order) elements; furthermore, any word-hyperbolic group whose abelianization contains a subgroup isomorphic to $\mathbb{Z}^2$ is non-elementary word-hyperbolic.
4. **Sharpness counterexamples** (`Group.primitiveNonSplitElement`, `TauCeti.isWordHyperbolicGroup_multiplicative_int_prod_zmod_two`, `Group.counterexample_primitive_centralizer_not_zpowers_sup_finite`, `Group.counterexample_wordHyperbolic_no_infiniteOrder_gens_zmod_two`, `Group.counterexample_wordHyperbolic_no_infiniteOrder_gens_dihedral_zero`):
- In $\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$, the element $g = (2, 1)$ has infinite order and is primitive (not a proper power $h^k$ for $k \ge 2$), yet $C_G(g)$ does not split as $\langle g \rangle \sqcup T$ for any finite subgroup $T$.
- Both $\mathbb{Z}/2\mathbb{Z}$ (finite) and $D_\infty$ (infinite virtually cyclic) are word-hyperbolic groups that fail to be non-elementary word-hyperbolic and admit no generating set consisting solely of infinite-order elements.

**Main declarations**

- `TauCeti.IsWordHyperbolicGroup.exists_card_le_of_finite`
- `MulAction.IsAcylindrical.isVirtuallyCyclic_centralizer_of_isLoxodromic`
- `TauCeti.IsWordHyperbolicGroup.isVirtuallyCyclic_centralizer`, `TauCeti.IsWordHyperbolicGroup.centralizerMulEquivIntProd`, `TauCeti.IsWordHyperbolicGroup.centralizerMulEquivIntProd_apply_fst`, `TauCeti.IsWordHyperbolicGroup.centralizerMulEquivIntProd_apply_snd_coe`, `TauCeti.IsWordHyperbolicGroup.centralizerMulEquivIntProd_symm_apply_coe`, `TauCeti.IsWordHyperbolicGroup.centralizer_eq_zpowers_sup_finite_of_hom_int`, `TauCeti.IsWordHyperbolicGroup.centralizer_eq_zpowers_sup_finite_of_exists_hom_int`
- `Group.IsNonElementaryWordHyperbolic.isNonelementary_mulCayley`, `Group.isNonElementaryWordHyperbolic_of_isNonelementary_mulCayley`, `Group.isNonElementaryWordHyperbolic_iff_isNonelementary_mulCayley`, `Group.IsNonElementaryWordHyperbolic.exists_generators_not_isOfFinOrder`, `Group.IsNonElementaryWordHyperbolic.exists_finite_closure_eq_top_not_isOfFinOrder`, `Group.isNonElementaryWordHyperbolic_of_exists_rank_two_ab`
- `Group.primitiveNonSplitElement`, `TauCeti.isWordHyperbolicGroup_multiplicative_int_prod_zmod_two`, `Group.counterexample_primitive_centralizer_not_zpowers_sup_finite`, `Group.counterexample_wordHyperbolic_no_infiniteOrder_gens_zmod_two`, `Group.counterexample_wordHyperbolic_no_infiniteOrder_gens_dihedral_zero`

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Dahmani, Guirardel & Osin 2016](https://doi.org/10.1090/memo/1156), *Hyperbolically embedded subgroups and rotating families in groups acting on hyperbolic spaces*


### Hyperbolic Interior Orbit Preservation and Commutator Displacement Bound

`PaperLib.Geometry.Group.HyperbolicCommutatorBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/HyperbolicCommutatorBound.lean) · 14 public theorems · 0 definitions · 1,469 lines

This module establishes metric estimates for isometric group actions on $\delta$-hyperbolic pseudometric spaces along interior points lying near a geodesic segment between two endpoints $x, y \in X$.

**Main declarations**

- `PaperLib.Metric.dist_le_of_gromovProduct_le`
- `PaperLib.Metric.dist_le_of_gromovProduct_le_of_le`
- `PaperLib.Metric.gromovProduct_between_transfer`
- `PaperLib.MulAction.gromovProduct_smul_le`
- `PaperLib.MulAction.dist_inv_smul_endpoint_le`
- `PaperLib.MulAction.orient_and_isLoxodromic_of_move`
- `PaperLib.MulAction.orbit_chain_gromovProduct_le`
- `PaperLib.MulAction.dist_pow_le_mul_stableTranslationLength`
- `PaperLib.MulAction.dist_inv_pow_le_mul_stableTranslationLength`
- `PaperLib.MulAction.dist_smul_endpoint_gt_of_shift`
- `PaperLib.MulAction.dist_smul_endpoint_ge_of_shift_of_dist_gt`
- `PaperLib.MulAction.gromovProduct_inv_smul_self_smul_le`
- `PaperLib.MulAction.interior_orbit_stay_near`
- `PaperLib.MulAction.commutator_disp_le`

**Literature-linked results**

- *theorem, exact match* — Uniform Gromov-product, orbit-chain, shift-transfer, and commutator displacement bounds along interior points near geodesic segments in `δ`-hyperbolic spaces. (14 declarations; Gromov 1987; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Hyperbolic Cone-Point Actions, Bootstraps, and Quotient Approximations

`PaperLib.Geometry.Group.HyperbolicConeAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/HyperbolicConeAction.lean) · 45 public theorems · 24 definitions · 1,498 lines

This module develops shared geometric group-theoretic carriers for isometric actions on metric and $\delta$-hyperbolic length spaces equipped with separated cone-point systems:

**Main declarations**

- ### Part I. Signed Angles, Cone-Point Systems, Classification, and Equivariant Pairs
- `PaperLib.AddSubgroup.exists_unique_signedAngleRep`, `PaperLib.AddSubgroup.signedAngleRep`, `PaperLib.AddSubgroup.signedAngleRep_mem_Ioc`, `PaperLib.AddSubgroup.mk_signedAngleRep`, `PaperLib.AddSubgroup.signedAngleRep_mk_of_mem`, `PaperLib.AddSubgroup.signedAngleRep_zero`: canonical signed representative in $(-\Theta / 2, \Theta / 2]$ modulo $\Theta\mathbb{Z}$.
- `PaperLib.MulAction.toIsometryEquiv`, `PaperLib.MulAction.ConePoints`, `PaperLib.MulAction.thickPart`: induced self-isometry equivalences, invariant $2\rho$-separated cone-point systems, and $\rho$-thick parts.
- `PaperLib.MulAction.IsConical`, `PaperLib.MulAction.IsVisible`, `PaperLib.MulAction.IsConicallyElusive`, `PaperLib.MulAction.IsElusiveSubgroup`, `PaperLib.MulAction.IsEllipticSubgroup`: conical, visible, conically elusive, and elliptic classification (requiring $\gamma \neq 1$ for conical elements).
- `PaperLib.MulAction.IsEquivariantPairHom`, `PaperLib.MulAction.IsEquivariantPairEpi`: equivariant pair morphisms and epimorphisms between group actions.
- ### Part II. Hyperbolic Action Classes, Bootstraps, Quotient Approximations, and Limit Groups
- `PaperLib.MulAction.InPreferredClass`: hyperbolic cone-point action class $\mathfrak{H}_{\delta, C}$ parameterized by hyperbolicity constant $\delta > 0$ and cone-radius ratio $C$.
- `PaperLib.MulAction.IsTauBootstrap`, `PaperLib.MulAction.IsBootstrapForExponent`: $\tau$-bootstraps and exponent-$n$ bootstraps for hyperbolic isometric actions of CSA groups.
- `PaperLib.MulAction.ApproximationSequence`, `PaperLib.MulAction.IsApproximationOf`, `PaperLib.MulAction.IsMinimalApproximation`: direct-limit quotient approximation sequences along an arbitrary target homomorphism $\pi_0 : \Gamma \to Q$ and minimal relative approximations.
- `PaperLib.MulAction.preferredClassMarkings`, `PaperLib.MulAction.LimitGroupsOverPreferredClass`, `PaperLib.MulAction.IsDivergentLimitGroup`: marked-group closure and divergent limit groups over $\mathfrak{H}_{\delta, C}$.

**Literature-linked results**

- *theorem, close match* — Monotonicity, functoriality, minimal approximation, and limit-group closure lemmas for hyperbolic cone-point actions. (45 declarations; Dahmani, Guirardel & Osin 2016; Gromov 1987; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Dahmani, Guirardel & Osin 2016](https://doi.org/10.1090/memo/1156), *Hyperbolically embedded subgroups and rotating families in groups acting on hyperbolic spaces*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Geometric Action Invariants and Homomorphism Energies on Hyperbolic Spaces

`PaperLib.Geometry.Group.HyperbolicInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/HyperbolicInvariants.lean) · 71 public theorems · 13 definitions · 942 lines

This module defines basepoint-independent elementary/non-elementary classification, approximate fixed-point sets, $\ell^1$ and $\ell^\infty$ homomorphism energies, and the three fundamental metric invariants of isometric group actions on Gromov hyperbolic spaces: the injectivity radius, the acylindricity function and global acylindricity parameter, and the $\nu$-invariant.

**Main declarations**

- `MulAction.IsNonElementaryAction`, `MulAction.IsElementaryAction`: basepoint-free classification via $\exists o \in X,\; 3 \le |\Lambda \Gamma|_o$, with subgroup monotonicity.
- `MulAction.actionApproxFix`: approximate fixed-point sets $\mathrm{Fix}(U, d) = \{x \in X \mid \forall g \in U,\; d(g \cdot x, x) \le d\}$.
- `MulAction.homEnergyL1At`, `MulAction.homEnergyLInfAt`, `MulAction.homEnergyL1`, `MulAction.homEnergyLInf`, `MulAction.homEnergyL1Restricted`: pointwise, global, and restricted $\ell^1$ and $\ell^\infty$ energies of a homomorphism $\varphi : G \to \Gamma$, with $\lambda_\infty(\varphi, U) \le \lambda_1(\varphi, U) \le |U| \lambda_\infty(\varphi, U)$.
- `MulAction.injectivityRadius`, `MulAction.acylindricityParam`, `MulAction.nuInvariant`, `MulAction.globalAcylindricityParam`: geometric invariants, Margulis bound, subgroup monotonicity, rescaling homogeneity, and concrete witnesses on `Multiplicative ℤ` acting on `ℝ`.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*


### Roughly Geodesic Chains and Non-Elementary Subgroups on Hyperbolic Length Spaces

`PaperLib.Geometry.Group.HyperbolicLengthAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/HyperbolicLengthAction.lean) · 4 public theorems · 2 definitions · 731 lines

This module develops foundational results for length spaces and isometric group actions on Gromov hyperbolic length spaces:

1. **Length spaces are $2$-roughly geodesic and admit $\varepsilon$-geodesic chains**: any two points in a length space admit intermediate points at prescribed distances along a path of total variation within $\varepsilon$ of their distance, and every length space is $2$-roughly geodesic.
2. **Loxodromic boundary endpoints and elementary pair reduction**: in a Gromov hyperbolic length space, a non-elementary subgroup generated by a set $U$ contains an element $\gamma \in U$ generating a non-elementary two-generator subgroup with a given loxodromic element $\tau$, and if $\langle \gamma, \tau \rangle$ acts non-elementarily with $\gamma$ loxodromic, then $\langle \tau \gamma \tau^{-1} \gamma^{-1}, \gamma \rangle$ also acts non-elementarily.

**Main declarations**

- `MulAction.exists_two_points_on_eps_geodesic`: two intermediate points along an $\varepsilon$-geodesic path at prescribed distances from the basepoint.
- `MulAction.isRoughlyGeodesicWith_two_of_isLengthSpace`: every length space is $2$-roughly geodesic.
- `MulAction.isNonElementaryAction_closure_imp_exists_pair`: reducing a non-elementary action of $\langle U \rangle$ to a non-elementary pair $\langle \gamma, \tau \rangle$.
- `MulAction.isNonElementaryAction_commutator_pair`: preserving non-elementarity upon passing from $\langle \gamma, \tau \rangle$ to $\langle [\tau, \gamma], \gamma \rangle$.

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Margulis Acylindricity Lemma for Hyperbolic Length Spaces

`PaperLib.Geometry.Group.MargulisAcylindricity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/MargulisAcylindricity.lean) · 6 public theorems · 0 definitions · 572 lines

This module proves the generalized Margulis acylindricity bound for an isometric action of a group $\Gamma$ on a $\delta$-hyperbolic length space $X$ ($\delta > 0$): $$A(\Gamma, X, d) \le \bigl(\nu(\Gamma, X) + 3\bigr) d + A(\Gamma, X, 400\delta) + 24\delta$$ for every $d \ge 0$, together with the global acylindricity bound $$A(\Gamma, X) \le A(\Gamma, X, 400\delta) + 24\delta.$$

**Main declarations**

- `PaperLib.MulAction.acylindricityParam_le_margulis`: scale-$d$ Margulis acylindricity bound.
- `PaperLib.MulAction.globalAcylindricityParam_le_of_isLengthSpace`: global acylindricity bound $A(\Gamma, X) \le A(\Gamma, X, 400\delta) + 24\delta$.
- `PaperLib.MulAction.margulis_witness_int_real`, `PaperLib.MulAction.globalAcylindricityParam_witness_int_real`, `PaperLib.MulAction.not_isGromovHyperbolicWith_one_prod_real`, `PaperLib.MulAction.ediam_actionApproxFix_elementary_gt_acylindricityParam`: concrete positive and negative witnesses on `Multiplicative ℤ` acting on `ℝ` and on `ℝ × ℝ`.

**Literature-linked results**

- *theorem, close match* — Proof of the generalized Margulis acylindricity bound in terms of displacement invariants and hyperbolicity constant `δ`. (6 declarations; Gromov 1987; Osin 2015; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Osin 2015](https://doi.org/10.1090/tran/6343), *Acylindrically hyperbolic groups*


### Cayley Graphs, Word Metrics, Closed-Ball Finiteness, and Generating-Family Invariance

`PaperLib.Geometry.Group.WordMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Group/WordMetric.lean) · 63 public theorems · 9 definitions · 874 lines

Given a group $G$ and an indexed generating family $P : \iota \to G$ with $\langle P(\iota) \rangle = G$, Mathlib's `Group.Generators.wordLength` defines a group norm on $G$ whose associated normed-group structure `Group.Generators.normedGroup` induces the left-invariant word metric $d_P(g, h) = |g^{-1} h|_P$, while `SimpleGraph.mulCayley` equips $G$ with the undirected Cayley graph of any subset $s \subseteq G$.

**Main declarations**

- `SimpleGraph.mulCayleyLeftIso`, `SimpleGraph.mulCayley_reachable_iff`, `SimpleGraph.mulCayley_connected_iff`.
- `Group.Generators.mulCayley`, `Group.Generators.connected_mulCayley`, `Group.Generators.edist_mulCayley`, `Group.Generators.dist_mulCayley`, `Group.Generators.wordVertex`, `Group.Generators.IsGeodesic.of_append_left`, `Group.Generators.IsGeodesic.of_append_right`, `Group.Generators.IsGeodesic.isGeodesic_take`, `Group.Generators.IsGeodesic.isGeodesic_drop`, `Group.Generators.IsGeodesic.wordLength_wordVertex_inv_mul`, `Group.Generators.IsGeodesic.cast_wordLength_wordVertex_inv_mul`, `Group.Generators.IsGeodesic.mulCayley_adj_wordVertex_succ`.
- `FreeGroup.basisGenerators`, `FreeGroup.wordLength_basisGenerators`.
- `Group.Generators.closedWordBall`, `Group.Generators.finite_closedWordBall`, `Group.Generators.dist_normedGroup_eq`, `Group.Generators.norm_normedGroup_eq`, `Group.Generators.closedBall_normedGroup_eq_closedWordBall`, `Group.Generators.isIsometricSMul_normedGroup`, `Group.Generators.discreteTopology_normedGroup`, `Group.Generators.properSpace_normedGroup`, `Group.Generators.wordProd_map`, `Group.Generators.wordLength_map_le`, `Group.Generators.image_closedWordBall_map`.
- `Group.Generators.changeGenBound`, `Group.Generators.wordLength_le_changeGenBound_mul`, `Group.Generators.exists_biLipschitzWith_id`, `Group.Generators.exists_isQuasiIsometry_id`, `Group.Generators.isQuasiIsometric_normedGroup`, `Group.Generators.intStdGenerators`, `Group.Generators.wordLength_intStdGenerators`, `Group.Generators.intTwoThreeGenerators`, `Group.Generators.wordLength_intTwoThreeGenerators_six`, `Group.Generators.wordLength_intTwoThreeGenerators_six_ne`, `Group.Generators.not_connected_mulCayley_int_two`.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


