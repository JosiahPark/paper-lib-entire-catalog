# Permutation Triple

Area `PaperLib.Combinatorics.PermutationTriple` of DeepMind's PaperLib: 10 modules, 502 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Clean` | 48 | Clean Ribbon Maps, Euler's Polyhedral Formula, and Walsh's Edge-Doubling |
| `GaloisClosure` | 112 | Uniform Ramification, Hurwitz's `84(g - 1)` Bound, and Galois Closures |
| `Morphism` | 131 | Covering Morphisms, Deck Rigidity, and Pointed-Cover Enumeration |
| `PlaneTreeFactorization` | 45 | Plane-Tree Permutation-Triple Factorizations with Prescribed Cycle Profiles |
| `Ramification` | 60 | Ramification Excess, Combinatorial Riemann–Hurwitz, and Bicolored Plane Trees |
| `SingleCycle/Basic` | 55 | Genus-Zero Single-Cycle Permutation Triples |
| `SingleCycle/Commutator` | 12 | Iterated Commutators of Genus-Zero Single-Cycle Permutation Triples |
| `SingleCycle/Generation` | 19 | Primitivity, Monodromy Generation, and Commutator Normal Closure for Single-Cycle Triples |
| `SingleCycle/Rigidity` | 6 | Support Intersection and Weak Rigidity of Genus-Zero Single-Cycle Triples |
| `SingleCycle/Witnesses` | 14 | Sharpness Witnesses for Genus-Zero Single-Cycle Permutation Triples |

### Clean Ribbon Maps, Euler's Polyhedral Formula, and Walsh's Edge-Doubling

`PaperLib.Combinatorics.PermutationTriple.Clean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/Clean.lean) · 48 public theorems · 6 definitions · 589 lines

This module develops Grothendieck's pre-clean and clean permutation triples (combinatorial surface ribbon maps), Euler's polyhedral formula `V - E + F = χ`, and Walsh's canonical bipartite edge-doubling construction on `TauCeti.PermutationTriple`:

- **Block-exchange involution (`Equiv.Perm.finBlockSwap`)**: canonical fixed-point-free involution on `Fin (n + n)` swapping `Fin.castAdd n i` and `Fin.natAdd n i` via `finSumFinEquiv` and exchanging the two blocks of `finSumPerm` under conjugation.
- **Pre-clean and clean ribbon maps (`IsPreclean`, `IsClean`)**: pre-cleanliness (`σ₁² = 1`) and cleanliness (`σ₁² = 1` with no fixed points) are invariant under sheet relabeling, sheet transport, and Poincaré vertex–face duality `swap0Inf`. For a clean degree-`n` triple `t`, every sheet has minimal period `2` under `t.σ1`, `t.σ1.partition.parts` consists of `orbitCount t.σ1` parts equal to `2`, `2 * orbitCount t.σ1 = n` (so `n` is even), and Euler's polyhedral formula `t.eulerChar = orbitCount t.σ0 - orbitCount t.σ1 + orbitCount t.σinf` holds in `ℤ`.
- **Walsh's bipartite edge-doubling (`walshDouble`)**: sends any degree-`n` triple `t` (hypermap) to the clean degree-`(n + n)` triple `ofTwo (finSumPerm t.σ0 t.σ1) (finBlockSwap n)`. The map `walshDouble` is injective and equivariant under diagonal relabeling `finSumPerm ρ ρ`, doubles every part of `t.cycleData.2.2`, has cycle counts `(c(σ₀) + c(σ₁), n, c(σ_∞))`, and preserves `eulerChar`, `IsConnected`, and `genus` identically.

**Main declarations**

- `Equiv.Perm.finBlockSwap`: canonical fixed-point-free block-exchange involution on `Fin (n + n)`.
- `TauCeti.PermutationTriple.IsPreclean`, `TauCeti.PermutationTriple.IsClean`: pre-clean and clean permutation triples, with invariance under `smul`, `transport`, and `swap0Inf`.
- `TauCeti.PermutationTriple.IsClean.minimalPeriod_σ1`, `TauCeti.PermutationTriple.IsClean.parts_partition_σ1`, `TauCeti.PermutationTriple.IsClean.two_mul_orbitCount_σ1`, `TauCeti.PermutationTriple.IsClean.even_degree`, `TauCeti.PermutationTriple.IsClean.eulerChar_eq`: cycle structure, even degree, and Euler's polyhedral formula for clean triples.
- `TauCeti.PermutationTriple.walshDouble`, `TauCeti.PermutationTriple.isClean_walshDouble`, `TauCeti.PermutationTriple.walshDouble_injective`, `TauCeti.PermutationTriple.walshDouble_smul`, `TauCeti.PermutationTriple.cycleData_walshDouble`, `TauCeti.PermutationTriple.eulerChar_walshDouble`, `TauCeti.PermutationTriple.isConnected_walshDouble_iff`, `TauCeti.PermutationTriple.genus_walshDouble`: Walsh's bipartite edge-doubling construction and its exact combinatorial and topological preservation theorems.

**Literature-linked results**

- *theorem, exact match* — Combinatorial Euler polyhedral formula V - E + F = chi and genus/connectivity preservation under Walsh's bipartite edge-doubling construction. (48 declarations; Walsh 1975; Jones & Singerman 1978; Zvonkin 1997)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Walsh 1975](https://doi.org/10.1016/0095-8956(75)90042-8), *Hypermaps versus bipartite maps*; [Jones & Singerman 1978](https://doi.org/10.1112/plms/s3-37.2.273), *Theory of Maps on Orientable Surfaces*; [Zvonkin 1997](https://doi.org/10.1016/s0895-7177(97)00210-0), *Matrix integrals and map enumeration: An accessible introduction*


### Uniform Ramification, Hurwitz's `84(g - 1)` Bound, and Galois Closures

`PaperLib.Combinatorics.PermutationTriple.GaloisClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/GaloisClosure.lean) · 112 public theorems · 7 definitions · 1,026 lines

