# Hyperstructure — OrbitHypergroup – TropicalHyperfield

Area `PaperLib.Algebra.Hyperstructure` of DeepMind's PaperLib: 82 modules, 4,948 public theorems, 1,182 definitions. This file is part 2 of 2 (9 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `OrbitHypergroup` | 35 | Automorphism-Orbit Canonical Hypergroups and Sign Identification on `ℕ` |
| `Pasture` | 60 | Pastures, Morphisms of Pastures, and the Category of Pastures |
| `Product` | 51 | Cartesian Products of Canonical Hypergroups and Krasner Hyperrings |
| `RegularRelation` | 52 | Regular Relations, Strongly Regular Relations, and Fundamental Relations on Hypergroups |
| `Spectrum` | 83 | Prime Spectrum and Zariski Topology of Commutative Krasner Hyperrings |
| `Tract` | 111 | Tracts, Morphisms, Near-Idempotency, and Canonical Hyperfield Examples |
| `TriangularHyperfield` | 38 | Triangular Hyperfields |
| `TropComplex` | 66 | The Complex Phase Hyperfield and Viro's Tropical Complex Hyperfield |
| `TropicalHyperfield` | 71 | Classical Krasner, Sign, and Tropical Hyperfields |

### Automorphism-Orbit Canonical Hypergroups and Sign Identification on `ℕ`

`PaperLib.Algebra.Hyperstructure.OrbitHypergroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Hyperstructure/OrbitHypergroup.lean) · 35 public theorems · 6 definitions · 613 lines

For an additive commutative group `G` acted upon by a group `U` of additive automorphisms (`[DistribMulAction U G]`), the orbit space `MulAction.orbitRel.Quotient U G` carries a canonical hypergroup structure whose hyperaddition sends the orbits `[x]` and `[y]` to the set of orbits `{[u • x + v • y] | u, v : U}`, with scalar zero `[0]` and negation `-[x] = [-x]`. When `G = ℤ` and `U = ℤˣ = {1, -1}` acts by unit multiplication, the orbit space `ℤ / ℤˣ` identifies via `Int.natAbs` with the sign-identification canonical hypergroup `NatSignHyper` on `ℕ`, where `⟨m⟩ + ⟨n⟩ = {⟨m + n⟩, ⟨Nat.dist m n⟩}`, `0 = ⟨0⟩`, and `-⟨m⟩ = ⟨m⟩`.

**Main declarations**

- `MulAction.orbitQuotientMk`: canonical projection `G → MulAction.orbitRel.Quotient U G`, with `MulAction.orbitQuotientMk_surjective`, `MulAction.orbitQuotientMk_eq_iff`, and `MulAction.orbitQuotientMk_smul`.
- `MulAction.instZeroOrbitQuotient`, `MulAction.instNegOrbitQuotient`, `MulAction.instHyperAddOrbitQuotient`, `MulAction.instCanonicalHypergroupOrbitQuotient`: automorphism-orbit `AddCanonicalHypergroup` structure on `MulAction.orbitRel.Quotient U G`, characterized by `MulAction.mem_hadd_orbitQuotientMk_iff` and `MulAction.mem_hadd_orbitQuotientMk_iff_exists_smul`.
- `MulAction.orbitQuotientInclHom`: surjective `HypergroupInclHom` from `DiscreteHyper G` onto `MulAction.orbitRel.Quotient U G`.
- `MulAction.orbitBotHypergroupEquiv`: `HypergroupEquiv` identifying the trivial-subgroup orbit quotient `MulAction.orbitRel.Quotient (⊥ : Subgroup U) G` with `DiscreteHyper G` via `TauCeti.MulAction.orbitRelQuotientBotEquiv`.
- `NatSignHyper`: type wrapper equipping `ℕ` with its multiplicative `CommMonoidWithZero` structure, self-inverse negation `-x = x`, and sign-identification hyperaddition `hadd ⟨m⟩ ⟨n⟩ = {⟨m + n⟩, ⟨Nat.dist m n⟩}`, together with `NatSignHyper.equiv` and `NatSignHyper.instCanonicalHypergroup`.
- `orbitIntUnits_mk_eq_iff_natAbs_eq`, `orbitIntUnitsHypergroupEquiv`: characterization of `ℤˣ`-orbits on `ℤ` by `Int.natAbs` and canonical `HypergroupEquiv` between `MulAction.orbitRel.Quotient ℤˣ ℤ` and `NatSignHyper`.
- `NatSignHyper.hadd_one_one`, `NatSignHyper.nontrivial_hadd_one_one`, `NatSignHyper.hadd_one_one_ne_univ`, `not_exists_hypergroupHom_orbitQuotientMk_intUnits`: genuine multivaluedness and properness of `1 + 1 = {⟨2⟩, 0}` on `NatSignHyper`, and proof that the canonical projection `ℤ → ℤ / ℤˣ` is not a good homomorphism.
- `exists_multivalued_canonicalHypergroup`, `exists_multivalued_martyHypergroup`, `exists_hypergroupInclHom_not_good`, `exists_not_hypergroupEquiv`: nontrivial multi-valued, inclusion-vs-good morphism separation, and non-equivalence witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves canonical hypergroup axioms for automorphism-orbit spaces and the equivalence ℤ / ℤˣ ≃ NatSignHyper. (35 declarations; Krasner 1983; Connes & Consani 2010)

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Davvaz 2012](https://doi.org/10.1142/8593), *Polygroup Theory and Related Systems*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Connes & Consani 2010](https://doi.org/10.1016/j.jnt.2010.09.001), *The hyperring of adèle classes*


### Pastures, Morphisms of Pastures, and the Category of Pastures

`PaperLib.Algebra.Hyperstructure.Pasture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Hyperstructure/Pasture.lean) · 60 public theorems · 20 definitions · 758 lines

