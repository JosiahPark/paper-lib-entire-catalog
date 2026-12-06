# Unknotting

Area `PaperLib.KnotTheory.Unknotting` of DeepMind's PaperLib: 11 modules, 255 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MurasugiNakanishiBound/AlexanderModuleCokernel` | 11 | Minimal Module Generators, Alexander Modules, and `S`-Equivalence Cokernels |
| `MurasugiNakanishiBound/GordianCrossingDistance` | 36 | Gordian Crossing Distance and Unknotting Number for Seifert Matrices and Closed Braids |
| `MurasugiNakanishiBound/MurasugiNakanishiBounds` | 2 | Exact Torus-Knot Unknotting Formula `u(T(2, 2k + 1)) = k` |
| `MurasugiNakanishiBound/MurasugiSignatureBound` | 13 | Murasugi--Tristram Signature and Nullity Crossing-Change Lower Bounds |
| `MurasugiNakanishiBound/NakanishiAlexanderBound` | 7 | Nakanishi's Alexander-Module and Fitting Ideal Unknotting Lower Bounds |
| `MurasugiNakanishiBound/WendtBranchedCover` | 12 | Wendt's Branched Double Cover Invariant-Factor and Mod-`p` Unknotting Bounds |
| `NakanishiWendtLickorish/DoubleCoverBounds` | 69 | Crossing-Change Unknotting Graph and Nakanishi Index |
| `NakanishiWendtLickorish/DoubleCoverIsometry` | 22 | Double Branched Cover Linking Form and Cyclicity of Cyclic Branched Covers |
| `NakanishiWendtLickorish/NakanishiUnknottingBounds` | 16 | Nakanishi, Wendt, and Lickorish Unknotting-Number Bounds |
| `NakanishiWendtLickorish/WendtLickorishBounds` | 8 | Branched-Cover Homology, Crossing-Word, and Knot-Determinant Bounds |
| `TristramLevineGordianMet/GordianTristramLinking` | 59 | Gordian Metric, Tristram--Levine Crossing Jumps, and Double-Cover Linking Bounds |

### Minimal Module Generators, Alexander Modules, and `S`-Equivalence Cokernels

`PaperLib.KnotTheory.Unknotting.MurasugiNakanishiBound.AlexanderModuleCokernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/MurasugiNakanishiBound/AlexanderModuleCokernel.lean) · 11 public theorems · 6 definitions · 298 lines

Defines `moduleMinGenCount` over arbitrary semirings, `alexanderMinGenCount` on the canonical `TauCeti.KnotTheory.SeifertAlexanderModule`, and the evaluated Alexander presentation cokernel `evalAlexCoker`, proving `S`-equivalence invariance of evaluated cokernels and `alexanderMinGenCount`, as well as the cyclic-perturbation bound `μ(coker M₂) ≤ μ(coker M₁) + 1` under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.moduleMinGenCount`: minimal generator count `μ_R(M)` over an arbitrary semiring `R`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.alexanderMinGenCount` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.evalAlexCoker`: Nakanishi index of `SeifertAlexanderModule` and evaluated Alexander presentation cokernel.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.coker_eval₂_alexanderMatrix_equiv_of_sEquivalent` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.SEquivalent.alexanderMinGenCount_eq`: `S`-equivalence invariance of evaluated cokernels and Nakanishi index.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.moduleMinGenCount_coker_le_add_one_of_sub_mem_span`: cyclic-perturbation generator-count inequality.

**Literature-linked results**

- *theorem, close match* — Proves S-equivalence invariance of evaluated Alexander cokernels and the Nakanishi index, and the cyclic-perturbation generator bound. (3 declarations; Nakanishi 1981)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Nakanishi 1981](https://doi.org/10.24546/e0001593), *A Note on Unknotting Number*


### Gordian Crossing Distance and Unknotting Number for Seifert Matrices and Closed Braids

`PaperLib.KnotTheory.Unknotting.MurasugiNakanishiBound.GordianCrossingDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/MurasugiNakanishiBound/GordianCrossingDistance.lean) · 36 public theorems · 8 definitions · 491 lines