For a permutation triple `t` of degree `n` with order triple `(a, b, c) = t.orderTriple`, the orbifold lower bound `n * χᵒʳᵇ(a, b, c) ≤ χ(t)` becomes an exact rational identity whenever every branch permutation has cycles of uniform length — as holds automatically for every regular triple — locking the genus of `t` to its geometry type and yielding Hurwitz's sharp `84(g - 1)` bound in genus `g ≥ 2`. Pushing an arbitrary triple `t` forward along the left regular permutation representation of its monodromy group constructs the Galois closure `t.galoisClosure e`, a regular cover with the same order triple and geometry type as `t`.

**Main declarations**

- `TauCeti.PermutationTriple.IsUniformlyRamified`: uniform ramification predicate (`orbitCount * orderOf = n` at `0`, `1`, `∞`), invariant under relabeling, transport, isomorphism, and branch-point permutations.
- `TauCeti.PermutationTriple.leftRegMonodromyHom`, `TauCeti.PermutationTriple.galoisClosure`, `TauCeti.PermutationTriple.galoisProj`: left regular monodromy representation, Galois closure, and sheet evaluation projection.
- `TauCeti.PermutationTriple.IsRegular.minimalPeriod_eq_orderOf`, `TauCeti.PermutationTriple.IsRegular.parts_partition_eq_replicate`, `TauCeti.PermutationTriple.IsRegular.isUniformlyRamified`, `TauCeti.PermutationTriple.IsUniformlyRamified.eulerChar_eq_mul_orbifoldEulerChar`: uniform cycle lengths in regular covers and the exact rational orbifold Euler characteristic identity.
- `TauCeti.PermutationTriple.geometryType_eq_spherical_iff_genus_eq_zero`, `TauCeti.PermutationTriple.geometryType_eq_euclidean_iff_genus_eq_one`, `TauCeti.PermutationTriple.geometryType_eq_hyperbolic_iff_two_le_genus`: genus–geometry trichotomy for connected uniformly ramified and regular covers.
- `TauCeti.PermutationTriple.degree_le_84_mul_genus_sub_one`, `TauCeti.PermutationTriple.degree_eq_84_mul_genus_sub_one_iff`, `TauCeti.PermutationTriple.IsRegular.card_automorphismGroup_le_84_mul_genus_sub_one`: Hurwitz's `84(g - 1)` degree, monodromy, and automorphism bounds and `{2, 3, 7}` equality characterization.
- `TauCeti.PermutationTriple.isRegular_galoisClosure`, `TauCeti.PermutationTriple.monodromyGroupGaloisClosureMulEquiv`, `TauCeti.PermutationTriple.automorphismGroupGaloisClosureMulEquiv`, `TauCeti.PermutationTriple.orderTriple_galoisClosure`, `TauCeti.PermutationTriple.geometryType_galoisClosure`, `TauCeti.PermutationTriple.ncard_preimage_galoisProj`, `TauCeti.PermutationTriple.genus_le_genus_galoisClosure`, `TauCeti.PermutationTriple.ofBijective_galoisProj_smul_galoisClosure`: universal regularity, group isomorphisms, order/geometry preservation, intermediate projection, and idempotence.
- `TauCeti.PermutationTriple.tetrahedralTriple`: degree-`4` alternating triple of genus `0` and Euclidean signature `(3, 3, 3)` whose degree-`12` Galois closure has genus `1`.

**Literature-linked results**

- *theorem, exact match* — Exact orbifold Euler-characteristic identity for uniformly ramified triples, Hurwitz's sharp 84(g - 1) bound in genus g >= 2, and Galois-closure regularity theorems. (112 declarations; Hurwitz 1892; Jones & Singerman 1978; Belyi 1980)

