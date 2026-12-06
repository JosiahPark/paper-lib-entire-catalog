# Torus Skein

Area `PaperLib.KnotTheory.TorusSkein` of DeepMind's PaperLib: 8 modules, 363 public theorems, 125 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 41 | The Frohman–Gelca Torus Skein Algebra and Mapping Class Group Action |
| `ColoredJones` | 37 | Kirby–Melvin Knot Skein Pairings, Framing Twists, and Morton Cabling |
| `GL2Algebra` | 86 | The Queffelec–Wedrich $\mathfrak{gl}_2$-Skein Algebra of the Torus |
| `GL2SolidTorus` | 95 | The Queffelec–Wedrich $\mathfrak{gl}_2$-Skein Algebra of the Solid Torus |
| `LaurentModule` | 32 | The Berest–Samuelson Laurent Module and Solid-Torus Action |
| `LensSpace` | 42 | Lens-Space Gluing Anti-Automorphisms and the Solid-Torus Annihilator |
| `LensSpaceBasis` | 3 | The Hoste–Przytycki Basis Theorem for Lens-Space Skein Modules |
| `LensSpaceReduction` | 27 | Lens-Space Skein Relation Submodules, Symmetries, and Chebyshev Reduction |

### The Frohman–Gelca Torus Skein Algebra and Mapping Class Group Action

