# Braid

Area `PaperLib.KnotTheory.Braid` of DeepMind's PaperLib: 31 modules, 1,382 public theorems, 320 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexanderMarkov` | 11 | Reidemeister's Diagram Theorem, Alexander's Braiding Theorem, and Markov's Closure Theorem |
| `AlexanderTheorem` | 8 | Alexander's Braiding Theorem for Planar Oriented PD-Codes |
| `ArtinBurauGarside/ArtinBraidBurau` | 68 | Artin Braid Presentations, Burau Representations, `B₃` Faithfulness, and Garside Twists |
| `BirmanKoLeeDualGarside/DualBraidGarside` | 98 | Noncrossing Partitions, Kreweras Duality, and the Birman–Ko–Lee Dual Braid Presentation |
| `BraidIndex` | 84 | Braid Index, Morton's Bennequin Bound, and the Morton–Franks–Williams Inequality |
| `BraidedDiagram` | 2 | From directed-path Seifert diagrams to braid words |
| `CassonInvariant` | 58 | Total Linking Number, Low-Degree Conway Coefficients, Casson Invariant, and Braided Genus |
| `DeltaMove` | 65 | Delta-Moves, Okada's Lower Bound, and Algebraic Clasp-Pushing on Closed Braids |
| `DirectedTreeSurgery` | 47 | Finite Directed Trees, Vogel's Defect Count, and Tree Surgery |
| `FundamentalQuandle` | 65 | Artin Braid Quandle Automorphisms, Closed-Braid Fundamental Quandles, and Markov Invariance |
| `HalfTwist` | 84 | Garside Half-Twists, Block Braiding, and the Disjoint-Union Semigroup |
| `HomflySkein` | 54 | Ocneanu–Hecke Realization, Symmetries, and Multiplicativity of HOMFLY |
| `Jimbo/Symmetry` | 49 | Discrete Symmetries, Sign Parity, and Classical Evaluations of Jimbo Braid Traces |
| `Jimbo/Tower` | 45 | Tower Strand Embeddings, Connected-Sum Factorization, and $\mathfrak{sl}_N$ Link Evaluations |
| `Jimbo/WeightSpace` | 78 | Weight Spaces, Functoriality, and Hecke Spectral Idempotents for the Jimbo Representation |
| `LawrenceKrammer/Faithfulness` | 17 | Lawrence–Krammer–Bigelow Monoid Action, Garside Twist Action, and Low-Strand Faithfulness |
| `LawrenceKrammerBirman/FadellNeuwirthExact` | 27 | Artin Pure Braid Generators, Combing, Faithfulness, and Fadell–Neuwirth Split Exactness |
| `LawrenceKrammerBirman/PureBraidOrder` | 19 | Magnus Filtration, Bi-Orderability, and Residual Torsion-Free Nilpotence of Pure Braids |
| `MarkovClosureInterop/BurauRepresentationClosure` | 89 | Artin Braid Representations, Algebraic Writhe, and Markov Closure Cycles |
| `MarkovTheorem` | 8 | Markov's Equivalence Theorem for Closed Braids |
| `PlanarConnectivity` | 4 | Connectivity Reduction for Planar Oriented PD-Codes |
| `ReducedBurauDehornoyOrd/DehornoyPositiveCone` | 26 | Dehornoy `σᵢ`-Positive Cone, Larue Acyclicity, Braid Orderability, and Group-Ring Domains |
| `ReducedBurauDehornoyOrd/ReducedBurauFaithfulness` | 49 | Reduced Burau Representation, Squier's Hermitian Form, and Three-Strand Faithfulness |
| `RibbonFramed` | 97 | Writhe Parity, Balanced Ribbon Equivalence, and Seifert-Framed Classification |
| `SeifertRegionTree` | 28 | The Seifert region tree of a planar oriented link diagram |
| `ThreeStrandJones` | 6 | Birman's Three-Strand Jones–Burau Trace Formula and Fox's Trapezoidal Conjecture |
| `VogelMove` | 5 | Vogel's Move on Planar Oriented Link Diagrams |
| `Wada/Basic` | 62 | The Wada Matrix Representation of the Braid Group |
| `Wada/ElementaryIdeal` | 42 | Elementary Ideals of Square Matrices and Canonical Normalization over $\mathbb{Z}[T; T^{-1}]$ |
| `Wada/FreeGroup` | 58 | Wada's Free-Group Representation and Alternating-Cyclic Fox Jacobian |
| `Wada/Invariant` | 29 | Markov Invariance of Wada Elementary Ideals and the Normalized Wada Polynomial |

### Reidemeister's Diagram Theorem, Alexander's Braiding Theorem, and Markov's Closure Theorem

`PaperLib.KnotTheory.Braid.AlexanderMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/AlexanderMarkov.lean) · 11 public theorems · 4 definitions · 415 lines

Flags: **2 megatheorems** (stated, not proved) · 1 result depend on megatheorems

Diagrammatic, polygonal, and braid-closure foundations for oriented links in 3-space:

1. **Base cases and trefoil symmetry separation**:
- Crossingless unlinks `OrientedPDCode.unlink s` are Reidemeister equivalent iff they have the same component count (`PaperLib.OrientedPDCode.reidemeisterEquiv_unlink_iff_card_eq`), yielding the 0-crossing Alexander braiding base case (`PaperLib.OrientedPDCode.exists_braidWord_reidemeisterEquiv_closure_of_zero`).
- Single-strand braid words determine Markov-equivalent bundled braids (`PaperLib.BraidWord.markovEquiv_of_one_strand`).
- The right-handed trefoil diagram `TauCeti.rightHandedTrefoilPDCode` is orientation-reversible (`PaperLib.OrientedPDCode.reidemeisterEquiv_rightHandedTrefoilPDCode_reverse`) while chiral and nontrivial (`PaperLib.OrientedPDCode.rightHandedTrefoilPDCode_reversible_and_chiral`).
2. **Alexander's braiding theorem (proved unconditionally under standard Lean axioms)**:
- `PaperLib.OrientedPDCode.exists_braidWord_reidemeisterEquiv_closure`: every nonempty planar oriented PD-code is Reidemeister equivalent to a closed braid (Alexander 1923; Yamada 1987; Vogel 1990), proved via connectivity reduction, Vogel's defect-decreasing Reidemeister-2 clasp move on the Seifert region tree, and braid-word extraction from directed-path Seifert diagrams.
3. **Reidemeister and Markov theorems**:
- `PaperLib.SimplePolygon.combinatoriallyEquivalent_iff_reidemeisterEquiv`: combinatorial equivalence of simple polygons in 3-space iff Reidemeister equivalence of regular projections along nonzero viewing directions (Alexander–Briggs 1926/27; Reidemeister 1927).
- `PaperLib.MarkovEquiv.of_reidemeisterEquiv_closure` and two-sided corollary `PaperLib.BraidWord.reidemeisterEquiv_closure_iff_markovEquiv` (Markov 1936; Birman 1974).

**Megatheorems (literature results taken as axioms)**

- `combinatoriallyEquivalent_iff_reidemeisterEquiv` — Reidemeister's polygonal diagram theorem [Reidemeister 1927]
- `of_reidemeisterEquiv_closure` — Markov's closure theorem, converse direction [Birman 1974]

**Main results**

- `PaperLib.OrientedPDCode.reidemeisterEquiv_unlink_replicate_true`
- `PaperLib.OrientedPDCode.reidemeisterEquiv_unlink_iff_card_eq`
- `PaperLib.OrientedPDCode.exists_braidWord_reidemeisterEquiv_closure_of_zero`
- `PaperLib.BraidWord.markovEquiv_of_one_strand`
- `PaperLib.OrientedPDCode.reidemeisterEquiv_rightHandedTrefoilPDCode_reverse`
- `PaperLib.OrientedPDCode.rightHandedTrefoilPDCode_reversible_and_chiral`
- `PaperLib.SimplePolygon.combinatoriallyEquivalent_iff_reidemeisterEquiv`
- `PaperLib.OrientedPDCode.exists_braidWord_reidemeisterEquiv_closure`
- `PaperLib.MarkovEquiv.of_reidemeisterEquiv_closure`
- `PaperLib.BraidWord.reidemeisterEquiv_closure_iff_markovEquiv`

**Literature-linked results**

- *theorem, close match* — Reidemeister's theorem: polygonal knots are combinatorially equivalent (Δ-moves) iff their regular diagrams are related by the Reidemeister moves; diagrams are oriented PD-codes here. (1 declaration; Reidemeister 1927)
- *theorem, close match* — Alexander and Briggs's independent derivation of the three diagram moves that generate combinatorial equivalence of polygonal knots. (1 declaration; Alexander & Briggs 1926)
- *theorem, close match* — Reidemeister's theorem as stated for link diagrams in the textbook. (1 declaration; Lickorish 1997)
- *theorem, close match* — Alexander's theorem: every oriented link is the closure of a braid; stated for nonempty planar oriented PD-codes up to Reidemeister equivalence. (1 declaration; Alexander 1923)
- *theorem, close match* — Vogel's algorithmic proof of Alexander's theorem, which the Lean proof follows: Reidemeister-II moves remove incoherent pairs of Seifert circles until the diagram is braided. (1 declaration; Vogel 1990)
- *theorem, close match* — Yamada's braiding of a link diagram through its Seifert circles, cited by the Lean statement; Yamada moreover keeps the number of Seifert circles fixed. (1 declaration; Yamada 1987)
- *theorem, close match* — Markov's theorem: two braids have equivalent closures iff they are related by conjugations and stabilizations; closures are oriented PD-codes up to Reidemeister equivalence here. (2 declarations; Birman 1974)
- *theorem, close match* — Traczyk's diagrammatic proof of the hard direction of Markov's theorem. (1 declaration; Traczyk 1998)
- … 1 more in `data/results.jsonl.gz`

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Alexander & Briggs 1926](https://doi.org/10.2307/1968399), *On types of knotted curves*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Alexander 1923](https://doi.org/10.1073/pnas.9.3.93), *A lemma on systems of knotted curves*; [Vogel 1990](https://doi.org/10.1007/bf02566597), *Representation of links by braids: a new algorithm*; [Yamada 1987](https://doi.org/10.1007/bf01389082), *The minimal number of Seifert circles equals the braid index of a link*; [Traczyk 1998](https://doi.org/10.4064/-42-1-409-419), *A new proof of Markov's braid theorem*; [Dehn 1914](https://doi.org/10.1007/bf01563732), *Die beiden Kleeblattschlingen*


### Alexander's Braiding Theorem for Planar Oriented PD-Codes

`PaperLib.KnotTheory.Braid.AlexanderTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/AlexanderTheorem.lean) · 8 public theorems · 1 definitions · 401 lines

Flags: 3 results depend on megatheorems

This module derives Alexander's braiding theorem `TauCeti.OrientedPDCode.exists_reidemeisterEquiv_braidWord_closure` (Alexander 1923; Vogel 1990; Lickorish 1997, Theorem 2.1) asserting that every planar oriented PD-code is Reidemeister equivalent to the closure of some finite braid word from `PaperLib.OrientedPDCode.exists_braidWord_reidemeisterEquiv_closure` (`PaperLib.KnotTheory.Braid.AlexanderMarkov`), derives its positive-component and `TauCeti.MarkovBraid` corollaries (`exists_reidemeisterEquiv_braidWord_closure_pos`, `exists_reidemeisterEquiv_markovBraid_closure`), and proves unmarked results strictly under standard Lean axioms:

1. `TauCeti.OrientedPDCode.exists_reidemeisterEquiv_braidWord_closure_of_zero`: every crossing-free oriented PD-code (`m = 0`), with arbitrary circle orientations, is Reidemeister equivalent via `PaperLib.OrientedPDCode.reidemeisterEquiv_closure_nil` to the trivial braid closure on `D.crossinglessComponentCount` strands.
2. `TauCeti.OrientedPDCode.reidemeisterEquiv_positiveKink_braidWord_closure`: explicit `1`-crossing witness showing `TauCeti.OrientedPDCode.positiveKink` is Reidemeister equivalent to the one-strand trivial braid closure.
3. `KnotTheory.isPlanar_braidWord_closure`, `KnotTheory.not_reidemeisterEquiv_braidWord_closure_of_not_isPlanar`, and `KnotTheory.exists_nonplanar_oneCrossing_not_reidemeisterEquiv_braidWord_closure`: universal planarity of closed braids and sharpness of the planarity hypothesis `IsPlanar`, witnessed by a `1`-crossing nonplanar oriented diagram code.

**Main declarations**

- `TauCeti.OrientedPDCode.exists_reidemeisterEquiv_braidWord_closure` (`@[megatheorem_corollary]`).
- `TauCeti.OrientedPDCode.exists_reidemeisterEquiv_braidWord_closure_pos`, `TauCeti.OrientedPDCode.exists_reidemeisterEquiv_markovBraid_closure` (`@[megatheorem_corollary]`).
- `TauCeti.OrientedPDCode.exists_reidemeisterEquiv_braidWord_closure_of_zero`, `TauCeti.OrientedPDCode.reidemeisterEquiv_positiveKink_braidWord_closure`, `KnotTheory.isPlanar_braidWord_closure`, `KnotTheory.not_reidemeisterEquiv_braidWord_closure_of_not_isPlanar`, `KnotTheory.exists_nonplanar_oneCrossing_not_reidemeisterEquiv_braidWord_closure` (proved under standard Lean axioms).

**Literature-linked results**