**Sources**: [Girondo & González-Diez 2012](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d'Enfants*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*; [Malle & Matzat 1999](https://doi.org/10.1007/978-3-662-12123-8), *Inverse Galois Theory*; [Hurwitz 1892](https://doi.org/10.1007/bf01443420), *Ueber algebraische Gebilde mit eindeutigen Transformationen in sich*; [Jones & Singerman 1978](https://doi.org/10.1112/plms/s3-37.2.273), *Theory of Maps on Orientable Surfaces*; [Belyi 1980](https://doi.org/10.1070/im1980v014n02abeh001096), *On Galois extensions of a maximal cyclotomic field*


### Covering Morphisms, Deck Rigidity, and Pointed-Cover Enumeration

`PaperLib.Combinatorics.PermutationTriple.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/Morphism.lean) · 131 public theorems · 26 definitions · 1,088 lines

This module develops covering morphisms and isomorphisms between permutation triples of arbitrary finite degrees, third-branch intertwining, branch-point functoriality, automatic surjectivity, unique lifting rigidity, uniform fiber transport, endomorphism invertibility, and pointed-relabeling enumeration for connected and marked isomorphism classes.

**Main declarations**

- `TauCeti.PermutationTriple.Hom`, `TauCeti.PermutationTriple.Iso`: covering morphisms and isomorphisms with `FunLike`, `EquivLike`, `Fintype`, `DecidableEq`, and self-isomorphism `Group`.
- `TauCeti.PermutationTriple.Hom.ofBlockIndex`, `TauCeti.PermutationTriple.Hom.reindexBranchPoints`, `TauCeti.PermutationTriple.Iso.ofTransport`, `TauCeti.PermutationTriple.Iso.ofSmul`, `TauCeti.PermutationTriple.nonempty_iso_iff_equivalent`: block-quotient projections, branch-point functoriality, and relabeling equivalence.
- `TauCeti.PermutationTriple.Hom.surjective_of_isConnected`, `TauCeti.PermutationTriple.Hom.eq_of_apply_eq`, `TauCeti.PermutationTriple.card_hom_le_of_isConnected`, `TauCeti.PermutationTriple.Hom.isBlock_preimage_singleton`, `TauCeti.PermutationTriple.Hom.ncard_preimage_singleton_mul_eq`, `TauCeti.PermutationTriple.dvd_of_nonempty_hom`, `TauCeti.PermutationTriple.Iso.toHomEquivOfIsConnected`, `TauCeti.PermutationTriple.isoSelfMulEquivAutomorphismGroup`, `TauCeti.PermutationTriple.IsConnected.isRegular_iff_card_hom_self`: rigidity and deck group.
- `TauCeti.ConnectedIsoClass.card_orbitFinset_mul_card_automorphismGroup`, `TauCeti.isCancelSMul_connectedTriple_prod`, `TauCeti.isCancelSMul_stabilizer_connectedTriple`, `TauCeti.MarkedIsoClass.factorial_pred_mul_card`, `TauCeti.MarkedIsoClass.forgetFiberEquiv`: orbit-stabilizer, free pointed actions, rooted Hurwitz count, and marked forgetful fibers.

**Literature-linked results**

- *theorem, exact match* — Third-branch intertwining, surjectivity, unique lifting rigidity, uniform fiber transport, endomorphism invertibility, and orbit-stabilizer enumeration of pointed covers. (131 declarations; Jones & Singerman 1978; Belyi 1980; Goulden & Jackson 1997)

**Sources**: [Girondo & González-Diez 2012](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d'Enfants*; [Schneps 1994](https://doi.org/10.1017/cbo9780511569302), *The Grothendieck Theory of Dessins d'Enfants*; [Jones & Singerman 1978](https://doi.org/10.1112/plms/s3-37.2.273), *Theory of Maps on Orientable Surfaces*; [Belyi 1980](https://doi.org/10.1070/im1980v014n02abeh001096), *On Galois extensions of a maximal cyclotomic field*; [Goulden & Jackson 1997](https://doi.org/10.1090/s0002-9939-97-03880-x), *Transitive factorisations into transpositions and holomorphic mappings on the sphere*


### Plane-Tree Permutation-Triple Factorizations with Prescribed Cycle Profiles

`PaperLib.Combinatorics.PermutationTriple.PlaneTreeFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/PlaneTreeFactorization.lean) · 45 public theorems · 5 definitions · 882 lines

This module develops existence, necessity, conjugacy, and non-uniqueness for bicolored plane trees (`TauCeti.PermutationTriple.IsPlaneTree`) with prescribed nontrivial cycle multiplicities `(d₀, d₁)` over branch points `0` and `1`:

