# Genus

Area `PaperLib.KnotTheory.Genus` of DeepMind's PaperLib: 6 modules, 287 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BennequinStallingsSeifert/AlgebraicGenusAdditivity` | 36 | Algebraic Seifert Genus, Conway Polynomial Degree, and Connected-Sum Additivity |
| `BennequinStallingsSeifert/BraidSeifertGenus` | 34 | Bennequin--Stallings Euler Bounds, Homogeneous Braid Genus, and Unknot Characterization |
| `BennequinStallingsSeifert/BraidSeifertMatrix` | 38 | Canonical Braid Seifert Matrices and Markov S-Equivalence |
| `CrowellSpanCanonicalSeif/SeifertGenusAdditivity` | 112 | Canonical Seifert Genus, Alexander Breadth, Connected-Sum Additivity, and Stallings Fibering |
| `SeifertGenusSchubertAdd/ConnectedSumGenus` | 21 | Connected-Sum Genus Additivity Algebra and Smooth Seifert Genus Bridges |
| `SeifertGenusSchubertAdd/SeifertEulerGenus` | 46 | Seifert's Algorithm Euler-Genus Formula, Alexander Degree Bounds, and Crowell–Murasugi Tightness |

### Algebraic Seifert Genus, Conway Polynomial Degree, and Connected-Sum Additivity

`PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.AlgebraicGenusAdditivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Genus/BennequinStallingsSeifert/AlgebraicGenusAdditivity.lean) · 36 public theorems · 5 definitions · 1,001 lines

Flags: 2 formalization caveats

This module develops the connected-sum Seifert-matrix bridge, Conway polynomial degree and constant coefficient bounds, primitive isotropic compression for S-equivalence, minimal-size algebraic genus on `IntegralSquareMatrix`, closed-braid `algebraicGenus`, `braidSeifertGenus`, and `cassonInvariant`, and exact connected-sum additivity of `algebraicGenus` and `cassonInvariant` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- **Connected-sum Seifert matrix & Conway degree**: `KnotTheory.KrammerGenusThurston.card_seifertLoops_connectedSum`, `KnotTheory.KrammerGenusThurston.usedLevels_connectedSum_eq`, `KnotTheory.KrammerGenusThurston.usesAllLevels_connectedSum_iff`, `KnotTheory.KrammerGenusThurston.sEquivalent_integralSeifertMatrix_connectedSum`, `KnotTheory.KrammerGenusThurston.natDegree_conwayPolynomial_le`, `KnotTheory.KrammerGenusThurston.natDegree_conwayPolynomial_of_det_ne_zero`, `KnotTheory.KrammerGenusThurston.coeff_zero_conwayPolynomial`, `KnotTheory.KrammerGenusThurston.conwayPolynomial_fromBlocks_zero`.
- **Algebraic Seifert genus & S-equivalence compression**: `KnotTheory.KrammerGenusThurston.matrixMinSEquivSize`, `KnotTheory.KrammerGenusThurston.matrixAlgebraicGenus`, `KnotTheory.KrammerGenusThurston.two_mul_matrixAlgebraicGenus_eq_natDegree_conwayPolynomial`, `KnotTheory.KrammerGenusThurston.algebraicGenus_orthogonalSum`.
- **Closed-braid genera, Casson invariant & connected sums**: `KnotTheory.KrammerGenusThurston.algebraicGenus`, `KnotTheory.KrammerGenusThurston.braidSeifertGenus`, `KnotTheory.KrammerGenusThurston.cassonInvariant`, `KnotTheory.KrammerGenusThurston.conwayPolynomial_connectedSum`, `KnotTheory.KrammerGenusThurston.cassonInvariant_connectedSum`, `KnotTheory.KrammerGenusThurston.tristramLevineSignature_connectedSum`, `KnotTheory.KrammerGenusThurston.algebraicGenus_connectedSum`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*; [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Trotter 1973](https://doi.org/10.1007/bf01394094), *On S-equivalence of Seifert matrices*; [Levine 1969](https://doi.org/10.1007/bf02564525), *Knot cobordism groups in codimension two*; [Akbulut & McCarthy 1990](https://doi.org/10.1515/9781400860623), *Casson's Invariant for Oriented Homology Three-Spheres*; [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*


### Bennequin--Stallings Euler Bounds, Homogeneous Braid Genus, and Unknot Characterization

`PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.BraidSeifertGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Genus/BennequinStallingsSeifert/BraidSeifertGenus.lean) · 34 public theorems · 9 definitions · 1,193 lines

