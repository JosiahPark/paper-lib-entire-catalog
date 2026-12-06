# Kauffman

Area `PaperLib.KnotTheory.Kauffman` of DeepMind's PaperLib: 5 modules, 334 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BMWMurakamiCellularTrace/KauffmanAlgebra` | 79 | Birman–Murakami–Wenzl Algebras, Skein Calculus, and Specializations |
| `BMWMurakamiCellularTrace/KauffmanSpec` | 27 | Specializations of BMW Markov Traces: SO(4), Classical Brauer, Two-Strand, and Brandt Q |
| `BMWMurakamiCellularTrace/KauffmanTrace` | 58 | Markov Traces on BMW Algebras, Two-Variable Kauffman Polynomials, and Jones Specialization |
| `BracketJonesTait/KauffmanJonesSpan` | 71 | Kauffman Bracket State Sums, Jones Laurent Skein Theory, and Tait Crossing Minimality |
| `BracketStateSumSpanBound/KauffmanBracketSpan` | 99 | Kauffman Bracket State-Hypercube Combinatorics, Extreme-Degree Span, and Writhe Constraints |

### Birman–Murakami–Wenzl Algebras, Skein Calculus, and Specializations

`PaperLib.KnotTheory.Kauffman.BMWMurakamiCellularTrace.KauffmanAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Kauffman/BMWMurakamiCellularTrace/KauffmanAlgebra.lean) · 79 public theorems · 23 definitions · 1,198 lines

This module constructs the Birman–Murakami–Wenzl (BMW) algebra `BMWAlgebra R r z δ n` over an arbitrary commutative ring `R`, establishes its Kauffman skein and delooping calculus, constructs its braid group representation and two-strand three-eigenvalue representation, and builds the classical Brauer limit (`r = 1, z = 0`) and the Temperley–Lieb specialization (`r = -A ^ 3, z = A - A⁻¹, δ = -(A ^ 2 + A⁻²)`).

**Main definitions**

- `PaperLib.KnotTheory.BMWTangleJonesRoots.BMWAlgebra`: BMW algebra via `RingQuot` on the free `R`-algebra.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.BMWAlgebra.braidHom`: braid group representation `BraidGroup n →* (BMWAlgebra R r z δ n)ˣ`.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.BMWAlgebra.threeEigenvalueRep`: three-eigenvalue two-strand representation.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.toBrauerAlgebra`: classical Brauer limit (`r = 1, z = 0`).
- `PaperLib.KnotTheory.BMWTangleJonesRoots.bmwToBrauerAlgEquivOfLeTwo`: Brauer equivalence for `n ≤ 2`.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.toTemperleyLieb`: Temperley–Lieb quotient.

**Main results**

- `PaperLib.KnotTheory.BMWTangleJonesRoots.bmwAlgebra_kauffmanSkein_deloopingLaw`: skein, delooping, and tangle identities together with the cubic eigenvalue factorization.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.bmwAlgebra_toBrauerAlgebra_classicalLimit`: surjectivity of the Brauer specialization for all `n` and bijectivity (algebra isomorphism) for `n ≤ 2`.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.toTemperleyLieb_surjective`: surjectivity of the Temperley–Lieb specialization for all `n`.

**Literature-linked results**

- *theorem, exact match* — Defines the Birman-Wenzl-Murakami algebra BMW_n(r, z, delta) with braiding generators g_i, Kauffman hooks e_i, and inverses g_i^{-1}. (4 declarations; Birman & Wenzl 1989; Murakami 1987)
- *theorem, exact match* — Defining BMW relations, universal property, braid representation, and surjective specialization to Temperley-Lieb. (6 declarations; Birman & Wenzl 1989; Murakami 1987; Kauffman 1990)

**Sources**: [Birman & Wenzl 1989](https://doi.org/10.1090/s0002-9947-1989-0992598-x), *Braids, link polynomials and a new algebra*; [Murakami 1987](https://doi.org/10.18910/4549), *The Kauffman polynomial of links and representation theory*; [Kauffman 1990](https://doi.org/10.1090/s0002-9947-1990-0958895-7), *An Invariant of Regular Isotopy*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Specializations of BMW Markov Traces: SO(4), Classical Brauer, Two-Strand, and Brandt Q

`PaperLib.KnotTheory.Kauffman.BMWMurakamiCellularTrace.KauffmanSpec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Kauffman/BMWMurakamiCellularTrace/KauffmanSpec.lean) · 27 public theorems · 10 definitions · 1,098 lines