- **Cycle-multiplicity predicates (`HasCycleMultiplicity`, `nontrivialCycleProfile`)**: `HasCycleMultiplicity σ d` asserts that every cycle length `j ≥ 2` occurs `d j` times in `σ.partition.parts`. The canonical finitely supported profile `nontrivialCycleProfile σ` determines `σ.partition.parts`, conjugacy, `σ.reflectionLength`, and `σ.support.card`.
- **Admissible profiles (`IsAdmissiblePlaneTreeProfile`)**: `1 ≤ m`, `d₀, d₁ : ℕ →₀ ℕ` supported on `{j | 2 ≤ j}`, `∑ (j - 1) d₀(j) + ∑ (j - 1) d₁(j) + 1 = m`, `∑ j d₀(j) ≤ m`, and `∑ j d₁(j) ≤ m`. Necessity holds for every plane tree via `isPlaneTree_iff_reflectionLength_add`.
- **Existence (`exists_isPlaneTree_of_isAdmissiblePlaneTreeProfile`)**: every admissible profile is realized by a plane tree `t : PermutationTriple m`, proved by strong induction on `m` via fixed-point cycle attachment and `List.IsSwapForest.orbitCount_mul_add_length`, together with a `Finset.Icc 2 n` function form (`exists_isPlaneTree_of_finset_profile`).
- **Conjugacy and witnesses**: plane trees with identical `(d₀, d₁)` have pairwise conjugate components (`isConj_components_of_hasCycleMultiplicity`) and are simultaneously conjugate when one branch vanishes (`equivalent_of_isPlaneTree_of_eq_zero_right`, `_left`). In degree `6` with `(Finsupp.single 4 1, Finsupp.single 2 2)`, two explicit plane trees are not simultaneously conjugate (`planeTreeNonUniqueWitness_spec`), and `not_isAdmissiblePlaneTreeProfile_support_overflow` shows sharpness of the support-size bound.

**Main declarations**

- `TauCeti.PermutationTriple.HasCycleMultiplicity`, `nontrivialCycleProfile`, `HasCycleMultiplicity.isConj_of_eq`, `HasCycleMultiplicity.reflectionLength_eq`, `HasCycleMultiplicity.support_sum_le`.
- `TauCeti.PermutationTriple.IsAdmissiblePlaneTreeProfile`, `IsPlaneTree.isAdmissiblePlaneTreeProfile`.
- `TauCeti.PermutationTriple.exists_isPlaneTree_of_isAdmissiblePlaneTreeProfile`, `exists_isPlaneTree_hasCycleMultiplicity_iff`, `exists_isPlaneTree_of_finset_profile`.
- `TauCeti.PermutationTriple.isConj_components_of_hasCycleMultiplicity`, `equivalent_of_isPlaneTree_of_eq_zero_right`, `equivalent_of_isPlaneTree_of_eq_zero_left`.
- `TauCeti.PermutationTriple.planeTreeNonUniqueWitness₁`, `planeTreeNonUniqueWitness₂`, `planeTreeNonUniqueWitness_spec`, `not_isAdmissiblePlaneTreeProfile_support_overflow`.

**Literature-linked results**