Defines Seifert crossing changes (`IsSeifertCrossingChange`), Seifert Gordian distance and unknotting number (`seifertGordianDist`, `seifertUnknottingNumber`), closed-braid crossing changes (`IsBraidCrossingChange`), and braid Gordian distance and unknotting number (`braidGordianDist`, `braidUnknottingNumber`) directly on the canonical carriers `TauCeti.KnotTheory.IntegralSquareMatrix.IsKnotSeifertMatrix`, `PaperLib.MarkovQuotient`, and `TauCeti.BraidWord.integralSeifertMatrix`. Proves triangle-inequality and graph-distance APIs, the braid-to-Seifert crossing-change rank-1 update identity, and evenness of Seifert loop count for single-component closed braids under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.IsSeifertCrossingChange`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.seifertGordianDist`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.seifertUnknottingNumber`: Gordian crossing-change graph and distance on `S`-equivalence classes of knot Seifert matrices.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.IsBraidCrossingChange`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.braidGordianDist`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.braidUnknottingNumber`: braid crossing-change graph and distance on `PaperLib.MarkovQuotient`.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.exists_seifertMatrix_flipLetter_eq_add_vecMulVec`: single-letter sign flip induces a rank-`1` symmetric Seifert matrix update.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.le_seifertUnknottingNumber_of_step`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.half_natAbs_le_seifertUnknottingNumber_of_step`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.half_natAbs_le_braidUnknottingNumber_of_step`: general crossing-change step lower bounds on unknotting numbers.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.even_card_seifertLoops_of_componentCount_eq_one`: evenness of Seifert-loop count for knots.

**Literature-linked results**

- *theorem, close match* — Proves symmetry and triangle inequality for Seifert and closed-braid Gordian distances. (4 declarations; Murakami 1985)
- *theorem, close match* — Proves the rank-1 symmetric Seifert matrix update for a braid crossing flip, general crossing-change step lower bounds on unknotting numbers, and evenness of Seifert loop count for knots. (5 declarations; Murasugi 1965)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Murakami 1985](https://doi.org/10.1007/bf01455526), *Some metrics on classical knots*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*


### Exact Torus-Knot Unknotting Formula `u(T(2, 2k + 1)) = k`

`PaperLib.KnotTheory.Unknotting.MurasugiNakanishiBound.MurasugiNakanishiBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/MurasugiNakanishiBound/MurasugiNakanishiBounds.lean) · 2 public theorems · 1 definitions · 189 lines

Establishes the exact braid and Seifert unknotting formula `u_b(T(2, 2k + 1)) = u_S((torusBraidWord (2 * k + 1)).integralSeifertMatrix) = k` on top of the canonical `TauCeti.MarkovBraid.twoStrand`, `TauCeti.BraidWord.torusBraidWord`, and `TauCeti.BraidWord.integralSeifertMatrix` carriers and `MurasugiSignatureBound` under standard Lean axioms.

**Main results (in `PaperLib.KnotTheory.ConcordanceUnknotLegend`)**

- `braidUnknottingNumber_twoStrand_odd` and `seifertUnknottingNumber_torusBraidWord_odd`: exact unknotting numbers `u_b(T(2, 2k + 1))` and `u_S((torusBraidWord (2 * k + 1)).integralSeifertMatrix)`.

**Literature-linked results**

- *theorem, close match* — Proves the exact braid and Seifert unknotting number formula u(T(2, 2k + 1)) = k via Murasugi's signature bound. (2 declarations; Murasugi 1965)