Develops specializations of Birman–Murakami–Wenzl (BMW) Markov traces over arbitrary commutative rings unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Kauffman.toSO4Algebra`: tensor-square `SO(4)` algebra homomorphism from `BMWAlgebra R (A ^ 6) (A ^ 2 - A⁻²) ((A ^ 2 + A⁻²) ^ 2) n` into `TemperleyLieb R (-(A ^ 2 + A⁻²)) n ⊗[R] TemperleyLieb R (-(A ^ 2 + A⁻²)) n`.
- `PaperLib.KnotTheory.Kauffman.so4BMWTrace`: `SO(4)` tensor-square BMW Markov trace.
- `PaperLib.KnotTheory.Kauffman.brauerTwoBMWTrace`: truncated two-strand classical Brauer BMW Markov trace at `r = 1, z = 0`.
- `PaperLib.KnotTheory.Kauffman.twoStrandCoeff`: closed-form `(1, g₀, e₀)` coefficients of `(gUnit 0) ^ m` in `BMWAlgebra R r z δ 2`.
- `PaperLib.KnotTheory.Kauffman.kauffmanTwoStrand`: universal two-variable Kauffman Laurent polynomial of two-strand torus links `T(2, m)` in `LaurentPolynomial (ℤ[T;T⁻¹])`.

**Main results**

- `PaperLib.KnotTheory.Kauffman.dubrovnikTraceInv_so4BMWTrace`, `PaperLib.KnotTheory.Kauffman.dubrovnikTraceInv_so4BMWTrace_eq_jonesTrace_sq`: the `SO(4)` trace invariant equals the square of the Temperley–Lieb / Jones trace invariant.
- `PaperLib.KnotTheory.Kauffman.eq_brauerTwoBMWTrace_of_le_two`, `PaperLib.KnotTheory.Kauffman.dubrovnikTraceInvUpTo_brauerTwoBMWTrace_sigma_zpow`: scalar uniqueness and two-strand evaluation of the classical Brauer trace.
- `PaperLib.KnotTheory.Kauffman.kauffmanOfTrace_twoStrand`: closed-form identification of `kauffmanOfTrace` with `kauffmanTwoStrand` on all two-strand torus links `T(2, m)`.
- `PaperLib.KnotTheory.Kauffman.brandtQSpecialization`: Brandt–Lickorish–Millett–Ho `Q`-polynomial axioms at `a = 1` and the primitive sixth-root Jones identity.
- `PaperLib.KnotTheory.Kauffman.kauffmanTwoVar_specializesTo_jonesBrandtQPoly`: unified specialization theorem assembling the Jones, `SO(4)`, two-strand Brauer, Brandt `Q`, and two-strand torus link evaluations.

**Literature-linked results**

- *theorem, narrower than source* — SO(4) homomorphism into TL tensor TL and proof that the resulting Dubrovnik/BMW trace specializes to the squared Jones trace. (3 declarations; Murakami 1987; Birman & Wenzl 1989; Kauffman 1990)
- *theorem, narrower than source* — Two-strand Brauer specialization (r = 1, z = 0) of the BMW Markov trace. (2 declarations; Brauer 1937; Birman & Wenzl 1989)
- *theorem, exact match* — Brandt-Lickorish-Millett Q-polynomial specialization (r = 1) of the two-variable Kauffman invariant and 2-strand formulas. (3 declarations; Brandt, Lickorish & Millett 1986; Kauffman 1990; Lickorish 1997)

**Sources**: [Birman & Wenzl 1989](https://doi.org/10.1090/s0002-9947-1989-0992598-x), *Braids, link polynomials and a new algebra*; [Murakami 1987](https://doi.org/10.18910/4549), *The Kauffman polynomial of links and representation theory*; [Kauffman 1990](https://doi.org/10.1090/s0002-9947-1990-0958895-7), *An Invariant of Regular Isotopy*; [Brandt, Lickorish & Millett 1986](https://doi.org/10.1007/bf01388747), *A polynomial invariant for unoriented knots and links*; [Brauer 1937](https://doi.org/10.2307/1968843), *On Algebras Which are Connected with the Semisimple Continuous Groups*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Markov Traces on BMW Algebras, Two-Variable Kauffman Polynomials, and Jones Specialization

`PaperLib.KnotTheory.Kauffman.BMWMurakamiCellularTrace.KauffmanTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Kauffman/BMWMurakamiCellularTrace/KauffmanTrace.lean) · 58 public theorems · 12 definitions · 884 lines