- *theorem, close match* — Alexander's theorem: every oriented link is the closure of a braid; stated for planar oriented PD-codes up to Reidemeister equivalence. (3 declarations; Alexander 1923)
- *theorem, close match* — Vogel's algorithmic proof of Alexander's theorem by Reidemeister-II moves on Seifert circles, on which the Lean derivation rests. (1 declaration; Vogel 1990)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Alexander 1923](https://doi.org/10.1073/pnas.9.3.93), *A lemma on systems of knotted curves*; [Vogel 1990](https://doi.org/10.1007/bf02566597), *Representation of links by braids: a new algorithm*


### Artin Braid Presentations, Burau Representations, `B₃` Faithfulness, and Garside Twists

`PaperLib.KnotTheory.Braid.ArtinBurauGarside.ArtinBraidBurau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/ArtinBurauGarside/ArtinBraidBurau.lean) · 68 public theorems · 35 definitions · 1,399 lines

Paper-independent API for Artin braid group presentations, unreduced and reduced Burau Laurent-polynomial representations, Squier's sesquilinear Hermitian form invariance, pure-integer ping-pong faithfulness on `B₃`, and the Garside half-twist `Δₙ`, full twist `Δₙ²`, and center characterization `Z(Bₙ) = ⟨Δₙ²⟩` (`n ≥ 3`), all proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`artinBraidRel`, `artinBraidRel_def`, `artinBraidRel_iff`, `artinBraidRel.farComm`, `artinBraidRel.braidTriple`, `artinBraidRel_sigma`, `liftOfArtinBraidRel`, `liftOfArtinBraidRel_def`, `liftOfArtinBraidRel_sigma`, `liftOfArtinBraidRel_unique`, `existsUnique_hom_of_artinBraidRel`, `artinBraidWrithe`, `artinBraidWrithe_def`, `artinBraidWrithe_one`, `artinBraidWrithe_mul`, `artinBraidWrithe_inv`, `artinBraidWrithe_sigma`, `artinBraidWrithe_pow`, `artinBraidWrithe_zpow`, `artinBraidWrithe_conj`, `unreducedBurauMatrix`, `reducedBurauMatrix`, `unreducedBurauMatrix_def`, `reducedBurauMatrix_def`, `unreducedBurauMatrix_one`, `unreducedBurauMatrix_mul`, `unreducedBurauMatrix_inv`, `unreducedBurauMatrix_sigma`, `reducedBurauMatrix_one`, `reducedBurauMatrix_mul`, `reducedBurauMatrix_inv`, `reducedBurauMatrix_sigma`, `unreducedBurauMatrix_farComm`, `unreducedBurauMatrix_braid`, `reducedBurauMatrix_farComm`, `reducedBurauMatrix_braid`, `reducedBurauMatrix_hecke_quadratic`, `unreducedBurauMatrix_mul_burauColMatrix`, `reducedBurauMatrix_eq_coord_mul_unreduced_mul_col`, `map_eval₂_unreducedBurauMatrix` …

**Literature-linked results**

- *theorem, close match* — Squier's theorem: the reduced Burau representation at t = s² preserves the Hermitian form J(s), i.e. it is unitary with respect to it. (3 declarations; Squier 1984)
- *theorem, close match* — The Burau representation of the three-strand braid group B₃ is faithful. (1 declaration; Birman 1974)
- *theorem, close match* — Garside's results that conjugation by Δ reverses the order of the generators σᵢ and that Δ² generates the centre of the braid group. (2 declarations; Garside 1969)
- *theorem, close match* — Chow's theorem: for n ≥ 3 the centre of Bₙ is infinite cyclic, generated by the full twist Δₙ². (1 declaration; Chow 1948)
- *theorem, close match* — Textbook statement that the centre of Bₙ (n ≥ 3) is generated by Δₙ². (1 declaration; Kassel & Turaev 2008)
- *theorem, close match* — Magnus–Peluso: the Burau representation of B₃ is faithful. (1 declaration; Magnus & Peluso 1969)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Artin 1947](https://doi.org/10.2307/1969218), *Theory of braids*; [Burau 1935](https://doi.org/10.1007/bf02940722), *Über Zopfgruppen und gleichsinnig verdrillte Verkettungen*; [Squier 1984](https://doi.org/10.1090/s0002-9939-1984-0727232-8), *The Burau representation is unitary*; [Garside 1969](https://doi.org/10.1093/qmath/20.1.235), *The braid group and other groups*; [Chow 1948](https://doi.org/10.2307/1969050), *On the algebraical braid group*; [Magnus & Peluso 1969](https://doi.org/10.1002/cpa.3160220508), *On a theorem of V. I. Arnol'd*


### Noncrossing Partitions, Kreweras Duality, and the Birman–Ko–Lee Dual Braid Presentation

`PaperLib.KnotTheory.Braid.BirmanKoLeeDualGarside.DualBraidGarside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/BirmanKoLeeDualGarside/DualBraidGarside.lean) · 98 public theorems · 22 definitions · 1,487 lines

Combinatorial and group-theoretic foundations of the Birman–Ko–Lee (BKL) dual Garside presentation of `TauCeti.BraidGroup n` via `TauCeti.NoncrossingPartition`:

1. **Catalan enumeration & rank (`NC(n)`)**: `noncrossingPartitionLattice_catalanCard_eq` proves `Fintype.card (NC(n)) = catalan n`, boundedness, and rank.
2. **Kreweras duality (`kreweras`)**: `krewerasComplement_antiAut_orderTwoN`, `orderOf = 2 * n` sharpness (`n ≥ 3`), and the decreasing-cycle model `ncpCyclePerm` (`c * π⁻¹`).
3. **BKL presentation & Garside `δ`**: `BKLBandIndex n`, `BKLBandDisjoint`, `BKLRelators n`, `BKLBraidGroup n`, `bklBandInArtin`, `bklDelta n`, and `BKLBraidGroup n ≃* TauCeti.BraidGroup n`.

**Main definitions**

- `PaperLib.KnotTheory.BKLDowkerPolyak.{BKLBandIndex, BKLBandDisjoint, BKLRelators, BKLBraidGroup}`
- `PaperLib.KnotTheory.BKLDowkerPolyak.{bklBandInArtin, bklDelta, bklDeltaBKL, bklEquivArtin}`

**Main results**

- `PaperLib.KnotTheory.BKLDowkerPolyak.noncrossingPartitionLattice_catalanCard_eq`
- `PaperLib.KnotTheory.BKLDowkerPolyak.krewerasComplement_antiAut_orderTwoN`
- `PaperLib.KnotTheory.BKLDowkerPolyak.bklBandRelation_artinPresentation_groupEquiv`

**Literature-linked results**

- *theorem, exact match* — The number of noncrossing partitions of an n-element cycle is the Catalan number Cₙ. (1 declaration; Kreweras 1972)
- *theorem, close match* — Self-duality of the lattice NC(n): the Kreweras complement is an order-reversing bijection; the Lean statements also record that its square is a rotation, so its 2n-th iterate is the identity. (2 declarations; Kreweras 1972)
- *theorem, close match* — In Biane's permutation model of NC(n) the Kreweras complement is π ↦ π⁻¹c for the long cycle c; with Lean's decreasing-cycle convention it reads c·π⁻¹. (2 declarations; Biane 1997)
- *theorem, close match* — The band generators subject to the Birman–Ko–Lee relations present Artin's braid group Bₙ. (2 declarations; Birman, Ko & Lee 1998)
- *theorem, close match* — Conjugation by δ shifts the indices of the band generators cyclically, and δⁿ is central in Bₙ. (2 declarations; Birman, Ko & Lee 1998)

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Kreweras 1972](https://doi.org/10.1016/0012-365x(72)90041-6), *Sur les partitions non croisées d'un cycle*; [Biane 1997](https://doi.org/10.1016/s0012-365x(96)00139-2), *Some properties of crossings and partitions*; [Birman, Ko & Lee 1998](https://doi.org/10.1006/aima.1998.1761), *A new approach to the word and conjugacy problems in the braid groups*


### Braid Index, Morton's Bennequin Bound, and the Morton–Franks–Williams Inequality

`PaperLib.KnotTheory.Braid.BraidIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/BraidIndex.lean) · 84 public theorems · 9 definitions · 902 lines

Braid index on `MarkovBraid` and `MarkovQuotient`, extremal HOMFLY $a$-exponents and $a$-spread over arbitrary coefficient fields, iterated right-handed trefoil braids, Morton's crossing-writhe support bounds, Morton's upper bound on Bennequin's self-linking number, the Morton–Franks–Williams inequality, exact braid indices of classical links, and surjectivity of the knot braid index.

**Main declarations**

- `PaperLib.MarkovBraid.braidIndex`, `PaperLib.MarkovQuotient.braidIndex`, `PaperLib.MarkovBraid.homflyMinExp`, `PaperLib.MarkovBraid.homflyMaxExp`, `PaperLib.MarkovBraid.homflySpread`, `PaperLib.MarkovBraid.iteratedTrefoil`.
- `PaperLib.MarkovBraid.coeff_homfly_eq_zero_of_lt`, `PaperLib.MarkovBraid.coeff_homfly_eq_zero_of_gt`, `PaperLib.MarkovBraid.coeff_reducedHomfly_eq_zero_of_lt`, `PaperLib.MarkovBraid.coeff_reducedHomfly_eq_zero_of_gt`, `PaperLib.MarkovEquiv.selfLinking_le_neg_homflyMaxExp_sub_one`, `PaperLib.MarkovBraid.homflyMaxExp_sub_homflyMinExp_le_two_mul_braidIndex_sub_one`, `PaperLib.MarkovBraid.homflySpread_add_two_le_two_mul_braidIndex`.
- `PaperLib.MarkovBraid.braidIndex_twoStrand_odd`, `PaperLib.MarkovBraid.braidIndex_figureEightBraid`, `PaperLib.MarkovBraid.braidIndex_grannyKnot`, `PaperLib.MarkovBraid.braidIndex_squareKnot`, `PaperLib.MarkovBraid.braidIndex_borromeanBraid`, `PaperLib.MarkovBraid.braidIndex_iteratedTrefoil`, `PaperLib.MarkovBraid.exists_isKnot_braidIndex_eq`.

**Literature-linked results**

- *theorem, exact match* — Morton's HOMFLY-PT exponent support bounds in terms of writhe and strand count and Morton's upper bound on Bennequin's self-linking number. (3 declarations; Morton 1986)
- *theorem, exact match* — Morton–Franks–Williams inequality bounding the braid index below by the HOMFLY-PT a-spread. (2 declarations; Morton 1986)
- *theorem, exact match* — Independent proof of the Morton–Franks–Williams braid-index inequality via the HOMFLY-PT polynomial. (2 declarations; Franks & Williams 1987)

**Sources**: Birman 1974, *Braids, Links, and Mapping Class Groups*; [Morton 1986](https://doi.org/10.1017/s0305004100063982), *Seifert circles and knot polynomials*; [Franks & Williams 1987](https://doi.org/10.1090/s0002-9947-1987-0896009-2), *Braids and the Jones Polynomial*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### From directed-path Seifert diagrams to braid words

`PaperLib.KnotTheory.Braid.BraidedDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/BraidedDiagram.lean) · 2 public theorems · 10 definitions · 1,416 lines

An oriented planar link diagram whose Seifert region tree is a directed path is already braided: after normalizing the starting slot of each crossing via `TauCeti.OrientedPDCode.rotateCrossing`, the Seifert circles are linearly ordered as strands `0, 1, ..., k`, each crossing joins adjacent strands `r` and `r + 1`, and the genus-zero condition on each intermediate annular Seifert region forces the induced cyclic orders of level-`r` crossings along strands `r` and `r + 1` to coincide. Choosing coherent basepoints along the path and amalgamating the resulting linear orders produces a global ordering of all crossings that realizes the diagram as the closure of a braid word.

**Main results**

- `PaperLib.OrientedPDCode.exists_reidemeisterEquiv_standardOrientation`: crossing-slot normalization via `rotateCrossing`, preserving all Seifert-region and graph invariants.
- `PaperLib.OrientedPDCode.exists_braidWord_reidemeisterEquiv_closure_of_directedPath`: every connected planar oriented PD-code with no crossing-free components whose Seifert region tree is a directed path is Reidemeister equivalent to the closure of a braid word.

**Literature-linked results**

- *theorem, close match* — Terminal case of Vogel's algorithm: a connected diagram with no incoherent pair of Seifert circles (its Seifert region tree is a directed path) is a closed braid diagram. (1 declaration; Vogel 1990)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Vogel 1990](https://doi.org/10.1007/bf02566597), *Representation of links by braids: a new algorithm*


### Total Linking Number, Low-Degree Conway Coefficients, Casson Invariant, and Braided Genus

`PaperLib.KnotTheory.Braid.CassonInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/CassonInvariant.lean) · 58 public theorems · 12 definitions · 1,217 lines

Flags: 1 formalization caveat

Closed-braid total linking number via strand-height component tracking and inversion parity, low-degree Conway coefficients via `TauCeti.MarkovBraid.eq_of_skein` over `TrivSqZeroExt ℤ ℤ`, the Casson invariant with the braided Polyak–Viro skein relation and classical evaluations, and canonical algebraic and braided Seifert genera with the Bennequin–Stallings genus formula.

**Main declarations**

- **Total linking number**: `PaperLib.BraidWord.even_doubledTotalLinkingNumber_closure`, `PaperLib.MarkovBraid.totalLinkingNumber`, `PaperLib.MarkovQuotient.totalLinkingNumber`, `PaperLib.MarkovEquiv.totalLinkingNumber_eq`, `PaperLib.BraidWord.neg_countP_neg_one_le_two_mul_totalLinkingNumber`, `PaperLib.BraidWord.neg_div_two_le_totalLinkingNumber`, `PaperLib.BraidWord.IsPositive.totalLinkingNumber_nonneg`.
- **Low-degree Conway coefficients**: `PaperLib.MarkovBraid.coeff_zero_conwayPolynomial`, `PaperLib.MarkovBraid.coeff_one_conwayPolynomial`, `PaperLib.MarkovBraid.IsKnot.coeff_zero_conwayPolynomial`, `PaperLib.MarkovBraid.IsKnot.coeff_one_conwayPolynomial`.
- **Casson invariant**: `PaperLib.MarkovBraid.cassonInvariant`, `PaperLib.MarkovQuotient.cassonInvariant`, `PaperLib.MarkovBraid.cassonInvariant_connectedSum`, `PaperLib.MarkovBraid.cassonInvariant_skein`, `PaperLib.MarkovBraid.cassonInvariant_mul_sigma_sq`, `PaperLib.MarkovBraid.cassonInvariant_twoStrand_odd`, `PaperLib.MarkovBraid.cassonInvariant_iteratedTrefoil`.
- **Algebraic & braided Seifert genus**: `PaperLib.MarkovBraid.algebraicGenus`, `PaperLib.MarkovBraid.braidSeifertGenus`, `PaperLib.BraidWord.UsesAllLevels.of_isKnot`, `PaperLib.BraidWord.IsHomogeneous.two_mul_braidSeifertGenus_eq_sub`, `PaperLib.BraidWord.IsPositive.two_mul_braidSeifertGenus_eq_sub`, `PaperLib.BraidWord.IsNegative.two_mul_braidSeifertGenus_eq_sub`, `PaperLib.BraidWord.IsHomogeneous.braidSeifertGenus_eq_algebraicGenus`, `PaperLib.MarkovBraid.braidSeifertGenus_twoStrand_odd`, `PaperLib.MarkovBraid.braidSeifertGenus_iteratedTrefoil`.

**Literature-linked results**

- *theorem, exact match* — Low-degree coefficients of the Conway polynomial: degree-0 coefficient detects knots and degree-1 coefficient of a 2-component link equals its linking number. (2 declarations; Conway 1970)
- *theorem, exact match* — Crossing-change skein relation, connected-sum additivity, and (2, 2m+1)-torus knot evaluations of the Casson knot invariant. (3 declarations; Polyak & Viro 2001)
- *theorem, exact match* — Stallings genus formula for homogeneous braids: the canonical braided Seifert surface realizes the braided Seifert genus, algebraic genus, and half the Conway polynomial degree. (3 declarations; Stallings 1978)
- *theorem, close match* — Bennequin–Stallings genus formula for positive and negative braids. (3 declarations; Bennequin 1983)

**Sources**: [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Polyak & Viro 2001](https://doi.org/10.1142/s0218216501001116), *On the Casson knot invariant*; [Stallings 1978](https://doi.org/10.1090/pspum/032.2/520522), *Constructions of fibred knots and links*; [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*; [Akbulut & McCarthy 1990](https://doi.org/10.1515/9781400860623), *Casson's Invariant for Oriented Homology Three-Spheres*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Delta-Moves, Okada's Lower Bound, and Algebraic Clasp-Pushing on Closed Braids

`PaperLib.KnotTheory.Braid.DeltaMove` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/DeltaMove.lean) · 65 public theorems · 12 definitions · 1,295 lines

Murakami–Nakanishi $\Delta$-moves on closed braids (`MarkovBraid` and `MarkovQuotient`), the $\Delta$-move graph and $\Delta$-unknotting number $u_\Delta : \mathrm{MarkovQuotient} \to \mathbb{N}_\infty$, Okada's lower bound $|a_2(K)| \le u_\Delta(K)$, the exact evaluation $u_\Delta(3_1) = 1$, and an algebraic clasp-pushing upper bound on the $\Delta$-distance across a single crossing change $\alpha \cdot \sigma_i^2 \to \alpha$ of a knot-presenting braid word.

**Main declarations**

- `PaperLib.MarkovBraid.IsDeltaStep`, `PaperLib.MarkovQuotient.IsDeltaMove`, `PaperLib.MarkovQuotient.unknot`, `PaperLib.MarkovQuotient.IsKnot`, `PaperLib.MarkovQuotient.conwayPolynomial`, `PaperLib.MarkovQuotient.deltaMoveGraph`, `PaperLib.MarkovQuotient.deltaUnknottingNumber`, `PaperLib.MarkovBraid.deltaUnknottingNumber`.
- `PaperLib.MarkovBraid.coeff_zero_conwayPolynomial_eq`, `PaperLib.MarkovBraid.conwayPolynomial_deltaStep_sub`, `PaperLib.MarkovQuotient.natAbs_coeff_two_conwayPolynomial_sub_le_edist`, `PaperLib.MarkovQuotient.natAbs_coeff_two_conwayPolynomial_le_deltaUnknottingNumber`, `PaperLib.MarkovBraid.natAbs_coeff_two_conwayPolynomial_le_deltaUnknottingNumber`, `PaperLib.MarkovBraid.deltaUnknottingNumber_trefoil`.
- `PaperLib.BraidGroup.claspTop`, `PaperLib.BraidWord.pushCost`, `PaperLib.edist_mul_sigma_sq_le`.

**Literature-linked results**

- *theorem, exact match* — Single Delta-move unknotting of the trefoil knot and exact value u_Delta(3_1) = 1. (2 declarations; Murakami & Nakanishi 1989)
- *theorem, exact match* — Okada's theorem: a single Delta-move changes the second Conway coefficient a_2 by at most 1, yielding |a_2(K) - a_2(L)| &lt;= d_Delta(K, L) and |a_2(K)| &lt;= u_Delta(K). (4 declarations; Okada 1990)

**Sources**: [Murakami & Nakanishi 1989](https://doi.org/10.1007/bf01443506), *On a certain move generating link-homology*; [Okada 1990](https://doi.org/10.2969/jmsj/04240713), *Delta-unknotting operation and the second coefficient of the Conway polynomial*; [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*


### Finite Directed Trees, Vogel's Defect Count, and Tree Surgery

`PaperLib.KnotTheory.Braid.DirectedTreeSurgery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/DirectedTreeSurgery.lean) · 47 public theorems · 11 definitions · 1,141 lines