**Sources**: [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces. (AM-61)*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*


### Murasugi--Tristram Signature and Nullity Crossing-Change Lower Bounds

`PaperLib.KnotTheory.Unknotting.MurasugiNakanishiBound.MurasugiSignatureBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/MurasugiNakanishiBound/MurasugiSignatureBound.lean) · 13 public theorems · 0 definitions · 296 lines

Proves Cauchy eigenvalue interlacing and rank-1 Hermitian perturbation bounds (`|Δσ_ω| ≤ 2` and `|Δ(|σ_ω| + η_ω)| ≤ 2`) for Seifert and closed-braid crossing changes, evenness of `|σ_ω| + η_ω` on knots, and the Murasugi--Tristram signature--nullity unknotting lower bounds on the canonical `IntegralSquareMatrix.IsKnotSeifertMatrix` and `PaperLib.MarkovQuotient` carriers under standard Lean axioms.

**Main results (in `PaperLib.KnotTheory.ConcordanceUnknotLegend`)**

- `abs_tristramLevineSignature_sub_le_of_codimOne_submatrix` and `abs_signature_add_nullity_sub_le_two_of_rank_le_one`: Cauchy interlacing and rank-`≤ 1` Hermitian perturbation bounds.
- `crossingChange_signatureJump_leTwo`: crossing-change jump bounds `|Δσ_ω| ≤ 2` and `|Δ(|σ_ω| + η_ω)| ≤ 2`.
- `half_natAbs_signature_le_seifertUnknottingNumber`, `half_natAbs_signature_add_nullity_le_seifertUnknottingNumber`, `half_natAbs_signature_le_braidUnknottingNumber`, and `murasugiBound_halfAbsSignature_leUnknotting`: Murasugi and Tristram--Levine lower bounds on unknotting numbers.

**Literature-linked results**

- *theorem, close match* — Cauchy eigenvalue interlacing and rank-1 Hermitian perturbation bounds for signature and nullity. (3 declarations; Horn & Johnson 1985)
- *theorem, close match* — Proves crossing-change jump bounds |Δσ_ω| ≤ 2 and |Δ(|σ_ω| + η_ω)| ≤ 2 and the Murasugi--Tristram signature--nullity unknotting lower bounds. (7 declarations; Murasugi 1965; Tristram 1969)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*


### Nakanishi's Alexander-Module and Fitting Ideal Unknotting Lower Bounds

`PaperLib.KnotTheory.Unknotting.MurasugiNakanishiBound.NakanishiAlexanderBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/MurasugiNakanishiBound/NakanishiAlexanderBound.lean) · 7 public theorems · 2 definitions · 194 lines

Proves Nakanishi's rank-1 unknotting lower bound `m(X) ≤ u_S(X)`, the Fitting ideal corollary `alexanderFittingIdeal X.2 k ≠ ⊤ → k + 1 ≤ u_S(X)`, and separating examples for `3₁ # 3₁` (reusing canonical `trefoilSumFinMatrix`) and the square knot `3₁ # (-3₁)` (`σ_ω = 0` everywhere while `2 ≤ m ≤ u_S`) on top of `AlexanderModuleCokernel`, `GordianCrossingDistance`, and `SeifertMatrix.FittingIdeal` under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.trefoilSquareMatrix`: `4 × 4` Seifert matrix for the square knot `3₁ # (-3₁)`.

**Main results (in `PaperLib.KnotTheory.ConcordanceUnknotLegend`)**

- `alexanderMinGenCount_le_seifertUnknottingNumber`: Nakanishi's minimal-generator lower bound `m(X) ≤ u_S(X)`.
- `fittingIdeal_alexanderModule_ne_top_le_seifertUnknottingNumber`: Fitting ideal unknotting lower bound.
- `nakanishi_trefoilSum_and_squareKnot`: signature-vanishing yet `u_S ≥ 2` separation on `trefoilSumFinMatrix` (`3₁ # 3₁`) and `trefoilSquareMatrix` (`3₁ # (-3₁)`).

**Literature-linked results**

- *theorem, close match* — Proves Nakanishi's minimal-generator bound m(X) ≤ u_S(X), its Fitting ideal corollary, and separating examples for 3_1 # 3_1 and the square knot 3_1 # (-3_1). (5 declarations; Nakanishi 1981)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Nakanishi 1981](https://doi.org/10.24546/e0001593), *A Note on Unknotting Number*


### Wendt's Branched Double Cover Invariant-Factor and Mod-`p` Unknotting Bounds

`PaperLib.KnotTheory.Unknotting.MurasugiNakanishiBound.WendtBranchedCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/MurasugiNakanishiBound/WendtBranchedCover.lean) · 12 public theorems · 3 definitions · 255 lines

Formalizes the integral and modulo-`p` first homology of the branched double cover `H₁(Σ₂(V); ℤ)` and `H₁(Σ₂(V); ZMod p)`, `S`-equivalence invariance and Wendt's minimal-generator bound `μ_ℤ(H₁(Σ₂(X); ℤ)) ≤ u_S(X)`, the modulo-`p` and modulo-`2` rank lower bounds (with a modulo-`3` witness on `3₁ # 3₁`), and the Smith normal form invariant-factor bound when `det(V + Vᵀ) ≠ 0` under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.branchedDoubleCoverHomology`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.branchedDoubleCoverMinGenCount`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.branchedDoubleCoverModPrimeHomology`: integral and modulo-`p` first homology of the branched double cover and its minimal generator count.

