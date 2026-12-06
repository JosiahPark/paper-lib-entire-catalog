# Weingarten

Area `PaperLib.RepresentationTheory.Weingarten` of DeepMind's PaperLib: 13 modules, 420 public theorems, 137 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CatalanLeading` | 43 | Genus Parity, the Stanley--Biane--Matsumoto--Novak Catalan Formula, and Small-$x$ Asymptotics |
| `CharacterFormula` | 37 | The Matsumoto--Novak Character--Hook--Content Formula and Sign Parity |
| `CosetTypePartition` | 6 | Double-Coset Partition Realization and Low-Degree Weingarten Evaluations |
| `Fundamental` | 33 | Fundamental Theorem of Weingarten Calculus |
| `HeckeJucysMurphy` | 45 | Hecke–Jucys–Murphy Factorizations and Orthogonal/Symplectic Gram Matrices |
| `JoinCut` | 56 | Last-Step Join--Cut Linear System and Diagonal-Dominance Uniqueness |
| `MonotoneFactorization` | 26 | Monotone Transposition Factorizations and Jucys–Murphy Evaluations |
| `MonotoneWalk` | 84 | The Transposition Cayley Graph, Stanley--Biane Monotone Walks, and Cycle Grading |
| `OrthogonalSymplectic` | 27 | Orthogonal and Symplectic Weingarten Calculus |
| `SeriesInvariance` | 30 | Jucys--Murphy Complete Homogeneous Expansion, Cycle-Type Invariance, and Walk Convergence |
| `WeaklyMonotoneWalk` | 10 | Weakly Monotone Transposition Walks and the Catalan Geodesic Formula |
| `WeingartenHeckeInverse` | 17 | Orthogonal/Symplectic Weingarten Group-Algebra Inversion and Gram Invertibility |
| `WeingartenSeries` | 6 | Orthogonal Weingarten Monotone-Walk $1/N$ Series |

### Genus Parity, the Stanley--Biane--Matsumoto--Novak Catalan Formula, and Small-$x$ Asymptotics

`PaperLib.RepresentationTheory.Weingarten.CatalanLeading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/CatalanLeading.lean) · 43 public theorems · 3 definitions · 948 lines

Flags: 1 formalization caveat

This module establishes parity vanishing and genus reparameterization for Stanley--Biane monotone transposition walks on $\Gamma_d$, proves the pure-combinatorial Stanley--Biane--Matsumoto--Novak Catalan product formula for geodesic monotone walks, and derives small-$x$ ratio limits:

1. **Parity and genus series**: geodesic-threshold and parity vanishing of `monotoneWalkCount`, `Nat.Partition.monotoneWalkGenusCount` ($m_k(\alpha)$), `Nat.Partition.monotoneWalkGenusSeries` ($G_\alpha(x)$), formal `PowerSeries` and analytic factorizations, and M-test continuity.
2. **Catalan leading formula**: geodesic cycle-merging confinement, multiplicativity over `Equiv.Perm.finSumPerm` and `Equiv.Perm.contiguousBlockCycles`, the Segner recurrence on `finRotate (n + 1)`, and $m_0(\alpha) = \prod_{i=1}^{\ell(\alpha)} \mathrm{Cat}_{\alpha_i - 1}$.
3. **Small-$x$ limits**: $1 \le G_\alpha(x)$, $M_\alpha(x) \ne 0$, and $x \to 0$ ratio limits.

**Main declarations**

- `Equiv.Perm.monotoneWalkCount_eq_zero_of_not`, `Nat.Partition.monotoneWalkCount_eq_zero_of_not`, `Nat.Partition.monotoneWalkGenusCount`, `Nat.Partition.monotoneWalkGenusSeries`, `Nat.Partition.monotoneWalkPowerSeries_eq_X_pow_mul`, `Nat.Partition.monotoneWalkSeries_eq_pow_mul_monotoneWalkGenusSeries`, `Nat.Partition.continuousOn_monotoneWalkGenusSeries`.
- `Equiv.Perm.sameCycle_of_swap_mem_of_length_eq_sub_orbitCount`, `Equiv.Perm.monotoneWalkCount_finSumPerm`, `Equiv.Perm.contiguousBlockCycles`, `Equiv.Perm.monotoneWalkCount_contiguousBlockCycles`, `Equiv.Perm.monotoneWalkCount_finRotate_succ_rec`, `Equiv.Perm.monotoneWalkCount_finRotate_eq_catalan`, `Nat.Partition.monotoneWalkGenusCount_zero`, `Nat.Partition.monotoneWalkGenusCount_zero_pos`.
- `Nat.Partition.one_le_monotoneWalkGenusSeries`, `Nat.Partition.monotoneWalkSeries_ne_zero`, `Nat.Partition.tendsto_monotoneWalkSeries_div_eq_zero`, `Nat.Partition.tendsto_monotoneWalkSeries_div_eq_div`.

**Literature-linked results**

- *theorem, exact match* — Parity vanishing of monotone walk counts, Catalan product evaluation prod_i Cat(alpha_i - 1) for geodesic monotone walks, and leading asymptotic limits of monotoneWalkSeries. (43 declarations; Matsumoto & Novak 2012; Biane 1998; Goulden & Jackson 1997; Collins 2002)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; Stanley 2012, *Enumerative Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Matsumoto & Novak 2012](https://doi.org/10.1093/imrn/rnr267), *Jucys–Murphy Elements and Unitary Matrix Integrals*; [Biane 1998](https://doi.org/10.1006/aima.1998.1745), *Representations of Symmetric Groups and Free Probability*; [Collins 2002](https://doi.org/10.48550/arxiv.math-ph/0205010), *Moments and Cumulants of Polynomial random variables on unitary groups, the Itzykson-Zuber integral and free probability*; [Goulden & Jackson 1997](https://doi.org/10.1090/s0002-9939-97-03880-x), *Transitive factorisations into transpositions and holomorphic mappings on the sphere*


### The Matsumoto--Novak Character--Hook--Content Formula and Sign Parity

`PaperLib.RepresentationTheory.Weingarten.CharacterFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/CharacterFormula.lean) · 37 public theorems · 2 definitions · 869 lines

Flags: 1 formalization caveat

This module expands the central Jucys--Murphy complete homogeneous evaluations $\mathrm{ev}_J(h_r) \in Z(\mathbb{Q}[S_d])$ across the irreducible Specht representations of $S_d$ and proves the Matsumoto--Novak rational character--hook--content formula, continuity, strict positivity on $\{x > 0 : x(d - 1) < 1\}$, and sign parity of $M_\alpha(x)$:

1. **Cell-content symmetric evaluations and bounds**: `Nat.Partition.evalHsymmCellContents` evaluates $h_r$ on cell contents $c(\Box) = j - i$ of $D(\lambda)$, and downward closure bounds $i + j \le d - 1$ and $|c(\Box)| \le d - 1$ so $h(\Box)(1 - c(\Box) x) > 0$ on $|x|(d - 1) < 1$.
2. **Specht eigenvalues and Fourier expansion**: via `TauCeti.spechtOrthogonalRep`, $\mathrm{ev}_J(h_r)$ acts on $S^\lambda$ by $h_r((c(\Box))_{\Box \in D(\lambda)})$, decomposing $\mathrm{ev}_J(h_r)$ in `TauCeti.spechtBlockIdempotent` and expressing $m^r(\alpha)$ via $\chi^\lambda_\alpha$ and hook lengths.
3. **Matsumoto--Novak rational formula, positivity, and sign parity**: formal and analytic rational expansion of $M_\alpha(x)$, exact rational evaluation `Nat.Partition.monotoneWalkRatEval`, continuity, strict positivity via minimal-length contiguous-cycle monotone walks, and sign parity $M_\alpha(-x) = (-1)^{d - \ell(\alpha)} M_\alpha(x)$.

**Main declarations**

- `Nat.Partition.evalHsymmCellContents`, `Nat.Partition.eval_hsymm_cellContent_finEquiv`, `Nat.Partition.eval_symmetric_cellContent_finEquiv_eq`: evaluation of $h_r$ on cell contents.
- `YoungDiagram.add_coord_succ_le_card`, `YoungDiagram.add_coord_le_pred_of_mem_ofPartition`, `YoungDiagram.abs_cellContent_le_pred_of_mem_ofPartition`, `YoungDiagram.abs_cellContent_mul_lt_one`, `YoungDiagram.one_sub_cellContent_mul_pos`, `YoungDiagram.hookLength_mul_one_sub_cellContent_mul_pos`: cell-content bounds and positivity.
- `Equiv.Perm.asAlgebraHom_jucysMurphyEval_hsymm_spechtOrthogonalRep`, `Equiv.Perm.asAlgebraHom_jucysMurphyEval_hsymm_spechtModuleℝ`, `Equiv.Perm.asAlgebraHom_jucysMurphyEval_hsymm_spechtModule`, `Equiv.Perm.jucysMurphyEval_hsymm_eq_sum_spechtBlockIdempotent`, `Nat.Partition.monotoneWalkCount_rat_eq_sum_spechtCharValue`, `Nat.Partition.monotoneWalkCount_real_eq_sum_spechtCharValue`: Specht eigenvalues and Fourier expansion of $m^r(\alpha)$.
- `Nat.Partition.monotoneWalkPowerSeries_rat_eq_sum_spechtCharValue`, `Nat.Partition.monotoneWalkSeries_eq_sum_spechtCharValue`, `Nat.Partition.monotoneWalkRatEval`, `Nat.Partition.cast_monotoneWalkRatEval_eq_monotoneWalkSeries`, `Nat.Partition.continuousOn_monotoneWalkSeries`, `Nat.Partition.monotoneWalkSeries_pos`, `Nat.Partition.monotoneWalkRatEval_pos`, `Nat.Partition.monotoneWalkSeries_neg`: rational formula, continuity, strict positivity, and sign parity.

**Literature-linked results**

