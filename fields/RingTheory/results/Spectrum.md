# Spectrum

Area `PaperLib.RingTheory.Spectrum` of DeepMind's PaperLib: 12 modules, 592 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BassSerreDim` | 15 | Maximal-Spectrum Krull Dimension and Bass–Serre Dimension |
| `Constructible` | 54 | Spectral Morphisms, Constructible Sets, and Finite Presentation on Prime Spectra |
| `DirectLimit` | 45 | Inverse Limits of Prime Spectra of Directed Colimits of Commutative Rings |
| `Gelfand` | 20 | Maximal-Ideal Retraction for Gelfand Rings (De Marco--Orsatti Theorem 1.2) |
| `Goldman` | 57 | Goldman Ideals, Goldman Domains, and Locally Closed Spectral Points |
| `Maximal` | 87 | Maximal Spectrum Topology, Jacobson Frame Isomorphism, and Zero-Dimensional Stone Duality |
| `Primitive` | 42 | Quasi-Compactness, Functoriality, and Morita Invariance of the Primitive Spectrum |
| `Semilocal` | 49 | Semilocal Commutative Rings, Prime Avoidance, and Chinese Remainder Splitting |
| `SubmoduleStructureSpace` | 46 | Structure Spaces of Submodule Classes |
| `ZariskiLattice` | 103 | The Pointfree Zariski Lattice and Joyal Supports |
| `ZariskiLattice/Basic` | 51 | Constructive Zariski Lattice via Finitely Generated Radical Ideals |
| `ZariskiLattice/Universal` | 23 | Joyal Universal Property and Functoriality of the Zariski Lattice |

### Maximal-Spectrum Krull Dimension and Bass–Serre Dimension

