# Vector

Area `PaperLib.Data.Vector` of DeepMind's PaperLib: 5 modules, 419 public theorems, 133 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ApplicativeZipTranspose/ApplicativeTransposeScan` | 84 | Length-Indexed Vector Applicative, Transpose, Scan, and Rotation Laws |
| `FullTreeBlockCodingInterop/TreeBlockCoding` | 69 | Full-Tree Subtree, Block-Coding, and Rooted-Tree Automorphism Bridge |
| `MultiIndexTaylorJetInterop/TaylorJetBridge` | 67 | Interoperability Bridge: Graded Multi-Index Taylor Basis Vectors, Truncation, and Boustrophedon |
| `PrefixFenwickToeplitz/BlellochFenwickCirculant` | 98 | Vector Prefix Scans, Blelloch Tree Scan, Fenwick Trees, and Circulant Algebra |
| `SortingNetworkZeroOne/BitonicSortingNetwork` | 101 | Sorting Networks, Knuth's 0-1 Principle, and Batcher's Mergesort Networks |

### Length-Indexed Vector Applicative, Transpose, Scan, and Rotation Laws

`PaperLib.Data.Vector.ApplicativeZipTranspose.ApplicativeTransposeScan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Vector/ApplicativeZipTranspose/ApplicativeTransposeScan.lean) · 84 public theorems · 15 definitions · 930 lines

Naperian / representable applicative-functor algebra, rectangular `m × n` matrix transposition as an applicative sequence, associative prefix scans (`vecScanl`, `vecScanr`) with reversal duality, Blelloch and binary-tree parallel scan equivalence, and circular rotation group actions on fixed-length `Vector α n` arrays under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Vector.vecPure`, `PaperLib.Data.Vector.vecSeq`, `PaperLib.Data.Vector.vecZipWith`, `PaperLib.Data.Vector.vecRepEquiv`: Naperian applicative operations and the representable equivalence `Vector α n ≃ (Fin n → α)`.
- `PaperLib.Data.Vector.vecTranspose`, `PaperLib.Data.Vector.vecSequence`, `PaperLib.Data.Vector.vecTransposeEquiv`: coordinatewise and applicative-sequence matrix transposition on `Vector (Vector α n) m`.
- `PaperLib.Data.Vector.vecScanl`, `PaperLib.Data.Vector.vecScanr`, `PaperLib.Data.Vector.vecTreeScan`, `PaperLib.Data.Vector.vecTreeSum`: sequential left/right prefix scans and divide-and-conquer binary-tree parallel prefix scans.
- `PaperLib.Data.Vector.vecRotateLeft`, `PaperLib.Data.Vector.vecRotateRight`, `PaperLib.Data.Vector.vecRotateEquiv`: circular integer rotation actions on `Vector α n`.

**Main results**

- `PaperLib.Data.Vector.vecSeq_pure_id`, `PaperLib.Data.Vector.vecSeq_comp`, `PaperLib.Data.Vector.vecSeq_pure_pure`, `PaperLib.Data.Vector.vecSeq_pure_right`, `PaperLib.Data.Vector.vector_applicativeZip_idiomLaws_simp`: applicative idiom laws and zip decomposition.
- `PaperLib.Data.Vector.vecSequence_eq_vecTranspose`, `PaperLib.Data.Vector.vecTranspose_transpose`, `PaperLib.Data.Vector.vecTranspose_zipWith`, `PaperLib.Data.Vector.vector_matrixTranspose_involutive_zipWith`: agreement of applicative sequencing with matrix transposition, involution, and `vecZipWith`-naturality.
- `PaperLib.Data.Vector.vecScanr_eq_reverse_scanl_reverse`, `PaperLib.Data.Vector.vecScanl_mul_eq_partialProd` (`vecScanl_add_eq_partialSum`), `PaperLib.Data.Vector.vecScanl_mul_eq_prod` (`vecScanl_add_eq_sum`), `PaperLib.Data.Vector.vecScanl_mul_append_eq`, `PaperLib.Data.Vector.vecScanl_eq_blellochScan`, `PaperLib.Data.Vector.vecTreeScan_eq_vecScanl`: scan reversal duality, monoid prefix products, split-append homomorphism, and equivalence with Blelloch and binary-tree parallel scans.
- `PaperLib.Data.Vector.vecRotateLeft_add`, `PaperLib.Data.Vector.vecRotateLeft_period`, `PaperLib.Data.Vector.vecRotateLeft_zipWith`, `PaperLib.Data.Vector.vecTranspose_rotateLeft_rows`, `PaperLib.Data.Vector.vecTranspose_rotateLeft_cols`: circular rotation group action, periodicity, applicative equivariance, and transpose equivariance.

