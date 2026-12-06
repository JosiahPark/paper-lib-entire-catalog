# Unit

Area `PaperLib.NumberTheory.Unit` of DeepMind's PaperLib: 5 modules, 231 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DirichletLogLatticeRepInterop/GaloisCovolumeBridge` | 104 | Interoperability between Dirichlet unit lattices, Galois actions, and covolumes |
| `LogLatticeCyclotomic/UnitRegulatorCyclotomic` | 51 | Units, Logarithmic Minkowski Lattice, Regulator Covolumes, and Cyclotomic Units |
| `RodriguezVillegasExterior` | 15 | Exterior-Product Logarithmic Unit Conjectures of Rodriguez Villegas |
| `SRegulator` | 32 | Effective Height Gaps and $S$-Regulator Bounds for Number Fields |
| `SubspaceWeightUnitLogInterop/LogWeightBridge` | 29 | Admissible Unit Log Lattice and Subspace Weight Bridge |

### Interoperability between Dirichlet unit lattices, Galois actions, and covolumes

`PaperLib.NumberTheory.Unit.DirichletLogLatticeRepInterop.GaloisCovolumeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Unit/DirichletLogLatticeRepInterop/GaloisCovolumeBridge.lean) · 104 public theorems · 18 definitions · 1,394 lines

Unifies three presentations of the Dirichlet unit logarithmic lattice of `K` (and `L / K`), proved under standard Lean axioms:

1. **Trace-zero hyperplane & coordinates**: Links `logEmbedding`, `TauCeti.unitLogEmbedding`, and `euclideanLogEmbedding` (`unitLogEmbedding_mem_traceZeroHyperplane`, `unitLogEmbedding_sum_mult_mul_log`), coordinate maps, and sharp norm/height bounds with `Height.logHeight₁`.
2. **Finite-index unit subgroups & covolumes**: Defines `unitLogSublattice`, `fullLogSublattice`, and `euclideanLogSublattice` for `H : Subgroup (𝓞 K)ˣ`, proves `DiscreteTopology` and `IsZLattice ℝ` under `[H.FiniteIndex]`, and derives `finiteIndexSubgroup_covolume_mul_index`.
3. **Galois representations & isometries**: Constructs `traceZeroProj`, `Gal(L/K)`-equivariant splitting `traceZeroSplitRepEquiv`, `unitLatticeSubrepAugmentationIso`, and `galoisEuclideanIsometry`.
4. **Concrete examples**: Exhibits rank-zero (`K = ℚ`) and positive-rank (`ℚ(√5)`) examples.

**Main definitions**

- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.euclideanLogEmbedding`
- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.unitLogSublattice`, `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.fullLogSublattice`, `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.euclideanLogSublattice`
- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.traceZeroProj`, `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.traceZeroSplitRepEquiv`
- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.unitLatticeSubrepAugmentationIso`
- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.galoisEuclideanIsometry`

**Main results**

- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.unitLogEmbedding_mem_traceZeroHyperplane`
- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.euclideanLogEmbedding_norm_sq`
- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.finiteIndexSubgroup_covolume_mul_index`
- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.traceZeroProj_galois_equivariant`
- `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.galoisEuclideanIsometry_embedding`

**Literature-linked results**