Develops `BMWMarkovTrace` / `BMWMarkovTraceUpTo` on `BMWAlgebra R r z δ n`, constructs the writhe-normalized Dubrovnik (`dubrovnikTraceInv`, `dubrovnikOfTrace`) and two-variable Kauffman (`kauffmanOfTrace`) link invariants with Markov invariance and four-term skein identities, and proves specialization to the Temperley–Lieb trace (`tlBMWTrace`) and the Jones polynomial (`dubrovnikTraceInv_tlBMWTrace`, `kauffmanOfTrace_tlBMWTrace`). All constructions and proofs hold unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.BMWTangleJonesRoots.BMWMarkovTrace`: Markov trace on the full tower of Birman–Murakami–Wenzl algebras `BMWAlgebra R r z δ n`.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.BMWMarkovTraceUpTo`: truncated BMW Markov trace up to `N` strands.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.dubrovnikTraceInv`, `PaperLib.KnotTheory.BMWTangleJonesRoots.dubrovnikOfTrace`: writhe-normalized Dubrovnik invariant of a Markov braid.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.kauffmanOfTrace`: signed two-variable Kauffman `F`-polynomial link invariant.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.tlBMWTrace`: Temperley–Lieb Markov trace on the BMW tower.

**Main results**

- `PaperLib.KnotTheory.BMWTangleJonesRoots.dubrovnikTraceInv_eq_of_markovEquiv`, `PaperLib.KnotTheory.BMWTangleJonesRoots.kauffmanOfTrace_eq_of_markovEquiv`: Markov invariance of the Dubrovnik and Kauffman trace invariants.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.kauffmanOfTrace_skein`: four-term Kauffman skein identity.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.eq_tlBMWTrace_of_factors`: uniqueness of BMW Markov traces factoring through `toTemperleyLieb`.
- `PaperLib.KnotTheory.BMWTangleJonesRoots.dubrovnikTraceInv_tlBMWTrace`, `PaperLib.KnotTheory.BMWTangleJonesRoots.kauffmanOfTrace_tlBMWTrace`: recovery of the Jones trace and closure Jones polynomial.

**Literature-linked results**

- *theorem, broader than source* — Axiomatizes full and bounded-strand BMW Markov traces and defines writhe-normalized Dubrovnik and signed Kauffman link invariants. (5 declarations; Birman & Wenzl 1989; Murakami 1987; Kauffman 1990)
- *theorem, exact match* — Temperley-Lieb specialization of BMW Markov traces recovering the Jones polynomial specialization of the Kauffman/Dubrovnik invariant. (4 declarations; Birman & Wenzl 1989; Kauffman 1990; Lickorish 1997)

**Sources**: [Birman & Wenzl 1989](https://doi.org/10.1090/s0002-9947-1989-0992598-x), *Braids, link polynomials and a new algebra*; [Murakami 1987](https://doi.org/10.18910/4549), *The Kauffman polynomial of links and representation theory*; [Kauffman 1990](https://doi.org/10.1090/s0002-9947-1990-0958895-7), *An Invariant of Regular Isotopy*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Kauffman Bracket State Sums, Jones Laurent Skein Theory, and Tait Crossing Minimality

`PaperLib.KnotTheory.Kauffman.BracketJonesTait.KauffmanJonesSpan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Kauffman/BracketJonesTait/KauffmanJonesSpan.lean) · 71 public theorems · 17 definitions · 1,420 lines

This module develops the universal integer Kauffman bracket `⟨D⟩ ∈ ℤ[A, A⁻¹]`, the writhe-normalized Jones Laurent polynomial `X(D) = (-A³)^{-w(D)} ⟨D⟩`, and the Kauffman–Murasugi–Thistlethwaite span and Tait crossing-minimality theorems for planar diagram codes in `namespace PaperLib.KnotTheory.QuandleKauffmanSurface`.