`PaperLib.RingTheory.Spectrum.BassSerreDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/BassSerreDim.lean) · 15 public theorems · 4 definitions · 747 lines

This module develops the order-theoretic characterization of the maximal-spectrum (Jacobson) Krull dimension `topologicalKrullDim (MaximalSpectrum R)` and the reusable theory of the Bass–Serre dimension `Ring.bassSerreDim R` of a commutative ring `R`, culminating in Bak's Bass–Serre dimension induction lemma and concrete `[Nontrivial]` witnesses:

1. **Jacobson-prime order anti-isomorphism and maximal-spectrum Krull dimension**: a prime ideal `P` of a commutative ring `R` is a *Jacobson prime* (`Ideal.IsJacobsonPrime P`) if `P.jacobson = P`. The maximal zero locus `MaximalSpectrum.zeroLocus` and maximal vanishing ideal `MaximalSpectrum.vanishingIdeal` restrict to an order anti-isomorphism `MaximalSpectrum.irreducibleClosedsOrderIsoJacobsonPrimes` between `TopologicalSpace.IrreducibleCloseds (MaximalSpectrum R)` and `{P : Ideal R // P.IsJacobsonPrime}`, yielding `topologicalKrullDim (MaximalSpectrum R) = Order.krullDim {P : Ideal R // P.IsJacobsonPrime}`, the comparison `topologicalKrullDim (MaximalSpectrum R) ≤ ringKrullDim R` (with equality over Jacobson rings), and `NoetherianSpace (MaximalSpectrum R)` for every Noetherian ring `R`.
2. **Bass–Serre dimension (`Ring.HasBassSerreDimLE` and `Ring.bassSerreDim`)**: a commutative ring `R` has Bass–Serre dimension at most `d : WithBot ℕ∞` (`Ring.HasBassSerreDimLE R d`) if `MaximalSpectrum R` is covered by finitely many irreducible Noetherian subspaces of topological Krull dimension at most `d`, and `Ring.bassSerreDim R` is the infimum of all such `d`. We establish monotonicity, attainment at every finite bound `δ : ℕ`, the bottom characterization `Ring.bassSerreDim R = ⊥ ↔ Subsingleton R`, the Noetherian inequalities `Ring.bassSerreDim R ≤ topologicalKrullDim (MaximalSpectrum R) ≤ ringKrullDim R`, invariance under ring isomorphisms, monotonicity under surjective ring homomorphisms and quotients, and `Ring.bassSerreDim K = 0` for every field `K`.
3. **Bak's Bass–Serre dimension induction lemma**: whenever `Ring.bassSerreDim R ≤ δ` for `δ : ℕ`, there exists a finite set `P : Finset (MaximalSpectrum R)` of maximal ideals such that for every `s : R` avoiding every ideal in `P`, the quotient `R ⧸ Ideal.span {s}` has strictly smaller Bass–Serre dimension `< δ` (and `s` is a unit when `δ = 0`), together with the explicit `δ = 0` unit criterion and `δ + 1 ↦ δ` step-down corollary.
4. **Concrete `[Nontrivial]` witnesses**: `Ring.bassSerreDim ℚ = 0`, `Ring.bassSerreDim ℤ = 1`, `MaximalSpectrum.topologicalKrullDim_int : topologicalKrullDim (MaximalSpectrum ℤ) = 1`, and the strict separation `Ring.bassSerreDim ℚ < Ring.bassSerreDim ℤ`.

**Main declarations**

- `Ideal.IsJacobsonPrime`, `Ideal.isJacobsonPrime_def`, `Ideal.isJacobsonPrime_iff`, `Ideal.IsJacobsonPrime.isPrime`, `Ideal.IsJacobsonPrime.jacobson_eq`, `Ideal.IsMaximal.isJacobsonPrime`, `Ideal.IsPrime.isJacobsonPrime`, `RingEquiv.isJacobsonPrime_comap_iff`.
- `MaximalSpectrum.isJacobsonPrime_vanishingIdeal`, `MaximalSpectrum.isIrreducible_zeroLocus_of_isJacobsonPrime`, `MaximalSpectrum.irreducibleClosedsOrderIsoJacobsonPrimes`, `MaximalSpectrum.irreducibleClosedsOrderIsoJacobsonPrimes_apply_val`, `MaximalSpectrum.coe_irreducibleClosedsOrderIsoJacobsonPrimes_symm_apply`, `MaximalSpectrum.topologicalKrullDim_eq_krullDim_jacobsonPrime`, `MaximalSpectrum.topologicalKrullDim_le_ringKrullDim`, `MaximalSpectrum.topologicalKrullDim_eq_ringKrullDim_of_isJacobsonRing`, `MaximalSpectrum.noetherianSpace_of_isNoetherianRing`.
- `Ring.HasBassSerreDimLE`, `Ring.hasBassSerreDimLE_def`, `Ring.hasBassSerreDimLE_iff`, `Ring.hasBassSerreDimLE_mono`, `Ring.hasBassSerreDimLE_of_surjective`, `Ring.hasBassSerreDimLE_congr`, `Ring.bassSerreDim`, `Ring.bassSerreDim_def`, `Ring.bassSerreDim_le_of_hasBassSerreDimLE`, `Ring.hasBassSerreDimLE_of_bassSerreDim_le_nat`, `Ring.bassSerreDim_le_nat_iff`, `Ring.bassSerreDim_eq_bot_iff`, `Ring.zero_le_bassSerreDim_iff`, `Ring.bassSerreDim_le_topologicalKrullDim_maximalSpectrum`, `Ring.bassSerreDim_le_ringKrullDim`, `Ring.bassSerreDim_le_of_surjective`, `Ring.bassSerreDim_congr`, `Ring.bassSerreDim_quotient_le`, `Ring.bassSerreDim_field`.
- `Ring.exists_finset_maximalIdeal_bassSerreDim_quotient_lt`, `Ring.exists_finset_maximalIdeal_isUnit_of_bassSerreDim_le_zero`, `Ring.exists_finset_maximalIdeal_bassSerreDim_quotient_le_of_succ`.
- `Ring.bassSerreDim_rat`, `Ring.bassSerreDim_int`, `MaximalSpectrum.topologicalKrullDim_int`, `Ring.bassSerreDim_rat_lt_int`.

**Sources**: [Bass 1968](https://openalex.org/W582494080), *Algebraic K-theory*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bak 1991](https://doi.org/10.1007/bf00533991), *Nonabelian K-theory: The nilpotent class of K₁ and general stability*


### Spectral Morphisms, Constructible Sets, and Finite Presentation on Prime Spectra

`PaperLib.RingTheory.Spectrum.Constructible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/Constructible.lean) · 54 public theorems · 3 definitions · 733 lines

This module develops spectral functoriality, constructible-topology (patch) closedness and properness, pro-constructible image and specialization-closure permanence, the sharp characterization of constructible subsets of $\mathrm{Spec}(R)$ via finitely presented $R$-algebras, and explicit separation witnesses on $\mathrm{Spec}(\mathbb{Z})$:

1. **Spectral pullback maps and patch functoriality (`\label{def:spec-spectral-comap}`, `\label{prop:spec-comap-spectral}`)**:
- Every homomorphism $f : R \to S$ of commutative semirings induces a spectral map `PrimeSpectrum.comap f : PrimeSpectrum S → PrimeSpectrum R` (`PrimeSpectrum.isSpectralMap_comap`), bundled as `PrimeSpectrum.spectralComap f` with identity, composition, and continuous-map compatibility lemmas.
- Preimage stability of constructible and pro-constructible subsets along `PrimeSpectrum.comap f` (`PrimeSpectrum.isConstructible_preimage_comap`, `PrimeSpectrum.isProConstructible_preimage_comap`), together with clopenness and pro-constructibility of constructible subsets of `PrimeSpectrum R` (`PrimeSpectrum.isClopen_constructibleTopology_of_isConstructible`, `PrimeSpectrum.isProConstructible_of_isConstructible`).
- Induced continuous map `PrimeSpectrum.withConstructibleComap f` between the constructible (patch) spaces `WithConstructibleTopology (PrimeSpectrum S)` and `WithConstructibleTopology (PrimeSpectrum R)`, which is proper (`PrimeSpectrum.isProperMap_withConstructibleComap`) and closed (`PrimeSpectrum.isClosedMap_withConstructibleComap`).
- Pro-constructibility, quasi-compactness, spectral subspace structure, Zariski closure via prime-ideal specialization, and Zariski-closedness criteria for images `comap f '' Z` of pro-constructible subsets $Z \subseteq \mathrm{Spec}(S)$ and for full spectral ranges `Set.range (comap f)`.
2. **Constructible subsets as ranges of finitely presented algebras (`\label{thm:spec-constructible-iff-fp-range}`)**:
- Over a commutative ring $R$, every constructible subset $s \subseteq \mathrm{Spec}(R)$ is the image `Set.range (comap f)` of a finitely presented ring homomorphism $f : R \to S$ (`PrimeSpectrum.exists_finitePresentation_range_comap_eq_of_isConstructible`), strengthening Mathlib's `PrimeSpectrum.exists_range_eq_of_isConstructible` (Stacks Tag 00F8) with finite presentation via finite products of principal localizations of finitely presented quotients.
- Combined with Chevalley's theorem (`PrimeSpectrum.isConstructible_range_comap`), this yields both the exact characterization `PrimeSpectrum.isConstructible_iff_exists_finitePresentation_range_comap` and the three-way `List.TFAE` theorem `PrimeSpectrum.isConstructible_tfae`.
3. **Constructible versus pro-constructible witnesses on $\mathrm{Spec}(\mathbb{Z})$ (`\label{rem:spec-constructible-witnesses}`)**:
- The generic point singleton $\{\langle 0 \rangle\} \subseteq \mathrm{Spec}(\mathbb{Z})$ equals $\mathrm{im}(\mathrm{Spec}(\mathbb{Q}) \to \mathrm{Spec}(\mathbb{Z})) = \bigcap_{n \ge 1} D(n)$ and is pro-constructible, stable under generalization, and Zariski dense, yet neither Zariski open nor constructible (`PrimeSpectrum.not_isOpen_singleton_bot_int`, `PrimeSpectrum.not_isConstructible_singleton_bot_int`), whence $\mathbb{Z} \to \mathbb{Q}$ is not of finite presentation (`PrimeSpectrum.not_finitePresentation_int_rat`).
- Conversely, the distinguished open $D(2) = \mathrm{im}(\mathrm{Spec}(\mathbb{Z}[1/2]) \to \mathrm{Spec}(\mathbb{Z}))$ and the closed singleton $\{\langle 2 \rangle\} = \mathrm{im}(\mathrm{Spec}(\mathbb{F}_2) \to \mathrm{Spec}(\mathbb{Z}))$ are genuine constructible subsets realized by finitely presented $\mathbb{Z}$-algebras (`PrimeSpectrum.isConstructible_basicOpen_two_int`, `PrimeSpectrum.isConstructible_singleton_span_two_int`).

**Main declarations**

- `PrimeSpectrum.isSpectralMap_comap`, `PrimeSpectrum.spectralComap`, `PrimeSpectrum.spectralComap_def`, `PrimeSpectrum.coe_spectralComap`, `PrimeSpectrum.spectralComap_apply`, `PrimeSpectrum.spectralComap_id`, `PrimeSpectrum.spectralComap_comp`, `PrimeSpectrum.toContinuousMap_spectralComap`
- `PrimeSpectrum.isClopen_constructibleTopology_of_isConstructible`, `PrimeSpectrum.isProConstructible_of_isConstructible`, `PrimeSpectrum.isProConstructible_basicOpen`, `PrimeSpectrum.isProConstructible_zeroLocus`, `PrimeSpectrum.isConstructible_preimage_comap`, `PrimeSpectrum.isProConstructible_preimage_comap`
- `PrimeSpectrum.withConstructibleComap`, `PrimeSpectrum.withConstructibleComap_def`, `PrimeSpectrum.coe_withConstructibleComap`, `PrimeSpectrum.withConstructibleComap_apply`, `PrimeSpectrum.ofTopology_withConstructibleComap_apply`, `PrimeSpectrum.withConstructibleComap_toTopology`, `PrimeSpectrum.withConstructibleComap_id`, `PrimeSpectrum.withConstructibleComap_comp`, `PrimeSpectrum.isProperMap_withConstructibleComap`, `PrimeSpectrum.isClosedMap_withConstructibleComap`
- `PrimeSpectrum.isProConstructible_image_comap`, `PrimeSpectrum.isProConstructible_range_comap`, `PrimeSpectrum.isCompact_image_comap_of_isProConstructible`, `PrimeSpectrum.isCompact_range_comap`, `PrimeSpectrum.spectralSpace_image_comap_of_isProConstructible`, `PrimeSpectrum.spectralSpace_range_comap`, `PrimeSpectrum.closure_image_comap_of_isProConstructible`, `PrimeSpectrum.closure_range_comap_eq_setOf_exists_le`, `PrimeSpectrum.isClosed_image_comap_iff_stableUnderSpecialization`, `PrimeSpectrum.isClosed_range_comap_iff_stableUnderSpecialization`
- `PrimeSpectrum.exists_finitePresentation_range_comap_eq_of_isConstructible`, `PrimeSpectrum.isConstructible_iff_exists_finitePresentation_range_comap`, `PrimeSpectrum.isConstructible_tfae`
- `PrimeSpectrum.range_comap_ratCast_eq_singleton_bot`, `PrimeSpectrum.singleton_bot_int_eq_iInter_basicOpen`, `PrimeSpectrum.isProConstructible_singleton_bot_int`, `PrimeSpectrum.stableUnderGeneralization_singleton_bot_int`, `PrimeSpectrum.dense_singleton_bot_int`, `PrimeSpectrum.not_isOpen_singleton_bot_int`, `PrimeSpectrum.not_isConstructible_singleton_bot_int`, `PrimeSpectrum.not_finitePresentation_int_rat`, `PrimeSpectrum.spanTwoInt`, `PrimeSpectrum.isConstructible_basicOpen_two_int`, `PrimeSpectrum.isConstructible_singleton_span_two_int`, `PrimeSpectrum.exists_nontrivial_isProConstructible_not_isConstructible`, `PrimeSpectrum.exists_nontrivial_isConstructible_range_comap`

**Sources**: [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Inverse Limits of Prime Spectra of Directed Colimits of Commutative Rings

`PaperLib.RingTheory.Spectrum.DirectLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/DirectLimit.lean) · 45 public theorems · 12 definitions · 940 lines

This module develops the topological, order-theoretic, spectral, and stage-descent theory of prime spectra of directed colimits of commutative rings, modeling compatible colimit cocones and specializing to `Ring.DirectLimit`:

1. **Compatible spectral locus and diagonal pullback (`PrimeSpectrum.compatibleLocus`, `PrimeSpectrum.piComap`)**: for any preorder `ι` and system of commutative semiring homomorphisms `t i j h : A i →+* A j`, the subspace `compatibleLocus t ⊆ ∀ i, PrimeSpectrum (A i)` of transition-compatible prime tuples `{w | ∀ i j h, comap (t i j h) (w j) = w i}` is pro-constructible (`isProConstructible_compatibleLocus`) and inherits a canonical `SpectralSpace` structure (`instSpectralSpaceCompatibleLocus`). Given maps `φ i : A i →+* L`, the diagonal pullback `piComap φ : PrimeSpectrum L → ∀ i, PrimeSpectrum (A i)` is continuous, monotone, and lands in `compatibleLocus t` under cocone compatibility.
2. **Inverse-limit homeomorphism and order isomorphism (`PrimeSpectrum.coconeHomeomorph`, `PrimeSpectrum.coconeOrderIso`, `PrimeSpectrum.directLimitHomeomorph`, `PrimeSpectrum.directLimitOrderIso`)**: when `φ` covers `L`, `piComap φ` is both a topological embedding (`isEmbedding_piComap`) and an order embedding (`piComap_le_piComap_iff`). Over a directed system of commutative semirings whose pointwise kernel pairs become equal at later stages, every compatible family `w ∈ compatibleLocus t` glues explicitly to the prime ideal `ofCompatible hφt hcover hker w` (`{x : L | ∃ i, ∃ a ∈ (w.1 i).asIdeal, φ i a = x}` = `⨆ i, ((w.1 i).asIdeal).map (φ i)`), identifying `Set.range (piComap φ)` with `compatibleLocus t` and yielding canonical homeomorphisms and order isomorphisms for general colimit cocones and for `Ring.DirectLimit G f`.
3. **Nonemptiness permanence, finite-stage spectral descent, and concrete examples**: over a nonempty directed preorder, `PrimeSpectrum L` is nonempty if and only if every stage `PrimeSpectrum (A i)` is nonempty (`nonempty_iff_forall_nonempty_of_cocone`, `directLimit_nonempty_iff`), and every quasi-compact open subset (`exists_isOpen_isCompact_preimage_of_cocone`, `exists_isOpen_isCompact_preimage_directLimit`), clopen subset (`exists_isClopen_preimage_of_cocone`, `exists_isClopen_preimage_directLimit`), and constructible subset (`exists_isConstructible_preimage_of_cocone`, `exists_isConstructible_preimage_directLimit`) descends to a single stage `PrimeSpectrum (A i)`. Two concrete examples contrast the constant directed system `ℕ → ℤ × ℤ` (possessing a nontrivial proper clopen descending to stage `0`) with the `Bool`-indexed system collapsing `ℤ` to `PUnit` at `true` (whose colimit prime spectrum is empty despite a nontrivial initial stage).

**Main declarations**

- `PrimeSpectrum.compatibleLocus`, `PrimeSpectrum.compatibleLocus_def`, `PrimeSpectrum.mem_compatibleLocus_iff`: the subspace of transition-compatible prime families in `∀ i, PrimeSpectrum (A i)`.
- `PrimeSpectrum.isProConstructible_compatibleLocus`, `PrimeSpectrum.instSpectralSpaceCompatibleLocus`: pro-constructibility and `SpectralSpace` instance on `compatibleLocus t` over an arbitrary preorder `ι` and `CommSemiring (A i)`.
- `PrimeSpectrum.piComap`, `PrimeSpectrum.piComap_def`, `PrimeSpectrum.piComap_apply`, `PrimeSpectrum.continuous_piComap`, `PrimeSpectrum.monotone_piComap`, `PrimeSpectrum.comap_comap_of_comp_eq`, `PrimeSpectrum.piComap_mem_compatibleLocus`: diagonal pullback map into the stagewise product of prime spectra and compatibility with transitions.
- `PrimeSpectrum.piComap_le_piComap_iff`, `PrimeSpectrum.isEmbedding_piComap`: order-embedding and topological-embedding properties of `piComap φ` under joint surjectivity.
- `PrimeSpectrum.ofCompatible`, `PrimeSpectrum.ofCompatible_def`, `PrimeSpectrum.mem_asIdeal_ofCompatible_iff`, `PrimeSpectrum.asIdeal_ofCompatible_eq_iSup_map`, `PrimeSpectrum.comap_ofCompatible`, `PrimeSpectrum.piComap_ofCompatible`, `PrimeSpectrum.range_piComap`: explicit glued prime ideal on a colimit cocone and exact range identification `Set.range (piComap φ) = compatibleLocus t`.
- `PrimeSpectrum.coconeOrderIso`, `PrimeSpectrum.coconeHomeomorph`, `PrimeSpectrum.directLimitOfCompatible`, `PrimeSpectrum.directLimitOrderIso`, `PrimeSpectrum.directLimitHomeomorph`: canonical order isomorphisms and homeomorphisms `PrimeSpectrum L ≃o compatibleLocus t` and `PrimeSpectrum L ≃ₜ compatibleLocus t`, specialized to `Ring.DirectLimit G f`.
- `PrimeSpectrum.nonempty_iff_forall_nonempty_of_cocone`, `PrimeSpectrum.directLimit_nonempty_iff`, `PrimeSpectrum.exists_isOpen_isCompact_preimage_of_cocone`, `PrimeSpectrum.exists_isOpen_isCompact_preimage_directLimit`, `PrimeSpectrum.exists_isClopen_preimage_of_cocone`, `PrimeSpectrum.exists_isClopen_preimage_directLimit`, `PrimeSpectrum.exists_isConstructible_preimage_of_cocone`, `PrimeSpectrum.exists_isConstructible_preimage_directLimit`: stagewise nonemptiness equivalence and finite-stage descent of quasi-compact opens, clopens, and constructible sets.
- `PrimeSpectrum.constIntProdClopenSet`, `PrimeSpectrum.exists_nontrivial_clopen_constIntProd`, `PrimeSpectrum.boolCollapseCarrier`, `PrimeSpectrum.boolCollapseMap`, `PrimeSpectrum.isEmpty_directLimit_boolCollapse`: clopen-descent example on `ℕ → ℤ × ℤ` and empty-colimit example on `Bool`.

**Sources**: [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Maximal-Ideal Retraction for Gelfand Rings (De Marco--Orsatti Theorem 1.2)

`PaperLib.RingTheory.Spectrum.Gelfand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/Gelfand.lean) · 20 public theorems · 4 definitions · 380 lines

This module formalizes the canonical maximal-ideal retraction on the prime spectrum of any commutative Gelfand ring (`Ring.IsGelfandRing R`) and proves De Marco--Orsatti Theorem 1.2:

1. **Unique maximal over-ideal (`PrimeSpectrum.uniqueMaximal`)**:
- Every prime ideal `p : PrimeSpectrum R` of a Gelfand ring `R` lies in a unique maximal ideal `p.uniqueMaximal : MaximalSpectrum R`, satisfying `p.asIdeal ≤ p.uniqueMaximal.asIdeal` (`asIdeal_le_uniqueMaximal`), uniqueness `eq_uniqueMaximal_of_le`, and section splitting `uniqueMaximal_toPrimeSpectrum`.
2. **De Marco--Orsatti Theorem 1.2 (`PrimeSpectrum.continuous_uniqueMaximal`, `PrimeSpectrum.retractionMaximal`)**:
- The map `uniqueMaximal : PrimeSpectrum R → MaximalSpectrum R` is continuous for the Zariski topologies (proved via compactness of maximal zero loci and zero-product separation of distinct maximal ideals), yielding the bundled continuous retraction `PrimeSpectrum.retractionMaximal R : C(PrimeSpectrum R, MaximalSpectrum R)` onto `MaximalSpectrum R` via `MaximalSpectrum.toPrimeSpectrum`, which is surjective and a quotient map (`isQuotientMap_retractionMaximal`), and natural with respect to maximal-contracting ring homomorphisms (`comap_retractionMaximal_of_isMaximalContracting`).
3. **Domain-authentic positive and separation witnesses**:
- On `ℝ`, `retractionMaximal ℝ` maps every prime ideal to `⊥`.
- On the four-element Boolean ring `AsBoolRing (Bool × Bool)`, `retractionMaximal` separates the two distinct maximal ideals / fibers corresponding to the coordinate projections.
- On the one-dimensional local domain `Localization.AtPrime (Ideal.span {(2 : ℤ)})`, `⊥` and `IsLocalRing.closedPoint` are distinct prime ideals both retracting to the unique closed maximal point, witnessing strict non-injectivity of `retractionMaximal`.
- On `ℤ`, no map `r : PrimeSpectrum ℤ → MaximalSpectrum ℤ` uniquely selecting the maximal over-ideal of every prime (`∀ p m, p.asIdeal ≤ m.asIdeal → r p = m`) exists, because `(2)` and `(3)` are distinct maximal ideals containing `⊥`.

**Main declarations**

- `PrimeSpectrum.uniqueMaximal`, `PrimeSpectrum.uniqueMaximal_def`, `PrimeSpectrum.asIdeal_le_uniqueMaximal`, `PrimeSpectrum.eq_uniqueMaximal_of_le`, `PrimeSpectrum.uniqueMaximal_toPrimeSpectrum`.
- `PrimeSpectrum.continuous_uniqueMaximal`, `PrimeSpectrum.retractionMaximal`, `PrimeSpectrum.retractionMaximal_def`, `PrimeSpectrum.retractionMaximal_apply`, `PrimeSpectrum.retractionMaximal_toPrimeSpectrum`, `PrimeSpectrum.retractionMaximal_comp_toPrimeSpectrum`, `PrimeSpectrum.surjective_retractionMaximal`, `PrimeSpectrum.isQuotientMap_retractionMaximal`, `PrimeSpectrum.mem_asIdeal_retractionMaximal_of_le`, `PrimeSpectrum.comap_retractionMaximal_of_isMaximalContracting`.
- `PrimeSpectrum.retractionMaximal_real_asIdeal`, `BooleanRing.boolProdFstRingHom`, `BooleanRing.boolProdSndRingHom`, `BooleanRing.ker_boolProdFstRingHom_isPrime`, `BooleanRing.ker_boolProdSndRingHom_isPrime`, `BooleanRing.retractionMaximal_boolProd_ne`, `Int.not_isMaximal_bot_localization_span_two_gelfand`, `Int.retractionMaximal_localization_span_two_bot_eq_closedPoint`, `Int.not_exists_uniqueMaximal_int`.

**Sources**: [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Lam 1991](https://doi.org/10.1007/978-1-4684-0406-7), *A First Course in Noncommutative Rings*; [De Marco & Orsatti 1971](https://doi.org/10.1090/s0002-9939-1971-0282962-0), *Commutative Rings in Which Every Prime Ideal is Contained in a Unique Maximal Ideal*; [Borceux, Simmons & Van den Bossche 1984](https://doi.org/10.1112/plms/s3-48.2.230), *A Sheaf Representation for Modules with Applications to Gelfand Rings*; [Aghajani & Tarizadeh 2020](https://doi.org/10.1007/s00025-020-01252-x), *Characterizations of Gelfand Rings Specially Clean Rings and their Dual Rings*


### Goldman Ideals, Goldman Domains, and Locally Closed Spectral Points

`PaperLib.RingTheory.Spectrum.Goldman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/Goldman.lean) · 57 public theorems · 4 definitions · 767 lines

This module develops the theory of Goldman ideals and Goldman domains (following Goldman and Kaplansky) and connects them to the Zariski topology of `PrimeSpectrum R` and to Jacobson rings:

1. **Strict superprime intersection, Goldman ideals, and Goldman domains**: for any ideal `P` of a commutative semiring `R`, `P.strictSuperprimeInf` is the infimum of all prime ideals strictly containing `P`, and `P.IsGoldman` expresses that `P` is prime and strictly contained in `P.strictSuperprimeInf` (equivalently, some `u ∉ P` belongs to every prime ideal `Q > P`). Over a commutative ring `R`, `Ring.IsGoldmanDomain R` expresses that `R` is an integral domain whose zero ideal `⊥` is Goldman.
2. **Permanence properties**: compatibility of `strictSuperprimeInf` and `IsGoldman` along surjective ring homomorphisms, quotients (`P.IsGoldman ↔ Ring.IsGoldmanDomain (R ⧸ P)`), ring isomorphisms, and coordinate prime ideals of binary product semirings `R × S`.
3. **Zariski locally closed singletons and Kaplansky's localization theorem**: on `PrimeSpectrum R`, a singleton `{x}` is locally closed if and only if `{y | x < y}` is Zariski closed, if and only if `x.asIdeal` is Goldman (`PrimeSpectrum.isGoldman_tfae`). Over an integral domain `R`, `R` is a Goldman domain if and only if some nonzero principal localization `Localization.Away u` is a field (`Ring.isGoldmanDomain_tfae`).
4. **Radical intersection and Kaplansky's Jacobson criterion**: every radical ideal is the infimum of the Goldman ideals containing it (`Ideal.sInf_isGoldman_eq_radical`), and a commutative ring is a Jacobson ring if and only if every Goldman ideal is maximal (`isJacobsonRing_iff_forall_isGoldman_isMaximal`).
5. **Domain-authentic `[Nontrivial]` witnesses**: `Localization.AtPrime (Ideal.span {(2 : ℤ)})` is a Goldman domain that is not a field (yielding a non-maximal Goldman ideal), whereas `ℤ` is an integral domain that is not a Goldman domain (yielding a non-locally-closed generic point in `PrimeSpectrum ℤ`).

**Main declarations**

- `Ideal.strictSuperprimeInf`, `Ideal.mem_strictSuperprimeInf_iff`, `Ideal.strictSuperprimeInf_eq_top_iff`, `Ideal.strictSuperprimeInf_le_jacobson`.
- `Ideal.IsGoldman`, `Ideal.isGoldman_iff`, `Ideal.isGoldman_iff_exists_notMem`, `Ideal.IsMaximal.isGoldman`, `Ideal.IsGoldman.witness`.
- `Ring.IsGoldmanDomain`, `Ring.isGoldmanDomain_iff`, `Ring.isGoldmanDomain_of_isField`, `Field.isGoldmanDomain`.
- `Ideal.comap_strictSuperprimeInf_of_surjective`, `Ideal.isGoldman_comap_iff_of_surjective`, `Ideal.isGoldman_iff_isGoldmanDomain_quotient`, `RingEquiv.comap_strictSuperprimeInf`, `RingEquiv.isGoldman_comap_iff`, `RingEquiv.isGoldmanDomain_iff`, `Ideal.strictSuperprimeInf_prod_top`, `Ideal.strictSuperprimeInf_top_prod`, `Ideal.isGoldman_prod_top_iff`, `Ideal.isGoldman_top_prod_iff`.
- `PrimeSpectrum.vanishingIdeal_strictSuperprimes`, `PrimeSpectrum.closure_strictSuperprimes`, `PrimeSpectrum.isLocallyClosed_singleton_iff_isGoldman`, `PrimeSpectrum.isClosed_strictSuperprimes_iff_isGoldman`, `PrimeSpectrum.isGoldman_tfae`, `Ring.isGoldmanDomain_tfae`, `Ring.isGoldmanDomain_iff_exists_isField_away`.
- `Ideal.exists_le_isGoldman_of_notMem_radical`, `Ideal.sInf_isGoldman_eq_radical`, `IsJacobsonRing.isMaximal_of_isGoldman`, `IsJacobsonRing.strictSuperprimeInf_eq_of_isPrime_of_not_isMaximal`, `isJacobsonRing_iff_forall_isGoldman_isMaximal`.
- `Int.instIsMaximalSpanTwo`, `Int.isGoldmanDomain_localization_span_two`, `Int.not_isField_localization_span_two`, `Int.not_isMaximal_bot_localization_span_two`, `Int.strictSuperprimeInf_bot`, `Int.not_isGoldman_bot`, `Int.not_isGoldmanDomain`, `PrimeSpectrum.not_isLocallyClosed_singleton_bot_int`, `exists_nontrivial_isGoldman_not_isMaximal`, `exists_nontrivial_isPrime_not_isGoldman`, `exists_isGoldmanDomain_not_isField`, `exists_isDomain_not_isGoldmanDomain`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Goldman 1951](https://doi.org/10.1007/bf01179855), *Hilbert rings and the Hilbert Nullstellensatz*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*


### Maximal Spectrum Topology, Jacobson Frame Isomorphism, and Zero-Dimensional Stone Duality

`PaperLib.RingTheory.Spectrum.Maximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/Maximal.lean) · 87 public theorems · 15 definitions · 1,027 lines

This module develops the intrinsic Zariski topology, Jacobson radical Galois correspondence, basic open basis, unconditional quasi-compactness, and contravariant functoriality of `MaximalSpectrum R` over a commutative ring `R`; establishes the open/closed lattice isomorphisms characterizing Jacobson rings; proves the six-way `List.TFAE` characterizing `Ring.KrullDimLE 0 R`; constructs the Stone representation order and ring isomorphisms for `BooleanRing R` onto `Clopens (PrimeSpectrum R)`; and gives `[Nontrivial]` witnesses on `ℤ`, `ℚ`, and `AsBoolRing (Bool × Bool)`.

**Main declarations**

- `MaximalSpectrum.zeroLocus`, `MaximalSpectrum.vanishingIdeal`, `MaximalSpectrum.basicOpen`, `MaximalSpectrum.gc`, `MaximalSpectrum.gc_ideal`, `MaximalSpectrum.isEmbedding_toPrimeSpectrum`, `MaximalSpectrum.isTopologicalBasis_basic_opens`, `MaximalSpectrum.instCompactSpace`.
- `RingHom.IsMaximalContracting`, `MaximalSpectrum.comap`, `MaximalSpectrum.homeomorphOfRingEquiv`, `MaximalSpectrum.isClosedMap_comap_of_isIntegral`, `MaximalSpectrum.isClosedEmbedding_comap_of_surjective`, `MaximalSpectrum.quotientHomeomorphZeroLocus`, `MaximalSpectrum.comapAlgHomOfFiniteType`.
- `MaximalSpectrum.closedsOrderIsoOfIsJacobsonRing`, `MaximalSpectrum.opensOrderIsoOfIsJacobsonRing`, `MaximalSpectrum.isJacobsonRing_iff_opens_comap_injective`.
- `MaximalSpectrum.homeomorphPrimeSpectrumOfKrullDimLEZero`, `PrimeSpectrum.krullDimLE_zero_tfae`.
- `BooleanRing.instKrullDimLEZero`, `BooleanRing.basicClopen`, `BooleanRing.asBoolAlgOrderIsoClopens`, `BooleanRing.ringEquivClopens`.

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*


### Quasi-Compactness, Functoriality, and Morita Invariance of the Primitive Spectrum

`PaperLib.RingTheory.Spectrum.Primitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/Primitive.lean) · 42 public theorems · 6 definitions · 939 lines