- *theorem, exact match* — Existence, arithmetic necessity, conjugacy, and non-uniqueness theorems for bicolored plane-tree permutation triples with prescribed cycle profiles. (45 declarations; Goulden & Jackson 1997; Zvonkin 1997; Shabat & Voevodsky 2007; Walsh 1975)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Schneps 1994](https://doi.org/10.1017/cbo9780511569302), *The Grothendieck Theory of Dessins d'Enfants*; [Goulden & Jackson 1997](https://doi.org/10.1090/s0002-9939-97-03880-x), *Transitive factorisations into transpositions and holomorphic mappings on the sphere*; [Zvonkin 1997](https://doi.org/10.1016/s0895-7177(97)00210-0), *Matrix integrals and map enumeration: An accessible introduction*; [Shabat & Voevodsky 2007](https://doi.org/10.1007/978-0-8176-4576-2_8), *Drawing Curves Over Number Fields*; [Walsh 1975](https://doi.org/10.1016/0095-8956(75)90042-8), *Hypermaps versus bipartite maps*


### Ramification Excess, Combinatorial Riemann–Hurwitz, and Bicolored Plane Trees

`PaperLib.Combinatorics.PermutationTriple.Ramification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/Ramification.lean) · 60 public theorems · 4 definitions · 551 lines

This module formalizes the reflection-length (ramification-excess) formulation of the combinatorial Riemann–Hurwitz formula on `TauCeti.PermutationTriple` and characterizes Shabat polynomial triples and bicolored plane trees as reflection geodesics:

- **Permutation reflection length (`Equiv.Perm.reflectionLength`)**: for `σ : Perm (Fin n)`, `σ.reflectionLength := n - TauCeti.orbitCount σ` equals the minimal length of a transposition factorization of `σ` (`Equiv.Perm.isLeast_reflectionLength`) and the cycle-length ramification sum `(σ.partition.parts.map (· - 1)).sum` (`Equiv.Perm.reflectionLength_eq_sum_pred_parts`). It characterizes `1` (`r(σ) = 0`) and transpositions (`r(σ) = 1`), determines `Perm.sign σ` by parity, and satisfies `r(σ * τ) ≤ r(σ) + r(τ)`.
- **Total ramification and Riemann–Hurwitz (`totalRamification`)**: for `t : PermutationTriple n`, `t.totalRamification := r(σ₀) + r(σ₁) + r(σ_∞)` satisfies `t.eulerChar = 2 * n - R(t)` in `ℤ`, is always even, is invariant under sheet relabeling, sheet transport, and all `S₃` branch-point reindexings, and is additive over `disjointSum`. For connected `t`, `t.totalRamification = 2 * (n - 1 + t.genus)`, yielding the four-way equivalence for genus zero and two-point unramified rigidity.
- **Polynomial triples and plane trees (`IsPolynomialTriple`, `IsPlaneTree`)**: every polynomial triple (`n ≠ 0` and `orbitCount t.σinf = 1`) is automatically connected with `orbitCount t.σ0 + orbitCount t.σ1 + 2 * t.genus = n + 1`, characterizing plane trees both by `orbitCount t.σ0 + orbitCount t.σ1 = n + 1` and by reflection geodesic additivity `t.σ0.reflectionLength + t.σ1.reflectionLength = t.σinf.reflectionLength`.

**Main declarations**

- `Equiv.Perm.reflectionLength`: ramification excess `n - TauCeti.orbitCount σ` on `Perm (Fin n)`.
- `Equiv.Perm.reflectionLength_eq_sum_pred_parts`, `Equiv.Perm.reflectionLength_eq_zero_iff`, `Equiv.Perm.reflectionLength_eq_one_iff`, `Equiv.Perm.sign_eq_neg_one_pow_reflectionLength`, `Equiv.Perm.reflectionLength_mul_le`: partition-sum formula, characterizations of `0` and `1`, sign parity, and reflection triangle inequality.
- `TauCeti.PermutationTriple.totalRamification`, `TauCeti.PermutationTriple.eulerChar_eq_two_mul_sub_totalRamification`, `TauCeti.PermutationTriple.IsConnected.totalRamification_eq`, `TauCeti.PermutationTriple.IsConnected.genus_eq_zero_tfae`, `TauCeti.PermutationTriple.eq_one_and_degree_eq_one`: total ramification, Riemann–Hurwitz, genus-zero equivalences, and two-point unramified rigidity.
- `TauCeti.PermutationTriple.IsPolynomialTriple`, `TauCeti.PermutationTriple.IsPlaneTree`, `TauCeti.PermutationTriple.IsPolynomialTriple.isConnected`, `TauCeti.PermutationTriple.isPlaneTree_iff_orbitCount_add`, `TauCeti.PermutationTriple.isPlaneTree_iff_reflectionLength_add`: polynomial triples and plane trees.

**Literature-linked results**

- *theorem, exact match* — Reflection-length formulation of the combinatorial Riemann-Hurwitz formula and characterization of bicolored plane trees as reflection geodesics. (60 declarations; Hurwitz 1892; Shabat & Voevodsky 2007; Goulden & Jackson 1997)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Girondo & González-Diez 2012](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d'Enfants*; [Hurwitz 1892](https://doi.org/10.1007/bf01443420), *Ueber algebraische Gebilde mit eindeutigen Transformationen in sich*; [Shabat & Voevodsky 2007](https://doi.org/10.1007/978-0-8176-4576-2_8), *Drawing Curves Over Number Fields*; [Goulden & Jackson 1997](https://doi.org/10.1090/s0002-9939-97-03880-x), *Transitive factorisations into transpositions and holomorphic mappings on the sphere*


### Genus-Zero Single-Cycle Permutation Triples

`PaperLib.Combinatorics.PermutationTriple.SingleCycle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/SingleCycle/Basic.lean) · 55 public theorems · 7 definitions · 821 lines

This module develops the combinatorial foundation for genus-zero single-cycle permutation triples on `TauCeti.PermutationTriple`, corresponding to three-point branched covers of $\mathbb{P}^1$ of genus zero with a single ramification point above each of $0, 1, \infty$:

- **Arithmetic type (`IsGenusZeroSingleCycleData`)**: the symmetric condition $2 \le e_1, e_2, e_3 \le d$ and $e_1 + e_2 + e_3 = 2d + 1$, together with its $\mathfrak{S}_3$ symmetries, degree lower bound $3 \le d$, and parity constraints.
- **Single-cycle triples (`IsSingleCycleOfLengths`) and reversal (`reverse`)**: characterization of triples whose three components are single cycles of lengths $e_1, e_2, e_3$, exact Riemann–Hurwitz bridge `genus = 0 ↔ IsGenusZeroSingleCycleData`, and the reversal involution `reverse t = (t.σinf⁻¹, t.σ1⁻¹, t.σ0⁻¹)` aligning opposite multiplication conventions.
- **Canonical Liu–Osserman generating triple (`singleCycleTriple`)**: explicit degree-$d$ connected genus-zero single-cycle triple with exact support formulas and singleton triple support intersection $\{e_3 - 1\}$.

**Main declarations**

- `TauCeti.PermutationTriple.IsGenusZeroSingleCycleData`, `TauCeti.PermutationTriple.IsSingleCycleOfLengths`, `TauCeti.PermutationTriple.reverse`: arithmetic type, single-cycle predicate, and reversal.
- `TauCeti.PermutationTriple.IsSingleCycleOfLengths.isGenusZeroSingleCycleData_iff_genus_eq_zero`: exact Riemann–Hurwitz equivalence for connected single-cycle triples.
- `TauCeti.PermutationTriple.singleCycleTriple`, `TauCeti.PermutationTriple.isSingleCycleOfLengths_singleCycleTriple`, `TauCeti.PermutationTriple.isConnected_singleCycleTriple`, `TauCeti.PermutationTriple.support_inter_singleCycleTriple`: canonical Liu–Osserman triple.