This module develops the combinatorial theory of finite directed trees underlying Vogel's algorithm for transforming closed Seifert circle graphs into closed braids:

1. **Finite directed trees (`PaperLib.KnotTheory.Braid.FiniteDirectedTree`)**: a finite connected directed multigraph `(V, E, src, tgt)` satisfying `|V| = |E| + 1`.
2. **Edge removal and two-sided partition**: removing any edge `e` disconnects the tree into two disjoint nonempty components, the source side `inLeftSide e` and the target side `inRightSide e`.
3. **Incoherent pairs and defect count**: two distinct edges `e₁, e₂` are incoherent (`IsIncoherent`) when they point toward each other or away from each other across the unique path connecting them; `defectCount` counts ordered incoherent pairs.
4. **Directed-path characterization**: a finite directed tree has `defectCount = 0` if and only if it is a directed path (`exists_directedPath_of_defectCount_eq_zero`), and whenever `0 < defectCount` it admits either a shared-target or shared-source fork (`exists_fork_of_defectCount_pos`).
5. **Vogel tree surgery**: merging the distinct endpoints of a shared-target or shared-source fork and attaching a pendant leaf edge decreases `defectCount` by exactly `2` (`defectCount_add_two_of_vogelSurgery_tgt`, `defectCount_add_two_of_vogelSurgery_src`).
6. **Topological sorting**: every finite acyclic relation on `Fin n` admits an order-preserving enumeration (`exists_topological_order`).

**Main definitions**

- `PaperLib.KnotTheory.Braid.FiniteDirectedTree`
- `PaperLib.KnotTheory.Braid.FiniteDirectedTree.IsIncoherent`
- `PaperLib.KnotTheory.Braid.FiniteDirectedTree.defectCount`

**Main results**

- `PaperLib.KnotTheory.Braid.FiniteDirectedTree.exists_directedPath_of_defectCount_eq_zero`
- `PaperLib.KnotTheory.Braid.FiniteDirectedTree.exists_fork_of_defectCount_pos`
- `PaperLib.KnotTheory.Braid.FiniteDirectedTree.defectCount_add_two_of_vogelSurgery_tgt`
- `PaperLib.KnotTheory.Braid.FiniteDirectedTree.defectCount_add_two_of_vogelSurgery_src`
- `PaperLib.KnotTheory.Braid.exists_topological_order`

**Literature-linked results**

- *theorem, close match* — Terminal condition of Vogel's algorithm, in Lean's tree encoding: with no incoherent pair the tree is a directed path, i.e. the Seifert circles are coherently nested. (1 declaration; Vogel 1990)
- *theorem, close match* — Reduction step of Vogel's algorithm, in Lean's tree encoding: if incoherent pairs exist there is a fork, and the move performed at a fork removes exactly one unordered incoherent pair (two ordered pairs). (3 declarations; Vogel 1990)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Vogel 1990](https://doi.org/10.1007/bf02566597), *Representation of links by braids: a new algorithm*


### Artin Braid Quandle Automorphisms, Closed-Braid Fundamental Quandles, and Markov Invariance

`PaperLib.KnotTheory.Braid.FundamentalQuandle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/FundamentalQuandle.lean) · 65 public theorems · 23 definitions · 801 lines

Constructs the Artin right braid action on rack tuples, lifts it to `TauCeti.BraidGroup n →* (FreeQuandle (Fin n) ≃◃ FreeQuandle (Fin n))`, defines `PaperLib.Quandle.BraidClosure` and `PaperLib.Quandle.MarkovFundamental`, and proves Markov invariance of fundamental quandles and Cho--Nelson coloring quivers under standard Lean axioms.

**Main declarations**

- `PaperLib.Rack.braidGenFun`, `PaperLib.Rack.braidGenInvFun`, `PaperLib.Rack.braidGenPerm`, `PaperLib.Rack.braidRightHom`, `PaperLib.Rack.braidAct`: Artin crossing operators, right braid action, and Hurwitz compatibility.
- `PaperLib.FreeQuandle.braidGenAut`, `PaperLib.FreeQuandle.braidAut`, `PaperLib.FreeQuandle.braidClosureSetoid`: Artin automorphism representation on `FreeQuandle (Fin n)` and closing rack congruence.
- `PaperLib.Quandle.BraidClosure`, `PaperLib.Quandle.MarkovFundamental`, `PaperLib.Quandle.not_markovEquiv_trefoil_unknot`: closed-braid fundamental quandle, universal coloring equivalence, Markov invariance, and Fox 3-coloring separation of the trefoil from the unknot.

**Literature-linked results**

- *theorem, exact match* — Invariance of the fundamental quandle under Markov equivalence and separation of the trefoil from the unknot via dihedral Fox 3-colorings. (2 declarations; Joyce 1982)
- *theorem, exact match* — Independent foundational development of distributive groupoids (knot quandles) and their link-equivalence invariance. (1 declaration; Matveev 1984)
- *theorem, exact match* — Markov invariance of Cho–Nelson quandle coloring quivers for closed braids. (1 declaration; Cho & Nelson 2018)

**Sources**: [Joyce 1982](https://doi.org/10.1016/0022-4049(82)90077-9), *A classifying invariant of knots, the knot quandle*; [Matveev 1984](https://doi.org/10.1070/sm1984v047n01abeh002630), *Distributive groupoids in knot theory*; [Fenn & Rourke 1992](https://doi.org/10.1142/s0218216592000203), *Racks and links in codimension two*; [Cho & Nelson 2018](https://doi.org/10.1142/s0218216519500019), *Quandle coloring quivers*


### Garside Half-Twists, Block Braiding, and the Disjoint-Union Semigroup

`PaperLib.KnotTheory.Braid.HalfTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/HalfTwist.lean) · 84 public theorems · 14 definitions · 860 lines

Strand-count congruences, strand reversal, sweep braids, Garside's half-twist and central full twist, block-exchange conjugation, top and bottom Markov stabilizations, outer connected-sum stabilizations, and the commutative disjoint-union semigroup `MarkovQuotient`.

**Main declarations**

- `PaperLib.BraidGroup.congr`, `PaperLib.BraidGroup.fullAscSweep`, `PaperLib.BraidGroup.fullDescSweep`, `PaperLib.BraidGroup.blockExchange`, together with additional lemmas on `BraidGroup.strandRev`, `BraidGroup.halfTwist`, and `BraidGroup.fullTwist`.
- `PaperLib.MarkovBraid.strandRev`, `PaperLib.MarkovBraid.congr`, `PaperLib.MarkovBraid.markovSetoid`, `PaperLib.MarkovQuotient`, `PaperLib.MarkovBraid.toMarkovQuotient`, `PaperLib.MarkovQuotient.disjointUnion`, `PaperLib.MarkovQuotient.componentCount`, `PaperLib.MarkovQuotient.mirrorMulAut`, `PaperLib.MarkovQuotient.reverseMulAut`.

**Literature-linked results**

- *theorem, exact match* — Garside's fundamental half-twist conjugation law (inducing strand reversal), recursion, and exponent sums of the half-twist Delta_n and central full twist Delta_n^2. (5 declarations; Garside 1969)

**Sources**: [Garside 1969](https://doi.org/10.1093/qmath/20.1.235), *The braid group and other groups*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*


### Ocneanu–Hecke Realization, Symmetries, and Multiplicativity of HOMFLY

`PaperLib.KnotTheory.Braid.HomflySkein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/HomflySkein.lean) · 54 public theorems · 4 definitions · 913 lines

Shared-strand factorization of Markov traces on $\mathcal{H}_\infty(R, q)$, closed-braid skein uniqueness, rank-one specialization, universal nonvanishing, and Jones–Ocneanu Hecke realization of HOMFLY, total-degree parity and mirror $R$-algebra involutions on two-variable Laurent polynomials, and parity, mirror, reversal, connected-sum, disjoint-union, and classical-knot formulas for HOMFLY and the Seifert-matrix Conway polynomial.

**Main declarations**

- `PaperLib.LaurentPolynomial.coeff_rescale`.
- `PaperLib.InfiniteTypeAHeckeAlgebra.IsMarkovTrace.map_mul_shift_of_mem_stage_succ`, `PaperLib.InfiniteTypeAHeckeAlgebra.braidHom_castAdd`, `PaperLib.InfiniteTypeAHeckeAlgebra.coe_braidHom_natAdd`, `PaperLib.MarkovBraid.heckeTrace_connectedSum`, `PaperLib.MarkovBraid.heckeTrace_disjointUnion`.
- `PaperLib.MarkovBraid.eq_reducedHomfly_of_skein`, `PaperLib.MarkovBraid.eq_homfly_of_skein`, `PaperLib.MarkovBraid.homflySpecialization_one_reducedHomfly`, `PaperLib.MarkovBraid.reducedHomfly_ne_zero`, `PaperLib.MarkovBraid.homfly_ne_zero`, `PaperLib.MarkovBraid.eval₂_reducedHomfly_eq_heckeTrace_ocneanuTrace`, `PaperLib.MarkovBraid.eval₂_homfly_eq_mul_heckeTrace_ocneanuTrace`.
- `PaperLib.KnotTheory.homflyParityEquiv`, `PaperLib.KnotTheory.homflyMirrorEquiv`.
- `PaperLib.MarkovBraid.homflyParityEquiv_reducedHomfly`, `PaperLib.MarkovBraid.coeff_reducedHomfly_eq_zero_of_odd`, `PaperLib.MarkovBraid.reducedHomfly_mirror`, `PaperLib.MarkovBraid.conwayPolynomial_mirror`, `PaperLib.MarkovBraid.reducedHomfly_reverse`, `PaperLib.MarkovBraid.conwayPolynomial_reverse`, `PaperLib.MarkovBraid.reducedHomfly_connectedSum`, `PaperLib.MarkovBraid.reducedHomfly_disjointUnion`, `PaperLib.MarkovBraid.conwayPolynomial_connectedSum`, `PaperLib.MarkovBraid.reducedHomfly_figureEightBraid`.

**Literature-linked results**

- *theorem, exact match* — Closed-braid skein uniqueness, mirror symmetry, and universal nonvanishing of the two-variable HOMFLY-PT link polynomial. (4 declarations; Freyd, Yetter, Hoste et al. 1985)
- *theorem, exact match* — Jones–Ocneanu Hecke algebra trace realization of the HOMFLY-PT polynomial and multiplicativity under connected sum and disjoint union. (5 declarations; Jones 1987)

**Sources**: [Freyd, Yetter, Hoste et al. 1985](https://doi.org/10.1090/s0273-0979-1985-15361-3), *A new polynomial invariant of knots and links*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Discrete Symmetries, Sign Parity, and Classical Evaluations of Jimbo Braid Traces

`PaperLib.KnotTheory.Braid.Jimbo.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/Jimbo/Symmetry.lean) · 49 public theorems · 6 definitions · 873 lines