This module develops the topological basis, Krull–Zorn primitive separation, unconditional quasi-compactness, Jacobson-radical density characterization, surjective closed embeddings, commutative collapse to `MaximalSpectrum`, Morita matrix invariance, and sharp non-sobriety and non-`T₁` witnesses for Jacobson's primitive spectrum `TauCeti.PrimitiveSpectrum R` (`Prim(R)`) of an arbitrary associative unital ring `R`:

1. **Primitive separation, distinguished basic opens, quasi-compactness, and density (`\label{def:prim-opens-comap}`, `\label{thm:prim-compact-density}`)**:
- Every proper two-sided ideal `I ≠ ⊤` is contained in a primitive two-sided ideal (`exists_mem_hull_of_ne_top`), yielding `hull_eq_empty_iff` (`hull I = ∅ ↔ I = ⊤`), `hull_nonempty_iff`, `nonempty_iff_nontrivial`, `instNonempty`, and `instIsEmpty`.
- For `a : R`, the distinguished basic primitive open `basicOpen a = {P ∈ Prim(R) | a ∉ P.asTwoSidedIdeal}` equals `(hull (span {a}))ᶜ`, satisfies `basicOpen_one`, `basicOpen_zero`, and `basicOpen_mul_subset_inter`, expresses every hull complement as `compl_hull_eq_biUnion_basicOpen`, and directly forms an open topological basis (`isTopologicalBasis_basic_opens`).
- Unconditional global quasi-compactness `instCompactSpace` and hull quasi-compactness `isCompact_hull` over any unital ring `R`.
- Density characterization `dense_iff_kernel_eq_jacobson` (`Dense s ↔ kernel s = (Ring.jacobson R).toTwoSided`), `dense_iff_kernel_eq_bot_of_jacobson_eq_bot`, and `basicOpen_eq_bot_iff` (`basicOpen a = ⊥ ↔ a ∈ Ring.jacobson R`).
2. **Surjective closed embeddings, commutative collapse, and Morita matrix invariance (`\label{def:prim-opens-comap}`, `\label{thm:prim-functoriality-morita}`)**:
- Along any surjective ring homomorphism `f : R →+* S`, pullback preserves and reflects primitivity (`TwoSidedIdeal.comap_isPrimitive_iff_of_surjective`) and induces a closed topological embedding `comapOfSurjective f hf : Prim(S) → Prim(R)` with range `hull (ker f)`, giving `quotientHomeomorphHull I : Prim(R ⧸ I) ≃ₜ hull I`.
- Over a commutative ring `R`, `homeomorphMaximalSpectrum R : Prim(R) ≃ₜ MaximalSpectrum R`.
- For any unital ring `R` and nonempty finite index type `n`, matrix formation preserves and reflects primitivity (`TwoSidedIdeal.matrix_isPrimitive_iff`) and induces the Morita homeomorphism `homeomorphMatrix R n : Prim(R) ≃ₜ Prim(Matrix n n R)`.
3. **Non-sobriety and non-`T₁` witnesses (`\label{rem:prim-witnesses}`)**:
- `Prim(ℤ)` and `Prim(Matrix (Fin 2) (Fin 2) ℤ)` are nontrivial, irreducible, quasi-compact `T₁` spaces that are *not* quasi-sober (`not_quasiSober_int`, `not_quasiSober_matrix_fin_two_int`).
- On `E = Module.End ℚ (ℕ →₀ ℚ)`, the zero ideal defines a generic point `botEndFinsuppRat` of `Prim(E)`, making `Prim(E)` quasi-sober (`instQuasiSoberEndFinsuppRat`), irreducible, and connected, whereas the finite-rank ideal `Module.End.finiteRankIdeal ℚ (ℕ →₀ ℚ)` is a distinct maximal two-sided (hence primitive) ideal, proving `not_t1Space_end_finsupp_rat : ¬ T1Space (Prim(Module.End ℚ (ℕ →₀ ℚ)))`.