- *theorem, exact match* — Exact identity equating the monotone-walk generating series to the Specht character--hook--content rational sum on (-1/(d - 1), 1/(d - 1)), strict positivity on (0, 1/(d - 1)), and (-1)^{|pi|} sign parity. (37 declarations; Matsumoto & Novak 2012; Novak 2010; Collins & Śniady 2006; Jucys 1974)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Matsumoto & Novak 2012](https://doi.org/10.1093/imrn/rnr267), *Jucys–Murphy Elements and Unitary Matrix Integrals*; [Novak 2010](https://doi.org/10.4064/bc89-0-14), *Jucys-Murphy elements and the unitary Weingarten function*; [Jucys 1974](https://doi.org/10.1016/0034-4877(74)90019-6), *Symmetric polynomials and the center of the symmetric group ring*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Murphy 1981](https://doi.org/10.1016/0021-8693(81)90205-2), *A new construction of Young's seminormal representation of the symmetric group*


### Double-Coset Partition Realization and Low-Degree Weingarten Evaluations

`PaperLib.RepresentationTheory.Weingarten.CosetTypePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/CosetTypePartition.lean) · 6 public theorems · 5 definitions · 713 lines

Realizes every integer partition `α : d.Partition` as a hyperoctahedral double-coset type `Weingarten.pairCosetType σ`, defines the partition-indexed orthogonal monotone-walk count `Weingarten.orthoPartitionWalkCount`, and records concrete $d = 1, 2$ orthogonal and symplectic Weingarten evaluations:

- **Partition realization and walk invariance**: `Weingarten.exists_perm_pairCosetType_eq`, `Weingarten.orthoPartitionWalkCount`, `Weingarten.orthoPartitionWalkCount_pairCosetType`.
- **Concrete evaluations ($d = 1, 2$)**: `Weingarten.orthoWeingartenComplex_one`, `Weingarten.sympWeingartenComplex_one`, `Weingarten.orthoMonotoneWalkCount_zero_one`, `Weingarten.orthoMonotoneWalkCount_zero_swap_zero_two`.

**Main declarations**

- `Weingarten.exists_perm_pairCosetType_eq`, `Weingarten.orthoPartitionWalkCount`, `Weingarten.orthoPartitionWalkCount_pairCosetType`.
- `Weingarten.orthoWeingartenComplex_one`, `Weingarten.sympWeingartenComplex_one`, `Weingarten.orthoMonotoneWalkCount_zero_one`, `Weingarten.orthoMonotoneWalkCount_zero_swap_zero_two`.

**Literature-linked results**

- *theorem, exact match* — Surjectivity of pairCosetType onto partitions of d, well-definedness of orthoPartitionWalkCount, and closed d = 1, 2 orthogonal and symplectic Weingarten evaluations. (6 declarations; Collins & Śniady 2006; Collins & Matsumoto 2009; Matsumoto 2013; Macdonald 1995)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Collins & Matsumoto 2009](https://doi.org/10.1063/1.3251304), *On some properties of orthogonal Weingarten functions*; [Matsumoto 2013](https://doi.org/10.1142/s2010326313500019), *Weingarten calculus for matrix ensembles associated with compact symmetric spaces*


### Fundamental Theorem of Weingarten Calculus

`PaperLib.RepresentationTheory.Weingarten.Fundamental` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/Fundamental.lean) · 33 public theorems · 9 definitions · 712 lines

Flags: 1 formalization caveat

This module establishes the abstract Hilbert-space and matrix-theoretic foundations of the Weingarten calculus on compact topological groups.

**Main declarations**

- `Weingarten.integral_haarProb_of_finite`: finite-group specialization of normalized Haar integration to the normalized group average $|G|^{-1} \sum_{g \in G} f(g)$.
- `Weingarten.weingartenIntegral` and `Weingarten.hilbertWeingartenIntegral`: the $d$-fold Weingarten integral for unitary matrix representations and for finite-dimensional unitary Hilbert-space representations, identified via `Weingarten.hilbertWeingartenIntegral_eq_weingartenIntegral`.
- `Weingarten.kroneckerPowerMatrix` and `Weingarten.tensorPowerMatrixRep`: the $d$-fold Kronecker power representation on `EuclideanSpace ℂ (Fin d → Fin N)`, with unitarity and continuity proofs.
- `Weingarten.weingartenHaarProjector`: the Haar-averaged orthogonal projection onto the invariant subspace, with `Weingarten.weingartenIntegral_eq_inner_haarProjector`, `Weingarten.isSelfAdjoint_weingartenHaarProjector`, `Weingarten.range_weingartenHaarProjector`, and `Weingarten.weingartenHaarProjector_eq_starProjection`.
- `Weingarten.invariantCoordMatrix`, `Weingarten.invariantGramMatrix`, `Weingarten.weingartenMatrixOfBasis`, `Weingarten.weingartenIntegralMatrix_eq_mul`, and `Weingarten.weingartenIntegral_eq_sum_weingartenMatrix`: the coordinate matrix $A$, invertibility of the Gram matrix $G = A^* A$, the Weingarten matrix $W = G^{-1}$, and the Fundamental Theorem of Weingarten Calculus.

**Literature-linked results**

- *theorem, exact match* — Orthogonal projection identity of Haar integration onto tensor-power G-invariants, positive-definite invertibility of the invariant Gram matrix for linearly independent spanning families, and the Fundamental Weingarten matrix identity. (33 declarations; Weingarten 1978; Collins 2002; Collins & Śniady 2006; Mingo & Speicher 2017)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Weingarten 1978](https://doi.org/10.1063/1.523807), *Asymptotic behavior of group integrals in the limit of infinite rank*; [Collins 2002](https://doi.org/10.48550/arxiv.math-ph/0205010), *Moments and Cumulants of Polynomial random variables on unitary groups, the Itzykson-Zuber integral and free probability*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*


### Hecke–Jucys–Murphy Factorizations and Orthogonal/Symplectic Gram Matrices

`PaperLib.RepresentationTheory.Weingarten.HeckeJucysMurphy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/HeckeJucysMurphy.lean) · 45 public theorems · 23 definitions · 1,367 lines

Flags: 2 formalization caveats

Group-algebra factorizations and complex-parameterized pairing Gram matrices for the orthogonal and symplectic Weingarten calculus (the group-algebra inverse characterization, operator-norm invertibility, and convergent monotone-walk $1/N$ series are developed in `PaperLib.RepresentationTheory.Weingarten.WeingartenSeries`):

1. **Hyperoctahedral idempotents**: `Weingarten.hyperoctahedralIdempotent` ($M_d$) and `Weingarten.hyperoctahedralSignedIdempotent` ($M_d^\varepsilon$) in $\mathbb{C}[\mathfrak{S}_{2d}]$, with $\mathcal{H}_d$-invariance/equivariance and idempotence.
2. **Odd-to-even Jucys–Murphy shift identities**: $J_{2r+1} M_d = (1 + J_{2r}) M_d$ and $J_{2r+1} M_d^\varepsilon = (J_{2r} - 1) M_d^\varepsilon$, together with `Weingarten.evenJucysMurphyProd` and `Weingarten.oddJucysMurphyProd`.
3. **Zinn-Justin / Matsumoto coset-sum factorizations**: `Weingarten.orthoCosetSumElem` and `Weingarten.sympCosetSumElem` factored as products of `evenJucysMurphyProd` with $M_d$ and $M_d^\varepsilon$.
4. **Complex-parameterized pairing Gram matrices and Weingarten functions**: `Weingarten.orthoPairingGramMatrix`, `Weingarten.sympPairingGramMatrix`, `Weingarten.orthoWeingartenComplex`, and `Weingarten.sympWeingartenComplex`, proving double-coset invariance/equivariance and inverse-Gram evaluation at $\sigma^{-1}\tau$.

**Main declarations**

- `Weingarten.hyperoctahedralIdempotent`, `Weingarten.hyperoctahedralSignedIdempotent`, `Weingarten.hyperoctahedralIdempotent_mul_self`, `Weingarten.hyperoctahedralSignedIdempotent_mul_self`.
- `Weingarten.jucysMurphy_odd_mul_hyperoctahedralIdempotent`, `Weingarten.jucysMurphy_odd_mul_hyperoctahedralSignedIdempotent`, `Weingarten.evenJucysMurphyProd`, `Weingarten.oddJucysMurphyProd`, `Weingarten.evenJucysMurphyProd_mul_oddJucysMurphyProd_eq_sum_orbitCount`, `Weingarten.oddJucysMurphyProd_mul_hyperoctahedralIdempotent`, `Weingarten.oddJucysMurphyProd_mul_hyperoctahedralSignedIdempotent`.
- `Weingarten.orbitCount_cosetLoopPerm`, `Weingarten.cosetLoopPerm_swap_mul`, `Weingarten.orthoCosetSumElem`, `Weingarten.sympCosetSumElem`, `Weingarten.orthoCosetSumElem_eq_evenJucysMurphyProd_mul`, `Weingarten.sympCosetSumElem_eq_evenJucysMurphyProd_mul`.
- `Weingarten.orthoPairingGramMatrix`, `Weingarten.sympPairingGramMatrix`, `Weingarten.orthoWeingartenComplex`, `Weingarten.sympWeingartenComplex`, `Weingarten.orthoWeingartenComplex_inv_mul_eq_inv_gramMatrix`, `Weingarten.sympWeingartenComplex_inv_mul_eq_inv_gramMatrix`, `Weingarten.orthoWeingartenComplex_eq_of_pairCosetType_eq`.