**Main definitions**

- `PaperLib.KnotTheory.QuandleKauffmanSurface.kauffmanBracket`: the integer Kauffman bracket `⟨D⟩ ∈ ℤ[A, A⁻¹]` (with Laurent generator `T = A`) on unoriented `n`-crossing PD-codes.
- `PaperLib.KnotTheory.QuandleKauffmanSurface.normalizedJonesLaurent`: the writhe-normalized Kauffman bracket `X(D) = (-A³)^{-w(D)} ⟨D⟩ ∈ ℤ[A, A⁻¹]` on oriented `n`-crossing PD-codes.

**Main results**

- **State sum, unoriented skein, and regular isotopy**: `kauffmanBracket_eq_stateSum` expresses `⟨D⟩` as the `2^n`-term sum over A/B smoothing states `s : Fin n → Bool` with weights `A^{#A(s) - #B(s)}` and loop factor `(-A² - A⁻²)^{|s| - 1}`; `kauffmanBracket_insertCrossing` proves the unoriented skein identity; `kauffmanBracket_reidemeisterOne_pos` and `kauffmanBracket_reidemeisterOne_neg` establish the writhe-twist laws `(-A³)^{±1}`; `kauffmanBracket_insertClasp`, `kauffmanBracket_insertCircleClasp`, `kauffmanBracket_adjoinTwoCircleClasp`, `kauffmanBracket_reidemeisterThree`, and `kauffmanBracket_regularEquiv` establish full regular isotopy invariance; and `kauffmanBracket_mirror` proves mirror duality `⟨D*⟩(A) = ⟨D⟩(A⁻¹)`.
- **Writhe-normalized Jones Laurent polynomial and `t = A^{-4}` specialization**: `normalizedJonesLaurent_eq_writhe_mul` and `eval₂_jonesPolynomial_eq_normalizedJonesLaurent` relate `X(D)` to the writhe-normalized bracket and the `t^{1/2} = A^{-2}` (`t = A^{-4}`) substitution of `D.jonesPolynomial`, alongside exact evaluations on the unknot, right-handed trefoil, and figure-eight knot.
- **Reidemeister invariance, oriented skein relation, and chirality**: `jonesLaurent_reidemeisterInv_skein` (and its component theorems) proves full Reidemeister I–III invariance of `X(D)`, the oriented skein relation `A⁴ X(D₊) - A⁻⁴ X(D₋) = (A⁻² - A²) X(D₀)`, mirror chirality `X(D*)(A) = X(D)(A⁻¹)`, non-amphicheirality of the right-handed trefoil, and amphicheirality of the figure-eight knot.
- **Kauffman–Murasugi–Thistlethwaite span and Tait's first conjecture**: `kauffmanMurasugi_alternatingSpan` (and its component theorems) establishes the exact span `4n` for connected reduced planar alternating diagrams, the adequate span formula `2n + 2(s_A(D) + s_B(D) - 2)`, Tait's first crossing-number conjecture (`n ≤ m` for any Reidemeister equivalent `D'` with at most one component), crossing minimality of the trefoil (`3 ≤ m`) and figure-eight knot (`4 ≤ m`), and sharpness witnesses showing failure when reducedness or planarity is dropped.

**Literature-linked results**

- *theorem, close match* — Kauffman bracket and writhe-normalized Jones polynomial over PDCode using T = A^{-1} (so t = T^4 = A^{-4}). (2 declarations; Kauffman 1987; Lickorish 1997)
- *theorem, exact match* — Adequate diagram span, Kauffman-Murasugi-Thistlethwaite span theorem (span = 4n for connected reduced planar alternating diagrams), and Tait's first conjecture on crossing minimality. (7 declarations; Kauffman 1987; Murasugi 1987; Thistlethwaite 1987; Lickorish 1997)
- *theorem, narrower than source* — Minimum-crossing witnesses for trefoil and figure-eight knots plus sharpness counterexamples for reducedness and planarity hypotheses. (4 declarations; Kauffman 1987; Murasugi 1987; Lickorish 1997)

