# Burau

Area `PaperLib.KnotTheory.Burau` of DeepMind's PaperLib: 8 modules, 329 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexanderDuality/Basic` | 38 | Closed-Braid Alexander Duality, Symmetries, and Connected-Sum Multiplicativity |
| `AlexanderDuality/Evaluations` | 25 | Closed-Braid Burau–Alexander Evaluations and Determinant-Specialization Inequivalence |
| `BigelowHurwitz` | 19 | Bigelow's Five-Strand Commutator and Hurwitz Nontriviality |
| `BigelowKernel` | 9 | Kernel of the Five-Strand Burau Representation and Unfaithfulness for Five or More Strands |
| `FoxDerivation` | 39 | Fox Free Differential Realization, Garside Twists, and Three-Strand Faithfulness |
| `HeckeTower` | 80 | Iwahori–Hecke Factorizations, Block Embeddings, and Eigenprojectors of the Burau Representation |
| `ModTwoOrbit` | 65 | Integral `SL_m(ℤ)` Specialization and Modulo-2 Orbit Classification of the Reduced Burau Action |
| `SquierForm` | 54 | Reversal Symmetrizers, Mirror-Flip Conjugacy, and Squier's Sesquilinear Form |

### Closed-Braid Alexander Duality, Symmetries, and Connected-Sum Multiplicativity

`PaperLib.KnotTheory.Burau.AlexanderDuality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Burau/AlexanderDuality/Basic.lean) · 38 public theorems · 4 definitions · 772 lines

This module establishes the Markov-quotient descent, $s = 1$ component-count specialization, scalar base change, orientation-reversal and strand-flip invariance, mirror-reflection and Laurent parameter reciprocity laws governed by $(-1)^{c(\beta) - 1}$, disjoint-union vanishing, and connected-sum multiplicativity for the unnormalized Burau corner-minor invariant `TauCeti.MarkovBraid.burauAlexander` and the Markov-normalized Burau–Alexander invariant `TauCeti.MarkovBraid.normalizedBurauAlexander` over arbitrary commutative rings.

**Main declarations**

- **Markov-quotient invariant**: `TauCeti.MarkovBraid.normalizedBurauAlexander_one_param`, `TauCeti.MarkovQuotient.normalizedBurauAlexander`, `TauCeti.MarkovQuotient.normalizedBurauAlexander_def`, `TauCeti.MarkovQuotient.normalizedBurauAlexander_toMarkovQuotient`, `TauCeti.MarkovQuotient.normalizedBurauAlexander_one`, `TauCeti.MarkovQuotient.eq_normalizedBurauAlexander_iff`.
- **Symmetries and parameter reciprocity**: `TauCeti.MarkovBraid.map_burauAlexander`, `TauCeti.MarkovBraid.map_normalizedBurauAlexander`, `TauCeti.MarkovQuotient.map_normalizedBurauAlexander`, `TauCeti.MarkovBraid.burauAlexander_reverse`, `TauCeti.MarkovBraid.normalizedBurauAlexander_reverse`, `TauCeti.MarkovQuotient.normalizedBurauAlexander_reverseMulAut`, `TauCeti.BraidGroup.flip_eq_strandRev`, `TauCeti.MarkovBraid.burauAlexander_flip`, `TauCeti.MarkovBraid.normalizedBurauAlexander_flip`, `TauCeti.MarkovBraid.normalizedBurauAlexander_mirror`, `TauCeti.MarkovBraid.normalizedBurauAlexander_inv`, `TauCeti.MarkovBraid.normalizedBurauAlexander_mirror_eq_inv`, `TauCeti.MarkovBraid.normalizedBurauAlexander_neg`, `TauCeti.MarkovBraid.burauAlexander_mirror`, `TauCeti.MarkovBraid.burauAlexander_inv`, `TauCeti.MarkovBraid.IsKnot.normalizedBurauAlexander_mirror`, `TauCeti.MarkovBraid.IsKnot.normalizedBurauAlexander_inv`, `TauCeti.MarkovBraid.IsKnot.normalizedBurauAlexander_neg`, `TauCeti.MarkovQuotient.normalizedBurauAlexander_mirror`, `TauCeti.MarkovQuotient.normalizedBurauAlexander_inv`, `TauCeti.MarkovQuotient.normalizedBurauAlexander_neg`.
- **Disjoint unions and connected sums**: `TauCeti.MarkovBraid.burauAlexander_disjointUnion`, `TauCeti.MarkovBraid.normalizedBurauAlexander_disjointUnion`, `TauCeti.MarkovQuotient.normalizedBurauAlexander_disjointUnion`, `TauCeti.MarkovQuotient.normalizedBurauAlexander_mul`, `TauCeti.MarkovBraid.normalizedBurauAlexander_connectedSum`, `TauCeti.MarkovBraid.burauAlexander_connectedSum`.

**Literature-linked results**

- *theorem, close match* — Symmetry of the Alexander polynomial under t ↦ t⁻¹ and its value at t = 1, in the Conway normalisation with the sign (−1)^(c−1) for c components. (3 declarations; Lickorish 1997)
- *theorem, close match* — Seifert's symmetry of the Alexander polynomial of a knot under t ↦ t⁻¹, here for knots presented as closed braids. (1 declaration; Seifert 1935)
- *theorem, narrower than source* — One-variable case of Torres's duality for the Alexander polynomial of a link with c components. (1 declaration; Torres 1953)
- *theorem, close match* — The Conway-normalised Alexander polynomial vanishes on split links and is multiplicative under connected sum; here for disjoint unions and connected sums of Markov braids. (2 declarations; Lickorish 1997)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*; [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Torres 1953](https://doi.org/10.2307/1969726), *On the Alexander polynomial*


### Closed-Braid Burau–Alexander Evaluations and Determinant-Specialization Inequivalence

`PaperLib.KnotTheory.Burau.AlexanderDuality.Evaluations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Burau/AlexanderDuality/Evaluations.lean) · 25 public theorems · 1 definitions · 638 lines