**Literature-linked results**

- *theorem, exact match* — Gelfand-pair Jucys--Murphy factorization P_H prod_{m=1}^d (z + J_{2m-1}) = orthoCosetSumElem, symplectic (-2N)-duality specialization, and pairing Gram matrix representations. (46 declarations; Collins & Śniady 2006; Collins & Matsumoto 2009; Matsumoto 2013; Jucys 1974)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Collins & Matsumoto 2009](https://doi.org/10.1063/1.3251304), *On some properties of orthogonal Weingarten functions*; [Matsumoto 2013](https://doi.org/10.1142/s2010326313500019), *Weingarten calculus for matrix ensembles associated with compact symmetric spaces*; [Jucys 1974](https://doi.org/10.1016/0034-4877(74)90019-6), *Symmetric polynomials and the center of the symmetric group ring*


### Last-Step Join--Cut Linear System and Diagonal-Dominance Uniqueness

`PaperLib.RepresentationTheory.Weingarten.JoinCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/JoinCut.lean) · 56 public theorems · 9 definitions · 1,332 lines

This module establishes the last-step join--cut recurrence and linear system for Stanley--Biane monotone transposition walks on $S_d = \mathrm{Perm}(\mathrm{Fin}\, d)$ and on integer partitions $\mathcal{P}_d$, together with an explicit part-multiset / part-list join--cut equation and strict $\ell^\infty$ diagonal-dominance uniqueness over normed fields and $\mathbb{Q}$:

1. **Point-stabilizer restriction and last-step permutation recurrence**: `Equiv.Perm.restrictPerm` and `Equiv.Perm.restrictPermPred` restrict permutations fixing the maximum label, splitting $r$-step monotone walks by whether the maximum Stanley--Biane label occurs to prove the linear system in $\mathbb{N}$, in `PowerSeries R`, and analytically on $\mathbb{R}$ (`|x|(d - 1) < 1`).
2. **Induced and explicit part-level join--cut systems on partitions**: `Equiv.Perm.finPartition` packages cycle types in `d.Partition` with $\pm 1$ cycle-count alternation, descending the system along any representative map `rep`, and `Nat.Partition.tailContiguousRep` yields the explicit part-level join--cut equation via `Nat.Partition.joinErase`, `Nat.Partition.cutErase`, `Nat.Partition.eraseOne`, and `Nat.Partition.joinCutNeighborSum`.
3. **Strict $\ell^\infty$ diagonal-dominance uniqueness and rational certification**: maximum-norm invertibility and uniqueness on `Equiv.Perm (Fin d) → 𝕜` and `d.Partition → 𝕜` (covering $\mathbb{R}$, $\mathbb{C}$, and $\mathbb{Q}$), yielding `Nat.Partition.eq_monotoneWalkSeries_of_join_cut_rat`.

**Main declarations**

- `Equiv.Perm.finPartition`, `Equiv.Perm.restrictPerm`, `Equiv.Perm.restrictPermPred`: `d.Partition`-typed cycle partition and point-stabilizer restrictions to `Fin n` / `Fin (d - 1)`.
- `Equiv.Perm.monotoneWalkCount_succ_one_eq`, `Equiv.Perm.monotoneWalkCount_one_recurrence`, `Equiv.Perm.monotoneWalkPowerSeries_sub_X_mul_sum`, `Equiv.Perm.monotoneWalkPowerSeries_pred_sub_X_mul_sum`, `Equiv.Perm.monotoneWalkSeries_sub_mul_sum`, `Equiv.Perm.monotoneWalkSeries_pred_sub_mul_sum`: last-step monotone-walk recurrence on permutations.
- `Equiv.Perm.parts_partition_mul_swap_of_not_sameCycle`, `Nat.Partition.joinErase`, `Nat.Partition.cutErase`, `Nat.Partition.eraseOne`, `Nat.Partition.tailContiguousRep`, `Nat.Partition.joinCutNeighborSum`, `Nat.Partition.monotoneWalkSeries_sub_mul_sum_rep`, `Nat.Partition.monotoneWalkSeries_sub_mul_joinCutNeighborSum`, `Nat.Partition.monotoneWalkSeries_sub_mul_join_cut_eq`: induced and part-level join--cut systems.
- `Equiv.Perm.existsUnique_join_cut_solution`, `Equiv.Perm.existsUnique_join_cut_solution_pred`, `Nat.Partition.existsUnique_join_cut_rep_solution`, `Nat.Partition.existsUnique_join_cut_rep_solution_pred`, `Nat.Partition.existsUnique_join_cut_rat_solution_pred`, `Nat.Partition.eq_monotoneWalkSeries_of_join_cut_rat`: diagonal-dominance uniqueness and rational certification.

**Literature-linked results**

- *theorem, close match* — Last-step cut--join recurrence on S_d and integer partitions P_d, power-series linear system, and strict l^infinity diagonal-dominance uniqueness for |x| * C(d, 2) &lt; 1. (56 declarations; Matsumoto & Novak 2012; Biane 1998; Goulden & Jackson 1997)

**Sources**: Stanley 2012, *Enumerative Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Matsumoto & Novak 2012](https://doi.org/10.1093/imrn/rnr267), *Jucys–Murphy Elements and Unitary Matrix Integrals*; [Biane 1998](https://doi.org/10.1006/aima.1998.1745), *Representations of Symmetric Groups and Free Probability*; [Goulden & Jackson 1997](https://doi.org/10.1090/s0002-9939-97-03880-x), *Transitive factorisations into transpositions and holomorphic mappings on the sphere*


### Monotone Transposition Factorizations and Jucys–Murphy Evaluations

`PaperLib.RepresentationTheory.Weingarten.MonotoneFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/MonotoneFactorization.lean) · 26 public theorems · 7 definitions · 987 lines

This module develops the combinatorics and representation theory of strictly monotone transposition factorizations and Jucys–Murphy elements in the symmetric group $\mathfrak{S}_d$:

1. **Cycle count and transposition word norm**: `Equiv.Perm.transpositionWordNorm` ($|\pi| = d - c(\pi)$, defined from `TauCeti.orbitCount`), together with conjugacy invariance, transposition merge/split step laws (`Equiv.Perm.orbitCount_mul_swap_ite`), the lower bound $|\tau_1 \cdots \tau_r| \le r$, and the sign formula $(-1)^{|\pi|} = \mathrm{sgn}(\pi)$.
2. **Jucys's First Theorem**: `Equiv.Perm.IsStrictlyMonotoneTranspositionList` and `Equiv.Perm.existsUnique_strictlyMonotoneTranspositionList`, proving that every permutation $\pi \in \mathfrak{S}_d$ admits a unique factorization into transpositions $(i_1\, j_1) \cdots (i_r\, j_r)$ with $i_m < j_m$ and strictly increasing second coordinates $j_1 < \dots < j_r$, and that its length equals $|\pi|$.
3. **Cayley sphere sums and generating-product factorization**: `Weingarten.cayleySphereSum` and `Weingarten.qDistanceGroupAlgElem`, proving $\sum_{|\pi| = r} \pi = e_r(J_0, \dots, J_{d-1})$ and $\sum_{\pi \in \mathfrak{S}_d} q^{|\pi|} \pi = \prod_{k=0}^{d-1} (1 + q J_k)$ over any commutative semiring $R$.
4. **Jucys's Second Theorem**: `Weingarten.partitionContentEval`, `Weingarten.asAlgebraHom_jucysMurphyEval_spechtModuleℂ`, and `Weingarten.asAlgebraHom_jucysMurphyEval_of_equiv_spechtModuleℂ`, extending the real Gelfand–Tsetlin eigenbasis from `PaperLib.RepresentationTheory.Symmetric.GelfandTsetlin` to $\mathbb{C}$ to show that every symmetric polynomial $f(J_0, \dots, J_{d-1})$ acts on the complex Specht module $S^\lambda$ by the scalar $f(\{c(u) : u \in \lambda\})$.

**Main declarations**

- `Equiv.Perm.transpositionWordNorm`, `Equiv.Perm.orbitCount_fin_le`, `Equiv.Perm.transpositionWordNorm_one`, `Equiv.Perm.transpositionWordNorm_conj`, `Equiv.Perm.orbitCount_mul_swap_ite`, `Equiv.Perm.transpositionWordNorm_le_length_of_prod_swap`, `Equiv.Perm.neg_one_pow_transpositionWordNorm`.
- `Equiv.Perm.IsStrictlyMonotoneTranspositionList`, `Equiv.Perm.length_eq_transpositionWordNorm_of_isStrictlyMonotoneTranspositionList`, `Equiv.Perm.existsUnique_strictlyMonotoneTranspositionList`.
- `Weingarten.cayleySphereSum`, `Weingarten.cayleySphereSum_eq_jucysMurphyEval_esymm`, `Weingarten.qDistanceGroupAlgElem`, `Weingarten.qDistanceGroupAlgElem_eq_prod`.
- `Weingarten.partitionContentEval`, `Weingarten.asAlgebraHom_jucysMurphyEval_spechtModuleℂ`, `Weingarten.asAlgebraHom_jucysMurphyEval_of_equiv_spechtModuleℂ`.

**Literature-linked results**

- *theorem, exact match* — Jucys's first theorem on elementary symmetric polynomials in Jucys--Murphy elements matching Cayley sphere sums, Jucys's second theorem for complete homogeneous polynomials, and scalar content action on Specht modules. (26 declarations; Jucys 1974; Murphy 1981; Matsumoto & Novak 2012; Novak 2010)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; Stanley 2012, *Enumerative Combinatorics*; [Jucys 1974](https://doi.org/10.1016/0034-4877(74)90019-6), *Symmetric polynomials and the center of the symmetric group ring*; [Murphy 1981](https://doi.org/10.1016/0021-8693(81)90205-2), *A new construction of Young's seminormal representation of the symmetric group*; [Matsumoto & Novak 2012](https://doi.org/10.1093/imrn/rnr267), *Jucys–Murphy Elements and Unitary Matrix Integrals*; [Novak 2010](https://doi.org/10.4064/bc89-0-14), *Jucys-Murphy elements and the unitary Weingarten function*


### The Transposition Cayley Graph, Stanley--Biane Monotone Walks, and Cycle Grading

`PaperLib.RepresentationTheory.Weingarten.MonotoneWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/MonotoneWalk.lean) · 84 public theorems · 23 definitions · 960 lines

This module develops the graded metric geometry of the transposition Cayley graph $\Gamma_d$ on the symmetric group $S_d = \mathrm{Perm}(\mathrm{Fin}\, d)$, Stanley--Biane edge labels and monotone transposition walks, and right-multiplication cut--join orbit alternation:

1. **Transposition Cayley graph, Stanley--Biane labels, and monotone walks**: `transpositionSet` ($\mathcal{T}_d$ of size $\binom{d}{2}$), `transpositionCayleyGraph` ($\Gamma_d$), `cycleLevel` ($L_k$), `stanleyBianeLabel`, `stanleyBianeEdgeLabel`, equivalences between monotone graph walks, step lists, and tuples, and `monotoneWalkCount`, `monotoneWalkPowerSeries`, `monotoneWalkSeries`.
2. **Cut--join orbit alternation and contiguous cycle cuts**: right-multiplication orbit merging and splitting for `σ * Equiv.swap a b`, contiguous increasing cycles `contiguousCycle`, and the $(n + 1)$-cycle cut factorization `finRotate_mul_swap_last`.
3. **Regularity, cycle grading, and geodesic distance**: $\binom{d}{2}$-regularity and connectedness of $\Gamma_d$, cycle-level decomposition of $S_d$, $\pm 1$ orbit alternation along edges, and exact geodesic distance $d_{\Gamma_d}(\rho, \sigma) = d - \mathrm{orb}(\rho^{-1}\sigma)$.

**Main declarations**

- `Equiv.Perm.transpositionSet`, `Equiv.Perm.transpositionCayleyGraph`, `Equiv.Perm.cycleLevel`: transposition conjugacy class $\mathcal{T}_d$, Cayley graph $\Gamma_d$, and cycle-count levels.
- `Equiv.Perm.stanleyBianeLabel`, `Equiv.Perm.stanleyBianeEdgeLabel`, `Equiv.Perm.IsMonotoneCayleyWalk`, `Equiv.Perm.IsMonotoneSwapSteps`, `Equiv.Perm.monotoneCayleyWalkEquivSwapSteps`, `Equiv.Perm.monotoneSwapStepsEquivTuple`: Stanley--Biane labels and monotone walk equivalences.
- `Equiv.Perm.monotoneWalkCount`, `Equiv.Perm.monotoneWalkPowerSeries`, `Equiv.Perm.monotoneWalkSeries`: walk counts and generating series on $S_d$.
- `Equiv.Perm.contiguousCycle`, `Equiv.Perm.finRotate_mul_swap_last`: contiguous increasing cycles and the canonical $(n + 1)$-cycle cut identity.
- `Equiv.Perm.transpositionCayleyGraph_isRegularOfDegree`, `Equiv.Perm.transpositionCayleyGraph_connected`, `Equiv.Perm.transpositionCayleyGraph_dist`: regularity, connectedness, and geodesic distance on $\Gamma_d$.

**Literature-linked results**

- *theorem, exact match* — Cut--join cycle-count +/-1 dichotomy under transposition multiplication, exact graph distance d - c(rho^{-1} sigma) on the transposition Cayley graph, and bijection between monotone Cayley walks and transposition tuples. (89 declarations; Biane 1998; Matsumoto & Novak 2012; Goulden & Jackson 1997; Stanley 2012)

**Sources**: Stanley 2012, *Enumerative Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Biane 1998](https://doi.org/10.1006/aima.1998.1745), *Representations of Symmetric Groups and Free Probability*; [Matsumoto & Novak 2012](https://doi.org/10.1093/imrn/rnr267), *Jucys–Murphy Elements and Unitary Matrix Integrals*; [Novak 2010](https://doi.org/10.4064/bc89-0-14), *Jucys-Murphy elements and the unitary Weingarten function*; [Goulden & Jackson 1997](https://doi.org/10.1090/s0002-9939-97-03880-x), *Transitive factorisations into transpositions and holomorphic mappings on the sphere*


### Orthogonal and Symplectic Weingarten Calculus

`PaperLib.RepresentationTheory.Weingarten.OrthogonalSymplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/OrthogonalSymplectic.lean) · 27 public theorems · 21 definitions · 1,448 lines