`PaperLib.KnotTheory.TorusSkein.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusSkein/Algebra.lean) · 41 public theorems · 15 definitions · 577 lines

This module formalizes the Kauffman bracket skein algebra $K_q(T^2)$ of the thickened two-torus over a commutative ring $R$ at a unit $q \in R^\times$, its unique associative $R$-algebra structure governed by the Frohman–Gelca product-to-sum formula, evaluation of rescaled Chebyshev polynomials of the first kind on curve generators, and the $\mathrm{SL}_2(\mathbb{Z})$ mapping class group action by $R$-algebra automorphisms.

**Main declarations**

- `KnotTheory.torusSkeinRel`, `KnotTheory.TorusSkein`, `KnotTheory.TorusSkein.ofQuotient`, `KnotTheory.TorusSkein.mkQ`, `KnotTheory.TorusSkein.emptyLink`, `KnotTheory.TorusSkein.curve`, `KnotTheory.TorusSkein.meridian`, `KnotTheory.TorusSkein.longitude`, `KnotTheory.TorusSkein.liftLinear`
- `KnotTheory.TorusSkein.mulLeftCurve`, `KnotTheory.TorusSkein.mulBilin`, `KnotTheory.TorusSkein.instRing`, `KnotTheory.TorusSkein.instAlgebra`, `KnotTheory.TorusSkein.curve_mul_curve`, `KnotTheory.TorusSkein.mul_unique`, `KnotTheory.TorusSkein.aeval_chebyshev_C_curve`
- `KnotTheory.TorusSkein.sl2Linear`, `KnotTheory.TorusSkein.sl2AlgHom`, `KnotTheory.TorusSkein.sl2Act`, `KnotTheory.TorusSkein.sl2Act_curve`, `KnotTheory.TorusSkein.algHom_eq_sl2Act`, `KnotTheory.TorusSkein.algEquiv_eq_sl2Act`, `KnotTheory.TorusSkein.sl2Act_neg`, `KnotTheory.TorusSkein.coprimeSL2`, `KnotTheory.TorusSkein.sl2Act_coprimeSL2_longitude`, `KnotTheory.TorusSkein.exists_sl2Act_longitude_eq_curve`

**Literature-linked results**

- *theorem, exact match* — Frohman–Gelca product-to-sum formula (m, l)_T · (u, v)_T = q^{mv-ul}(m+u, l+v)_T + q^{-(mv-ul)}(m-u, l-v)_T, multiplication uniqueness, Chebyshev evaluation, and SL_2(ℤ) equivariance. (4 declarations; Frohman & Gelca 2000)

**Sources**: [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Kirby–Melvin Knot Skein Pairings, Framing Twists, and Morton Cabling

`PaperLib.KnotTheory.TorusSkein.ColoredJones` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusSkein/ColoredJones.lean) · 37 public theorems · 16 definitions · 580 lines

This module formalizes Kirby–Melvin boundary-balanced knot skein pairings on right $K_q(T^2)$ modules and their colored Jones invariants $J_n(K; q)$, the $0$-framed unknot pairing on the Berest–Samuelson Laurent module and its quantum-integer identity, quadratic Casimir framing twist operators $\tau_{q, w}$, and Morton's satellite cabling summation formula for topological cables.

**Main declarations**

- `KnotTheory.IsKnotSkeinPairing`, `KnotTheory.KnotSkeinPairing`, `KnotTheory.KnotSkeinPairing.coloredJones`, `KnotTheory.KnotSkeinPairing.coloredJones_zero`, `KnotTheory.KnotSkeinPairing.coloredJones_one`, `KnotTheory.KnotSkeinPairing.coloredJones_neg`, `KnotTheory.KnotSkeinPairing.rescale`
- `KnotTheory.unknotPairMap`, `KnotTheory.unknotPairing`, `KnotTheory.coloredJones_unknotPairing`, `KnotTheory.coloredJones_unknotPairing_mul_sub`, `KnotTheory.exists_pair_one_not_isKnotSkeinPairing`
- `KnotTheory.laurentFramingScale`, `KnotTheory.framingTwist`, `KnotTheory.framingTwist_chebyshev_S`, `KnotTheory.framingTwist_comp`, `KnotTheory.curveEvalAlgHom`, `KnotTheory.algCablingOp`, `KnotTheory.topCablingOp`, `KnotTheory.cablingIndexSet`, `KnotTheory.topCablingOp_chebyshev_S`, `KnotTheory.cabledColoredJones`, `KnotTheory.cabledColoredJones_eq_sum`, `KnotTheory.cabledColoredJones_unknot_sign_necessary`

**Literature-linked results**

- *theorem, exact match* — Colored Jones unknot evaluation and quadratic Casimir framing twist eigenvalues (-q)^{w(n²-1)} on Chebyshev colorings. (2 declarations; Kirby & Melvin 1991; Berest & Samuelson 2016)
- *theorem, exact match* — Morton's satellite cabling summation formula expressing the colored Jones polynomial of a topological (r, s)-cable in terms of colored Jones values of the companion knot. (2 declarations; Morton 1995)

**Sources**: [Kirby & Melvin 1991](https://doi.org/10.1007/bf01232277), *The 3-manifold invariants of Witten and Reshetikhin-Turaev for sl(2, C)*; [Berest & Samuelson 2016](https://doi.org/10.1112/s0010437x16007314), *Double affine Hecke algebras and generalized Jones polynomials*; [Morton 1995](https://doi.org/10.1017/s0305004100072959), *The coloured Jones function and Alexander polynomial for torus knots*; [Kauffman & Lins 1994](https://doi.org/10.1515/9781400882533), *Temperley-Lieb Recoupling Theory and Invariants of 3-Manifolds*


### The Queffelec–Wedrich $\mathfrak{gl}_2$-Skein Algebra of the Torus

`PaperLib.KnotTheory.TorusSkein.GL2Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusSkein/GL2Algebra.lean) · 86 public theorems · 21 definitions · 1,223 lines

This module formalizes the Queffelec–Wedrich $\mathfrak{gl}_2$-skein algebra $G_t(\mathbb{T})$ of the thickened two-torus over an arbitrary commutative ring $R$ at a unit $t \in R^\times$ (Queffelec–Wedrich, *Quantum Topology* 12 (2021), 129–209).

**Main declarations**