**Literature-linked results**

- *theorem, exact match* — Symmetric arithmetic laws, cycle-length verification, connectedness, and genus-zero Riemann-Hurwitz identities for canonical single-cycle permutation triples. (55 declarations; Liu & Osserman 2008; Hurwitz 1892; Jones & Singerman 1978)

**Sources**: [Völklein 1996](https://doi.org/10.1017/cbo9780511471117), *Groups as Galois Groups*; [Malle & Matzat 1999](https://doi.org/10.1007/978-3-662-12123-8), *Inverse Galois Theory*; [Liu & Osserman 2008](https://doi.org/10.1353/ajm.0.0031), *The irreducibility of certain pure-cycle Hurwitz spaces*; [Hurwitz 1892](https://doi.org/10.1007/bf01443420), *Ueber algebraische Gebilde mit eindeutigen Transformationen in sich*; [Jones & Singerman 1978](https://doi.org/10.1112/plms/s3-37.2.273), *Theory of Maps on Orientable Surfaces*


### Iterated Commutators of Genus-Zero Single-Cycle Permutation Triples

`PaperLib.Combinatorics.PermutationTriple.SingleCycle.Commutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/SingleCycle/Commutator.lean) · 12 public theorems · 1 definitions · 463 lines

This module defines the iterated commutator `t.iteratedCommutator := ⁅t.σ0, ⁅t.σ1, t.σinf⁆⁆` on `TauCeti.PermutationTriple`, establishes exact convention bridges to the opposite multiplication convention `(σ0⁻¹, σ1⁻¹, σinf⁻¹)` and to the reversed order `⁅t.σinf, ⁅t.σ1, t.σ0⁆⁆`, computes closed forms of `⁅σ1, σinf⁆` on the canonical Liu–Osserman triple `singleCycleTriple`, and proves the sharp nontriviality criterion `t.iteratedCommutator ≠ 1 ↔ ¬ (d = 3 ∧ e₁ = 3)`.

**Main declarations**

- `TauCeti.PermutationTriple.iteratedCommutator`, `TauCeti.PermutationTriple.iteratedCommutator_def`, `TauCeti.PermutationTriple.iteratedCommutator_smul`, `TauCeti.PermutationTriple.iteratedCommutator_mem_monodromyGroup`, `TauCeti.PermutationTriple.iteratedCommutator_mem_alternatingGroup`: definition and basic API.
- `TauCeti.PermutationTriple.iteratedCommutator_equivOppositeConvention`, `TauCeti.PermutationTriple.commutator_σinf_σ1_σ0_eq`: convention and reversal bridges.
- `TauCeti.PermutationTriple.singleCycleTriple_comm_σ1_σinf_of_e2_eq_deg`, `TauCeti.PermutationTriple.singleCycleTriple_comm_σ1_σinf_of_e3_eq_deg`, `TauCeti.PermutationTriple.singleCycleTriple_comm_σ1_σinf_of_e1_eq_deg`, `TauCeti.PermutationTriple.singleCycleTriple_comm_σ1_σinf_of_lt`: exact closed forms of `⁅σ1, σinf⁆` on `singleCycleTriple`.
- `TauCeti.PermutationTriple.iteratedCommutator_ne_one_iff`, `TauCeti.PermutationTriple.commutator_σinf_σ1_σ0_ne_one_iff`: sharp nontriviality criteria.

**Literature-linked results**

- *theorem, close match* — Convention bridges for opposite/reversed multiplication orders, closed forms on canonical Liu-Osserman triples, and sharp nontriviality conditions for iterated commutators. (12 declarations; Liu & Osserman 2008; Liu & Osserman 2006)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Liu & Osserman 2008](https://doi.org/10.1353/ajm.0.0031), *The irreducibility of certain pure-cycle Hurwitz spaces*; [Liu & Osserman 2006](https://doi.org/10.1007/s10801-006-6920-x), *Mochizuki's indigenous bundles and Ehrhart polynomials*


### Primitivity, Monodromy Generation, and Commutator Normal Closure for Single-Cycle Triples

`PaperLib.Combinatorics.PermutationTriple.SingleCycle.Generation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/SingleCycle/Generation.lean) · 19 public theorems · 1 definitions · 1,200 lines

This module proves the structural group-theoretic theorems for connected genus-zero single-cycle permutation triples on `TauCeti.PermutationTriple`:

- **Unconditional Hurwitz primitivity (`isPrimitive_of_isSingleCycleOfLengths`)**: Every connected genus-zero single-cycle permutation triple (with zero exceptions, including `(6; 4, 4, 5)`) has a primitive monodromy action on `Fin d`, proved via `TauCeti` block quotients (`blockQuotient` and `ncard_sameCycle_and_mem_mul_minimalPeriod_blockActionHom`).
- **Unconditional 3-cycle existence and Jordan alternating/symmetric dichotomy**: Every connected genus-zero single-cycle triple of type `(d; e₁, e₂, e₃)` with `¬ (d = 6 ∧ ({e₁, e₂, e₃} : Multiset ℕ) = {4, 4, 5})` satisfies `alternatingGroup (Fin d) ≤ t.monodromyGroup`, contains a 3-cycle in `t.monodromyGroup`, and obeys the exact dichotomy `t.monodromyGroup = alternatingGroup (Fin d)` when all `eᵢ` are odd (unconditionally) and `t.monodromyGroup = ⊤` when at least one `eᵢ` is even.
- **Unconditional normal closure theorem (`iteratedCommutatorNormalClosure_eq_alternatingGroup`)**: For every connected genus-zero single-cycle triple of type `(d; e₁, e₂, e₃)` excluding `(d = 3 ∧ e₁ = 3)`, `(d = 4 ∧ e₁ = 3)`, and `d = 6 ∧ {e₁, e₂, e₃} = {4, 4, 5}` (under sorted `e₁ ≤ e₂ ≤ e₃`, precisely `(d; e₁, e₂, e₃) ∉ {(4; 3, 3, 3), (6; 4, 4, 5)}`), the normal closure of `t.iteratedCommutator` in `t.monodromyGroup` equals `alternatingGroup (Fin d)`.

**Main declarations**

- `TauCeti.PermutationTriple.isPrimitive_of_isSingleCycleOfLengths`, `TauCeti.PermutationTriple.isPrimitive_singleCycleTriple`: unconditional Hurwitz primitivity.
- `TauCeti.PermutationTriple.alternatingGroup_le_monodromyGroup_of_isSingleCycleOfLengths`, `TauCeti.PermutationTriple.alternatingGroup_le_monodromyGroup_of_le`, `TauCeti.PermutationTriple.exists_isThreeCycle_mem_monodromyGroup`, `TauCeti.PermutationTriple.monodromyGroup_eq_alternatingGroup_of_odd`, `TauCeti.PermutationTriple.monodromyGroup_eq_top_of_even`, `TauCeti.PermutationTriple.monodromyGroup_dichotomy`: Jordan alternating/symmetric dichotomy.
- `TauCeti.PermutationTriple.iteratedCommutatorNormalClosure`, `TauCeti.PermutationTriple.iteratedCommutatorNormalClosure_def`, `TauCeti.PermutationTriple.iteratedCommutatorNormalClosure_eq_closure_conjugates`, `TauCeti.PermutationTriple.iteratedCommutatorNormalClosure_eq_alternatingGroup`, `TauCeti.PermutationTriple.iteratedCommutatorNormalClosure_eq_alternatingGroup_of_le`, `TauCeti.PermutationTriple.closure_conjugates_oppositeConvention_eq`, `TauCeti.PermutationTriple.closure_conjugates_σinf_σ1_σ0_eq`: normal closure of the iterated commutator.

**Literature-linked results**

- *theorem, close match* — Unconditional primitivity of connected genus-zero single-cycle triples, monodromy generation of A_d or S_d, and normal-closure theorems for iterated commutators. (19 declarations; Liu & Osserman 2008; Liu & Osserman 2006)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Cameron 1999](https://doi.org/10.1017/cbo9780511623677), *Permutation Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Liu & Osserman 2008](https://doi.org/10.1353/ajm.0.0031), *The irreducibility of certain pure-cycle Hurwitz spaces*; [Liu & Osserman 2006](https://doi.org/10.1007/s10801-006-6920-x), *Mochizuki's indigenous bundles and Ehrhart polynomials*


### Support Intersection and Weak Rigidity of Genus-Zero Single-Cycle Triples

`PaperLib.Combinatorics.PermutationTriple.SingleCycle.Rigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/SingleCycle/Rigidity.lean) · 6 public theorems · 0 definitions · 510 lines

This module proves that any connected genus-zero single-cycle permutation triple of type `(d; e₁, e₂, e₃)` has a unique common moved sheet across `σ0`, `σ1`, and `σinf`, and is simultaneously conjugate (`Equivalent`) to the canonical Liu–Osserman generating triple `singleCycleTriple d e₁ e₂ e₃ h` (Liu–Osserman weak rigidity).

**Main declarations**

- `TauCeti.PermutationTriple.support_σ0_union_σ1_eq_univ`, `TauCeti.PermutationTriple.support_σ1_union_σinf_eq_univ`, `TauCeti.PermutationTriple.support_σ0_union_σinf_eq_univ`: pairwise support covering in any connected permutation triple of degree `d ≥ 2`.
- `TauCeti.PermutationTriple.card_support_triple_inter`: the intersection of the three supports has cardinality `1`.
- `TauCeti.PermutationTriple.equivalent_singleCycleTriple`, `TauCeti.PermutationTriple.equivalent_of_isSingleCycleOfLengths`: simultaneous conjugacy (weak rigidity) of connected genus-zero single-cycle triples of given lengths `(e₁, e₂, e₃)`.

**Literature-linked results**

- *theorem, exact match* — Unique common moved sheet across sigma_0, sigma_1, and sigma_inf and Liu-Osserman weak rigidity showing simultaneous conjugacy to the canonical single-cycle triple. (6 declarations; Liu & Osserman 2008; Liu & Osserman 2006)

**Sources**: [Völklein 1996](https://doi.org/10.1017/cbo9780511471117), *Groups as Galois Groups*; [Malle & Matzat 1999](https://doi.org/10.1007/978-3-662-12123-8), *Inverse Galois Theory*; [Liu & Osserman 2008](https://doi.org/10.1353/ajm.0.0031), *The irreducibility of certain pure-cycle Hurwitz spaces*; [Liu & Osserman 2006](https://doi.org/10.1007/s10801-006-6920-x), *Mochizuki's indigenous bundles and Ehrhart polynomials*


### Sharpness Witnesses for Genus-Zero Single-Cycle Permutation Triples

`PaperLib.Combinatorics.PermutationTriple.SingleCycle.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationTriple/SingleCycle/Witnesses.lean) · 14 public theorems · 3 definitions · 550 lines

