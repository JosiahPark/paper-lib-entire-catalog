# Punctured Torus Skein

Area `PaperLib.KnotTheory.PuncturedTorusSkein` of DeepMind's PaperLib: 8 modules, 221 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 54 | The Once-Punctured Torus Skein Algebra and Puncture Filling |
| `ChebyshevBasis` | 10 | The Chebyshev--Peripheral Basis $\mathcal{M}_T$ and $\eta$-Divisibility |
| `ChebyshevCurves` | 20 | Chebyshev-Threaded Curves in $K_A(\Sigma_{1,1})$ |
| `ChebyshevLeading` | 15 | PBW Leading Terms of Chebyshev Curves in $K_A(\Sigma_{1,1})$ |
| `CoordSpan` | 23 | Coordinate Bifiltration of $K_A(\Sigma_{1,1})$ |
| `MappingClass` | 47 | Mapping Class Group Action on $K_A(\Sigma_{1,1})$ |
| `PBW` | 16 | Unconditional PBW Basis and Filtration for the Once-Punctured Torus Skein Algebra |
| `Symmetries` | 36 | Reflection, Opposition, and Reverse Symmetries of $K_A(\Sigma_{1,1})$ |

### The Once-Punctured Torus Skein Algebra and Puncture Filling

`PaperLib.KnotTheory.PuncturedTorusSkein.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PuncturedTorusSkein/Algebra.lean) · 54 public theorems · 21 definitions · 841 lines

This module formalizes the Kauffman bracket skein algebra $K_A(\Sigma_{1,1})$ of the once-punctured torus over an arbitrary commutative ring $R$ with unit parameter $A \in R^\times$ (`KnotTheory.PuncturedTorusSkein R A`), its universal properties, centrality of the Casimir element $w$ and $\eta = \partial + A^2 + A^{-2}$, and the puncture-filling homomorphism onto the Frohman--Gelca closed-torus skein algebra $K_A(T^2)$.

**Main declarations**

- `KnotTheory.PuncturedTorusSkein.qCommutator`, `KnotTheory.PuncturedTorusSkein.qDiffSq`, `KnotTheory.PuncturedTorusSkein.casimirExpr`: $A$-commutator $[u, v]_A = A u v - A^{-1} v u$, quantum difference $A^2 - A^{-2}$, and Casimir polynomial.
- `KnotTheory.PuncturedTorusSkein`, `KnotTheory.PuncturedTorusSkein.Generator`, `KnotTheory.PuncturedTorusSkein.Rel`: Bullock--Przytycki seven-generator presentation of $K_A(\Sigma_{1,1})$.
- `KnotTheory.PuncturedTorusSkein.x`, `KnotTheory.PuncturedTorusSkein.y`, `KnotTheory.PuncturedTorusSkein.z`, `KnotTheory.PuncturedTorusSkein.zAlt`, `KnotTheory.PuncturedTorusSkein.yAlt`, `KnotTheory.PuncturedTorusSkein.xAlt`, `KnotTheory.PuncturedTorusSkein.boundaryLoop`, `KnotTheory.PuncturedTorusSkein.w`, `KnotTheory.PuncturedTorusSkein.eta`: curve generators, Casimir element $w$, and shifted peripheral element $\eta = \partial + A^2 + A^{-2}$.
- `KnotTheory.PuncturedTorusSkein.lift`, `KnotTheory.PuncturedTorusSkein.liftOfTriple`, `KnotTheory.PuncturedTorusSkein.liftSemilinear`, `KnotTheory.PuncturedTorusSkein.hom_ext`, `KnotTheory.PuncturedTorusSkein.algEquiv_ext`, `KnotTheory.PuncturedTorusSkein.ringHom_ext`, `KnotTheory.PuncturedTorusSkein.induction`: universal properties, semilinear lifts, extensionality, and structural induction.
- `KnotTheory.PuncturedTorusSkein.commute_w`, `KnotTheory.PuncturedTorusSkein.w_mem_center`, `KnotTheory.PuncturedTorusSkein.commute_boundaryLoop`, `KnotTheory.PuncturedTorusSkein.boundaryLoop_mem_center`, `KnotTheory.PuncturedTorusSkein.commute_eta`, `KnotTheory.PuncturedTorusSkein.eta_mem_center`: centrality of $w$, $\partial$, and $\eta$.
- `KnotTheory.PuncturedTorusSkein.fillPunctureAlgHom`: canonical puncture-filling homomorphism $\iota \colon K_A(\Sigma_{1,1}) \toₐ[R] K_A(T^2)$ killing $\eta$.

**Literature-linked results**

- *theorem, exact match* — Cyclic A-commutator relations, boundary-loop Casimir identity, and centrality of w, ∂, and η in K_A(Σ_{1,1}). (8 declarations; Bullock & Przytycki 2000)

**Sources**: [Bullock & Przytycki 2000](https://doi.org/10.1090/s0002-9939-99-05043-1), *Multiplicative structure of Kauffman bracket skein module quantizations*; [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*


### The Chebyshev--Peripheral Basis $\mathcal{M}_T$ and $\eta$-Divisibility

`PaperLib.KnotTheory.PuncturedTorusSkein.ChebyshevBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PuncturedTorusSkein/ChebyshevBasis.lean) · 10 public theorems · 4 definitions · 477 lines