**Literature-linked results**

- *theorem, close match* — Rectangular m × n matrix transposition realized as applicative sequencing (McBride--Paterson / Gibbons--Oliveira), together with involutivity and zipWith compatibility. (7 declarations; Gibbons & Oliveira 2009)

**Sources**: [Gibbons & Oliveira 2009](https://doi.org/10.1017/s0956796809007291), *The essence of the Iterator pattern*; [Eğecioğlu & Koç 1992](https://doi.org/10.1016/0898-1221(92)90009-7), *Parallel prefix computation with few processors*; Knuth 1997, *The Art of Computer Programming. Vol. 1: Fundamental Algorithms*


### Full-Tree Subtree, Block-Coding, and Rooted-Tree Automorphism Bridge

`PaperLib.Data.Vector.FullTreeBlockCodingInterop.TreeBlockCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Vector/FullTreeBlockCodingInterop/TreeBlockCoding.lean) · 69 public theorems · 15 definitions · 1,153 lines

This module bridges infinite full trees (`Data.FullTree`, `Data.Branch`) with prefix-block coding and rooted-tree automorphisms (`TreeAut`, `TreeAut.blockEncodeWord`, `TreeAut.blockEncodeInf`, `TreeAut.blockEncodeIntertwineSubgroup`) under standard Lean axioms:

1. **Branch, prefix, and prepend compatibility**: Identifies `Data.Branch.prefix` with `TreeAut.wordPrefix` and `Data.Branch.prepend` with `TreeAut.prependWord`, proves intertwining of `Data.Branch.prepend` with `TreeAut.blockEncodeInf`/`TreeAut.blockDecodeInf`, and establishes exact prefix formulas at multiples `m * (k + 1)` and offsets `m * (k + 1) + r` (`r < k + 1`).
2. **Euclidean word decomposition and full-tree coarsening**: Defines the finite carrier `PaperLib.Data.TreeAutSiloInterop.ShortWord`, constructs `PaperLib.Data.TreeAutSiloInterop.blockWordDecompEquiv`, defines `PaperLib.Data.TreeAutSiloInterop.blockPullbackTree`, `blockLiftTree`, and `blockCoarsenEquiv`, proves subtree equivariance (`fullTree_subtree_blockEncodeWord_simp`, `blockCoarsenEquiv_subtree`, `blockEncodeEquiv_liftsTo_fullTreeIso`), proves bidirectional regularity preservation (`blockCoarsenEquiv_isRegular_iff`), and builds canonical `(k + 1)`-step coarsening `levelCoarsenBlockEquiv` and `levelCoarsenFullTreeEquiv`.
3. **Büchi acceptance and `infOften` preservation**: Defines `PaperLib.Data.TreeAutSiloInterop.BuchiAccepted`, proves `PaperLib.Data.TreeAutSiloInterop.fullTree_infOften_blockCoding_iff`, and derives exact preservation for `blockLiftTree` and `blockCoarsenEquiv` and inclusion for `blockPullbackTree`.
4. **Rooted-tree automorphism action and intertwining**: Defines the left action `PaperLib.Data.TreeAutSiloInterop.treeAutActFullTree`, proves group-action laws, subtree equivariance, `infOften` and `BuchiAccepted` invariance, and intertwining along `TreeAut.blockEncodeIntertwineSubgroup`.
5. **Concrete binary-to-quaternary block bijection and internal witness**: Defines `PaperLib.Data.TreeAutSiloInterop.quaternaryToBinaryBlockEquiv` explicitly and internally verifies regularity, round-trip, subtree equivariance, Büchi acceptance separation, pullback strictness, and `ShortWord 2 1` non-triviality.

**Public declarations** (extracted from source; the module docstring lists none)

`branch_prefix_eq_wordPrefix`, `branch_prepend_eq_prependWord`, `getElem_blockEncodeWord`, `getElem_blockEncodeWord_mul_add`, `blockEncodeInf_prepend`, `blockDecodeInf_prepend_blockEncodeWord`, `branch_prefix_blockEncodeInf_mul`, `branch_prefix_blockEncodeInf_add_lt`, `ShortWord`, `ShortWord.val_mk`, `ShortWord.mk_eta`, `shortWordNil`, `shortWordNil_def`, `shortWordNil_val`, `shortWordTake`, `shortWordTake_def`, `shortWordTake_val`, `shortWordTake_zero`, `shortWordEquivSigma`, `shortWordEquivSigma_apply`, `shortWordEquivSigma_symm_apply`, `blockWordDecompEquiv`, `blockWordDecompEquiv_apply`, `blockWordDecompEquiv_symm_apply_blockEncodeWord_append`, `blockWordDecompEquiv_symm_apply_blockEncodeWord`, `blockWordDecompEquiv_symm_fst_length`, `blockWordDecompEquiv_symm_snd_length`, `blockWordDecompEquiv_symm_blockEncodeWord_append_any`, `blockWordDecompEquiv_symm_prefix_blockEncodeInf`, `blockPullbackTree`, `blockPullbackTree_def`, `blockPullbackTree_apply`, `blockLiftTree`, `blockLiftTree_def`, `blockLiftTree_apply`, `blockLiftTree_apply_blockEncodeWord_append`, `blockPullbackTree_blockLiftTree`, `blockLiftTree_subtree`, `blockCoarsenEquiv`, `blockCoarsenEquiv_apply` …

**Sources**: [Rabin 1969](https://doi.org/10.1090/s0002-9947-1969-0246760-1), *Decidability of second-order theories and automata on infinite trees*; [Thomas 1990](https://doi.org/10.1016/b978-0-444-88074-1.50009-3), *Automata on Infinite Objects*; [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*


### Interoperability Bridge: Graded Multi-Index Taylor Basis Vectors, Truncation, and Boustrophedon

`PaperLib.Data.Vector.MultiIndexTaylorJetInterop.TaylorJetBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Vector/MultiIndexTaylorJetInterop/TaylorJetBridge.lean) · 67 public theorems · 14 definitions · 1,161 lines