Under standard Lean axioms, this module develops Baker and Lorscheid's theory of pastures (multiplicative commutative groups with zero equipped with a zero-fixing involution and a symmetric, multiplicatively invariant ternary nullset):

1. **Pastures (`PaperLib.Hyperstructure.Pasture`)**: typeclass packaging `CommGroupWithZero P` and `InvolutiveNeg P` (exposed via scoped priority-100 instances in `PaperLib.Hyperstructure`) with `neg_zero : -(0 : P) = 0`, a ternary nullset `nullset : Set (P × P × P)`, permutation invariance (`nullset_swap_fst_snd`, `nullset_swap_snd_thd`), multiplicative scaling invariance (`nullset_mul`), and the zero-summand characterization (`nullset_zero_iff`). Derived sign laws (`neg_one_mul`, `mul_neg_one`, `neg_mul`, `mul_neg`, `neg_mul_neg`, `neg_inv`, `neg_eq_zero`, `neg_ne_zero`, `neg_one_ne_zero`) and full `S₃`-permutation closure of `nullset`.
2. **Morphisms of pastures (`PaperLib.Hyperstructure.PastureHom`)**: bundled multiplicative maps preserving `0`, `1`, negation, and `nullset`, equipped with `FunLike`, `MonoidWithZeroHomClass`, identity, composition, and `@[ext]`.
3. **The category of pastures (`PaperLib.Hyperstructure.PastureCat`)**: bundled category `PastureCat.{u}` with `Category`, `ConcreteCategory`, `CoeSort`, `PastureCat.of`, `PastureCat.ofHom`, and `PastureCat.ext`.
4. **Canonical examples**:
- Every `Field` induces a pasture via `PaperLib.Hyperstructure.Pasture.ofField`.
- Every `KrasnerHyperfield` induces a pasture via `PaperLib.Hyperstructure.Pasture.ofKrasnerHyperfield`.
- The regular partial field `𝔽₁^± = {0, 1, -1}` (`PaperLib.Hyperstructure.Pasture.F1Pm`) with `1 ≠ -1` and minimal nullset, and the Krasner two-element pasture `𝕂 = {0, 1}` (`PaperLib.Hyperstructure.Pasture.KrasnerTwo`) with `-1 = 1` and full nonzero nullset.

**Main definitions**

- `PaperLib.Hyperstructure.Pasture`: typeclass for Baker--Lorscheid pastures.
- `PaperLib.Hyperstructure.PastureHom`: bundled morphisms of pastures (`P₁ →ₚ P₂`).
- `PaperLib.Hyperstructure.PastureHom.ofNullset`: constructor for pasture morphisms from multiplicativity and nullset preservation (deriving negation preservation automatically).
- `PaperLib.Hyperstructure.PastureCat`: the bundled concrete category of pastures.
- `PaperLib.Hyperstructure.Pasture.ofField`, `PaperLib.Hyperstructure.Pasture.ofKrasnerHyperfield`: canonical pastures associated to fields and Krasner hyperfields.
- `PaperLib.Hyperstructure.Pasture.F1Pm`, `PaperLib.Hyperstructure.Pasture.KrasnerTwo`: canonical finite pastures, with canonical morphisms `F1Pm.toPasture` and `KrasnerTwo.fromPasture`.

**Main results**

- `PaperLib.Hyperstructure.Pasture.nullset_perm_all`, `PaperLib.Hyperstructure.Pasture.neg_one_mul`, `PaperLib.Hyperstructure.Pasture.neg_mul`, `PaperLib.Hyperstructure.Pasture.mul_neg`, `PaperLib.Hyperstructure.Pasture.neg_inv`, `PaperLib.Hyperstructure.Pasture.neg_eq_zero`: `S₃`-symmetry of the nullset and multiplicative sign laws.
- `PaperLib.Hyperstructure.Pasture.F1Pm.hom_unique`, `PaperLib.Hyperstructure.Pasture.KrasnerTwo.hom_unique`: universal initial and terminal properties of `𝔽₁^±` and `𝕂`.