This module develops Stallings loop ordering for homogeneous braid words, the Bennequin--Stallings Euler and Tristram--Levine signature bounds, exact genus formulas for homogeneous, positive, and negative closed braid knots and `(p, q)` torus knots, the unknot genus-zero characterization, ambient diffeomorphism invariance on `TauCeti.unknot`, and canonical benchmark genus evaluations under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.torusBraidWord`: canonical positive `(p, q)` torus braid word on `p` strands.
- `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.torusBraid`: one-period `p`-strand torus braid `σ₀ σ₁ ⋯ σ_{p-2}`.
- `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.torusMarkovBraid`: `(p, q)` torus braid packaged as a `MarkovBraid`.
- `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.trefoilBraid`, `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.figureEightBraid`, `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.grannyKnot`: canonical right-handed trefoil, figure-eight, and granny knot braids.

**Main results**

- `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.IsHomogeneous.isUnit_det_seifertMatrix`, `IsHomogeneous.two_mul_braidSeifertGenus_eq_sub`, `IsHomogeneous.braidSeifertGenus_eq_algebraicGenus`: Stallings unimodularity and exact braided Seifert genus of homogeneous closed-braid knots.
- `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert` `.braidSeifertGenus_connectedSum_of_isHomogeneous`, `schubertGenus_connectedSum_additivity`: Schubert--Seifert connected-sum additivity and exact additivity for homogeneous summands.
- `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert` `.abs_tristramLevineSignature_le_two_mul_algebraicGenus`, `abs_tristramLevineSignature_le_two_mul_braidSeifertGenus`, `braidClosure_euler_signature_lowerBound`, `positiveBraidClosure_exactSeifertGenus`, `negativeBraidClosure_exactSeifertGenus`: Bennequin--Stallings Euler and Tristram--Levine signature bounds and exact positive/negative genus formulas.
- `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.isKnot_torusMarkovBraid_iff`, `braidSeifertGenus_torusMarkovBraid`: coprimality criterion and Milnor--Bennequin genus formula `(p - 1) * (q - 1) / 2` for `(p, q)` torus knots.
- `PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.seifertGenus_zero_iff_unknotBound`, `unknot_invariants_of_braidSeifertGenus_eq_zero`, `seifertGenus_transDiffeomorph_unknot`: unknot genus-zero characterization and ambient diffeomorphism invariance.

**Sources**: [Stallings 1978](https://doi.org/10.1090/pspum/032.2/520522), *Constructions of fibred knots and links*; [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*; [Rudolph 2001](https://doi.org/10.1016/s0166-8641(00)90091-9), *Hopf plumbing, arborescent Seifert surfaces, baskets, espaliers, and homogeneous braids*; [Cromwell 1989](https://doi.org/10.1112/jlms/s2-39.3.535), *Homogeneous links*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces. (AM-61)*; [Schubert 1949](https://doi.org/10.1007/978-3-642-45813-2), *Die eindeutige Zerlegbarkeit eines Knotens in Primknoten*


### Canonical Braid Seifert Matrices and Markov S-Equivalence

`PaperLib.KnotTheory.Genus.BennequinStallingsSeifert.BraidSeifertMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Genus/BennequinStallingsSeifert/BraidSeifertMatrix.lean) · 38 public theorems · 10 definitions · 1,134 lines

