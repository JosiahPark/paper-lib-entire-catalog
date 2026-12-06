# Tangle

Area `PaperLib.KnotTheory.Tangle` of DeepMind's PaperLib: 6 modules, 379 public theorems, 136 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConwayRationalFraction/ConwayRationalTangle` | 137 | Conway Rational Tangles, Continued Fractions, $\mathrm{PSL}_2(\mathbb{Z})$, and Skein Ratios |
| `MontesinosKrebesDetFrac/MontesinosDet` | 70 | Cyclotomic Determinant Fractions, Krebes's Theorem, and Montesinos Link Determinants |
| `MontesinosKrebesDetFrac/TangleBracket` | 31 | Diagrammatic 2-Tangles and Temperley--Lieb Kauffman-Bracket Calculus |
| `RationalTangle/ConwayMutation` | 53 | Algebraic Tangle Connectivity and Conway Mutation |
| `RationalTangle/CrossingMove` | 32 | Continued Fractions, Single-Crossing Moves, and Gordon's Obstruction |
| `RationalTangle/Slope` | 56 | Projective Rational Slopes, Slope Distance, and the $\mathrm{GL}_2(\mathbb{Z})$ Möbius Action |

### Conway Rational Tangles, Continued Fractions, $\mathrm{PSL}_2(\mathbb{Z})$, and Skein Ratios

`PaperLib.KnotTheory.Tangle.ConwayRationalFraction.ConwayRationalTangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Tangle/ConwayRationalFraction/ConwayRationalTangle.lean) · 137 public theorems · 32 definitions · 1,385 lines

Flags: 1 formalization caveat

Conway's $2$-tangle algebra on four ports, continued-fraction words and Montesinos sums, projective slopes $\mathbb{Q} \cup \{\infty\}$, the $\mathrm{PSL}_2(\mathbb{Z})$ pillowcase action, `TangleSkein2 R a ≃ₗ[R] R × R`, specialization at $A_0 = e^{i\pi/4}$, and numerator-closure link determinants for $2$-bridge and Montesinos links. All results use standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`ConwayTangle`, `ConwayClosure`, `tangle`, `applyIntTwists`, `intTangle`, `vIntTangle`, `rationalTangleOfCF`, `conwayPosCFList`, `rationalTangleOfSlope`, `montesinosTangle`, `ConwayTangle.IsRational`, `conwayFraction`, `conwayFraction_applyIntTwists`, `conwayFraction_intTangle`, `conwayFraction_vIntTangle`, `conwayFraction_hsum_intTangle`, `conwayFraction_vsum_vIntTangle`, `conwayFraction_rationalTangleOfCF_cons`, `conwayFraction_rationalTangleOfCF_eq_rtlContinuedFraction`, `conwayFraction_rationalTangleOfCF_eq_slopeInv_cfSlope`, `conwayFraction_rationalTangleOfSlope`, `exists_isRational_conwayFraction_eq`, `conwayTangleConnectivity`, `conwayClosureComponents`, `conwayTangleConnectivity_of_isRational`, `conwayClosureComponents_numerator_of_isRational`, `conwayClosureComponents_denominator_of_isRational`, `conwayTangle_twistRecipAdd_contFraction`, `sl2ZSlopeAction`, `sl2ZSlopeAction_neg_one`, `sl2ZSlopeAction_center_le_ker`, `psl2ZSlopeAction`, `psl2ZSlopeAction_T_zpow`, `psl2ZSlopeAction_T`, `psl2ZSlopeAction_T_inv`, `psl2ZSlopeAction_S`, `psl2ZSlopeAction_injective`, `psl2Z_S_sq`, `psl2Z_ST_cube`, `psl2Z_closure_S_T` …

**Literature-linked results**

- *theorem, exact match* — Continued-fraction twist-and-reciprocal laws for Conway's rational tangle fraction. (1 declaration; Conway 1970)
- *theorem, exact match* — Faithful transitive PSL_2(ℤ) pillowcase action on rational tangle slopes, numerator-closure component parity, eighth-root-of-unity Kauffman skein ratio theorem, and two-bridge determinant formula. (4 declarations; Kauffman & Lambropoulou 2004)
- *theorem, exact match* — Exact numerator-closure determinant formula |(∏ d_i)(e + ∑ q_i)| for Montesinos tangles M(e; q_1, …, q_k). (1 declaration; Burde & Zieschang 2003)

**Sources**: [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Kauffman & Lambropoulou 2004](https://doi.org/10.1016/j.aam.2003.06.002), *On the classification of rational tangles*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Cyclotomic Determinant Fractions, Krebes's Theorem, and Montesinos Link Determinants

`PaperLib.KnotTheory.Tangle.MontesinosKrebesDetFrac.MontesinosDet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Tangle/MontesinosKrebesDetFrac/MontesinosDet.lean) · 70 public theorems · 16 definitions · 1,044 lines

