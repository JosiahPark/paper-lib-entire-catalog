# Casson

Area `PaperLib.LowDimTopology.Casson` of DeepMind's PaperLib: 5 modules, 217 public theorems, 55 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DedekindRademacherBoyer/DedekindSurgeryJump` | 80 | Dedekind Sums, Rademacher Three-Term Reciprocity, Boyer–Lines Surgery Jump, and Brieskorn Spheres |
| `SU2TraceVarietyBrieskorn/BrieskornCassonRokhlin` | 22 | Casson Surgery Invariant Modulo 2, Quadratic-Form Arf Invariant, and Rokhlin Invariant |
| `SU2TraceVarietyBrieskorn/BrieskornCharacterVariety` | 19 | Irreducible SU(2) Character Variety of Brieskorn Homology 3-Spheres |
| `SU2TraceVarietyBrieskorn/BrieskornSeifertGroup` | 24 | Brieskorn Seifert Group Presentations and Integer Homology 3-Spheres |
| `WalkerDedekindReciprocity/WalkerLensSplice` | 72 | Casson–Walker Invariants, Dedekind Reciprocity, Continued Fractions, and Splice Additivity |

### Dedekind Sums, Rademacher Three-Term Reciprocity, Boyer–Lines Surgery Jump, and Brieskorn Spheres