**Literature-linked results**

- *theorem, exact match* — Proves nullset symmetry/scaling laws, functorial embeddings of fields and Krasner hyperfields into pastures, and categorical properties. (60 declarations; Baker & Lorscheid 2021; Baker & Bowler 2018; Baker & Lorscheid 2025)

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Baker & Lorscheid 2021](https://doi.org/10.1016/j.aim.2021.107883), *The moduli space of matroids*; [Baker & Bowler 2018](https://doi.org/10.1016/j.aim.2018.12.004), *Matroids over partial hyperstructures*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*


### Cartesian Products of Canonical Hypergroups and Krasner Hyperrings

`PaperLib.Algebra.Hyperstructure.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Hyperstructure/Product.lean) · 51 public theorems · 6 definitions · 634 lines

Given two hyperstructures `R` and `S`, their Cartesian product `KrasnerProd R S` carries componentwise zero, identity, negation, multiplication, and binary hyperaddition `r ∈ hadd p q ↔ r.fst ∈ hadd p.fst q.fst ∧ r.snd ∈ hadd p.snd q.snd`.

**Main declarations**

- `DiscreteHyper.instNonempty`, `DiscreteHyper.instFintype`, `DiscreteHyper.card_eq`: `Nonempty`, `Fintype`, and cardinality API for `DiscreteHyper`.
- `KrasnerProd`, `KrasnerProd.equiv`, `KrasnerProd.instFintype`, `KrasnerProd.card_eq_mul`, `KrasnerProd.instNonempty`, `KrasnerProd.instNontrivialLeft`, `KrasnerProd.instNontrivialRight`: Cartesian product carrier, equivalence to `R × S`, finiteness, and nontriviality.
- `KrasnerProd.instPolygroup`, `KrasnerProd.instAddCanonicalHypergroup`, `KrasnerProd.instNonUnitalKrasnerHyperring`, `KrasnerProd.instKrasnerHyperring`, `KrasnerProd.instCommKrasnerHyperring`: hypergroup and Krasner hyperring instances on `KrasnerProd R S`.
- `KrasnerProd.fstAddHom`, `KrasnerProd.sndAddHom`, `KrasnerProd.fstHom`, `KrasnerProd.sndHom`: bundled good coordinate projections.
- `KrasnerProd.mul_one_zero_zero_one`, `KrasnerProd.exists_mul_eq_zero`, `KrasnerProd.not_noZeroDivisors`, `KrasnerProd.not_mul_closed_ne_zero`, `KrasnerProd.not_exists_mul_inv_one_zero`, `KrasnerProd.not_exists_commGroupWithZero`, `KrasnerProd.false_of_krasnerHyperfield`, `KrasnerProd.not_krasnerHyperfield`, `KrasnerProd.isEmpty_krasnerHyperfield`: zero-divisor obstruction and non-hyperfield theorems.
- `krasnerProd_discreteHyper_zmod_two_three_card`, `krasnerProd_discreteHyper_zmod_two_three_mul_eq_zero`, `exists_finite_commKrasnerHyperring_zeroDivisors`: finite `6`-element commutative Krasner hyperring witness with zero divisors.

**Literature-linked results**

- *theorem, close match* — Proves product canonical hypergroup and Krasner hyperring axioms, cardinality laws, and hyperideal product decompositions. (51 declarations; Krasner 1983; Corsini & Leoreanu 2003)

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Davvaz 2012](https://doi.org/10.1142/8593), *Polygroup Theory and Related Systems*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*


### Regular Relations, Strongly Regular Relations, and Fundamental Relations on Hypergroups

`PaperLib.Algebra.Hyperstructure.RegularRelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Hyperstructure/RegularRelation.lean) · 52 public theorems · 27 definitions · 1,016 lines

This module develops congruence relations and fundamental relations on additive Marty hypergroups and canonical hypergroups (Koskas 1970, Freni 1991, Corsini and Leoreanu 2003, Davvaz and Leoreanu-Fotea 2022):