This module develops braid-word level usage predicates, closed-braid knot and connected-sum operations, the homology rank identity `w.seifertLoops.card + (usedLevels w).card = w.length`, and canonical integral Seifert matrices up to Trotter--Murasugi S-equivalence for braid isotopy and Markov moves under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- **Word & closed-braid API**: `KnotTheory.KrammerGenusThurston.usedLevels`, `KnotTheory.KrammerGenusThurston.UsesAllLevels`, `KnotTheory.KrammerGenusThurston.IsNegative`, `KnotTheory.KrammerGenusThurston.IsHomogeneous`, `KnotTheory.KrammerGenusThurston.isHomogeneous_of_isPositive`, `KnotTheory.KrammerGenusThurston.selfLinking`, `KnotTheory.KrammerGenusThurston.selfLinking_eq_of_isPositive`, `KnotTheory.KrammerGenusThurston.IsKnot`, `KnotTheory.KrammerGenusThurston.connectedSum`, `KnotTheory.KrammerGenusThurston.card_seifertLoops_add_card_usedLevels`, `KnotTheory.KrammerGenusThurston.isKnot_connectedSum_iff`.
- **Canonical Seifert matrix & Markov S-equivalence**: `KnotTheory.KrammerGenusThurston.seifertLoopsFinEquiv`, `KnotTheory.KrammerGenusThurston.integralSeifertMatrix`, `KnotTheory.KrammerGenusThurston.sEquivalent_submatrix_integralSeifertMatrix`, `KnotTheory.KrammerGenusThurston.exists_toBraid_eq_and_usesAllLevels`, `KnotTheory.KrammerGenusThurston.sEquivalent_integralSeifertMatrix_of_toBraid_eq`, `KnotTheory.KrammerGenusThurston.sEquivalent_integralSeifertMatrix_of_markovEquiv`.