This module establishes division-free closed-form geometric evaluations of the unnormalized and Markov-normalized Burau–Alexander invariants (`TauCeti.MarkovBraid.burauAlexander` and `TauCeti.MarkovBraid.normalizedBurauAlexander`) on all two-strand torus braids `TauCeti.MarkovBraid.twoStrand`, explicit evaluations on the Hopf links, trefoils, granny and square knots, figure-eight braid, and Borromean rings braid, and determinant-specialization ($s^2 = -1$) Markov inequivalence theorems over arbitrary commutative rings.

**Main declarations**

- **Two-strand torus links**: `TauCeti.MarkovBraid.one_add_mul_burauAlexander_twoStrand`, `TauCeti.MarkovBraid.add_inv_mul_normalizedBurauAlexander_twoStrand`, `TauCeti.MarkovBraid.burauAlexander_twoStrand_natCast`, `TauCeti.MarkovBraid.normalizedBurauAlexander_twoStrand_odd`, `TauCeti.MarkovBraid.normalizedBurauAlexander_twoStrand_even`.
- **Classical closed braids**: `TauCeti.MarkovBraid.normalizedBurauAlexander_twoStrand_two`, `TauCeti.MarkovBraid.normalizedBurauAlexander_twoStrand_neg_two`, `TauCeti.MarkovBraid.normalizedBurauAlexander_twoStrand_three`, `TauCeti.MarkovBraid.normalizedBurauAlexander_twoStrand_neg_three`, `TauCeti.MarkovBraid.normalizedBurauAlexander_grannyKnot`, `TauCeti.MarkovBraid.normalizedBurauAlexander_squareKnot`, `TauCeti.MarkovBraid.burauAlexander_figureEightBraid`, `TauCeti.MarkovBraid.normalizedBurauAlexander_figureEightBraid`, `TauCeti.MarkovBraid.normalizedBurauAlexander_figureEightBraid_eq_one_sub_sq`, `TauCeti.MarkovBraid.burauAlexander_borromeanBraid`, `TauCeti.MarkovBraid.normalizedBurauAlexander_borromeanBraid`.
- **Determinant specialization and Markov inequivalence**: `TauCeti.MarkovBraid.normalizedBurauAlexander_twoStrand_odd_of_sq_eq_neg_one`, `TauCeti.MarkovBraid.normalizedBurauAlexander_figureEightBraid_of_sq_eq_neg_one`, `TauCeti.MarkovBraid.normalizedBurauAlexander_borromeanBraid_of_sq_eq_neg_one`, `TauCeti.MarkovBraid.not_markovEquiv_twoStrand_odd_of_ne`, `TauCeti.MarkovBraid.not_markovEquiv_figureEightBraid_twoStrand_odd`, `TauCeti.MarkovBraid.not_markovEquiv_borromeanBraid_disjointUnion`, `TauCeti.MarkovQuotient.toMarkovQuotient_twoStrand_odd_injective`, `TauCeti.MarkovQuotient.toMarkovQuotient_figureEightBraid_ne_twoStrand_odd`, `TauCeti.MarkovQuotient.toMarkovQuotient_borromeanBraid_ne_mul`.

