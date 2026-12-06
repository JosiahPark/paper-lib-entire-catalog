# Denumerable

Area `PaperLib.Logic.Denumerable` of DeepMind's PaperLib: 6 modules, 292 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CalkinWilfHyperbinaryTree/NewmanHyperbinaryBijection` | 80 | Calkin–Wilf Tree, Newman's Recurrence, Hyperbinary Representations, and Euclidean Run-Lengths |
| `CantorFueterPolya/DenumerableBijections` | 24 | Denumerable Bijections: Calkin–Wilf, Fueter–Pólya, Myhill–Cantor–Bernstein, and Finite Codings |
| `EffectiveCantorDovetail/EffectiveDenumOrder` | 69 | Effective Myhill–Cantor–Bernstein, Stern–Brocot Rationals, and HF Multisets |
| `EffectiveCantorDovetail/EffectiveRealAlgebraic` | 46 | Height-Stratified `ℤ[X]` Denumerability and Real Algebraic Numbers via Sturm Isolation |
| `FueterPolyaSternBrocot/QuadraticLatticeArea` | 7 | First-Quadrant Lattice Counting and Area Asymptotics for Binary Quadratic Forms |
| `FueterPolyaSternBrocot/SternBrocotPairing` | 66 | Stern–Brocot Bijection, Free-Monoid Coding, and the Rational Fueter–Pólya Theorem |

### Calkin–Wilf Tree, Newman's Recurrence, Hyperbinary Representations, and Euclidean Run-Lengths

`PaperLib.Logic.Denumerable.CalkinWilfHyperbinaryTree.NewmanHyperbinaryBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Denumerable/CalkinWilfHyperbinaryTree/NewmanHyperbinaryBijection.lean) · 80 public theorems · 10 definitions · 1,331 lines

Flags: 3 formalization caveats

This module formalizes the classical connections between the Calkin–Wilf enumeration of the positive rationals $\mathbb{Q}_{>0}$, hyperbinary representations counting `Nat.fusc (n + 1)`, Moshe Newman's floor recurrence `q ↦ (2 * ⌊q⌋ + 1 - q)⁻¹`, the `Denumerable` bijection between $\mathbb{N}^+$ and $\{q : \mathbb{Q} \mid 0 < q\}$, and Euclidean additive run-length decoding of adjacent coprime values of Stern's diatomic sequence, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CalkinWilf.evalHyperbinary`, `PaperLib.CalkinWilf.IsHyperbinaryRep`, `PaperLib.CalkinWilf.hyperbinaryList`, `PaperLib.CalkinWilf.hyperbinaryCount`: little-endian hyperbinary evaluation, canonical hyperbinary representations without trailing zeros, constructive enumeration list, and exact representation count.
- `PaperLib.CalkinWilf.newmanNext`, `PaperLib.CalkinWilf.newmanSeq`, `PaperLib.CalkinWilf.posRatEquivPNat`: Moshe Newman's successor map, its iterate sequence starting from `1`, and the explicit equivalence `ℕ+ ≃ {q : ℚ // 0 < q}`.
- `PaperLib.CalkinWilf.euclidRunLengths`, `PaperLib.CalkinWilf.evalBinaryRuns`, `PaperLib.CalkinWilf.evalEuclidRuns`: Euclidean additive subtraction run-lengths and inverse binary-index and consecutive-pair decoders.

**Main results**