**Sources**: [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Murasugi 1987](https://doi.org/10.1016/0040-9383(87)90058-9), *Jones polynomials and classical conjectures in knot theory*; [Thistlethwaite 1987](https://doi.org/10.1016/0040-9383(87)90003-6), *A spanning tree expansion of the Jones polynomial*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Kauffman Bracket State-Hypercube Combinatorics, Extreme-Degree Span, and Writhe Constraints

`PaperLib.KnotTheory.Kauffman.BracketStateSumSpanBound.KauffmanBracketSpan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Kauffman/BracketStateSumSpanBound/KauffmanBracketSpan.lean) · 99 public theorems · 17 definitions · 1,416 lines

This module develops the Boolean state-hypercube combinatorics `(Fin n → Bool)` underlying the Kauffman bracket state sum of planar-diagram codes, derives regular-isotopy invariance and universal span bounds including the Kauffman–Murasugi–Thistlethwaite equality and minimal crossing-number theorem, and proves the normalized-bracket writhe-twist, mirror-conjugation, and amphicheiral writhe-constraint identities under standard Lean axioms.

**Main declarations**

- `PaperLib.KnotTheory.AlternatingKauffmanAlex.allAState`, `allBState`, `flipState`, `stateHammingDist`, `stateSignedSum`, `stateMaxExp`, `stateMinExp`: state-hypercube coordinates, signed-sum exponents, and per-state extremal exponent bounds.
- `PaperLib.KnotTheory.AlternatingKauffmanAlex.stateMaxExp_flipState_le_of_true`, `stateMaxExp_le_allAState`, `allBState_le_stateMinExp`, `stateMaxExp_le_sub_four_of_isPlusAdequate`, `allBState_add_four_le_stateMinExp_of_isMinusAdequate`: state-hypercube monotonicity and strict degree drop on adequate diagrams.
- `PaperLib.KnotTheory.AlternatingKauffmanAlex.kauffmanStateSum_reidemeisterTwoThree_inv`, `kauffmanBracket_reidemeisterTwo_insertClasp`, `kauffmanBracket_reidemeisterTwo_insertCircleClasp`, `kauffmanBracket_reidemeisterTwo_adjoinTwoCircleClasp`, `kauffmanBracket_reidemeisterThree_inv`, `kauffmanBracket_regularEquiv_inv`, `kauffmanBracket_reidemeisterOne_twist`, `kauffmanBracket_reidemeisterOne_adjoinKink`, `kauffmanBracket_unknot_norm`, `kauffmanBracket_adjoinCircle_mul`, `kauffmanBracket_disjointUnion_mul`, `kauffmanBracket_one_unit_eq`: R2, R3, regular-isotopy invariance, R1 framing factor, loop/disjoint-union normalizations, and `a = 1` specialization.
- `PaperLib.KnotTheory.AlternatingKauffmanAlex.kauffmanBracket_spanLeFourCrossings_altEq`: universal span bounds, adequate equality, and alternating reduced planar equality (plus KMT crossing minimality).
- `PaperLib.KnotTheory.AlternatingKauffmanAlex.normalizedBracket_writheTwist_mirrorConj`: normalized Kauffman bracket writhe twist, mirror conjugation, R1 and ambient isotopy invariance, exact normalized extremal degrees, the amphicheiral writhe identity `3 * D.writhe = s_A - s_B`, balanced amphicheiral writhe vanishing, and the mod-3 chirality obstruction.
- Concrete witnesses on `rightHandedTrefoilPDCode`, `PDCode.kink`, `OrientedPDCode.positiveKink`, `hopfLinkClosure`, and `figureEightClosure`.

**Literature-linked results**

- *theorem, exact match* — All-A and all-B smoothing states of an unoriented planar diagram. (2 declarations; Kauffman 1987; Lickorish 1997)
- *theorem, exact match* — Extremal exponent and nonvanishing leading/trailing coefficient lemmas for plus/minus-adequate diagrams, Kauffman bracket span bounds and alternating equality, and figure-eight amphicheirality. (8 declarations; Kauffman 1987; Murasugi 1987; Thistlethwaite 1987; Lickorish 1997)

**Sources**: [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Murasugi 1987](https://doi.org/10.1016/0040-9383(87)90058-9), *Jones polynomials and classical conjectures in knot theory*; [Thistlethwaite 1987](https://doi.org/10.1016/0040-9383(87)90003-6), *A spanning tree expansion of the Jones polynomial*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