**Literature-linked results**

- *theorem, narrower than source* — Alexander polynomial of the torus knot T(2, 2k+1), the two-strand case of the torus-knot formula, in the symmetric normalisation. (1 declaration; Burde & Zieschang 2003)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Bigelow's Five-Strand Commutator and Hurwitz Nontriviality

`PaperLib.KnotTheory.Burau.BigelowHurwitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Burau/BigelowHurwitz.lean) · 19 public theorems · 27 definitions · 462 lines

This module constructs Stephen Bigelow's 1999 five-strand pure commutator braid in `BraidGroup 5` and proves its group-theoretic nontriviality via the Hurwitz braid action on five-tuples of permutations in $\mathfrak{S}_3$.

**Main declarations**

- `KnotTheory.bigelowPsiOne`, `KnotTheory.bigelowPsiTwo`, `KnotTheory.bigelowLoop`, `KnotTheory.bigelowGamma`, `KnotTheory.bigelowLeftConj`, `KnotTheory.bigelowRightConj`, `KnotTheory.bigelowCore`, `KnotTheory.bigelowBraid`: Bigelow's five-strand braids and their conjugated commutator decomposition (`KnotTheory.bigelowBraid_eq_conj_bigelowCore`).
- `KnotTheory.permHom_bigelowLoop`, `KnotTheory.permHom_bigelowRightConj`, `KnotTheory.permHom_bigelowCore`, `KnotTheory.permHom_bigelowBraid`, `KnotTheory.bigelowLoop_mem_pureSubgroup`, `KnotTheory.bigelowCore_mem_pureSubgroup`, `KnotTheory.bigelowBraid_mem_pureSubgroup`: triviality of `BraidGroup.permHom 5` and membership in the five-strand pure braid subgroup $P_5$.
- `KnotTheory.bigelowLeftConj_mul_bigelowRightConj_ne`, `KnotTheory.bigelowCore_ne_one`, `KnotTheory.bigelowBraid_ne_one`: noncommutativity of `bigelowLeftConj` and `bigelowRightConj` and nontriviality of `bigelowCore` and `bigelowBraid` in `BraidGroup 5`.

**Literature-linked results**

- *theorem, close match* — Nontriviality of Bigelow's five-strand commutator; Lean proves it through the Hurwitz action on tuples of permutations in S₃. (2 declarations; Bigelow 1999)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Bigelow 1999](https://doi.org/10.2140/gt.1999.3.397), *The Burau representation is not faithful for n = 5*


### Kernel of the Five-Strand Burau Representation and Unfaithfulness for Five or More Strands

`PaperLib.KnotTheory.Burau.BigelowKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Burau/BigelowKernel.lean) · 9 public theorems · 31 definitions · 624 lines

This module proves Stephen Bigelow's 1999 theorem that the unreduced and reduced Burau representations of the Artin braid group $B_n$ fail to be faithful for every $n \ge 5$, over every commutative ring $R$ and every unit $t \in R^\times$.

**Main declarations**

- `KnotTheory.burau_bigelowCore_laurent`, `KnotTheory.burau_bigelowBraid_laurent`, `KnotTheory.burau_bigelowBraid`: triviality of `bigelowCore` and `bigelowBraid` under the five-strand unreduced Burau representation over $\mathbb{Z}[T, T^{-1}]$ and over any commutative ring $R$ at any unit $t \in R^\times$.
- `KnotTheory.castAdd_injective`, `KnotTheory.castAdd_mem_pureSubgroup`, `KnotTheory.burau_castAdd_eq_one_of_eq_one`: injectivity, pure-subgroup preservation, and Burau kernel preservation of bottom-block strand inclusion `BraidGroup.castAdd`.
- `KnotTheory.exists_ne_one_mem_pureSubgroup_ker_burau`, `KnotTheory.not_injective_burau_of_five_le`, `KnotTheory.not_injective_reducedBurauCol_of_five_le`: existence of a nontrivial pure braid in $\ker(\mathrm{burau}\;n\;t)$ and unfaithfulness of the unreduced and reduced Burau representations for all $n \ge 5$.

**Literature-linked results**

