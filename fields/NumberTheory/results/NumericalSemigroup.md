# Numerical Semigroup

Area `PaperLib.NumberTheory.NumericalSemigroup` of DeepMind's PaperLib: 34 modules, 1,599 public theorems, 233 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostSymmetric` | 32 | Almost Symmetric Numerical Semigroups |
| `Apery` | 57 | Apéry Sets, Small Examples, and Fel Coefficient Formulas for Numerical Semigroups |
| `AperyInvariants` | 57 | Apéry Residue Minima, Frobenius Invariants, and Polynomial Differential Identities |
| `Betti` | 15 | Betti Elements in Embedding Dimension Three |
| `CurvePointCount` | 63 | Eulerian Semigroup Theta Series, Charge Products, and Curve Point Counts |
| `ExtremalFactorization` | 59 | Factorizations, Length Sets, and Factorization Graphs of Numerical Semigroups |
| `Factorization` | 89 | Factorization Invariants, Delta Sets, Betti Elements, and Catenary Degrees |
| `GcdQuotient` | 23 | Irredundant Generators and Greatest-Common-Divisor Quotients |
| `HilbertSeries` | 60 | Hilbert Series, Gap Polynomials, and Alternating Syzygy Power Sums of Numerical Semigroups |
| `IntSubsemigroup` | 24 | Additive Subsemigroups of `ℕ` and `ℤ` |
| `Irreducible` | 25 | Irreducible and Pseudo-Symmetric Numerical Semigroups |
| `IrreducibleDecomp` | 46 | Irreducible Decompositions and Rosales–Branco Bounds |
| `MaximalGenerator` | 11 | Maximal Minimal Generators and Reflected Gaps of Numerical Semigroups |
| `MonomialSemigroup` | 38 | Explicit and Combinatorial Monomial Numerical Semigroups |
| `Ordinarization` | 85 | The Semigroup Tree, Ordinarization Numbers, and Bras-Amorós Conjectures |
| `ProportionallyModular` | 61 | Proportionally Modular Numerical Semigroups and Toms Decompositions |
| `PseudoFrobenius` | 72 | Selmer's Formulas, Pseudo-Frobenius Numbers, Type, and Wilf's Conjecture |
| `PseudoFrobeniusDuality` | 37 | Numerical Semigroup Extensions: Integer Lift, Domination Duality, and Minimal Multiplicity |
| `Quotient` | 59 | Semigroup Polynomials, Apéry Multisection, and Quotient Numerical Semigroups |
| `RelativeIdeal` | 104 | Relative Ideals, Residuation, and the Canonical Ideal of a Numerical Semigroup |
| `ResidualTuple` | 31 | Repunit Interval Sums and Base-`a` Residual Tuples |
| `Rigidity` | 12 | Isomorphism and Surjective Rigidity of Numerical Semigroups |
| `SelmerBound` | 18 | Selmer's Frobenius Bound via Kneser Sumset Spanning |
| `SemigroupThetaSeries` | 56 | Semigroup Quadratic Forms, Mixed-Hook Identities, and Cone Positivity |
| `Semimodule` | 67 | Semimodules of Numerical Semigroups, Colength Trees, Syzygies, and Truncation Bounds |
| `SmallEmbeddingDim` | 21 | Numerical Semigroups of Small Embedding Dimension |
| `SpecialGap` | 84 | Intersections, Frobenius Insertion, Minimal Generator Erasure, Special Gaps, and Ratios |
| `SubtractiveEuclid` | 47 | Subtractive Euclidean Algorithm, Three-Gap Sets, and Metallic Recurrences |
| `Varieties` | 83 | Numerical Semigroup Varieties, Covarieties, Pseudo-Varieties, Ratio-Covarieties, and Trees |
| `Wilf/EliahouBound` | 9 | Eliahou's Small-Conductor Theorem for Wilf's Conjecture |
| `Wilf/MaximalEmbedding` | 57 | Minimal Generators, Atom Deletion, and Maximal Embedding Dimension |
| `Wilf/TypeBound` | 53 | Minimal Generating Sets, Pseudo-Frobenius Type, and Wilf's Conjecture for Numerical Semigroups |
| `Wilf/ZhaiBound` | 14 | Zhai's Apéry-Sum and Conductor Bounds for Numerical Semigroups |
| `ZhaiAsymptotics` | 30 | Zhai's Asymptotic Genus Formula and O'Dorney's Effectivity Distribution |

### Almost Symmetric Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.AlmostSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/AlmostSymmetric.lean) · 32 public theorems · 2 definitions · 687 lines

This module formalizes Barucci–Fröberg almost symmetric numerical semigroups `S : AddSubmonoid ℕ` (`S.IsAlmostSymmetricNumerical`), Nari's universal inequality `2 * n(S) + t(S) ≤ c(S) + 1`, the exact equality characterization of almost symmetry, the reduction to symmetric numerical semigroups at type `t(S) = 1`, the invariants and almost symmetry of half-line semigroups `deltaSemigroup F`, and concrete positive and negative benchmark witnesses.

**Main declarations**

- `AddSubmonoid.IsAlmostSymmetricNumerical`, `AddSubmonoid.isAlmostSymmetricNumerical_def`, `AddSubmonoid.isAlmostSymmetricNumerical_iff`, `AddSubmonoid.isAlmostSymmetricNumerical_iff_nat`, `AddSubmonoid.isAlmostSymmetricNumerical_top`, `AddSubmonoid.IsSymmetricNumerical.isAlmostSymmetricNumerical`: definition, natural-number gap form, `⊤`, and symmetry implication.
- `AddSubmonoid.two_mul_sporadicCount_add_numericalType_le`, `AddSubmonoid.two_mul_sporadicCount_add_numericalType_le_add_two`: Nari's universal inequality for all numerical semigroups (including `⊤`).
- `AddSubmonoid.isAlmostSymmetricNumerical_iff_eq`, `AddSubmonoid.IsAlmostSymmetricNumerical.two_mul_sporadicCount_add_numericalType`, `AddSubmonoid.IsAlmostSymmetricNumerical.two_mul_sporadicCount_add_numericalType_eq_add_two`, `AddSubmonoid.IsSymmetricNumerical.numericalType_eq_one`, `AddSubmonoid.isSymmetricNumerical_iff_isAlmostSymmetricNumerical_and_numericalType_eq_one`: Nari's equality characterization and symmetry-at-type-one equivalence.
- `AddSubmonoid.pseudoFrobeniusSet_deltaSemigroup`, `AddSubmonoid.numericalType_deltaSemigroup`, `AddSubmonoid.sporadicSet_deltaSemigroup`, `AddSubmonoid.sporadicCount_deltaSemigroup`, `AddSubmonoid.isAlmostSymmetricNumerical_deltaSemigroup`: invariants and almost symmetry of `deltaSemigroup F`.
- `AddSubmonoid.isAlmostSymmetricNumerical_closure_three_four_five`, `AddSubmonoid.isAlmostSymmetricNumerical_closure_three_five_seven`, `AddSubmonoid.not_isAlmostSymmetricNumerical_closure_three_seven_eight`, `AddSubmonoid.not_isAlmostSymmetricNumerical_closure_two_four`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Nari's universal inequality 2 n(S) + t(S) &lt;= c(S) + 1, equality characterization of almost symmetry, and reduction to symmetric semigroups at type 1. (32 declarations; Barucci & Fröberg 1997; Nari 2012; Fröberg, Gottlieb & Häggkvist 1986)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay rings*; [Matlis 1973](https://doi.org/10.1007/bfb0061666), *1-Dimensional Cohen-Macaulay Rings*; [Barucci & Fröberg 1997](https://doi.org/10.1006/jabr.1996.6837), *One-Dimensional Almost Gorenstein Rings*; [Nari 2012](https://doi.org/10.1007/s00233-012-9397-z), *Symmetries on almost symmetric numerical semigroups*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*


### Apéry Sets, Small Examples, and Fel Coefficient Formulas for Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.Apery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Apery.lean) · 57 public theorems · 4 definitions · 890 lines

This module develops the Apéry-set theory of numerical semigroups and completes the foundations of Hilbert numerators and Fel syzygy coefficients from `NumericalSemigroup.HilbertSeries`. It establishes the decomposition `S = Ap(S, d) ⊔ (S + d)` and residue-class minimality for Apéry sets `Ap(S, d)`, proves the Apéry polynomial and geometric-sum forms of `(1 - X^d) * H_S(X)`, characterizes `hilbertDenominator` and `hilbertNumerator` under reindexing, disjoint unions, and appending generators, computes explicit gap polynomials and Hilbert numerators for `⟨2, 3⟩` and `⟨3, 4, 5⟩`, derives the general exponential-series formula for `K_p(S)` and evaluates `K_0(S)`, and computes `Ap(⟨a, b⟩, a)` together with Sylvester's genus formula.

**Main declarations**

- `AddSubmonoid.aperySet`, `AddSubmonoid.aperySet_def`, `AddSubmonoid.mem_aperySet_iff`, `AddSubmonoid.mem_aperySet_iff_sub`, `AddSubmonoid.addShiftEquiv`, `AddSubmonoid.mem_aperySet_iff_isLeast`, `AddSubmonoid.existsUnique_aperySet_decomp`, `AddSubmonoid.IsNumericalSemigroup.finite_aperySet`, `AddSubmonoid.IsNumericalSemigroup.aperySetEquivFin`, `AddSubmonoid.IsNumericalSemigroup.aperySetEquivZMod`, `AddSubmonoid.IsNumericalSemigroup.natCard_aperySet`: Apéry set `Ap(S, d)`, shift bijection, residue-class minimality, unique decomposition, finiteness, and `|Ap(S, d)| = d`.
- `AddSubmonoid.one_sub_X_pow_mul_hilbertSeries_eq_sub`, `AddSubmonoid.one_sub_X_pow_mul_hilbertSeries_eq_apery`: `(1 - X^d) * H_S(X)` identities.
- `AddSubmonoid.hilbertNumerator_comp_equiv`, `AddSubmonoid.hilbertNumerator_sum`, `AddSubmonoid.hilbertNumerator_snoc`, `AddSubmonoid.hilbertDenominator_mul_hilbertNumerator_eq`: reindexing invariance, generator redundancy, and independence of `Q_{S, d} / P_d`.
- `AddSubmonoid.hilbertNumerator_two_three`, `AddSubmonoid.hilbertNumerator_three_four_five`: explicit gap polynomials, Apéry sets, and Hilbert numerators for `⟨2, 3⟩` and `⟨3, 4, 5⟩`.
- `AddSubmonoid.felSyzygyCoeff_eq`, `AddSubmonoid.felSyzygyCoeff_zero_eq_gapPowerSum_add`: series formula for `K_p(S)` and explicit evaluation `K_0(S) = G_0(S) + (∑ d_i - 1) / 2`.
- `AddSubmonoid.aperySet_closure_pair`, `AddSubmonoid.gapPowerSum_zero_closure_pair`, `AddSubmonoid.numericalGenus_closure_pair`: `Ap(⟨a, b⟩, a)` and Sylvester's genus formula.

**Literature-linked results**

- *theorem, exact match* — Disjoint decomposition S = Ap(S, d) cup (S + d), Apéry polynomial factorization of (1 - X^d) H_S(X), and alternating syzygy coefficient formulas. (57 declarations; Selmer 1977; Fröberg, Gottlieb & Häggkvist 1986; Stanley 1978)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*; [Stanley 1978](https://doi.org/10.1016/0001-8708(78)90045-2), *Hilbert functions of graded algebras*


### Apéry Residue Minima, Frobenius Invariants, and Polynomial Differential Identities

`PaperLib.NumberTheory.NumericalSemigroup.AperyInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/AperyInvariants.lean) · 57 public theorems · 3 definitions · 1,356 lines

Flags: 3 formalization caveats

This module develops the quantitative invariant theory of numerical semigroups `S : AddSubmonoid ℕ` via their Apéry residue minima `S.aperyMin d r = sInf {s ∈ S | s ≡ r [MOD d]}` and associated polynomial and rational-function generating invariants:

- complete API for `AddSubmonoid.aperyMin` (membership, congruence, minimality, uniqueness, bijection with `S.aperySet d`, coprime scaling permutation, and closure reduction);
- the gap-decomposition theorem expressing `∑ g ∉ S, f g` in terms of `S.aperyMin d r`, yielding the Brauer–Shockley Frobenius formula, Selmer's genus formula, Tripathi's linear gap-sum formula, Komatsu's arbitrary-order Bernoulli gap power-sum formula, and Shockley's generator-scaling formulas;
- the Apéry polynomial `AddSubmonoid.aperyPolynomial`, its rational-function decomposition `Φ_S(X) = (1 - X)⁻¹ - A_{S, d}(X) / (1 - X^d)` in `RatFunc K`, the weighted gap power sum `AddSubmonoid.gapWeightedPowerSum`, the binomial gap moment `AddSubmonoid.gapBinomialMoment`, and Stirling–derivative identities via both `Polynomial.derivative` and `RatFunc.derivation`/`evalAt`.

**Main declarations**

- `AddSubmonoid.aperyMin`, `AddSubmonoid.aperyMin_def`, `AddSubmonoid.aperyMin_mem`, `AddSubmonoid.aperyMin_modEq`, `AddSubmonoid.isLeast_aperyMin`, `AddSubmonoid.aperyMin_eq_iff`, `AddSubmonoid.toFinset_aperySet_eq_image_aperyMin`, `AddSubmonoid.existsUnique_aperySet_decomp_aperyMin`, `AddSubmonoid.sum_aperyMin_mul`, `AddSubmonoid.sup_aperyMin_mul`, `AddSubmonoid.aperyMin_closure_insert_eq_sInf`: residue-class minima in `S`, Apéry-set correspondence, coprime permutation, and closure reduction.
- `AddSubmonoid.sum_numericalGaps_eq_sum_aperyMin`, `AddSubmonoid.numericalFrobenius_eq_sup_aperyMin`, `AddSubmonoid.numericalFrobenius_eq_sup_aperySet`, `AddSubmonoid.numericalGenus_eq_sum_aperyMin`, `AddSubmonoid.gapPowerSum_one_eq_sum_aperyMin`, `AddSubmonoid.gapPowerSum_eq_sum_bernoulli_aperyMin`, `AddSubmonoid.numericalFrobenius_closure_insert_image_mul`: gap decomposition, Brauer–Shockley, Selmer, Tripathi, Komatsu, and Shockley scaling identities.
- `AddSubmonoid.aperyPolynomial`, `AddSubmonoid.one_sub_X_mul_aperyPolynomial_add`, `AddSubmonoid.gapPolynomial_eq_ratFunc_sub_aperyPolynomial`, `AddSubmonoid.gapWeightedPowerSum`, `AddSubmonoid.gapBinomialMoment`, `AddSubmonoid.gapWeightedPowerSum_eq_sum_stirlingSecond`, `AddSubmonoid.gapPowerSum_eq_sum_stirlingSecond`, `AddSubmonoid.sum_aperyMin_pow_eq_sum_stirlingSecond`, `AddSubmonoid.factorial_mul_gapBinomialMoment_eq_eval_one_iterate_derivative`, `AddSubmonoid.evalAt_iterate_derivation_algebraMap`: Apéry polynomial, rational-function decomposition, weighted and binomial gap moments, and iterated-derivative Stirling identities.

**Literature-linked results**

- *theorem, close match* — Stirling-number differential identities relating derivatives of Apéry polynomials at X = 1 to power sums of Apéry minima and gap moments. (57 declarations; Selmer 1977; Stanley 1978)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*; [Stanley 1978](https://doi.org/10.1016/0001-8708(78)90045-2), *Hilbert functions of graded algebras*


### Betti Elements in Embedding Dimension Three

`PaperLib.NumberTheory.NumericalSemigroup.Betti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Betti.lean) · 15 public theorems · 4 definitions · 1,041 lines

Flags: 2 formalization caveats

This module develops the structural theory of Betti elements and minimal relation matrices for numerical semigroups of embedding dimension three, following García-Sánchez–Llena–Moscariello (2018).

**Main declarations**

- `AddSubmonoid.minRelMult`, `AddSubmonoid.minRelFactorization`, `AddSubmonoid.minRelCoeff`, `AddSubmonoid.bettiRelMatrix`: minimal relation multiplicities `c_i`, chosen minimal relation factorizations `a^(i)`, coefficients `r_{ij}`, and the `e(S) × e(S)` relation matrix.
- `AddSubmonoid.minRelMult_mul_orderedMinGen_mem_factBettiElements`, `AddSubmonoid.factBettiElements_eq_of_embeddingDimension_eq_three`: `Betti(S) = {c_0 n_0, c_1 n_1, c_2 n_2}` in embedding dimension three.
- `AddSubmonoid.card_factBettiElements_le_two_iff`, `AddSubmonoid.card_factBettiElements_eq_three_of_pairwise_coprime`: classification of `|Betti(S)| ≤ 2` by `{a m_1, a m_2, b m_1 + c m_2}` and pairwise coprimality implies `|Betti(S)| = 3`.