Flags: 1 formalization caveat

This module deduces from the unit-diagonal PBW triangularity in `PaperLib.KnotTheory.PuncturedTorusSkein.ChebyshevLeading` that the Chebyshev--peripheral family $\mathcal{M}_T = \{\eta^k\} \cup \{\eta^k \binom{p}{q}_T \mid (p, q) \in H \setminus \{(0,0)\}\}$ forms an unconditional free $R$-module basis `mtBasis` of `KnotTheory.PuncturedTorusSkein R A` over any commutative ring $R$ and unit $A \in R^\times$, characterizes membership in `coordSpan A a b` via $\mathcal{M}_T$-coordinates, proves $\eta$-regularity and $\ker(\mathrm{fillPunctureAlgHom}) = \eta \cdot K_A(\Sigma_{1,1})$, and constructs the canonical degree-decreasing $R$-linear exact division operator `divEta`.

**Main declarations**

- `KnotTheory.PuncturedTorusSkein.mtBasis`, `KnotTheory.PuncturedTorusSkein.mtBasis_apply`, `KnotTheory.PuncturedTorusSkein.mem_coordSpan_mtBasis_iff`: unconditional $\mathcal{M}_T$ basis and $\mathcal{M}_T$-coordinate characterization of `coordSpan A a b`.
- `KnotTheory.PuncturedTorusSkein.divEta`, `KnotTheory.PuncturedTorusSkein.divEta_eta_mul`, `KnotTheory.PuncturedTorusSkein.eta_mul_cancel`, `KnotTheory.PuncturedTorusSkein.fillPunctureAlgHom_surjective`, `KnotTheory.PuncturedTorusSkein.eta_mul_divEta`, `KnotTheory.PuncturedTorusSkein.mem_ker_fillPunctureAlgHom_iff`, `KnotTheory.PuncturedTorusSkein.divEta_mem_coordSpan`: canonical exact division by $\eta$, $\eta$-regularity, surjectivity and kernel of puncture-filling, and degree-decreasing coordinate bounds.

**Literature-linked results**

- *theorem, close match* — Coordinate-span support characterization, regularity of η, and surjectivity of puncture filling K_A(Σ_{1,1}) → K_A(T^2) with principal kernel (η). (5 declarations; Bullock & Przytycki 2000; Frohman & Gelca 2000)