- *theorem, close match* — Bigelow's explicit commutator lies in the kernel of the Burau representation of B₅. (2 declarations; Bigelow 1999)
- *theorem, close match* — Bigelow: the Burau representation of B₅ is not faithful; Lean propagates this to all n ≥ 5 by strand inclusion, over every commutative ring and unit t. (2 declarations; Bigelow 1999)
- *theorem, close match* — The Burau representation of Bₙ is not faithful for n ≥ 5. (2 declarations; Kassel & Turaev 2008)
- *theorem, broader than source* — Long–Paton: the Burau representation is not faithful for n ≥ 6; the Lean statement also covers n = 5. (2 declarations; Long & Paton 1993)
- *theorem, broader than source* — Moody's first proof that the Burau representation is unfaithful for large n; the Lean statement covers all n ≥ 5. (2 declarations; Moody 1991)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Bigelow 1999](https://doi.org/10.2140/gt.1999.3.397), *The Burau representation is not faithful for n = 5*; [Long & Paton 1993](https://doi.org/10.1016/0040-9383(93)90030-y), *The Burau representation is not faithful for n ≥ 6*; [Moody 1991](https://doi.org/10.1090/s0273-0979-1991-16080-5), *The Burau representation of the braid group B_n is unfaithful for large n*


### Fox Free Differential Realization, Garside Twists, and Three-Strand Faithfulness

`PaperLib.KnotTheory.Burau.FoxDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Burau/FoxDerivation.lean) · 39 public theorems · 15 definitions · 996 lines

Birman–Magnus–Peluso Fox differential realization of the unreduced Burau representation, explicit unreduced and reduced Burau matrices of Garside's half-twist and central full twist, and Magnus–Peluso faithfulness of the reduced and unreduced Burau representations on `B₂` and `B₃`.

**Main declarations**

- `TauCeti.KnotTheory.uniformCyclicGroupHom`, `TauCeti.KnotTheory.uniformCyclicRingHom`, `TauCeti.KnotTheory.endFoxJacobian`, `TauCeti.KnotTheory.artinFoxJacobian`.
- `TauCeti.KnotTheory.endFoxJacobian_comp`, `TauCeti.KnotTheory.artinFoxJacobian_mul`, `TauCeti.KnotTheory.artinFoxJacobian_sigma`, `TauCeti.KnotTheory.artinFoxJacobian_eq_burau_reverse`, `TauCeti.KnotTheory.coe_burau_eq_artinFoxJacobian_reverse`.
- `TauCeti.KnotTheory.coe_burau_halfTwist_apply`, `TauCeti.KnotTheory.coe_burau_fullTwist`, `TauCeti.KnotTheory.coe_reducedBurauCol_halfTwist_apply`, `TauCeti.KnotTheory.coe_reducedBurauCol_fullTwist`, `TauCeti.KnotTheory.coe_reducedBurauCol_fullTwist_zpow`.
- `TauCeti.KnotTheory.burau_injective_of_reducedBurauCol_injective`, `TauCeti.KnotTheory.reducedBurauCol_two_injective_iff`, `TauCeti.KnotTheory.ker_reducedBurauCol_three_neg_one`, `TauCeti.KnotTheory.reducedBurauCol_three_injective_of_map_neg_one`, `TauCeti.KnotTheory.burau_three_injective_of_map_neg_one`, `TauCeti.KnotTheory.reducedBurauCol_three_laurent_injective`, `TauCeti.KnotTheory.burau_three_laurent_injective`, `TauCeti.KnotTheory.not_injective_reducedBurauCol_three_neg_one`.

**Literature-linked results**

- *theorem, close match* — The Burau representation as a Magnus representation: the Fox Jacobian of Artin's action on the free group with every generator specialised to t; Lean's convention introduces a braid reversal. (2 declarations; Birman 1974)
- *theorem, close match* — Magnus–Peluso: the Burau representation of B₃ is faithful. (2 declarations; Magnus & Peluso 1969)
- *theorem, broader than source* — Faithfulness of the Burau representation of B₃, stated in Lean as a criterion over any commutative ring admitting a specialisation t ↦ −1 to ℤ. (2 declarations; Magnus & Peluso 1969)
- *theorem, close match* — The Burau representation of B₃ over ℤ[t, t⁻¹] is faithful. (2 declarations; Birman 1974)

**Sources**: Birman 1974, *Braids, Links, and Mapping Class Groups*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Magnus & Peluso 1969](https://doi.org/10.1002/cpa.3160220508), *On a theorem of V. I. Arnol'd*


### Iwahori–Hecke Factorizations, Block Embeddings, and Eigenprojectors of the Burau Representation

`PaperLib.KnotTheory.Burau.HeckeTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Burau/HeckeTower.lean) · 80 public theorems · 9 definitions · 1,063 lines