**Literature-linked results**

- *theorem, close match* — Row-sum vanishing, off-diagonal positivity bounds, and Betti-element structure for embedding-dimension-three numerical semigroups. (15 declarations; Herzog 1970; García-Sánchez, Ojeda & Rosales 2012)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay rings*; [Herzog 1970](https://doi.org/10.1007/bf01273309), *Generators and relations of abelian semigroups and semigroup rings*; [García-Sánchez, Ojeda & Rosales 2012](https://doi.org/10.1142/s0219498812501770), *Affine semigroups having a unique Betti element*


### Eulerian Semigroup Theta Series, Charge Products, and Curve Point Counts

`PaperLib.NumberTheory.NumericalSemigroup.CurvePointCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/CurvePointCount.lean) · 63 public theorems · 22 definitions · 900 lines

Flags: 1 formalization caveat · states conjecture(s)

Building on the numerical semigroup gap set $\mathcal{G}_{a,b}$ and Huang's cone inequality for $Q_{a,b}$ (*Res. Math. Sci.* **13** (2026), no. 2, Paper No. 44), this module develops the Eulerian semigroup $q$-series $Z_{a,b}(q)$ both analytically on the open unit disk $\lVert q \rVert < 1$ in $\mathbb{C}$ and formally in $\mathbb{Z}\llbracket X \rrbracket$, constructs the periodic $(a, b)$-charge $r_{a,b}(i)$ and infinite product $P_{a,b}(q)$, defines the commuting nilpotent matrix pair variety $M_n^{a,b}(F)$ and normalized orbital point count $P_{a,b}^{\mathrm{pt}}(F)$, and records the canonical `Prop` formulations of the Huang–Jiang–Oblomkov point-count hypothesis and $q$-series product conjecture (Huang, Jiang, and Oblomkov, *The Quot scheme of points on torus knot singularities*, unpublished manuscript in preparation) under standard Lean axioms.

**Main declarations**

- `AddSubmonoid.semigroupPochhammerProd`, `AddSubmonoid.semigroupThetaTerm`, `AddSubmonoid.semigroupThetaSeries`, `AddSubmonoid.summable_norm_semigroupThetaTerm`: Eulerian semigroup $q$-series $Z_{a,b}(q)$ and its absolute convergence on $\lVert q \rVert < 1$.
- `AddSubmonoid.formalQPochhammer`, `AddSubmonoid.formalQPochhammerInv`, `AddSubmonoid.semigroupThetaFormalTerm`, `AddSubmonoid.semigroupConeBoxFinset`, `AddSubmonoid.semigroupThetaPowerSeries`, `AddSubmonoid.coeff_semigroupThetaPowerSeries_eq_sum_of_le`: integral formal power series $\widehat{Z}_{a,b}(X) \in \mathbb{Z}\llbracket X \rrbracket$ and box stabilization.
- `AddSubmonoid.intModDist`, `AddSubmonoid.semigroupCharge`, `AddSubmonoid.semigroupChargeProduct`, `AddSubmonoid.hasProd_semigroupChargeProduct`, `AddSubmonoid.semigroupChargeProduct_ne_zero`: modular lattice distance, periodic $(a, b)$-charge, and nonvanishing product $P_{a,b}(q)$.
- `AddSubmonoid.CurveNilpotentPair`, `AddSubmonoid.curveOrbitalSeries`, `AddSubmonoid.normalizedCurvePointCount`: commuting nilpotent matrix pairs satisfying $X^a = Y^b$, orbital generating series, and normalized point counts.
- `AddSubmonoid.HuangJiangOblomkovPointCountHypothesisFor`, `AddSubmonoid.HuangJiangOblomkovPointCountHypothesis`, `AddSubmonoid.HuangJiangOblomkovConjectureAt`, `AddSubmonoid.HuangJiangOblomkovConjecture`, `AddSubmonoid.huangJiangOblomkovConjectureAt_one_left`: canonical point-count hypothesis (with universe-polymorphic finite-field transfer) and $q$-series product conjecture.

**Literature-linked results**

- *conjecture, close match* — Open finite-field orbital point-count identity relating commuting nilpotent matrix orbits for the (a, b) cusp curve to the semigroup theta series. (1 declaration; Oblomkov & Shende 2012; Gorsky & Mazin 2013)
- *conjecture, close match* — Open universal finite-field orbital point-count hypothesis for (a, b) torus-knot curve singularities across all finite fields. (1 declaration; Oblomkov & Shende 2012; Gorsky & Mazin 2013)
- *conjecture, close match* — Open q-series identity Z_{a,b}(q) = P_{a,b}(q) equating the semigroup cone theta series to the periodic charge infinite product at a fixed pair (a, b). (1 declaration; Oblomkov & Shende 2012; Gorsky & Mazin 2013)
- *conjecture, close match* — Global open q-series conjecture Z_{a,b}(q) = P_{a,b}(q) on |q| &lt; 1 for all coprime integers a, b > 1. (1 declaration; Oblomkov & Shende 2012; Gorsky & Mazin 2013)
- *theorem, close match* — Disk analyticity and formal coefficient matching for Z_{a,b} and P_{a,b}, ring-isomorphism invariance of orbital counts, and unconditional degenerate cases. (63 declarations; Oblomkov & Shende 2012; Gorsky & Mazin 2013)

**Sources**: [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Oblomkov & Shende 2012](https://doi.org/10.1215/00127094-1593281), *The Hilbert scheme of a plane curve singularity and the HOMFLY polynomial of its link*; [Gorsky & Mazin 2013](https://doi.org/10.1007/s10801-013-0443-z), *Compactified Jacobians and q,t-Catalan numbers, II*


### Factorizations, Length Sets, and Factorization Graphs of Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.ExtremalFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/ExtremalFactorization.lean) · 59 public theorems · 8 definitions · 1,370 lines

Flags: 1 formalization caveat

This module develops the factorization arithmetic of additive submonoids `S : AddSubmonoid ℕ` (in particular numerical semigroups `S.IsNumericalSemigroup`): Hilbert-basis characterization of `AddSubmonoid.minimalGenerators` and `AddSubmonoid.embeddingDimension`, ordered minimal generators `orderedMinGen : Fin S.embeddingDimension → ℕ`, factorization sets `orderedFactorizations S x`, length sets via `AddSubmonoid.lengthSet`, canonical isomorphism to `AddCommMonoid.AddFactorization S`, extremal lengths `maxFactLength` (`L(x)`) and `AddSubmonoid.minimalLength` (`ℓ(x)`), the factorization graph `orderedFactGraph S x` (`∇_x`) and Betti elements `factBettiElements S`, the Barron–O'Neill–Pelayo eventual shift formulas, and the embedding-dimension-two Chapman–O'Neill shift identities.

**Main declarations**

- `AddSubmonoid.mem_minimalGenerators_iff_addIrreducible_nat`, `AddSubmonoid.coe_hilbertBasis_image_eq_minimalGenerators`, `AddSubmonoid.hilbertBasis_image_eq_toFinset_minimalGenerators`, `AddSubmonoid.card_toFinset_minimalGenerators_eq_embeddingDimension`, `AddSubmonoid.embeddingDimension_le_card_finset_of_closure_eq`, `AddSubmonoid.embeddingDimension_eq_sInf_finset_card`, `AddSubmonoid.orderedMinGen`, `AddSubmonoid.orderedMinGen_eq_of_minimal`: Hilbert-basis and finset characterization of `AddSubmonoid.minimalGenerators` and `AddSubmonoid.embeddingDimension`, together with the strictly increasing enumeration `orderedMinGen` of minimal generators of `S : AddSubmonoid ℕ`.
- `AddSubmonoid.orderedFactorizations`, `AddSubmonoid.orderedFactLength`, `AddSubmonoid.mem_lengthSet_iff_orderedFactorizations`, `AddSubmonoid.lengthSet_eq_image_orderedFactorizations`, `AddSubmonoid.orderedAddFactorizationEquiv`: factorizations `Z(x) ⊆ (Fin S.embeddingDimension → ℕ)`, factorization lengths, bridges to `AddSubmonoid.lengthSet`, and the canonical additive equivalence to `AddCommMonoid.AddFactorization S`.
- `AddSubmonoid.maxFactLength`, `AddSubmonoid.minimalLength_le_orderedFactLength`, `AddSubmonoid.exists_orderedFactorization_minimalLength`, `AddSubmonoid.minimalLength_eq_zero_iff_eq_zero`, `AddSubmonoid.minimalLength_add_orderedMinGen_le_add_one`, `AddSubmonoid.minimalLength_le_maxFactLength`: maximum factorization length `L(x)` and coordinate-factorization API for `S.minimalLength`.
- `AddSubmonoid.orderedFactGraph`, `AddSubmonoid.factBettiElements`: the factorization graph `∇_x` and the set of Betti elements `Betti(S)`.
- `AddSubmonoid.maxFactLength_add_orderedMinGen_zero_of_lt`, `AddSubmonoid.minimalLength_add_orderedMinGen_last_of_lt`: the Barron–O'Neill–Pelayo asymptotic shift formulas for `L(x)` and `ℓ(x)`.
- `AddSubmonoid.maxFactLength_add_orderedMinGen_zero_of_embeddingDimension_eq_two`, `AddSubmonoid.minimalLength_add_orderedMinGen_one_of_embeddingDimension_eq_two`: Chapman–O'Neill global shift identities in embedding dimension two.

**Literature-linked results**

- *theorem, close match* — Hilbert-basis minimal-generator characterization, bounds on minimal and maximal factorization lengths, and connectedness of Betti factorization graphs. (59 declarations; Chapman, García-Sánchez & Llena 2009; García-Sánchez, Ojeda & Rosales 2012; Herzog 1970)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Chapman, García-Sánchez & Llena 2009](https://doi.org/10.1515/forum.2009.006), *The catenary and tame degree of numerical monoids*; [García-Sánchez, Ojeda & Rosales 2012](https://doi.org/10.1142/s0219498812501770), *Affine semigroups having a unique Betti element*; [Herzog 1970](https://doi.org/10.1007/bf01273309), *Generators and relations of abelian semigroups and semigroup rings*


### Factorization Invariants, Delta Sets, Betti Elements, and Catenary Degrees

`PaperLib.NumberTheory.NumericalSemigroup.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Factorization.lean) · 89 public theorems · 16 definitions · 1,488 lines

Flags: 1 formalization caveat

This module develops minimal-generator factorization invariants for additive submonoids `S : AddSubmonoid ℕ` (in particular, numerical semigroups `S.IsNumericalSemigroup`):

1. **Tuple factorizations, length sets, and delta sets** (`tupleFactorizations`, `tupleLengthSet`, `tupleDeltaSet`), finiteness, sumset subadditivity, and identification with `S.lengthSet` and `S.deltaSet` on injective enumerations of `S.minimalGenerators`.
2. **Minimal-generator factorizations and distance** (`factorizations`, `factLength`, `factDist`), finiteness, nonemptiness, metric/translation laws, and `two_le_factDist_of_ne`.
3. **Delta sets** (`deltaSetAt`, `deltaSet`, `finLengthSet`), boundary values, nonemptiness for `S ≠ ⊤`, and `deltaSet_closure_pair`.
4. **Support-overlap graphs, Betti elements, and catenary degrees** (`SupportAdj`, `SupportConnected`, `bettiElements`, `catenaryChain`, `catenaryDegreeAt`, `catenarySet`, `catenaryDegree`), finiteness/nonemptiness, Betti reductions for `max Δ(S)` and `c(S)`, the sharp bound `sSup S.deltaSet + 2 ≤ S.catenaryDegree`, and explicit formulas on `⟨a, b⟩` and `⟨3, 4, 5⟩`.

**Public declarations** (extracted from source; the module docstring lists none)

`tupleFactorizations`, `tupleFactorizations_def`, `mem_tupleFactorizations_iff`, `tupleLengthSet`, `tupleLengthSet_def`, `mem_tupleLengthSet_iff`, `finite_tupleFactorizations`, `finite_tupleLengthSet`, `add_mem_tupleLengthSet`, `tupleLengthSet_add_subset`, `tupleDeltaSet`, `tupleDeltaSet_def`, `mem_tupleDeltaSet_iff`, `tupleLengthSet_eq_lengthSet`, `factorizations`, `factorizations_def`, `mem_factorizations_iff`, `factLength`, `factLength_def`, `factDist`, `factDist_def`, `mem_lengthSet_iff_exists_factorizations`, `factLength_zero`, `factLength_single`, `factLength_add`, `factLength_sub_inf_add_inf`, `factDist_eq_max_sub`, `factDist_comm`, `factDist_self`, `factDist_eq_zero_iff`, `factDist_add_right`, `factDist_le_max_factLength`, `factDist_eq_of_disjoint`, `factLength_le_of_mem_factorizations`, `finite_factorizations`, `factorizations_nonempty_iff`, `factorizations_zero`, `natAbs_sub_factLength_le_factDist`, `factDist_triangle`, `two_le_factDist_of_ne` …

**Literature-linked results**