**Sources**: Birman 1974, *Braids, Links, and Mapping Class Groups*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Stallings 1978](https://doi.org/10.1090/pspum/032.2/520522), *Constructions of fibred knots and links*; [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*; [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*


### Canonical Seifert Genus, Alexander Breadth, Connected-Sum Additivity, and Stallings Fibering

`PaperLib.KnotTheory.Genus.CrowellSpanCanonicalSeif.SeifertGenusAdditivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Genus/CrowellSpanCanonicalSeif/SeifertGenusAdditivity.lean) · 112 public theorems · 7 definitions · 1,304 lines

Flags: 2 formalization caveats

This module develops the algebraic Seifert genus, Crowell's Laurent breadth bound for Alexander polynomials, connected-sum genus additivity for matrices attaining the Alexander breadth bound, Murasugi sum determinant/breadth preservation, and Stallings's unimodular monodromy criterion over standard Lean axioms:

1. **Laurent breadth and Alexander breadth (`laurentBreadth`, `alexanderBreadth`)**: the nonnegative integer degree span `maxIntDegree - minIntDegree` on `R[T;T⁻¹]`, inversion and shift invariance, additivity on nonzero products over domains, and block-diagonal multiplicativity `alexanderBreadth (fromBlocks V 0 0 W) = alexanderBreadth V + alexanderBreadth W`.
2. **Crowell's Seifert degree bound and algebraic Seifert genus**: for every `2g × 2g` matrix `V` over a commutative ring, `(alexander V).coeff k = 0` outside `[-g, g]`, both extremal coefficients `(alexander V).coeff (±g)` equal `V.det`, `alexanderBreadth V ≤ 2 * g` with equality whenever `V.det ≠ 0`, and S-equivalence invariance yields `alexanderBreadth X.2 ≤ 2 * algSeifertGenus X` for knot Seifert matrices and even-sized matrices.
3. **Connected sum (`IntegralSquareMatrix.orthogonalSum`) and exact genus additivity**: unconditional subadditivity of `minSEquivSizeAlg`, subadditivity of `algSeifertGenus` under parity, and exact additivity `algSeifertGenus (IntegralSquareMatrix.orthogonalSum X Y) = algSeifertGenus X + algSeifertGenus Y` when `X` and `Y` attain the Alexander breadth bound.
4. **Murasugi sums and Stallings algebraic fibering**: determinant and breadth preservation under `seifertMurasugiSum V W C := fromBlocks V C 0 W`, unimodularity of the Stallings monodromy matrix `stallingsMonodromy V := V⁻¹ * Vᵀ`, the Laurent characteristic polynomial identity `(V⁻¹ * Vᵀ).charpoly.toLaurent = C V.det * T g * alexander V`, and the equivalence `monicSeifertMatrix_invertible_fiberedCriterion`.
5. **Concrete witnesses**: the trefoil (`det = 1`), figure-eight (`det = -1`), stevedore (`det = -2`, breadth `2`, non-fibered), zero `2 × 2` matrix (`alexander = 0`), connected-sum additivity, and nontrivial Murasugi sum.

**Main declarations**

- `KnotTheory.CrowellBlochRossoJones.laurentBreadth`, `KnotTheory.CrowellBlochRossoJones.laurentBreadth_invert`, `KnotTheory.CrowellBlochRossoJones.laurentBreadth_mul`, `KnotTheory.CrowellBlochRossoJones.alexanderBreadth`, `KnotTheory.CrowellBlochRossoJones.alexanderBreadth_fromBlocks_zero`: Laurent and Alexander polynomial breadth.
- `KnotTheory.CrowellBlochRossoJones.coeff_alexander_genus`, `KnotTheory.CrowellBlochRossoJones.coeff_alexander_neg_genus`, `KnotTheory.CrowellBlochRossoJones.alexanderBreadth_le_twoMul`, `KnotTheory.CrowellBlochRossoJones.alexanderBreadth_eq_twoMul_of_det_ne_zero`, `KnotTheory.CrowellBlochRossoJones.IsKnotSeifert`, `KnotTheory.CrowellBlochRossoJones.minSEquivSizeAlg`, `KnotTheory.CrowellBlochRossoJones.algSeifertGenus`, `KnotTheory.CrowellBlochRossoJones.alexanderBreadth_le_twoMulSeifertGenus`: extremal coefficients, degree bounds, and algebraic Seifert genus.
- `KnotTheory.CrowellBlochRossoJones.seifertGenus_connectedSum_subadditivity_alg`, `KnotTheory.CrowellBlochRossoJones.seifertGenus_connectedSum_additivity_alg`: connected-sum subadditivity and exact additivity on `IntegralSquareMatrix.orthogonalSum`.
- `KnotTheory.CrowellBlochRossoJones.seifertMurasugiSum`, `KnotTheory.CrowellBlochRossoJones.stallingsMonodromy`, `KnotTheory.CrowellBlochRossoJones.monicSeifertMatrix_invertible_fiberedCriterion`: Murasugi sum preservation and Stallings's algebraic fibering criterion.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Crowell 1959](https://doi.org/10.2307/1970181), *Genus of alternating link types*; [Schubert 1949](https://doi.org/10.1007/978-3-642-45813-2), *Die eindeutige Zerlegbarkeit eines Knotens in Primknoten*; [Murasugi 1958](https://doi.org/10.2969/jmsj/01010094), *On the genus of the alternating knot, I.*; [Gabai 1983](https://doi.org/10.1090/conm/020/718138), *The Murasugi sum is a natural geometric operation*; [Stallings 1978](https://doi.org/10.1090/pspum/032.2/520522), *Constructions of fibred knots and links*


### Connected-Sum Genus Additivity Algebra and Smooth Seifert Genus Bridges

`PaperLib.KnotTheory.Genus.SeifertGenusSchubertAdd.ConnectedSumGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Genus/SeifertGenusSchubertAdd/ConnectedSumGenus.lean) · 21 public theorems · 2 definitions · 789 lines