This module specializes the diagrammatic 2-tangle calculus of `PaperLib.KnotTheory.Tangle.MontesinosKrebesDetFrac.TangleBracket` to the primitive eighth root of unity `ζ₈ = exp(iπ/4)` (where the Kauffman loop value `δ = 0` vanishes) and develops Krebes's determinant-fraction divisibility obstruction together with the closed-form determinant formula for Montesinos and pretzel links. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Tangle.zeta8Unit`, `PaperLib.KnotTheory.Tangle.cyc8Conj`, `PaperLib.KnotTheory.Tangle.cyc8NormSq`, `PaperLib.KnotTheory.Tangle.zeta8Complex`: the unit `ζ₈ ∈ (TauCeti.Cyclotomic 8)ˣ`, conjugation automorphism reusing `StarRing (TauCeti.Cyclotomic 8)` via `starRingAut`, coordinate squared norm on `ℤ[ζ₈]`, and complex unit `exp(iπ/4) ∈ ℂˣ`.
- `PaperLib.KnotTheory.Tangle.tangleDetStateVector`, `PaperLib.KnotTheory.Tangle.HasDetFraction`: the `ζ₈`-specialized Kauffman state vector and the determinant-fraction predicate `(u, v) = ζ₈^m • (q, ζ₈² p)`.
- `PaperLib.KnotTheory.Tangle.horizontalTwist`, `PaperLib.KnotTheory.Tangle.rationalTangle`, `PaperLib.KnotTheory.Tangle.ratToCF`, `PaperLib.KnotTheory.Tangle.algebraicTangleTreeToPD`: diagrammatic twist tangles, continued-fraction rational tangles, Euclidean expansion, and diagrammatic realization of `PaperLib.KnotTheory.AlgebraicTangleTree`.
- `PaperLib.KnotTheory.Tangle.linkDeterminant`, `PaperLib.KnotTheory.Tangle.montesinosTangle`, `PaperLib.KnotTheory.Tangle.montesinosLink`, `PaperLib.KnotTheory.Tangle.pretzelLink`: exact link determinant, Montesinos tangles/links, and pretzel links.

**Main results**

- `PaperLib.KnotTheory.Tangle.jonesDelta_zeta8Unit`, `PaperLib.KnotTheory.Tangle.cyc8NormSq_zeta8Unit_zpow_mul`, `PaperLib.KnotTheory.Tangle.norm_complexEmbedding_zeta8_zpow_mul_intCast`: vanishing loop value at `ζ₈`, invariance of `cyc8NormSq` under `ζ₈^m`, and exact complex modulus evaluation.
- `PaperLib.KnotTheory.Tangle.HasDetFraction.hsum`, `PaperLib.KnotTheory.Tangle.HasDetFraction.vsum`, `PaperLib.KnotTheory.Tangle.HasDetFraction.rot90`, `PaperLib.KnotTheory.Tangle.HasDetFraction.mirror`: closure of determinant fractions under tangle operations.
- `PaperLib.KnotTheory.Tangle.rtlContinuedFraction_ratToCF`, `PaperLib.KnotTheory.Tangle.rationalTangle_sl2zAction_continuedFrac_simp`: compatibility of diagrammatic rational tangles with `PaperLib.KnotTheory.rtlContinuedFraction` and the `GL_2(ℤ)` action.
- `PaperLib.KnotTheory.Tangle.krebesTheorem_embeddedTangle_gcdDividesDet`, `PaperLib.KnotTheory.Tangle.krebesTheorem_hasDetFraction_gcdDividesDet`, `PaperLib.KnotTheory.Tangle.krebes_oneThirdSum`: Krebes's gcd-divisibility theorem for embedded 2-tangles and the `T(1/3) +_h T(1/3)` obstruction example with `gcd = 3`.
- `PaperLib.KnotTheory.Tangle.montesinosLink_numeratorClosure_detFormula`, `PaperLib.KnotTheory.Tangle.pretzelLink_detFormula`, `PaperLib.KnotTheory.Tangle.oddPretzel_det_pos`, `PaperLib.KnotTheory.Tangle.pretzelNeg237_det_eq_one`, `PaperLib.KnotTheory.Tangle.pretzel357_oddPretzel_det`: closed-form Montesinos and pretzel determinant formulas, positivity for odd pretzel knots, and evaluations for `(-2, 3, 7)` and `(3, 5, 7)`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Diagrammatic 2-Tangles and Temperley--Lieb Kauffman-Bracket Calculus