This module develops functorial scalar base-change laws, quadratic Iwahori–Hecke algebra factorizations, three-strand Temperley–Lieb quotient factorization and its four-strand obstruction, bottom-block and top-block strand-embedding identities, trace comparison, and semisimple eigenprojector splitting for the unreduced and reduced Burau representations of Artin's braid groups over commutative rings.

**Main declarations**

- **Scalar base change**: `map_burauMatrix`, `map_reducedBurauColMatrix`, `map_burau`, `map_coe_burau`, `map_reducedBurauCol`, `map_coe_reducedBurauCol`.
- **Iwahori–Hecke and Temperley–Lieb**: `burauMatrix_mul_self`, `burauMatrix_sq`, `heckeBurauMatrix`, `heckeReducedBurauMatrix`, `burauHeckeAlgHom`, `reducedBurauHeckeAlgHom`, `burauHeckeAlgHom_mul_burauColMatrix`, `burauHeckeAlgHom_braidHom`, `reducedBurauHeckeAlgHom_braidHom`, `reducedBurauHeckeAlgHom_jonesRelator_three`, `reducedBurauThreeTemperleyLiebHom`, `comp_toTemperleyLieb_eq_reducedBurauHeckeAlgHom_iff`, `reducedBurauHeckeAlgHom_four_jonesRelator_ne_zero`.
- **Block embeddings, trace, and eigenprojectors**: `submatrix_burau_castAdd_castLE`, `submatrix_burau_natAdd_natAdd`, `burau_castAdd_strandIncl_mul_natAdd_blocks`, `submatrix_reducedBurauCol_castAdd_castAdd`, `submatrix_reducedBurauCol_natAdd_natAdd`, `trace_burau_succ`, `burauGeomSum`, `burauTrivProj`, `burauRedProj`, `burauSplitEquiv`.

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*


### Integral `SL_m(ℤ)` Specialization and Modulo-2 Orbit Classification of the Reduced Burau Action