- *theorem, exact match* — Finiteness and subadditivity of length/delta sets, disconnectedness characterization of Betti elements, and realization of the global catenary degree at Betti elements. (89 declarations; Chapman, García-Sánchez & Llena 2009; García-Sánchez, Ojeda & Rosales 2012)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Chapman, García-Sánchez & Llena 2009](https://doi.org/10.1515/forum.2009.006), *The catenary and tame degree of numerical monoids*; [García-Sánchez, Ojeda & Rosales 2012](https://doi.org/10.1142/s0219498812501770), *Affine semigroups having a unique Betti element*


### Irredundant Generators and Greatest-Common-Divisor Quotients

`PaperLib.NumberTheory.NumericalSemigroup.GcdQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/GcdQuotient.lean) · 23 public theorems · 0 definitions · 375 lines

This module develops irredundancy characterizations for `AddSubmonoid.minimalGenerators` and `AddSubmonoid.embeddingDimension` on arbitrary additive submonoids `S : AddSubmonoid ℕ`, together with greatest-common-divisor rescaling via `S.numericalQuotient (Nat.setGcd S)` reducing any nontrivial submonoid `S ≠ ⊥` to a numerical semigroup and transporting Apéry sets and Selmer's Frobenius formula across division by `Nat.setGcd S`, proved under standard Lean axioms.

**Main declarations**

- `AddSubmonoid.minimalGenerators_bot`, `AddSubmonoid.embeddingDimension_bot`, `AddSubmonoid.embeddingDimension_eq_zero_iff`, `AddSubmonoid.embeddingDimension_pos_iff`: boundary characterizations at `⊥`.
- `AddSubmonoid.minimalGenerators_eq_of_closure_eq`, `AddSubmonoid.embeddingDimension_eq_ncard_of_closure_eq`, `AddSubmonoid.minimalGenerators_closure_image_Iio`, `AddSubmonoid.embeddingDimension_closure_image_Iio`, `AddSubmonoid.embeddingDimension_closure_two_three`: irredundancy criteria for minimal generating sets, strictly increasing generating sequences, and concrete `⟨2, 3⟩` evaluation.
- `AddSubmonoid.setGcd_pos_of_ne_bot`, `AddSubmonoid.numericalQuotient_bot`, `AddSubmonoid.numericalQuotient_setGcd_bot`, `AddSubmonoid.numericalQuotient_setGcd_eq_self`, `AddSubmonoid.setGcd_numericalQuotient_setGcd`, `AddSubmonoid.isNumericalSemigroup_numericalQuotient_setGcd`, `AddSubmonoid.coe_eq_image_mul_setGcd`, `AddSubmonoid.mem_aperySet_numericalQuotient_setGcd_iff`, `AddSubmonoid.aperySet_eq_image_mul_setGcd`, `AddSubmonoid.numericalQuotient_setGcd_closure_four_six`: greatest-common-divisor quotient reduction of `AddSubmonoid ℕ` to numerical semigroups and Apéry-set transport.
- `AddSubmonoid.numericalFrobenius_eq_sub_of_isGreatest_aperySet`, `AddSubmonoid.numericalFrobenius_numericalQuotient_setGcd_eq_sub_div`, `AddSubmonoid.numericalFrobenius_numericalQuotient_setGcd_eq_intDiv`, `AddSubmonoid.mul_numericalGenus_add_eq_sum_aperySet`: greatest-element Selmer Frobenius formulas for numerical semigroups and greatest-common-divisor quotients, plus natural-number Selmer genus identity.

**Literature-linked results**

- *theorem, close match* — Irredundancy of minimal generators and transport of Apéry sets, Frobenius numbers, and Selmer's formula across division by setGcd. (23 declarations; Selmer 1977; Fröberg, Gottlieb & Häggkvist 1986)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*


### Hilbert Series, Gap Polynomials, and Alternating Syzygy Power Sums of Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.HilbertSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/HilbertSeries.lean) · 60 public theorems · 8 definitions · 1,188 lines

Flags: 2 formalization caveats

This module develops the formal Hilbert series `H_S(z) = ∑_{s ∈ S} z^s`, gap polynomial `Φ_S(z) = ∑_{g ∉ S} z^g`, gap power sums `G_r(S) = ∑_{g ∉ S} g^r`, Hilbert denominator `P_d(z) = ∏_i (1 - z^{d_i})`, and Hilbert numerator `Q_S(z) = P_d(z) H_S(z)` for numerical semigroups `S : AddSubmonoid ℕ` (`S.IsNumericalSemigroup`). It establishes the fundamental identities relating `H_S`, `Φ_S`, and `Q_S`, introduces the alternating syzygy power sums `C_r(S)` and normalized Fel coefficients `K_p(S)`, proves the exponential specialization identity for `1 - Q_S(e^t)` in `ℚ⟦X⟧` in terms of `PaperLib.PowerSeries.felGenSeries` and `PaperLib.PowerSeries.felShiftedGenSeries`, deduces Fel's low-degree syzygy identities (`C_0 = 1`, `C_r = 0` for `1 ≤ r ≤ m - 2`, and `C_{m-1} = (-1)^m (m - 1)! ∏_i d_i`), and computes the Hilbert numerator, alternating syzygy power sums, and Fel coefficients for two-generator numerical semigroups `⟨a, b⟩`.

**Main declarations**

- `AddSubmonoid.hilbertSeries`, `AddSubmonoid.gapPolynomial`, `AddSubmonoid.gapPowerSum`: ordinary generating series `∑_{s ∈ S} X^s`, finite gap polynomial `∑_{g ∉ S} X^g`, and gap power sums `∑_{g ∉ S} g^r`.
- `AddSubmonoid.hilbertSeries_add_coe_gapPolynomial`, `AddSubmonoid.one_sub_X_mul_hilbertSeries`, `AddSubmonoid.hilbertDenominator`, `AddSubmonoid.hilbertNumerator`, `AddSubmonoid.coe_hilbertNumerator_eq_mul_hilbertSeries`, `AddSubmonoid.one_sub_X_mul_hilbertNumerator`: fundamental Hilbert series / gap polynomial identities, denominator polynomial `∏ i, (1 - X^{d_i})`, and Hilbert numerator polynomial `Q_S ∈ ℤ[X]` satisfying `(Q_S : R⟦X⟧) = P_d * H_S`.
- `AddSubmonoid.alternatingSyzygyPowerSum`, `AddSubmonoid.felSyzygyCoeff`, `AddSubmonoid.alternatingSyzygyPowerSum_eq_sum_resolution`: alternating syzygy degree power sums `C_r(S)`, normalized Fel syzygy coefficients `K_p(S)`, and compatibility with graded free-resolution Betti data.
- `Polynomial.expSubst`, `PowerSeries.one_sub_rescale_exp`, `AddSubmonoid.one_sub_hilbertNumerator_exp_eq`: exponential specialization `P ↦ P(e^X)` and the rational power series identity for `1 - Q_S(e^X)`.
- `AddSubmonoid.alternatingSyzygyPowerSum_top_fin_one`, `AddSubmonoid.alternatingSyzygyPowerSum_zero`, `AddSubmonoid.alternatingSyzygyPowerSum_eq_zero_of_le`, `AddSubmonoid.alternatingSyzygyPowerSum_card_sub_one`: low-degree alternating syzygy power sum identities.
- `AddSubmonoid.hilbertNumerator_closure_pair`, `AddSubmonoid.alternatingSyzygyPowerSum_closure_pair`, `AddSubmonoid.felSyzygyCoeff_closure_pair`: explicit formulas for coprime two-generator semigroups `⟨a, b⟩`, together with concrete `⟨3, 5⟩` and `⟨2, 4⟩` witnesses.

**Literature-linked results**

- *theorem, close match* — Rationality identity (1 - z) H_S(z) + (1 - z) Phi_S(z) = 1, vanishing order at z = 1, and alternating syzygy power-sum identities. (60 declarations; Stanley 1978; Herzog 1970; Kunz 1970; Selmer 1977)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay rings*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Stanley 1978](https://doi.org/10.1016/0001-8708(78)90045-2), *Hilbert functions of graded algebras*; [Herzog 1970](https://doi.org/10.1007/bf01273309), *Generators and relations of abelian semigroups and semigroup rings*; [Kunz 1970](https://doi.org/10.1090/s0002-9939-1970-0265353-7), *The Value-Semigroup of a One-Dimensional Gorenstein Ring*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*


### Additive Subsemigroups of `ℕ` and `ℤ`

`PaperLib.NumberTheory.NumericalSemigroup.IntSubsemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/IntSubsemigroup.lean) · 24 public theorems · 2 definitions · 1,103 lines

This module develops the structural classification and finite-generation theory for additive subsemigroups (`AddSubsemigroup`) of `ℕ` and `ℤ`.

**Main declarations**

- `AddSubsemigroup.nsmul_mem_of_pos`, `AddSubsemigroup.mem_closure_singleton`, `AddSubsemigroup.coe_closure_singleton_zero`, `AddSubsemigroup.mem_closure_singleton_zero`, `AddSubsemigroup.mem_closure_pair`, `AddSubsemigroup.mem_closure_sdiff_zero_of_ne_zero`, `AddSubsemigroup.adjoinZero`, `AddSubsemigroup.adjoinZero_def`, `AddSubsemigroup.mem_adjoinZero`: elementary closure and zero-adjunction API for additive subsemigroups.
- `AddSubsemigroup.eq_bot_or_eq_singleton_zero_or_exists_pos`, `AddSubsemigroup.eq_singleton_zero_or_exists_pos`: trichotomy and nonempty dichotomy for `AddSubsemigroup ℕ`.
- `AddSubsemigroup.isAddFG_nat`: every `A : AddSubsemigroup ℕ` satisfies `IsAddFG A`.
- `AddSubsemigroup.nat_setGcd_pos_of_exists_pos`, `AddSubsemigroup.coe_subset_range_nat_setGcd_mul`, `AddSubsemigroup.finite_range_nat_setGcd_mul_sdiff`, `AddSubsemigroup.nat_cofinite_in_setGcd_mul`, `AddSubsemigroup.eq_nat_setGcd_of_subset_range_mul_of_finite_sdiff`, `AddSubsemigroup.adjoinZero_isNumericalSemigroup_iff`, `AddSubsemigroup.finite_compl_nat_iff_setGcd_eq_one`: cofinite `dℕ` structure and numerical semigroup criteria on `ℕ`.
- `AddSubsemigroup.zero_mem_of_pos_of_neg`, `AddSubsemigroup.neg_mem_of_pos_of_neg`, `AddSubsemigroup.addSubgroup_of_pos_of_neg`, `AddSubsemigroup.eq_range_int_mul_of_pos_of_neg`, `AddSubsemigroup.closure_pos_neg_eq_range_int_mul`: two-sided subsemigroups of `ℤ` are subgroups of the form `dℤ`.
- `AddSubsemigroup.intClassificationCase`, `AddSubsemigroup.intClassificationCase_def`, `AddSubsemigroup.intClassificationCase_zero_iff`, `AddSubsemigroup.intClassificationCase_one_iff`, `AddSubsemigroup.intClassificationCase_two_iff`, `AddSubsemigroup.intClassificationCase_three_iff`, `AddSubsemigroup.int_four_cases`, `AddSubsemigroup.int_classification_unique`, `AddSubsemigroup.int_classification`, `AddSubsemigroup.eq_of_coe_eq_range_int_mul`, `AddSubsemigroup.eq_of_subset_range_nat_mul_of_finite_sdiff`, `AddSubsemigroup.eq_of_subset_range_neg_nat_mul_of_finite_sdiff`: exhaustive and mutually exclusive four-way classification of nonempty `A : AddSubsemigroup ℤ` and parameter uniqueness.
- `AddSubsemigroup.isAddFG_int`: every `A : AddSubsemigroup ℤ` satisfies `IsAddFG A`.
- `AddSubsemigroup.closure_two_neg_three_eq_top`: concrete `ℤ`-generation witness alongside benchmarks distinguishing all four classes on `ℕ` and `ℤ`.

**Literature-linked results**

- *theorem, close match* — Cofiniteness in d N, universal finite generation of additive subsemigroups of N, and subgroup vs one-sided cone dichotomy in Z. (41 declarations; Selmer 1977; Aczél, Baker, Djoković et al. 1971)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*; [Aczél, Baker, Djoković et al. 1971](https://doi.org/10.1007/bf01819762), *Extensions of certain homomorphisms of subsemigroups to homomorphisms of groups*


### Irreducible and Pseudo-Symmetric Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.Irreducible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Irreducible.lean) · 25 public theorems · 2 definitions · 501 lines

Monotonicity of numerical semigroup invariants, Sylvester's two-generator Frobenius formula, and the Rosales–Branco reflection and conductor–genus characterizations of pseudo-symmetric and irreducible numerical semigroups on `AddSubmonoid ℕ`.

**Main declarations**

- `AddSubmonoid.IsNumericalSemigroup.mono`, `AddSubmonoid.numericalConductor_anti`, `AddSubmonoid.numericalFrobenius_anti`, `AddSubmonoid.le_numericalFrobenius_of_notMem`, `AddSubmonoid.numericalFrobenius_closure_pair`: monotonicity under semigroup inclusion and Sylvester's formula `F(⟨a, b⟩) = a * b - a - b` for coprime positive `a, b`.
- `AddSubmonoid.IsPseudoSymmetricNumerical`, `AddSubmonoid.isPseudoSymmetricNumerical_def`, `AddSubmonoid.isPseudoSymmetricNumerical_iff`, `AddSubmonoid.isPseudoSymmetricNumerical_iff_even_numericalFrobenius`, `AddSubmonoid.numericalConductor_eq_two_mul_numericalGenus_iff_odd_numericalFrobenius`: pseudo-symmetric numerical semigroups and parity/gap-reflection criteria.
- `AddSubmonoid.IsIrreducibleNumerical`, `AddSubmonoid.isIrreducibleNumerical_def`, `AddSubmonoid.isIrreducibleNumerical_iff`, `AddSubmonoid.isIrreducibleNumerical_iff_frobenius_reflection`, `AddSubmonoid.isIrreducibleNumerical_iff_conductor_genus`, `AddSubmonoid.sub_mem_of_isIrreducibleNumerical`, `AddSubmonoid.sub_mem_of_isIrreducibleNumerical_nat`: irreducible numerical semigroups and their Rosales–Branco characterizations.
- `AddSubmonoid.isIrreducibleNumerical_closure_two_three`, `AddSubmonoid.isPseudoSymmetricNumerical_closure_three_four_five`, `AddSubmonoid.isIrreducibleNumerical_closure_three_four_five`, `AddSubmonoid.not_isIrreducibleNumerical_closure_four_six_seven_nine`, `AddSubmonoid.not_isIrreducibleNumerical_closure_two_four`: concrete positive and negative irreducibility witnesses.

**Literature-linked results**

- *theorem, exact match* — Sylvester's two-generator Frobenius formula and Rosales-Branco characterization of irreducible numerical semigroups as symmetric (odd Frobenius) or pseudo-symmetric (even Frobenius). (25 declarations; Rosales & Branco 2003; Kunz 1970; Fröberg, Gottlieb & Häggkvist 1986)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Rosales & Branco 2003](https://doi.org/10.2140/pjm.2003.209.131), *Irreducible numerical semigroups*; [Kunz 1970](https://doi.org/10.1090/s0002-9939-1970-0265353-7), *The Value-Semigroup of a One-Dimensional Gorenstein Ring*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*


### Irreducible Decompositions and Rosales–Branco Bounds

`PaperLib.NumberTheory.NumericalSemigroup.IrreducibleDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/IrreducibleDecomp.lean) · 46 public theorems · 8 definitions · 606 lines

Flags: 1 formalization caveat

Finite irreducible decompositions, minimum irreducible decomposition number `irredDecompNumber`, pseudo-Frobenius numbers `pseudoFrobenius`, big pseudo-Frobenius numbers `bigPseudoFrobenius`, candidate Frobenius sets `irredFrobeniusCandidates`, and the Rosales–Branco upper and lower bounds for numerical semigroups `S : AddSubmonoid ℕ`.

**Main declarations**

- `AddSubmonoid.IsIrreducibleDecomp`, `AddSubmonoid.isIrreducibleDecomp_def`, `AddSubmonoid.isIrreducibleDecomp_iff`, `AddSubmonoid.irredDecompNumber`, `AddSubmonoid.exists_isIrreducibleDecomp`, `AddSubmonoid.exists_isIrreducibleDecomp_card_eq`, `AddSubmonoid.le_irredDecompNumber_iff`, `AddSubmonoid.irredDecompNumber_eq_iff`, `AddSubmonoid.irredDecompNumber_eq_one_of_isIrreducible`: finite irreducible decompositions and their minimum cardinality.
- `AddSubmonoid.pseudoFrobenius`, `AddSubmonoid.bigPseudoFrobenius`, `AddSubmonoid.irredFrobeniusCandidates`, `AddSubmonoid.rosalesBrancoLowerBound`: pseudo-Frobenius numbers `PF(S)`, big pseudo-Frobenius numbers `BPF(S)`, candidate Frobenius sets `ξ_S(a)`, and the Rosales–Branco lower-bound invariant `h(S)`.
- `AddSubmonoid.exists_isIrreducibleDecomp_card_le_bigPseudoFrobenius`, `AddSubmonoid.irredDecompNumber_le_bigPseudoFrobenius`, `AddSubmonoid.numericalFrobenius_toNat_mem_irredFrobeniusCandidates`, `AddSubmonoid.rosalesBrancoLowerBound_le_card_of_isIrreducibleDecomp`, `AddSubmonoid.rosalesBrancoLowerBound_le_irredDecompNumber`, `AddSubmonoid.card_le_rosalesBrancoLowerBound_of_singleton_candidates`: Rosales–Branco upper and lower bounds on irreducible decompositions.
- `AddSubmonoid.irredDecompNumber_closure_two_three`, `AddSubmonoid.irredDecompNumber_closure_three_four_five`, `AddSubmonoid.irredDecompNumber_closure_four_six_seven_nine`: concrete decomposition-number witnesses.

**Literature-linked results**

- *theorem, exact match* — Existence of finite irreducible decompositions and Rosales-Branco upper (type t(S)) and lower bounds on irredDecompNumber. (46 declarations; Rosales & Branco 2002; Rosales & Branco 2003)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Rosales & Branco 2002](https://doi.org/10.36045/bbms/1102715062), *Decomposition of a numerical semigroup as an intersection of irreducible numerical semigroups*; [Rosales & Branco 2003](https://doi.org/10.2140/pjm.2003.209.131), *Irreducible numerical semigroups*


### Maximal Minimal Generators and Reflected Gaps of Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.MaximalGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/MaximalGenerator.lean) · 11 public theorems · 2 definitions · 367 lines

This module develops general structural results on the largest minimal generator of a numerical semigroup $S \subseteq \mathbb{N}$, its characterization via symmetric numerical semigroups, the reflected-gap set $\mathrm{RG}(n, S)$, and Waldi's distinguished-gap upper bound for Wilf's inequality.

**Main declarations**

- `AddSubmonoid.le_two_mul_numericalGenus_add_one_of_mem_minimalGenerators`: every minimal generator $a$ of a numerical semigroup $S$ of genus $g$ satisfies $a \le 2g + 1$.
- `AddSubmonoid.mem_minimalGenerators_iff_reflection_bij`: $2g + 1$ is a minimal generator of $S$ if and only if $n \mapsto 2g + 1 - n$ induces a bijection from $\{1, \ldots, 2g\} \cap S$ onto $\{1, \ldots, 2g\} \setminus S$.
- `AddSubmonoid.eq_two_mul_numericalGenus_add_one_iff_isSymmetricNumerical_eraseMinGen`: for any minimal generator $a$ of $S$, $a = 2g + 1$ if and only if $S \setminus \{a\}$ is a symmetric numerical semigroup.
- `AddSubmonoid.IsSymmetricNumerical.lt_numericalFrobenius_of_mem_minimalGenerators`: every minimal generator of a symmetric numerical semigroup $S'$ of multiplicity $m \ge 3$ is strictly less than $F(S')$.
- `AddSubmonoid.reflectedGaps`: the set $\mathrm{RG}(n, S) = \{L \in \{1, \ldots, n - 1\} \mid L \notin S \wedge n - L \notin S\}$ of reflected gaps of $S$ with respect to $n$.
- `AddSubmonoid.IsDistinguishedGapSet`: predicate asserting that $D \subseteq \mathbb{N} \setminus S$ absorbs every gap of $S$ under translation by $S$, together with Waldi's inequality `AddSubmonoid.IsDistinguishedGapSet.wilf_bound`.

**Literature-linked results**

- *theorem, close match* — Sharp 2 g(S) + 1 upper bound on minimal generators (achieved iff symmetric of odd Frobenius number) and distinguished-gap Wilf bounds. (11 declarations; Fröberg, Gottlieb & Häggkvist 1986; Kunz 1970; Delgado 2020)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*; [Delgado 2020](https://doi.org/10.1007/978-3-030-40822-0_4), *Conjecture of Wilf: A Survey*; [Kunz 1970](https://doi.org/10.1090/s0002-9939-1970-0265353-7), *The Value-Semigroup of a One-Dimensional Gorenstein Ring*


### Explicit and Combinatorial Monomial Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.MonomialSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/MonomialSemigroup.lean) · 38 public theorems · 8 definitions · 1,123 lines

Flags: 3 formalization caveats

This module formalizes the Pfister–Steenbrink classification of monomial numerical semigroups `Γ : AddSubmonoid ℕ` (numerical semigroups whose semimodule category / punctual Hilbert scheme admits a smooth monomial characterization) and establishes the equivalence between the three explicit parametric families and the shift-union conductor criterion, together with the two-generator syzygy degree bound for semigroup ideals.

**Main declarations**

- `AddSubmonoid.monomialSemigroupTypeI`, `AddSubmonoid.monomialSemigroupTypeII`, `AddSubmonoid.monomialSemigroupTypeIII`: the three Pfister–Steenbrink explicit monomial numerical semigroup families, together with membership characterizations, numerical-semigroup proofs, multiplicities, and exact conductors.
- `AddSubmonoid.IsExplicitMonomialSemigroup`: predicate asserting that `Γ` belongs to one of the three explicit families (`Type I`, `Type II`, or `Type III`).
- `AddSubmonoid.shiftUnionConductor`, `AddSubmonoid.IsCombinatorialMonomialSemigroup`: the shift-union conductor `c(Γ ∪ (x + Γ))` and the combinatorial monomial semigroup criterion requiring `shiftUnionConductor Γ x ≤ k` whenever `x ∉ Γ` and `k ∈ Γ ∩ (x + Γ)`.
- `AddSubmonoid.isExplicitMonomialSemigroup_iff_isCombinatorialMonomialSemigroup`: full equivalence between `IsExplicitMonomialSemigroup` and `IsCombinatorialMonomialSemigroup` for every proper numerical semigroup `Γ ≠ ⊤`.
- `AddSubmonoid.intShiftUnionConductor`, `AddSubmonoid.intShiftUnionConductor_eq`, `AddSubmonoid.natShiftUnionConductor`, `AddSubmonoid.natShiftUnionConductor_eq`: integer and natural-number shift-conductor translation formulas under translation by `y : ℤ`.
- `AddSubmonoid.syzygy_two_gen_ge`: Pfister–Steenbrink two-generator syzygy bound `z < σ` for elements `z ∈ Γ \ Δ` of a `Γ`-ideal `Δ ⊆ Γ` when `γ₂ < γ₁` in `Δ` satisfy `γ₁ - γ₂ ∉ Γ`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between the three explicit Pfister-Steenbrink families and the combinatorial shift-union conductor criterion, plus two-generator ideal syzygy bounds. (38 declarations; Pfister & Steenbrink 1992; Herzog 1970)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay rings*; [Matlis 1973](https://doi.org/10.1007/bfb0061666), *1-Dimensional Cohen-Macaulay Rings*; [Pfister & Steenbrink 1992](https://doi.org/10.1016/0022-4049(92)90033-c), *Reduced Hilbert schemes for irreducible curve singularities*; [Herzog 1970](https://doi.org/10.1007/bf01273309), *Generators and relations of abelian semigroups and semigroup rings*


### The Semigroup Tree, Ordinarization Numbers, and Bras-Amorós Conjectures

`PaperLib.NumberTheory.NumericalSemigroup.Ordinarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Ordinarization.lean) · 85 public theorems · 16 definitions · 1,410 lines