`PaperLib.KnotTheory.Tangle.MontesinosKrebesDetFrac.TangleBracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Tangle/MontesinosKrebesDetFrac/TangleBracket.lean) · 31 public theorems · 43 definitions · 1,380 lines

This module develops a diagrammatic 2-tangle calculus `TanglePD` on `TauCeti.PDCode` and evaluates its two-strand Temperley--Lieb (`TL_2`) Kauffman-bracket state vector `(u, v)`:

1. **Perfect matching pair contraction**: recursive contraction of paired boundary points on `TauCeti.PerfectMatching`, preserving total loop counts.
2. **Diagrammatic 2-tangles and `TL_2` bracket calculus**: `TanglePD n`, state connectivity `TanglePD.stateConnectivity`, planarity `TanglePD.IsPlanar`, tangle operations (`hsum`, `vsum`, `rot90`, `mirror`, `numeratorClosure`, `denominatorClosure`, `glueClosure`), the `TL_2` state vector `tangleStateVector` and algebra map `tangleTL2`, and exact `TauCeti.PDCode.kauffmanBracket` composition formulas including Krebes's gluing linearity formula `kauffmanBracket_glueClosure`.

**Public declarations** (extracted from source; the module docstring lists none)

`TanglePD`, `pairingMatching`, `TanglePD.stateConnectivity`, `TanglePD.IsPlanar`, `numeratorClosure`, `denominatorClosure`, `stateLoopCount_numeratorClosure`, `stateLoopCount_denominatorClosure`, `zeroTangle`, `inftyTangle`, `posTwistTangle`, `negTwistTangle`, `TanglePD.mirror`, `TanglePD.rot90`, `TanglePD.hsum`, `TanglePD.vsum`, `glueClosure`, `isPlanar_zeroTangle`, `isPlanar_inftyTangle`, `isPlanar_posTwistTangle`, `isPlanar_negTwistTangle`, `TanglePD.IsPlanar.mirror`, `TanglePD.IsPlanar.rot90`, `TanglePD.IsPlanar.hsum`, `TanglePD.IsPlanar.vsum`, `statePairingCoeff`, `tangleStateVector`, `tangleTL2`, `map_statePairingCoeff`, `map_tangleStateVector`, `tangleStateVector_zeroTangle`, `tangleStateVector_inftyTangle`, `tangleStateVector_posTwistTangle`, `tangleStateVector_negTwistTangle`, `tangleStateVector_rot90`, `tangleStateVector_mirror`, `kauffmanBracket_numeratorClosure`, `kauffmanBracket_denominatorClosure`, `tangleStateVector_hsum`, `tangleTL2_hsum` …

**Literature-linked results**

- *theorem, exact match* — Numerator/denominator closure evaluations and horizontal-sum composition calculus in the Temperley–Lieb TL_2 tangle skein module. (3 declarations; Kauffman 1987; Conway 1970)
- *theorem, exact match* — Krebes's Kauffman-bracket gluing linearity formula ⟨N(T +_h S)⟩ = u(T) ⟨N(S)⟩ + v(T) ⟨D(S)⟩ for embedded planar 2-tangles. (1 declaration; Krebes 1999)

**Sources**: [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Krebes 1999](https://doi.org/10.1142/s0218216599000213), *An obstruction to embedding 4-tangles in links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Algebraic Tangle Connectivity and Conway Mutation

`PaperLib.KnotTheory.Tangle.RationalTangle.ConwayMutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Tangle/RationalTangle/ConwayMutation.lean) · 53 public theorems · 25 definitions · 511 lines