**Sources**: [Thurston 2014](https://doi.org/10.1073/pnas.1313070111), *Positive basis for surface skein algebras*; [Bousseau 2022](https://doi.org/10.1007/s00220-022-04512-9), *Strong Positivity for the Skein Algebras of the 4-Punctured Sphere and of the 1-Punctured Torus*; [Bullock & Przytycki 2000](https://doi.org/10.1090/s0002-9939-99-05043-1), *Multiplicative structure of Kauffman bracket skein module quantizations*; [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*


### Chebyshev-Threaded Curves in $K_A(\Sigma_{1,1})$

`PaperLib.KnotTheory.PuncturedTorusSkein.ChebyshevCurves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PuncturedTorusSkein/ChebyshevCurves.lean) · 20 public theorems · 2 definitions · 583 lines

This module defines the Chebyshev-threaded curve elements `torusCurve` ($\binom{p}{q}_T$) and `torusCurvePrime` ($\binom{p}{q}_{T'}$) in `KnotTheory.PuncturedTorusSkein R A`, establishes their $\mathrm{SL}(2, \mathbb{Z})$-equivariance, Chebyshev cabling identities, and puncture-filling image in `KnotTheory.TorusSkein R A`, and proves exact Frohman--Gelca product-to-sum formulas for parallel ($p s - r q = 0$) and once-intersecting ($|p s - r q| = 1$) pairs.

**Main declarations**

- `KnotTheory.PuncturedTorusSkein.torusCurve`: the Chebyshev curve $\binom{p}{q}_T = C_{\gcd(p,q)}(\gamma(y)) \in K_A(\Sigma_{1,1})$.
- `KnotTheory.PuncturedTorusSkein.sl2Act_torusCurve`, `KnotTheory.PuncturedTorusSkein.aeval_chebyshev_C_torusCurve`, `KnotTheory.PuncturedTorusSkein.fillPunctureAlgHom_torusCurve`: equivariance, cabling, and puncture-filling formulas.
- `KnotTheory.PuncturedTorusSkein.torusCurve_mul_det_zero`, `KnotTheory.PuncturedTorusSkein.torusCurve_mul_det_one`: zero-discrepancy multiplication for $|p s - r q| \in \{0, 1\}$.
- `KnotTheory.PuncturedTorusSkein.torusCurvePrime`: modified Chebyshev curve $\binom{p}{q}_{T'}$ normalized to $1$ at $(0, 0)$.

**Literature-linked results**

- *theorem, exact match* — SL(2, ℤ)-equivariance, Chebyshev cabling, puncture-filling image, and exact Frohman–Gelca product-to-sum formulas for |ps - rq| ∈ {0, 1}. (5 declarations; Frohman & Gelca 2000)

**Sources**: [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*; [Thurston 2014](https://doi.org/10.1073/pnas.1313070111), *Positive basis for surface skein algebras*; [Bousseau 2022](https://doi.org/10.1007/s00220-022-04512-9), *Strong Positivity for the Skein Algebras of the 4-Punctured Sphere and of the 1-Punctured Torus*


### PBW Leading Terms of Chebyshev Curves in $K_A(\Sigma_{1,1})$

`PaperLib.KnotTheory.PuncturedTorusSkein.ChebyshevLeading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PuncturedTorusSkein/ChebyshevLeading.lean) · 15 public theorems · 9 definitions · 1,351 lines

This module defines the canonical half-plane slope index set `HalfPlane`, the sector bijection `mtIndexEquiv : ℕ × HalfPlane ≃ ℕ × ℕ × ℕ`, and the Chebyshev--peripheral family `mtBasisElem`, and establishes that every `mtBasisElem A idx` agrees with a unit scalar multiple of the ordered PBW monomial `pbwMonomial A (mtIndexEquiv idx)` modulo the lower PBW filtration piece `pbwSpan A (deg - 1)`.

**Main declarations**

- `KnotTheory.PuncturedTorusSkein.IsHalfPlane`, `KnotTheory.PuncturedTorusSkein.HalfPlane`, `KnotTheory.PuncturedTorusSkein.HalfPlane.toHalfPlane`: canonical half-plane slope index set $H \subseteq \mathbb{Z}^2$ and sign-normalization map.
- `KnotTheory.PuncturedTorusSkein.mtIndexEquiv`, `KnotTheory.PuncturedTorusSkein.mtIndexEquiv_deg_fst`, `KnotTheory.PuncturedTorusSkein.mtIndexEquiv_deg_snd`: explicit sector-by-sector bijection $\Phi \colon \mathbb{N} \times H \xrightarrow{\sim} \mathbb{N}^3$ preserving both coordinate degrees.
- `KnotTheory.PuncturedTorusSkein.mtBasisElem`, `KnotTheory.PuncturedTorusSkein.mtBasisElem_mem_coordSpan`, `KnotTheory.PuncturedTorusSkein.mtBasisElem_sub_leading_mem_pbwSpan`: the Chebyshev--peripheral family $\mathcal{M}_T$, its coordinate-span bounds, and its unit-diagonal PBW leading-term triangularity.