**Main results (in `PaperLib.KnotTheory.ConcordanceUnknotLegend`)**

- `branchedDoubleCoverMinGenCount_le_seifertUnknottingNumber`: Wendt's integral branched double-cover unknotting bound `μ_ℤ(H₁(Σ₂(X); ℤ)) ≤ u_S(X)`.
- `finrank_branchedDoubleCoverModTwoHomology_le`: Wendt's `ZMod 2` rank lower bound.
- `card_dvd_smithNormalFormCoeffs_le_seifertUnknottingNumber`: Smith normal form invariant-factor lower bound.

**Literature-linked results**

- *theorem, close match* — Proves S-equivalence invariance, Wendt's integral and modulo-p branched double cover unknotting bounds, Smith normal form invariant-factor lower bound, and concrete modulo-3 witnesses. (9 declarations; Wendt 1937)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Wendt 1937](https://doi.org/10.1007/bf01160103), *Die gordische Auflösung von Knoten*


### Crossing-Change Unknotting Graph and Nakanishi Index

`PaperLib.KnotTheory.Unknotting.NakanishiWendtLickorish.DoubleCoverBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/NakanishiWendtLickorish/DoubleCoverBounds.lean) · 69 public theorems · 32 definitions · 1,299 lines

Algebraic foundations for unknotting-number bounds on closed braids (`BraidKnotQuotient`) under standard Lean axioms: `crossingGraph`, `braidUnknottingNumber`, `braidUnknottingNumber_trefoil`, `moduleMinGen`, `SeifertAlexanderModule`, `alexanderFittingIdeal`, `nakanishiIndex`, `braidWord_seifertMatrix_flipSign`, `moduleMinGen_coker_le_add_one_of_sub_eq_smul_vecMulVec`, and `IsCrossingMove.nakanishiIndex_le_add_one`.

**Public declarations** (extracted from source; the module docstring lists none)

`braidKnotSetoid`, `BraidKnotQuotient`, `toBraidKnot`, `toBraidKnot_eq_iff`, `toBraidKnot_surjective`, `unknotBraid`, `unknotBraid_def`, `braidComponentCount`, `braidComponentCount_toBraidKnot`, `braidComponentCount_unknot`, `IsBraidKnot`, `isBraidKnot_iff`, `isBraidKnot_unknot`, `braidGroupMirror`, `braidGroupMirror_sigma`, `braidGroupMirror_mirror`, `markovBraidMirror`, `markovBraidMirror_def`, `markovBraidMirror_mirror`, `braidMirror`, `braidMirror_toBraidKnot`, `braidMirror_mirror`, `braidMirror_unknot`, `IsCrossingStep`, `isCrossingStep_iff`, `IsCrossingStep.symm`, `IsCrossingStep.componentCount_eq`, `IsCrossingStep.mirror`, `isCrossingStep_twoStrand_one_neg_one`, `not_isCrossingStep_of_componentCount_ne`, `IsCrossingMove`, `isCrossingMove_iff`, `isCrossingMove_of_isCrossingStep`, `IsCrossingMove.symm`, `IsCrossingMove.componentCount_eq`, `IsCrossingMove.mirror`, `isCrossingMove_trefoil_unknot`, `not_isCrossingMove_of_componentCount_ne`, `not_isCrossingMove_unknot_two_unlink`, `crossingGraph` …

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Nakanishi 1981](https://doi.org/10.24546/e0001593), *A Note on Unknotting Number*; [Murakami 1985](https://doi.org/10.1007/bf01455526), *Some metrics on classical knots*


### Double Branched Cover Linking Form and Cyclicity of Cyclic Branched Covers

`PaperLib.KnotTheory.Unknotting.NakanishiWendtLickorish.DoubleCoverIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/NakanishiWendtLickorish/DoubleCoverIsometry.lean) · 22 public theorems · 19 definitions · 1,339 lines

Isometry invariance and structural properties of the double branched cover discriminant lattice and $m$-fold cyclic branched cover homology of a knot Seifert matrix under standard Lean axioms:

1. **Braid crossing connectedness and knot Seifert matrices**: `braidUnknottingNumber_ne_top_of_isBraidKnot`, `IsKnotSeifertMatrix`, `seifertDeterminant`, `knotDeterminant`, `RepresentsKnot`, `isKnotSeifertMatrix_of_representsKnot`, `IsKnotSeifertMatrix.odd_knotDeterminant`, and S-equivalence invariance.
2. **Cyclic branched cover homology and discriminant lattice**: `cyclicBranchedHomology`, `moduleMinGen_cyclicBranchedHomology_le`, `cyclicBranchedHomologyTwoLinearEquiv`, `doubleBranchedLattice`, `doubleBranchedBilinearModule`, `doubleBranchedBilinearModule_linearEquiv_cyclicBranchedHomologyTwo`, `ofGramMatrixCongrIsometry`, S-equivalence isometry invariance of `doubleBranchedBilinearModule`, `moduleMinGen_int_eq_minGenerators`, and `pRank_le_moduleMinGen`.

**Public declarations** (extracted from source; the module docstring lists none)

`braidUnknottingNumber_ne_top_of_isBraidKnot`, `IsKnotSeifertMatrix`, `isKnotSeifertMatrix_iff`, `seifertDeterminant`, `seifertDeterminant_def`, `knotDeterminant`, `knotDeterminant_def`, `RepresentsKnot`, `representsKnot_iff`, `representsKnot_of_toBraid_eq`, `RepresentsKnot.sEquivalent`, `sEquivalent_isKnotSeifertMatrix_iff`, `sEquivalent_knotDeterminant_eq`, `isKnotSeifertMatrix_of_representsKnot`, `IsKnotSeifertMatrix.even_card`, `IsKnotSeifertMatrix.odd_knotDeterminant`, `IsKnotSeifertMatrix.det_add_transpose_ne_zero`, `cyclicBranchedHomology`, `surjective_T_one_sub_one_of_isKnotSeifertMatrix`, `moduleMinGen_cyclicBranchedHomology_le`, `cyclicBranchedHomologyTwoLinearEquiv`, `doubleBranchedLattice`, `isNondegenerate_doubleBranchedLattice`, `doubleBranchedBilinearModule`, `doubleBranchedBilinearModuleLinearEquiv`, `doubleBranchedBilinearModule_linearEquiv_cyclicBranchedHomologyTwo`, `ofGramMatrixCongrIsometry`, `ofGramMatrixSubmatrixIsometry`, `sEquivalent_nonempty_doubleBranchedBilinearIsometry`, `representsKnot_nonempty_doubleBranchedBilinearIsometry`, `moduleMinGen_int_eq_minGenerators`, `pRank_le_minGenerators`, `pRank_le_moduleMinGen`

**Literature-linked results**