**Main declarations**

- `PrimitiveSpectrum.exists_mem_hull_of_ne_top`, `PrimitiveSpectrum.hull_eq_empty_iff`, `PrimitiveSpectrum.hull_nonempty_iff`, `PrimitiveSpectrum.nonempty_iff_nontrivial`, `PrimitiveSpectrum.instNonempty`, `PrimitiveSpectrum.instIsEmpty`.
- `PrimitiveSpectrum.basicOpen`, `PrimitiveSpectrum.basicOpen_def`, `PrimitiveSpectrum.mem_basicOpen`, `PrimitiveSpectrum.coe_basicOpen_eq_compl_hull_span`, `PrimitiveSpectrum.compl_hull_eq_biUnion_basicOpen`, `PrimitiveSpectrum.isOpen_iff_exists_twoSidedIdeal`, `PrimitiveSpectrum.isTopologicalBasis_basic_opens`.
- `PrimitiveSpectrum.instCompactSpace`, `PrimitiveSpectrum.isCompact_hull`, `PrimitiveSpectrum.dense_iff_kernel_eq_jacobson`, `PrimitiveSpectrum.dense_iff_kernel_eq_bot_of_jacobson_eq_bot`, `PrimitiveSpectrum.basicOpen_eq_bot_iff`.
- `TwoSidedIdeal.comap_isPrimitive_iff_of_surjective`, `PrimitiveSpectrum.comapOfSurjective`, `PrimitiveSpectrum.isClosedEmbedding_comapOfSurjective`, `PrimitiveSpectrum.quotientHomeomorphHull`, `PrimitiveSpectrum.homeomorphMaximalSpectrum`, `TwoSidedIdeal.matrix_isPrimitive_iff`, `PrimitiveSpectrum.homeomorphMatrix`.
- `PrimitiveSpectrum.instT1SpaceOfCommRing`, `PrimitiveSpectrum.instT1SpaceInt`, `PrimitiveSpectrum.instIrreducibleSpaceInt`, `PrimitiveSpectrum.instNontrivialInt`, `PrimitiveSpectrum.not_quasiSober_int`, `PrimitiveSpectrum.not_quasiSober_matrix_fin_two_int`, `PrimitiveSpectrum.botEndFinsuppRat`, `PrimitiveSpectrum.isGenericPoint_botEndFinsuppRat`, `PrimitiveSpectrum.instIrreducibleSpaceEndFinsuppRat`, `PrimitiveSpectrum.instConnectedSpaceEndFinsuppRat`, `PrimitiveSpectrum.instQuasiSoberEndFinsuppRat`, `PrimitiveSpectrum.instNontrivialEndFinsuppRat`, `PrimitiveSpectrum.not_t1Space_end_finsupp_rat`.

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 1991](https://doi.org/10.1007/978-1-4684-0406-7), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [van Oystaeyen 1975](https://doi.org/10.1007/bfb0068134), *Prime Spectra in Non-Commutative Algebra*


### Semilocal Commutative Rings, Prime Avoidance, and Chinese Remainder Splitting

`PaperLib.RingTheory.Spectrum.Semilocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/Semilocal.lean) · 49 public theorems · 4 definitions · 744 lines

This module develops the structural, spectral, and radical theory of semilocal commutative rings (modeled canonically via `Finite (MaximalSpectrum R)` and `{M : Ideal R | M.IsMaximal}.Finite`):

1. **Finite-infimum prime avoidance and strict superprime containment (`\label{prop:semilocal-prime-avoidance}`)**: over any commutative semiring `R`, a prime ideal `P` contains the infimum `sInf S` of a finite family `S` of ideals if and only if `Q ≤ P` for some `Q ∈ S` (`Ideal.sInf_le_isPrime_iff_of_finite`, holding unconditionally even when `S = ∅`); consequently `P < sInf S` whenever `P < Q` for all `Q ∈ S` (`Ideal.IsPrime.lt_sInf_of_finite`). When `Ring.KrullDimLE 1 R` and `Finite (MaximalSpectrum R)`, every prime ideal `P` is strictly contained in the intersection of all primes strictly above `P` (`Ideal.IsPrime.lt_sInf_strictSuperprimes_of_finite_maximalSpectrum`).
2. **Permanence of finite maximal spectra and function-ring products (`\label{prop:semilocal-permanence}`)**: stability of `Finite (MaximalSpectrum R)` under surjective ring homomorphisms, quotients, ring equivalences, binary products (via the Zariski coproduct homeomorphism `MaximalSpectrum.homeomorphSumProd`), and finite indexed products (`MaximalSpectrum.instFinitePi`); zero-dimensionality of arbitrary field-valued function rings `ι → K` (`Ring.krullDimLE_zero_pi_field`), coordinate evaluation maximal ideals (`MaximalSpectrum.evalKerMaximal`), and the sharp characterization `Finite (MaximalSpectrum (ι → K)) ↔ Finite ι` (`MaximalSpectrum.finite_pi_field_iff`).
3. **Chinese Remainder splitting and the Bass–Lam theorem (`\label{thm:semilocal-bass-lam}`)**: for any semilocal commutative ring `R`, `R ⧸ Ring.jacobson R` splits via the Chinese Remainder isomorphism `MaximalSpectrum.quotientJacobsonEquivPi` into the finite product of residue fields `∀ m : MaximalSpectrum R, R ⧸ m.asIdeal`, making `R ⧸ Ring.jacobson R` reduced, Artinian, and semisimple; conversely, via `TauCeti`'s `Ideal.finite_setOfPred_isMaximal_and_le`, `Finite (MaximalSpectrum R) ↔ IsArtinianRing (R ⧸ Ring.jacobson R)` (`MaximalSpectrum.finite_iff_isArtinianRing_quotient_jacobson` and `MaximalSpectrum.semilocal_tfae`).
4. **One-dimensional integral domains (`\label{thm:semilocal-dim-one}`)**: over any integral domain `R` that is not a field, `Finite (MaximalSpectrum R)` forces `Ring.jacobson R ≠ ⊥` (`Ring.jacobson_ne_bot_of_finite_maximalSpectrum`); when `Ring.KrullDimLE 1 R` and `Ring.jacobson R ≠ ⊥`, every maximal ideal is a minimal prime of `Ring.jacobson R` (`Ideal.IsMaximal.mem_minimalPrimes_jacobson_of_ne_bot`), yielding over a Noetherian domain the converse `MaximalSpectrum.finite_of_jacobson_ne_bot`, the sharp equivalence `MaximalSpectrum.finite_iff_jacobson_ne_bot`, and the four-way equivalence `MaximalSpectrum.semilocal_krullDimLE_one_tfae`.
5. **Domain-authentic `[Nontrivial]` witnesses (`\label{rem:semilocal-witnesses}`)**: the non-local semilocal ring `ℚ × ℚ` (`Nat.card (MaximalSpectrum (ℚ × ℚ)) = 2`, `¬ IsLocalRing (ℚ × ℚ)`), infinite maximal spectra on `ℤ` (`Int.instInfiniteMaximalSpectrum`) and `ℕ → ℚ`, and existential `[Nontrivial]` witnesses.

**Main declarations**

- `Ideal.sInf_le_isPrime_iff_of_finite`, `Ideal.IsPrime.lt_sInf_of_finite`, `Ideal.IsPrime.ne_sInf_of_finite`, `Ideal.iInf_le_isPrime_iff_of_finite`, `Ideal.IsPrime.lt_iInf_of_finite`, `Ideal.IsPrime.isMaximal_of_lt_of_krullDimLE_one`, `Ideal.IsPrime.lt_sInf_strictSuperprimes_of_finite_maximalSpectrum`.
- `MaximalSpectrum.setOf_isMaximal_finite_iff`, `MaximalSpectrum.setOf_isMaximal_infinite_iff`, `Ideal.isMaximal_prod_top_iff`, `Ideal.isMaximal_top_prod_iff`, `MaximalSpectrum.finite_of_surjective`, `MaximalSpectrum.instFiniteQuotient`, `MaximalSpectrum.finite_iff_of_ringEquiv`, `MaximalSpectrum.equivSumProd`, `MaximalSpectrum.homeomorphSumProd`, `MaximalSpectrum.instFiniteProd`, `MaximalSpectrum.finite_prod_iff`, `MaximalSpectrum.natCard_prod`, `MaximalSpectrum.instFinitePi`.
- `Ring.krullDimLE_zero_pi_field`, `MaximalSpectrum.evalKerMaximal`, `MaximalSpectrum.evalKerMaximal_injective`, `MaximalSpectrum.finite_pi_field_iff`, `MaximalSpectrum.instInfinitePiField`.
- `Ideal.jacobson_bot_eq_iInf_maximalSpectrum`, `MaximalSpectrum.quotientJacobsonEquivPi`, `Ring.instIsReducedQuotientJacobson`, `Ring.instIsArtinianRingQuotientJacobson`, `Ring.isSemisimpleRing_quotient_jacobson_of_finite_maximalSpectrum`, `MaximalSpectrum.finite_iff_isArtinianRing_quotient_jacobson`, `MaximalSpectrum.semilocal_tfae`.
- `Ring.bot_lt_jacobson_of_finite_maximalSpectrum`, `Ring.jacobson_ne_bot_of_finite_maximalSpectrum`, `Ideal.jacobson_bot_ne_bot_of_finite_maximalSpectrum`, `Ideal.IsMaximal.mem_minimalPrimes_jacobson_of_ne_bot`, `MaximalSpectrum.finite_of_jacobson_ne_bot`, `MaximalSpectrum.finite_iff_jacobson_ne_bot`, `MaximalSpectrum.infinite_iff_jacobson_eq_bot`, `MaximalSpectrum.semilocal_krullDimLE_one_tfae`.
- `MaximalSpectrum.natCard_rat_prod_rat`, `MaximalSpectrum.finite_and_not_isLocalRing_rat_prod_rat`, `Int.instInfiniteMaximalSpectrum`, `MaximalSpectrum.infinite_nat_arrow_rat`, `exists_nontrivial_finite_maximalSpectrum_not_isLocalRing`, `exists_nontrivial_infinite_maximalSpectrum`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Lam 1991](https://doi.org/10.1007/978-1-4684-0406-7), *A First Course in Noncommutative Rings*; [Sharp & Vámos 1985](https://doi.org/10.1007/bf01237858), *Baire's category theorem and prime avoidance in complete local rings*


### Structure Spaces of Submodule Classes

`PaperLib.RingTheory.Spectrum.SubmoduleStructureSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/SubmoduleStructureSpace.lean) · 46 public theorems · 7 definitions · 835 lines