Flags: 2 formalization caveats · states conjecture(s)

This module develops the genus stratification of numerical semigroups, ordinary numerical semigroups `S_g = {0} ∪ [g + 1, ∞)`, effective (right) generators `eg(S)` and effectivity `h(S)`, finiteness and small-genus classifications of `𝒮_g`, the semigroup tree equivalence `(Σ S : 𝒮_g, eg(S)) ≃ 𝒮_{g+1}`, Bras-Amorós's ordinarization transform `𝒪(S)` and ordinarization number `r(S)`, the small-element formula `r(S) = |S ∩ [1, g]|`, the sharp `⌊g / 2⌋` bound with uniqueness of `⟨2, 2g + 1⟩` for `g ≥ 1`, `g ∉ {3, 5}` (and sharpness witnesses `⟨3, 4⟩` and `⟨4, 5, 11⟩`), and the open Bras-Amorós Fibonacci, monotonicity, and ordinarization conjectures with their implications under standard Lean axioms.

**Main declarations**

- `AddSubmonoid.numericalSemigroupsOfGenus`, `AddSubmonoid.numericalSemigroupGenusCount`, `AddSubmonoid.ordinaryNumericalSemigroup`, `AddSubmonoid.effectiveGenerators`, `AddSubmonoid.numericalEffectivity`, `AddSubmonoid.numericalEffectivityCount`: genus stratum `𝒮_g`, genus count `N(g)`, ordinary semigroup `S_g`, effective generators `eg(S)`, effectivity `h(S)`, and stratified counts `t(g, h)`.
- `AddSubmonoid.finite_numericalSemigroupsOfGenus`, `AddSubmonoid.numericalSemigroupGenusCount_le_two_pow`, `AddSubmonoid.semigroupTreeEquiv`, `AddSubmonoid.sum_numericalEffectivity_eq_genusCount_succ`: finiteness of `𝒮_g`, `N(g) ≤ 2^{2g}`, small-genus classifications, and the semigroup tree bijection `(Σ S : 𝒮_g, eg(S)) ≃ 𝒮_{g+1}`.
- `AddSubmonoid.ordinarizationStep`, `AddSubmonoid.IsOrdinarizationChild`, `AddSubmonoid.ordinarizationNumber`, `AddSubmonoid.ordinarizationNumber_eq_ncard`, `AddSubmonoid.ordinarizationCount`, `AddSubmonoid.ordinarizationNumber_le_half_genus`, `AddSubmonoid.eq_closure_two_odd_of_ordinarizationNumber_eq_half`: ordinarization transform, `r(S) = |S ∩ [1, g]|`, `r(S) ≤ ⌊g / 2⌋`, and uniqueness of `⟨2, 2g + 1⟩` away from `g ∈ {3, 5}`.
- `AddSubmonoid.BrasAmorosFibonacciConjecture`, `AddSubmonoid.BrasAmorosMonotoneConjecture`, `AddSubmonoid.BrasAmorosOrdinarizationConjecture`, `AddSubmonoid.brasAmorosMonotoneConjecture_of_fibonacci`, `AddSubmonoid.brasAmorosMonotoneConjecture_of_ordinarization`, `AddSubmonoid.brasAmorosMonotoneConjecture_iff_sum_effectivity`: Bras-Amorós conjectures and their logical relationships under standard Lean axioms.

**Literature-linked results**

- *conjecture, exact match* — Bras-Amorós Fibonacci conjecture predicting N(g - 1) + N(g - 2) &lt;= N(g) for the number N(g) of numerical semigroups of genus g >= 2. (1 declaration; Bras-Amorós 2008; Zhai 2013)
- *conjecture, exact match* — Bras-Amorós monotonicity conjecture predicting N(g - 1) &lt;= N(g) for all genera g >= 1. (1 declaration; Bras-Amorós 2008; Kaplan 2012)
- *conjecture, exact match* — Bras-Amorós ordinarization conjecture predicting levelwise monotonicity n_{g, r} &lt;= n_{g + 1, r} across ordinarization numbers. (1 declaration; Bras-Amorós 2012; Bras-Amorós 2008)
- *theorem, exact match* — Genus-tree equivalence, small-genus classifications, ordinarization tree structure, formula r(S) = |S cap [1, g]|, and logical implications among the Bras-Amorós conjectures. (85 declarations; Bras-Amorós 2012; Bras-Amorós 2008; Kaplan 2012)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Bras-Amorós 2008](https://doi.org/10.1007/s00233-007-9014-8), *Fibonacci-like behavior of the number of numerical semigroups of a given genus*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*; [Kaplan 2012](https://doi.org/10.1016/j.jpaa.2011.10.038), *Counting numerical semigroups by genus and some cases of a question of Wilf*; [Bras-Amorós 2012](https://doi.org/10.1016/j.jpaa.2012.03.011), *The ordinarization transform of a numerical semigroup and semigroups with a large number of intervals*


### Proportionally Modular Numerical Semigroups and Toms Decompositions

`PaperLib.NumberTheory.NumericalSemigroup.ProportionallyModular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/ProportionallyModular.lean) · 61 public theorems · 6 definitions · 943 lines

This module develops quotient numerical semigroups `S / n`, proportionally modular and modular numerical semigroups `S(a, b, c) = {x ∈ ℕ | (a * x) % b ≤ c * x}`, the Rosales–Urbano-Blanco characterization of proportionally modular semigroups as quotients `⟨α₁, α₂⟩ / n` of two-generator numerical semigroups, systems of proportionally modular numerical semigroups (finite intersections), and the Rosales–García-Sánchez theorem identifying systems of proportionally modular semigroups with Toms decompositions `(⨅ i, ⟨α₁ i, α₂ i⟩) / n` having pairwise coprime parameters, together with the benchmarks `S(5, 8, 2) = ⟨2, 5⟩` and `¬ (⟨6, 21, 28⟩).IsSystemPropModular`.

**Main declarations**

- `AddSubmonoid.quotientNat`, `AddSubmonoid.mem_quotientNat_iff`, `AddSubmonoid.quotientNat_iInf`, `AddSubmonoid.quotientNat_mul`, `AddSubmonoid.IsNumericalSemigroup.quotientNat`: quotient `S / n` via preimage under left multiplication, lattice compatibility, and finite-complement preservation.
- `AddSubmonoid.propModSemigroup`, `AddSubmonoid.mem_propModSemigroup_iff_exists_nat`, `AddSubmonoid.IsProportionallyModular`, `AddSubmonoid.isProportionallyModular_and_ne_top_iff`, `AddSubmonoid.IsModularNumerical`, `AddSubmonoid.isModularNumerical_and_ne_top_iff`: proportionally modular submonoids `S(a, b, c)`, lattice-cone characterization, and reduced parameters `0 < c < a < b` for proper proportionally modular and modular numerical semigroups.
- `AddSubmonoid.mem_quotientNat_closure_pair_iff_exists_nat`, `AddSubmonoid.isProportionallyModular_quotientNat_closure_pair`, `AddSubmonoid.exists_toms_block_of_lt`, `AddSubmonoid.isProportionallyModular_iff_exists_quotient_closure_pair`, `AddSubmonoid.isProportionallyModular_iff_exists_pairwise_coprime_quotient`: lattice-cone characterization of `⟨q₁, q₂⟩ / (p₂ q₁ - p₁ q₂)`, uniform-prime pairwise-coprime quotient representation for proper `S(a, b, c)`, and the Rosales–Urbano-Blanco equivalence.
- `AddSubmonoid.IsSystemPropModular`, `AddSubmonoid.HasTomsDecomposition`, `AddSubmonoid.IsSystemPropModular.exists_toms_decomposition_two_le`, `AddSubmonoid.isSystemPropModular_iff_hasTomsDecomposition`: systems of proportionally modular semigroups, Toms decompositions, and the Rosales–García-Sánchez theorem.
- `AddSubmonoid.propModSemigroup_five_eight_two`, `AddSubmonoid.isProportionallyModular_closure_two_five`, `AddSubmonoid.mem_37_of_isProportionallyModular_of_subset`, `AddSubmonoid.not_isSystemPropModular_closure_six_twentyOne_twentyEight`: explicit evaluation `S(5, 8, 2) = ⟨2, 5⟩` and obstruction proving `⟨6, 21, 28⟩` is not an SPM semigroup.

**Literature-linked results**

- *theorem, exact match* — Characterization of proportionally modular semigroups as quotients of two-generator semigroups and equivalence of SPM semigroups with Toms decompositions. (61 declarations; Rosales, García-Sánchez, García-García & Urbano-Blanco 2003; Selmer 1977)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Rosales, García-Sánchez, García-García & Urbano-Blanco 2003](https://doi.org/10.1016/j.jnt.2003.06.002), *Proportionally modular diophantine inequalities*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*


### Selmer's Formulas, Pseudo-Frobenius Numbers, Type, and Wilf's Conjecture

`PaperLib.NumberTheory.NumericalSemigroup.PseudoFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/PseudoFrobenius.lean) · 72 public theorems · 15 definitions · 1,115 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops Selmer's Apéry-set formulas for the Frobenius number and genus of a numerical semigroup, embedding dimension, factorization length sets and homogeneity, affine closure maps, the semigroup partial order `SemigroupLE`, the pseudo-Frobenius set `PF(S)` and semigroup type `t(S)`, the Rosales–García-Sánchez characterization of `PF(S)` via maximal Apéry elements, the sporadic element count `n(S)` and Fröberg–Gottlieb–Häggkvist bound `F(S) ≤ (t(S) + 1) n(S) - 1`, and Wilf's inequality and open conjecture `AddSubmonoid.WilfConjecture`.

**Main declarations**

- `AddSubmonoid.numericalFrobenius_eq_max'_aperySet_sub`, `AddSubmonoid.numericalFrobenius_eq_sSup_aperySet_sub`, `AddSubmonoid.numericalGenus_eq_sum_aperySet_div`, `AddSubmonoid.two_mul_mul_numericalGenus_add`, `AddSubmonoid.numericalGenus_cast_rat_eq`: Selmer's Frobenius and genus formulas via Apéry sets.
- `AddSubmonoid.embeddingDimension`, `AddSubmonoid.lengthSet`, `AddSubmonoid.minimalLength`, `AddSubmonoid.IsHomogeneousNumerical`: embedding dimension `e(S)`, minimal-generator factorization length sets, minimal length `m_S(s)`, and homogeneity of a numerical semigroup.
- `AddSubmonoid.IsClosedUnderAffineMap`, `AddSubmonoid.IsClosedUnderAffine`: closure of nonzero elements under affine maps `x ↦ α x + β`.
- `AddSubmonoid.SemigroupLE`, `AddSubmonoid.semigroupMaximals`, `AddSubmonoid.pseudoFrobeniusSet`, `AddSubmonoid.numericalType`, `AddSubmonoid.pseudoFrobeniusSet_eq_image_semigroupMaximals_aperySet`: semigroup order `≤_S`, pseudo-Frobenius numbers `PF(S)`, semigroup type `t(S)`, and Rosales–García-Sánchez's maximals-of-Apéry characterization.
- `AddSubmonoid.sporadicSet`, `AddSubmonoid.sporadicCount`, `AddSubmonoid.numericalGenus_le_numericalType_mul_sporadicCount`, `AddSubmonoid.numericalFrobenius_le_mul_sporadicCount`: sporadic elements below the conductor and the Fröberg–Gottlieb–Häggkvist bound `F(S) ≤ (t(S) + 1) n(S) - 1`.
- `AddSubmonoid.IsWilfNumerical`, `AddSubmonoid.WilfConjecture`, `AddSubmonoid.IsWilfNumerical.of_numericalType_add_one_le_embeddingDimension`, `AddSubmonoid.isWilfNumerical_of_isSymmetricNumerical`: Wilf's inequality, sufficient type-embedding-dimension and symmetry criteria, Wilf's open conjecture, and concrete witnesses.

**Literature-linked results**