- *theorem, close match* — First homology of m-fold cyclic branched covers, generator bound in terms of the Nakanishi index, and p-rank lower bound. (3 declarations; Wendt 1937)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Wendt 1937](https://doi.org/10.1007/bf01160103), *Die gordische Auflösung von Knoten*; [Lickorish 1985](https://doi.org/10.1090/conm/044/813107), *The unknotting number of a classical knot*


### Nakanishi, Wendt, and Lickorish Unknotting-Number Bounds

`PaperLib.KnotTheory.Unknotting.NakanishiWendtLickorish.NakanishiUnknottingBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/NakanishiWendtLickorish/NakanishiUnknottingBounds.lean) · 16 public theorems · 13 definitions · 1,019 lines

Main unknotting-number obstruction theorems for closed braids (`BraidKnotQuotient`) proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Nakanishi's Alexander-module rank bound**: `PaperLib.KnotTheory.Unknotting.nakanishiIndex_le_unknottingNumber` establishes `(nakanishiIndex K : ℕ∞) ≤ braidUnknottingNumber K`, with lower and upper bounds on the granny knot `3₁ # 3₁` (`PaperLib.KnotTheory.Unknotting.trefoilSumKnot`).
2. **Wendt's branched-cover homology bound**: `PaperLib.KnotTheory.Unknotting.wendtBound_doubleBranchedTorsion_le_u` and `PaperLib.KnotTheory.Unknotting.wendtBound_cyclicBranchedTorsion_le_u` bound the `p`-rank of the double and `m`-fold cyclic branched cover homology modules by `braidUnknottingNumber K`, evaluated on the signature-zero square knot `3₁ # 3₁*` (`PaperLib.KnotTheory.Unknotting.squareKnot`, `braidUnknottingNumber = 2`, `3`-rank `2`).
3. **Lickorish's linking-form obstruction**: `PaperLib.KnotTheory.Unknotting.lickorishLinkingForm_uOne_obstruction` shows that every unknotting-number-one knot has cyclic double branched cover linking module generated by an element of self-linking `±2 / det(K) (mod 1)`, ruling out `u(7₄*) = 1` on `PaperLib.KnotTheory.Unknotting.sevenFourKnot` (`knotDeterminant = 15`, `braidUnknottingNumber = 2`).

**Main definitions**

- `PaperLib.KnotTheory.Unknotting.trefoilSumWord`, `PaperLib.KnotTheory.Unknotting.trefoilSumKnot`: six-crossing braid word `σ₀³ * σ₁³` and its closed braid class `3₁ # 3₁`.
- `PaperLib.KnotTheory.Unknotting.squareKnotBraid`, `PaperLib.KnotTheory.Unknotting.squareKnot`, `PaperLib.KnotTheory.Unknotting.squareWord`: Markov braid, braid word, and closed braid class `σ₀³ * (σ₁⁻¹)³` of the square knot `3₁ # 3₁*`.
- `PaperLib.KnotTheory.Unknotting.sevenFourWord`, `PaperLib.KnotTheory.Unknotting.sevenFourKnot`: four-strand nine-crossing braid word and closed braid class of `7₄*`.

**Main results**

- `PaperLib.KnotTheory.Unknotting.nakanishiIndex_le_unknottingNumber`: Nakanishi's Alexander-module rank lower bound `(nakanishiIndex K : ℕ∞) ≤ braidUnknottingNumber K`.
- `PaperLib.KnotTheory.Unknotting.braidUnknottingNumber_trefoilSumKnot_le_two`, `PaperLib.KnotTheory.Unknotting.two_le_nakanishiIndex_trefoilSumKnot`, `PaperLib.KnotTheory.Unknotting.two_le_braidUnknottingNumber_trefoilSumKnot`: unknotting-number and Nakanishi-index bounds for `3₁ # 3₁`.
- `PaperLib.KnotTheory.Unknotting.wendtBound_doubleBranchedTorsion_le_u`, `PaperLib.KnotTheory.Unknotting.wendtBound_cyclicBranchedTorsion_le_u`: Wendt's `p`-rank bounds on double and `m`-fold cyclic branched covers.
- `PaperLib.KnotTheory.Unknotting.tristramLevineSignature_squareKnotBraid_neg_one`, `PaperLib.KnotTheory.Unknotting.braidUnknottingNumber_squareKnot_eq_two`: vanishing signature and exact evaluation `u(3₁ # 3₁*) = 2`, `pRank = 2` at `p = 3`.
- `PaperLib.KnotTheory.Unknotting.lickorishLinkingForm_uOne_obstruction`: Lickorish's cyclic linking-form obstruction for unknotting number `1`.
- `PaperLib.KnotTheory.Unknotting.braidUnknottingNumber_sevenFourKnot_eq_two`: exact evaluation `det(7₄*) = 15` and `u(7₄*) = 2` via Lickorish's linking-form obstruction.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Branched-Cover Homology, Crossing-Word, and Knot-Determinant Bounds

`PaperLib.KnotTheory.Unknotting.NakanishiWendtLickorish.WendtLickorishBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/NakanishiWendtLickorish/WendtLickorishBounds.lean) · 8 public theorems · 2 definitions · 306 lines

Reusable knot-theoretic and linear-algebraic lemmas supporting the Nakanishi, Wendt, and Lickorish unknotting-number bounds under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Cyclic branched cover homology invariance and rank bounds**: S-equivalence invariance of `m`-fold cyclic branched cover homology and the Nakanishi generator bound `μ_ℤ(H₁(Σ_m(K); ℤ)) ≤ (m - 1) * m(K)`.
2. **`p`-rank, crossing-flip, and braid-word Seifert-loop helpers**: `p`-rank lower bounds from surjections onto `Fin k → ZMod p`, crossing steps via letter sign flips, two-step crossing-graph distance bounds, Seifert-loop classification for two-block six-crossing braid words, and a `3`-rank lower bound from mod-`3` row congruences.
3. **Determinant helpers**: submatrix reindexing invariance of `knotDeterminant`.

**Main results**

- `PaperLib.KnotTheory.Unknotting.sEquivalent_nonempty_cyclicBranchedHomology_linearEquiv`: S-equivalent integral square matrices have `ℤ`-linearly isomorphic `m`-fold cyclic branched cover homology modules.
- `PaperLib.KnotTheory.Unknotting.moduleMinGen_cyclicBranchedHomology_le_mul_nakanishiIndex`: for `m > 0` and any Seifert matrix `V` representing a knot `K`, `cyclicBranchedHomology m V` is finitely generated over `ℤ` by at most `(m - 1) * nakanishiIndex K` elements.
- `PaperLib.KnotTheory.Unknotting.pRank_ge_of_surjective_pi_zmod`: a surjection from a finite abelian group `Q` onto `Fin k → ZMod p` forces `k ≤ AddCommGroup.pRank Q p`.
- `PaperLib.KnotTheory.Unknotting.crossingStep_word_flip` and `PaperLib.KnotTheory.Unknotting.edist_crossingGraph_le_two_of_steps`: crossing-step letter sign-flip and two-step unknotting-number bounds.
- `PaperLib.KnotTheory.Unknotting.sixLoopWord_mem_seifertLoops_iff` and `PaperLib.KnotTheory.Unknotting.sixLoop_two_le_pRank`: six-crossing two-block Seifert-loop classification and double-branched-cover `3`-rank bound.
- `PaperLib.KnotTheory.Unknotting.knotDeterminant_submatrix`: reindexing invariance of `knotDeterminant`.

**Literature-linked results**

- *theorem, close match* — S-equivalence invariance of m-fold cyclic branched cover homology and the generator bound μ_ℤ(H_1(Σ_m(K); ℤ)) ≤ (m - 1) m(K). (2 declarations; Wendt 1937)
- *theorem, close match* — Cyclic branched cover generator bound via the Nakanishi index. (1 declaration; Nakanishi 1981)
- *theorem, close match* — Double-branched-cover 3-rank lower bound and two-step crossing-graph distance bound supporting unknotting-number computations. (2 declarations; Lickorish 1985)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Wendt 1937](https://doi.org/10.1007/bf01160103), *Die gordische Auflösung von Knoten*; [Nakanishi 1981](https://doi.org/10.24546/e0001593), *A Note on Unknotting Number*; [Lickorish 1985](https://doi.org/10.1090/conm/044/813107), *The unknotting number of a classical knot*


### Gordian Metric, Tristram--Levine Crossing Jumps, and Double-Cover Linking Bounds

`PaperLib.KnotTheory.Unknotting.TristramLevineGordianMet.GordianTristramLinking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Unknotting/TristramLevineGordianMet/GordianTristramLinking.lean) · 59 public theorems · 19 definitions · 1,364 lines