This module establishes the discrete symmetries, Markov-quotient descent, parameter-negation parity laws, and classical $q = 1$ cycle-counting specializations of the Jimbo braid representation `TauCeti.KnotTheory.jimbo` and its Turaev-enhanced traces (`TauCeti.KnotTheory.jimboWeightedTrace`, `TauCeti.MarkovBraid.jimboTrace`, and `TauCeti.MarkovBraid.jimboReducedTrace`), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.jimboOrderDualEquiv`: order-dual word-space isomorphism `((Fin n → ι) →₀ R) ≃ₗ[R] ((Fin n → ιᵒᵈ) →₀ R)`.
- `PaperLib.KnotTheory.jimboChargeConj`: `Fin N` charge-conjugation involution `((Fin n → Fin N) →₀ R) ≃ₗ[R] ((Fin n → Fin N) →₀ R)`.
- `PaperLib.KnotTheory.jimboBraidInvariant`: writhe-normalized $N$-colour Jimbo trace descended to `Quot TauCeti.MarkovEquiv`.
- `PaperLib.KnotTheory.jimboReducedBraidInvariant`: reduced $N$-colour Jimbo trace descended to `Quot TauCeti.MarkovEquiv`.
- `PaperLib.KnotTheory.orbitColoringEquiv`: bijection between colourings of cycle orbits of `π : Equiv.Perm (Fin n)` and words fixed under `π⁻¹`.

**Main results**

- **Quotient descent and equivalences**: `PaperLib.KnotTheory.jimboOrderDualEquiv_single`, `PaperLib.KnotTheory.jimboOrderDualEquiv_symm_single`, `PaperLib.KnotTheory.jimboOrderDualEquiv_apply`, `PaperLib.KnotTheory.jimboOrderDualEquiv_symm_apply`, `PaperLib.KnotTheory.jimboChargeConj_single`, `PaperLib.KnotTheory.jimboChargeConj_apply`, `PaperLib.KnotTheory.jimboChargeConj_symm`, `PaperLib.KnotTheory.jimboChargeConj_jimboChargeConj`, `PaperLib.KnotTheory.jimboBraidInvariant_mk`, `PaperLib.KnotTheory.jimboReducedBraidInvariant_mk`.
- **Mirror duality and charge conjugation**: `PaperLib.KnotTheory.jimboOrderDualEquiv_conj_jimboGenerator_inv`, `PaperLib.KnotTheory.jimboOrderDualEquiv_conj_jimboUnit`, `PaperLib.KnotTheory.jimboOrderDualEquiv_conj_jimbo_inv`, `PaperLib.KnotTheory.jimboOrderDualEquiv_symm_jimbo_inv_apply`, `PaperLib.KnotTheory.jimboWeight_rev`, `PaperLib.KnotTheory.sum_jimboWeight_inv`, `PaperLib.KnotTheory.jimboChargeConj_conj_jimboEnhancement`, `PaperLib.KnotTheory.jimboChargeConj_conj_jimbo_inv`, `PaperLib.KnotTheory.jimboWeightedTrace_mirror`, `PaperLib.MarkovBraid.jimboTrace_mirror`, `PaperLib.MarkovBraid.jimboReducedTrace_mirror`, `PaperLib.MarkovBraid.IsAmphicheiral.jimboTrace_inv`, `PaperLib.MarkovBraid.IsAmphicheiral.jimboReducedTrace_inv`.
- **Transpose symmetry and reversal invariance**: `PaperLib.KnotTheory.jimboGenerator_single_apply_comm`, `PaperLib.KnotTheory.jimbo_reverse_single_apply`, `PaperLib.KnotTheory.jimboWeightedTrace_reverse`, `PaperLib.MarkovBraid.jimboTrace_reverse`, `PaperLib.MarkovBraid.jimboReducedTrace_reverse`.
- **Parameter-negation parity laws**: `PaperLib.KnotTheory.jimboWeight_neg`, `PaperLib.KnotTheory.sum_jimboWeight_neg`, `PaperLib.MarkovBraid.jimboTrace_neg`, `PaperLib.MarkovBraid.jimboReducedTrace_neg`, `PaperLib.MarkovBraid.jimboTrace_neg_of_odd`, `PaperLib.MarkovBraid.jimboReducedTrace_neg_of_odd`, `PaperLib.MarkovBraid.jimboReducedTrace_neg_of_even`, `PaperLib.MarkovBraid.jimboReducedTrace_neg_of_odd_componentCount`, `PaperLib.MarkovBraid.IsKnot.jimboReducedTrace_neg`.
- **Classical $q = 1$ cycle-counting evaluations**: `PaperLib.KnotTheory.orbitColoringEquiv_apply`, `PaperLib.KnotTheory.orbitColoringEquiv_symm_apply`, `PaperLib.KnotTheory.card_fixed_colorings_eq_pow_orbitCount`, `PaperLib.KnotTheory.jimboWeightedTrace_one_eq_pow_orbitCount`, `PaperLib.MarkovBraid.jimboTrace_one_param`, `PaperLib.MarkovBraid.jimboReducedTrace_one_param`, `PaperLib.MarkovBraid.IsKnot.jimboReducedTrace_one_param`.

**Sources**: [Turaev 1988](https://doi.org/10.1007/bf01393746), *The Yang-Baxter equation and invariants of links*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Lickorish & Millett 1987](https://doi.org/10.1016/0040-9383(87)90025-5), *A polynomial invariant of oriented links*; [Jimbo 1986](https://doi.org/10.1007/bf00400222), *A q-analogue of U(gl(N+1)), Hecke algebra, and the Yang-Baxter equation*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Tower Strand Embeddings, Connected-Sum Factorization, and $\mathfrak{sl}_N$ Link Evaluations

`PaperLib.KnotTheory.Braid.Jimbo.Tower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/Jimbo/Tower.lean) · 45 public theorems · 1 definitions · 887 lines

This module establishes block tensor-product intertwining for `TauCeti.BraidGroup.castAdd` and `TauCeti.BraidGroup.natAdd` in the Jimbo representation `TauCeti.KnotTheory.jimbo`, proves division-free disjoint-union and connected-sum factorization of weighted, writhe-normalized, and reduced $\mathfrak{sl}_N$ traces, derives the universal closed-form $\mathfrak{sl}_N$ trace formula for two-strand torus braids $\beta_2(m)$ ($m \in \mathbb{Z}$), and computes explicit $\mathfrak{sl}_N$ invariants on the Hopf links, trefoils, granny and square knots, and the figure-eight knot, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.wordAppendBottom`: bottom-block word concatenation `Fin (n + 1) → ι` with `Fin m → ι`.

**Main results**

- **Bottom-block word API**: `PaperLib.KnotTheory.wordAppendBottom_def`, `PaperLib.KnotTheory.wordAppendBottom_castLE`, `PaperLib.KnotTheory.wordAppendBottom_natAdd`, `PaperLib.KnotTheory.wordAppendBottom_inj`, `PaperLib.KnotTheory.wordAppendBottom_left_injective`, `PaperLib.KnotTheory.wordAppendBottom_right_injective`.
- **Bottom-block and top-block intertwining**: `PaperLib.KnotTheory.jimbo_castAdd_lmapDomain_wordAppendBottom`, `PaperLib.KnotTheory.jimbo_castAdd_single_wordAppendBottom`, `PaperLib.KnotTheory.jimbo_castAdd_single_wordAppendBottom_apply`, `PaperLib.KnotTheory.jimbo_castAdd_strandIncl_lmapDomain_append`, `PaperLib.KnotTheory.jimbo_castAdd_strandIncl_single_append`, `PaperLib.KnotTheory.jimbo_castAdd_strandIncl_single_append_apply`, `PaperLib.KnotTheory.jimbo_natAdd_lmapDomain_append`, `PaperLib.KnotTheory.jimbo_natAdd_single_append`, `PaperLib.KnotTheory.jimbo_natAdd_single_append_apply`.
- **Disjoint-union and connected-sum factorization**: `PaperLib.KnotTheory.jimboWeightedTrace_castAdd_strandIncl_mul_natAdd`, `PaperLib.KnotTheory.sum_jimboWeight_mul_jimboWeightedTrace_castAdd_mul_natAdd`, `PaperLib.MarkovBraid.jimboTrace_disjointUnion`, `PaperLib.MarkovBraid.sum_jimboWeight_mul_jimboTrace_connectedSum`, `PaperLib.MarkovBraid.jimboReducedTrace_connectedSum`, `PaperLib.MarkovBraid.jimboReducedTrace_disjointUnion`.
- **Two-strand torus recurrences and closed forms**: `PaperLib.MarkovBraid.jimboTrace_twoStrand_zero`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_one`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_neg_one`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_skein`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_add_two`, `PaperLib.MarkovBraid.add_inv_mul_jimboTrace_twoStrand`, `PaperLib.MarkovBraid.add_inv_mul_jimboReducedTrace_twoStrand`.
- **Hopf links, trefoils, granny/square knots, and figure-eight knot**: `PaperLib.MarkovBraid.jimboTrace_twoStrand_two`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_neg_two`, `PaperLib.MarkovBraid.jimboReducedTrace_twoStrand_two`, `PaperLib.MarkovBraid.jimboReducedTrace_twoStrand_neg_two`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_two_one_color`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_neg_two_one_color`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_zero_one_color`, `PaperLib.MarkovBraid.jimboTrace_hopf_pairwise_ne`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_three`, `PaperLib.MarkovBraid.jimboTrace_twoStrand_neg_three`, `PaperLib.MarkovBraid.jimboReducedTrace_twoStrand_three`, `PaperLib.MarkovBraid.jimboReducedTrace_twoStrand_neg_three`, `PaperLib.MarkovBraid.jimboReducedTrace_grannyKnot`, `PaperLib.MarkovBraid.jimboReducedTrace_squareKnot`, `PaperLib.MarkovBraid.jimboTrace_figureEightBraid`, `PaperLib.MarkovBraid.jimboTrace_figureEightBraid_expanded`, `PaperLib.MarkovBraid.jimboReducedTrace_figureEightBraid`.