- `KnotTheory.IsPositiveSlope`, `KnotTheory.GL2TorusBasis`, `KnotTheory.GL2TorusSkein`, `KnotTheory.GL2TorusSkein.ofFinsupp`, `KnotTheory.GL2TorusSkein.basis`, `KnotTheory.GL2TorusSkein.wedge`, `KnotTheory.GL2TorusSkein.curveWedge`, `KnotTheory.GL2TorusSkein.curve`, `KnotTheory.GL2TorusSkein.liftLinear`, `KnotTheory.GL2TorusSkein.linearMap_ext`, `KnotTheory.GL2TorusSkein.linearMap_ext_generators`, `KnotTheory.GL2TorusSkein.instNontrivial`
- `KnotTheory.GL2TorusSkein.mulBilin`, `KnotTheory.GL2TorusSkein.mulBilin_assoc`, `KnotTheory.GL2TorusSkein.instRing`, `KnotTheory.GL2TorusSkein.instAlgebra`, `KnotTheory.GL2TorusSkein.curve_mul_curve`, `KnotTheory.GL2TorusSkein.curve_mul_wedge`, `KnotTheory.GL2TorusSkein.wedge_mul_curve`, `KnotTheory.GL2TorusSkein.curve_mul_wedge_neg`, `KnotTheory.GL2TorusSkein.wedge_mul_wedge`, `KnotTheory.GL2TorusSkein.curve_zero_zero_eq`, `KnotTheory.GL2TorusSkein.wedge_zero_zero`, `KnotTheory.GL2TorusSkein.curveWedge_eq_curve_mul_wedge`, `KnotTheory.GL2TorusSkein.wedge_isUnit`
- `KnotTheory.GL2TorusSkein.algHom_ext`, `KnotTheory.GL2TorusSkein.liftAlgHom`, `KnotTheory.GL2TorusSkein.sl2AlgHom`, `KnotTheory.GL2TorusSkein.sl2Act`, `KnotTheory.GL2TorusSkein.antiAlgHom`, `KnotTheory.GL2TorusSkein.antiAct`, `KnotTheory.GL2TorusSkein.antiMap`, `KnotTheory.GL2TorusSkein.antiMapLinear`
- `KnotTheory.GL2TorusSkein.stdCurve`, `KnotTheory.GL2TorusSkein.curve_two_smul`, `KnotTheory.GL2TorusSkein.curve_add_two_smul`, `KnotTheory.GL2TorusSkein.curve_succ_mul`, `KnotTheory.GL2TorusSkein.curve_comm_wedge_self`, `KnotTheory.GL2TorusSkein.curve_smul_comm`

**Literature-linked results**

- *theorem, exact match* — Queffelec–Wedrich defining multiplication relations and Chebyshev recursion in the gl_2-skein algebra G_t(𝕋) on its canonical positive-slope T-basis. (4 declarations; Queffelec & Wedrich 2021)