Flags: 1 formalization caveat

This module develops three foundational obstructions and metric structures for classical unknotting theory:

1. **Gordian metric and transpose mirror isometry on grid links.** Using the canonical extended Gordian metric `TauCeti.GridLink.crossingChangeGraph.edist` on `TauCeti.GridLink`, we bundle its metric axioms, unknotting-number specialization, and isometry under the grid-transpose mirror involution (`gordianDistance_metricTriangle_mirrorEq`), along with a concrete crossing-change witness. We also formalize signed `(u₊, u₋)` rank-1 band-twist chains (`SignedCrossingChain`) and their surgery distance `bandTwistEdist`.
2. **Cauchy interlacing and Tristram--Levine crossing-jump bounds.** From Hermitian eigenvalue interlacing and inertia indices in `PaperLib.KnotTheory.TristramLevine.Nullity`, we deduce codimension-1 submatrix jump bounds, the Murasugi--Tristram crossing-jump inequality `|σ_ω(V₊) - σ_ω(V₋)| ≤ 2`, iterated unknotting lower bounds, and signed rank-1 band-twist bounds on the unit circle (`tristramLevineSignature_crossingJump_leTwo`).
3. **Wendt--Nakanishi minimum-generator and Montesinos--Lickorish linking-form obstructions.** For any integral Seifert matrix `V : Matrix ι ι ℤ`, we define the double branched cover first homology `DoubleCoverHomology V`, its minimum generator count `minGenCount`, and when `det(V + Vᵀ) ≠ 0`, the canonical rational linking pairing `seifertLinkingForm` into `ℚ / ℤ`, proving congruence invariance and Lickorish's quadratic-residue obstruction to unknotting number one (`montesinosLickorish_linkingForm_minGenBound`), with concrete sharpness witnesses including `7₄`, a signature-zero `det = -25` obstruction, the trefoil, figure-eight, and `3₁ # 3₁`.