1. **Setwise relation liftings (`Hyperop.RelSetBar`, `Hyperop.RelSetBarBar`) and regularity predicates (`Hyperop.IsRegularRel`, `Hyperop.IsStronglyRegularRel`)**: subset liftings $A \mathrel{\bar{\rho}} B$ and $A \mathrel{\bar{\bar{\rho}}} B$, bilateral compatibility characterizations, and the implication from strong regularity to regularity.
2. **Bundled regular and strongly regular relations (`AddRegularRel`, `AddStronglyRegularRel`)**: complete lattice structure on `AddRegularRel H` (with suprema via transitive closure), quotient `AddMartyHypergroup` and `AddCanonicalHypergroup` structures along regular relations, and quotient `AddGroup` and `AddCommGroup` structures along strongly regular relations.
3. **Fundamental relations (`Hyperop.betaStar`, `Hyperop.gammaStar`)**: finite-hypersum relations $\beta_n, \beta, \beta^*$ and permutation-hypersum relations $\gamma_n, \gamma, \gamma^*$, proving that $\beta^*$ is the smallest strongly regular equivalence relation on any `AddMartyHypergroup`, $\gamma^*$ is the smallest strongly regular equivalence relation with commutative quotient, and both are preserved by inclusion homomorphisms.

**Main declarations**

- `Hyperop.RelSetBar`, `Hyperop.RelSetBarBar`, `Hyperop.IsRegularRel`, `Hyperop.IsStronglyRegularRel`: setwise liftings of binary relations and regularity predicates for hyperoperations.
- `AddRegularRel`, `AddRegularRel.instCompleteLattice`, `AddRegularRel.Quotient`, `AddRegularRel.mkQ`, `AddRegularRel.instAddMartyHypergroup`, `AddRegularRel.instAddCanonicalHypergroup`, `AddRegularRel.mkHom`: bundled regular equivalence relations, complete lattice, and quotient hypergroups.
- `AddStronglyRegularRel`, `AddStronglyRegularRel.toAddRegularRel`, `AddStronglyRegularRel.Quotient`, `AddStronglyRegularRel.mkQ`, `AddStronglyRegularRel.instAddGroup`, `AddStronglyRegularRel.instAddCommGroup`: bundled strongly regular equivalence relations and quotient groups.
- `Hyperop.betaRelN`, `Hyperop.betaRel`, `Hyperop.betaStar`, `Hyperop.gammaRelN`, `Hyperop.gammaRel`, `Hyperop.gammaStar`, `AddMartyHypergroup.betaStar_isStronglyRegularRel`, `AddMartyHypergroup.betaStar_le_of_isStronglyRegularRel`, `AddMartyHypergroup.gammaStar_isStronglyRegularRel`, `AddMartyHypergroup.gammaStar_le_of_comm`: fundamental relations $\beta^*$ and $\gamma^*$, their minimality properties, and preservation under inclusion homomorphisms.

**Literature-linked results**