- *theorem, exact match* — Unit log sublattices, relative index covolume formulas, and regulator comparisons (43 declarations; Neukirch 1999; Lang 1994)
- *theorem, close match* — Galois representation compatibility and augmentation-isometry on Dirichlet unit lattices (18 declarations; Washington 1997; Sinnott 1980)
- *theorem, exact match* — Euclidean logarithmic embedding of number-field units and trace-zero hyperplane projections (43 declarations; Neukirch 1999; Lang 1994)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Sinnott 1980](https://doi.org/10.1007/bf01389158), *On the Stickelberger ideal and the circular units of an abelian field*; [Schmidt 1980](https://doi.org/10.1007/978-3-540-38645-2), *Diophantine Approximation*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*


### Units, Logarithmic Minkowski Lattice, Regulator Covolumes, and Cyclotomic Units

`PaperLib.NumberTheory.Unit.LogLatticeCyclotomic.UnitRegulatorCyclotomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Unit/LogLatticeCyclotomic/UnitRegulatorCyclotomic.lean) · 51 public theorems · 4 definitions · 1,175 lines

This module develops four interconnected foundational topics in algebraic number theory over standard Lean axioms:

1. **Kronecker's theorem on roots of unity**: `PaperLib.NumberTheory.UnitsIntPolyPrimes.kroneckerRootsOfUnity_unitNormOne`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.kronecker_le_one_iff`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.kronecker_norm_le_one_iff`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.kronecker_eq_one_iff`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.kronecker_complexEmbedding_iff`, and `PaperLib.NumberTheory.UnitsIntPolyPrimes.kronecker_mem_torsion_iff` characterize algebraic integers whose infinite-place valuations are bounded by `1` (or equal to `1`) as zero or roots of unity, accompanied by concrete rational examples.
2. **Logarithmic Minkowski embedding and regulator covolume transformation**: Building on `PaperLib.NumberTheory.DirichletLogLatticeRepInterop.unitLogSublattice` from `PaperLib.NumberTheory.Unit.DirichletLogLatticeRepInterop.GaloisCovolumeBridge`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.subgroupRegulator` measures the covolume of the logarithmic image of a unit subgroup in `logSpace K`, paired with kernel identification (`logEmbedding_ker_eq_torsion`, `logEmbedding_eq_zero_iff_mem_torsion`), discreteness and rank (`unitLattice_discrete_and_rank`), and the exact covolume-index scaling laws `subgroupRegulator_div_subgroupRegulator_of_le`, `subgroupRegulator_div_regulator`, and `regulator_index_ratio_of_le`.
3. **Real quadratic fundamental units, Pell units, and imaginary quadratic unit finiteness**: `PaperLib.NumberTheory.UnitsIntPolyPrimes.realQuadraticFundamentalUnit_regulator` and `PaperLib.NumberTheory.UnitsIntPolyPrimes.realQuadratic_rank_eq_one` establish rank `1`, existence and uniqueness of the fundamental unit `ε` with `1 < σ ε` under a real embedding, the regulator formula `regulator K = Real.log (w ε)`, and `|Real.log (w u)| = |k| * regulator K`. This is paired with the Pell-unit link (`pellUnit_embedding_injective`, `realQuadraticOrder_infinite_normOneUnits`), concrete Pell-unit examples, and imaginary quadratic unit finiteness and exact unit cardinalities `{2, 4, 6}` (`imaginaryQuadratic_units_finite_and_regulator`, `imaginaryQuadraticOrder_card_units`).
4. **Sinnott-Washington cyclotomic units**: `PaperLib.NumberTheory.UnitsIntPolyPrimes.cyclotomicUnitSum` and `PaperLib.NumberTheory.UnitsIntPolyPrimes.cyclotomicUnitOfCoprime` construct the cyclotomic units `(1 - ζ^a) / (1 - ζ)` for `Nat.Coprime a n` (`2 ≤ n`), establishing integrality, explicit Bézout inverses, norm one, the complex sine-ratio modulus formula (`norm_cyclotomicUnit_complex`), real symmetry under complex conjugation (`star_symmetrizedCyclotomicUnit`, `im_complexEmbedding_symmetrizedCyclotomicUnit`), the regulator-index relation `PaperLib.NumberTheory.UnitsIntPolyPrimes.cyclotomicUnit_norm_indexRelation`, and concrete `n = 5, a = 2` examples.

**Main definitions**

- `PaperLib.NumberTheory.UnitsIntPolyPrimes.subgroupRegulator`
- `PaperLib.NumberTheory.UnitsIntPolyPrimes.cyclotomicUnitSum`
- `PaperLib.NumberTheory.UnitsIntPolyPrimes.cyclotomicUnitOfCoprime`
- `PaperLib.NumberTheory.UnitsIntPolyPrimes.symmetrizedCyclotomicUnit`

**Main results**

- `PaperLib.NumberTheory.UnitsIntPolyPrimes.kroneckerRootsOfUnity_unitNormOne`
- `PaperLib.NumberTheory.UnitsIntPolyPrimes.kronecker_le_one_iff`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.kronecker_eq_one_iff`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.kronecker_mem_torsion_iff`
- `PaperLib.NumberTheory.UnitsIntPolyPrimes.unitLattice_discrete_and_rank`
- `PaperLib.NumberTheory.UnitsIntPolyPrimes.subgroupRegulator_div_subgroupRegulator_of_le`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.subgroupRegulator_div_regulator`
- `PaperLib.NumberTheory.UnitsIntPolyPrimes.realQuadraticFundamentalUnit_regulator`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.realQuadraticOrder_infinite_normOneUnits`
- `PaperLib.NumberTheory.UnitsIntPolyPrimes.imaginaryQuadratic_units_finite_and_regulator`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.imaginaryQuadraticOrder_card_units`
- `PaperLib.NumberTheory.UnitsIntPolyPrimes.norm_cyclotomicUnit_complex`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.star_symmetrizedCyclotomicUnit`, `PaperLib.NumberTheory.UnitsIntPolyPrimes.cyclotomicUnit_norm_indexRelation`

**Literature-linked results**

- *theorem, exact match* — Kronecker theorem on roots of unity and unit-circle characterizations across infinite places (14 declarations; Washington 1997; Neukirch 1999)
- *theorem, exact match* — Cyclotomic unit lattices, Sinnott index identities, and real-quadratic fundamental units (23 declarations; Sinnott 1978; Sinnott 1980; Washington 1997)
- *theorem, exact match* — Logarithmic Minkowski embeddings and unit regulator covolume transformations (14 declarations; Neukirch 1999; Lang 1994)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Sinnott 1978](https://doi.org/10.2307/1970932), *On the Stickelberger Ideal and the Circular Units of a Cyclotomic Field*; [Sinnott 1980](https://doi.org/10.1007/bf01389158), *On the Stickelberger ideal and the circular units of an abelian field*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Exterior-Product Logarithmic Unit Conjectures of Rodriguez Villegas

`PaperLib.NumberTheory.Unit.RodriguezVillegasExterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Unit/RodriguezVillegasExterior.lean) · 15 public theorems · 4 definitions · 415 lines

Flags: states conjecture(s)

This module defines the full archimedean logarithmic embedding $\Lambda_{S_\infty}(K)$ of the unit group $\mathcal{O}_K^\times$ of a number field $K$, and states the two open conjectures on exterior products and $\ell^1$ norms of independent unit logarithms studied by Akhtari and Vaaler (building on Rodriguez Villegas, Chinburg–Friedman–Sundstrom, and Lehmer), using the canonical exterior $\ell^1$ norm `exteriorPower.l1Norm` from `PaperLib.LinearAlgebra.ExteriorPower.L1Norm`:

1. **Full archimedean logarithmic lattice** (`PaperLib.NumberField.InfinitePlace.archLogEmbedding`, `PaperLib.NumberField.InfinitePlace.archLogLattice`): the homomorphism $u \mapsto (d_w \log |u|_w)_{w \in S_\infty(K)}$ from $\mathcal{O}_K^\times$ into $\mathbb{R}^{S_\infty(K)}$, its image $\Lambda_{S_\infty}(K)$ of rank `NumberField.Units.rank K`, the product formula $\sum_w (\boldsymbol{\alpha})_w = 0$, the Weil height identity $\sum_w |(\boldsymbol{\alpha})_w| = 2 [K : \mathbb{Q}] h(\alpha)$, and the equivalence between $\mathbb{R}$-linear independence and $\mathbb{Z}$-linear independence in $\Lambda_{S_\infty}(K)$.
2. **Open conjectures** (`PaperLib.NumberField.RodriguezVillegasExteriorConjecture` and `PaperLib.NumberField.UnitExteriorL1Conjecture`):
- *Rodriguez Villegas's exterior-product conjecture*: existence of absolute constants $c_0 > 0$ and $c_1 > 1$ such that for every number field $K$ with $|S_\infty(K)| \ge 2$, every $1 \le q \le \mathrm{rank}\,\Lambda_{S_\infty}(K)$, and all linearly independent $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_q \in \Lambda_{S_\infty}(K)$, $c_0 c_1^q \le \|\boldsymbol{\alpha}_1 \wedge \cdots \wedge \boldsymbol{\alpha}_q\|_1$.
- *Product-of-$\ell^1$-norms unit conjecture*: existence of absolute constants $e_0 > 0$ and $e_1 > 1$ such that $e_0 e_1^q \le \prod_{j=1}^q \|\boldsymbol{\alpha}_j\|_1$ under the same hypotheses, together with the $q = 1$ reduction to Lehmer's height problem.

**Main declarations**

- `PaperLib.NumberField.InfinitePlace.archLogEmbedding`, `PaperLib.NumberField.InfinitePlace.archLogEmbedding_def`, `PaperLib.NumberField.InfinitePlace.archLogEmbedding_apply`, `PaperLib.NumberField.InfinitePlace.sum_archLogEmbedding_eq_zero`, `PaperLib.NumberField.InfinitePlace.sum_abs_archLogEmbedding_eq_two_mul_logHeight₁`, `PaperLib.NumberField.InfinitePlace.archLogEmbedding_eq_zero_iff`, `PaperLib.NumberField.InfinitePlace.archLogLattice`, `PaperLib.NumberField.InfinitePlace.archLogLattice_def`, `PaperLib.NumberField.InfinitePlace.mem_archLogLattice_iff`, `PaperLib.NumberField.InfinitePlace.archLogEmbedding_mem_archLogLattice`, `PaperLib.NumberField.InfinitePlace.finrank_archLogLattice`, `PaperLib.NumberField.InfinitePlace.linearIndependent_iff_int_of_mem_archLogLattice`.
- `PaperLib.NumberField.RodriguezVillegasExteriorConjecture`, `PaperLib.NumberField.rodriguezVillegasExteriorConjecture_def`, `PaperLib.NumberField.rodriguezVillegasExteriorConjecture_iff`, `PaperLib.NumberField.UnitExteriorL1Conjecture`, `PaperLib.NumberField.unitExteriorL1Conjecture_def`, `PaperLib.NumberField.unitExteriorL1Conjecture_iff`, `PaperLib.NumberField.exists_pos_le_two_mul_logHeight₁_of_rodriguezVillegasExteriorConjecture`.

**Literature-linked results**

- *conjecture, exact match* — States Rodriguez Villegas's exterior-product logarithmic unit lower-bound conjecture. (1 declaration; Dobrowolski 1979; Lehmer 1933)
- *conjecture, exact match* — States the L1 exterior-product logarithmic unit lower-bound conjecture. (1 declaration; Dobrowolski 1979; Lehmer 1933)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*


### Effective Height Gaps and $S$-Regulator Bounds for Number Fields

`PaperLib.NumberTheory.Unit.SRegulator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Unit/SRegulator.lean) · 32 public theorems · 4 definitions · 658 lines