Jets

**Main results**

- **Homogeneous scaling and normalized factorial multiplication**: `PaperLib.Data.MultiIndexTaylorSiloInterop.taylorBasis_homogeneousScaling_simp` expresses `MultiIndex.taylorBasis p (t • ν)` via the diagonal degree-scaling linear map `PaperLib.Data.MultiIndexTaylorSiloInterop.degreeScalingOp` (with exact-degree slice scaling `gradedTaylorSlice d k (t • ν) = (t ^ k) • gradedTaylorSlice d k ν`), and `PaperLib.Data.MultiIndexTaylorSiloInterop.taylorBasis_mul_binomMultiIndex_simp` proves the binomial factorial multiplication identity $e_\alpha(\nu) e_\beta(\nu) = \binom{\alpha+\beta}{\alpha} e_{\alpha+\beta}(\nu)$.
- **Graded exact-degree and bounded-degree Taylor `Vector` / `EuclideanSpace` layouts**: Constructs `PaperLib.Data.MultiIndexTaylorSiloInterop.gradedTaylorSlice`, `PaperLib.Data.MultiIndexTaylorSiloInterop.gradedTaylorSliceVector`, `PaperLib.Data.MultiIndexTaylorSiloInterop.gradedColexTaylorJet`, and `PaperLib.Data.MultiIndexTaylorSiloInterop.gradedColexTaylorJetVector`, transferring $C^n$-smoothness, continuity, Borel measurability, $\ell_2$ norm bounds, and hockey-stick slice offsets.
- **Jet truncation projections and isometric transport**: Constructs the prefix jet truncation linear map `PaperLib.Data.MultiIndexTaylorSiloInterop.gradedTaylorJetTrunc` (and `Vector` truncation `PaperLib.Data.MultiIndexTaylorSiloInterop.gradedTaylorJetTruncVector`) and the isometric linear equivalence `PaperLib.Data.MultiIndexTaylorSiloInterop.taylorBasisToGradedEquiv` identifying `MultiIndex.taylorBasis p ν` with `gradedColexTaylorJet d p ν`.
- **Linear independence and `(n=2, d=2)` 6-element boustrophedon jet checks**: Proves `PaperLib.Data.MultiIndexTaylorSiloInterop.taylorBasis_degreeLe_linearIndependent` (and its graded/boustrophedon counterparts) via multivariate polynomial functional extensionality, and internally verifies (via private witnesses) the exact 6-element boustrophedon quadratic jet `[1, ν₁, ν₀, ν₀²/2, ν₀ ν₁, ν₁²/2]`, its linear independence, unit-sphere norm bound, truncation, and odd-shell parity/pointwise separation properties.
- All results in this module are proved under standard Lean axioms.