Marked boundary points and fixed-point-free pairings on $2$-string tangles, rational slope pairing $\varpi(\alpha)$, associative commutative horizontal and vertical tangle connectivity monoids, algebraic $2$-tangle trees, Conway's mutation group $\Gamma_0 \cong (\mathbb{Z}/2\mathbb{Z})^2$, its surjective quotient $D_8 \twoheadrightarrow \Gamma_0$, and invariance of connectivity and closed link component counts under Conway mutation. All results are proved using standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.TangleBoundaryPoint`, `PaperLib.KnotTheory.TanglePairing`, `PaperLib.KnotTheory.TanglePairing.partner`, `PaperLib.KnotTheory.TanglePairing.rot90`, `PaperLib.KnotTheory.TanglePairing.hsum`, `PaperLib.KnotTheory.TanglePairing.vsum`: cardinal boundary points and fixed-point-free boundary pairings with quarter-turn rotation and horizontal/vertical sum operations.
- `PaperLib.KnotTheory.slopePairing`: rational slope pairing $\varpi(\alpha) \in \{\mathsf{H}, \mathsf{V}, \mathsf{X}\}$ determined by the parities of $(N(\alpha), D(\alpha))$.
- `PaperLib.KnotTheory.TangleConnectivity`, `PaperLib.KnotTheory.TangleConnectivity.hsum`, `PaperLib.KnotTheory.TangleConnectivity.vsum`, `PaperLib.KnotTheory.TangleConnectivity.rot90`, `PaperLib.KnotTheory.TangleConnectivity.unionComponents`, `PaperLib.KnotTheory.TangleConnectivity.numeratorComponents`, `PaperLib.KnotTheory.TangleConnectivity.denominatorComponents`: tangle connectivity states $(s, \ell)$ with associative commutative sums and gluing/closure component counts.
- `PaperLib.KnotTheory.AlgebraicTangleTree`, `PaperLib.KnotTheory.AlgebraicTangleTree.connectivity`, `PaperLib.KnotTheory.AlgebraicTangleTree.gluingComponents`, `PaperLib.KnotTheory.AlgebraicTangleTree.numeratorComponents`, `PaperLib.KnotTheory.AlgebraicTangleTree.denominatorComponents`, `PaperLib.KnotTheory.AlgebraicTangleTree.mutate`, `PaperLib.KnotTheory.AlgebraicTangleTree.mutantGluingComponents`: inductive syntax of algebraic $2$-tangle trees, connectivity evaluation, and Conway mutation.
- `PaperLib.KnotTheory.ConwayMutation`, `PaperLib.KnotTheory.ConwayMutation.instCommGroup`, `PaperLib.KnotTheory.ConwayMutation.actBoundary`, `PaperLib.KnotTheory.dihedralToConwayMutation`: Conway's Klein four-group $\Gamma_0$, its boundary action, and the quotient $D_8 \twoheadrightarrow \Gamma_0$.

**Main results**

- `PaperLib.KnotTheory.slopePairing_slopeNeg`, `PaperLib.KnotTheory.slopePairing_slopeInv`: behavior of the rational slope pairing under projective slope negation and inversion.
- `PaperLib.KnotTheory.TangleConnectivity.hsum_comm`, `PaperLib.KnotTheory.TangleConnectivity.hsum_assoc`, `PaperLib.KnotTheory.TangleConnectivity.vsum_comm`, `PaperLib.KnotTheory.TangleConnectivity.vsum_assoc`, `PaperLib.KnotTheory.TangleConnectivity.rot90_vsum`, `PaperLib.KnotTheory.TangleConnectivity.rot90_hsum`: commutativity, associativity, and quarter-turn intertwining of horizontal and vertical connectivity sums.
- `PaperLib.KnotTheory.ConwayMutation.actBoundary_partner`: every Conway mutation commutes with every boundary pairing involution.
- `PaperLib.KnotTheory.AlgebraicTangleTree.connectivity_mutate`, `PaperLib.KnotTheory.AlgebraicTangleTree.mutantGluingComponents_eq`, `PaperLib.KnotTheory.AlgebraicTangleTree.numeratorComponents_mutate`, `PaperLib.KnotTheory.AlgebraicTangleTree.denominatorComponents_mutate`: invariance of algebraic tangle connectivity and closed-link component counts under Conway mutation.
- `PaperLib.KnotTheory.dihedralToConwayMutation_r_one`, `PaperLib.KnotTheory.dihedralToConwayMutation_sr_zero`, `PaperLib.KnotTheory.dihedralToConwayMutation_surjective`: generator images and surjectivity of $D_8 \twoheadrightarrow \Gamma_0$.

**Literature-linked results**