**Literature-linked results**

- *theorem, close match* — Unit-diagonal PBW leading-term triangularity matching each M_T element to its leading ordered PBW monomial modulo lower PBW degree. (1 declaration; Przytycki & Sikora 2019; Bousseau 2022)

**Sources**: [Bullock & Przytycki 2000](https://doi.org/10.1090/s0002-9939-99-05043-1), *Multiplicative structure of Kauffman bracket skein module quantizations*; [Bousseau 2022](https://doi.org/10.1007/s00220-022-04512-9), *Strong Positivity for the Skein Algebras of the 4-Punctured Sphere and of the 1-Punctured Torus*; [Przytycki & Sikora 2019](https://doi.org/10.1090/tran/7298), *Skein algebras of surfaces*


### Coordinate Bifiltration of $K_A(\Sigma_{1,1})$

`PaperLib.KnotTheory.PuncturedTorusSkein.CoordSpan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PuncturedTorusSkein/CoordSpan.lean) · 23 public theorems · 2 definitions · 753 lines

This module constructs the coordinate-bounded PBW submodules `coordSpan A a b` ($C_{a,b} \subseteq K_A(\Sigma_{1,1})$), characterizes membership via PBW coordinate supports, proves multiplicativity $C_{a_1, b_1} \cdot C_{a_2, b_2} \subseteq C_{a_1 + a_2, b_1 + b_2}$, establishes stability under `reflHom`, `revEquiv`, `tauPlus`, and `tauMinus`, and proves that every Chebyshev curve $\binom{p}{q}_T$ lies in `coordSpan A p.natAbs q.natAbs` and $\eta \in C_{2, 2}$.

**Main declarations**

- `KnotTheory.PuncturedTorusSkein.coordSpan`: coordinate-bounded submodule $C_{a,b} \subseteq K_A(\Sigma_{1,1})$ spanned by $x^{m_1} y^{m_2} z^{m_3}$ with $m_1 + m_3 \le a$ and $m_2 + m_3 \le b$.
- `KnotTheory.PuncturedTorusSkein.mem_coordSpan_iff`, `KnotTheory.PuncturedTorusSkein.coordSpan_mul`: PBW-coordinate characterization and multiplicativity of $C_{a,b}$.
- `KnotTheory.PuncturedTorusSkein.reflHom_mem_coordSpan`, `KnotTheory.PuncturedTorusSkein.revEquiv_mem_coordSpan`, `KnotTheory.PuncturedTorusSkein.tauPlus_mem_coordSpan`, `KnotTheory.PuncturedTorusSkein.tauPlus_symm_mem_coordSpan`, `KnotTheory.PuncturedTorusSkein.tauMinus_mem_coordSpan`, `KnotTheory.PuncturedTorusSkein.tauMinus_symm_mem_coordSpan`: reflection, reverse, and Dehn-twist degree bounds on $C_{a,b}$.
- `KnotTheory.PuncturedTorusSkein.torusCurve_mem_coordSpan`, `KnotTheory.PuncturedTorusSkein.torusCurvePrime_mem_coordSpan`, `KnotTheory.PuncturedTorusSkein.eta_mem_coordSpan`: Chebyshev curve and peripheral shift containment in $C_{a,b}$.

**Literature-linked results**

- *theorem, close match* — Multiplicativity of the coordinate bifiltration C_{a,b} and containment bounds for Chebyshev curves and η. (4 declarations; Przytycki & Sikora 2019)

**Sources**: [Przytycki & Sikora 2019](https://doi.org/10.1090/tran/7298), *Skein algebras of surfaces*; [Bullock & Przytycki 2000](https://doi.org/10.1090/s0002-9939-99-05043-1), *Multiplicative structure of Kauffman bracket skein module quantizations*; [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*


### Mapping Class Group Action on $K_A(\Sigma_{1,1})$

`PaperLib.KnotTheory.PuncturedTorusSkein.MappingClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PuncturedTorusSkein/MappingClass.lean) · 47 public theorems · 6 definitions · 530 lines