- *conjecture, exact match* — Wilf's open conjecture asserting F(S) &lt;= e(S) n(S) - 1 for every numerical semigroup S. (1 declaration; Wilf 1978; Fröberg, Gottlieb & Häggkvist 1986; Delgado 2020)
- *theorem, exact match* — Selmer's Apéry-set formulas for Frobenius number and genus, characterization of PF(S) as maximal Apéry elements, and Fröberg-Gottlieb-Häggkvist type bounds. (72 declarations; Selmer 1977; Fröberg, Gottlieb & Häggkvist 1986; Wilf 1978)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Wilf 1978](https://doi.org/10.1080/00029890.1978.11994639), *A Circle-of-Lights Algorithm for the Money-Changing Problem*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*; [Delgado 2020](https://doi.org/10.1007/978-3-030-40822-0_4), *Conjecture of Wilf: A Survey*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*


### Numerical Semigroup Extensions: Integer Lift, Domination Duality, and Minimal Multiplicity

`PaperLib.NumberTheory.NumericalSemigroup.PseudoFrobeniusDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/PseudoFrobeniusDuality.lean) · 37 public theorems · 2 definitions · 490 lines

This module extends the canonical numerical-semigroup theory of `TauCeti.NumberTheory.NumericalSemigroup.Basic`, `PaperLib.AlgebraicGeometry.Singularity.WeierstrassSemigroup`, `PaperLib.NumberTheory.NumericalSemigroup.Apery`, `PaperLib.NumberTheory.NumericalSemigroup.PseudoFrobenius`, and `PaperLib.NumberTheory.NumericalSemigroup.Wilf.MaximalEmbedding` on `AddSubmonoid ℕ` with:

- Proper-semigroup lower bounds (`two_le_numericalMultiplicity_of_ne_top`, `two_le_numericalConductor_of_ne_top`, `one_le_numericalFrobenius_of_ne_top`), `notMem_of_pos_of_lt_numericalMultiplicity`, and `IsNumericalSemigroup.numericalMultiplicity_eq_one_iff`.
- Sylvester's two-generator conductor and Frobenius formulas (`Nat.Coprime.numericalConductor_closure_pair`, `Nat.Coprime.numericalFrobenius_closure_pair`).
- The integer-lifted membership predicate `AddSubmonoid.memInt` and domination duality `AddSubmonoid.IsNumericalSemigroup.exists_mem_pseudoFrobeniusSet_sub_mem`.
- Additive decomposition into minimal generators (`exists_mem_minimalGenerators_add_mem`), the minimal-generator pseudo-Frobenius test (`mem_pseudoFrobeniusSet_iff_minimalGenerators`), and `minimalGeneratorsFinset`.
- Pseudo-Frobenius and Frobenius formulas in the minimal-multiplicity (maximal embedding dimension) case (`IsMaximalEmbeddingDimension.pseudoFrobeniusSet_eq`, `IsMaximalEmbeddingDimension.ncard_pseudoFrobeniusSet_eq`, `IsMaximalEmbeddingDimension.numericalFrobenius_eq`, `IsMaximalEmbeddingDimension.numericalFrobenius_sub_one_mem_pseudoFrobeniusSet_iff`), plus concrete evaluations on `⟨2, 3⟩` and `⟨3, 4, 5⟩`.

**Public declarations** (extracted from source; the module docstring lists none)

`notMem_of_pos_of_lt_numericalMultiplicity`, `IsNumericalSemigroup.numericalMultiplicity_eq_one_iff`, `IsNumericalSemigroup.two_le_numericalMultiplicity_of_ne_top`, `IsNumericalSemigroup.two_le_numericalConductor_of_ne_top`, `IsNumericalSemigroup.one_le_numericalFrobenius_of_ne_top`, `Nat.Coprime.numericalFrobenius_closure_pair`, `Nat.Coprime.numericalConductor_closure_pair`, `memInt`, `memInt_natCast`, `memInt_top`, `nonneg_of_memInt`, `not_memInt_of_neg`, `memInt_add`, `IsNumericalSemigroup.not_memInt_numericalFrobenius`, `IsNumericalSemigroup.memInt_of_numericalFrobenius_lt`, `IsNumericalSemigroup.isGreatest_compl_memInt_numericalFrobenius`, `mem_pseudoFrobeniusSet_iff_memInt`, `IsNumericalSemigroup.exists_mem_pseudoFrobeniusSet_sub_mem`, `exists_mem_minimalGenerators_add_mem`, `mem_pseudoFrobeniusSet_iff_minimalGenerators`, `minimalGeneratorsFinset`, `IsMaximalEmbeddingDimension.pseudoFrobeniusSet_eq`, `IsMaximalEmbeddingDimension.ncard_pseudoFrobeniusSet_eq`, `IsMaximalEmbeddingDimension.numericalFrobenius_eq`, `IsMaximalEmbeddingDimension.numericalFrobenius_sub_one_mem_pseudoFrobeniusSet_iff`, `numericalMultiplicity_closure_two_three`, `numericalConductor_closure_two_three`, `numericalFrobenius_closure_two_three`, `minimalGenerators_closure_two_three`, `pseudoFrobeniusSet_closure_two_three`, `numericalMultiplicity_closure_three_four_five`, `numericalFrobenius_closure_three_four_five`, `minimalGenerators_closure_three_four_five`, `pseudoFrobeniusSet_closure_three_four_five`

**Literature-linked results**

- *theorem, close match* — Domination of every gap by a pseudo-Frobenius element under SemigroupLE and oversemigroup duality relations. (37 declarations; Fröberg, Gottlieb & Häggkvist 1986; Rosales, García-Sánchez, García-García & Jiménez Madrid 2003; Selmer 1977)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*; [Rosales, García-Sánchez, García-García & Jiménez Madrid 2003](https://doi.org/10.1007/s00233-002-0007-3), *The oversemigroups of a numerical semigroup*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*


### Semigroup Polynomials, Apéry Multisection, and Quotient Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Quotient.lean) · 59 public theorems · 3 definitions · 984 lines

Flags: 1 formalization caveat

This module develops the semigroup polynomial `A_S(X) = 1 - (1 - X) * Φ_S(X)`, the residue-class minimal representative function `aperyMin S s k = inf {u ∈ S | u ≡ k [MOD s]}` with its gap-counting and root-of-unity multisection identities, and the quotient numerical semigroup `S / d = {n ∈ ℕ | d * n ∈ S}` together with root-of-unity and rational Apéry genus formulas.

**Main declarations**

- `AddSubmonoid.semigroupPolynomial`: the polynomial `1 - (1 - X) * S.gapPolynomial R` satisfying `(S.semigroupPolynomial R : R⟦X⟧) = (1 - X) * S.hilbertSeries R`, together with evaluation API and the coprime two-generator identity `AddSubmonoid.mul_semigroupPolynomial_closure_pair`.
- `AddSubmonoid.aperyMin`: minimal representative `inf {u ∈ S | u ≡ k [MOD s]}`, residue-class gap characterizations, Apéry geometric decompositions of `S.gapPolynomial R`, Selmer's genus formula `AddSubmonoid.numericalGenus_eq_sum_aperyMin_div`, root-of-unity multisection formulas `AddSubmonoid.sum_primitiveRoot_eval_gapPolynomial_mul`, `AddSubmonoid.pow_aperyMin_div_eq_one_add_sum_gapPolynomial`, and `AddSubmonoid.aperyMin_div_eq_sum_gapPolynomial`, and the two-generator formula `AddSubmonoid.aperyMin_closure_pair`.
- `AddSubmonoid.numericalQuotient`, `AddSubmonoid.IsNumericalSemigroup.numericalQuotient`: quotient submonoid `S / d` and closure of numerical semigroups under quotients.
- `AddSubmonoid.numericalGenus_numericalQuotient_eq_sum_range`, `AddSubmonoid.numericalGenus_numericalQuotient_eq_add_sum_Ico`, `AddSubmonoid.numericalGenus_numericalQuotient_eq_semigroupPolynomial`, `AddSubmonoid.sum_Ico_one_div_one_sub_primitiveRoot`, `AddSubmonoid.numericalGenus_numericalQuotient_eq_sub_hilbertRat`, `AddSubmonoid.mul_aperyMin_numericalQuotient`, `AddSubmonoid.numericalGenus_numericalQuotient_eq_sum_aperyMin`: root-of-unity and rational Apéry formulas for the genus of `S / d`, verified on `⟨3, 5⟩ / 2` and `⟨3, 5⟩ / 4`.

**Literature-linked results**

- *theorem, close match* — Root-of-unity multisection identities and rational Apéry genus formulas for quotient numerical semigroups. (59 declarations; Selmer 1977; Rosales, García-Sánchez, García-García & Urbano-Blanco 2003; Stanley 1978)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*; [Rosales, García-Sánchez, García-García & Urbano-Blanco 2003](https://doi.org/10.1016/j.jnt.2003.06.002), *Proportionally modular diophantine inequalities*; [Stanley 1978](https://doi.org/10.1016/0001-8708(78)90045-2), *Hilbert functions of graded algebras*


### Relative Ideals, Residuation, and the Canonical Ideal of a Numerical Semigroup

`PaperLib.NumberTheory.NumericalSemigroup.RelativeIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/RelativeIdeal.lean) · 104 public theorems · 15 definitions · 1,163 lines

This module formalizes relative ideals (fractional semigroup ideals) `I ⊆ ℤ` of an additive submonoid `S ≤ ℕ`, integer translation over numerical semigroups, unique minimum elements and normalization, semigroup residuation (`H - K`), the `S`-dual `I* = S - I` and `S`-reflexivity, the classification of relative ideals of `ℕ = ⊤`, and the canonical relative ideal `K(S)` of a numerical semigroup together with its symmetry characterization (`K(S) = S ↔ S` is symmetric) and universal canonical reflexivity (`K(S) - (K(S) - I) = I`).

**Main declarations**

- `AddSubmonoid.NumericalRelativeIdeal`, `AddSubmonoid.intSubmonoid`, `AddSubmonoid.mem_intSubmonoid_iff`, `AddSubmonoid.mem_intSubmonoid_iff_nonneg_and_toNat`, `AddSubmonoid.intSubmonoid_top`: relative ideals `I ⊆ ℤ` of `S ≤ ℕ` and the integer embedding of `S`.
- `AddSubmonoid.NumericalRelativeIdeal.IsIntegral`, `AddSubmonoid.NumericalRelativeIdeal.toRelativeIdeal`, `AddSubmonoid.NumericalRelativeIdeal.translate`, `AddSubmonoid.NumericalRelativeIdeal.IsIsomorphic`, `AddSubmonoid.NumericalRelativeIdeal.minElem`, `AddSubmonoid.NumericalRelativeIdeal.normalize`, `AddSubmonoid.NumericalRelativeIdeal.IsNormalized`, `AddSubmonoid.NumericalRelativeIdeal.isIsomorphic_iff_normalize_eq`: integral relative ideals, translation over numerical semigroups, unique minima, normalization, and translation isomorphism.
- `AddSubmonoid.NumericalRelativeIdeal.colon`, `AddSubmonoid.NumericalRelativeIdeal.le_colon_colon`, `AddSubmonoid.NumericalRelativeIdeal.colon_colon_colon`, `AddSubmonoid.NumericalRelativeIdeal.colon_toRelativeIdeal`, `AddSubmonoid.NumericalRelativeIdeal.span`, `AddSubmonoid.NumericalRelativeIdeal.sDual`, `AddSubmonoid.NumericalRelativeIdeal.IsSReflexive`: residuation `H - K`, finitely generated relative ideals, `S`-duality, `S`-reflexivity, and the `ℕ = ⊤` classification.
- `AddSubmonoid.canonicalRelativeIdeal`, `AddSubmonoid.shiftedCanonicalRelativeIdeal`, `AddSubmonoid.isSymmetricNumerical_iff_forall_int_xor`, `AddSubmonoid.canonicalRelativeIdeal_eq_toRelativeIdeal_iff`, `AddSubmonoid.canonicalRelativeIdeal_sub_self`, `AddSubmonoid.canonicalRelativeIdeal_sub_sub_cancel`: the canonical relative ideal `K(S)`, symmetry duality, universal canonical reflexivity, and concrete witnesses for `⟨2, 3⟩` and `⟨5, 6, 8⟩`.

**Literature-linked results**

- *theorem, close match* — Double-dual reflexivity of the canonical ideal K(S) and characterization of symmetric numerical semigroups by K(S) = S. (104 declarations; Barucci & Fröberg 1997; Kunz 1970; Fröberg, Gottlieb & Häggkvist 1986)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay rings*; [Matlis 1973](https://doi.org/10.1007/bfb0061666), *1-Dimensional Cohen-Macaulay Rings*; [Barucci & Fröberg 1997](https://doi.org/10.1006/jabr.1996.6837), *One-Dimensional Almost Gorenstein Rings*; [Kunz 1970](https://doi.org/10.1090/s0002-9939-1970-0265353-7), *The Value-Semigroup of a One-Dimensional Gorenstein Ring*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*


### Repunit Interval Sums and Base-`a` Residual Tuples

`PaperLib.NumberTheory.NumericalSemigroup.ResidualTuple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/ResidualTuple.lean) · 31 public theorems · 6 definitions · 550 lines

This module develops monotonicity and interval-sum identities for base-`a` repunits `Nat.repunit a n` together with the combinatorics and colexicographic order theory of base-`a` residual `r`-tuples `α : Fin r → ℕ`, proved under standard Lean axioms.

**Main declarations**

- `Nat.sub_one_mul_repunit_add_one`, `Nat.repunit_strictMono`, `Nat.repunit_eq_sum_Ico`: non-truncated geometric-sum identity, strict monotonicity, and interval-sum identity for `Nat.repunit`.
- `Nat.IsResidualTuple`, `Nat.isResidualTuple_def`, `Nat.isResidualTuple_iff`, `Nat.isResidualTuple_zero`, `Nat.isResidualTuple_zero_fun`, `Nat.isResidualTuple_snoc_iff`, `Nat.isResidualTuple_castSucc`, `Nat.isResidualTuple_take`: base-`a` residual `r`-tuples and prefix/snoc characterizations.
- `Nat.residualTuples`, `Nat.residualTuples_zero`, `Nat.mem_residualTuples_iff`, `Nat.card_residualTuples`, `Nat.sum_residualTuples_succ`: explicit `Finset` of base-`a` residual `r`-tuples, cardinality `Nat.repunit a (r + 1)`, and recursive summation identity.
- `Nat.sum_residualTuple_lt`, `Nat.toColex_lt_iff_sum_lt`, `Nat.toColex_le_iff_sum_le`: weighted upper bound and colexicographic order equivalence for arbitrary super-base weights.
- `Nat.repunitEval`, `Nat.repunitEval_lt_repunit`, `Nat.toColex_lt_iff_repunitEval_lt`, `Nat.toColex_le_iff_repunitEval_le`, `Nat.injOn_repunitEval_residualTuples`, `Nat.image_repunitEval_residualTuples`, `Nat.existsUnique_repunitEval_eq`, `Nat.card_residualTuples_le_colex`, `Nat.residualTupleOrderIso`: repunit evaluation, unique representation of `0 ≤ t < Nat.repunit a (r + 1)`, colexicographic initial-segment cardinality `1 + Nat.repunitEval a α`, and order isomorphism onto `Fin (Nat.repunit a (r + 1))`.
- `Nat.two_mul_sum_residualTuples_coord`: coordinate sum identity `2 * ∑ α ∈ Nat.residualTuples a r, α j = a ^ (r + 1) + a ^ (r - j.1)`.

**Literature-linked results**

- *theorem, close match* — Interval-sum repunit identities, exact cardinality of base-a residual r-tuples, and order-isomorphism properties. (31 declarations; Selmer 1977; Kaplan 2012)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*; [Kaplan 2012](https://doi.org/10.1016/j.jpaa.2011.10.038), *Counting numerical semigroups by genus and some cases of a question of Wilf*


### Isomorphism and Surjective Rigidity of Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.Rigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Rigidity.lean) · 12 public theorems · 0 definitions · 219 lines

This module formalizes Higgins' (1969) rigidity theorem for numerical semigroups `S : AddSubmonoid ℕ` (`S.IsNumericalSemigroup`): every additive homomorphism `S₁ →ₙ+ S₂` (or `S₁ →+ S₂`) from a numerical semigroup is multiplication by a fixed natural number `d`, every surjective homomorphism between numerical semigroups has `d = 1` and forces `S₁ = S₂`, any additive equivalence `S₁ ≃+ S₂` is pointwise the identity (so `Nonempty (S₁ ≃+ S₂) ↔ S₁ = S₂`), and every numerical semigroup has a trivial automorphism group (`Subsingleton (AddAut S)`).

**Main declarations**

- `AddSubmonoid.IsNumericalSemigroup.exists_nat_mul_eq_of_addHom`, `AddSubmonoid.IsNumericalSemigroup.exists_nat_mul_eq_of_addMonoidHom`: every additive homomorphism out of a numerical semigroup acts as `x ↦ d * x`.
- `AddSubmonoid.IsNumericalSemigroup.surjective_addHom_apply_eq`, `AddSubmonoid.IsNumericalSemigroup.eq_of_surjective_addHom`, `AddSubmonoid.IsNumericalSemigroup.surjective_addMonoidHom_apply_eq`, `AddSubmonoid.IsNumericalSemigroup.eq_of_surjective_addMonoidHom`: surjective additive homomorphisms between numerical semigroups act as the identity and force equality.
- `AddSubmonoid.IsNumericalSemigroup.addEquiv_apply_eq`, `AddSubmonoid.IsNumericalSemigroup.eq_of_addEquiv`, `AddSubmonoid.IsNumericalSemigroup.nonempty_addEquiv_iff`: Higgins' isomorphism rigidity theorem.
- `AddSubmonoid.IsNumericalSemigroup.subsingleton_addAut`: triviality of `AddAut S`.
- `AddSubmonoid.not_nonempty_addEquiv_closure_two_three_two_five`, `AddSubmonoid.exists_addEquiv_ne_not_isNumericalSemigroup`: examples showing non-isomorphic numerical semigroups and the necessity of the finite-complement hypothesis.

**Literature-linked results**

- *theorem, exact match* — Rigidity theorem proving every additive homomorphism out of a numerical semigroup is scalar multiplication, every surjection is the identity, and isomorphic numerical semigroups are equal. (12 declarations; Aczél, Baker, Djoković et al. 1971)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Aczél, Baker, Djoković et al. 1971](https://doi.org/10.1007/bf01819762), *Extensions of certain homomorphisms of subsemigroups to homomorphisms of groups*


### Selmer's Frobenius Bound via Kneser Sumset Spanning

`PaperLib.NumberTheory.NumericalSemigroup.SelmerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/SelmerBound.lean) · 18 public theorems · 0 definitions · 856 lines