`PaperLib.LowDimTopology.Casson.DedekindRademacherBoyer.DedekindSurgeryJump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Casson/DedekindRademacherBoyer/DedekindSurgeryJump.lean) · 80 public theorems · 8 definitions · 1,368 lines

Flags: 2 formalization caveats

This module develops the classical sawtooth Dedekind sum $s(q, p)$, proves Rademacher's three-term reciprocity law by a purely rational finite-sum telescoping argument on the uniform grid $\{0, \dots, abc - 1\}$, establishes the $6p$- and $12p$-denominator integrality theorems for Dedekind sums via strong induction and Bézout's identity, and connects Dedekind sums to the Boyer–Lines Casson–Walker rational surgery jump formula on knot Seifert matrices and to the Lescop–Walker–Neumann–Wahl Casson invariant of Brieskorn homology spheres $\Sigma(a, b, c)$.

**Main declarations**

- All declarations below are in `PaperLib.LowDimTopology.Casson.DedekindSurgery`:
- `sawtooth`, `sawtooth_eq_periodicBernoulli`: the classical midpoint-regularized sawtooth function $((x))$ on $\mathbb{Q}$ and its identification with `Rat.periodicBernoulli 1`.
- `dedekindSawtoothSum`, `dedekindSawtoothSum_eq_gaussSum_dedekindSum`: the sawtooth Dedekind sum $s(q, p) = \sum_{k=1}^{p-1} ((k / p))\,((kq / p))$ and its equality with `GaussSum.dedekindSum q p`, together with periodicity, oddness, unit-numerator closed form, and modular-inverse symmetry.
- `rademacher_threeTerm_dedekindReciprocity`, `dedekindSawtoothSum_twoTerm_reciprocity`: Rademacher's three-term reciprocity law for pairwise coprime positive integers $a, b, c$ and Dedekind's two-term reciprocity law deduced as the $c = 1$ corollary.
- `exists_int_six_mul_dedekindSawtoothSum`, `exists_int_twelve_mul_dedekindSawtoothSum`, `den_dedekindSawtoothSum_dvd_six_mul`: strong-induction proof that $6 p \, s(q, p) \in \mathbb{Z}$ whenever $\gcd(q, p) = 1$, with immediate $12p$-integrality and denominator-divisibility corollaries.
- `cassonWalkerSurgeryJump`, `cassonWalkerSeifertSurgeryJump`, `cassonWalker_surgeryFormula_conwayDerivative`: the Boyer–Lines Casson–Walker surgery jump $(q/p)\,c_2(K) - \frac{1}{2} s(q, p)$, its equivalence with the second-derivative Alexander formula $(q / (2p))\,\Delta_K''(1) - \frac{1}{2} s(q, p)$ on even-size Seifert matrices, S-equivalence invariance, orientation reversal, integral surgery reduction, lens-space reciprocity, and connected-sum additivity.
- `brieskornCassonInvariant`, `brieskornCassonInvariant_mul_add_one`, `brieskornCassonInvariant_mul_sub_one`, `brieskornCassonInvariant_poincare`, `brieskornCassonInvariant_two_three_six_mul_sub_one`, `brieskornCassonInvariant_two_three_six_mul_add_one`: the Lescop–Walker–Neumann–Wahl Casson invariant for Brieskorn homology spheres $\Sigma(a, b, c)$, general torus-knot surgery formulas for $\Sigma(a, b, abn \pm 1)$, and exact evaluations including $\Sigma(2, 3, 5)$, $\Sigma(2, 3, 6n \pm 1)$, $\Sigma(2, 3, 7)$, $\Sigma(2, 3, 11)$, and $\Sigma(2, 5, 7)$.

**Literature-linked results**

- *theorem, close match* — Rademacher's three-term generalization of Dedekind reciprocity for pairwise coprime positive integers a, b, c: s(bc', a) + s(ca', b) + s(ab', c) = -1/4 + (a^2 + b^2 + c^2)/(12abc). (1 declaration; Rademacher 1954)
- *theorem, close match* — Dedekind's reciprocity law s(h, k) + s(k, h) = -1/4 + (h/k + k/h + 1/(hk))/12 for coprime positive integers, obtained in Lean as the c = 1 case of the three-term relation. (2 declarations; Rademacher & Grosswald 1972)
- *theorem, close match* — Denominator theorems for Dedekind sums: 6k s(h, k) and 12k s(h, k) are integers, so the denominator of s(h, k) divides 6k (the source records the sharper divisor 2k gcd(3, k)). (3 declarations; Rademacher & Grosswald 1972)
- *theorem, close match* — Surgery formula lambda(K_{p/q}) = lambda(L(p, q)) + (q/2p) Delta_K''(1) for p/q-surgery on a knot in a homology sphere, with the lens-space term given by -(1/2) s(q, p); Lean packages the right-hand side as an explicit rational jump function of (p, q) and the Seifert matrix and proves the equivalence of its second-derivative and Conway-coefficient forms. (4 declarations; Boyer & Lines 1990)
- *theorem, narrower than source* — Closed formula for the Casson invariant of Seifert fibered homology spheres Sigma(a_1, ..., a_n) in terms of Dedekind sums, specialized to three singular fibres: lambda(Sigma(a, b, c)) = -(1/8)(1 - (1 - (abc)^2 + (ab)^2 + (bc)^2 + (ca)^2)/(3abc)) - (1/2)(s(bc, a) + s(ca, b) + s(ab, c)). Lean takes this closed formula as the definition. (1 declaration; Fukuhara, Matsumoto & Sakamoto 1990)

**Sources**: [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Saveliev 1999](https://doi.org/10.1515/9783110806359), *Lectures on the Topology of 3-Manifolds*; [Rademacher 1954](https://doi.org/10.1215/s0012-7094-54-02140-7), *Generalization of the reciprocity formula for Dedekind sums*; [Boyer & Lines 1990](https://doi.org/10.1515/crll.1990.405.181), *Surgery formulae for Casson's invariant and extensions to homology lens spaces*; [Walker 1992](https://doi.org/10.1515/9781400882465), *An Extension of Casson's Invariant*; [Fukuhara, Matsumoto & Sakamoto 1990](https://doi.org/10.1007/bf01446893), *Casson's invariant of Seifert homology 3-spheres*; [Neumann & Wahl 1990](https://doi.org/10.1007/bf02566593), *Casson invariant of links of singularities*; [Akbulut & McCarthy 1990](https://doi.org/10.1515/9781400860623), *Casson's Invariant for Oriented Homology 3-Spheres: An Exposition*


### Casson Surgery Invariant Modulo 2, Quadratic-Form Arf Invariant, and Rokhlin Invariant

`PaperLib.LowDimTopology.Casson.SU2TraceVarietyBrieskorn.BrieskornCassonRokhlin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Casson/SU2TraceVarietyBrieskorn/BrieskornCassonRokhlin.lean) · 22 public theorems · 13 definitions · 1,398 lines