- *theorem, close match* — Invariance of algebraic tangle connectivity and closed-link component counts under Conway mutation and the quotient D_8 ↠ Γ_0. (6 declarations; Conway 1970; Lickorish 1997)

**Sources**: [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Kauffman & Lambropoulou 2004](https://doi.org/10.1016/j.aam.2003.06.002), *On the classification of rational tangles*


### Continued Fractions, Single-Crossing Moves, and Gordon's Obstruction

`PaperLib.KnotTheory.Tangle.RationalTangle.CrossingMove` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Tangle/RationalTangle/CrossingMove.lean) · 32 public theorems · 8 definitions · 706 lines

Right-to-left continued fractions on $\mathbb{P}^1(\mathbb{Q}) = \mathbb{Q} \cup \{\infty\}$ (`WithTop ℚ`), elementary and convergent matrices in $\mathrm{GL}_2(\mathbb{Z})$, zero-elimination, $\pm 1$-merge, and canonical same-sign expansions for $|q| > 1$, Kanenobu–Murakami and palindromic continued-fraction classifications of single-crossing moves at $\infty$, and Gordon's cable surgery obstruction. All results are proved using standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.cfStep`, `PaperLib.KnotTheory.cfElemMatrix`, `PaperLib.KnotTheory.rtlContinuedFraction`, `PaperLib.KnotTheory.cfConvergentMatrix`: continued-fraction step operator, elementary and convergent matrices in $\mathrm{GL}_2(\mathbb{Z})$, and right-to-left continued fractions on $\mathbb{Q} \cup \{\infty\}$.
- `PaperLib.KnotTheory.IsSingleCrossingMove`: single-crossing rational tangle move relation on projective rational slopes.

**Main results**

- `PaperLib.KnotTheory.rtlContinuedFraction_eq_smul_top`: matrix-action identity $[L] = C(L) \cdot \infty$.
- `PaperLib.KnotTheory.rtlContinuedFraction_zero_cons`, `PaperLib.KnotTheory.rtlContinuedFraction_middle_zero`, `PaperLib.KnotTheory.rtlContinuedFraction_one_cons`, `PaperLib.KnotTheory.rtlContinuedFraction_neg_one_cons`: leading/interior zero-elimination and $\pm 1$-merge simplification rules.
- `PaperLib.KnotTheory.exists_sameSign_rtlContinuedFraction_of_one_lt_abs`: canonical nonempty same-sign right-to-left continued-fraction expansion for $|q| > 1$.
- `PaperLib.KnotTheory.IsSingleCrossingMove.symm`, `PaperLib.KnotTheory.isSingleCrossingMove_comm`: symmetry of the single-crossing-move relation.
- `PaperLib.KnotTheory.isSingleCrossingMove_top_iff`: Kanenobu–Murakami classification of single-crossing moves at $\infty$.
- `PaperLib.KnotTheory.isSingleCrossingMove_top_iff_palindromic`: palindromic continued-fraction classification of single-crossing moves at $\infty$.
- `PaperLib.KnotTheory.isSingleCrossingMove_one_half_top`, `PaperLib.KnotTheory.isSingleCrossingMove_three_eighths_top`, `PaperLib.KnotTheory.not_isSingleCrossingMove_seven_eighths_top`, `PaperLib.KnotTheory.not_isSingleCrossingMove_two_fifths_top`: concrete positive and negative single-crossing-move witnesses.
- `PaperLib.KnotTheory.gordon_cable_slope_ne`: Gordon's cable surgery slope obstruction.

**Literature-linked results**

- *theorem, exact match* — Matrix action representation and canonical same-sign continued-fraction expansions for rational tangle fractions. (2 declarations; Kauffman & Lambropoulou 2004)
- *theorem, exact match* — Kanenobu–Murakami and palindromic continued-fraction classifications of single-crossing rational tangle moves at ∞ (unknotting-number-one 2-bridge slopes). (2 declarations; Kanenobu & Murakami 1986; Darcy & Sumners 2000)
- *theorem, close match* — Gordon's cable-surgery slope obstruction excluding non-integral cable surgery slopes from integer/trivial distance relations. (1 declaration; Gordon 1983)