This module formalizes Selmer's upper bound on the Frobenius number of a numerical semigroup via Kneser's addition theorem in finite cyclic groups (`Selmer 1977, Theorem 1`), together with minimal-generator and gcd-scaling reductions and concrete sharpness witnesses.

**Main declarations**

- `Finset.two_mul_card_div_nsmul_eq_univ`: for a generating subset `A` of a finite additive commutative group `G` with `0 ∈ A` and `2 ≤ #A`, `(2 * (Fintype.card G / #A)) • A = univ`.
- `ZMod.two_mul_div_nsmul_eq_univ`: specialization of Kneser spanning to `ZMod m` (`[NeZero m]`).
- `AddSubmonoid.mul_mem_closure_iff_mem_closure_div`: gcd-scaling invariance for membership in `AddSubmonoid.closure (S : Set ℕ)`.
- `AddSubmonoid.numericalMultiplicity_mem_minimalGenerators`, `AddSubmonoid.toFinset_minimalGenerators_nonempty`, `AddSubmonoid.two_le_card_toFinset_minimalGenerators`, `AddSubmonoid.min'_toFinset_minimalGenerators`, `AddSubmonoid.minimalGenerators_closure_finset_props`: minimal generator properties of a numerical semigroup and finite generating sets.
- `AddSubmonoid.selmerBound_mem_closure`, `AddSubmonoid.numericalFrobenius_le_selmerBound`, `AddSubmonoid.numericalFrobenius_le_selmerBound_of_isNumericalSemigroup`: Selmer's upper bound `F(S) ≤ 2 sₙ ⌊s₁ / n⌋ - s₁` for minimal generating sets.
- `AddSubmonoid.selmerBound_scaled_mem_closure_of_injOn`, `AddSubmonoid.one_mem_div_image_setGcd_iff`, `AddSubmonoid.mul_gcd_mem_closure_of_selmer_gt`, `AddSubmonoid.selmerBound_scaled_mem_closure`: scaled `gcd = g` versions for general finite subsets `S ⊆ ℕ₊`, including passing to the minimal generating subset when redundant generators are present.
- `AddSubmonoid.numericalFrobenius_two_five_gt_selmer_penultimate`, `AddSubmonoid.numericalFrobenius_two_three_four_gt_selmer_nonminimal`, `AddSubmonoid.numericalFrobenius_three_four_eq_selmerBound`, `AddSubmonoid.numericalFrobenius_three_five_seven_le_selmerBound`: sharpness and hypothesis-necessity witnesses.

**Literature-linked results**

- *theorem, exact match* — Selmer's upper bound F(S) &lt;= 2 floor(a_e / e) - a_1 (and minimal-generator/gcd-scaled variants) proved via Kneser sumset spanning in Z/dZ. (16 declarations; Selmer 1977)

**Sources**: [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*


### Semigroup Quadratic Forms, Mixed-Hook Identities, and Cone Positivity

`PaperLib.NumberTheory.NumericalSemigroup.SemigroupThetaSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/SemigroupThetaSeries.lean) · 56 public theorems · 16 definitions · 1,453 lines

For coprime integers $a, b > 1$, the two-generator numerical semigroup $\Gamma_{a,b} = \langle a, b \rangle \subseteq \mathbb{N}$ has finite gap set $\mathcal{G}_{a,b} = \mathbb{N} \setminus \Gamma_{a,b}$ of cardinality $(a - 1)(b - 1)/2$ and Frobenius number $a b - a - b$ (Ramírez Alfonsín, *The Diophantine Frobenius Problem*, Oxford University Press, 2005). Ordering $\mathcal{G}_{a,b}$ by divisibility in $\Gamma_{a,b}$ identifies $\mathcal{G}_{a,b}$ with the lattice points inside an $a \times b$ rectangle strictly below the anti-diagonal, and upward-closed subsets of $\mathcal{G}_{a,b}$ with Young diagrams inside the rectangle.

**Main declarations**

- `AddSubmonoid.pairSemigroup`, `AddSubmonoid.pairGapFinset`, `AddSubmonoid.pairRectFinset`, `AddSubmonoid.pairRectEquivGap`: two-generator numerical semigroup $\Gamma_{a,b}$, gap finset $\mathcal{G}_{a,b}$, anti-diagonal rectangle $\mathcal{Y}_{a,b}$, bijection $(x, y) \mapsto a b - a x - b y$, cardinality $(a - 1)(b - 1)/2$, Frobenius maximum $a b - a - b$, and coordinatewise semigroup order characterization.
- `AddSubmonoid.semigroupU`: second finite-difference step kernel $U_{a,b}(x) = \mathbf{1}_{x \ge 0} - \mathbf{1}_{x \ge a} - \mathbf{1}_{x \ge b} + \mathbf{1}_{x \ge a + b}$.
- `YoungDiagram.singleMixedHook`, `YoungDiagram.mixedHookTerm`, `YoungDiagram.sum_semigroupU_cells_eq_sum_mixedHookTerm`, `YoungDiagram.sum_semigroupU_cells_nonneg`, `YoungDiagram.two_le_sum_semigroupU_cells_self`: mixed-hook identity and positivity for nested Young diagrams $M \le L$.
- `AddSubmonoid.semigroupQuadForm`, `AddSubmonoid.semigroupQuadFormReal`, `AddSubmonoid.semigroupSupNorm`, `AddSubmonoid.semigroupConeReal`, `AddSubmonoid.semigroupIntCone`, `AddSubmonoid.inv_card_mul_supNorm_sq_le_semigroupQuadFormReal`, `AddSubmonoid.inv_card_sq_mul_sum_sq_le_semigroupQuadFormReal`: $Q_{a,b}$, the real and integral semigroup cones, and Huang's cone inequality under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Mixed-hook identity relating gap divisibility counts to Young-diagram hook differences and positive-definiteness / cone bounds for Q_{a,b}. (56 declarations; Oblomkov & Shende 2012; Gorsky & Mazin 2013)

**Sources**: [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Oblomkov & Shende 2012](https://doi.org/10.1215/00127094-1593281), *The Hilbert scheme of a plane curve singularity and the HOMFLY polynomial of its link*; [Gorsky & Mazin 2013](https://doi.org/10.1007/s10801-013-0443-z), *Compactified Jacobians and q,t-Catalan numbers, II*


### Semimodules of Numerical Semigroups, Colength Trees, Syzygies, and Truncation Bounds

`PaperLib.NumberTheory.NumericalSemigroup.Semimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Semimodule.lean) · 67 public theorems · 17 definitions · 1,351 lines

Flags: 3 formalization caveats

This module develops the theory of `Γ`-semimodules (ideals) `Δ ⊆ Γ` of an additive submonoid `Γ : AddSubmonoid ℕ`, building directly on `TauCeti.NumberTheory.NumericalSemigroup.Basic`:

1. **Semimodules**: `AddSubmonoid.IsSemimodule`, bundled `AddSubmonoid.Semimodule Γ` with `SetLike`, `PartialOrder`, `Semimodule.top Γ`, `Semimodule.maxIdeal Γ`, and `Semimodule.bot Γ`.
2. **Minimal module generators**: `AddSubmonoid.minimalModuleGenerators`, unique minimal generation, residue injectivity modulo `Γ.numericalMultiplicity`, finiteness, and the bound `|𝒢_Γ(Δ)| ≤ m(Γ)`.
3. **Colength strata, Frobenius insertion, generator erasure, and the colength tree**: `AddSubmonoid.moduleColength`, `AddSubmonoid.colengthSemimodules`, `AddSubmonoid.moduleFrobenius`, `AddSubmonoid.insertModuleFrobenius`, `AddSubmonoid.eraseModuleMinGen`, colength shift lemmas, inverse parent-child identities, finiteness of every colength stratum, iteration to `Semimodule.maxIdeal Γ`, and the rooted tree property `SimpleGraph.IsTree (semimoduleTreeGraph Γ)` up to `Γ.numericalConductor`.
4. **Module syzygies and effective truncation bound**: `AddSubmonoid.moduleSyzygy`, `AddSubmonoid.effectiveTruncBound`, diameter bound `γ_max - γ_min ≤ c(Γ) - 1`, Frobenius colength bound `F_Γ(Δ) ≤ (ℓ - 1) m(Γ) + (c(Γ) - 1)`, and the effective generator bound `γ ≤ (c(Γ) - 1)(m(Γ) + 2)` for all `1 ≤ ℓ ≤ c(Γ)`.

**Main declarations**

- `AddSubmonoid.IsSemimodule`, `AddSubmonoid.isSemimodule_iff`, `AddSubmonoid.Semimodule`, `AddSubmonoid.Semimodule.top`, `AddSubmonoid.Semimodule.maxIdeal`, `AddSubmonoid.Semimodule.bot`: `Γ`-semimodules and canonical ideals.
- `AddSubmonoid.minimalModuleGenerators`, `AddSubmonoid.mem_minimalModuleGenerators_iff`, `AddSubmonoid.exists_minimalModuleGenerators_add_mem`, `AddSubmonoid.minimalModuleGenerators_unique`, `AddSubmonoid.injOn_mod_numericalMultiplicity_minimalModuleGenerators`, `AddSubmonoid.finite_minimalModuleGenerators`, `AddSubmonoid.ncard_minimalModuleGenerators_le_numericalMultiplicity`: minimal module generators and the multiplicity bound.
- `AddSubmonoid.moduleColength`, `AddSubmonoid.colengthSemimodules`, `AddSubmonoid.moduleFrobenius`, `AddSubmonoid.insertModuleFrobenius`, `AddSubmonoid.eraseModuleMinGen`, `AddSubmonoid.mem_colengthSemimodules_eraseModuleMinGen`, `AddSubmonoid.mem_colengthSemimodules_insertModuleFrobenius`, `AddSubmonoid.moduleFrobenius_mem_minimalModuleGenerators_insertModuleFrobenius`, `AddSubmonoid.eraseModuleMinGen_insertModuleFrobenius`, `AddSubmonoid.exists_eraseModuleMinGen_eq`, `AddSubmonoid.colengthSemimodules_zero`, `AddSubmonoid.colengthSemimodules_one`, `AddSubmonoid.finite_colengthSemimodules`, `AddSubmonoid.iterate_insertModuleFrobenius_eq_maxIdeal`, `AddSubmonoid.semimoduleTreeGraph`, `AddSubmonoid.isTree_semimoduleTreeGraph`: colength stratification and tree structure.
- `AddSubmonoid.moduleSyzygy`, `AddSubmonoid.effectiveTruncBound`, `AddSubmonoid.minimalModuleGenerators_sub_le`, `AddSubmonoid.moduleFrobenius_le_effective`, `AddSubmonoid.minimalModuleGenerators_le_effectiveTruncBound`: syzygy module and effective generator truncation bound.

**Literature-linked results**

- *theorem, exact match* — Finiteness of normalized semimodules of fixed colength, tree bijection via Frobenius insertion and generator erasure, and syzygy truncation bounds. (67 declarations; Moyano-Fernández & Uliczka 2014; Fröberg, Gottlieb & Häggkvist 1986; Herzog 1970)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay rings*; [Moyano-Fernández & Uliczka 2014](https://doi.org/10.1007/s00233-013-9559-7), *Lattice paths with given number of turns and semimodules over numerical semigroups*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*; [Herzog 1970](https://doi.org/10.1007/bf01273309), *Generators and relations of abelian semigroups and semigroup rings*


### Numerical Semigroups of Small Embedding Dimension

`PaperLib.NumberTheory.NumericalSemigroup.SmallEmbeddingDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/SmallEmbeddingDim.lean) · 21 public theorems · 3 definitions · 1,161 lines

This module establishes the classical structure, type, and Wilf-conjecture theorems for numerical semigroups `S : AddSubmonoid ℕ` (`S.IsNumericalSemigroup`) of embedding dimension `e(S) ≤ 3`:

1. **Embedding dimension at most two**: every numerical semigroup with `e(S) = 2` (or `e(S) ≤ 2`) is symmetric (`c(S) = 2 g(S)`), every numerical semigroup is symmetric if and only if its type is `t(S) = 1`, and hence `e(S) ≤ 2` implies `t(S) = 1`.
2. **Herzog's type-two theorem for embedding dimension three**: via the minimal generator relations `c_b * b = x_a * a + x_c * c` and `c_c * c = y_a * a + y_b * b`, either some ordering yields an `L`-shaped Apéry parametrization of `Ap(S, a)` with at most two `≤_S`-maximals, or all three cyclic orderings satisfy `x_a = y_a = 0` (`a = gcd(a, c) * gcd(a, b)`, rectangular Apéry set with a unique maximal element), proving `t(S) ≤ 2` whenever `e(S) ≤ 3`.
3. **Wilf's conjecture for `e(S) ≤ 3`**: combining symmetry for `e(S) ≤ 2` with the Fröberg–Gottlieb–Häggkvist bound `F(S) ≤ (t(S) + 1) n(S) - 1` and `t(S) + 1 ≤ 3 = e(S)` yields `S.IsWilfNumerical` unconditionally for all numerical semigroups with `e(S) ≤ 3`.
4. **Witnesses and sharpness at `e(S) = 4`**: concrete verification on `⟨3, 5⟩` (`e = 2, t = 1`), `⟨4, 5, 7⟩` (`e = 3, t = 2`), and the sharpness counterexample `⟨4, 5, 6, 7⟩` (`e = 4, t = 3 > 2`).

**Main declarations**

- `AddSubmonoid.embeddingDimension_pos`, `AddSubmonoid.isSymmetricNumerical_of_embeddingDimension_eq_two`, `AddSubmonoid.isSymmetricNumerical_of_embeddingDimension_le_two`, `AddSubmonoid.pseudoFrobeniusSet_eq_singleton_of_isSymmetricNumerical`, `AddSubmonoid.numericalType_eq_one_of_isSymmetricNumerical`, `AddSubmonoid.isSymmetricNumerical_iff_numericalType_eq_one`, `AddSubmonoid.numericalType_eq_one_of_embeddingDimension_le_two`: symmetry and type `1` for embedding dimension at most `2`.
- `AddSubmonoid.exists_mem_minimalGenerators_ncard_semigroupMaximals_le_two`, `AddSubmonoid.numericalType_le_two_of_embeddingDimension_le_three`: Herzog's / Fröberg–Gottlieb–Häggkvist type-2 bound for embedding dimension at most `3`.
- `AddSubmonoid.IsWilfNumerical.of_embeddingDimension_le_three`: Wilf's inequality for embedding dimension at most `3`.
- `AddSubmonoid.embeddingDimension_closure_three_five`, `AddSubmonoid.embeddingDimension_closure_four_five_seven`, `AddSubmonoid.numericalType_closure_four_five_seven`, `AddSubmonoid.isWilfNumerical_closure_four_five_seven`, `AddSubmonoid.embeddingDimension_closure_four_five_six_seven`, `AddSubmonoid.numericalType_closure_four_five_six_seven`, `AddSubmonoid.exists_embeddingDimension_four_two_lt_numericalType`: positive witnesses and sharpness counterexample at `e = 4`.

**Literature-linked results**

- *theorem, exact match* — Symmetry and type-1 characterization for e(S) &lt;= 2, Fröberg-Gottlieb-Häggkvist type bound t(S) &lt;= 2 for e(S) = 3, and unconditional Wilf inequality for e(S) &lt;= 3. (21 declarations; Herzog 1970; Fröberg, Gottlieb & Häggkvist 1986; Wilf 1978)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay rings*; [Herzog 1970](https://doi.org/10.1007/bf01273309), *Generators and relations of abelian semigroups and semigroup rings*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*; [Wilf 1978](https://doi.org/10.1080/00029890.1978.11994639), *A Circle-of-Lights Algorithm for the Money-Changing Problem*


### Intersections, Frobenius Insertion, Minimal Generator Erasure, Special Gaps, and Ratios

`PaperLib.NumberTheory.NumericalSemigroup.SpecialGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/SpecialGap.lean) · 84 public theorems · 7 definitions · 1,239 lines