`PaperLib.KnotTheory.Burau.ModTwoOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Burau/ModTwoOrbit.lean) · 65 public theorems · 9 definitions · 1,083 lines

This module develops the integral $t = -1$ specialization of the reduced Burau representation into $\mathrm{SL}_m(\mathbb{Z})$, its conjugation to the Gauss–Manin Dehn half-twist holonomy matrices, the canonical modulo-$2$ generating family $v_0, \dots, v_m \in \mathbb{F}_2^m$, the symmetric-group isomorphism of the modulo-$2$ reduced Burau image for $m \ge 2$, and the complete orbit invariant classifying the braid action on binary vectors in $\mathbb{F}_2^m$.

**Main declarations**

- **Integral `t = -1` specialization and Dehn half-twists**: `TauCeti.KnotTheory.burauAltSignMatrix`, `TauCeti.KnotTheory.burauHalfTwistMatrix`, `TauCeti.KnotTheory.burauHalfTwistMatrix_mulVec`, `TauCeti.KnotTheory.burauAltSignMatrix_mul_burauHalfTwistMatrix_mul`, `TauCeti.KnotTheory.burauHalfTwistMatrix_eq_conj_reducedBurauColMatrix_transpose`, `TauCeti.KnotTheory.det_coe_reducedBurauCol_neg_one`, `TauCeti.KnotTheory.reducedBurauSL`.
- **Modulo-2 generating family and exact decomposition dichotomy**: `TauCeti.KnotTheory.burauModTwoGen`, `TauCeti.KnotTheory.burauModTwoSumMap`, `TauCeti.KnotTheory.burauModTwoPrefixVec`, `TauCeti.KnotTheory.burauModTwoCanonSupp`, `TauCeti.KnotTheory.sum_burauModTwoGen`, `TauCeti.KnotTheory.burauModTwoSumMap_prefixVec`, `TauCeti.KnotTheory.ker_burauModTwoSumMap_eq_span`, `TauCeti.KnotTheory.sum_burauModTwoGen_eq_iff`.
- **Symmetric-group isomorphism**: `TauCeti.KnotTheory.burauModTwoGen_vecMul_sigma`, `TauCeti.KnotTheory.burauModTwoGen_vecMul`, `TauCeti.KnotTheory.ker_reducedBurauCol_mod_two_eq_pureSubgroup`, `TauCeti.KnotTheory.burauModTwoSymEquiv`, `TauCeti.KnotTheory.card_range_reducedBurauCol_mod_two`, `TauCeti.KnotTheory.not_nonempty_range_reducedBurauCol_two_mulEquiv_perm`.
- **Complete modulo-2 orbit invariant and witnesses**: `TauCeti.KnotTheory.burauModTwoOrbitInvariant`, `TauCeti.KnotTheory.burauModTwoOrbitInvariant_eq_min_of_sum_eq`, `TauCeti.KnotTheory.burauModTwoOrbitInvariant_eq_sInf`, `TauCeti.KnotTheory.burauModTwoOrbitInvariant_le`, `TauCeti.KnotTheory.burauModTwoOrbitInvariant_eq_zero_iff`, `TauCeti.KnotTheory.burauModTwoOrbitInvariant_vecMul`, `TauCeti.KnotTheory.exists_vecMul_reducedBurauCol_mod_two_eq_iff`, `TauCeti.KnotTheory.burauModTwoOrbit_three_pos_witness`, `TauCeti.KnotTheory.burauModTwoOrbit_three_neg_witness`.

**Literature-linked results**

- *theorem, close match* — Arnol'd: the mod-2 reduction of the integral (t = −1) Burau representation, the monodromy of hyperelliptic integrals, has kernel the pure braid group and image the symmetric group. (2 declarations; Arnol'd 1968)
- *theorem, close match* — The level-2 congruence subgroup of the braid group, the kernel of the mod-2 reduction of the integral Burau representation, is the pure braid group. (1 declaration; Brendle & Margalit 2015)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Arnol'd 1968](https://doi.org/10.1007/bf01076119), *Remark on the branching of hyperelliptic integrals as functions of the parameters*; [Brendle & Margalit 2015](https://doi.org/10.1515/crelle-2015-0032), *The level four braid group*


### Reversal Symmetrizers, Mirror-Flip Conjugacy, and Squier's Sesquilinear Form

`PaperLib.KnotTheory.Burau.SquierForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Burau/SquierForm.lean) · 54 public theorems · 4 definitions · 877 lines

This module develops the orientation-reversal, mirror-reflection, and strand-flip matrix symmetries of the unreduced and reduced Burau representations over arbitrary commutative rings, together with the star-free reduced Burau bilinear pairing matrix, Craig Squier's 1984 Hermitian intersection form over commutative involutive rings, its Chebyshev/geometric determinant formula and unit characterization, and explicit definiteness, degeneracy, and indefiniteness witnesses over `ℝ` and `ℂ`.

**Main declarations**

- `TauCeti.KnotTheory.burauDiagGauge`, `TauCeti.KnotTheory.burauStrandRevPermMatrix`: diagonal symmetrizer `diag(1, t, ..., t ^ (n - 1))` and involutive anti-diagonal strand-reversal matrix in `GL (Fin n) R`.
- `TauCeti.KnotTheory.reducedBurauBilinearMatrix`, `TauCeti.KnotTheory.burauSquierMatrix`: tridiagonal `m × m` reduced Burau bilinear pairing matrix `Q_m(t)` and Squier's Hermitian matrix `J_m(s)` at `s : Rˣ`, with row/column characterizations, transpose scaling, star-free and unitary Hermitian braid invariance, Chebyshev determinant formulas, `IsUnit` criterion, and `ℝ`/`ℂ` definiteness and indefiniteness witnesses.
- `TauCeti.KnotTheory.transpose_burau_reverse`, `TauCeti.KnotTheory.trace_burau_reverse`, `TauCeti.KnotTheory.trace_reducedBurauCol_reverse`, `TauCeti.KnotTheory.burauStrandRevPermMatrix_conj_burau`, `TauCeti.KnotTheory.burauStrandRevPermMatrix_conj_burau_mirror`: diagonal-gauge transpose reversal symmetry, trace reversal invariance, and anti-diagonal mirror-flip conjugacy.

**Literature-linked results**

- *theorem, close match* — Squier's theorem: the reduced Burau matrices preserve the Hermitian form J, so the Burau representation is unitary with respect to it. (2 declarations; Squier 1984)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Squier 1984](https://doi.org/10.1090/s0002-9939-1984-0727232-8), *The Burau representation is unitary*