**Sources**: [Turaev 1988](https://doi.org/10.1007/bf01393746), *The Yang-Baxter equation and invariants of links*; [Lickorish & Millett 1987](https://doi.org/10.1016/0040-9383(87)90025-5), *A polynomial invariant of oriented links*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Jimbo 1986](https://doi.org/10.1007/bf00400222), *A q-analogue of U(gl(N+1)), Hecke algebra, and the Yang-Baxter equation*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*


### Weight Spaces, Functoriality, and Hecke Spectral Idempotents for the Jimbo Representation

`PaperLib.KnotTheory.Braid.Jimbo.WeightSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/Jimbo/WeightSpace.lean) · 78 public theorems · 5 definitions · 986 lines

Multiset weight spaces, order-isomorphism covariance, scalar base change, quadratic spectral idempotents, monochromatic writhe characters, elementary crossing triviality criteria, and rank-`0` and rank-`1` trace evaluations for Jimbo's `R`-matrix representation `TauCeti.KnotTheory.jimbo` on `(Fin n → ι) →₀ R` and its Turaev-enhanced Markov traces `TauCeti.KnotTheory.jimboWeightedTrace`, `TauCeti.MarkovBraid.jimboTrace`, and `TauCeti.MarkovBraid.jimboReducedTrace`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.wordWeight`: colour-content multiset of a word `w : Fin n → ι`.
- `PaperLib.KnotTheory.jimboWeightSpace`: `m`-weight `Submodule R ((Fin n → ι) →₀ R)`.
- `PaperLib.KnotTheory.jimboOrderCongr`: linear equivalence `(Fin n → ι) →₀ R ≃ₗ[R] (Fin n → κ) →₀ R` induced by an order isomorphism `e : ι ≃o κ`.
- `PaperLib.KnotTheory.jimboSymIdempotent`: `q`-symmetric spectral operator `u⁻¹ • (R_{j,k}(q) + q⁻¹ • 1)`.
- `PaperLib.KnotTheory.jimboAntisymIdempotent`: `q`-antisymmetric spectral operator `-u⁻¹ • (R_{j,k}(q) - q • 1)`.

**Main results**

- **Multiset weight spaces**: `PaperLib.KnotTheory.card_wordWeight`, `PaperLib.KnotTheory.count_wordWeight`, `PaperLib.KnotTheory.wordWeight_comp_equiv`, `PaperLib.KnotTheory.wordWeight_const`, `PaperLib.KnotTheory.prod_map_wordWeight`, `PaperLib.KnotTheory.mem_jimboWeightSpace`, `PaperLib.KnotTheory.single_mem_jimboWeightSpace`, `PaperLib.KnotTheory.iSup_jimboWeightSpace_eq_top`, `PaperLib.KnotTheory.iSupIndep_jimboWeightSpace`, `PaperLib.KnotTheory.exists_ne_zero_mem_jimboWeightSpace`, `PaperLib.KnotTheory.exists_not_mem_jimboWeightSpace`.
- **Functoriality and base change**: `PaperLib.KnotTheory.jimboGenerator_self`, `PaperLib.KnotTheory.jimboGenerator_self_apply`, `PaperLib.KnotTheory.jimboOrderCongr_single`, `PaperLib.KnotTheory.jimboOrderCongr_apply`, `PaperLib.KnotTheory.jimboOrderCongr_symm`, `PaperLib.KnotTheory.jimboOrderCongr_refl`, `PaperLib.KnotTheory.jimboOrderCongr_trans`, `PaperLib.KnotTheory.jimboOrderCongr_jimboGenerator`, `PaperLib.KnotTheory.jimboOrderCongr_conj_jimboGenerator`, `PaperLib.KnotTheory.jimboOrderCongr_heckeJimbo`, `PaperLib.KnotTheory.jimboOrderCongr_conj_heckeJimbo`, `PaperLib.KnotTheory.jimboOrderCongr_jimbo`, `PaperLib.KnotTheory.jimboOrderCongr_conj_jimbo`, `PaperLib.KnotTheory.map_jimboWeight_unitsMap`, `PaperLib.KnotTheory.map_jimboWeight`, `PaperLib.KnotTheory.mapRange_jimboEnhancement_unitsMap`, `PaperLib.KnotTheory.mapRange_jimboEnhancement`, `PaperLib.KnotTheory.mapRange_jimboGenerator_unitsMap`, `PaperLib.KnotTheory.mapRange_jimboGenerator`, `PaperLib.KnotTheory.mapRange_jimbo_unitsMap`, `PaperLib.KnotTheory.mapRange_jimbo`, `PaperLib.KnotTheory.map_jimbo_single_apply_unitsMap`, `PaperLib.KnotTheory.map_jimbo_single_apply`, `PaperLib.KnotTheory.map_jimboWeightedTrace_unitsMap`, `PaperLib.KnotTheory.map_jimboWeightedTrace`, `PaperLib.MarkovBraid.map_jimboTrace_unitsMap`, `PaperLib.MarkovBraid.map_jimboTrace`.
- **Spectral idempotents**: `PaperLib.KnotTheory.jimboGenerator_sub_mul_add_inv`, `PaperLib.KnotTheory.jimboGenerator_add_inv_mul_sub`, `PaperLib.KnotTheory.jimboGenerator_single_of_eq`, `PaperLib.KnotTheory.jimboGenerator_symEigenvector`, `PaperLib.KnotTheory.jimboGenerator_antisymEigenvector`, `PaperLib.KnotTheory.jimboSymIdempotent_apply`, `PaperLib.KnotTheory.jimboAntisymIdempotent_apply`, `PaperLib.KnotTheory.jimboSymIdempotent_add_jimboAntisymIdempotent`, `PaperLib.KnotTheory.jimboSymIdempotent_mul_jimboAntisymIdempotent`, `PaperLib.KnotTheory.jimboAntisymIdempotent_mul_jimboSymIdempotent`, `PaperLib.KnotTheory.jimboSymIdempotent_mul_self`, `PaperLib.KnotTheory.isIdempotentElem_jimboSymIdempotent`, `PaperLib.KnotTheory.jimboAntisymIdempotent_mul_self`, `PaperLib.KnotTheory.isIdempotentElem_jimboAntisymIdempotent`, `PaperLib.KnotTheory.jimboGenerator_eq_sub_idempotents`, `PaperLib.KnotTheory.jimboGenerator_add_sub_eq_sub_idempotents`, `PaperLib.KnotTheory.jimboUnit_inv_val_eq_sub_idempotents`, `PaperLib.KnotTheory.jimboSymIdempotent_ne_zero_and_jimboAntisymIdempotent_ne_zero`.
- **Weight invariance, monochromatic character, triviality, and ranks `0, 1`**: `PaperLib.KnotTheory.jimboGenerator_mem_jimboWeightSpace`, `PaperLib.KnotTheory.heckeJimbo_mem_jimboWeightSpace`, `PaperLib.KnotTheory.jimbo_mem_jimboWeightSpace`, `PaperLib.KnotTheory.jimbo_inv_mem_jimboWeightSpace`, `PaperLib.KnotTheory.jimbo_mem_jimboWeightSpace_iff`, `PaperLib.KnotTheory.jimboEnhancement_eq_smul_of_mem_jimboWeightSpace`, `PaperLib.KnotTheory.jimbo_single_const`, `PaperLib.KnotTheory.val_jimbo_sigma_eq_one_iff`, `PaperLib.KnotTheory.jimbo_sigma_eq_one_iff`, `PaperLib.KnotTheory.jimboWeightedTrace_zero_colors_zero`, `PaperLib.KnotTheory.jimboWeightedTrace_zero_colors_succ`, `PaperLib.KnotTheory.jimboWeightedTrace_zero_colors`, `PaperLib.KnotTheory.jimboWeightedTrace_one_color`, `PaperLib.MarkovBraid.jimboTrace_zero_colors`, `PaperLib.MarkovBraid.jimboReducedTrace_zero_colors`, `PaperLib.MarkovBraid.jimboTrace_one_color`, `PaperLib.MarkovBraid.jimboReducedTrace_one_color`.

**Sources**: [Jimbo 1986](https://doi.org/10.1007/bf00400222), *A q-analogue of U(gl(N+1)), Hecke algebra, and the Yang-Baxter equation*; [Turaev 1988](https://doi.org/10.1007/bf01393746), *The Yang-Baxter equation and invariants of links*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Lawrence–Krammer–Bigelow Monoid Action, Garside Twist Action, and Low-Strand Faithfulness

`PaperLib.KnotTheory.Braid.LawrenceKrammer.Faithfulness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/LawrenceKrammer/Faithfulness.lean) · 17 public theorems · 14 definitions · 1,272 lines

This module develops foundational results for the Lawrence–Krammer–Bigelow (LKB) representation of Artin braid groups `TauCeti.BraidGroup n` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Positive-monoid representation**: proves Coxeter braid-word compatibility for `krammerMatrix` and constructs the positive Artin–Tits monoid representation `krammerMonoidRep` on `TauCeti.ArtinMonoid (CoxeterMatrix.A (n - 1))`, compatible with `krammerRep` along `ArtinMonoid.toArtinGroup`.
2. **Two-strand criterion and general Garside twist action**: proves injectivity of `krammerRep 2 q t` whenever `t * q ^ 2` has infinite order in `Rˣ`, and proves for every `n : ℕ` that `krammerRep n q t (halfTwist n)` acts on basis vectors by `(t * q ^ n) • Pi.single p.rev 1`, whence `krammerRep n q t (fullTwist n)` acts by the scalar `(t * q ^ n) ^ 2`.
3. **Universal two-variable representation and faithfulness**: defines `krammerTwoVarRep n` and `krammerTwoVarMonoidRep n` over `LaurentPolynomial (LaurentPolynomial ℤ)`, proves injectivity of `krammerMonoidRep n 1 1` (`n ≠ 2`) and `krammerTwoVarMonoidRep n` (all `n : ℕ`) on Matsumoto simple elements `ArtinMonoid.simpleLift (permCoxeterSystem n)`, and proves faithfulness of `krammerTwoVarRep 2` and `krammerTwoVarRep 3`.

**Main declarations**

- `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerMatrix_braidWord`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerMonoidRep`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerMonoidRep_gen`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerMonoidRep_ofWord`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.coe_krammerRep_toArtinGroup`: positive Artin–Tits monoid LKB representation and compatibility with `krammerRep`.
- `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerRep_two_injective_of_zpow`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerRep_halfTwist_mulVec_single`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerRep_fullTwist`: two-strand infinite-order faithfulness criterion and general `n`-strand Garside half/full-twist scalar actions.
- `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerMonoidRep_one_one_simpleLift_injective`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.twoVarQ`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.twoVarT`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerTwoVarRep`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerTwoVarMonoidRep`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerTwoVarRep_two_injective`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerTwoVarMonoidRep_simpleLift_injective`, `PaperLib.KnotTheory.Braid.LawrenceKrammer.krammerTwoVarRep_three_injective`: universal two-variable LKB representations, simple-element injectivity, and faithfulness on `BraidGroup 2` and `BraidGroup 3`.

**Literature-linked results**

- *theorem, narrower than source* — Bigelow proves that the Lawrence–Krammer representation is faithful for every n; Lean proves faithfulness for n = 2 and n = 3. (1 declaration; Bigelow 2001)
- *theorem, narrower than source* — Krammer proves that the Lawrence–Krammer representation is faithful for every n; Lean proves faithfulness for n = 2 and n = 3. (1 declaration; Krammer 2002)
- *theorem, close match* — Injectivity of the universal two-variable positive-monoid LKB representation on Matsumoto simple elements in Bₙ⁺. (1 declaration; Krammer 2002)
- *theorem, close match* — Scalar action of the Garside full twist Δₙ² on the Lawrence–Krammer–Bigelow representation. (1 declaration; Kassel & Turaev 2008)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Krammer 2002](https://doi.org/10.2307/3062152), *Braid groups are linear*; [Lawrence 1990](https://doi.org/10.1007/bf02097660), *Homological representations of the Hecke algebra*; [Bigelow 2001](https://doi.org/10.1090/s0894-0347-00-00361-1), *Braid groups are linear*


### Artin Pure Braid Generators, Combing, Faithfulness, and Fadell–Neuwirth Split Exactness

`PaperLib.KnotTheory.Braid.LawrenceKrammerBirman.FadellNeuwirthExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/LawrenceKrammerBirman/FadellNeuwirthExact.lean) · 27 public theorems · 14 definitions · 976 lines

This module establishes the foundational combinatorial and algebraic theory of the Artin pure braid groups `pureSubgroup n` in PaperLib under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Artin pure braid generators**: constructs the standard generators `pureBraidGen i j hij` (`A_{i, j}` for `0 ≤ i < j < n`), verifies membership in `pureSubgroup n`, and proves stabilization along `castSuccHom n`.
2. **Last-strand kernel and Fox derivatives**: defines the last-strand generators `pureLastGen n i`, the canonical homomorphism `pureLastHom n : FreeGroup (Fin n) →* BraidGroup (n + 1)` and its codomain restriction `pureLastHomPure n`, computes the Artin action conjugation formula, and uses Fox derivatives over `ℤ[FreeGroup (Fin n)]` to prove injectivity of `pureLastHom n` and Artin's faithfulness theorem `artinRep_injective n`.
3. **Fadell–Neuwirth split exact sequence**: builds the Artin combing isomorphism `pureBraidCombingEquiv n : FreeGroup (Fin n) ⋊[pureArtinRep n] pureSubgroup n ≃*` `pureSubgroup (n + 1)`, the strand-forgetting retraction `pureForgetLastHom n`, closure generation `pureSubgroup_eq_closure`, the packaged split exactness theorem `pureBraid_fadellNeuwirth_splitExact`, and the non-commuting witness `pureBraidGen_noncommuting_witness`.

**Main definitions**

- `KnotTheory.KrammerGenusThurston.pureBraidGen`: standard Artin pure braid generator `A_{i, j}`.
- `KnotTheory.KrammerGenusThurston.pureLastGen`, `KnotTheory.KrammerGenusThurston.pureLastHom`, `KnotTheory.KrammerGenusThurston.pureLastHomPure`: last-strand free generators and homomorphisms into `BraidGroup (n + 1)` and `pureSubgroup (n + 1)`.
- `KnotTheory.KrammerGenusThurston.pureArtinRep`, `KnotTheory.KrammerGenusThurston.pureCastSuccHom`: restricted Artin action and pure strand stabilization.
- `KnotTheory.KrammerGenusThurston.pureBraidCombingEquiv`, `KnotTheory.KrammerGenusThurston.pureForgetLastHom`: Artin combing semidirect isomorphism and Fadell–Neuwirth strand-forgetting retraction.

**Main results**

- `KnotTheory.KrammerGenusThurston.pureBraidGen_mem_pureSubgroup`, `KnotTheory.KrammerGenusThurston.castSuccHom_pureBraidGen`: purity and stabilization of `A_{i, j}`.
- `KnotTheory.KrammerGenusThurston.pureLastHom_injective`, `KnotTheory.KrammerGenusThurston.pureLastHomPure_injective`, `KnotTheory.KrammerGenusThurston.artinRep_injective`, `KnotTheory.KrammerGenusThurston.pureCastSuccHom_injective`: Fox-derivative injectivity of the last-strand kernel map, Artin's faithfulness theorem, and injectivity of pure stabilization.
- `KnotTheory.KrammerGenusThurston.pureForgetLastHom_comp_pureCastSuccHom`, `KnotTheory.KrammerGenusThurston.pureForgetLastHom_comp_pureLastHomPure`, `KnotTheory.KrammerGenusThurston.pureForgetLastHom_surjective`, `KnotTheory.KrammerGenusThurston.pureForgetLastHom_ker`, `KnotTheory.KrammerGenusThurston.pureSubgroup_eq_closure`, `KnotTheory.KrammerGenusThurston.pureBraid_fadellNeuwirth_splitExact`, `KnotTheory.KrammerGenusThurston.pureBraidGen_noncommuting_witness`: split exactness of the Fadell–Neuwirth sequence, generator closure of `pureSubgroup n`, and non-commuting witness in `pureSubgroup 3` and `pureSubgroup 4`.

**Sources**: Birman 1974, *Braids, Links, and Mapping Class Groups*


### Magnus Filtration, Bi-Orderability, and Residual Torsion-Free Nilpotence of Pure Braids

`PaperLib.KnotTheory.Braid.LawrenceKrammerBirman.PureBraidOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/LawrenceKrammerBirman/PureBraidOrder.lean) · 19 public theorems · 22 definitions · 1,294 lines

This module establishes the orderability and nilpotent residual structure of free groups and the Artin pure braid groups `pureSubgroup n` under standard Lean axioms, building on `FadellNeuwirthExact`:

1. **Magnus filtration and residual torsion-free nilpotence of free groups**: defines the Magnus dimension filtration on `MagnusUnitGroup X` and proves that every `FreeGroup X` is residually torsion-free nilpotent (`freeGroup_residually_torsionFree_nilpotent`) with trivial lower central series intersection (`freeGroup_iInf_lowerCentralSeries_eq_bot`).
2. **Magnus shortlex bi-order and coherent pure braid cone tower**: constructs the Magnus shortlex bi-positive cone `magnusShortlexCone n`, proves basis-conjugating invariance under `pureArtinRep n p`, and inductively builds the stabilized pure braid bi-positive cone tower `pureBiPositiveCone n`, deriving bi-orderability, left-orderability, local indicability, unique roots, and torsion-freeness of `pureSubgroup n`, along with non-bi-orderability of `BraidGroup m` for `3 ≤ m`.
3. **Residual torsion-free nilpotence of pure braids**: realizes the pure Artin action as unitriangular automorphisms of nilpotent quotients of `FreeGroup (Fin n)`, proving that every `pureSubgroup n` is residually torsion-free nilpotent with trivial lower central series intersection (`pureBraid_biOrderable_magnusResidNilp`, `pureBraid_lcs_witness`).

**Main declarations**

- **Free-group residual torsion-free nilpotence**: `KnotTheory.KrammerGenusThurston.freeGroup_residually_torsionFree_nilpotent`, `KnotTheory.KrammerGenusThurston.freeGroup_iInf_lowerCentralSeries_eq_bot`.
- **Magnus shortlex cone & pure braid orderability tower**: `KnotTheory.KrammerGenusThurston.magnusShortlexCone`, `KnotTheory.KrammerGenusThurston.mem_magnusShortlexCone_iff`, `KnotTheory.KrammerGenusThurston.mem_magnusShortlexCone_of`, `KnotTheory.KrammerGenusThurston.magnusShortlexCone_pureArtinRep_invariant`, `KnotTheory.KrammerGenusThurston.pureBiPositiveCone`, `KnotTheory.KrammerGenusThurston.mem_pureBiPositiveCone_zero`, `KnotTheory.KrammerGenusThurston.mem_pureBiPositiveCone_combing`, `KnotTheory.KrammerGenusThurston.mem_pureBiPositiveCone_succ`, `KnotTheory.KrammerGenusThurston.mem_pureBiPositiveCone_pureCastSuccHom`, `KnotTheory.KrammerGenusThurston.pureBraid_isBiOrderable`, `KnotTheory.KrammerGenusThurston.pureBraid_isLeftOrderable`, `KnotTheory.KrammerGenusThurston.pureBraid_isLocallyIndicable`, `KnotTheory.KrammerGenusThurston.pureBraid_hasUniqueRoots`, `KnotTheory.KrammerGenusThurston.pureBraid_isMulTorsionFree`, `KnotTheory.KrammerGenusThurston.not_isBiOrderable_braidGroup`.
- **Pure braid residual torsion-free nilpotence & witness**: `KnotTheory.KrammerGenusThurston.pureBraid_residually_torsionFree_nilpotent`, `KnotTheory.KrammerGenusThurston.pureBraid_iInf_lowerCentralSeries_eq_bot`, `KnotTheory.KrammerGenusThurston.pureBraid_biOrderable_magnusResidNilp`, `KnotTheory.KrammerGenusThurston.pureBraid_lcs_witness`.

**Literature-linked results**

- *theorem, close match* — Magnus's theorem that the lower central series of a free group has trivial intersection, proved through the embedding of the free group into non-commutative power series. (2 declarations; Magnus 1935)
- *theorem, close match* — Textbook account of the Magnus embedding and of the trivial intersection of the lower central series of a free group. (1 declaration; Magnus, Karrass & Solitar 1966)
- *theorem, close match* — Pure braid groups are bi-orderable; the key step is that the action of pure braids on the free group preserves the Magnus ordering. (2 declarations; Kim & Rolfsen 2003)
- *theorem, close match* — The full braid group on three or more strands admits no ordering invariant under multiplication on both sides. (1 declaration; Dehornoy, Dynnikov, Rolfsen & Wiest 2008)
- *theorem, close match* — Falk and Randell's theorem that the pure braid groups are residually torsion-free nilpotent, obtained from their structure as iterated almost-direct products of free groups. (2 declarations; Falk & Randell 1988)

**Sources**: [Dehornoy, Dynnikov, Rolfsen & Wiest 2008](https://doi.org/10.1090/surv/148), *Ordering Braids*; [Magnus 1935](https://doi.org/10.1007/bf01472217), *Beziehungen zwischen Gruppen und Idealen in einem speziellen Ring*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Kim & Rolfsen 2003](https://doi.org/10.4153/cjm-2003-034-2), *An ordering for groups of pure braids and fibre-type hyperplane arrangements*; [Falk & Randell 1988](https://doi.org/10.1090/conm/078/975081), *Pure braid groups and products of free groups*


### Artin Braid Representations, Algebraic Writhe, and Markov Closure Cycles

`PaperLib.KnotTheory.Braid.MarkovClosureInterop.BurauRepresentationClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/MarkovClosureInterop/BurauRepresentationClosure.lean) · 89 public theorems · 15 definitions · 915 lines

This module establishes the interoperability bridge between the Artin braid group `B_n`, its unreduced and reduced Burau matrix representations over the Laurent polynomial ring `R[T;T⁻¹]`, the algebraic writhe homomorphism `B_n → ℤ`, and the combinatorial cycle structure of closed braids under Markov equivalence. All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `KnotTheory.BraidMarkovInterop.unreducedBurauLaurentRep`: the unreduced Burau representation `B_n →* GL (Fin n) R[T;T⁻¹]` specialized at the generic Laurent unit `T`.
- `KnotTheory.BraidMarkovInterop.unreducedBurauMatrix`: the underlying `n × n` Laurent matrix of a braid under the unreduced Burau representation.
- `KnotTheory.BraidMarkovInterop.reducedBurauLaurentRep`: the reduced Burau representation `B_n →* GL (Fin (n - 1)) R[T;T⁻¹]` in the column basis of the augmentation submodule.
- `KnotTheory.BraidMarkovInterop.reducedBurauMatrix`: the underlying `(n - 1) × (n - 1)` Laurent matrix of a braid under the reduced Burau representation.
- `KnotTheory.BraidMarkovInterop.braidWrithe`: the additive algebraic writhe (exponent sum) homomorphism `B_n → ℤ`.
- `KnotTheory.BraidMarkovInterop.writheExponent`: the algebraic writhe of a `TauCeti.MarkovBraid`.
- Canonical low-strand braid models (`unknotBraid`, `stabilizedUnknotBraid`, `unlinkTwoBraid`, `hopfLinkBraid`, `negHopfLinkBraid`, `trefoilBraid`, `leftTrefoilBraid`, `figureEightBraid`).

**Main results**