- `PaperLib.CalkinWilf.hyperbinaryCount_eq_fusc_succ`, `PaperLib.CalkinWilf.card_hyperbinaryRep_eq_fusc_succ`, `PaperLib.CalkinWilf.calkinWilf_hyperbinaryStern_exactRatio_simp`: exact identification of `hyperbinaryCount n`, `Nat.card {d : List ℕ // IsHyperbinaryRep n d}`, and `Nat.fusc (n + 1)`, together with reduced rational ratio formulas for `Nat.calkinWilf`.
- `PaperLib.CalkinWilf.coe_denumerablePosRat_ofNat`, `PaperLib.CalkinWilf.denumerablePosRat_ofNat`, `PaperLib.CalkinWilf.newmanSuccessor_floorFormula_enumPosRat_bij`: agreement of Newman's iterates with `Nat.calkinWilf`, bijectivity onto `{q : ℚ // 0 < q}`, and compatibility with `PaperLib.Logic.ArithmeticCodingDenumerable.denumerablePosRat`.
- `PaperLib.Nat.fusc_two_pow_mul_add_one`, `PaperLib.Nat.fusc_two_pow_mul_succ_sub_one`, `PaperLib.CalkinWilf.sternDiatomic_coprimeAdjacent_euclidRunLength`: adjacent coprimality, dyadic run-length shift identities, and invertible Euclidean run-length coding.
- Cross-carrier bridges: power-of-two evaluations, Stern–Brocot branch bounds, unique `ℕ+` hyperbinary-ratio preimages, Fibonacci worst-case Euclidean run-length coprimality and Cassini determinant identity, and `Denumerable` equivalences with `ℚ` and `List ℕ`.

**Literature-linked results**

- *theorem, exact match* — Calkin-Wilf theorem: hyperbinaryCount(n) equals Stern's diatomic fusc(n + 1), adjacent counts are coprime, and their consecutive ratios enumerate Q_{>0} without repetition. (5 declarations; Calkin & Wilf 2000)
- *theorem, exact match* — Newman's recurrence steps through the breadth-first Calkin-Wilf sequence and yields an explicit bijection N -> Q_{>0}. (4 declarations; Knuth, Rupert, Smith & Stong 2003)
- *theorem, close match* — Mutual inversion between positive coprime pairs, Euclidean run-lengths, consecutive Stern diatomic values, and Calkin-Wilf tree indices. (5 declarations; Bates, Bunder & Tognetti 2010)