This module develops the Casson–Rokhlin modulo-2 surgery congruence and its 4-manifold lattice interpretation under standard Lean axioms:

1. **Robertello's congruence and Casson–Rokhlin modulo-2 surgery theorem**: Using `Matrix.conwayPolynomial` and `TauCeti.KnotTheory.seifertArfInvariant`, we prove `conwayCoeff_modTwo_eq_seifertArfInvariant` (`c₂(V) mod 2 = seifertArfInvariant V`) for every integral knot Seifert matrix `V` with `det (V - Vᵀ) = 1`, define the Casson surgery sum `cassonSurgeryInvariant` (`∑ nᵢ c₂(Vᵢ)`) and the Rokhlin surgery invariant `rokhlinSurgeryMu` (`∑ nᵢ Arf(Vᵢ) mod 2`), and prove `cassonInvariant_modTwo_eq_rokhlinMu`.
2. **Rokhlin lattice invariant `σ(W)/8 mod 2` and star-plumbing witnesses**: We define `rokhlinLatticeMu L = (signedSignature L / 8 : ZMod 2)` on even unimodular 4-manifold intersection lattices (`-E₈`, `-E₈^k`, `K3`), prove isometry between the negative-definite `(2, 3, 5)` star plumbing `TauCeti.hjStarPlumbing 2 ![2, 3, 5] ![1, 2, 4]` and `-E₈`, and match trefoil `(-1/k)`-surgery and figure-eight `(+1)`-surgery with `rokhlinLatticeMu`.

**Public declarations** (extracted from source; the module docstring lists none)

`CassonSurgeryStep`, `cassonSurgeryInvariant`, `cassonSurgeryInvariant_def`, `cassonSurgeryInvariant_nil`, `cassonSurgeryInvariant_cons`, `cassonSurgeryInvariant_append`, `rokhlinSurgeryMu`, `rokhlinSurgeryMu_def`, `rokhlinSurgeryMu_nil`, `rokhlinSurgeryMu_cons`, `rokhlinSurgeryMu_append`, `conwayCoeff_modTwo_eq_seifertArfInvariant`, `cassonInvariant_modTwo_eq_rokhlinMu`, `rokhlinLatticeMu`, `rokhlinLatticeMu_def`, `rokhlinLatticeMu_neg`, `rokhlinLatticeMu_orthogonalSum`, `rokhlinLatticeMu_neg_e8Lattice`, `rokhlinLatticeMu_neg_e8PowLattice`, `rokhlinLatticeMu_k3Lattice`, `brieskorn235PlumbingLattice`, `brieskorn235PlumbingLattice_def`, `rokhlin_brieskorn235_starPlumbing_e8`, `cassonTrefoilStep`, `cassonFigureEightStep`, `rokhlinSurgeryMu_trefoil_eq_rokhlinLatticeMu_neg_e8Pow`, `casson_rokhlin_trefoil_poincare`, `casson_rokhlin_trefoil_family`, `casson_rokhlin_figureEight_and_unknot`

**Literature-linked results**

- *theorem, close match* — The Casson invariant of an oriented homology 3-sphere reduces modulo 2 to its Rokhlin invariant; formalized for homology spheres presented by sequences of 1/n-surgeries on knots, where lambda changes by n c_2(K) and mu by n Arf(K). (1 declaration; Akbulut & McCarthy 1990)
- *theorem, close match* — Robertello's Arf invariant of a knot from the mod 2 quadratic form of a Seifert matrix, together with its identification with the mod 2 reduction of the second Conway coefficient c_2 (equivalently Delta_K''(1)/2 mod 2). (2 declarations; Robertello 1965)