- `KnotTheory.BraidMarkovInterop.unreducedBurau_farComm_eq` and `KnotTheory.BraidMarkovInterop.unreducedBurau_braidRelation_eq`: Artin far-commutativity and braid-triple relations for the unreduced Burau Laurent matrices.
- `KnotTheory.BraidMarkovInterop.reducedBurau_farComm_eq`, `KnotTheory.BraidMarkovInterop.reducedBurau_braidRelation_eq`, and `KnotTheory.BraidMarkovInterop.reducedBurau_heckeQuadratic_eq`: Artin far-commutativity, braid-triple, and quadratic Hecke relations for the reduced Burau Laurent matrices.
- `KnotTheory.BraidMarkovInterop.eval₂_unreducedBurauMatrix` and `KnotTheory.BraidMarkovInterop.eval₂_reducedBurauMatrix`: base-change and unit-specialization compatibility recovering `TauCeti.KnotTheory.burau` and `TauCeti.KnotTheory.reducedBurauCol`.
- `KnotTheory.BraidMarkovInterop.det_unreducedBurauMatrix` and `KnotTheory.BraidMarkovInterop.det_reducedBurauMatrix`: exact determinant formulas `det = (-T)^w` governed by the algebraic writhe `w`.
- `KnotTheory.BraidMarkovInterop.writheExponent_conjugation_invariant` and `KnotTheory.BraidMarkovInterop.writheExponent_stabilization_shift`: conjugation invariance and exact `±1` shift of the algebraic writhe under Markov moves.
- `KnotTheory.BraidMarkovInterop.closure_componentCount_permCycles_eq` and `KnotTheory.BraidMarkovInterop.closure_componentCount_eq_cycleType_add_fixedPoints`: exact identities equating the closure component count of a Markov braid with the cycle count of its induced symmetric-group permutation.
- `KnotTheory.BraidMarkovInterop.writheExponent_add_predStrands_parity` and `KnotTheory.BraidMarkovInterop.neg_one_pow_componentCount_skein_flip`: parity laws linking writhe, strand count, permutation sign, and skein-triple component counts.

**Sources**: Birman 1974, *Braids, Links, and Mapping Class Groups*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burau 1935](https://doi.org/10.1007/bf02940722), *Über Zopfgruppen und gleichsinnig verdrillte Verkettungen*


### Markov's Equivalence Theorem for Closed Braids

`PaperLib.KnotTheory.Braid.MarkovTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/MarkovTheorem.lean) · 8 public theorems · 1 definitions · 178 lines

Flags: 6 results depend on megatheorems

This module derives Markov's theorem for `TauCeti.MarkovBraid` (`TauCeti.MarkovBraid.markovEquiv_of_reidemeisterEquiv_closure`) from `PaperLib.MarkovEquiv.of_reidemeisterEquiv_closure` in `PaperLib.KnotTheory.Braid.AlexanderMarkov` (Markov 1936; Birman 1974, Theorem 2.3; Traczyk 1998), combines it with `PaperLib.BraidWord.reidemeisterEquiv_closure_iff_markovEquiv` and Alexander's theorem to derive the Markov equivalence characterization and link-diagram descent for Markov invariants (`TauCeti.MarkovBraid.markovEquiv_iff_reidemeisterEquiv_closure`, `KnotTheory.markovInvariantDescent`, `KnotTheory.markovInvariantDescent_eq_of_reidemeisterEquiv`, `KnotTheory.markovInvariantDescent_closure_eq`), and records three base-case and separation results:

1. `KnotTheory.one_strand_markovEquiv_of_reidemeisterEquiv`: the `1`-strand base case of Markov's theorem (immediate from `PaperLib.BraidWord.markovEquiv_of_one_strand`, without using the Reidemeister equivalence hypothesis).
2. `KnotTheory.not_reidemeisterEquiv_closure_nil_of_ne`: distinct strand counts on trivial braids have non-Reidemeister-equivalent closures.
3. `KnotTheory.markovEquiv_and_reidemeisterEquiv_closure_stabilize`: explicit positive Markov stabilization example exhibiting both Markov and Reidemeister equivalence.

**Main declarations**

- `TauCeti.MarkovBraid.markovEquiv_of_reidemeisterEquiv_closure`: Markov's theorem for `TauCeti.MarkovBraid`, derived from `PaperLib.MarkovEquiv.of_reidemeisterEquiv_closure`.
- `TauCeti.MarkovBraid.markovEquiv_iff_reidemeisterEquiv_closure`: Markov equivalence iff Reidemeister equivalence of closures.
- `KnotTheory.markovInvariantDescent`, `KnotTheory.markovInvariantDescent_eq_of_reidemeisterEquiv`, `KnotTheory.markovInvariantDescent_closure_eq`: canonical descent of Markov invariants to nonempty planar oriented PD-codes via Alexander's theorem.
- `KnotTheory.not_reidemeisterEquiv_closure_nil_of_ne`: strand-count separation for trivial braids.

**Literature-linked results**

- *theorem, close match* — Markov's theorem: two braids have equivalent closures iff they are related by conjugations and stabilizations; closures are oriented PD-codes up to Reidemeister equivalence here. (3 declarations; Birman 1974)
- *theorem, close match* — Traczyk's diagrammatic proof of the hard direction of Markov's theorem, cited by the Lean statement. (1 declaration; Traczyk 1998)
- *theorem, close match* — A function on braids that is invariant under the Markov moves (a Markov function) induces an isotopy invariant of oriented links; here a Reidemeister invariant of nonempty planar PD-codes. (1 declaration; Kassel & Turaev 2008)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Traczyk 1998](https://doi.org/10.4064/-42-1-409-419), *A new proof of Markov's braid theorem*


### Connectivity Reduction for Planar Oriented PD-Codes

`PaperLib.KnotTheory.Braid.PlanarConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/PlanarConnectivity.lean) · 4 public theorems · 0 definitions · 204 lines

This module proves that every planar oriented planar-diagram (PD) code with at least one crossing is Reidemeister equivalent to a connected planar oriented PD-code having no crossing-free circle components, and derives the full dichotomy (0-crossing unlink versus connected crossing-rich diagram) for nonempty planar oriented PD-codes under standard Lean axioms.

**Main results**

- `PaperLib.OrientedPDCode.adjoinCircle_isPlanar_iff`: adjoining a crossing-free oriented circle preserves planarity of the underlying PD-code.
- `PaperLib.OrientedPDCode.exists_crossinglessComponentCount_eq_zero_of_pos`: any planar oriented PD-code with at least one crossing is Reidemeister equivalent to a planar oriented PD-code with at least one crossing and no crossing-free circle components.
- `PaperLib.OrientedPDCode.exists_connected_of_pos`: any planar oriented PD-code with at least one crossing is Reidemeister equivalent to a connected planar oriented PD-code with the same number of crossing-free circle components.
- `PaperLib.OrientedPDCode.exists_connected_planar_reidemeisterEquiv`: every nonempty planar oriented PD-code is Reidemeister equivalent either to a nonempty 0-crossing diagram or to a connected planar oriented PD-code with no crossing-free circle components.

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; Birman 1974, *Braids, Links, and Mapping Class Groups*


### Dehornoy `σᵢ`-Positive Cone, Larue Acyclicity, Braid Orderability, and Group-Ring Domains

`PaperLib.KnotTheory.Braid.ReducedBurauDehornoyOrd.DehornoyPositiveCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/ReducedBurauDehornoyOrd/DehornoyPositiveCone.lean) · 26 public theorems · 12 definitions · 1,351 lines

This module develops the Dehornoy order and group-ring domain theory for Artin braid groups `TauCeti.BraidGroup n` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **`σᵢ`-positive Dehornoy cone and Larue acyclicity**: We define `IsSigmaPositiveAt`, `IsSigmaPositiveWord`, and `dehornoyPositiveCone n`, prove multiplicative closure and elementary generator membership, and prove Larue's acyclicity theorem `(1 : TauCeti.BraidGroup n) ∉ dehornoyPositiveCone n` for all `n` via `artinRep`.
2. **Group-ring domain transfer**: We prove `noZeroDivisors_monoidAlgebra_of_hom_isBiOrderable` and `noZeroDivisors_monoidAlgebra_of_isBiOrderable`.
3. **Three-strand orderability, torsion-freeness, and zero-divisor-freeness**: Constructing the abelianization `coprodZMod23Ab` and the explicit Reidemeister–Schreier isomorphism `kerCoprodZMod23AbEquivFreeGroup : coprodZMod23Ab.ker ≃* FreeGroup (Fin 2)`, we deduce bi-orderability of `ker (exponentSum : BraidGroup 3 →* Multiplicative ℤ)`, left-orderability and non-bi-orderability of `BraidGroup 3`, torsion-freeness, and `NoZeroDivisors` for `R[BraidGroup 3]` and `R[pureSubgroup 3]`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSigmaPositiveAt`, `isSigmaPositiveAt_def`, `isSigmaPositiveAt_iff`, `IsSigmaPositiveWord`, `isSigmaPositiveWord_def`, `isSigmaPositiveWord_iff`, `not_isSigmaPositiveAt_nil`, `not_isSigmaPositiveWord_nil`, `dehornoyPositiveCone`, `dehornoyPositiveCone_def`, `mem_dehornoyPositiveCone_iff`, `sigma_mem_dehornoyPositiveCone`, `isSigmaPositiveAt_singleton_witness`, `dehornoyPositiveCone_eq_empty_of_le_one`, `isSigmaPositiveWord_append`, `dehornoyPositiveCone_mul_mem`, `one_notMem_dehornoyPositiveCone`, `noZeroDivisors_monoidAlgebra_of_hom_isBiOrderable`, `noZeroDivisors_monoidAlgebra_of_isBiOrderable`, `coprodZMod23Ab`, `coprodZMod23Ab_def`, `coprodZMod23Ab_inl`, `coprodZMod23Ab_inr`, `kerCoprodZMod23AbEquivFreeGroup`, `isBiOrderable_ker_exponentSum_three`, `isLeftOrderable_braidGroup_three`, `not_isBiOrderable_braidGroup_three`, `pow_eq_one_of_braidGroup_three`, `noZeroDivisors_monoidAlgebra_braidGroup_three`, `noZeroDivisors_monoidAlgebra_pureSubgroup_three`, `sigmaPositiveBraid_exponentSum_torsionFree`

**Literature-linked results**

- *theorem, close match* — A σ-positive braid word never represents the trivial braid; Larue proves this through Artin's action of braids on the free group, as the Lean proof does. (1 declaration; Larue 1994)
- *theorem, close match* — Property A (acyclicity): a braid represented by a σ-positive word is non-trivial. (1 declaration; Dehornoy, Dynnikov, Rolfsen & Wiest 2008)
- *theorem, narrower than source* — Dehornoy proves that every braid group Bₙ is left-orderable; Lean proves the case n = 3. (1 declaration; Dehornoy 1994)
- *theorem, narrower than source* — The full braid groups on three or more strands are not bi-orderable; Lean proves the case n = 3. (1 declaration; Dehornoy, Dynnikov, Rolfsen & Wiest 2008)
- *theorem, narrower than source* — Rolfsen and Zhu show that the group ring of every braid group Bₙ has no zero divisors; Lean proves the case n = 3 over any coefficient ring without zero divisors. (1 declaration; Rolfsen & Zhu 1998)

**Sources**: [Dehornoy, Dynnikov, Rolfsen & Wiest 2008](https://doi.org/10.1090/surv/148), *Ordering Braids*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Dehornoy 1994](https://doi.org/10.1090/s0002-9947-1994-1214782-4), *Braid groups and left distributive operations*; [Larue 1994](https://doi.org/10.1007/bf01188182), *On braid words and irreflexivity*; [Rolfsen & Zhu 1998](https://doi.org/10.1142/s0218216598000425), *Braids, orderings and zero divisors*


### Reduced Burau Representation, Squier's Hermitian Form, and Three-Strand Faithfulness

`PaperLib.KnotTheory.Braid.ReducedBurauDehornoyOrd.ReducedBurauFaithfulness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/ReducedBurauDehornoyOrd/ReducedBurauFaithfulness.lean) · 49 public theorems · 10 definitions · 795 lines

This module develops the reduced Burau representation `TauCeti.KnotTheory.reducedBurauCol` on the Artin braid groups `TauCeti.BraidGroup n`:

1. **Laurent Squier Hermitian invariance and reduced Burau determinants**: defines the Laurent invert-conjugate transpose `laurentInvertConjTranspose` on matrices over `R[T;T⁻¹]`, proves Squier's sesquilinear and Hermitian unitarity identities over `R[T;T⁻¹]` and over any star commutative ring `R` at unit roots of unity, computes the cyclotomic determinant of `hermitianSquierMatrix`, and ties `reducedBurauDet` to `ArtinGroup.exponentSum`.
2. **Three-strand faithfulness via `PSL(2, ℤ)` and Alexander closure**: evaluates `reducedBurauCol 3` on `halfTwist3` and `fullTwist3`, constructs `braid3ToPSL2Z` and the canonical isomorphism `quotientFullTwist3EquivPSL2Z : BraidGroup 3 ⧸ ⟨fullTwist3⟩ ≃* PSL(2, ℤ)`, identifies `ker (reducedBurauCol 3 (-1 : ℤˣ)) = Subgroup.zpowers (fullTwist3 ^ 2)`, deduces injectivity of `reducedBurauCol 3 (LaurentPolynomial.genericUnit ℤ)`, and links `det_reducedBurauCol_sub_one` with `normalizedBurauAlexander`.

**Main definitions**

- In `PaperLib.KnotTheory.Braid.ReducedBurau`:
- `laurentInvertConjTranspose`, `reducedBurauDet`
- `halfTwist3`, `fullTwist3`, `braid3ToPSL2Z`, `quotientFullTwist3EquivPSL2Z`, `reducedBurauColThreeNegOneToSL2Z`

**Main results**

- In `PaperLib.KnotTheory.Braid.ReducedBurau`:
- `det_hermitianSquierMatrix`, `reducedBurauCol_laurentInvertTranspose_mul_squierMatrix_mul`, `reducedBurauCol_laurentInvertTranspose_mul_hermitianSquierMatrix_mul`
- `reducedBurauDet_eq_neg_pow_exponentSum`, `reducedBurauMatrix_squierHermitian_unitary`, `reducedBurauMatrix_squierHermitian_unitary_complex`
- `braid3ToPSL2Z_ker`, `ker_reducedBurauCol_three_neg_one`, `reducedBurauCol_three_genericUnit_injective`
- `det_reducedBurauCol_sub_one_eq_normalizedBurauAlexander`, `reducedBurau_threeStrand_faithful_det`

**Literature-linked results**

- *theorem, close match* — Squier's theorem: the reduced Burau representation preserves an explicit Hermitian form with respect to t ↦ t⁻¹, hence is unitary when the parameter lies on the unit circle. (3 declarations; Squier 1984)
- *theorem, close match* — The Burau representation of the three-strand braid group B₃ over ℤ[t, t⁻¹] is faithful. (1 declaration; Birman 1974)
- *theorem, close match* — Faithfulness of the Burau representation of B₃, deduced from the kernel ⟨Δ⁴⟩ of its specialization B₃ → SL₂(ℤ) at t = −1. (2 declarations; Kassel & Turaev 2008)
- *theorem, close match* — Presentation of the modular group PSL₂(ℤ) by the braid relation, identifying it with B₃ modulo its centre ⟨Δ²⟩. (2 declarations; Kassel & Turaev 2008)
- *theorem, close match* — Magnus–Peluso: the Burau representation of B₃ is faithful. (1 declaration; Magnus & Peluso 1969)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Squier 1984](https://doi.org/10.1090/s0002-9939-1984-0727232-8), *The Burau representation is unitary*; [Magnus & Peluso 1969](https://doi.org/10.1002/cpa.3160220508), *On a theorem of V. I. Arnol'd*


### Writhe Parity, Balanced Ribbon Equivalence, and Seifert-Framed Classification

`PaperLib.KnotTheory.Braid.RibbonFramed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/RibbonFramed.lean) · 97 public theorems · 13 definitions · 842 lines