Flags: 4 formalization caveats

Poset operations and invariants for numerical semigroups `S : AddSubmonoid ℕ` (`S.IsNumericalSemigroup`): intersections `S ⊓ T` and Frobenius insertion `S.insertFrobenius`; minimal-generator erasure `S.eraseMinGen x` and its generator update formulas above `F(S)`; special gaps `S.specialGaps`, `S.insertSpecialGap x`, and Apéry-set criteria for membership (`ℕ` and `ℤ`), special gaps, Apéry-set updating, and minimal generators; multiplicity erasure `S.eraseMultiplicity`, ratio `S.numericalRatio`, `S.eraseRatio`, inverse-pair identities, and finiteness for fixed genus, Frobenius number, or `(m, F)`; and concrete witnesses.

**Main declarations**

- `AddSubmonoid.isNumericalSemigroup_inf`, `AddSubmonoid.numericalFrobenius_inf`, `AddSubmonoid.numericalMultiplicity_inf`, `AddSubmonoid.insertFrobenius`, `AddSubmonoid.numericalGenus_insertFrobenius`, `AddSubmonoid.numericalFrobenius_insertFrobenius_lt`: intersections & Frobenius insertion.
- `AddSubmonoid.eraseMinGen`, `AddSubmonoid.isNumericalSemigroup_sdiff_singleton_iff`, `AddSubmonoid.insertFrobenius_eraseMinGen`, `AddSubmonoid.eraseMinGen_insertFrobenius`, `AddSubmonoid.minimalGenerators_eraseMinGen_of_eq_numericalMultiplicity`, `AddSubmonoid.minimalGenerators_eraseMinGen_of_ne_numericalMultiplicity`: erasure & updates.
- `AddSubmonoid.specialGaps`, `AddSubmonoid.mem_specialGaps_iff_add`, `AddSubmonoid.finite_specialGaps`, `AddSubmonoid.insertSpecialGap`, `AddSubmonoid.mem_iff_aperySet_le`, `AddSubmonoid.int_mem_iff_aperySet_le`, `AddSubmonoid.mem_specialGaps_iff_aperySet`, `AddSubmonoid.aperySet_insertSpecialGap`, `AddSubmonoid.minimalGenerators_eq_aperySet_sdiff_add`: special gaps & Apéry criteria.
- `AddSubmonoid.eraseMultiplicity`, `AddSubmonoid.numericalRatio`, `AddSubmonoid.eraseRatio`, `AddSubmonoid.numericalRatio_eq_sInf_minimalGenerators`, `AddSubmonoid.eraseRatio_insertSpecialGap`, `AddSubmonoid.insertSpecialGap_eraseRatio`, `AddSubmonoid.insertSpecialGap_eraseMultiplicity`, `AddSubmonoid.finite_setOf_isNumericalSemigroup_numericalGenus`, `AddSubmonoid.finite_setOf_isNumericalSemigroup_numericalFrobenius`, `AddSubmonoid.finite_setOf_isNumericalSemigroup_numericalMultiplicity_numericalFrobenius`: ratios, inverse pairs, and finiteness.

**Literature-linked results**

- *theorem, exact match* — Bijection between unit-step oversemigroups of S and special gaps PF(S) cap {x | 2x notin S}, plus Apéry-set update formulas. (84 declarations; Rosales, García-Sánchez, García-García & Jiménez Madrid 2003; Fröberg, Gottlieb & Häggkvist 1986)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Rosales, García-Sánchez, García-García & Jiménez Madrid 2003](https://doi.org/10.1007/s00233-002-0007-3), *The oversemigroups of a numerical semigroup*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*


### Subtractive Euclidean Algorithm, Three-Gap Sets, and Metallic Recurrences

`PaperLib.NumberTheory.NumericalSemigroup.SubtractiveEuclid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/SubtractiveEuclid.lean) · 47 public theorems · 9 definitions · 1,449 lines

This module develops the value set `Nat.subtractiveEuclidSet` of the subtractive Euclidean algorithm, consecutive difference sets `Nat.consecutiveDiffs` on finite sets of natural numbers, the three-gap rotation point set `Nat.threeGapPoints` and gap set `Nat.threeGapSet`, and the metallic recurrence sequences `Nat.metallicSeq`.

**Main declarations**

- `Nat.consecutiveDiffs`: the set of gaps between consecutive elements of a `Finset ℕ`, with translation invariance (`Nat.consecutiveDiffs_image_add_left`), scaling equivariance (`Nat.consecutiveDiffs_image_mul_left`), and interval restriction (`Nat.consecutiveDiffs_subset_of_Icc`).
- `Nat.subtractiveEuclidSet`: the set of positive integers visited by the subtractive Euclidean algorithm, with symmetry (`Nat.subtractiveEuclidSet_comm`), step equations, finiteness, divisibility by `Nat.gcd` (`Nat.sInf_subtractiveEuclidSet_eq_gcd`), scaling, and division decompositions (`Nat.subtractiveEuclidSet_add_mul`, `Nat.subtractiveEuclidSet_mod`).
- `Nat.threeGapPoints`, `Nat.threeGapSet`: finite modular rotation orbits and their consecutive gaps, culminating in `Nat.threeGapSet_subset_subtractiveEuclidSet`, `Nat.iUnion_threeGapSet_eq_subtractiveEuclidSet`, and `Nat.min_pos_neg_mul_mod_mem_subtractiveEuclidSet`.
- `Nat.metallicSeq`: metallic Fibonacci sequences (`Nat.metallicSeq_one_eq_fib`), their subtractive Euclidean value sets (`Nat.subtractiveEuclidSet_metallic`, `Nat.subtractiveEuclidSet_fib`), shifted recurrence (`Nat.metallicSeq_sub_mul_recurrence`), and concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Three-gap cardinality bound |consecutiveDiffs| &lt;= 3 for circle-rotation sets and subtractive Euclidean invariance properties. (47 declarations; Slater 1967)

**Sources**: [Conway & Guy 1996](https://doi.org/10.1007/978-1-4612-4072-3), *The Book of Numbers*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Slater 1967](https://doi.org/10.1017/s0305004100042195), *Gaps and steps for the sequence n θ mod 1*


### Numerical Semigroup Varieties, Covarieties, Pseudo-Varieties, Ratio-Covarieties, and Trees

`PaperLib.NumberTheory.NumericalSemigroup.Varieties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Varieties.lean) · 83 public theorems · 10 definitions · 1,135 lines

Order-theoretic and in-tree theory of Frobenius varieties, covarieties, Frobenius pseudo-varieties, and ratio-covarieties of numerical semigroups `S : AddSubmonoid ℕ` (`S.IsNumericalSemigroup`), reusing `PaperLib.Combinatorics.Digraph.InTree` and `PaperLib.NumberTheory.NumericalSemigroup.SpecialGap`:

1. **Canonical semigroups**: `deltaSemigroup F` (`{0} ∪ {n | F < n}`) and `mulFrobMinSemigroup m F` (`{n | m ∣ n ∨ F < n}`), with invariants and minimal generators.
2. **Frobenius varieties**: `IsFrobeniusVariety`, `top_mem`, `frobeniusVarietyDigraph`, strict in-tree at `⊤`, depth `g(S)`, and `childrenSet` via minimal-generator erasure.
3. **Covarieties**: `IsCovariety`, `covarietyDigraph`, strict in-tree at minimum `M`, depth `g(M) - g(S)`, and `childrenSet` via special-gap insertion below `m(S)`.
4. **Frobenius pseudo-varieties**: `IsFrobeniusPseudoVariety`, `frobeniusPseudoVarietyDigraph`, strict in-tree at maximum `M`, depth `g(S) - g(M)`, and `childrenSet` via erasure.
5. **Ratio-covarieties**: `IsRatioCovariety`, `ratioCovarietyDigraph`, strict in-tree at minimum `M`, depth `g(M) - g(S)`, and `childrenSet` via special-gap insertion in `(m(S), r(S))`.
6. **Ambient families & witnesses**: all numerical semigroups, fixed `F`, fixed `m ≥ 2`, fixed `(m, F)` (`m ≤ F + 1`, `¬ m ∣ F`), separating non-examples, and tree witnesses.

**Main declarations**

- `AddSubmonoid.deltaSemigroup`, `AddSubmonoid.mem_deltaSemigroup_iff`, `AddSubmonoid.isNumericalSemigroup_deltaSemigroup`, `AddSubmonoid.deltaSemigroup_zero`, `AddSubmonoid.numericalFrobenius_deltaSemigroup`, `AddSubmonoid.numericalMultiplicity_deltaSemigroup`, `AddSubmonoid.numericalGenus_deltaSemigroup`, `AddSubmonoid.minimalGenerators_deltaSemigroup`.
- `AddSubmonoid.mulFrobMinSemigroup`, `AddSubmonoid.mem_mulFrobMinSemigroup_iff`, `AddSubmonoid.isNumericalSemigroup_mulFrobMinSemigroup`, `AddSubmonoid.numericalMultiplicity_mulFrobMinSemigroup`, `AddSubmonoid.numericalFrobenius_mulFrobMinSemigroup`.
- `AddSubmonoid.IsFrobeniusVariety`, `AddSubmonoid.IsFrobeniusVariety.top_mem`, `AddSubmonoid.frobeniusVarietyDigraph`, `AddSubmonoid.frobeniusVarietyDigraph_adj_iff`, `AddSubmonoid.IsFrobeniusVariety.isStrictRootedInTree`, `AddSubmonoid.IsFrobeniusVariety.inTreeDepth_eq_numericalGenus`, `AddSubmonoid.IsFrobeniusVariety.mem_childrenSet_iff`.
- `AddSubmonoid.IsCovariety`, `AddSubmonoid.covarietyDigraph`, `AddSubmonoid.IsCovariety.adj_iff`, `AddSubmonoid.IsCovariety.isStrictRootedInTree`, `AddSubmonoid.IsCovariety.inTreeDepth_eq`, `AddSubmonoid.IsCovariety.mem_childrenSet_iff`.
- `AddSubmonoid.IsFrobeniusPseudoVariety`, `AddSubmonoid.frobeniusPseudoVarietyDigraph`, `AddSubmonoid.IsFrobeniusPseudoVariety.adj_iff`, `AddSubmonoid.IsFrobeniusPseudoVariety.isStrictRootedInTree`, `AddSubmonoid.IsFrobeniusPseudoVariety.inTreeDepth_eq`, `AddSubmonoid.IsFrobeniusPseudoVariety.mem_childrenSet_iff`.
- `AddSubmonoid.IsRatioCovariety`, `AddSubmonoid.ratioCovarietyDigraph`, `AddSubmonoid.IsRatioCovariety.adj_iff`, `AddSubmonoid.IsRatioCovariety.isStrictRootedInTree`, `AddSubmonoid.IsRatioCovariety.inTreeDepth_eq`, `AddSubmonoid.IsRatioCovariety.mem_childrenSet_iff`.
- `AddSubmonoid.isFrobeniusVariety_numericalSemigroups`, `AddSubmonoid.isCovariety_fixedFrobenius`, `AddSubmonoid.isFrobeniusPseudoVariety_fixedMultiplicity`, `AddSubmonoid.isRatioCovariety_fixedMultiplicity_fixedFrobenius`.

**Literature-linked results**

- *theorem, close match* — Directed in-tree structure and finite-generation characterizations for Frobenius varieties, covarieties, pseudo-varieties, and ratio-covarieties. (83 declarations; Rosales, García-Sánchez, García-García & Jiménez Madrid 2003; Rosales, García-Sánchez, García-García & Urbano-Blanco 2003)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Rosales, García-Sánchez, García-García & Jiménez Madrid 2003](https://doi.org/10.1007/s00233-002-0007-3), *The oversemigroups of a numerical semigroup*; [Rosales, García-Sánchez, García-García & Urbano-Blanco 2003](https://doi.org/10.1016/j.jnt.2003.06.002), *Proportionally modular diophantine inequalities*


### Eliahou's Small-Conductor Theorem for Wilf's Conjecture

`PaperLib.NumberTheory.NumericalSemigroup.Wilf.EliahouBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Wilf/EliahouBound.lean) · 9 public theorems · 0 definitions · 1,463 lines

This module proves **Eliahou's small-conductor theorem** (S. Eliahou, *"Wilf's conjecture and Macaulay's theorem"*, J. Eur. Math. Soc. 20 (2018), 2105–2129) under standard Lean axioms: every numerical semigroup `S : AddSubmonoid ℕ` whose conductor satisfies `c(S) ≤ 3 * m(S)` (equivalently `F(S) + 1 ≤ 3 * m(S)`) obeys Wilf's inequality `S.WilfConjectureFor`, i.e., `e(S) * g(S) ≤ (e(S) - 1) * c(S)` and `c(S) ≤ e(S) * n(S)`.

**Main declarations**

- `AddSubmonoid.IsNumericalSemigroup.wilfConjectureFor_iff_numericalConductor_le`: conductor characterization `S.WilfConjectureFor ↔ c(S) ≤ e(S) * n(S)`.
- `AddSubmonoid.IsNumericalSemigroup.wilfConjectureFor_of_numericalConductor_le_three_mul`: Eliahou's theorem `c(S) ≤ 3 * m(S) → S.WilfConjectureFor`.
- `AddSubmonoid.IsNumericalSemigroup.wilfConjectureFor_of_numericalFrobenius_add_one_le_three_mul`, `AddSubmonoid.IsNumericalSemigroup.wilfConjectureFor_of_numericalFrobenius_lt_three_mul`: Frobenius-number formulations of Eliahou's theorem.
- `AddSubmonoid.IsNumericalSemigroup.numericalConductor_le_mul_of_le_three_mul`, `AddSubmonoid.IsNumericalSemigroup.numericalGenus_le_mul_of_le_three_mul`, `AddSubmonoid.IsNumericalSemigroup.one_div_numericalEmbeddingDim_le_of_le_three_mul`: conductor, genus, and sporadic-density corollaries in `ℕ` and `ℚ`.
- `AddSubmonoid.eliahou_tightness_closure_four_thirteen_fourteen_fifteen`: tightness witness `⟨4, 13, 14, 15⟩` with `e = 4`, `m = 4`, `c = 12 = 3 * m`, `t = 3`, and `e * g = (e - 1) * c`.
- `AddSubmonoid.eliahou_scope_boundary_closure_four_seventeen_eighteen_nineteen`: scope-boundary witness `⟨4, 17, 18, 19⟩` with `e = 4`, `m = 4`, and `c = 16 > 3 * m`.

**Literature-linked results**

- *theorem, exact match* — Eliahou's theorem proving Wilf's inequality c(S) &lt;= e(S) n(S) for every numerical semigroup whose conductor satisfies c(S) &lt;= 3 m(S). (9 declarations; Eliahou 2018; Wilf 1978; Delgado 2020)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Eliahou 2018](https://doi.org/10.4171/jems/807), *Wilf's conjecture and Macaulay's theorem*; [Wilf 1978](https://doi.org/10.1080/00029890.1978.11994639), *A Circle-of-Lights Algorithm for the Money-Changing Problem*; [Delgado 2020](https://doi.org/10.1007/978-3-030-40822-0_4), *Conjecture of Wilf: A Survey*


### Minimal Generators, Atom Deletion, and Maximal Embedding Dimension

`PaperLib.NumberTheory.NumericalSemigroup.Wilf.MaximalEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Wilf/MaximalEmbedding.lean) · 57 public theorems · 7 definitions · 951 lines

This module develops atom deletion, Frobenius adjoining, over-semigroup finiteness, and maximal embedding dimension (MED) theory for numerical semigroups in `AddSubmonoid ℕ`.