**Sources**: [Queffelec & Wedrich 2021](https://doi.org/10.4171/qt/148), *Khovanov homology and categorification of skein modules*; [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*


### The Queffelec–Wedrich $\mathfrak{gl}_2$-Skein Algebra of the Solid Torus

`PaperLib.KnotTheory.TorusSkein.GL2SolidTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusSkein/GL2SolidTorus.lean) · 95 public theorems · 29 definitions · 1,269 lines

This module formalizes the commutative Queffelec–Wedrich $\mathfrak{gl}_2$-skein algebra $G_t(S^1 \times \mathbb{D}) \cong R[u, w, w^{-1}]$ of the thickened solid torus over an arbitrary commutative ring $R$, together with its canonical left $G_t(\mathbb{T})$-module structure at any unit $t \in R^\times$, the projection map $\pi : G_t(\mathbb{T}) \to G_t(S^1 \times \mathbb{D})$, and the orientation-reversing right-module twist $G_t(S^1 \times \mathbb{D})_\gamma$ for any integer matrix $\gamma \in M_2(\mathbb{Z})$ with $\det(\gamma) = -1$.

**Main declarations**

- `KnotTheory.GL2SolidTorusSkein`, `KnotTheory.GL2SolidTorusSkein.ofAddMonoidAlgebra`, `KnotTheory.GL2SolidTorusSkein.monomial`, `KnotTheory.GL2SolidTorusSkein.basis`, `KnotTheory.GL2SolidTorusSkein.wedge`, `KnotTheory.GL2SolidTorusSkein.core`, `KnotTheory.GL2SolidTorusSkein.schur`, `KnotTheory.GL2SolidTorusSkein.mem_span_schur_wedge`, `KnotTheory.GL2SolidTorusSkein.chebCore`, `KnotTheory.GL2SolidTorusSkein.chebCore_add_two`, `KnotTheory.GL2SolidTorusSkein.chebCore_mul_chebCore`
- `KnotTheory.GL2LaurentModule`, `KnotTheory.GL2LaurentModule.basisE`, `KnotTheory.GL2LaurentModule.delta`, `KnotTheory.GL2LaurentModule.laurentE1`, `KnotTheory.GL2LaurentModule.laurentE2`, `KnotTheory.GL2LaurentModule.laurentWedgeOp`, `KnotTheory.GL2LaurentModule.laurentCurveOp`, `KnotTheory.GL2LaurentModule.laurentLeftActAlgHom`
- `KnotTheory.GL2SolidTorusSkein.weylEmbed`, `KnotTheory.GL2SolidTorusSkein.weylRetract`, `KnotTheory.GL2SolidTorusSkein.weylRetract_weylEmbed`, `KnotTheory.GL2SolidTorusSkein.weylEmbed_injective`, `KnotTheory.GL2SolidTorusSkein.weylEmbed_weylRetract_laurentAct`
- `KnotTheory.GL2SolidTorusSkein.torusAct`, `KnotTheory.GL2SolidTorusSkein.instModuleGL2TorusSkein`, `KnotTheory.GL2SolidTorusSkein.weylEmbed_smul`, `KnotTheory.GL2SolidTorusSkein.proj`, `KnotTheory.GL2SolidTorusSkein.curve_zero_smul`, `KnotTheory.GL2SolidTorusSkein.wedge_zero_smul`, `KnotTheory.GL2SolidTorusRight`, `KnotTheory.GL2SolidTorusRight.equivSkein`, `KnotTheory.GL2SolidTorusRight.instRightModuleGL2TorusSkein`

**Literature-linked results**

- *theorem, exact match* — Three-term Chebyshev/Schur recurrence for core elements in the solid-torus gl_2-skein algebra G_t(S¹ × 𝔻). (1 declaration; Queffelec & Wedrich 2021)

**Sources**: [Queffelec & Wedrich 2021](https://doi.org/10.4171/qt/148), *Khovanov homology and categorification of skein modules*


### The Berest–Samuelson Laurent Module and Solid-Torus Action

`PaperLib.KnotTheory.TorusSkein.LaurentModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusSkein/LaurentModule.lean) · 32 public theorems · 10 definitions · 456 lines

This module formalizes the Berest–Samuelson Laurent module $M = \bigoplus_{k \in \mathbb{Z}} R \cdot Y^k$ over a commutative ring $R$ at a unit $q \in R^\times$, the quantum torus operators $e_{u,v}$ and their composition law, the right action of the Frohman–Gelca torus skein algebra $K_q(T^2)$ on $M$, the Berest–Samuelson Chebyshev embedding $\iota_{\mathrm{L}} : R[y] \to M$ and retraction $\pi_{\mathrm{L}} : M \to R[y]$, and the induced solid-torus right $K_q(T^2)$-module structure on $R[y]$.

**Main declarations**

- `KnotTheory.LaurentSkeinModule`, `KnotTheory.basisY`, `KnotTheory.deltaY`, `KnotTheory.quantumTorusOp`, `KnotTheory.quantumTorusOp_comp`, `KnotTheory.quantumTorusEquiv`
- `KnotTheory.laurentCurveOp`, `KnotTheory.laurentRightAct`, `KnotTheory.instRightModuleTorusSkeinLaurent`, `KnotTheory.instSMulCommClassRightTorusSkeinLaurent`, `KnotTheory.op_longitude_smul_basisY`
- `KnotTheory.laurentEmbed`, `KnotTheory.laurentRetract`, `KnotTheory.laurentEmbed_chebyshev_S`, `KnotTheory.mem_span_chebyshev_S_nat`, `KnotTheory.laurentRetract_comp_laurentEmbed`, `KnotTheory.solidTorusAct`, `KnotTheory.laurentEmbed_solidTorusAct`, `KnotTheory.instRightModuleTorusSkeinPolynomial`, `KnotTheory.instSMulCommClassRightTorusSkeinPolynomial`

**Literature-linked results**