This module develops connected-sum invariants on Markov braids (`PaperLib.KnotTheory.Genus.markovConnectedSum`) and smooth circle embeddings (`TauCeti.seifertGenus`) unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Connected-sum component count and Conway polynomial multiplicativity**: we define `PaperLib.KnotTheory.Genus.markovConnectedSum`, prove the component-count law `(markovConnectedSum β₁ β₂).componentCount + 1 = β₁.componentCount + β₂.componentCount`, construct the explicit block-diagonal Seifert-matrix equivalence for `w₁.connectedSum w₂`, and deduce Conway polynomial multiplicativity.
2. **Genus additivity algebra and Alexander lower bound**: we prove `PaperLib.KnotTheory.Genus.algebraicGenus_markovConnectedSum`, `PaperLib.KnotTheory.Genus.seifertGenus_connectedSumAdd_alexanderLower`, non-existence of connected-sum inverses when `β₁.conwayPolynomial ≠ 1`, exact `braidSeifertGenus` additivity for homogeneous knot words (together with concrete trefoil connected-sum calculations), and right stabilization invariance.
3. **Smooth Seifert genus invariance bridges**: ambient-isotopy, turn-over, connected-sum commutativity/unit, and reverse-mirror invariance for `TauCeti.seifertGenus`.

**Main definitions**

- `PaperLib.KnotTheory.Genus.markovConnectedSum`: braid-level connected sum of two Markov braids.

**Main results**

- `PaperLib.KnotTheory.Genus.componentCount_markovConnectedSum`, `PaperLib.KnotTheory.Genus.isKnotMarkov_markovConnectedSum_iff`: component-count law and knot characterization for `markovConnectedSum`.
- `PaperLib.KnotTheory.Genus.exists_seifertMatrix_connectedSum_eq_fromBlocks`, `PaperLib.KnotTheory.Genus.conwayPolynomial_fromBlocks_zero`, `PaperLib.KnotTheory.Genus.conwayPolynomial_markovConnectedSum`: block-diagonalization of the connected-sum Seifert matrix and multiplicativity of the Conway polynomial.
- `PaperLib.KnotTheory.Genus.algebraicGenus_markovConnectedSum`, `PaperLib.KnotTheory.Genus.seifertGenus_connectedSumAdd_alexanderLower`, `PaperLib.KnotTheory.Genus.not_markovEquiv_unknot_markovConnectedSum`, `PaperLib.KnotTheory.Genus.not_markovEquiv_unknot_markovConnectedSum_of_algebraicGenus_pos`: algebraic genus additivity, Alexander lower bound, and non-cancellation.
- `PaperLib.KnotTheory.Genus.isHomogeneousWord_connectedSum`, `PaperLib.KnotTheory.Genus.braidSeifertGenus_markovConnectedSum_of_isHomogeneousWord`, `PaperLib.KnotTheory.Genus.braidSeifertGenus_markovConnectedSum_trefoil`: exact homogeneous genus additivity and trefoil connected-sum calculation.
- `PaperLib.KnotTheory.Genus.markovEquiv_markovConnectedSum_stabilize_right`, `PaperLib.KnotTheory.Genus.markovEquiv_markovConnectedSum_stabilizeInv_right`: right stabilization invariance under connected sum.
- `PaperLib.KnotTheory.Genus.seifertGenus_eq_of_smoothAmbientIsotopic`, `PaperLib.KnotTheory.Genus.seifertGenus_turnOver`, `PaperLib.KnotTheory.Genus.seifertGenus_connectedSum_comm`, `PaperLib.KnotTheory.Genus.seifertGenus_connectedSum_greatCircle`, `PaperLib.KnotTheory.Genus.seifertGenus_greatCircle_connectedSum`, `PaperLib.KnotTheory.Genus.seifertGenus_reverseMirror`: invariance bridges for smooth `TauCeti.seifertGenus`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; Birman 1974, *Braids, Links, and Mapping Class Groups*


### Seifert's Algorithm Euler-Genus Formula, Alexander Degree Bounds, and Crowell–Murasugi Tightness