**Sources**: [H\"ormander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The analysis of linear partial differential operators. I: Distribution theory and Fourier analysis*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*; [Saunders 1989](https://doi.org/10.1017/cbo9780511526411), *The Geometry of Jet Bundles*; Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*


### Vector Prefix Scans, Blelloch Tree Scan, Fenwick Trees, and Circulant Algebra

`PaperLib.Data.Vector.PrefixFenwickToeplitz.BlellochFenwickCirculant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Vector/PrefixFenwickToeplitz/BlellochFenwickCirculant.lean) · 98 public theorems · 36 definitions · 1,415 lines

Flags: 1 formalization caveat

Certified algebraic algorithms on fixed-length `Vector α n` arrays under standard Lean axioms.

**Main declarations**

- **Index equivalence & scoped algebra**: `PaperLib.Vector.equivFin`, `PaperLib.Vector.ext_fin`, `PaperLib.Vector.vectorZero`, `PaperLib.Vector.vectorSingle`, and scoped group/module instances (`PaperLib.Vector.instAddVector`–`PaperLib.Vector.instModuleVector`).
- **Prefix scans**: `PaperLib.Vector.prefixScan` (`PaperLib.Vector.prefixSum`), `PaperLib.Vector.exclusiveScan` (`PaperLib.Vector.exclusiveSum`), concatenation on `u ++ v`, and `PaperLib.Vector.prefixScan_assoc_parallel`.
- **Blelloch parallel tree scan**: `PaperLib.Vector.blellochPad`, `PaperLib.Vector.blellochUpsweep`, `PaperLib.Vector.blellochClearRoot`, `PaperLib.Vector.blellochDownsweep`, `PaperLib.Vector.blellochScan` (`PaperLib.Vector.blellochSum`), `PaperLib.Vector.blellochScanDepth`, and `PaperLib.Vector.blellochScan_eq_exclusiveScan`.
- **Fenwick trees**: `PaperLib.Nat.fenwickLowestBit`, `PaperLib.Nat.fenwickNext`, `PaperLib.Nat.fenwickPrev`, `PaperLib.Nat.fenwickQuerySteps_le_log2`, `PaperLib.Nat.fenwickStepCount_le_log2`, `PaperLib.Vector.fenwickBuild`, `PaperLib.Vector.fenwickPrefixQuery`, `PaperLib.Vector.fenwickPointAdd`, `PaperLib.Vector.fenwickInverse`, `PaperLib.Vector.fenwickEquiv`, and `PaperLib.Vector.fenwickTree_pointUpdate_prefixSum_eq`.
- **Differences, circulant algebra, & witnesses**: `PaperLib.Vector.difference`, `PaperLib.Vector.differencePrefixEquiv`, `PaperLib.Vector.differencePrefixLinearEquiv`, `PaperLib.Vector.cyclicShift`, `PaperLib.Vector.circulantConv`, `PaperLib.Vector.circulantOne`, `PaperLib.Matrix.circulant_circulantConv`, `PaperLib.Vector.circulantConv_one_left`, `PaperLib.Vector.circulantConv_one_right`, and `Fin 4`/`Fin 8` witnesses.

**Literature-linked results**

- *theorem, close match* — Algebra of circulant matrices under matrix multiplication realized as cyclic convolution on Vector R n, with associativity, commutativity, identity, and cyclic-shift equivariance. (10 declarations; Gray 2006)

**Sources**: Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*; [Eğecioğlu & Koç 1992](https://doi.org/10.1016/0898-1221(92)90009-7), *Parallel prefix computation with few processors*; [Marchini & Vigna 2020](https://doi.org/10.1002/spe.2791), *Compact Fenwick trees for dynamic ranking and selection*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Gray 2006](https://doi.org/10.1561/0100000006), *Toeplitz and Circulant Matrices: A Review*; [Kra & Simanca 2012](https://doi.org/10.1090/noti804), *On Circulant Matrices*; Knuth 1997, *The Art of Computer Programming. Vol. 1: Fundamental Algorithms*


### Sorting Networks, Knuth's 0-1 Principle, and Batcher's Mergesort Networks

`PaperLib.Data.Vector.SortingNetworkZeroOne.BitonicSortingNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Vector/SortingNetworkZeroOne/BitonicSortingNetwork.lean) · 101 public theorems · 53 definitions · 1,399 lines