**Sources**: [Saveliev 1999](https://doi.org/10.1515/9783110806359), *Lectures on the Topology of 3-Manifolds*; [Akbulut & McCarthy 1990](https://doi.org/10.1515/9781400860623), *Casson's Invariant for Oriented Homology 3-Spheres: An Exposition*; [Robertello 1965](https://doi.org/10.1002/cpa.3160180309), *An invariant of knot cobordism*


### Irreducible SU(2) Character Variety of Brieskorn Homology 3-Spheres

`PaperLib.LowDimTopology.Casson.SU2TraceVarietyBrieskorn.BrieskornCharacterVariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Casson/SU2TraceVarietyBrieskorn/BrieskornCharacterVariety.lean) · 19 public theorems · 20 definitions · 1,429 lines

Flags: 1 formalization caveat

This module develops the Fintushel–Stern classification of the irreducible `SU(2)` character variety `R^*(Σ(p, q, r))` of Brieskorn homology 3-spheres `Σ(p, q, r)` and the resulting Casson invariant formula `λ(Σ) = -|R^*(Σ)| / 2` under standard Lean axioms.

**Main definitions**

- `PaperLib.LowDimTopology.Casson.IsIrreducibleSU2Rep`, `PaperLib.LowDimTopology.Casson.IrreducibleSU2Rep`, `PaperLib.LowDimTopology.Casson.SU2RepConjugate`, `PaperLib.LowDimTopology.Casson.IrreducibleSU2CharacterVariety`: irreducible `SU(2)` representations and their `SU(2)`-conjugacy quotient on `Matrix.specialUnitaryGroup`.
- `PaperLib.LowDimTopology.Casson.IsFintushelSternTriple`, `PaperLib.LowDimTopology.Casson.FintushelSternTriple`: admissible Fintushel–Stern parameter quadruples `(sign, l₁, l₂, l₃)` and their finite cardinality `FintushelSternTriple.card`.
- `PaperLib.LowDimTopology.Casson.brieskornIrreducibleSU2EquivFintushelStern`: explicit bijection between `IrreducibleSU2CharacterVariety (brieskornGroup p q r b q₁ q₂ q₃)` and `FintushelSternTriple p q r b q₁ q₂ q₃`.
- `PaperLib.LowDimTopology.Casson.brieskornCassonInvariant`: representation-count Casson invariant `λ(Σ) = -|R^*(Σ)| / 2`.

**Main results**

- `PaperLib.LowDimTopology.Casson.brieskorn_irreducibleSU2_classCount` and `PaperLib.LowDimTopology.Casson.brieskornSphere_isIntegerHomSph_and_classCount`: exact class count for `Σ(p, q, r)`.
- `PaperLib.LowDimTopology.Casson.fintushelStern_poincareSphere_casson`: closed forms for `Σ(2, 3, 5)`, `Σ(2, 3, 7)`, and `Σ(2, 3, 6k ± 1)`.
- `PaperLib.LowDimTopology.Casson.brieskornCassonInvariant_eq_surgery_and_rokhlin`: agreement with trefoil surgery and Rokhlin lattice invariants.

**Literature-linked results**

- *theorem, close match* — Classification of conjugacy classes of irreducible SU(2) representations of pi_1(Sigma(p, q, r)): each class is determined by a sign and a triple (l_1, l_2, l_3) with 0 &lt; l_i &lt; a_i satisfying parity constraints from the Seifert invariants and the strict spherical triangle inequalities, giving an explicit finite count. (5 declarations; Fintushel & Stern 1990)
- *theorem, close match* — Casson invariant of a Brieskorn homology sphere as lambda(Sigma(p, q, r)) = -|R^*(Sigma)|/2, with the values -1 for Sigma(2, 3, 5) and Sigma(2, 3, 7) and -k for Sigma(2, 3, 6k ± 1); Lean adopts the representation count as the definition. (6 declarations; Fintushel & Stern 1990)

**Sources**: [Fintushel & Stern 1990](https://doi.org/10.1112/plms/s3-61.1.109), *Instanton Homology of Seifert Fibred Homology Three Spheres*; [Saveliev 1999](https://doi.org/10.1515/9783110806359), *Lectures on the Topology of 3-Manifolds*; [Akbulut & McCarthy 1990](https://doi.org/10.1515/9781400860623), *Casson's Invariant for Oriented Homology 3-Spheres: An Exposition*


### Brieskorn Seifert Group Presentations and Integer Homology 3-Spheres

`PaperLib.LowDimTopology.Casson.SU2TraceVarietyBrieskorn.BrieskornSeifertGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Casson/SU2TraceVarietyBrieskorn/BrieskornSeifertGroup.lean) · 24 public theorems · 9 definitions · 578 lines