- *theorem, exact match* — Proves complete lattice structure on regular relations, quotient group collapses modulo strongly regular relations, and universal properties. (52 declarations; Corsini & Leoreanu 2003; Mirvakili & Davvaz 2012)

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Davvaz 2012](https://doi.org/10.1142/8593), *Polygroup Theory and Related Systems*; [Mirvakili & Davvaz 2012](https://doi.org/10.1016/j.jalgebra.2012.04.011), *Applications of the α*-relation to Krasner hyperrings*


### Prime Spectrum and Zariski Topology of Commutative Krasner Hyperrings

`PaperLib.Algebra.Hyperstructure.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Hyperstructure/Spectrum.lean) · 83 public theorems · 17 definitions · 1,243 lines

This module develops the prime spectrum `KrasnerSpectrum R`, maximal spectrum `KrasnerMaxSpectrum R`, Zariski topology, functoriality `KrasnerSpectrum.comap`, closed and open embeddings for quotients and localizations, product decomposition, and Krull dimension for commutative Krasner hyperrings:

1. **Prime and maximal spectra (`KrasnerSpectrum`, `KrasnerMaxSpectrum`)**: carrier structures ordered by hyperideal inclusion (the specialization order), canonical embedding `KrasnerMaxSpectrum.toKrasnerSpectrum`, discrete ring-spectrum equivalence `DiscreteHyper.krasnerSpectrumOrderIso`, and unique-point property over Krasner hyperfields.
2. **Zero loci `zeroLocus`, vanishing hyperideals `vanishingHyperideal`, and basic opens `basicOpen`**: closed-set lattice identities (`zeroLocus_iUnion`, `zeroLocus_iSup`, `zeroLocus_union`, `zeroLocus_mul`, `zeroLocus_inf`, `zeroLocus_radical`, `zeroLocus_eq_zeroLocus_iff`) and basic open algebra (`basicOpen_zero`, `basicOpen_one`, `basicOpen_mul`, `basicOpen_eq_empty_iff`, `basicOpen_eq_univ_iff`).
3. **Zariski topology on `KrasnerSpectrum R` and subspace topology on `KrasnerMaxSpectrum R`**: `TopologicalSpace (KrasnerSpectrum R)` with basis `{basicOpen f | f : R}`, closure and closed points (`zeroLocus_vanishingHyperideal_eq_closure`, `isClosed_singleton_iff_isMaximal`), `T0Space`, `CompactSpace` and compactness of `basicOpen f`, irreducibility criteria (`irreducibleSpace_iff_nilradical_isPrime`, `isIrreducible_zeroLocus_iff`), and Noetherian spaces (`noetherianSpace_of_isNoetherian`).
4. **Functoriality, quotients, localizations, products, and Krull dimension**: continuous contravariant `KrasnerSpectrum.comap` for unital good Krasner homomorphisms, closed embedding of `KrasnerSpectrum (R ⧸ I)` onto `zeroLocus I`, embedding of `KrasnerSpectrum (KrasnerLocalization S)` onto prime hyperideals disjoint from `S`, disjoint-union homeomorphism `KrasnerSpectrum R ⊕ KrasnerSpectrum S ≃ₜ KrasnerSpectrum (KrasnerProd R S)`, and equivalence of `T1Space`, `T2Space`, `krullDim R ≤ 0`, and `KrasnerMaxSpectrum = KrasnerSpectrum`.

**Main declarations**

- `KrasnerSpectrum`, `KrasnerMaxSpectrum`, `KrasnerMaxSpectrum.toKrasnerSpectrum`, `DiscreteHyper.krasnerSpectrumOrderIso`: prime and maximal spectra of commutative Krasner hyperrings.
- `KrasnerSpectrum.zeroLocus`, `KrasnerSpectrum.vanishingHyperideal`, `KrasnerSpectrum.basicOpen`: closed sets, vanishing hyperideals, and principal open basis.
- `KrasnerSpectrum.zariskiTopology`, `KrasnerSpectrum.isTopologicalBasis_basicOpen`, `KrasnerSpectrum.isClosed_singleton_iff_isMaximal`, `KrasnerSpectrum.instT0Space`, `KrasnerSpectrum.instCompactSpace`, `KrasnerSpectrum.isCompact_basicOpen`, `KrasnerSpectrum.irreducibleSpace_iff_nilradical_isPrime`, `KrasnerSpectrum.noetherianSpace_of_isNoetherian`: topological properties of the Zariski topology.
- `KrasnerSpectrum.comap`, `KrasnerSpectrum.isClosedEmbedding_comap_mkUnitalQ`, `KrasnerSpectrum.quotientHomeomorphZeroLocus`, `KrasnerSpectrum.isEmbedding_comap_locKrasnerHom`, `KrasnerSpectrum.prodHomeomorph`: functoriality, quotient/localization embeddings, and product homeomorphism.
- `KrasnerSpectrum.krullDim`, `KrasnerSpectrum.height`, `KrasnerSpectrum.t1Space_iff_krullDim_le_zero`, `KrasnerSpectrum.t2Space_iff_krullDim_le_zero`: Krull dimension and `T₁`/`T₂` separation characterizations.

**Literature-linked results**

- *theorem, close match* — Proves Zariski topological axioms, radical-locus Galois correspondence, closed/open quotient and localization embeddings, and product decomposition. (83 declarations; Krasner 1983; Connes & Consani 2010; Bordbar & Cristea 2017)

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Connes & Consani 2010](https://doi.org/10.1016/j.jnt.2010.09.001), *The hyperring of adèle classes*; [Bordbar & Cristea 2017](https://doi.org/10.2298/fil1719153b), *Height of prime hyperideals in Krasner hyperrings*


### Tracts, Morphisms, Near-Idempotency, and Canonical Hyperfield Examples

`PaperLib.Algebra.Hyperstructure.Tract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Hyperstructure/Tract.lean) · 111 public theorems · 30 definitions · 1,213 lines

This module develops Baker--Lorscheid tracts, their additive inverse and formal-sum calculus, near-idempotent tracts, tract morphisms and isomorphisms, and the three foundational examples arising from fields, the Krasner hyperfield $\mathbb{K}$, and the tropical hyperfield $\mathbb{T}$.

**Main declarations**