Combinatorial, representation-theoretic, and Haar-integration foundations for the orthogonal group $\mathrm{O}(N)$ and the compact symplectic group $\mathrm{Sp}(N)$:

- **Pairings and the hyperoctahedral pair stabilizer**: canonical pairings `CanonicalPairing d` of $\{0, \dots, 2d - 1\}$ as left coset representatives for $\mathfrak{S}_{2d} / \mathcal{H}_d$, where $\mathcal{H}_d$ is the centralizer of the base involution $(0\,1)\cdots(2d-2\;\,2d-1)$ of cardinality $2^d d!$.
- **Coset types and double cosets**: the partition `pairCosetType σ : d.Partition` of alternating cycles of $\{2r, 2r+1\}$ and $\{\sigma(2r), \sigma(2r+1)\}$, classifying double cosets $\mathcal{H}_d \tau \mathcal{H}_d$.
- **Pairing delta indicators, compact symplectic group, and odd-moment vanishing**: orthogonal pairing contractions `orthoPairingDelta`, symplectic Pfaffian-type contractions `sympPairingDelta`, the compact symplectic group `CompactSymplecticGroup N`, and odd-degree moment vanishing on $\mathrm{O}(N)$ and $\mathrm{Sp}(N)$.

**Main declarations**

- `Weingarten.basePairing`, `Weingarten.IsCanonicalPairing`, `Weingarten.CanonicalPairing`: canonical pairings of `Fin (2 * d)`.
- `Weingarten.hyperoctahedralPairSubgroup`, `Weingarten.card_hyperoctahedralPairSubgroup`, `Weingarten.canonicalPairingEquivLeftCosets`: pair stabilizer $\mathcal{H}_d \le \mathfrak{S}_{2d}$ and left coset bijection $\mathrm{CanonicalPairing}(d) \simeq \mathfrak{S}_{2d} / \mathcal{H}_d$.
- `Weingarten.pairCosetType`, `Weingarten.cosetComponentCount`, `Weingarten.pairCosetType_eq_iff_mem_doubleCoset`: coset-type partition and double-coset theorem.
- `Weingarten.orthoPairingDelta`, `Weingarten.sympPairingDelta`, `Weingarten.CompactSymplecticGroup`, `Weingarten.integral_orthogonalGroup_prod_eq_zero_of_odd`, `Weingarten.integral_compactSymplecticGroup_prod_eq_zero_of_odd`: pairing indicators, compact symplectic group, and odd-moment vanishing.

**Literature-linked results**