- *theorem, exact match* — Quantum torus operator composition law and K_q(T²)-equivariance of the Chebyshev embedding of the solid-torus skein module into the Laurent representation. (3 declarations; Berest & Samuelson 2016; Frohman & Gelca 2000)

**Sources**: [Berest & Samuelson 2016](https://doi.org/10.1112/s0010437x16007314), *Double affine Hecke algebras and generalized Jones polynomials*; [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*


### Lens-Space Gluing Anti-Automorphisms and the Solid-Torus Annihilator

`PaperLib.KnotTheory.TorusSkein.LensSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusSkein/LensSpace.lean) · 42 public theorems · 12 definitions · 665 lines

Flags: 2 formalization caveats

This module formalizes the orientation-reversing $\mathrm{GL}_2(\mathbb{Z})$ anti-automorphisms of the Frohman–Gelca torus skein algebra $K_q(T^2)$ over a commutative ring $R$ at a unit $q \in R^\times$, the canonical Bézout gluing matrices for genus-one Heegaard splittings of three-dimensional lens spaces $L(p, s)$, and the Berest–Samuelson two-generator theorem identifying the right annihilator of the empty link in the solid-torus module $R[y]$.

**Main declarations**

- `KnotTheory.TorusSkein.gl2NegLinear`, `KnotTheory.TorusSkein.gl2NegLinear_mul`, `KnotTheory.TorusSkein.gl2NegAct`, `KnotTheory.TorusSkein.lensGluingA`, `KnotTheory.TorusSkein.lensGluingB`, `KnotTheory.TorusSkein.lensGluingMatrix`, `KnotTheory.TorusSkein.det_lensGluingMatrix`, `KnotTheory.TorusSkein.lensInvolutionMatrix`
- `KnotTheory.solidTorusEvalOne`, `KnotTheory.solidTorusAnnihilator`, `KnotTheory.solidTorusAct_chebyshev_S_curve`, `KnotTheory.meridianRelator`, `KnotTheory.twistRelator`, `KnotTheory.solidTorusAnnihilator_eq_rightSpan_two`

**Literature-linked results**

- *theorem, exact match* — Orientation-reversing determinant identity det(lensGluingMatrix p s) = -1 for coprime lens-space parameters (p, s). (1 declaration; Frohman & Gelca 2000; Hoste & Przytycki 1993)
- *theorem, exact match* — Two-generator theorem identifying the right annihilator of the empty link in the solid-torus K_q(T²)-module as the right ideal generated by the meridian and twist relators. (1 declaration; Berest & Samuelson 2016)

**Sources**: [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*; [Hoste & Przytycki 1993](https://doi.org/10.1142/s0218216593000180), *The (2, ∞)-skein module of lens spaces: a generalization of the Jones polynomial*; [Berest & Samuelson 2016](https://doi.org/10.1112/s0010437x16007314), *Double affine Hecke algebras and generalized Jones polynomials*


### The Hoste–Przytycki Basis Theorem for Lens-Space Skein Modules

`PaperLib.KnotTheory.TorusSkein.LensSpaceBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusSkein/LensSpaceBasis.lean) · 3 public theorems · 13 definitions · 1,409 lines

This module proves the Hoste–Przytycki basis theorem (Theorem 4 of Hoste–Przytycki, 1993) for the Kauffman bracket skein module `LensSkeinModule R q p s hcop` of a three-dimensional lens space $L(p, s)$ over an arbitrary commutative ring $R$ at a unit $q \in R^\times$: for every integer $p \ge 1$ and $s \in \mathbb{Z}$ with $\gcd(p, s) = 1$, $K_q(L(p, s))$ is a free $R$-module of rank $\lfloor p / 2 \rfloor + 1$ with Chebyshev basis $\{S_0, \dots, S_{\lfloor p/2 \rfloor}\}$ and monomial basis $\{1, y, \dots, y^{\lfloor p/2 \rfloor}\}$.

**Main declarations**