- `Hyperstructure.toFormalSum`, `Hyperstructure.mapFormalSum`: canonical multiplicative embedding $F \hookrightarrow \mathbb{N}[F^\times]$ and semiring pushforward along `F₁ →*₀ F₂`.
- `Hyperstructure.Tract`, `Hyperstructure.Tract.ofExistsUnique`: typeclass of Baker--Lorscheid tracts and constructor from unique additive inverses modulo a null ideal.
- `Hyperstructure.existsUnique_add_mem_nullIdeal`, `Hyperstructure.add_mem_nullIdeal_iff`, `Hyperstructure.toFormalSum_notMem_nullIdeal_of_ne_zero`, `Hyperstructure.one_notMem_nullIdeal`, `Hyperstructure.neg_eq_neg_one_mul`, `Hyperstructure.mul_mem_nullIdeal_iff_of_ne_zero`: core algebraic calculus of tracts.
- `Hyperstructure.Tract.IsNearIdempotent`, `Hyperstructure.Tract.eq_of_add_mem_nullIdeal_of_one_eq_neg_one`, `Hyperstructure.Tract.toFormalSum_add_mem_nullIdeal_iff_eq`: near-idempotent tracts and the self-inverse cancellation rule when $1 = -1$.
- `Hyperstructure.TractHom`, `Hyperstructure.TractEquiv`, `Hyperstructure.TractHom.isNearIdempotent`: morphisms and isomorphisms of tracts.
- `Hyperstructure.fieldEval`, `Hyperstructure.Tract.ofField`, `Hyperstructure.FieldTract`, `Hyperstructure.FieldTract.not_isNearIdempotent`, `Hyperstructure.FieldTract.not_isNearIdempotent_rat`: field tracts.
- `Hyperstructure.KrasnerTract`, `Hyperstructure.isNearIdempotent_krasner`, `Hyperstructure.TractHom.toKrasner`, `Hyperstructure.TractHom.instUniqueToKrasner`: the Krasner tract $\mathbb{K}$ and its universal terminal property.
- `Hyperstructure.TropicalTract`, `Hyperstructure.TropicalTract.mem_nullIdeal_iff_max_ge_two`, `Hyperstructure.isNearIdempotent_tropical`: the tropical tract $\mathbb{T}$.
- `Hyperstructure.isEmpty_tractHom_krasner_fieldTract`, `Hyperstructure.isEmpty_tractHom_tropical_fieldTract`, `Hyperstructure.isEmpty_tractEquiv_tropical_krasner`: categorical separation theorems.

**Literature-linked results**

- *theorem, exact match* — Proves additive inverse uniqueness, formal-sum functoriality, and tract realizations of fields and Krasner hyperfields. (111 declarations; Baker & Bowler 2018; Baker & Lorscheid 2025)

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Baker & Bowler 2018](https://doi.org/10.1016/j.aim.2018.12.004), *Matroids over partial hyperstructures*; [Baker & Lorscheid 2025](https://doi.org/10.1090/memo/1536), *Foundations of Matroids, Part 1: Matroids without Large Uniform Minors*


### Triangular Hyperfields

`PaperLib.Algebra.Hyperstructure.TriangularHyperfield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Hyperstructure/TriangularHyperfield.lean) · 38 public theorems · 7 definitions · 468 lines

Viro's one-parameter family of triangular hyperfields `T_q` (`q > 0`) on `ℝ≥0`: carrier `TriangularHyperfield q hq`, `KrasnerHyperfield` instance via the radial bijection `a ↦ a^{1/q}`, `powerKrasnerEquiv : KrasnerEquiv (T_1) (T_q)`, three/four-term hypersums, and concrete witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`TriangularHyperfield`, `ofNNReal`, `toNNReal_mk`, `toNNReal_ofNNReal`, `mk_toNNReal`, `toNNReal_injective`, `toNNReal_inj`, `equiv`, `equiv_apply`, `equiv_symm_apply`, `toNNReal_zero`, `toNNReal_one`, `neg_eq_self`, `neg_one_eq_one`, `toNNReal_mul`, `toNNReal_inv`, `ofNNReal_zero`, `ofNNReal_one`, `mem_hadd_iff`, `mem_hadd_one_iff`, `powerEquiv`, `powerEquiv_apply`, `powerEquiv_symm_apply`, `powerKrasnerEquiv`, `powerKrasnerEquiv_apply`, `powerKrasnerEquiv_symm_apply`, `zero_mem_haddList_three_iff_mem_hadd`, `mem_haddList_three_iff`, `zero_mem_haddList_three_iff`, `zero_mem_haddList_three_one_iff`, `mem_hadd_one_three_four_five`, `zero_mem_haddList_three_one_three_four_five`, `notMem_hadd_one_one_one_hundred`, `mem_hadd_two_one_one_four`, `notMem_hadd_two_one_one_five`, `zero_mem_haddList_three_two_nine_sixteen_twentyfive`, `notMem_zero_haddList_three_two_one_one_five`, `exists_triangularHyperfield_multivalued`

**Literature-linked results**

- *theorem, exact match* — Proves Krasner hyperfield axioms via the Euclidean triangle inequality, radial power isomorphisms T_1 ≃ T_q, and multi-term hypersum formulas. (38 declarations; Viro 2010; Viro 2001)

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Davvaz 2012](https://doi.org/10.1142/8593), *Polygroup Theory and Related Systems*; [Viro 2010](https://doi.org/10.48550/arxiv.1006.3034), *Hyperfields for Tropical Geometry I. Hyperfields and dequantization*; [Viro 2001](https://doi.org/10.1007/978-3-0348-8268-2_8), *Dequantization of Real Algebraic Geometry on Logarithmic Paper*


### The Complex Phase Hyperfield and Viro's Tropical Complex Hyperfield

`PaperLib.Algebra.Hyperstructure.TropComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Hyperstructure/TropComplex.lean) · 66 public theorems · 14 definitions · 982 lines