- *theorem, exact match* — Double-coset invariance of pairCosetType, cardinalities |B_d| = 2^d d! and (2d - 1)!!, O(N)- and Sp(N)-invariance of Brauer pairing tensors, and Haar integral Gram identities. (27 declarations; Collins & Śniady 2006; Collins & Matsumoto 2009; Matsumoto 2013; Fulton & Harris 2004)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Collins & Matsumoto 2009](https://doi.org/10.1063/1.3251304), *On some properties of orthogonal Weingarten functions*; [Matsumoto 2013](https://doi.org/10.1142/s2010326313500019), *Weingarten calculus for matrix ensembles associated with compact symmetric spaces*


### Jucys--Murphy Complete Homogeneous Expansion, Cycle-Type Invariance, and Walk Convergence

`PaperLib.RepresentationTheory.Weingarten.SeriesInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/SeriesInvariance.lean) · 30 public theorems · 5 definitions · 609 lines

Flags: 1 formalization caveat

This module establishes the algebraic bridge from Jucys--Murphy elements in the symmetric group algebra to Stanley--Biane monotone transposition walks on $\Gamma_d$, proving conjugation and cycle-type invariance as well as analytic convergence of the monotone-walk generating series:

1. **Jucys--Murphy commutativity, Coxeter braiding, and symmetric centrality**: pairwise commutativity of `Equiv.Perm.jucysMurphy`, explicit left-to-right Coxeter generator braiding identity $s_k J_k = J_{k+1} s_k - 1$ complementing `TauCeti.swap_mul_jucysMurphy_succ`, and centrality of symmetric-polynomial evaluations `TauCeti.jucysMurphyEval_mem_center`.
2. **Complete homogeneous Jucys--Murphy expansion and partition-indexed series**: $\mathrm{ev}_J(h_r) = \sum_{\sigma \in S_d} m^r(\mathrm{id}, \sigma)\, \sigma \in Z(R[S_d])$, conjugation and partition invariance descending to `Nat.Partition.monotoneWalkCount`, `Nat.Partition.monotoneWalkPowerSeries`, and `Nat.Partition.monotoneWalkSeries`, total walk count $\sum_{\sigma \in S_d} m^r(\mathrm{id}, \sigma) = h_r(0, \dots, d - 1)$, and absolute convergence on $|x|(d - 1) < 1$ bounded by $\prod_{k=0}^{d-1} (1 - k|x|)^{-1}$.
3. **Concrete $S_3$ conjugacy invariance and non-centrality**: evaluations $m^3(\mathrm{id}, \tau) = 5$ for all three transpositions $\tau \in \mathcal{T}_3$, total $\sum_{\sigma \in S_3} m^3(\mathrm{id}, \sigma) = 15$, and $J_1^3 \notin Z(\mathbb{Z}[S_3])$.

**Main declarations**

- `Equiv.Perm.swap_mul_jucysMurphy_cast`: companion Coxeter braiding $s_k J_k = J_{k+1} s_k - 1$.
- `Equiv.Perm.jucysMurphyEval_hsymm`, `Equiv.Perm.jucysMurphyEval_hsymm_mem_center`: complete homogeneous Jucys--Murphy expansion and group-algebra centrality.
- `Equiv.Perm.monotoneWalkCount_one_conj`, `Equiv.Perm.monotoneWalkCount_eq_of_partition_eq`, `Equiv.Perm.sum_monotoneWalkCount_one`: conjugation invariance, cycle-type invariance, and total monotone walk count $h_r(0, \dots, d - 1)$.
- `Nat.Partition.exists_perm_partition_eq`, `Nat.Partition.monotoneWalkCount`, `Nat.Partition.monotoneWalkPowerSeries`, `Nat.Partition.monotoneWalkSeries`: partition-indexed monotone walk counts and generating series with `@[simp, grind =]` bridges.
- `Nat.Partition.summable_monotoneWalkCount_mul_abs_pow`, `Nat.Partition.tsum_monotoneWalkCount_mul_abs_pow_le`, `Nat.Partition.summable_monotoneWalkCount_mul_pow`, `Nat.Partition.summable_complex_monotoneWalkCount_mul_pow`: real and complex convergence bounds.
- `Equiv.Perm.monotoneWalkCount_three_swap_01`, `Equiv.Perm.monotoneWalkCount_three_swap_12`, `Equiv.Perm.monotoneWalkCount_three_swap_02`, `Equiv.Perm.sum_monotoneWalkCount_three_fin_three`, `Equiv.Perm.jucysMurphy_one_pow_three_notMem_center`: concrete $S_3$ evaluations.

**Literature-linked results**

- *theorem, exact match* — Coefficient extraction of monotone walk counts from h_r(J_1, ..., J_d) in Z(Q[S_d]), conjugation and cycle-type invariance of walk counts, and summability for |x| &lt; 1 / C(d, 2). (30 declarations; Matsumoto & Novak 2012; Novak 2010; Jucys 1974; Biane 1998)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Matsumoto & Novak 2012](https://doi.org/10.1093/imrn/rnr267), *Jucys–Murphy Elements and Unitary Matrix Integrals*; [Novak 2010](https://doi.org/10.4064/bc89-0-14), *Jucys-Murphy elements and the unitary Weingarten function*; [Jucys 1974](https://doi.org/10.1016/0034-4877(74)90019-6), *Symmetric polynomials and the center of the symmetric group ring*; [Biane 1998](https://doi.org/10.1006/aima.1998.1745), *Representations of Symmetric Groups and Free Probability*


### Weakly Monotone Transposition Walks and the Catalan Geodesic Formula

`PaperLib.RepresentationTheory.Weingarten.WeaklyMonotoneWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/WeaklyMonotoneWalk.lean) · 10 public theorems · 5 definitions · 916 lines

This module develops weakly monotone transposition walks in the symmetric group $\mathfrak{S}_d$ and proves the Catalan geodesic product formula:

- `Equiv.Perm.IsWeaklyMonotoneTranspositionList`: transposition lists $(i_1, j_1), \dots,$ $(i_r, j_r)$ with $i_m < j_m$ and weakly increasing second coordinates $j_1 \le \dots \le j_r$.
- `Equiv.Perm.weaklyMonotoneWalkCount`: the number $\vec{W}_k(\rho, \sigma)$ of weakly monotone transposition walks from $\rho$ to $\sigma$ of length $|\rho^{-1}\sigma| + 2k$.
- `Equiv.Perm.weaklyMonotoneWalkCount_zero_eq_prod_catalan`, `Equiv.Perm.weaklyMonotoneWalkCount_zero_eq_prod_choose_div`, and `Equiv.Perm.weaklyMonotoneWalkCount_zero_cast_eq_prod_inv_mul_choose`: the geodesic ($k = 0$) walk count equals $\prod_{c \in \mathrm{cycleType}(\rho^{-1}\sigma)} C_{c - 1} = \prod_{c \in \mathrm{cycleType}(\rho^{-1}\sigma)} \frac{1}{c}\binom{2c - 2}{c - 1}$.

**Main declarations**

- `Equiv.Perm.IsWeaklyMonotoneTranspositionList`, `Equiv.Perm.isWeaklyMonotoneTranspositionList_iff`, `Equiv.Perm.isStrictlyMonotoneTranspositionList_nil`, `Equiv.Perm.IsStrictlyMonotoneTranspositionList.isWeaklyMonotoneTranspositionList`.
- `Equiv.Perm.weaklyMonotoneWalkCount`, `Equiv.Perm.weaklyMonotoneWalkCount_def`, `Equiv.Perm.weaklyMonotoneWalkCount_eq_one_inv_mul`, `Equiv.Perm.weaklyMonotoneWalkCount_zero_one_one`.
- `Equiv.Perm.weaklyMonotoneWalkCount_zero_eq_prod_catalan`, `Equiv.Perm.weaklyMonotoneWalkCount_zero_eq_prod_choose_div`, `Equiv.Perm.weaklyMonotoneWalkCount_zero_cast_eq_prod_inv_mul_choose`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between weakly monotone transposition factorizations and Stanley--Biane monotone Cayley walks, conjugacy invariance, and Catalan product formula prod_i Cat(alpha_i - 1) at excess k = 0. (10 declarations; Matsumoto & Novak 2012; Biane 1998; Goulden & Jackson 1997; Stanley 2012)