**Main declarations**

- `AddSubmonoid.IsNumericalSemigroup.multiplicity_mem_minimalGenerators`: `m(S) ∈ S.minimalGenerators`.
- `AddSubmonoid.sdiffMinimalGenerator`, `AddSubmonoid.IsNumericalSemigroup.sdiff_singleton_iff_mem_minimalGenerators`, `AddSubmonoid.numericalGenus_sdiffMinimalGenerator`, `AddSubmonoid.numericalFrobenius_sdiffMinimalGenerator_of_lt`: single-atom deletion and its genus and Frobenius formulas.
- `AddSubmonoid.sdiffMinimalGeneratorPair`, `AddSubmonoid.IsNumericalSemigroup.sdiff_pair_succ_iff_subset_minimalGenerators`, `AddSubmonoid.numericalGenus_sdiffMinimalGeneratorPair`, `AddSubmonoid.numericalFrobenius_sdiffMinimalGeneratorPair_of_eq`, `AddSubmonoid.exists_isNumericalSemigroup_sdiff_pair_top_one`: consecutive-pair deletion, its invariants, and sharpness of `S ≠ ⊤` at `(⊤, 1)`.
- `AddSubmonoid.adjoinNumericalFrobenius`, `AddSubmonoid.adjoinNumericalFrobeniusPair`, `AddSubmonoid.lt_adjoinNumericalFrobeniusPair`, `AddSubmonoid.ncard_sdiff_adjoinNumericalFrobeniusPair`, `AddSubmonoid.numericalGenus_adjoinNumericalFrobeniusPair_lt`, `AddSubmonoid.numericalFrobenius_adjoinNumericalFrobeniusPair_lt`, `AddSubmonoid.IsNumericalSemigroup.finite_oversemigroupSet`: Frobenius adjoining and finiteness of over-semigroups.
- `AddSubmonoid.IsMaximalEmbeddingDimension`, `AddSubmonoid.isMaximalEmbeddingDimension_iff_aperySet_subset`, `AddSubmonoid.IsMaximalEmbeddingDimension.minimalGenerators_eq`, `AddSubmonoid.isMaximalEmbeddingDimension_iff_unshift`, `AddSubmonoid.IsMaximalEmbeddingDimension.medUnshift`: maximal embedding dimension and its Apéry and multiplicity-unshift characterizations.
- `AddSubmonoid.medShift`, `AddSubmonoid.isMaximalEmbeddingDimension_medShift`, `AddSubmonoid.numericalMultiplicity_medShift`, `AddSubmonoid.numericalFrobenius_medShift`, `AddSubmonoid.numericalGenus_medShift`, `AddSubmonoid.minimalGenerators_medShift`, `AddSubmonoid.medUnshift_medShift`, `AddSubmonoid.IsMaximalEmbeddingDimension.eq_medShift_medUnshift`: principal-ideal shift, its complete invariants, and surjectivity onto MED numerical semigroups.

**Literature-linked results**

- *theorem, exact match* — Apéry characterization of MED numerical semigroups, type formula t(S) = m(S) - 1, and unconditional proof of Wilf's inequality for MED semigroups. (57 declarations; Fröberg, Gottlieb & Häggkvist 1986; Barucci & Fröberg 1997; Wilf 1978)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay rings*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*; [Barucci & Fröberg 1997](https://doi.org/10.1006/jabr.1996.6837), *One-Dimensional Almost Gorenstein Rings*; [Rosales, García-Sánchez, García-García & Jiménez Madrid 2003](https://doi.org/10.1007/s00233-002-0007-3), *The oversemigroups of a numerical semigroup*; [Wilf 1978](https://doi.org/10.1080/00029890.1978.11994639), *A Circle-of-Lights Algorithm for the Money-Changing Problem*


### Minimal Generating Sets, Pseudo-Frobenius Type, and Wilf's Conjecture for Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.Wilf.TypeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Wilf/TypeBound.lean) · 53 public theorems · 8 definitions · 910 lines

Flags: states conjecture(s)

This module develops embedding dimension, small (left / sporadic) elements, pseudo-Frobenius numbers, Cohen–Macaulay type, and Wilf's conjecture for numerical semigroups `S : AddSubmonoid ℕ` (`S.IsNumericalSemigroup`). It proves uniqueness of `minimalGenerators`, defines `numericalEmbeddingDim`, `numericalLeftElements`, `numericalLeftCard`, `numericalPseudoFrobenius`, `numericalCMType`, and `aperyMaximalElements`, proves the shift bijection between `PF(S)` and maximal nonzero elements of `Ap(S, m(S))`, proves the Fröberg–Gottlieb–Häggkvist inequality `g(S) ≤ t(S) * n(S)`, formulates `WilfConjectureFor` and `WilfConjecture` alongside conditional corollaries, and proves Wilf's conjecture unconditionally for symmetric semigroups, maximal embedding dimension semigroups, semigroups with `t(S) < e(S)`, and all numerical semigroups with `e(S) ≤ 3` via `e(S) = 3 → t(S) ≤ 2`.

**Main declarations**

- `AddSubmonoid.minimalGeneratingSet_iff_eq_minimalGenerators`, `AddSubmonoid.numericalEmbeddingDim`, `AddSubmonoid.numericalEmbeddingDim_le_numericalMultiplicity`, `AddSubmonoid.minimalGenerators_closure_coprime_pair`, `AddSubmonoid.numericalEmbeddingDim_closure_coprime_pair`.
- `AddSubmonoid.numericalLeftElements`, `AddSubmonoid.numericalLeftCard`, `AddSubmonoid.numericalPseudoFrobenius`, `AddSubmonoid.numericalCMType`, `AddSubmonoid.aperyMaximalElements`, `AddSubmonoid.IsNumericalSemigroup.bijOn_add_multiplicity_numericalPseudoFrobenius`, `AddSubmonoid.IsNumericalSemigroup.numericalGenus_le_numericalCMType_mul_numericalLeftCard`.
- `AddSubmonoid.WilfConjectureFor`, `AddSubmonoid.WilfConjecture`, `AddSubmonoid.WilfConjecture.wilfConjectureFor`, `AddSubmonoid.WilfConjecture.numericalGenus_le_mul_numericalLeftCard`, `AddSubmonoid.IsSymmetricNumerical.wilfConjectureFor`, `AddSubmonoid.IsMaximalEmbeddingDimension.wilfConjectureFor`, `AddSubmonoid.IsNumericalSemigroup.wilfConjectureFor_of_numericalCMType_lt`, `AddSubmonoid.IsNumericalSemigroup.numericalCMType_le_two_of_numericalEmbeddingDim_eq_three`, `AddSubmonoid.IsNumericalSemigroup.wilfConjectureFor_of_numericalEmbeddingDim_le_three`.

**Literature-linked results**

- *conjecture, exact match* — Wilf's open conjecture asserting e(S) g(S) &lt;= (e(S) - 1) c(S) for every numerical semigroup S. (1 declaration; Wilf 1978; Fröberg, Gottlieb & Häggkvist 1986; Delgado 2020)
- *theorem, exact match* — Uniqueness of minimal generators, Fröberg-Gottlieb-Häggkvist type bound c(S) &lt;= (t(S) + 1) n(S), and Wilf's inequality whenever t(S) + 1 &lt;= e(S). (53 declarations; Fröberg, Gottlieb & Häggkvist 1986; Wilf 1978; Delgado 2020; Delgado 2017)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay rings*; [Wilf 1978](https://doi.org/10.1080/00029890.1978.11994639), *A Circle-of-Lights Algorithm for the Money-Changing Problem*; [Fröberg, Gottlieb & Häggkvist 1986](https://doi.org/10.1007/bf02573091), *On numerical semigroups*; [Delgado 2020](https://doi.org/10.1007/978-3-030-40822-0_4), *Conjecture of Wilf: A Survey*; [Delgado 2017](https://doi.org/10.1007/s00209-017-1902-3), *On a question of Eliahou and a conjecture of Wilf*


### Zhai's Apéry-Sum and Conductor Bounds for Numerical Semigroups

`PaperLib.NumberTheory.NumericalSemigroup.Wilf.ZhaiBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/Wilf/ZhaiBound.lean) · 14 public theorems · 1 definitions · 931 lines

This module proves **Zhai's Apéry-sum inequality** and **Zhai's asymptotic Wilf density bound** (A. Zhai, *"An asymptotic result concerning a question of Wilf"*) under standard Lean axioms for numerical semigroups `S : AddSubmonoid ℕ` (`S.IsNumericalSemigroup`).

**Main declarations**

- `AddSubmonoid.IsNumericalSemigroup.mul_sum_aperySet_le_zhai`: Zhai's Apéry-sum inequality `e(S) * ∑ w ∈ Ap(S, m(S)), w ≤ (e(S) - 1) * m(S) * sSup Ap(S, m(S))` for every numerical semigroup `S` (including `S = ⊤`).
- `AddSubmonoid.IsNumericalSemigroup.mul_sum_aperySet_le_zhai_add`: Frobenius-conductor form `e(S) * ∑ w ∈ Ap(S, m(S)), w ≤ (e(S) - 1) * m(S) * (c(S) + m(S) - 1)` for any `S`.
- `AddSubmonoid.IsNumericalSemigroup.two_mul_numericalConductor_le_zhai`, `AddSubmonoid.IsNumericalSemigroup.two_mul_numericalConductor_le_zhai_int`, `AddSubmonoid.IsNumericalSemigroup.two_mul_numericalEmbeddingDim_mul_numericalGenus_le_zhai`: Zhai's conductor and genus inequalities in `ℕ` and `ℤ`.
- `AddSubmonoid.IsNumericalSemigroup.zhai_wilf_density_bound_rat`, `AddSubmonoid.IsNumericalSemigroup.zhai_wilf_density_bound_real`, `AddSubmonoid.IsNumericalSemigroup.zhai_frobenius_density_bound_real`: rational and real sporadic-density lower bounds `1 / e - (m - 1) / c * ((e - 2) / (2 * e)) ≤ n / c`.
- `AddSubmonoid.zhai_bound_top`, `AddSubmonoid.zhai_equality_closure_two_three`, `AddSubmonoid.zhai_strict_closure_three_four_five`: boundary and sharpness witnesses at `⊤`, `⟨2, 3⟩` (equality), and `⟨3, 4, 5⟩` (strict inequality).

**Literature-linked results**

- *theorem, close match* — Zhai's Apéry-sum inequality and asymptotic density lower bounds on n(S) / c(S) for numerical semigroups of large multiplicity. (14 declarations; Zhai 2013; Kaplan 2012; Delgado 2017; Eliahou 2018)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*; [Kaplan 2012](https://doi.org/10.1016/j.jpaa.2011.10.038), *Counting numerical semigroups by genus and some cases of a question of Wilf*; [Delgado 2017](https://doi.org/10.1007/s00209-017-1902-3), *On a question of Eliahou and a conjecture of Wilf*; [Eliahou 2018](https://doi.org/10.4171/jems/807), *Wilf's conjecture and Macaulay's theorem*


### Zhai's Asymptotic Genus Formula and O'Dorney's Effectivity Distribution

`PaperLib.NumberTheory.NumericalSemigroup.ZhaiAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NumericalSemigroup/ZhaiAsymptotics.lean) · 30 public theorems · 3 definitions · 1,037 lines

This module proves O'Dorney's `ℓ¹` asymptotic distribution theorem for the effectivity counts `t(g, h)` across `h ∈ ℕ` and deduces Zhai's asymptotic Fibonacci-growth theorem for the genus count `N(g)` of numerical semigroups (`lim_{g → ∞} N(g) / φ^g = C > 0`) as its first projection, together with their interface (`AddSubmonoid.zhaiConstant`), absolute summability and geometric first-moment evaluation, semigroup-tree effectivity tail and leaf-sum inequalities (`t(g, 0) + t(g + 1, 0) ≤ N(g)` and `∑_{h=0}^{g+1} binom(h, 2) t(g, h) ≤ N(g + 2)`), asymptotic ratio and mean-effectivity limits, the depth-two Fibonacci family `𝒮_g^{≤ 2} = {S ∈ 𝒮_g | c(S) ≤ 2 m(S)}` of cardinality `F_{g+1}` (`N(g) ≥ F_{g+1}` and asymptotic density `φ / √5`), and hypothesis-sharpness counterexamples refuting Fibonacci-type growth when either cofiniteness (`IsNumericalSemigroup`) or additive closure (`AddSubmonoid`) is dropped.

**Main definitions**

- `AddSubmonoid.zhaiConstant`: Zhai's asymptotic genus constant `lim_{g → ∞} N(g) / φ^g`.
- `AddSubmonoid.depthTwoSemigroupsOfGenus`: the depth-two stratum `𝒮_g^{≤ 2} = {S ∈ 𝒮_g | c(S) ≤ 2 m(S)}`.

**Main results**

- `AddSubmonoid.summable_abs_numericalEffectivityCount_sub`, `Real.summable_mul_goldenRatio_zpow_neg`, `Real.tsum_mul_goldenRatio_zpow_neg`: summability of `h ↦ |t(g, h) - C φ^{g - (h + 2)}|` and the geometric moment identity `∑' h : ℕ, h * φ^{-(h + 2)} = φ`.
- `AddSubmonoid.effectiveGenerators_gt_subset_eraseMinimalGenerator`, `AddSubmonoid.sum_sub_mul_numericalEffectivityCount_le`, `AddSubmonoid.numericalEffectivityCount_zero_add_succ_le_genusCount`, `AddSubmonoid.sum_choose_two_mul_numericalEffectivityCount_le`: semigroup-tree effectivity tail inequality, leaf-sum bound `t(g, 0) + t(g + 1, 0) ≤ N(g)`, and second-moment bound `∑_{h=0}^{g+1} binom(h, 2) t(g, h) ≤ N(g + 2)`.
- `AddSubmonoid.ncard_depthTwoSemigroupsOfGenus`, `AddSubmonoid.fib_succ_le_numericalSemigroupGenusCount`, `AddSubmonoid.tendsto_ncard_depthTwoSemigroupsOfGenus_div_goldenRatio_pow`: enumeration `|𝒮_g^{≤ 2}| = F_{g+1}`, lower bound `F_{g+1} ≤ N(g)`, and Binet limit `|𝒮_g^{≤ 2}| / φ^g → φ / √5`.
- `AddSubmonoid.infinite_not_isNumericalSemigroup`, `AddSubmonoid.ncard_sets_zero_mem_tail_compl_ncard`, `AddSubmonoid.tendsto_choose_two_mul_sub_one_div_goldenRatio_pow`: sharpness witnesses showing infinitely many non-numerical additive submonoids `d ℕ` (`d ≥ 2`) and super-Fibonacci binomial growth `binom(2g - 1, g) / φ^g → +∞` without additive closure.
- `AddSubmonoid.odorney_numericalEffectivityCount_asymptotics`: O'Dorney's `ℓ¹` effectivity distribution theorem and Zhai's asymptotic genus limit.
- `AddSubmonoid.zhai_numericalSemigroupGenusCount_asymptotics`, `AddSubmonoid.zhaiConstant_pos`, `AddSubmonoid.tendsto_numericalSemigroupGenusCount_div_goldenRatio_pow`, `AddSubmonoid.existsUnique_zhai_limit`, `AddSubmonoid.goldenRatio_div_sqrt_five_le_zhaiConstant`, `AddSubmonoid.tendsto_numericalEffectivity_l1_error`, `AddSubmonoid.isLittleO_numericalEffectivity_l1_error`, `AddSubmonoid.tendsto_numericalEffectivityCount_div_genusCount`, `AddSubmonoid.tendsto_numericalEffectivityCount_zero_div_genusCount`, `AddSubmonoid.tendsto_numericalSemigroupGenusCount_succ_div`, `AddSubmonoid.tendsto_sum_numericalEffectivity_div_genusCount`: asymptotic limits for `N(g) / φ^g`, `t(g, h) / N(g)`, `N(g + 1) / N(g)`, and `(∑_{S ∈ 𝒮_g} h(S)) / N(g) → φ`.

**Literature-linked results**

- *theorem, exact match* — O'Dorney's l1 asymptotic distribution of effectivity counts t(g, h) and Zhai's theorem lim_{g -> infty} N(g) / phi^g = C > 0. (30 declarations; Zhai 2013; O'Dorney 2013; Bras-Amorós 2008)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*; [O'Dorney 2013](https://doi.org/10.1007/s00233-013-9486-7), *Degree asymptotics of the numerical semigroup tree*; [Bras-Amorós 2008](https://doi.org/10.1007/s00233-007-9014-8), *Fibonacci-like behavior of the number of numerical semigroups of a given genus*