Flags: 1 formalization caveat

This module constructs the complex phase hyperfield `ℙ = S¹ ∪ {0}` (`Hyperstructure.PhaseHyper`) and Viro's tropical complex hyperfield `𝕋ℂ` (`Hyperstructure.TropComplex`) (Viro 2011; Anderson and Delucchi 2012; Baker and Bowler 2019; Anderson and Davis 2019; Bowler and Su 2021), proving their `KrasnerHyperfield` structures, geometric case laws, finite-hypersum dominance and closed-disk absorption on `𝕋ℂ`, and failure of Bowler–Su double distributivity on both.

**Main declarations**

- `Hyperstructure.PhaseHyper`, `Hyperstructure.PhaseHyper.ofAngle`, `Hyperstructure.PhaseHyper.phase`, `Hyperstructure.PhaseHyper.posRealUnits`, `Hyperstructure.PhaseHyper.equivKrasnerQuotient`, `Hyperstructure.PhaseHyper.krasnerEquivQuotient`, `Hyperstructure.PhaseHyper.instKrasnerHyperfield`, `Hyperstructure.PhaseHyper.ofComplex`, `Hyperstructure.PhaseHyper.not_isDoublyDistributive`.
- `Hyperstructure.TropComplex`, `Hyperstructure.TropComplex.equiv`, `Hyperstructure.TropComplex.norm`, `Hyperstructure.TropComplex.instNorm`, `Hyperstructure.TropComplex.instHyperAdd`, `Hyperstructure.TropComplex.instKrasnerHyperfield`, `Hyperstructure.TropComplex.norm_le_of_mem_haddFinset`, `Hyperstructure.TropComplex.haddFinset_eq_of_lt_norm`, `Hyperstructure.TropComplex.haddFinset_eq_closedBall_of_neg_mem`, `Hyperstructure.TropComplex.not_isDoublyDistributive`.

**Literature-linked results**