This module develops the orientable genus-`0`, three-singular-fiber Seifert group presentation of Brieskorn homology 3-spheres `Σ(p, q, r)` under standard Lean axioms.

**Main definitions**

- `PaperLib.LowDimTopology.Casson.BrieskornGen`, `PaperLib.LowDimTopology.Casson.BrieskornRelIdx`, `PaperLib.LowDimTopology.Casson.brieskornRelWord`: generators `x 0, x 1, x 2, h` and defining relators `⁅x j, h⁆ = 1`, `x j ^ aⱼ * h ^ qⱼ = 1`, `x 0 * x 1 * x 2 = h ^ b`.
- `PaperLib.LowDimTopology.Casson.brieskornGroup`: the fundamental group of `Σ(p, q, r)` realized as a `PresentedGroup`, with generators `brieskornGenX`, `brieskornGenH` and universal property `brieskornLift`.
- `PaperLib.LowDimTopology.Casson.brieskornGroupEquivOrientableSeifertGroup`: explicit `MulEquiv` identifying `brieskornGroup p q r b q₁ q₂ q₃` with `TauCeti.OrientableSeifertGroup 0 3 b Fin.elim0 Fin.elim0 ![p, q, r] ![q₁, q₂, q₃]`.
- `PaperLib.LowDimTopology.Casson.BrieskornSeifertNormalized`: Seifert normalization relation `b p q r + q₁ q r + q₂ p r + q₃ p q = -1`.

**Main results**

- `PaperLib.LowDimTopology.Casson.brieskorn_h_mem_center`: centrality of the regular fiber `h`.
- `PaperLib.LowDimTopology.Casson.brieskorn_exists_seifertNormalized`: existence of normalized Seifert invariants for pairwise coprime `p, q, r ≥ 2`.
- `PaperLib.LowDimTopology.Casson.brieskornSphere_pqr_isIntegerHomSph`: triviality of first integral homology `Subsingleton (Group.Abelianization (brieskornGroup p q r b q₁ q₂ q₃))`, specialized to `Σ(2, 3, 5)`, `Σ(2, 3, 7)`, `Σ(2, 3, 6k - 1)`, and `Σ(2, 3, 6k + 1)`.

**Literature-linked results**

- *theorem, close match* — A Seifert manifold over the sphere with pairwise coprime multiplicities p, q, r is an integral homology sphere exactly when its Seifert invariants satisfy b pqr + q_1 qr + q_2 pr + q_3 pq = ±1; such invariants exist and the resulting manifold is the Brieskorn sphere Sigma(p, q, r), whose fundamental group has trivial abelianization. (3 declarations; Neumann & Raymond 1978)