**Sources**: Stanley 2012, *Enumerative Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Matsumoto & Novak 2012](https://doi.org/10.1093/imrn/rnr267), *Jucys–Murphy Elements and Unitary Matrix Integrals*; [Biane 1998](https://doi.org/10.1006/aima.1998.1745), *Representations of Symmetric Groups and Free Probability*; [Novak 2010](https://doi.org/10.4064/bc89-0-14), *Jucys-Murphy elements and the unitary Weingarten function*; [Goulden & Jackson 1997](https://doi.org/10.1090/s0002-9939-97-03880-x), *Transitive factorisations into transpositions and holomorphic mappings on the sphere*


### Orthogonal/Symplectic Weingarten Group-Algebra Inversion and Gram Invertibility

`PaperLib.RepresentationTheory.Weingarten.WeingartenHeckeInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/WeingartenHeckeInverse.lean) · 17 public theorems · 15 definitions · 750 lines

Flags: 2 formalization caveats

Group-algebra inverse characterization and operator-norm Gram invertibility for the orthogonal and symplectic Weingarten functions, continuing `PaperLib.RepresentationTheory.Weingarten.HeckeJucysMurphy`:

- **Group-algebra inverse elements**: `Weingarten.orthoWeingartenElem` and `Weingarten.sympWeingartenElem`, satisfying the Hecke convolution inverse identities `Weingarten.orthoCosetSumElem_mul_orthoWeingartenElem` and `Weingarten.sympCosetSumElem_mul_sympWeingartenElem`.
- **Operator-norm invertibility**: `Weingarten.isUnit_evenJucysMurphyProd_of_lt_norm`, `Weingarten.isUnit_orthoPairingGramMatrix_of_lt_norm`, `Weingarten.orthoWeingartenComplex_eq_coeff_inv_evenJucysMurphyProd_mul`, `Weingarten.isUnit_sympPairingGramMatrix_of_lt_norm`, `Weingarten.sympWeingartenComplex_eq_coeff_inv_evenJucysMurphyProd_mul`, `Weingarten.isUnit_orthoPairingGramMatrix_natCast`, and `Weingarten.isUnit_sympPairingGramMatrix_sub_half`.

**Main declarations**

- `Weingarten.orthoWeingartenElem`, `Weingarten.sympWeingartenElem`, `Weingarten.orthoCosetSumElem_mul_orthoWeingartenElem`, `Weingarten.sympCosetSumElem_mul_sympWeingartenElem`.
- `Weingarten.isUnit_evenJucysMurphyProd_of_lt_norm`, `Weingarten.isUnit_orthoPairingGramMatrix_of_lt_norm`, `Weingarten.orthoWeingartenComplex_eq_coeff_inv_evenJucysMurphyProd_mul`, `Weingarten.isUnit_sympPairingGramMatrix_of_lt_norm`, `Weingarten.sympWeingartenComplex_eq_coeff_inv_evenJucysMurphyProd_mul`, `Weingarten.isUnit_orthoPairingGramMatrix_natCast`, `Weingarten.isUnit_sympPairingGramMatrix_sub_half`.

**Literature-linked results**

- *theorem, exact match* — Hecke-subalgebra inverse equations orthoCosetSumElem * orthoWeingartenElem = P_H (and signed symplectic analogue) and unconditional Gram invertibility for |z| > (2d - 1)!! - 1. (17 declarations; Collins & Śniady 2006; Collins & Matsumoto 2009; Matsumoto 2013)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*; [Collins & Matsumoto 2009](https://doi.org/10.1063/1.3251304), *On some properties of orthogonal Weingarten functions*; [Matsumoto 2013](https://doi.org/10.1142/s2010326313500019), *Weingarten calculus for matrix ensembles associated with compact symmetric spaces*


### Orthogonal Weingarten Monotone-Walk $1/N$ Series

`PaperLib.RepresentationTheory.Weingarten.WeingartenSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Weingarten/WeingartenSeries.lean) · 6 public theorems · 10 definitions · 1,138 lines

Convergent monotone-walk $1/N$ series expansion for the orthogonal Weingarten function and double-coset invariance of walk counts, continuing `PaperLib.RepresentationTheory.Weingarten.WeingartenHeckeInverse`:

- **Even monotone walks and lower bound**: `Weingarten.sub_cosetComponentCount_prod_swap_mul_le`, `Weingarten.IsEvenMonotoneWalk`, `Weingarten.orthoMonotoneWalkCount`.
- **Convergent $1/N$ expansion and double-coset invariance**: `Weingarten.hasSum_orthoWeingartenComplex_natCast`, `Weingarten.hasSum_re_orthoWeingartenComplex_natCast`, and `Weingarten.orthoMonotoneWalkCount_eq_of_pairCosetType_eq`.

**Main declarations**

- `Weingarten.sub_cosetComponentCount_prod_swap_mul_le`, `Weingarten.IsEvenMonotoneWalk`, `Weingarten.isEvenMonotoneWalk_iff`, `Weingarten.orthoMonotoneWalkCount`, `Weingarten.orthoMonotoneWalkCount_def`.
- `Weingarten.orthoMonotoneWalkCount_eq_of_pairCosetType_eq`, `Weingarten.hasSum_orthoWeingartenComplex_natCast`, `Weingarten.hasSum_re_orthoWeingartenComplex_natCast`.

**Literature-linked results**

- *theorem, exact match* — Step bound on hyperoctahedral coset component counts, double-coset invariance of orthoMonotoneWalkCount, and convergent signed 1/N series expansion of orthoWeingartenComplex for N > d(d - 1). (6 declarations; Collins & Matsumoto 2009; Matsumoto 2013; Collins & Śniady 2006)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Collins & Matsumoto 2009](https://doi.org/10.1063/1.3251304), *On some properties of orthogonal Weingarten functions*; [Matsumoto 2013](https://doi.org/10.1142/s2010326313500019), *Weingarten calculus for matrix ensembles associated with compact symmetric spaces*; [Matsumoto & Novak 2012](https://doi.org/10.1093/imrn/rnr267), *Jucys–Murphy Elements and Unitary Matrix Integrals*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with Respect to the Haar Measure on Unitary, Orthogonal and Symplectic Group*