**Sources**: [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Kauffman & Lambropoulou 2004](https://doi.org/10.1016/j.aam.2003.06.002), *On the classification of rational tangles*; [Darcy & Sumners 2000](https://doi.org/10.1017/s0305004199004375), *Rational tangle distances on knots and links*; [Kanenobu & Murakami 1986](https://doi.org/10.1090/s0002-9939-1986-0857949-8), *Two-Bridge Knots with Unknotting Number One*; [Gordon 1983](https://doi.org/10.1090/s0002-9947-1983-0682725-0), *Dehn Surgery and Satellite Knots*


### Projective Rational Slopes, Slope Distance, and the $\mathrm{GL}_2(\mathbb{Z})$ Möbius Action

`PaperLib.KnotTheory.Tangle.RationalTangle.Slope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Tangle/RationalTangle/Slope.lean) · 56 public theorems · 12 definitions · 484 lines

Flags: 1 formalization caveat

Coprime homogeneous coordinates $(N(\alpha), D(\alpha))$ on $\mathbb{P}^1(\mathbb{Q}) = \mathbb{Q} \cup \{\infty\}$ (`WithTop ℚ`), integral, half-integral, and proper rational slope predicates, projective slope negation and inversion, projective slope distance $\Delta(\alpha, \beta)$, the distance-preserving $\mathrm{GL}_2(\mathbb{Z})$ Möbius action, and finite-distance normalization to $(\infty, \mathfrak{h}(p, d))$. All results are proved using standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.slopeNum`, `PaperLib.KnotTheory.slopeDen`: canonical coprime homogeneous numerator and denominator on $\mathbb{Q} \cup \{\infty\}$.
- `PaperLib.KnotTheory.homogeneousSlope`: homogeneous slope map $\mathfrak{h}(p, q) \in \mathbb{Q} \cup \{\infty\}$.
- `PaperLib.KnotTheory.IsIntegralSlope`, `PaperLib.KnotTheory.IsHalfIntegralSlope`, `PaperLib.KnotTheory.IsProperRationalSlope`: classification predicates for integral, half-integral, and proper rational projective slopes.
- `PaperLib.KnotTheory.slopeNeg`, `PaperLib.KnotTheory.slopeInv`: projective slope negation and inversion involutions on $\mathbb{Q} \cup \{\infty\}$.
- `PaperLib.KnotTheory.slopeDist`: projective slope distance $\Delta(\alpha, \beta) = |N(\alpha) D(\beta) - N(\beta) D(\alpha)|$.
- `PaperLib.KnotTheory.instSMulGL2WithTopRat`, `PaperLib.KnotTheory.instMulActionGL2WithTopRat`, `PaperLib.KnotTheory.gl2SlopeAction`: the left $\mathrm{GL}_2(\mathbb{Z})$ Möbius action on $\mathbb{Q} \cup \{\infty\}$.

**Main results**

- `PaperLib.KnotTheory.gcd_slopeNum_slopeDen`: coprimality of canonical homogeneous coordinates $(N(\alpha), D(\alpha))$.
- `PaperLib.KnotTheory.homogeneousSlope_slopeNum_slopeDen`: reconstruction $\mathfrak{h}(N(\alpha), D(\alpha)) = \alpha$.
- `PaperLib.KnotTheory.homogeneousSlope_eq_iff`: uniqueness up to simultaneous sign of coprime homogeneous coordinates.
- `PaperLib.KnotTheory.slopeDist_eq_zero`: vanishing of projective slope distance iff slopes coincide.
- `PaperLib.KnotTheory.slopeDist_homogeneousSlope`: determinant formula for projective slope distance on coprime integer pairs.
- `PaperLib.KnotTheory.slopeDist_smul`: invariance of projective slope distance under the $\mathrm{GL}_2(\mathbb{Z})$ Möbius action.
- `PaperLib.KnotTheory.exists_gl2_smul_top_and_homogeneousSlope`: finite-distance normalization of any distinct slope pair $(\alpha, \beta)$ to $(\infty, \mathfrak{h}(p, d))$ with $0 \le p < d$ and $\gcd(p, d) = 1$.

**Literature-linked results**

- *theorem, close match* — Determinant formula for projective slope distance, GL_2(ℤ)-invariance, and normalization of any finite-distance slope pair to (∞, p/d). (3 declarations; Darcy & Sumners 2000; Kauffman & Lambropoulou 2004)

**Sources**: [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Kauffman & Lambropoulou 2004](https://doi.org/10.1016/j.aam.2003.06.002), *On the classification of rational tangles*; [Darcy & Sumners 2000](https://doi.org/10.1017/s0305004199004375), *Rational tangle distances on knots and links*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