**Public declarations** (extracted from source; the module docstring lists none)

`gordianDistance_metricTriangle_mirrorEq`, `gridLink_gordian_witness`, `SignedCrossingStep`, `SignedCrossingChain`, `SignedCrossingStep.toChain`, `SignedCrossingChain.trans`, `SignedCrossingChain.symm`, `bandTwistEdist`, `bandTwistEdist_def`, `bandTwistEdist_le_add`, `bandTwistEdist_self`, `bandTwistEdist_comm`, `bandTwistEdist_triangle`, `eigenvalues₀_submatrix_interlacing_bounds`, `cauchyInertiaInterlacing`, `abs_tristramLevineSignature_sub_submatrix_le_one`, `SeifertCrossingRelated`, `seifertCrossingRelated_iff`, `SeifertCrossingRelated.symm`, `seifertCrossingRelated_comm`, `SeifertCrossingRelated.of_add_vecMulVec_single`, `SeifertCrossingRelated.abs_tristramLevineSignature_sub_le_two`, `SeifertCrossingChain`, `SeifertCrossingChain.trans`, `SeifertCrossingChain.abs_tristramLevineSignature_sub_le`, `abs_tristramLevineSignature_le_of_seifertCrossingChain_unknot`, `tristramLevineSignature_posRankOneTwist`, `tristramLevineSignature_negRankOneTwist`, `SignedCrossingChain.tristramLevineSignature_bounds`, `tristramLevineSignature_crossingJump_leTwo`, `DoubleCoverHomology`, `DoubleCoverHomology.mk`, `DoubleCoverHomology.mk_def`, `HasGenBound`, `hasGenBound_iff`, `minGenCount`, `minGenCount_def`, `minGenCount_le_of_hasGenBound`, `hasGenBound_minGenCount`, `hasGenBound_congr` …

**Literature-linked results**

- *theorem, close match* — Gordian metric axioms, specialization d_G(L, U) = u(L), and mirror isometry formalized on grid links. (1 declaration; Murakami 1985)
- *theorem, broader than source* — Generalizes Murasugi's crossing-change signature jump |σ(K_+) - σ(K_-)| ≤ 2 and unknotting bound |σ(K)| ≤ 2 u(K) to all Tristram--Levine parameters ω. (3 declarations; Murasugi 1965)
- *theorem, close match* — Tristram--Levine crossing-jump inequality |σ_ω(V_1) - σ_ω(V_2)| ≤ 2 and signed rank-1 band-twist bounds on the unit circle. (2 declarations; Tristram 1969)
- *theorem, exact match* — Cauchy eigenvalue and inertia interlacing for principal submatrices of Hermitian matrices. (2 declarations; Horn & Johnson 1985)
- *theorem, close match* — Montesinos surgery presentation of double branched covers yielding the Wendt--Nakanishi generator bound. (3 declarations; Montesinos 1975)
- *theorem, exact match* — Lickorish's double-branched-cover linking-form quadratic-residue obstruction to unknotting number 1, applied to the knot 7_4. (4 declarations; Lickorish 1985)
- *theorem, close match* — Wendt's bound applied to the connected sum 3_1 # 3_1 certifying double-cover minimum generator count 2. (1 declaration; Wendt 1937)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Murakami 1985](https://doi.org/10.1007/bf01455526), *Some metrics on classical knots*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Montesinos 1975](https://doi.org/10.1515/9781400881512-015), *Surgery on links and double branched covers of S3*; [Lickorish 1985](https://doi.org/10.1090/conm/044/813107), *The unknotting number of a classical knot*; [Wendt 1937](https://doi.org/10.1007/bf01160103), *Die gordische Auflösung von Knoten*