Comparator networks over `List.Vector`, Knuth's 0-1 principle, and Batcher's bitonic and odd-even mergesort networks on `2 ^ k` wires under standard Lean axioms (`Comparator`, `ComparatorLayer`, `ComparatorNetwork`, `IsBitonic`, `bitonicMerge`, `bitonicSort`, `oddEvenMerge`, `oddEvenSort`, plus 1-to-1 `.tex` sections `sec:bsn_{comparators,layers,zero_one, bitonic,oddeven,witnesses}`).

**Public declarations** (extracted from source; the module docstring lists none)

`Comparator`, `Comparator.Disjoint`, `Comparator.Disjoint.symm`, `Comparator.disjoint_comm`, `Comparator.lo_ne_hi`, `Comparator.hi_ne_lo`, `Comparator.eval`, `Comparator.eval_def`, `Comparator.get_eval_lo`, `Comparator.get_eval_hi`, `Comparator.get_eval_of_ne`, `Comparator.get_eval_eq_ite`, `Comparator.eval_eq_self_of_le`, `Comparator.eval_get_lo_le_hi`, `Comparator.eval_idempotent`, `Comparator.eval_map_monotone`, `Comparator.eval_comm_of_disjoint`, `Comparator.eval_perm`, `Comparator.mapFin`, `Comparator.mapFin_lo`, `Comparator.mapFin_hi`, `Comparator.Disjoint.mapFin`, `Comparator.disjoint_mapFin_of_disjoint_range`, `ComparatorLayer`, `ComparatorLayer.empty`, `ComparatorLayer.singleton`, `ComparatorLayer.size`, `ComparatorLayer.eval`, `ComparatorLayer.eval_def`, `ComparatorLayer.eval_empty`, `ComparatorLayer.eval_singleton`, `ComparatorLayer.get_eval_of_forall_ne`, `ComparatorLayer.get_eval_lo_of_mem`, `ComparatorLayer.get_eval_hi_of_mem`, `ComparatorLayer.eval_perm`, `ComparatorLayer.eval_map_monotone`, `ComparatorLayer.mapFin`, `ComparatorLayer.size_mapFin`, `ComparatorLayer.disjointMerge`, `ComparatorLayer.size_disjointMerge` …

**Literature-linked results**

- *theorem, exact match* — Knuth's 0-1 Principle: a comparator network sorts all inputs over every linear order iff it sorts all Boolean vectors. (2 declarations; Knuth 1973)
- *theorem, close match* — Batcher's bitonic merging and sorting networks on 2^k wires (K. E. Batcher, AFIPS SJCC 1968, pp. 307--314): half-cleaner layers, bitonic merge of depth k, and bitonic sort of depth k(k+1)/2. (11 declarations; Knuth 1973)
- *theorem, exact match* — Batcher's odd-even merge and mergesort networks on 2^k wires (K. E. Batcher, AFIPS SJCC 1968, pp. 307--314) achieving logarithmic merge depth and O(log² n) sorting depth. (9 declarations; Knuth 1973)

**Sources**: [Knuth 1973](https://zbmath.org/?q=an%3A0302.68010), *The Art of Computer Programming, Volume 3: Sorting and Searching*; [Perl 1989](https://doi.org/10.1016/0166-218x(89)90004-8), *Better understanding of Batcher's merging networks*; [Flajolet & Ramshaw 1980](https://doi.org/10.1137/0209014), *A Note on Gray Code and Odd-Even Merge*