Flags: 1 formalization caveat

For an algebraic number field $K$ of degree $d = [K : \mathbb{Q}]$ and unit rank $r = \mathrm{rank}(\mathcal{O}_K^\times)$, and for a finite set $S$ of height-one prime ideals of $\mathcal{O}_K$, the $S$-unit lattice $\Lambda_S(K) = \ell_S(\mathcal{O}_{K, S}^\times)$ is a full $\mathbb{Z}$-lattice of rank $t = r + |S|$ in the $S$-logarithmic coordinate space $V_S(K)$ with Lebesgue covolume equal to the $S$-regulator $R_S(K) > 0$.

**Main declarations**

- `PaperLib.mahlerPowerCountBound`, `PaperLib.algAbsHeightLowerBound`, `PaperLib.algRelHeightLowerBound`: explicit Northcott–Mahler root count at threshold $2$ and the resulting absolute and relative logarithmic height-gap functions.
- `PaperLib.ncard_setOf_mahlerMeasure_le_two`, `PaperLib.finite_and_ncard_setOf_mahlerMeasure_le_two`: explicit finiteness and cardinality bound $\le N_{\mathrm{Mah}}(d)$ for algebraic elements of degree $\le d$ and Mahler measure $\le 2$.
- `PaperLib.algAbsHeightLowerBound_le_absLogHeight₁`, `PaperLib.algAbsHeightLowerBound_le_absLogHeight₁_of_numberField`, `PaperLib.algRelHeightLowerBound_le_logHeight₁`, `PaperLib.NumberField.SUnit.algRelHeightLowerBound_le_logHeight₁`, `PaperLib.NumberField.SUnit.algRelHeightLowerBound_le_sum_abs_logEmbedding`: explicit absolute and relative logarithmic height gaps for nontorsion algebraic elements and $S$-units.
- `PaperLib.NumberField.SUnit.regulator_le_prod_sum_abs_logEmbedding`, `PaperLib.NumberField.SUnit.regulator_le_prod_logHeight₁`, `PaperLib.NumberField.SUnit.regulator_le_prod_absLogHeight₁`: Hadamard $\ell^1$ and Weil-height upper bounds on the $S$-regulator for any fundamental system of $S$-units.
- `PaperLib.NumberField.SUnit.exists_linearIndependent_prod_sum_abs_logEmbedding_le`, `PaperLib.NumberField.SUnit.exists_isFundSystem_prod_logHeight₁_le`, `PaperLib.NumberField.SUnit.exists_isFundSystem_prod_absLogHeight₁_le`: Minkowski successive-minima $S$-units and Bugeaud–Győry reduced fundamental systems of $S$-units.
- `PaperLib.NumberField.SUnit.sRegulatorLowerBound`, `PaperLib.NumberField.SUnit.sRegulatorLowerBound_le_regulator`, `PaperLib.NumberField.SUnit.sRegulatorLowerBound_rat_empty_eq_regulator`, `PaperLib.NumberField.SUnit.regulator_rat_singleton`, `PaperLib.NumberField.SUnit.absLogHeight₁_primeUnit_rat_singleton`: explicit degree-and-rank lower bound for $R_S(K)$ and exact sharpness evaluations over $\mathbb{Q}$.

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Friedman 1989](https://doi.org/10.1007/bf01393839), *Analytic formulas for the regulator of a number field*; [Silverman 1984](https://doi.org/10.1215/s0012-7094-84-05118-4), *Lower bounds for height functions*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*


### Admissible Unit Log Lattice and Subspace Weight Bridge

`PaperLib.NumberTheory.Unit.SubspaceWeightUnitLogInterop.LogWeightBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Unit/SubspaceWeightUnitLogInterop/LogWeightBridge.lean) · 29 public theorems · 4 definitions · 908 lines

Let $K$ be a number field and let $u : \iota \to \mathcal{O}_K^\times$ be a finite family of units. Evaluating `Real.log (v (u i : K))` across all places $v : \mathrm{AbsoluteValue}\,K\,\mathbb{R}$ defines the unit logarithmic exponent family `unitLogExp u`. At every finite place $v$, $|u_i|_v = 1$, so `unitLogExp u v.1 i = 0`, while at each infinite place $w$, multiplying by the local multiplicity `w.mult` recovers the archimedean logarithmic embedding `NumberField.Units.fullLogMap`.

**Main definitions**

- `PaperLib.NumberTheory.RamifiedArtinUnitLogInterop.unitLogExp`: the logarithmic exponent family `(v, i) ↦ Real.log (v (u i : K))` attached to a family of integral units `u : ι → (𝓞 K)ˣ`.

**Main results**

- `PaperLib.NumberTheory.RamifiedArtinUnitLogInterop.fullLogMap_approxWeight_hyperplaneZero`: trace-zero hyperplane orthogonality `approxWeight S₀ (unitLogExp u) = 0`.
- `PaperLib.NumberTheory.RamifiedArtinUnitLogInterop.rpow_approxWeight_add_unitLogExp` and `volume_div_covolume_empty_add_unitLogExp`: gauge invariance of `Q ^ approxWeight` and the empty volume-to-covolume ratio under shifting by `unitLogExp u`.
- `PaperLib.NumberTheory.RamifiedArtinUnitLogInterop.realLogProj_totallyPositive_approxAbsWeight`: real/complex signature decomposition and trace-zero identity for totally real-positive units.
- `finite_approxAbsWeight_le_of_isAdmissibleSubgroup`, `finite_approxAbsWeight_family_le_of_isAdmissibleSubgroup`, and `exists_add_realLogProj_mem_closedBall_and_approxWeight_zero`: closed-ball finiteness and uniform fundamental-domain representatives for admissible unit subgroups.
- `PaperLib.NumberTheory.RamifiedArtinUnitLogInterop.approxAbsWeight_unitLogExp_eq_zero_iff`: torsion characterization of vanishing absolute weight.

**Literature-linked results**

- *theorem, close match* — Compatibility between Schmidt approximation weights, totally positive units, and admissible subgroups (16 declarations; Schmidt 1972; Bombieri & Gubler 2001)
- *theorem, close match* — Unit logarithmic exponent families across finite and infinite places and product-formula invariance (13 declarations; Neukirch 1999; Lang 1994)

**Sources**: [Schmidt 1972](https://doi.org/10.2307/1970824), *Norm Form Equations*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Schmidt 1980](https://doi.org/10.1007/978-3-540-38645-2), *Diophantine Approximation*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*