This module develops crossing writhe, strand count, and Bennequin's algebraic self-linking number on Artin braids and Markov braids, proves the permutation-sign and writhe–strand–component parity laws, introduces balanced double-stabilization ribbon moves and ribbon equivalence together with the invariance of unnormalized Jimbo and Temperley–Lieb quantum traces, and establishes Seifert-framed multiset and total-framing invariants along with the complete classification of Seifert-framed Markov equivalence classes over knot presentations.

**Main declarations**

- `PaperLib.BraidGroup.writhe`: algebraic crossing writhe (exponent sum) on `BraidGroup n`, with `BraidGroup.writhe_def`, `BraidGroup.writhe_one`, `BraidGroup.writhe_mul`, `BraidGroup.writhe_inv`, `BraidGroup.writhe_pow`, `BraidGroup.writhe_zpow`, `BraidGroup.writhe_sigma`, `BraidGroup.writhe_strandIncl`, `BraidGroup.writhe_castAdd`, `BraidGroup.writhe_natAdd`, `BraidGroup.writhe_mirror`, `BraidGroup.writhe_reverse`, and `BraidGroup.sign_permHom`.
- `PaperLib.MarkovBraid.strands`, `PaperLib.MarkovBraid.writhe`, `PaperLib.MarkovBraid.selfLinking`: strand count $s(\beta) = n + 1$, crossing writhe $w(\beta)$, and Bennequin self-linking number $\mathrm{sl}(\beta) = w(\beta) - s(\beta)$ on `MarkovBraid`, with conjugation, stabilization, mirror, reversal, and parity laws (`MarkovBraid.neg_one_zpow_writhe`, `MarkovBraid.even_writhe_iff`, `MarkovBraid.two_dvd_writhe_iff`, `MarkovBraid.even_selfLinking_add_componentCount`, `MarkovBraid.two_dvd_selfLinking_add_componentCount`, `MarkovBraid.IsKnot.odd_selfLinking`, `MarkovBraid.IsKnot.even_writhe_iff_odd_strands`, `MarkovBraid.IsKnot.odd_writhe_of_even_strands`, `MarkovBraid.IsKnot.writhe_ne_zero_of_even_strands`, `MarkovEquiv.strands_modEq_two_of_writhe_eq`, `MarkovEquiv.even_strands_iff_of_writhe_eq`).
- `PaperLib.IsRibbonMove`, `PaperLib.RibbonEquiv`, `PaperLib.MarkovBraid.rawJonesTrace`: elementary balanced ribbon moves, balanced ribbon equivalence, and the unnormalized Temperley–Lieb Jones trace, with ribbon invariance of writhe, strand and self-linking parity, Turaev's unnormalized Jimbo weighted trace (`IsRibbonMove.jimboWeightedTrace_eq`, `RibbonEquiv.jimboWeightedTrace_eq`), and `MarkovBraid.rawJonesTrace` (`IsRibbonMove.rawJonesTrace_eq`, `RibbonEquiv.rawJonesTrace_eq`), plus nontriviality and strictness witnesses (`ribbonEquiv_stabilizePosNeg_unknot`, `markovEquiv_double_pos_stabilize_unknot`, `not_ribbonEquiv_double_pos_stabilize_unknot`).
- `PaperLib.FramedMarkovBraid.framingMultiset`, `PaperLib.FramedMarkovBraid.totalFraming`, `PaperLib.FramedMarkovBraid.twistInvariant`: Seifert-framed component coefficient multiset, total framing, and framing-twisted invariants, their invariance under `FramedMarkovEquiv` (`FramedMarkovEquiv.framingMultiset_eq`, `FramedMarkovEquiv.totalFraming_eq`, `FramedMarkovEquiv.twistInvariant_eq`), the complete classification of framed knot presentations (`FramedMarkovBraid.framedMarkovEquiv_iff_of_isKnot`), and the two-component unlink counterexample (`FramedMarkovBraid.twoUnlinkSignedFraming`, `FramedMarkovBraid.twoUnlinkZeroFraming`, `FramedMarkovBraid.not_framedMarkovEquiv_twoUnlinkSignedFraming`).

**Literature-linked results**

- *theorem, exact match* — Parity law sl(beta) + c(beta) == 0 (mod 2) (odd self-linking number for every closed-braid knot). (2 declarations; Bennequin 1983)
- *theorem, close match* — Ribbon-equivalence invariance of unnormalized Jimbo and Temperley–Lieb quantum traces and classification of Seifert-framed knot braids. (3 declarations; Reshetikhin & Turaev 1990)