**Sources**: [Orlik 1972](https://doi.org/10.1007/bfb0060329), *Seifert Manifolds*; [Neumann & Raymond 1978](https://doi.org/10.1007/bfb0061699), *Seifert manifolds, plumbing, µ-invariant and orientation reversing maps*; [Saveliev 1999](https://doi.org/10.1515/9783110806359), *Lectures on the Topology of 3-Manifolds*; [Milnor 1975](https://doi.org/10.1515/9781400881512-014), *On the 3-dimensional Brieskorn manifolds M(p, q, r)*


### Casson–Walker Invariants, Dedekind Reciprocity, Continued Fractions, and Splice Additivity

`PaperLib.LowDimTopology.Casson.WalkerDedekindReciprocity.WalkerLensSplice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Casson/WalkerDedekindReciprocity/WalkerLensSplice.lean) · 72 public theorems · 5 definitions · 1,275 lines

Flags: 2 formalization caveats

This module develops the arithmetic and surgery-theoretic foundations of the normalized Casson–Walker invariant for lens spaces, rational Dehn surgeries on knots, and splices along unimodular boundary tori, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- **Dedekind and Rademacher reciprocity**: `dedekindSum_twelveReciprocity`, `dedekindSum_rademacherThreeTerm`, `dedekindSum_twelveReciprocity_rademacherThree`, and the Cauchy–Schwarz extremal bound `abs_dedekindSum_le_one_left`.
- **Lens-space Casson–Walker invariant**: `cassonWalkerLens p q = -GaussSum.dedekindSum q p / 2`, together with its full `@[simp, grind =]` and `_def` API (boundary vanishing, orientation reversal `cassonWalkerLens_neg`, periodicity `cassonWalkerLens_add_mul`, congruence, modular-inverse invariance, unit evaluation, quadratic `-1` vanishing, monotonicity `cassonWalkerLens_antitone_one`, and extremal bound).
- **Continued-fraction formulas for `cassonWalkerLens`**: `cassonWalkerLens_eq_hjExpand` (Hirzebruch–Jung minus continued fraction), `cassonWalkerLens_eq_simpleContFract` (Barden–Boyer–Lines simple continued-fraction alternating sum via `GenContFract.continuant`), and the combined `cassonWalkerLens_continuedFraction_sum`.
- **Conway quadratic coefficient, rational Dehn surgery, splices, and connected sums**: `conwayQuadraticCoeff` (S-equivalence invariance, block-diagonal additivity, and the Alexander second-derivative identity `eval₂_one_second_derivative_alexander`), `cassonWalkerRationalSurgery`, `cassonWalker_orientationReversal`, the periodicity and distance-1 Dehn-surgery Alexander jumps, the Walker–Lescop splice formula `cassonWalkerSplice` and homological splice additivity, `cassonWalker_connectedSum_additivity` (both Seifert block-diagonal and `Sum.elim` finite surgery families), and concrete evaluations on the trefoil, figure-eight, `L(3, 1)`, `L(5, 2)`, and `L(7, 3)`.

**Literature-linked results**

- *theorem, close match* — Dedekind reciprocity law in the cleared form 12(s(h, k) + s(k, h)) = -3 + h/k + k/h + 1/(hk) for coprime positive integers. (2 declarations; Rademacher & Grosswald 1972)
- *theorem, close match* — Rademacher's three-term reciprocity law for Dedekind sums of pairwise coprime positive integers a, b, c, in the cleared form with factor 12. (2 declarations; Rademacher 1954)
- *theorem, close match* — Casson–Walker invariant of lens spaces lambda(L(p, q)) = -s(q, p)/2 and of rational surgeries lambda(K_{p/q}) = lambda(L(p, q)) + (q/2p) Delta_K''(1), written with the Conway coefficient c_2 = Delta_K''(1)/2; Lean takes these closed formulas as definitions on Seifert matrices. (5 declarations; Boyer & Lines 1990)
- *theorem, close match* — Evaluation of the lens space invariant through the simple continued-fraction expansion of p/q as an alternating sum of partial quotients. (2 declarations; Boyer & Lines 1990)
- *theorem, close match* — Sum formula for Casson's invariant of a homology sphere obtained by gluing two knot exteriors along their boundary tori: the invariant is the sum of the Casson invariants of the two 1/n-surgeries determined by the gluing matrix. (1 declaration; Fukuhara & Maruyama 1988)

**Sources**: [Walker 1992](https://doi.org/10.1515/9781400882465), *An Extension of Casson's Invariant*; [Lescop 1996](https://doi.org/10.1515/9781400865154), *Global Surgery Formula for the Casson-Walker Invariant*; [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Rademacher 1954](https://doi.org/10.1215/s0012-7094-54-02140-7), *Generalization of the reciprocity formula for Dedekind sums*; [Boyer & Lines 1990](https://doi.org/10.1515/crll.1990.405.181), *Surgery formulae for Casson's invariant and extensions to homology lens spaces*; [Hirzebruch & Zagier 1974](https://openalex.org/W1538404615), *The Atiyah-Singer Theorem and Elementary Number Theory*; [Fukuhara & Maruyama 1988](https://doi.org/10.3836/tjm/1270133973), *A sum formula for Casson's λ-invariant*