`PaperLib.KnotTheory.Genus.SeifertGenusSchubertAdd.SeifertEulerGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Genus/SeifertGenusSchubertAdd/SeifertEulerGenus.lean) · 46 public theorems · 8 definitions · 881 lines

This module develops two foundational pillars of classical knot genus theory unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Seifert's Smoothing Algorithm Euler-Genus Bridges and Diagram Symmetries** on oriented planar diagram codes `D : TauCeti.OrientedPDCode n`. Extending `KnotTheory.GridRecutPairingInterop.{seifertSurfaceEulerChar, seifertSurfaceGenus}`, we prove `PaperLib.KnotTheory.Genus.seifertSurface_genusFromCirclesCrossings_eq`, the Euler-characteristic decomposition, mirror, orientation-reversal, and crossing-rotation invariances, the empty-diagram evaluation, and closed-braid formulas.
2. **Alexander/Conway Degree Bounds and Crowell–Murasugi Tightness on Homogeneous Braid Closures**. For every square integral matrix `V`, we prove `V.conwayPolynomial.natDegree ≤ Fintype.card ι` and identify the top Laurent coefficient of `V.seifertConwayDeterminant` with `V.det`. For knot Markov braids `β`, every representative word uses all levels, has even `w.length - m`, satisfies `β.conwayPolynomial.eval 0 = 1`, and obeys `algebraicGenus β ≤ braidSeifertGenus β`. For homogeneous (hence alternating or positive/negative) braid words, ordering Seifert loops by `(level, sign(level) * start)` makes `w.seifertMatrix` triangular with `±1` diagonal, establishing `algebraicGenus = braidSeifertGenus` and `IsAlexanderTightKnot`.

**Main definitions**

- `PaperLib.KnotTheory.Genus.IsKnotMarkov`: predicate that a Markov braid closure has one component.
- `PaperLib.KnotTheory.Genus.UsesAllLevels`: predicate that a braid word on `n + 1` strands uses all `n` generator levels.
- `PaperLib.KnotTheory.Genus.IsHomogeneousWord`, `PaperLib.KnotTheory.Genus.IsAlternatingWord`: Stallings homogeneous and alternating braid word classes.
- `PaperLib.KnotTheory.Genus.algebraicGenus`: half the degree of the Conway polynomial `∇_β`.
- `PaperLib.KnotTheory.Genus.braidSeifertGenus`: minimum `(w.length - m) / 2` over level-covering braid words Markov-equivalent to `β`.
- `PaperLib.KnotTheory.Genus.IsAlexanderTightKnot`: knots satisfying `algebraicGenus β = braidSeifertGenus β`.

**Main results**

- `PaperLib.KnotTheory.Genus.seifertSurface_genusFromCirclesCrossings_eq`, `PaperLib.KnotTheory.Genus.seifertSurfaceEulerChar_eq_two_mul_components_sub`, `PaperLib.KnotTheory.Genus.seifertSurfaceGenus_braidClosure_of_knot`: Seifert Euler-genus bridges and symmetries on oriented PD-codes and braid closures.
- `PaperLib.KnotTheory.Genus.natDegree_conwayPolynomial_le_card`, `PaperLib.KnotTheory.Genus.natDegree_conwayPolynomial_eq_card_of_det_ne_zero`: Conway polynomial degree bound and top-coefficient formula from the Seifert matrix.
- `PaperLib.KnotTheory.Genus.algebraicGenus_le_braidSeifertGenus`: Alexander/Conway lower bound on the braid Seifert genus of any knot Markov braid.
- `PaperLib.KnotTheory.Genus.det_seifertMatrix_of_isHomogeneousWord`, `PaperLib.KnotTheory.Genus.two_mul_braidSeifertGenus_of_isHomogeneousWord`, `PaperLib.KnotTheory.Genus.isAlexanderTightKnot_of_isAlternatingWord`: Crowell–Murasugi tightness for homogeneous and alternating knot words, witnessed on the unknot, `(2, 2k + 1)` torus knots, and the figure-eight knot.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; Birman 1974, *Braids, Links, and Mapping Class Groups*