**Sources**: [Reznick 1990](https://doi.org/10.1007/978-1-4612-3464-7_29), *Some Binary Partition Functions*; Enderton 1977, *Elements of Set Theory*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; [Knuth, Rupert, Smith & Stong 2003](https://doi.org/10.2307/3647762), *Recounting the Rationals, Continued: 10906*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*


### Denumerable Bijections: Calkin–Wilf, Fueter–Pólya, Myhill–Cantor–Bernstein, and Finite Codings

`PaperLib.Logic.Denumerable.CantorFueterPolya.DenumerableBijections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Denumerable/CantorFueterPolya/DenumerableBijections.lean) · 24 public theorems · 25 definitions · 992 lines

This module develops four foundational constructive bijections in denumerability theory under standard Lean axioms: the Calkin–Wilf enumeration of positive rationals and Newman's recurrence, Cantor's quadratic pairing and Fueter–Pólya uniqueness for nonnegative coefficients, an effective Myhill–Cantor–Bernstein bijection, and explicit encodings of finite sets, multisets, and univariate polynomials.

**Main definitions**

- `PaperLib.Logic.ArithmeticCodingDenumerable.calkinWilfSternBrocotPosRatEquiv`, `PaperLib.Logic.ArithmeticCodingDenumerable.denumerablePosRat`: the explicit Calkin–Wilf bijection `ℕ ≃ {q : ℚ // 0 < q}` and its induced `Denumerable` structure.
- `PaperLib.Logic.ArithmeticCodingDenumerable.fueterPolyaCantorPairEquiv`: Cantor's quadratic pairing bijection `ℕ × ℕ ≃ ℕ`.
- `PaperLib.Logic.ArithmeticCodingDenumerable.myhillCantorBernsteinEquiv`: the staged back-and-forth Myhill–Cantor–Bernstein bijection between denumerable types.
- `PaperLib.Logic.ArithmeticCodingDenumerable.finsetEquivNat`, `PaperLib.Logic.ArithmeticCodingDenumerable.denumerableFinset`: binary bit-support coding of `Finset α` for a denumerable type `α`.
- `PaperLib.Logic.ArithmeticCodingDenumerable.multisetEquivNat`, `PaperLib.Logic.ArithmeticCodingDenumerable.denumerableMultiset`: sorted gap-list coding of `Multiset α` for a denumerable type `α`.
- `PaperLib.Logic.ArithmeticCodingDenumerable.polynomialEquivNat`, `PaperLib.Logic.ArithmeticCodingDenumerable.denumerablePolynomial`: trimmed coefficient-list coding of `Polynomial R` over a denumerable semiring `R`.

**Main results**

- `PaperLib.Logic.ArithmeticCodingDenumerable.calkinWilfSternBrocotPosRatEquiv_left`, `PaperLib.Logic.ArithmeticCodingDenumerable.calkinWilfSternBrocotPosRatEquiv_right`: tree recurrences for the Calkin–Wilf enumeration.
- `PaperLib.Logic.ArithmeticCodingDenumerable.calkinWilf_newman_recurrence`: Newman's one-line successor recurrence `x_{n+1} = 1 / (2 ⌊x_n⌋ + 1 - x_n)`.
- `PaperLib.Logic.ArithmeticCodingDenumerable.fueterPolyaCantorPairEquiv_apply_nat`, `PaperLib.Logic.ArithmeticCodingDenumerable.fueterPolyaCantorPairEquiv_apply_real`, `PaperLib.Logic.ArithmeticCodingDenumerable.fueterPolyaCantorPairEquiv_symm_apply`: closed formulas and triangular-root inverse for Cantor's pairing.
- `PaperLib.Logic.ArithmeticCodingDenumerable.fueterPolya_uniqueness_nonneg`: Fueter–Pólya uniqueness for quadratic bijections `ℕ × ℕ ≃ ℕ` with nonnegative real coefficients.
- `PaperLib.Logic.ArithmeticCodingDenumerable.myhillCantorBernstein_computable`, `PaperLib.Logic.ArithmeticCodingDenumerable.myhillCantorBernstein_primrec`, `PaperLib.Logic.ArithmeticCodingDenumerable.myhill_isomorphism_iff`: computability, primitive recursiveness, and one-one predicate invariance of the effective Myhill–Cantor–Bernstein bijection.
- `PaperLib.Logic.ArithmeticCodingDenumerable.finsetEquivNat_apply`, `PaperLib.Logic.ArithmeticCodingDenumerable.finsetEquivNat_empty`, `PaperLib.Logic.ArithmeticCodingDenumerable.multisetEquivNat_zero`, `PaperLib.Logic.ArithmeticCodingDenumerable.polynomialEquivNat_zero`: closed-form and base-case coding identities for finite sets, multisets, and polynomials.

**Literature-linked results**

- *theorem, exact match* — Newman's one-line floor recurrence x_{n+1} = 1 / (2 * floor(x_n) + 1 - x_n) for the Calkin-Wilf sequence. (1 declaration; Knuth, Rupert, Smith & Stong 2003)
- *theorem, narrower than source* — Nonnegative-coefficient case of the Fueter-Pólya theorem: any quadratic bijection N x N -> N with nonnegative real coefficients is Cantor's pairing or its coordinate swap. (1 declaration; Odifreddi 1989)
- *theorem, close match* — Myhill's effective isomorphism theorem: computable and primitive-recursive preservation of the back-and-forth bijection and one-one predicate equivalence. (3 declarations; Soare 1987)

**Sources**: Enderton 1977, *Elements of Set Theory*; [Odifreddi 1989](https://doi.org/10.2307/2274492), *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; [Knuth, Rupert, Smith & Stong 2003](https://doi.org/10.2307/3647762), *Recounting the Rationals, Continued: 10906*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### Effective Myhill–Cantor–Bernstein, Stern–Brocot Rationals, and HF Multisets

`PaperLib.Logic.Denumerable.EffectiveCantorDovetail.EffectiveDenumOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Denumerable/EffectiveCantorDovetail/EffectiveDenumOrder.lean) · 69 public theorems · 19 definitions · 964 lines

Three effective denumerability and order-stratified constructions under standard Lean axioms: the effective Myhill–Cantor–Schröder–Bernstein isomorphism on denumerable types, the binary-path Stern–Brocot bijection on positive rationals stratified by depth and sum height, and the Matula–Gödel prime-factorization encoding of hereditarily finite multisets with primitive recursive arithmetic operations.

**Main definitions**

- `PaperLib.Logic.SubstructuralHuffmanCode.myhillStageTable`: finite-stage back-and-forth Myhill correspondence table on denumerable types.
- `PaperLib.Logic.SubstructuralHuffmanCode.effectiveCantorBernsteinEquiv`: effective bijection between denumerable types from mutual injections.
- `PaperLib.Logic.SubstructuralHuffmanCode.sternBrocotBST`, `PaperLib.Logic.SubstructuralHuffmanCode.sternBrocotBSTEquiv`, `PaperLib.Logic.SubstructuralHuffmanCode.sternBrocotDepth`, `PaperLib.Logic.SubstructuralHuffmanCode.posRatHeight`, `PaperLib.Logic.SubstructuralHuffmanCode.sternBrocotNatEquiv`, `PaperLib.Logic.SubstructuralHuffmanCode.sternBrocotDenumerablePosRat`: top-down Stern–Brocot binary search tree valuation, depth, sum height, and breadth-first enumeration of positive rationals `{q : ℚ // 0 < q}`.
- `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.rank`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.unrank`, `PaperLib.Logic.SubstructuralHuffmanCode.hfMultisetEquivMultiset`: hereditarily finite multisets via Matula–Gödel prime-factorization codes and their isomorphism with `Multiset HFMultiset`.

**Main results**

- `PaperLib.Logic.SubstructuralHuffmanCode.effectiveCantorBernstein_computableEquiv`: computability, primitive recursiveness, finite-stage table membership, and set-image transport for the effective Myhill–Cantor–Schröder–Bernstein bijection.
- `PaperLib.Logic.SubstructuralHuffmanCode.positiveRationals_sternBrocot_heightOrder`: depth–height inequality, finiteness of height shells, depth monotonicity, level-index bounds, strict binary search tree ordering, and initial breadth-first values.
- `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.ext`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.rank_lt_of_mem`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.mem_wf`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.card_le_log_rank_add_one`: extensionality, strict rank descent, well-foundedness of membership, and logarithmic cardinality bound.
- `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.primrec_rank`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.primrec_unrank`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.primrec_add`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.primrec_singleton`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.primrec_count`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.primrecRel_mem`, `PaperLib.Logic.SubstructuralHuffmanCode.HFMultiset.primrec_card`: primitive recursiveness of hereditarily finite multiset operations.

**Literature-linked results**

- *theorem, close match* — Computability, primitive recursiveness, and set-image transport of the effective Myhill-Cantor-Schröder-Bernstein isomorphism. (3 declarations; Soare 1987)
- *theorem, close match* — Strict binary-search-tree ordering, depth-vs-height inequality, and finite height-shell stratification for the Stern-Brocot enumeration. (3 declarations; Bates, Bunder & Tognetti 2010)
- *theorem, close match* — Well-foundedness and primitive recursiveness of rank, unrank, and membership on Matula-Gödel coded hereditarily finite multisets. (4 declarations; Odifreddi 1989)

**Sources**: Enderton 1977, *Elements of Set Theory*; Knuth 1997, *The art of computer programming. Vol. 1: Fundamental algorithms*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*; [Deutsch 2012](https://doi.org/10.1016/j.dam.2012.05.012), *Rooted tree statistics from Matula numbers*; [Odifreddi 1989](https://doi.org/10.2307/2274492), *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*


### Height-Stratified `ℤ[X]` Denumerability and Real Algebraic Numbers via Sturm Isolation

`PaperLib.Logic.Denumerable.EffectiveCantorDovetail.EffectiveRealAlgebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Denumerable/EffectiveCantorDovetail/EffectiveRealAlgebraic.lean) · 46 public theorems · 22 definitions · 1,101 lines

This module develops a height-stratified enumeration of `Polynomial ℤ` and an effective enumeration of the real algebraic numbers `{x : ℝ // IsAlgebraic ℚ x}` via canonical isolating intervals on primitive squarefree integer polynomials and Sturm's root-counting theorem.

**Main definitions**

- `PaperLib.Logic.Denumerable.intPolyHeight`, `PaperLib.Logic.Denumerable.intPolyHeightShellLE`, `PaperLib.Logic.Denumerable.intPolyHeightShell`: polynomial height `p.natDegree + ∑ i ∈ p.support, (p.coeff i).natAbs` and its bounded and exact finite shells.
- `PaperLib.Logic.Denumerable.intPolyHeightEquivNat`, `PaperLib.Logic.Denumerable.intPolyHeightDenumerable`: height-stratified bijection `Polynomial ℤ ≃ ℕ` and induced `Denumerable` structure.
- `PaperLib.Logic.Denumerable.RealAlgIsolating`, `PaperLib.Logic.Denumerable.RealAlgIsolating.realRoot`: canonical rational isolating intervals on primitive squarefree integer polynomials with positive leading coefficient and the unique isolated real algebraic root.
- `PaperLib.Logic.Denumerable.sturmSignVariations`: number of sign variations of the Sturm remainder sequence of `(p, p')` evaluated at `x : ℚ`.
- `PaperLib.Logic.Denumerable.RealAlgIsolating.sqrtTwo`, `PaperLib.Logic.Denumerable.RealAlgIsolating.goldenRatio`: canonical isolating intervals for `√2` and the golden ratio `φ`.
- `PaperLib.Logic.Denumerable.denumerableRealAlgIsolating`, `PaperLib.Logic.Denumerable.denumerableRealAlgebraic`: explicit `Denumerable` structures on `RealAlgIsolating` and `{x : ℝ // IsAlgebraic ℚ x}`.

**Main results**

- `PaperLib.Logic.Denumerable.mem_intPolyHeightShellLE_iff`, `PaperLib.Logic.Denumerable.mem_intPolyHeightShell_iff`, `PaperLib.Logic.Denumerable.intPolyHeight_finite`: shell characterizations and finiteness of height-bounded integer polynomials.
- `PaperLib.Logic.Denumerable.intPolyHeight_equiv_symm_mono`, `PaperLib.Logic.Denumerable.intPolyHeightEquivNat_lt_of_height_lt`: monotonicity of polynomial height along the stratified enumeration.
- `PaperLib.Logic.Denumerable.RealAlgIsolating.exists_unique_root`, `PaperLib.Logic.Denumerable.RealAlgIsolating.realRoot_spec`, `PaperLib.Logic.Denumerable.RealAlgIsolating.exists_isolating_of_isAlgebraic`: existence, uniqueness, and completeness of canonical isolating intervals for real algebraic numbers.
- `PaperLib.Logic.Denumerable.sturmSignVariations_sub_eq_card_roots`, `PaperLib.Logic.Denumerable.sturmSignVariations_le_of_lt`, `PaperLib.Logic.Denumerable.sturm_squarefree_map_rat`, `PaperLib.Logic.Denumerable.sturm_squarefree_last_isUnit`, `PaperLib.Logic.Denumerable.sturmSignVariations_drop_eq_one_of_RealAlgIsolating`: Sturm's root-counting theorem, squarefree terminal-unit behavior, and unit variation drop on isolating intervals.
- `PaperLib.Logic.Denumerable.infinite_realAlgIsolating`, `PaperLib.Logic.Denumerable.infinite_realAlgebraic`, `PaperLib.Logic.Denumerable.realAlgebraicNumbers_sturmIsolating_denum`: infinitude of isolating intervals and real algebraic numbers, and combined summary of height-stratified `ℤ[X]` denumerability, Sturm isolation, concrete `√2` and `φ` evaluations, and denumerability of the real algebraic numbers.

**Sources**: Enderton 1977, *Elements of Set Theory*; [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*


### First-Quadrant Lattice Counting and Area Asymptotics for Binary Quadratic Forms

`PaperLib.Logic.Denumerable.FueterPolyaSternBrocot.QuadraticLatticeArea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Denumerable/FueterPolyaSternBrocot/QuadraticLatticeArea.lean) · 7 public theorems · 3 definitions · 1,404 lines

This module establishes first-quadrant lattice-point bounds, Riemann-sum elliptic area asymptotics, and discriminant trichotomy constraints for scaled integer-valued binary quadratic forms `binaryQuadVal A B C D E f₀ x y = A * x^2 + 2 * B * x * y + C * y^2 + D * x + E * y + 2 * f₀` that double an injective or bijective map `ℕ × ℕ → ℕ`. All proofs use standard Lean axioms.

**Main definitions**

- `PaperLib.BinaryQuadraticLattice.binaryQuadVal`: scaled integer binary quadratic polynomial, with expansion lemma `PaperLib.BinaryQuadraticLattice.binaryQuadVal_def`.

**Main results**

- `PaperLib.BinaryQuadraticLattice.binaryQuadForm_nonneg`: nonnegativity of the homogeneous quadratic part on `ℕ × ℕ`.
- `PaperLib.BinaryQuadraticLattice.binaryQuadVal_ne_zero_left`: injectivity forces `A ≠ 0`.
- `PaperLib.BinaryQuadraticLattice.binaryQuadVal_not_parabolic_neg`: injectivity excludes `B^2 = A * C` when `A > 0` and `B < 0`.
- `PaperLib.BinaryQuadraticLattice.binaryQuadVal_parabolic_unit`: bijectivity in the parabolic case `B > 0`, `B^2 = A * C` forces `A = B = C = 1`.
- `PaperLib.BinaryQuadraticLattice.binaryQuadVal_not_hyperbolic`: bijectivity excludes `A * C < B^2` with `B > 0`.
- `PaperLib.BinaryQuadraticLattice.binaryQuadVal_not_elliptic`: bijectivity excludes `B^2 < A * C`.

**Literature-linked results**

- *theorem, broader than source* — First-quadrant lattice-counting and discriminant trichotomy exclusions (ruling out elliptic and hyperbolic discriminants and forcing A = B = C = 1 in the parabolic case) underlying the Fueter-Pólya theorem. (6 declarations; Buell 1989)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; Enderton 1977, *Elements of Set Theory*


### Stern–Brocot Bijection, Free-Monoid Coding, and the Rational Fueter–Pólya Theorem

`PaperLib.Logic.Denumerable.FueterPolyaSternBrocot.SternBrocotPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Denumerable/FueterPolyaSternBrocot/SternBrocotPairing.lean) · 66 public theorems · 18 definitions · 985 lines

This module develops three related results on effective denumerability and quadratic pairing functions under standard Lean axioms:

1. **Unimodular `SL₂(ℕ)` Stern–Brocot Tree Bijection and Run-Length Continued Fractions**: Connects binary words `w : List Bool` to `PaperLib.sternWordMatrix ℕ w`, establishes the bracket-and-mediant correspondence with `PaperLib.Rat.sternDiatomicEquiv` (`PaperLib.Rat.sternBrocotEval`), defines canonical run-length continued fractions `PaperLib.Rat.sternBrocotCF` with evaluator `PaperLib.Rat.evalFiniteCF`, and constructs `PaperLib.Rat.sternBrocotPosRatEquiv`, `PaperLib.Rat.posRatDenumerable`, and `PaperLib.Rat.sternBrocot_posRat_denumerableBijection`.
2. **Polymorphic Free-Monoid Denumerable Coding**: Constructs canonical iterated Cantor-pairing bijections `PaperLib.FreeMonoid.listCantorEquivNat` and `PaperLib.FreeMonoid.equivNat`, together with the explicit `Denumerable` structure `PaperLib.FreeMonoid.denumerableNat`, for every `{α : Type*} [Denumerable α]`.
3. **Rational-Coefficient Fueter–Pólya Theorem**: Proves `PaperLib.MvPolynomial.cantorPairingPoly` and `PaperLib.MvPolynomial.cantorPairingPolyTranspose` in `MvPolynomial (Fin 2) ℚ` are the unique rational polynomials of total degree `≤ 2` inducing a bijection `ℕ × ℕ → ℕ`.

**Main definitions**

- `PaperLib.Rat.sternMatrixBracket`: Stern–Brocot Farey bracket `((p_L, q_L), (p_R, q_R))` read from `PaperLib.sternWordMatrix ℕ w`.
- `PaperLib.Rat.evalFiniteCF`, `PaperLib.Rat.sternTopDownCF`, `PaperLib.Rat.sternBrocotCF`, `PaperLib.Rat.IsCanonicalCF`: finite simple continued fraction evaluator, run-length Stern–Brocot continued fraction map, and canonical continued-fraction predicate.
- `PaperLib.Rat.listBoolEncode`, `PaperLib.Rat.listBoolDecode`, `PaperLib.Rat.listBoolEquivNat`, `PaperLib.Rat.sternBrocotPosRatEquiv`, `PaperLib.Rat.posRatDenumerable`: bijective binary word coding and explicit Stern–Brocot `Denumerable` equivalence `{q : ℚ // 0 < q} ≃ ℕ`.
- `PaperLib.FreeMonoid.listCantorEncode`, `PaperLib.FreeMonoid.listCantorDecode`, `PaperLib.FreeMonoid.listCantorEquivNat`, `PaperLib.FreeMonoid.equivNat`, `PaperLib.FreeMonoid.denumerableNat`: polymorphic Cantor-pairing coding for `List α` and `FreeMonoid α`.
- `PaperLib.MvPolynomial.cantorPairingPoly`, `PaperLib.MvPolynomial.cantorPairingPolyTranspose`: Cantor's quadratic pairing polynomial and its coordinate transpose in `MvPolynomial (Fin 2) ℚ`.

**Main results**

- `PaperLib.Rat.sternMatrixBracket_unimodular`, `PaperLib.Rat.sternMatrixBracket_mediant_eq_num_den`, `PaperLib.Rat.sternBrocotEval_eq_bracket_mediant`: unimodularity and mediant correspondence.
- `PaperLib.Rat.isCanonicalCF_sternTopDownCF`, `PaperLib.Rat.isCanonicalCF_sternBrocotCF`, `PaperLib.Rat.evalFiniteCF_sternBrocotCF`: canonicity and evaluation of run-length continued fractions.
- `PaperLib.Rat.sternBrocot_posRat_denumerableBijection`: explicit bijection `{q : ℚ // 0 < q} ≃ ℕ` with continued-fraction compatibility and initial evaluations.
- `PaperLib.FreeMonoid.listCantorDecode_listCantorEncode`, `PaperLib.FreeMonoid.listCantorEncode_listCantorDecode`, `PaperLib.FreeMonoid.equivNat_one`: mutual inverse identities and identity-word value for `FreeMonoid` coding.
- `PaperLib.MvPolynomial.fueterPolya_rationalQuadratic_cantorUniqueness`, `PaperLib.MvPolynomial.fueterPolya_rationalQuadratic_iff`: complete classification of rational quadratic pairing polynomials on `ℕ × ℕ`.

**Sources**: Enderton 1977, *Elements of Set Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Knuth 1997, *The art of computer programming. Vol. 1: Fundamental algorithms*; Wall 2018, *Analytic Theory of Continued Fractions*