This module develops the Zariski-type hull-kernel (structure) topology on an arbitrary class `D : Set (Submodule R M)` of submodules of a left `R`-module `M` over a semiring `R`. Equipping `Submodule.StructureSpace D` with the topology generated by complements of the principal closed sets `V_D(N) = {L ∈ D | N ≤ L}` yields an induced subspace topology from `Topology.WithLower (Submodule R M)`, making `Submodule.StructureSpace D` unconditionally a $T_0$ space whose specialization order agrees with submodule inclusion.

**Main declarations**

- `Submodule.StructureSpace`, `Submodule.StructureSpace.instCoeOut`, `Submodule.StructureSpace.val_mk`, `Submodule.StructureSpace.eta`, `Submodule.StructureSpace.val_injective`, `Submodule.StructureSpace.equivSubtype`: carrier type for a class `D : Set (Submodule R M)` of submodules and its subtype equivalence.
- `Submodule.StructureSpace.subbasisClosed`, `Submodule.StructureSpace.subbasisClosed_def`, `Submodule.StructureSpace.mem_subbasisClosed_iff`, `Submodule.StructureSpace.subbasisClosed_anti`, `Submodule.StructureSpace.subbasisClosed_bot`, `Submodule.StructureSpace.subbasisClosed_top_of_not_mem`, `Submodule.StructureSpace.iInter_all_subbasisClosed_eq_empty_of_not_mem`, `Submodule.StructureSpace.iInter_subbasisClosed`, `Submodule.StructureSpace.biInter_subbasisClosed`, `Submodule.StructureSpace.subbasisClosed_sup`, `Submodule.StructureSpace.subbasisClosed_union_subset_inf`: closed subbasis loci `V_D(N)` and their lattice-theoretic properties.
- `Submodule.StructureSpace.instTopologicalSpace`, `Submodule.StructureSpace.topologicalSpace_eq_generateFrom`, `Submodule.StructureSpace.isOpen_compl_subbasisClosed`, `Submodule.StructureSpace.isClosed_subbasisClosed`, `Submodule.StructureSpace.specializes_iff_le`, `Submodule.StructureSpace.closure_singleton_eq_subbasisClosed`, `Submodule.StructureSpace.toWithLower`, `Submodule.StructureSpace.toWithLower_def`, `Submodule.StructureSpace.toWithLower_apply`, `Submodule.StructureSpace.toWithLower_injective`, `Submodule.StructureSpace.isInducing_toWithLower`, `Submodule.StructureSpace.isEmbedding_toWithLower`, `Submodule.StructureSpace.instT0Space`, `Submodule.StructureSpace.isIrreducible_subbasisClosed_of_mem`: lower-induced structure topology, specialization order, topological embedding into `Topology.WithLower (Submodule R M)`, $T_0$ separation, and irreducibility of loci generated by members of `D`.
- `Submodule.omegaHull`, `Submodule.omegaHull_def`, `Submodule.mem_omegaHull_iff`, `Submodule.le_omegaHull`, `Submodule.omegaHull_le_of_mem`, `Submodule.omegaHull_eq_sInf_subbasisClosed`, `Submodule.omegaHull_eq_self_of_mem`, `Submodule.subbasisClosed_omegaHull`, `Submodule.isGenericPoint_omegaHull_iff`, `Submodule.existsUnique_isGenericPoint_subbasisClosed_iff`, `Submodule.quasiSober_iff_forall_omegaHull_mem`, `Submodule.quasiSober_properSubmodules`: the `D`-hull operator `ω_D(N)`, generic-point characterization, quasi-sobriety criterion, and sobriety of the proper-submodule structure space.
- `Submodule.compactSpace_structureSpace_of_isNoetherian`, `Submodule.noetherianSpace_structureSpace_of_isNoetherian`, `Submodule.spectralSpace_of_isOpen_of_compactSpace_of_quasiSober`, `Submodule.spectralSpace_properSubmodules_of_moduleFinite`, `Submodule.spectralSpace_structureSpace_iff_quasiSober_of_isNoetherian`: Noetherian and quasi-compact structure spaces and Hochster spectrality criteria.
- `Submodule.t0Space_structureSpace_properSubmodules_int`, `Submodule.spectralSpace_structureSpace_properSubmodules_int`, `Submodule.not_t1Space_structureSpace_properSubmodules_int`: non-vacuity and non-$T_1$ separating witnesses on `ℤ`.