- *theorem, exact match* — Proves Krasner hyperfield axioms, geometric arc/disk hypersum characterizations, and failure of Bowler–Su double distributivity on PhaseHyper and TropComplex. (65 declarations; Viro 2010; Anderson & Delucchi 2012; Baker & Bowler 2018; Bowler & Su 2021)

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Davvaz 2012](https://doi.org/10.1142/8593), *Polygroup Theory and Related Systems*; [Viro 2010](https://doi.org/10.48550/arxiv.1006.3034), *Hyperfields for Tropical Geometry I. Hyperfields and dequantization*; [Anderson & Delucchi 2012](https://doi.org/10.1007/s00454-012-9458-9), *Foundations for a Theory of Complex Matroids*; [Baker & Bowler 2018](https://doi.org/10.1016/j.aim.2018.12.004), *Matroids over partial hyperstructures*; [Anderson & Davis 2018](https://doi.org/10.1016/j.aim.2018.10.021), *Hyperfield Grassmannians*; [Bowler & Su 2021](https://doi.org/10.1016/j.jalgebra.2021.01.031), *Classification of doubly distributive skew hyperfields and stringent hypergroups*


### Classical Krasner, Sign, and Tropical Hyperfields

`PaperLib.Algebra.Hyperstructure.TropicalHyperfield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Hyperstructure/TropicalHyperfield.lean) · 71 public theorems · 19 definitions · 1,150 lines

This module constructs the four foundational concrete hyperfields of valuation theory, real algebraic geometry, and tropical geometry (Krasner 1983, Viro 2001/2010, Baker and Bowler 2019, and Bowler and Su 2021), all verified unconditionally under standard Lean axioms:

1. **Two-element Krasner hyperfield (`Hyperstructure.KrasnerHyper`)**: `𝕂 = {0, 1}` with `1 + 1 = {0, 1}`, double distributivity, the terminal homomorphism `ofHyperfield`, and the char-zero quotient isomorphism `krasnerEquivQuotientTop` onto `F / Fˣ`.
2. **Three-element sign hyperfield (`Hyperstructure.SignHyper`)**: `𝕊 = {-1, 0, 1}` with `1 + (-1) = Set.univ`, double distributivity, and the surjective ordered-field sign homomorphism `ofLinearOrderedField`.
3. **Max-plus and min-plus tropical hyperfields (`Hyperstructure.MaxTropHyper`, `Hyperstructure.MinTropHyper`)**: carriers `WithBot G` and `WithTop G`, `KrasnerHyperfield` and double-distributivity structures, functorial lifts `mapHom`, max–min duality `equivMinTropHyper`, and finite-set hypersum / bend-locus characterizations.
4. **Krull additive valuation bridge (`AddValuation.toMaxTropHyperHom`)**: canonical unital hyperring homomorphism from `DiscreteHyper R` to `MaxTropHyper G` attached to an additive Krull valuation `v : AddValuation R (WithTop G)`.

**Main definitions**

- `Hyperstructure.KrasnerHyper`, `Hyperstructure.KrasnerHyper.ofHyperfield`, `Hyperstructure.KrasnerHyper.krasnerEquivQuotientTop`: the two-element Krasner hyperfield, its terminal homomorphism from any Krasner hyperfield, and its characteristic-zero quotient realization.
- `Hyperstructure.SignHyper`, `Hyperstructure.SignHyper.ofLinearOrderedField`: the three-element sign hyperfield and the canonical sign homomorphism from an ordered field.
- `Hyperstructure.MaxTropHyper`, `Hyperstructure.MaxTropHyper.ofVal`, `Hyperstructure.MaxTropHyper.valOrderIso`, `Hyperstructure.MaxTropHyper.mapHom`: the max-plus tropical hyperfield on `WithBot G` and its functoriality along strictly monotone additive maps.
- `Hyperstructure.MinTropHyper`, `Hyperstructure.MinTropHyper.ofVal`, `Hyperstructure.MaxTropHyper.equivMinTropHyper`: the min-plus tropical hyperfield on `WithTop G` and its sign-reversing isomorphism with `MaxTropHyper G`.
- `AddValuation.toMaxTropHyperHom`: tropical hyperring homomorphism induced by a Krull additive valuation.

**Main results**

- `Hyperstructure.KrasnerHyper.instKrasnerHyperfield`, `Hyperstructure.KrasnerHyper.isDoublyDistributive`, `Hyperstructure.KrasnerHyper.eq_ofHyperfield`: hyperfield, double-distributivity, and terminality theorems for `KrasnerHyper`.
- `Hyperstructure.SignHyper.instKrasnerHyperfield`, `Hyperstructure.SignHyper.isDoublyDistributive`, `Hyperstructure.SignHyper.ofLinearOrderedField_surjective`: hyperfield, double-distributivity, and surjectivity theorems for `SignHyper`.
- `Hyperstructure.MaxTropHyper.instKrasnerHyperfield`, `Hyperstructure.MaxTropHyper.isDoublyDistributive`, `Hyperstructure.MinTropHyper.instKrasnerHyperfield`, `Hyperstructure.MinTropHyper.isDoublyDistributive`: hyperfield and double-distributivity structures on `MaxTropHyper G` and `MinTropHyper G`.
- `Hyperstructure.MaxTropHyper.haddFinset_eq_singleton_of_unique_max`, `Hyperstructure.MaxTropHyper.haddFinset_eq_Iic_of_two_max`, `Hyperstructure.MaxTropHyper.zero_mem_haddFinset_iff`: finite tropical hypersum and bend-locus characterizations.
- `AddValuation.toMaxTropHyperHom_eq_ofVal_iff`, `AddValuation.toMaxTropHyperHom_surjective_iff`: value-group and surjectivity criteria for the valuation-to-tropical homomorphism.

**Literature-linked results**

- *theorem, exact match* — Proves hyperfield laws, terminal quotient characterizations, and ordered-field sign surjections for KrasnerHyper and SignHyper. (28 declarations; Krasner 1983; Baker & Bowler 2018)
- *theorem, exact match* — Proves tropical hypersum maximum characterizations, max–min duality, and Krull valuation bridge properties. (39 declarations; Viro 2010; Viro 2001; Baker & Bowler 2018)
- *theorem, exact match* — Proves Bowler–Su double distributivity for the Krasner, sign, max-tropical, and min-tropical hyperfields. (4 declarations; Bowler & Su 2021; Viro 2010)

**Sources**: [Corsini & Leoreanu 2003](https://doi.org/10.1007/978-1-4757-3714-1), *Applications of Hyperstructure Theory*; [Davvaz 2012](https://doi.org/10.1142/8593), *Polygroup Theory and Related Systems*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Baker & Bowler 2018](https://doi.org/10.1016/j.aim.2018.12.004), *Matroids over partial hyperstructures*; [Viro 2010](https://doi.org/10.48550/arxiv.1006.3034), *Hyperfields for Tropical Geometry I. Hyperfields and dequantization*; [Viro 2001](https://doi.org/10.1007/978-3-0348-8268-2_8), *Dequantization of Real Algebraic Geometry on Logarithmic Paper*; [Bowler & Su 2021](https://doi.org/10.1016/j.jalgebra.2021.01.031), *Classification of doubly distributive skew hyperfields and stringent hypergroups*