**Sources**: [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*; [Reshetikhin & Turaev 1990](https://doi.org/10.1007/bf02096491), *Ribbon graphs and their invariants derived from quantum groups*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*


### The Seifert region tree of a planar oriented link diagram

`PaperLib.KnotTheory.Braid.SeifertRegionTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/SeifertRegionTree.lean) · 28 public theorems · 8 definitions · 720 lines

Smoothing every crossing of an oriented link diagram to respect strand orientations produces a disjoint union of oriented Seifert circles. For an oriented PD-code `D : TauCeti.OrientedPDCode n`, the complementary surface decomposition is encoded by the **Seifert permutation triple** `PaperLib.OrientedPDCode.seifertPermTriple` on `Fin (4 * n)` with `σ0 = D.facePerm`, `σ1 = D.statePerm D.seifertState`, and `σinf = D.seifertCornerSwap`, where `D.seifertCornerSwap = D.crossingRotation⁻¹ * D.smoothingTurn (D.smoothingChoice D.seifertState)`. Its monodromy orbits are the **Seifert regions** `PaperLib.OrientedPDCode.SeifertRegion`.

**Main definitions**

- `PaperLib.OrientedPDCode.seifertCornerSwap`: involution fixing Seifert corners and swapping opposite non-Seifert corners at each crossing.
- `PaperLib.OrientedPDCode.seifertPermTriple`: the Seifert permutation triple.
- `PaperLib.OrientedPDCode.SeifertRegion`, `PaperLib.OrientedPDCode.seifertRegion`: monodromy orbits of `seifertPermTriple` and their quotient map.
- `PaperLib.OrientedPDCode.seifertLeftRegion`, `PaperLib.OrientedPDCode.seifertRightRegion`: left and right Seifert regions of each crossing-bearing Seifert circle.

**Main results**

- `PaperLib.OrientedPDCode.orbitCount_seifertCornerSwap`: `orbitCount D.seifertCornerSwap = 3 * n`.
- `PaperLib.OrientedPDCode.eulerChar_seifertPermTriple_of_connected_planar`: for connected planar `D`, `D.seifertPermTriple.eulerChar = 2 * card (CrossingCircle) + 2`.
- `PaperLib.OrientedPDCode.seifertRegion_connected`, `PaperLib.OrientedPDCode.card_seifertRegion_eq`, `PaperLib.OrientedPDCode.eulerChar_restrictToOrbit_seifertPermTriple_eq_two`: tree structure and genus-zero property of Seifert regions.
- `PaperLib.OrientedPDCode.exists_same_face_of_seifertRightRegion_eq` and `PaperLib.OrientedPDCode.exists_same_face_of_seifertLeftRegion_eq`: face-level fork existence.

**Literature-linked results**

- *theorem, close match* — Existence of a face of the diagram meeting two distinct Seifert circles that border a common Seifert region from the same side: the position at which Vogel's algorithm performs its Reidemeister-II move. (2 declarations; Vogel 1990)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Vogel 1990](https://doi.org/10.1007/bf02566597), *Representation of links by braids: a new algorithm*


### Birman's Three-Strand Jones–Burau Trace Formula and Fox's Trapezoidal Conjecture

`PaperLib.KnotTheory.Braid.ThreeStrandJones` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/ThreeStrandJones.lean) · 6 public theorems · 3 definitions · 844 lines

Flags: states conjecture(s)

This module establishes:

1. **Birman's 1985 three-strand Jones–Burau trace formula**: on three strands ($n = 3$), the writhe-normalized Temperley–Lieb Markov trace `TauCeti.MarkovBraid.jonesTrace ⟨2, b⟩ a` and the closed-braid Jones polynomial `TauCeti.MarkovBraid.jonesPolynomial ⟨2, b⟩` are expressed explicitly in terms of the trace of the $2 \times 2$ reduced Burau representation `TauCeti.KnotTheory.reducedBurauCol 3`. When the exponent sum $w(b) = 2k$ is even (in particular for zero-writhe 3-braids), compressing the Jones polynomial into integral powers of $t = T^2$ via `TauCeti.halfExponentCompress` yields $$V(\langle 2, b \rangle)\big|_{T^2 = t} = t^k \bigl(t + t^{-1} + \mathrm{tr}(\overline{\beta}_3(t)(b))\bigr).$$
2. **Fox's trapezoidal conjecture** (`PaperLib.KnotTheory.FoxTrapezoidalConjecture`): the canonical open-conjecture predicate (Fox, 1962) asserting that for every planar alternating knot diagram $D$, the alternating-sign coefficients of the Conway-normalized Alexander polynomial $\Delta_D(t) = \pm \sum_{i=0}^{2n} \alpha_i (-t)^i$ form a trapezoidal sequence (`IsTrapezoidalFin`).

**Main declarations**

- `PaperLib.MarkovBraid.jonesTrace_threeStrand_eq`: writhe-normalized Temperley–Lieb Markov trace on 3-braids in terms of `TauCeti.KnotTheory.reducedBurauCol 3`.
- `PaperLib.MarkovBraid.eval₂_jonesPolynomial_threeStrand_eq`: evaluation of `TauCeti.MarkovBraid.jonesPolynomial ⟨2, b⟩` at any unit $u \in R^\times$ via `reducedBurauCol 3 (u ^ 2)`.
- `PaperLib.MarkovBraid.eval₂_halfExponentCompress_jonesPolynomial_threeStrand_of_exponentSum_eq`: even-writhe specialization of `halfExponentCompress (jonesPolynomial ⟨2, b⟩)` at any unit $t \in R^\times$ via `reducedBurauCol 3 t`.
- `PaperLib.KnotTheory.FoxTrapezoidalConjecture`, `PaperLib.KnotTheory.foxTrapezoidalConjecture_def`, `PaperLib.KnotTheory.foxTrapezoidalConjecture_iff`, `PaperLib.KnotTheory.FoxTrapezoidalConjecture.isUnimodalFin`: canonical open-conjecture `Prop` predicate and unimodality corollary.

**Literature-linked results**

- *theorem, exact match* — Birman's 1985 three-strand Jones–Burau trace formula expressing the Jones polynomial and Temperley–Lieb Markov trace of a closed 3-braid via the trace of the 2 x 2 reduced Burau representation. (3 declarations; Birman 1985)
- *conjecture, exact match* — Fox's trapezoidal conjecture asserting that the alternating-sign coefficients of the normalized Alexander polynomial of every alternating knot form a trapezoidal (hence unimodal) sequence. (2 declarations; Fox 1962)

**Sources**: [Birman 1985](https://doi.org/10.1007/bf01389053), *On the Jones polynomial of closed 3-braids*; [Fox 1962](https://zbmath.org/?q=an%3A1246.57011), *Some problems in knot theory*; [Jones 1985](https://doi.org/10.1090/s0273-0979-1985-15304-2), *A polynomial invariant for knots via von Neumann algebras*; Birman 1974, *Braids, Links, and Mapping Class Groups*


### Vogel's Move on Planar Oriented Link Diagrams

`PaperLib.KnotTheory.Braid.VogelMove` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/VogelMove.lean) · 5 public theorems · 9 definitions · 1,048 lines

This module connects the combinatorial tree surgery of `PaperLib.KnotTheory.Braid.DirectedTreeSurgery` with the Seifert region tree of `PaperLib.KnotTheory.Braid.SeifertRegionTree` to establish Vogel's defect-decreasing Reidemeister-2 clasp move on connected planar oriented PD-codes.

**Main definitions**

- `PaperLib.OrientedPDCode.seifertRegionTree`: packages the Seifert regions and crossing-bearing Seifert circles of a connected planar oriented PD-code into a `PaperLib.KnotTheory.Braid.FiniteDirectedTree`.
- `PaperLib.OrientedPDCode.seifertDefectCount`: Vogel's defect count (number of ordered incoherent pairs of crossing-bearing Seifert circles) for a connected planar oriented PD-code.

**Main results**

- `PaperLib.OrientedPDCode.exists_directedPath_of_seifertDefectCount_eq_zero`: a connected planar oriented PD-code with zero Seifert defect count has a directed-path Seifert region tree.
- `PaperLib.OrientedPDCode.exists_vogelMove`: any connected planar oriented PD-code with positive Seifert defect count admits a Reidemeister-equivalent connected planar oriented PD-code with two more crossings, the same crossing-free component count, and strictly smaller Seifert defect count.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Vogel's move: while incoherent pairs of Seifert circles exist, a Reidemeister-II move between two Seifert circles facing a common region gives an equivalent diagram with two more crossings and fewer incoherent pairs. (1 declaration; Vogel 1990)
- *theorem, close match* — When no incoherent pair remains, the Seifert circles are coherently nested, i.e. the Seifert region tree is a directed path. (1 declaration; Vogel 1990)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Vogel 1990](https://doi.org/10.1007/bf02566597), *Representation of links by braids: a new algorithm*


### The Wada Matrix Representation of the Braid Group

`PaperLib.KnotTheory.Braid.Wada.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/Wada/Basic.lean) · 62 public theorems · 8 definitions · 683 lines

Wada's representation of the braid group `TauCeti.BraidGroup n` arises from Wada's faithful action on the free group `F_n` by taking Fox Jacobian matrices and applying the alternating abelianization homomorphism `x_k ↦ t` (for `k` even, 0-based) and `x_k ↦ t⁻¹` (for `k` odd, 0-based). This module constructs the resulting `n × n` matrix representation `PaperLib.KnotTheory.wada` over an arbitrary ring `R` and unit `t : Rˣ`, specializing to Laurent polynomials `ℤ[T;T⁻¹]` at `t = T`.

**Main declarations**

- **Rank-one vectors and elementary matrices**: `PaperLib.KnotTheory.wadaGenParam`, `PaperLib.KnotTheory.wadaCol`, `PaperLib.KnotTheory.wadaRow`, `PaperLib.KnotTheory.wadaMatrix`, `PaperLib.KnotTheory.wadaRow_dotProduct_wadaCol_self`, `PaperLib.KnotTheory.wadaRow_dotProduct_wadaCol_of_succ`, `PaperLib.KnotTheory.wadaRow_dotProduct_wadaCol_of_succ_rev`, `PaperLib.KnotTheory.wadaRow_dotProduct_wadaCol_of_not_adjacent`, `PaperLib.KnotTheory.wadaMatrix_ne_one`, `PaperLib.KnotTheory.wadaMatrix_mul_comm`, `PaperLib.KnotTheory.wadaMatrix_braid`, `PaperLib.KnotTheory.det_wadaMatrix`, `PaperLib.KnotTheory.wadaMatrix_sub_one_sq`.
- **The Wada representation**: `PaperLib.KnotTheory.wadaGL`, `PaperLib.KnotTheory.inv_wadaMatrix`, `PaperLib.KnotTheory.wada`, `PaperLib.KnotTheory.wada_sigma`, `PaperLib.KnotTheory.det_wada`, `PaperLib.KnotTheory.map_wada`, `PaperLib.KnotTheory.map_coe_wada`, `PaperLib.KnotTheory.coe_wada_two_sigma_zpow`.
- **Invariant alternating vectors and strand inclusion**: `PaperLib.KnotTheory.wadaAltCol`, `PaperLib.KnotTheory.wadaAltRow`, `PaperLib.KnotTheory.wadaMatrix_mulVec_alt`, `PaperLib.KnotTheory.vecMul_wadaMatrix_alt`, `PaperLib.KnotTheory.wada_mulVec_alt`, `PaperLib.KnotTheory.vecMul_wada_alt`, `PaperLib.KnotTheory.wada_sub_one_mulVec_alt`, `PaperLib.KnotTheory.alt_vecMul_wada_sub_one`, `PaperLib.KnotTheory.det_wada_sub_one`, `PaperLib.KnotTheory.isUnit_wadaAltCol`, `PaperLib.KnotTheory.isUnit_wadaAltRow`, `PaperLib.KnotTheory.col_wada_strandIncl_last`, `PaperLib.KnotTheory.submatrix_wada_strandIncl`.

**Literature-linked results**

- *theorem, close match* — Artin far-commutativity and braid relations, nilpotence (W(sigma_i) - I)^2 = 0, and determinant det(W(sigma_i)) = t^2 for Wada generator matrices. (4 declarations; Wada 1992; Shpilrain 2024)
- *theorem, close match* — Alternating invariant left covector and right column vector in ker(W(beta) - I), generalizing the fixed vectors of the unreduced Burau representation. (6 declarations; Sakuma 1991; Shpilrain 2024)
- *theorem, exact match* — Vanishing of det(W(beta) - I) = 0 for all braids on n + 1 strands, following from existence of the invariant alternating fixed vector wadaAltCol. (2 declarations; Sakuma 1991; Shpilrain 2024; Burau 1935)

**Sources**: [Wada 1992](https://doi.org/10.1016/0040-9383(92)90029-h), *Group invariants of links*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Shpilrain 2024](https://doi.org/10.1007/s10469-025-09800-6), *Knot Invariants from Representations of Braids by Automorphisms of a Free Group*; [Sakuma 1991](https://doi.org/10.3792/pjaa.67.176), *A note on Wada's group invariants of links*; [Burau 1935](https://doi.org/10.1007/bf02940722), *Über Zopfgruppen und gleichsinnig verdrillte Verkettungen*


### Elementary Ideals of Square Matrices and Canonical Normalization over $\mathbb{Z}[T; T^{-1}]$

`PaperLib.KnotTheory.Braid.Wada.ElementaryIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/Wada/ElementaryIdeal.lean) · 42 public theorems · 3 definitions · 691 lines

Flags: 2 formalization caveats

This module develops the elementary ideals $E_k(M)$ of square matrices over arbitrary commutative rings and canonical normalization of integral Laurent polynomials in $\mathbb{Z}[T; T^{-1}]$:

1. **Matrix elementary ideals (`PaperLib.Matrix.elementaryIdeal`)**: for $M \in M_n(R)$ and $k \in \mathbb{Z}$, $E_k(M) = \bot$ for $k < 0$ and $(n - k) \times (n - k)$ minors of $\mathrm{range}(M)$ (`Submodule.minorsIdeal`) for $k \ge 0$, with boundary evaluations, submatrix determinant generators, monotonicity, ring-homomorphism functoriality, $GL_n(R)$-equivalence and transpose invariance, stabilization/triangular augmentation invariance, principal integer generators over $\mathbb{Z}[T; T^{-1}]$, and concrete diagonal benchmarks.
2. **Canonical normalization over $\mathbb{Z}[T; T^{-1}]$ (`PaperLib.LaurentPolynomial.IsNormalized`, `PaperLib.LaurentPolynomial.canonicalNormalize`)**: characterizes normalized Laurent polynomials (nonzero, no negative exponents, nonzero constant term, positive leading coefficient) and proves existence and uniqueness of normalized associates.

**Main declarations**

- `PaperLib.Matrix.elementaryIdeal`, `PaperLib.Matrix.elementaryIdeal_def`, `PaperLib.Matrix.elementaryIdeal_of_neg`, `PaperLib.Matrix.elementaryIdeal_natCast`, `PaperLib.Matrix.elementaryIdeal_of_le`, `PaperLib.Matrix.elementaryIdeal_zero_eq_span_det`, `PaperLib.Matrix.elementaryIdeal_eq_span_det_submatrix`, `PaperLib.Matrix.elementaryIdeal_monotone`, `PaperLib.Matrix.map_elementaryIdeal`, `PaperLib.Matrix.elementaryIdeal_units_mul`, `PaperLib.Matrix.elementaryIdeal_mul_units`, `PaperLib.Matrix.elementaryIdeal_conj`, `PaperLib.Matrix.elementaryIdeal_transpose`, `PaperLib.Matrix.elementaryIdeal_fromBlocks_one`, `PaperLib.Matrix.elementaryIdeal_eq_of_lastRow_single`, `PaperLib.Matrix.elementaryIdeal_eq_of_lastCol_single`, `PaperLib.Matrix.elementaryIdeal_diagonal`, `PaperLib.Matrix.elementaryIdeal_int_eq_span_natCast`, `PaperLib.Matrix.elementaryIdeal_map_intCast_laurent_eq_span_natCast`, `PaperLib.Matrix.elementaryIdeal_diag_two_three`, `PaperLib.Matrix.elementaryIdeal_diag_two_four`
- `PaperLib.LaurentPolynomial.IsNormalized`, `PaperLib.LaurentPolynomial.isNormalized_def`, `PaperLib.LaurentPolynomial.isNormalized_iff`, `PaperLib.LaurentPolynomial.canonicalNormalize`, `PaperLib.LaurentPolynomial.canonicalNormalize_def`, `PaperLib.LaurentPolynomial.canonicalNormalize_zero`, `PaperLib.LaurentPolynomial.isNormalized_canonicalNormalize`, `PaperLib.LaurentPolynomial.associated_canonicalNormalize`, `PaperLib.LaurentPolynomial.ideal_span_canonicalNormalize`, `PaperLib.LaurentPolynomial.eq_of_isNormalized_of_associated`, `PaperLib.LaurentPolynomial.canonicalNormalize_eq_of_associated`, `PaperLib.LaurentPolynomial.canonicalNormalize_eq_self_of_isNormalized`, `PaperLib.LaurentPolynomial.canonicalNormalize_natCast`, `PaperLib.LaurentPolynomial.canonicalNormalize_intCast`, `PaperLib.LaurentPolynomial.canonicalNormalize_T_neg_two_sub_one_sub_T_one`

**Literature-linked results**

- *theorem, exact match* — Core invariances of elementary ideals: monotonicity, determinant minor spans, base-change functoriality, GL-equivalence and conjugation invariance, transpose invariance, Tietze/block-stabilization invariance, and diagonal ideal witnesses. (14 declarations; Crowell & Fox 1977; Fitting 1936; Northcott 1976)

**Sources**: [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [Fitting 1936](https://openalex.org/W2297449762), *Die Determinantenideale eines Moduls.*; [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Wada's Free-Group Representation and Alternating-Cyclic Fox Jacobian

`PaperLib.KnotTheory.Braid.Wada.FreeGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/Wada/FreeGroup.lean) · 58 public theorems · 9 definitions · 718 lines

Masaaki Wada's free-group representation `PaperLib.BraidGroup.wadaRep : BraidGroup n →* MulAut (FreeGroup (Fin n))` of the Artin braid group, its alternating cyclic specialization `PaperLib.KnotTheory.altCyclicGroupHom` and `PaperLib.KnotTheory.altCyclicRingHom`, and the contravariant Wada–Fox Jacobian `PaperLib.KnotTheory.wadaFoxJacobian` over any associative unital ring `R`.

**Main declarations**

- `PaperLib.BraidGroup.wadaGen`, `PaperLib.BraidGroup.wadaInvGen`, `PaperLib.BraidGroup.wadaAut`, `PaperLib.BraidGroup.wadaAut_comm`, `PaperLib.BraidGroup.wadaAut_braid`, `PaperLib.BraidGroup.wadaRep`: elementary Wada generator maps, automorphisms of `FreeGroup (Fin n)`, distant commutation and braid relations, and `wadaRep n`.
- `PaperLib.BraidGroup.wadaRep_two_sigma_zero_ne_one`, `PaperLib.BraidGroup.wadaRep_three_not_commute`, `PaperLib.BraidGroup.wadaRep_castSuccHom_map_castSucc`, `PaperLib.BraidGroup.wadaRep_castSuccHom_of_last`: nontriviality, non-commutativity, and strand-inclusion equivariance for `wadaRep`.
- `PaperLib.KnotTheory.altCyclicParam`, `PaperLib.KnotTheory.altCyclicGroupHom`, `PaperLib.KnotTheory.altCyclicRingHom`, `PaperLib.KnotTheory.altCyclicGroupHom_wadaRep`, `PaperLib.KnotTheory.altCyclicRingHom_mapDomain_wadaRep`: alternating cyclic specialization and invariance under `wadaRep`.
- `PaperLib.KnotTheory.wadaFoxJacobian`, `PaperLib.KnotTheory.wadaFoxJacobian_one`, `PaperLib.KnotTheory.wadaFoxJacobian_mul`, `PaperLib.KnotTheory.endFoxJacobian_wadaAut_apply`, `PaperLib.KnotTheory.wadaFoxJacobian_sigma_apply`, `PaperLib.KnotTheory.wadaFoxJacobian_inv_sigma_apply`, `PaperLib.KnotTheory.map_wadaFoxJacobian`, `PaperLib.KnotTheory.wadaFoxJacobian_two_sigma_zero_ne_one`: the Wada–Fox Jacobian, contravariant multiplicativity, explicit crossing matrices, scalar base change, and nontriviality.

**Literature-linked results**

- *theorem, close match* — Unspecialized Fox free-differential Jacobian of Wada's generator automorphism in Z[FreeGroup (Fin n)]. (1 declaration; Fox 1953; Wada 1992; Shpilrain 2024)

**Sources**: [Wada 1992](https://doi.org/10.1016/0040-9383(92)90029-h), *Group invariants of links*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Shpilrain 2024](https://doi.org/10.1007/s10469-025-09800-6), *Knot Invariants from Representations of Braids by Automorphisms of a Free Group*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Sakuma 1991](https://doi.org/10.3792/pjaa.67.176), *A note on Wada's group invariants of links*


### Markov Invariance of Wada Elementary Ideals and the Normalized Wada Polynomial

`PaperLib.KnotTheory.Braid.Wada.Invariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Braid/Wada/Invariant.lean) · 29 public theorems · 10 definitions · 1,147 lines

Flags: states conjecture(s)

This module connects Wada's free-group Fox Jacobian (`PaperLib.KnotTheory.wadaFoxJacobian`) with Wada's matrix representation (`PaperLib.KnotTheory.wada`), defines the Wada elementary ideals `PaperLib.MarkovBraid.wadaElementaryIdeal` and the normalized Wada polynomial `PaperLib.MarkovBraid.wadaPolynomial` over $\mathbb{Z}[T; T^{-1}]$, proves their invariance under all Markov moves (`TauCeti.MarkovEquiv`), descends them to `PaperLib.MarkovQuotient`, and states the specialization conjecture relating Wada's polynomial to the Alexander polynomial at $T = -1$.

**Main declarations**

- **Wada–Fox Jacobian realization**: `PaperLib.KnotTheory.wadaFoxJacobian_eq_wada_reverse`, `PaperLib.KnotTheory.coe_wada_eq_wadaFoxJacobian_reverse`.
- **Wada elementary ideals and Markov invariance**: `PaperLib.MarkovBraid.wadaElementaryIdeal`, `PaperLib.MarkovBraid.wadaElementaryIdeal_def`, `PaperLib.MarkovBraid.wadaElementaryIdeal_of_neg`, `PaperLib.MarkovBraid.wadaElementaryIdeal_of_le`, `PaperLib.MarkovBraid.wadaElementaryIdeal_zero`, `PaperLib.MarkovBraid.wadaElementaryIdeal_monotone`, `PaperLib.MarkovBraid.map_wadaElementaryIdeal`, `PaperLib.MarkovBraid.wadaElementaryIdeal_one_strand`, `PaperLib.MarkovBraid.wadaElementaryIdeal_conj`, `PaperLib.MarkovBraid.wadaElementaryIdeal_stabilize`, `PaperLib.MarkovBraid.wadaElementaryIdeal_stabilizeInv`, `PaperLib.IsMarkovMove.wadaElementaryIdeal_eq`, `PaperLib.MarkovEquiv.wadaElementaryIdeal_eq`, `PaperLib.MarkovQuotient.wadaElementaryIdeal`.
- **Normalized Wada polynomial**: `PaperLib.MarkovBraid.wadaPolyRank`, `PaperLib.MarkovBraid.wadaPolyRank_pos`, `PaperLib.MarkovBraid.wadaPolyRank_le`, `PaperLib.MarkovBraid.wadaPolynomial`, `PaperLib.MarkovBraid.wadaPolynomial_def`, `PaperLib.MarkovBraid.isNormalized_wadaPolynomial`, `PaperLib.MarkovBraid.wadaPolynomial_ne_zero`, `PaperLib.MarkovBraid.wadaElementaryIdeal_le_span_wadaPolynomial`, `PaperLib.MarkovBraid.eq_wadaPolynomial_of_isNormalized_of_ideal_eq`, `PaperLib.MarkovEquiv.wadaPolyRank_eq`, `PaperLib.MarkovEquiv.wadaPolynomial_eq`, `PaperLib.MarkovQuotient.wadaPolyRank`, `PaperLib.MarkovQuotient.wadaPolynomial`.
- **Specialization conjecture**: `PaperLib.KnotTheory.WadaAlexanderSpecializationConjecture`, `PaperLib.KnotTheory.wadaAlexanderSpecializationConjecture_iff`.

**Literature-linked results**

- *theorem, close match* — Equality between the alternating-cyclic Fox Jacobian wadaFoxJacobian and the order-reversed matrix representation wada. (2 declarations; Sakuma 1991; Shpilrain 2024)
- *theorem, exact match* — Wada elementary ideals E_k(W(beta) - I) over Z[T; T^-1], invariance under braid conjugation (Markov I) and stabilization (Markov II), and descent to MarkovQuotient. (8 declarations; Wada 1992; Shpilrain 2024; Crowell & Fox 1977)
- *theorem, exact match* — First nonzero ideal rank wadaPolyRank and canonically normalized Wada polynomial wadaPolynomial, proved Markov-invariant and descended to link isotopy classes on MarkovQuotient. (11 declarations; Wada 1992; Shpilrain 2024; Sakuma 1991)
- *conjecture, close match* — Shpilrain's conjecture relating Wada's polynomial invariant to the specialization of the Burau-Alexander polynomial (burauAlexander (-1 : Z^x)). (2 declarations; Shpilrain 2024; Sakuma 1991)

**Sources**: [Wada 1992](https://doi.org/10.1016/0040-9383(92)90029-h), *Group invariants of links*; [Sakuma 1991](https://doi.org/10.3792/pjaa.67.176), *A note on Wada's group invariants of links*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Shpilrain 2024](https://doi.org/10.1007/s10469-025-09800-6), *Knot Invariants from Representations of Braids by Automorphisms of a Free Group*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*