**Sources**: [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [van Oystaeyen 1975](https://doi.org/10.1007/bfb0068134), *Prime Spectra in Non-Commutative Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Hoffmann 1981](https://doi.org/10.1007/bfb0089907), *Continuous posets, prime spectra of completely distributive complete lattices, and Hausdorff compactifications*; [Hochster 1969](https://doi.org/10.1090/s0002-9947-1969-0251026-x), *Prime ideal structure in commutative rings*


### The Pointfree Zariski Lattice and Joyal Supports

`PaperLib.RingTheory.Spectrum.ZariskiLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/ZariskiLattice.lean) · 103 public theorems · 26 definitions · 1,124 lines

This module develops the constructive, pointfree theory of the Zariski lattice $\mathcal{L}(R)$ of a commutative semiring $R$ via Joyal supports and Español's small list-quotient presentation, together with its localization-away downset isomorphism and its classical comparison with compact open subsets of $\mathrm{Spec}(R)$.

**Main declarations**

- `Ring.IsJoyalSupport`, `Ring.JoyalSupport`, `Ring.IsJoyalSupport.le_finset_sup_of_mem_span`, `Ring.IsJoyalSupport.le_finset_sup_of_mem_radical_span`.
- `Ring.ZariskiLattice`, `Ring.ZariskiLattice.ofList`, `Ring.ZariskiLattice.basic`, `Ring.ZariskiLattice.ofFin`, `Ring.ZariskiLattice.radicalIdeal`, `Ring.ZariskiLattice.ofList_eq_ofList_iff`, `Ring.ZariskiLattice.exists_fin_sup_basic`.
- `Ring.ZariskiLattice.basicSupport`, `Ring.ZariskiLattice.lift`, `Ring.ZariskiLattice.liftEquiv`, `Ring.ZariskiLattice.map`, `Ring.ZariskiLattice.congrRingEquiv`.
- `Ring.ZariskiLattice.basic_le_basic_iff_mem_radical`, `Ring.ZariskiLattice.basic_le_basic_iff_isUnit_algebraMap`, `Ring.ZariskiLattice.finset_sup_basic_eq_top_iff`, `Ring.ZariskiLattice.awaySupport`, `Ring.ZariskiLattice.awayToIic`, `Ring.ZariskiLattice.coe_awayToIic_map_algebraMap`, `Ring.ZariskiLattice.awayOrderIsoIic`.
- `PrimeSpectrum.comapCompactOpens`, `Ring.ZariskiLattice.orderIsoCompactOpens`.

**Sources**: [Lombardi & Quitté 2015](https://doi.org/10.1007/978-3-319-19494-3), *Constructive Commutative Algebra: Projective Modules Over Polynomial Rings and Dynamical Gröbner Bases*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Español 1983](https://openalex.org/W2744585615), *Le spectre d'un anneau dans l'algèbre constructive et applications à la dimension*


### Constructive Zariski Lattice via Finitely Generated Radical Ideals

`PaperLib.RingTheory.Spectrum.ZariskiLattice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/ZariskiLattice/Basic.lean) · 51 public theorems · 10 definitions · 480 lines

This module defines the Zariski lattice `RingTheory.ZariskiLattice R` of a commutative ring `R : Type u` using Español's universe-preserving quotient of generator lists modulo radical equivalence, avoiding the universe bump incurred by the type of all ideals.

**Main declarations**

- `RingTheory.ZariskiLattice.listIdeal`, `RingTheory.ZariskiLattice.listMul`: ideals generated by lists of ring elements and their pairwise product list (`listIdeal_append`, `listIdeal_listMul`).
- `RingTheory.ZariskiLattice.Rel`, `RingTheory.ZariskiLattice.rel_iff_radical_eq`, `RingTheory.ZariskiLattice.setoid`: radical equivalence of finite generator lists, equivalent to equality of radical ideals.
- `RingTheory.ZariskiLattice`: the Zariski lattice in `Type u`, equipped with `DistribLattice` and `BoundedOrder` instances, the generator-list constructor `RingTheory.ZariskiLattice.ofList`, and the order embedding `RingTheory.ZariskiLattice.radicalIdeal` into `Ideal R`.
- `RingTheory.ZariskiLattice.basicOpen`, `RingTheory.ZariskiLattice.basicOpenSet`: formal basic opens $D(r)$ satisfying $D(1) = \top$, $D(0) = \bot$, $D(ab) = D(a) \sqcap D(b)$, and $D(a + b) \le D(a) \sqcup D(b)$, together with finite-join decomposition `RingTheory.ZariskiLattice.ofList_eq_finset_sup` and integer separation witnesses.

**Sources**: [Lombardi & Quitté 2015](https://doi.org/10.1007/978-3-319-19494-3), *Constructive Commutative Algebra: Projective Modules Over Polynomial Rings and Dynamical Gröbner Bases*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Español 1983](https://openalex.org/W2744585615), *Le spectre d'un anneau dans l'algèbre constructive et applications à la dimension*


### Joyal Universal Property and Functoriality of the Zariski Lattice

`PaperLib.RingTheory.Spectrum.ZariskiLattice.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Spectrum/ZariskiLattice/Universal.lean) · 23 public theorems · 5 definitions · 380 lines

This module establishes Joyal's universal property for `RingTheory.ZariskiLattice R` via support maps into arbitrary bounded distributive lattices, together with ring-homomorphism functoriality and the `Order.IsLatticeBasis` instance on `RingTheory.ZariskiLattice.basicOpenSet R`.

**Main declarations**

- `RingTheory.ZariskiSupport`: support maps $d \colon R \to L$ from a commutative ring into a bounded distributive lattice satisfying $d(1) = \top$, $d(0) = \bot$, $d(ab) = d(a) \sqcap d(b)$, and $d(a + b) \le d(a) \sqcup d(b)$, with `FunLike`, `@[ext]`, and sum/radical bounds.
- `RingTheory.ZariskiLattice.basicOpenSupport`: the universal support $D \colon R \to \mathcal{L}_R$.
- `RingTheory.ZariskiLattice.lift`, `RingTheory.ZariskiLattice.lift_unique`, `RingTheory.ZariskiLattice.universalEquiv`: the unique bounded lattice homomorphism $\mathcal{L}_R \to L$ extending any support $d \colon R \to L$ and the resulting equivalence `BoundedLatticeHom (ZariskiLattice R) L ≃ ZariskiSupport R L`.
- `RingTheory.ZariskiLattice.id_eq_lift_basicOpen`, `RingTheory.ZariskiLattice.exists_fin_sup_basicOpen`, `RingTheory.ZariskiLattice.instIsLatticeBasisBasicOpenSet`: uniqueness applied to the identity morphism, finite-join generation, and the `Order.IsLatticeBasis` instance for basic opens.
- `RingTheory.ZariskiLattice.mapHom`: functoriality sending a ring homomorphism `R →+* S` to a `BoundedLatticeHom (ZariskiLattice R) (ZariskiLattice S)`.

**Sources**: [Lombardi & Quitté 2015](https://doi.org/10.1007/978-3-319-19494-3), *Constructive Commutative Algebra: Projective Modules Over Polynomial Rings and Dynamical Gröbner Bases*; [Dickmann, Schwartz & Tressl 2019](https://doi.org/10.1017/9781316543870), *Spectral Spaces*; [Español 1983](https://openalex.org/W2744585615), *Le spectre d'un anneau dans l'algèbre constructive et applications à la dimension*