This module constructs the elementary mapping class automorphisms `sTwist` ($S$), `uTwist` ($T S$), `tauPlus` ($T$), and `tauMinus` ($T'$) on `KnotTheory.PuncturedTorusSkein R A`, assembles them into group homomorphisms from $\mathrm{PSL}(2, \mathbb{Z})$ and $\mathrm{SL}(2, \mathbb{Z})$ into $R$-algebra automorphisms of $K_A(\Sigma_{1,1})$, proves invariance of the central elements $w, \partial, \eta$, and establishes equivariance of the puncture-filling homomorphism `fillPunctureAlgHom`.

**Main declarations**

- `KnotTheory.PuncturedTorusSkein.sTwist`, `KnotTheory.PuncturedTorusSkein.uTwist`: elementary order-2 and order-3 $R$-algebra automorphisms of $K_A(\Sigma_{1,1})$.
- `KnotTheory.PuncturedTorusSkein.psl2zAct`, `KnotTheory.PuncturedTorusSkein.sl2Act`, `KnotTheory.PuncturedTorusSkein.tauPlus`, `KnotTheory.PuncturedTorusSkein.tauMinus`: $\mathrm{PSL}(2, \mathbb{Z})$ and $\mathrm{SL}(2, \mathbb{Z})$ mapping class actions on $K_A(\Sigma_{1,1})$ fixing $w, \partial, \eta$.
- `KnotTheory.PuncturedTorusSkein.fillPunctureAlgHom_sl2Act`: $\mathrm{SL}(2, \mathbb{Z})$-equivariance of puncture filling $\iota \colon K_A(\Sigma_{1,1}) \to K_A(T^2)$.

**Literature-linked results**

- *theorem, close match* — Mapping-class invariance of the Casimir/peripheral elements and SL(2, ℤ)-equivariance of puncture filling. (3 declarations; Frohman & Gelca 2000)

**Sources**: [Bullock & Przytycki 2000](https://doi.org/10.1090/s0002-9939-99-05043-1), *Multiplicative structure of Kauffman bracket skein module quantizations*; [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*


### Unconditional PBW Basis and Filtration for the Once-Punctured Torus Skein Algebra

`PaperLib.KnotTheory.PuncturedTorusSkein.PBW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PuncturedTorusSkein/PBW.lean) · 16 public theorems · 10 definitions · 761 lines

This module proves that the ordered monomials $\{x^a y^b z^c \mid a, b, c \in \mathbb{N}\}$ form an unconditional $R$-module basis of `KnotTheory.PuncturedTorusSkein R A` over an arbitrary commutative ring $R$ and unit $A \in R^\times$, constructs the multiplicative PBW degree filtration $F_n$, and exhibits non-vacuity over nontrivial rings.

**Main declarations**

- `KnotTheory.PuncturedTorusSkein.pbwMonomial`, `KnotTheory.PuncturedTorusSkein.pbwSpan`, `KnotTheory.PuncturedTorusSkein.pbwSpan_mono`, `KnotTheory.PuncturedTorusSkein.one_mem_pbwSpan`, `KnotTheory.PuncturedTorusSkein.pbwSpan_mul`, `KnotTheory.PuncturedTorusSkein.exists_mem_pbwSpan`, `KnotTheory.PuncturedTorusSkein.span_pbwMonomial_eq_top`, `KnotTheory.PuncturedTorusSkein.eta_sub_leading_mem_pbwSpan`: ordered monomials and multiplicative PBW degree filtration.
- `KnotTheory.PuncturedTorusSkein.pbwRep`, `KnotTheory.PuncturedTorusSkein.pbwToFinsuppEquiv`, `KnotTheory.PuncturedTorusSkein.pbwBasis`, `KnotTheory.PuncturedTorusSkein.mem_pbwSpan_iff`, `KnotTheory.PuncturedTorusSkein.instNontrivial`: left-regular diamond representation on `((ℕ × ℕ × ℕ) →₀ R)`, unconditional PBW basis, coordinate characterization of $F_n$, and non-vacuity.

**Literature-linked results**

- *theorem, exact match* — Multiplicativity of the PBW filtration and unconditional linear independence of the PBW monomial basis over arbitrary commutative rings. (4 declarations; Bullock & Przytycki 2000; Przytycki & Sikora 2019)

**Sources**: [Bullock & Przytycki 2000](https://doi.org/10.1090/s0002-9939-99-05043-1), *Multiplicative structure of Kauffman bracket skein module quantizations*; [Przytycki & Sikora 2019](https://doi.org/10.1090/tran/7298), *Skein algebras of surfaces*; [Turaev 1991](https://doi.org/10.24033/asens.1639), *Skein quantization of Poisson algebras of loops on surfaces*


### Reflection, Opposition, and Reverse Symmetries of $K_A(\Sigma_{1,1})$

`PaperLib.KnotTheory.PuncturedTorusSkein.Symmetries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/PuncturedTorusSkein/Symmetries.lean) · 36 public theorems · 6 definitions · 713 lines

This module constructs the three involutive symmetries of `KnotTheory.PuncturedTorusSkein R A` used in skein multiplication algorithms:

- the vertical $\sigma$-semilinear reflection `reflHom` sending $(x, y, z) \mapsto (x, y, z'')$ and $\binom{p}{q}_T \mapsto \binom{p}{-q}_T$;
- the $\sigma$-semilinear opposition `oppHom := tauMinus ∘ reflHom` sending $(x, y, z) \mapsto (z, y, x)$ and $\binom{p}{q}_T \mapsto \binom{p}{p - q}_T$;
- the $R$-linear order-reversing anti-involution `revEquiv` (built via `revAlgEquiv : K ≃ₐ[R] Kᵐᵒᵖ`) sending $(x, y, z) \mapsto (y, x, z)$ and $\binom{p}{q}_T \mapsto \binom{q}{p}_T$.

**Main declarations**

- `KnotTheory.PuncturedTorusSkein.reflHom`, `KnotTheory.PuncturedTorusSkein.reflHom_invol`, `KnotTheory.PuncturedTorusSkein.reflHom_torusCurve`, `KnotTheory.PuncturedTorusSkein.reflHom_torusCurvePrime`: semilinear vertical reflection fixing $w, \partial, \eta$.
- `KnotTheory.PuncturedTorusSkein.oppHom`, `KnotTheory.PuncturedTorusSkein.oppHom_invol`, `KnotTheory.PuncturedTorusSkein.oppHom_torusCurve`, `KnotTheory.PuncturedTorusSkein.oppHom_torusCurvePrime`: semilinear opposition involution fixing $w, \partial, \eta$.
- `KnotTheory.PuncturedTorusSkein.revAlgEquiv`, `KnotTheory.PuncturedTorusSkein.revEquiv`, `KnotTheory.PuncturedTorusSkein.revEquiv_mul`, `KnotTheory.PuncturedTorusSkein.revEquiv_invol`, `KnotTheory.PuncturedTorusSkein.revEquiv_torusCurve`, `KnotTheory.PuncturedTorusSkein.revEquiv_torusCurvePrime`: $R$-linear algebra anti-involution fixing $w, \partial, \eta$.

**Literature-linked results**

- *theorem, close match* — Action of reflection, opposition, and reverse symmetries on Chebyshev-threaded curves (p, q)_T. (4 declarations; Frohman & Gelca 2000; Bousseau 2022)

**Sources**: [Bullock & Przytycki 2000](https://doi.org/10.1090/s0002-9939-99-05043-1), *Multiplicative structure of Kauffman bracket skein module quantizations*; [Frohman & Gelca 2000](https://doi.org/10.1090/s0002-9947-00-02512-5), *Skein modules and the noncommutative torus*; [Bousseau 2022](https://doi.org/10.1007/s00220-022-04512-9), *Strong Positivity for the Skein Algebras of the 4-Punctured Sphere and of the 1-Punctured Torus*