- `KnotTheory.LensSkeinModule.chebyshevBasis`, `KnotTheory.LensSkeinModule.chebyshevBasis_apply`
- `KnotTheory.LensSkeinModule.monomialBasis`, `KnotTheory.LensSkeinModule.monomialBasis_apply`
- `KnotTheory.LensSkeinModule.instModuleFree`, `KnotTheory.LensSkeinModule.finrank_eq`

**Literature-linked results**

- *theorem, exact match* — Hoste–Przytycki basis theorem: for p ≥ 1 and gcd(p, s) = 1, K_q(L(p, s)) is a free R-module of rank ⌊p/2⌋ + 1. (2 declarations; Hoste & Przytycki 1993)

**Sources**: [Hoste & Przytycki 1993](https://doi.org/10.1142/s0218216593000180), *The (2, ∞)-skein module of lens spaces: a generalization of the Jones polynomial*; [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*


### Lens-Space Skein Relation Submodules, Symmetries, and Chebyshev Reduction

`PaperLib.KnotTheory.TorusSkein.LensSpaceReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TorusSkein/LensSpaceReduction.lean) · 27 public theorems · 9 definitions · 1,094 lines

This module defines the Heegaard and lens-space skein relation submodules inside `Polynomial R`, the quotient Kauffman bracket skein module `LensSkeinModule R q p s hcop` of a three-dimensional lens space $L(p, s)$ over an arbitrary commutative ring $R$ at a unit $q \in R^\times$, the involutive curve symmetries for $L(p, 1)$ and $L(p, -1)$ together with the explicit curve reductions for $L(3, 2)$ and $L(3, -1)$, and the auxiliary Chebyshev combinations `auxH` used to prove the spanning half of the Hoste–Przytycki basis theorem.

**Main declarations**

- `KnotTheory.solidTorusAct_zero_left`, `KnotTheory.solidTorusAct_add_left`, `KnotTheory.solidTorusAct_smul_left`, `KnotTheory.solidTorusAct_add_right`, `KnotTheory.solidTorusAct_smul_right`
- `KnotTheory.heegaardSkeinRel`, `KnotTheory.heegaardSkeinRel_def`, `KnotTheory.mem_heegaardSkeinRel_iff`, `KnotTheory.heegaardSkeinRel_eq_two_generators`, `KnotTheory.heegaardSkeinRel_eq_of_first_col_eq`
- `KnotTheory.lensSkeinRel`, `KnotTheory.lensSkeinRel_def`, `KnotTheory.lensSkeinRel_eq_involution`, `KnotTheory.lensSkeinRel_eq_neg_involution`
- `KnotTheory.LensSkeinModule`, `KnotTheory.LensSkeinModule.mkQ`, `KnotTheory.LensSkeinModule.liftQ`, `KnotTheory.LensSkeinModule.ofPoly`, `KnotTheory.LensSkeinModule.ofCurve`
- `KnotTheory.LensSkeinModule.mkQ_solidTorusAct_curve_one_sub`, `KnotTheory.LensSkeinModule.mkQ_solidTorusAct_curve_one_neg_add`, `KnotTheory.LensSkeinModule.mkQ_solidTorusAct_curve_one_two_three_neg_one`, `KnotTheory.LensSkeinModule.mkQ_chebyshev_S_two_three_two`, `KnotTheory.LensSkeinModule.mkQ_solidTorusAct_curve_one_two_three_two`
- `KnotTheory.LensSkeinModule.auxH`, `KnotTheory.LensSkeinModule.auxH_def`, `KnotTheory.LensSkeinModule.meridian_rel_eq_auxH`, `KnotTheory.LensSkeinModule.twist_rel_eq_auxH`, `KnotTheory.LensSkeinModule.span_chebyshev_eq_top`

**Literature-linked results**

- *theorem, close match* — Chebyshev spanning half of the Hoste–Przytycki basis theorem ({S_0, …, S_{⌊p/2⌋}} spans K_q(L(p, s))), involutive curve symmetries for L(p, ±1), and explicit reductions for L(3, 2) and L(3, -1). (4 declarations; Hoste & Przytycki 1993)

**Sources**: [Hoste & Przytycki 1993](https://doi.org/10.1142/s0218216593000180), *The (2, ∞)-skein module of lens spaces: a generalization of the Jones polynomial*; [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*