This module provides explicit compiling witnesses establishing the sharpness of every exception and hypothesis in `PaperLib.Combinatorics.PermutationTriple.SingleCycle.Commutator` and `PaperLib.Combinatorics.PermutationTriple.SingleCycle.Generation`:

1. **Type `(3; 3, 2, 2)`**: `iteratedCommutator = 1` and `iteratedCommutatorNormalClosure = ⊥`, showing the exclusion `(d, e₁) ≠ (3, 3)` is sharp for both commutator nontriviality and normal closure generation.
2. **Type `(4; 3, 3, 3)`**: `monodromyGroup = alternatingGroup (Fin 4)` and `iteratedCommutator ≠ 1`, yet `Nat.card iteratedCommutatorNormalClosure = 4 < 12` (the Klein four-group `V₄`), showing the exclusion `(d, e₁) ≠ (4, 3)` is sharp for the normal closure theorem.
3. **Type `(6; 4, 4, 5)`**: `IsPrimitive` holds unconditionally, yet the monodromy group preserves a 1-factorization of `K₆` into five perfect matchings, yielding an explicit isomorphism `monodromyGroup ≃* Perm (Fin 5)` of order `120 < 360 = |A₆|`, hence `¬ alternatingGroup (Fin 6) ≤ monodromyGroup` and `iteratedCommutatorNormalClosure ≠ alternatingGroup (Fin 6)`.
4. **Imprimitive degree-4 non-single-cycle witness**: `ofTwo (finRotate 4) (finRotate 4)` is connected with nontrivial block `{0, 2}`, proving `¬ IsPrimitive` when the single-cycle hypothesis is dropped.

**Main declarations**

- `TauCeti.PermutationTriple.iteratedCommutator_singleCycleTriple_3_3_2_2`, `TauCeti.PermutationTriple.iteratedCommutatorNormalClosure_singleCycleTriple_3_3_2_2`: `(3; 3, 2, 2)` trivial-commutator witness.
- `TauCeti.PermutationTriple.monodromyGroup_singleCycleTriple_4_3_3_3`, `TauCeti.PermutationTriple.iteratedCommutator_singleCycleTriple_4_3_3_3_ne_one`, `TauCeti.PermutationTriple.card_iteratedCommutatorNormalClosure_singleCycleTriple_4_3_3_3`, `TauCeti.PermutationTriple.iteratedCommutatorNormalClosure_singleCycleTriple_4_3_3_3_ne`: `(4; 3, 3, 3)` Klein four-group witness.
- `TauCeti.PermutationTriple.isPrimitive_singleCycleTriple_6_4_4_5`, `TauCeti.PermutationTriple.monodromyGroupSingleCycleTriple6445MulEquiv`, `TauCeti.PermutationTriple.card_monodromyGroup_singleCycleTriple_6_4_4_5`, `TauCeti.PermutationTriple.not_alternatingGroup_le_monodromyGroup_singleCycleTriple_6_4_4_5`, `TauCeti.PermutationTriple.iteratedCommutatorNormalClosure_singleCycleTriple_6_4_4_5_ne`: `(6; 4, 4, 5)` primitive `PGL₂(5) ≅ S₅` witness.
- `TauCeti.PermutationTriple.not_isPrimitive_ofTwo_finRotate_four`: connected imprimitive non-single-cycle witness.

**Literature-linked results**

- *theorem, close match* — Explicit sharpness witnesses verifying that every excluded case in the commutator nontriviality and monodromy generation theorems for single-cycle triples is tight. (14 declarations; Liu & Osserman 2008; Liu & Osserman 2006)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Cameron 1999](https://doi.org/10.1017/cbo9780511623677), *Permutation Groups*; [Liu & Osserman 2008](https://doi.org/10.1353/ajm.0.0031), *The irreducibility of certain pure-cycle Hurwitz spaces*; [Liu & Osserman 2006](https://doi.org/10.1007/s10801-006-6920-x), *Mochizuki's indigenous bundles and Ehrhart polynomials*


