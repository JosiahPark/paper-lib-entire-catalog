# Lattice Density

Area `PaperLib.Dynamics.LatticeDensity` of DeepMind's PaperLib: 7 modules, 344 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BanachDensity` | 56 | Cube Windows and Multidimensional Upper Banach Density on `ℤ^N` |
| `BoxFolnerDensity` | 32 | Box Windows, Følner Equivalence of Upper Banach Density, and Hyperplane Criteria on `ℤ^D` |
| `FoelnerDensity` | 55 | Additive Følner Sequences and Følner Upper Banach Density |
| `FolnerCorrespondence` | 3 | Følner-Sequence Furstenberg Correspondence Principle on `ℤ^D` |
| `FolnerDensity` | 73 | Discrete Følner Sequences, Upper Følner Density, and Uniform Density |
| `IntervalBanachDensity` | 91 | One-Dimensional Interval Upper Banach Density and Fekete Convergence |
| `ShiftSpace` | 34 | Compact Dynamical Furstenberg Correspondence Principle on `ℤ^N` |

### Cube Windows and Multidimensional Upper Banach Density on `ℤ^N`

`PaperLib.Dynamics.LatticeDensity.BanachDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LatticeDensity/BanachDensity.lean) · 56 public theorems · 6 definitions · 698 lines

Symmetric cube windows $F_n = [-n, n]^N \subset \mathbb{Z}^N$, shifted cube-window densities, sequential upper densities, and the multidimensional upper Banach density $d^*(E)$ of arbitrary subsets $E \subseteq \mathbb{Z}^N$ without decidability assumptions in signatures: $$d^*(E) = \sup \left\{ \limsup_{n \to \infty} \frac{|E \cap (F_n + a_n)|}{|F_n|} \;\middle|\; (a_n)_{n \in \mathbb{N}} \text{ a sequence in } \mathbb{Z}^N \right\}.$$

**Main declarations**

- `Dynamics.cubeWindow`, `Dynamics.mem_cubeWindow_iff`, `Dynamics.zero_mem_cubeWindow`, `Dynamics.neg_mem_cubeWindow`, `Dynamics.card_cubeWindow`, `Dynamics.card_cubeWindow_pos`, `Dynamics.cubeWindow_nonempty`: symmetric cube windows $[-n, n]^N \subset \mathbb{Z}^N$.
- `Dynamics.cubeDensity`, `Dynamics.cubeDensity_def`, `Dynamics.cubeDensity_nonneg`, `Dynamics.cubeDensity_le_one`, `Dynamics.cubeDensity_mono`, `Dynamics.cubeDensity_empty`, `Dynamics.cubeDensity_univ`, `Dynamics.cubeDensity_vadd`, `Dynamics.cubeDensity_sub_singleton`, `Dynamics.cubeDensity_neg`: shifted cube densities.
- `Dynamics.seqUpperDensity`, `Dynamics.seqUpperDensity_def`, `Dynamics.seqUpperDensity_nonneg`, `Dynamics.seqUpperDensity_le_one`, `Dynamics.seqUpperDensity_mono`, `Dynamics.upperBanachDensityZN`, `Dynamics.upperBanachDensityZN_def`, `Dynamics.upperBanachDensityZN_nonneg`, `Dynamics.upperBanachDensityZN_le_one`, `Dynamics.upperBanachDensityZN_mono`, `Dynamics.upperBanachDensityZN_le_iff`, `Dynamics.upperBanachDensityZN_empty`, `Dynamics.upperBanachDensityZN_univ`, `Dynamics.upperBanachDensityZN_vadd`, `Dynamics.upperBanachDensityZN_sub_singleton`, `Dynamics.upperBanachDensityZN_neg`, `Dynamics.limsup_cubeDensity_zero_le_upperBanachDensityZN`, `Dynamics.nonempty_of_upperBanachDensityZN_pos`, `Dynamics.upperBanachDensityZN_eq_zero_of_finite`: sequential upper density and upper Banach density on $\mathbb{Z}^N$.
- `Dynamics.piSet`, `Dynamics.mem_piSet_iff`, `Dynamics.upperBanachDensityZN_piSet_ge`, `Dynamics.upperBanachDensityZN_piSet_pos`: Cartesian power sets $E_0^N \subseteq \mathbb{Z}^N$ and the product density lower bound $d^*(E_0)^N \le d^*(E_0^N)$.
- `Dynamics.evenCoordSet`, `Dynamics.mem_evenCoordSet_iff`, `Dynamics.upperBanachDensityZN_singleton_zero`, `Dynamics.upperBanachDensityZN_evenCoordSet_pos`, `Dynamics.upperBanachDensityZN_evenCoordSet_lt_one`, `Dynamics.exists_upperBanachDensityZN_eq_one`, `Dynamics.exists_upperBanachDensityZN_eq_zero`, `Dynamics.exists_upperBanachDensityZN_between`: extremal and intermediate `[Nontrivial]` separation witnesses.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Furstenberg 1977](https://doi.org/10.1007/bf02813304), *Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions*; [Bergelson 2003](https://doi.org/10.1017/cbo9780511546716.004), *Minimal idempotents and ergodic Ramsey theory*; [Jin 2001](https://doi.org/10.1006/jnth.2001.2671), *Nonstandard Methods for Upper Banach Density Problems*


### Box Windows, Følner Equivalence of Upper Banach Density, and Hyperplane Criteria on `ℤ^D`

`PaperLib.Dynamics.LatticeDensity.BoxFolnerDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LatticeDensity/BoxFolnerDensity.lean) · 32 public theorems · 1 definitions · 732 lines

Equivalence on $\mathbb{Z}^D$ (`Fin D → ℤ`) between symmetric cube upper Banach density `Dynamics.upperBanachDensityZN`, arbitrary-box Følner upper Banach density (`Dynamics.boxWindow`), and the supremum of `Dynamics.upperFolnerDensity` over all discrete Følner sequences, together with finite subadditivity, affine hyperplane zero-density criteria, and the exact uniform/Banach density $2^{-D}$ of $(2\mathbb{Z})^D$.

**Main declarations**

- `Dynamics.isFolnerSeq_cubeWindow`, `Dynamics.isFolnerSeq_cubeWindow_add`, `Dynamics.upperFolnerDensity_cubeWindow_add`.
- `Dynamics.boxWindow`, `Dynamics.isFolnerSeq_box`, `Dynamics.exists_shift_isFolnerSeq_box`.
- `Dynamics.upperFolnerDensity_le_upperBanachDensityZN`, `Dynamics.upperFolnerDensity_box_le_upperBanachDensityZN`, `Dynamics.upperBanachDensityZN_eq_sSup_folner`, `Dynamics.upperBanachDensityZN_eq_sSup_box_nonempty`, `Dynamics.upperBanachDensityZN_eq_sSup_box`.
- `Dynamics.HasUniformDensity.upperBanachDensityZN_eq`, `Dynamics.hasUniformDensity_zero_iff_upperBanachDensityZN_eq_zero`, `Dynamics.hasUniformDensity_one_iff_upperBanachDensityZN_compl_eq_zero`.
- `Dynamics.upperBanachDensityZN_union_le`, `Dynamics.upperBanachDensityZN_hyperplane_eq_zero`, `Dynamics.upperBanachDensityZN_ker_dot_eq_zero`, `Dynamics.hasUniformDensity_ker_dot`, `Dynamics.hasUniformDensity_compl_ker_dot`, `Dynamics.hasUniformDensity_evenCoordSet`, `Dynamics.upperBanachDensityZN_evenCoordSet_eq`.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Følner 1955](https://doi.org/10.7146/math.scand.a-10442), *On groups with full Banach mean value*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*; [Lindenstrauss 2001](https://doi.org/10.1007/s002220100162), *Pointwise theorems for amenable groups*


### Additive Følner Sequences and Følner Upper Banach Density

`PaperLib.Dynamics.LatticeDensity.FoelnerDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LatticeDensity/FoelnerDensity.lean) · 55 public theorems · 4 definitions · 935 lines

Flags: 1 formalization caveat

Additive Følner sequences $(F_n)_{n \in \mathbb{N}}$ of nonempty finite subsets in an additive group $\Lambda$, Følner densities $\delta(E; F) = |E \cap F| / |F|$, upper densities along a sequence $\overline{d}_F(E) = \limsup_{n \to \infty} \delta(E; F_n)$, and Følner upper Banach density $$d_{\mathrm{F}}^*(E) = \sup \bigl\{ \overline{d}_F(E) \;\big|\; F : \mathbb{N} \to \mathcal{P}_{\mathrm{fin}}(\Lambda) \text{ Følner} \bigr\}$$ for arbitrary subsets $E \subseteq \Lambda$ without decidability assumptions in public density signatures.

**Main declarations**

- `Dynamics.IsAddFoelnerSeq`, `Dynamics.isAddFoelnerSeq_def`, `Dynamics.isAddFoelnerSeq_iff`, `Dynamics.IsAddFoelnerSeq.nonempty`, `Dynamics.IsAddFoelnerSeq.tendsto_symmDiff_ncard`, `Dynamics.isAddFoelnerSeq_iff_card_symmDiff`, `Dynamics.isAddFoelnerSeq_iff_isAddFoelner_count`, `Dynamics.IsAddFoelnerSeq.isAddFoelner_count`, `Dynamics.IsAddFoelnerSeq.map_addEquiv`, `Dynamics.isAddFoelnerSeq_map_addEquiv_iff`, `Dynamics.IsAddFoelnerSeq.vadd`, `Dynamics.isAddFoelnerSeq_cubeWindow`, `Dynamics.isAddFoelnerSeq_vadd_cubeWindow`: additive Følner sequences, counting-measure bridge to Mathlib `IsAddFoelner`, isomorphism and translation invariance, and symmetric cube-window witnesses.
- `Dynamics.folnerDensity`, `Dynamics.folnerDensity_def`, `Dynamics.folnerDensity_nonneg`, `Dynamics.folnerDensity_le_one`, `Dynamics.folnerDensity_mono`, `Dynamics.folnerDensity_empty`, `Dynamics.folnerDensity_univ`, `Dynamics.folnerDensity_vadd`, `Dynamics.folnerDensity_sub_singleton`, `Dynamics.folnerDensity_map_addEquiv`, `Dynamics.folnerDensity_vadd_cubeWindow_eq_cubeDensity`: finite-window Følner densities.
- `Dynamics.folnerUpperDensity`, `Dynamics.folnerUpperDensity_def`, `Dynamics.isBoundedUnder_folnerDensity`, `Dynamics.isCoboundedUnder_folnerDensity`, `Dynamics.folnerUpperDensity_nonneg`, `Dynamics.folnerUpperDensity_le_one`, `Dynamics.folnerUpperDensity_mono`, `Dynamics.folnerUpperDensity_empty`, `Dynamics.folnerUpperDensity_univ`, `Dynamics.folnerUpperDensity_vadd`, `Dynamics.folnerUpperDensity_sub_singleton`, `Dynamics.folnerUpperDensity_map_addEquiv`, `Dynamics.folnerUpperDensity_vadd_cubeWindow_eq_seqUpperDensity`: upper density along a sequence of finite windows.
- `Dynamics.folnerUpperBanachDensity`, `Dynamics.folnerUpperBanachDensity_def`, `Dynamics.bddAbove_folnerUpperDensity_set`, `Dynamics.folnerUpperBanachDensity_nonneg`, `Dynamics.folnerUpperBanachDensity_le_one`, `Dynamics.folnerUpperBanachDensity_mono`, `Dynamics.folnerUpperBanachDensity_empty`, `Dynamics.folnerUpperDensity_le_folnerUpperBanachDensity`, `Dynamics.folnerUpperBanachDensity_le_iff`, `Dynamics.folnerUpperBanachDensity_univ_of_exists_isAddFoelnerSeq`, `Dynamics.folnerUpperBanachDensity_vadd`, `Dynamics.folnerUpperBanachDensity_sub_singleton`, `Dynamics.folnerUpperBanachDensity_map_addEquiv`, `Dynamics.folnerUpperBanachDensity_preimage_addEquiv`, `Dynamics.nonempty_of_folnerUpperBanachDensity_pos`: Følner upper Banach density on additive groups.
- `Dynamics.folnerUpperBanachDensity_eq_upperBanachDensityZN`, `Dynamics.exists_isAddFoelnerSeq_of_free_finite`, `Dynamics.folnerUpperBanachDensity_univ_of_free_finite`: equivalence with cube-window upper Banach density on $\mathbb{Z}^r$ and existence on finitely generated free abelian groups.
- `Dynamics.not_isAddFoelnerSeq_singleton_zero`, `Dynamics.folnerUpperBanachDensity_singleton_zero`, `Dynamics.folnerUpperBanachDensity_evenCoordSet_pos_and_lt_one`, `Dynamics.exists_folner_separation_witnesses_fin2`: `[Nontrivial]` positive, negative, extremal, and intermediate separation witnesses.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Følner 1955](https://doi.org/10.7146/math.scand.a-10442), *On groups with full Banach mean value*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*; [Lindenstrauss 2001](https://doi.org/10.1007/s002220100162), *Pointwise theorems for amenable groups*


### Følner-Sequence Furstenberg Correspondence Principle on `ℤ^D`

`PaperLib.Dynamics.LatticeDensity.FolnerCorrespondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LatticeDensity/FolnerCorrespondence.lean) · 3 public theorems · 5 definitions · 440 lines

Følner-sequence Furstenberg correspondence principle for continuous $\mathbb{Z}^D$-actions on compact second-countable Hausdorff spaces and for arbitrary subsets $E \subseteq \mathbb{Z}^D$ via the binary shift-space orbit closure `Dynamics.orbitClosure`, extending `PaperLib.Dynamics.LatticeDensity.FolnerDensity` and `PaperLib.Dynamics.LatticeDensity.ShiftSpace`.

**Main declarations**

- `Dynamics.exists_vaddInvariant_measure_eq_upperFolnerDensity`: given an open set $U \subseteq X$ with zero invariant boundary mass ($\nu(\overline{U}) = \nu(U)$), a basepoint $x_0 \in X$, and a discrete Følner sequence $\Phi$, constructs a $\mathbb{Z}^D$-invariant Borel probability measure $\nu$ satisfying $\overline{d}_{(\Phi_N)}(U_{x_0}) = \nu(U)$ and $\nu(W) \le \overline{d}_{(\Phi_N)}(W_{x_0})$ for all open $W \subseteq X$.
- `Dynamics.folner_furstenberg_correspondence_ZN`: Følner-sequence Furstenberg correspondence principle on `orbitClosure E` for any $E \subseteq \mathbb{Z}^D$.
- `Dynamics.exists_folner_furstenberg_witness_evenCoordSet`: nontrivial witness on $(2\mathbb{Z})^D$ with intermediate measure $2^{-D} \in (0, 1)$ for $D \ge 1$.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Furstenberg 1977](https://doi.org/10.1007/bf02813304), *Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions*; [Bergelson 2003](https://doi.org/10.1017/cbo9780511546716.004), *Minimal idempotents and ergodic Ramsey theory*; [Lindenstrauss 2001](https://doi.org/10.1007/s002220100162), *Pointwise theorems for amenable groups*


### Discrete Følner Sequences, Upper Følner Density, and Uniform Density

`PaperLib.Dynamics.LatticeDensity.FolnerDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LatticeDensity/FolnerDensity.lean) · 73 public theorems · 4 definitions · 833 lines

Flags: 1 formalization caveat

Discrete Følner sequences `Dynamics.IsFolnerSeq` on `[AddCommGroup G]`, upper Følner density $\overline{d}_{(\Phi_N)}(E)$, uniform density $d_U(E)$ (`Dynamics.HasUniformDensity`, `Dynamics.uniformDensity`), and existence of discrete Følner sequences on every countable additive abelian group via `TauCeti.Amenable.hasFoelnerSets`.

**Main declarations**

- `Dynamics.IsFolnerSeq`, `Dynamics.isFolnerSeq_iff_ncard`, `Dynamics.isFolnerSeq_def`, `Dynamics.isFolnerSeq_iff_inter`, `Dynamics.isFolnerSeq_iff_add`, `Dynamics.isFolnerSeq_iff_inter_add`, `Dynamics.IsFolnerSeq.image_add`, `Dynamics.IsFolnerSeq.isAddFoelner`, `Dynamics.exists_isFolnerSeq_of_countable`, `Dynamics.not_isFolnerSeq_singleton_int`.
- `Dynamics.upperFolnerDensity`, `Dynamics.upperFolnerDensity_nonneg`, `Dynamics.upperFolnerDensity_le_one`, `Dynamics.upperFolnerDensity_mono`, `Dynamics.upperFolnerDensity_union_le`, `Dynamics.upperFolnerDensity_comp_le`, `Dynamics.upperFolnerDensity_shift_eq`, `Dynamics.IsFolnerSeq.upperFolnerDensity_vadd`, `Dynamics.IsFolnerSeq.upperFolnerDensity_sub_singleton`.
- `Dynamics.HasUniformDensity`, `Dynamics.uniformDensity`, `Dynamics.HasUniformDensity.upperFolnerDensity_biInter_ge`, `Dynamics.HasUniformDensity.iInter_sub_singleton_eq_one`.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Følner 1955](https://doi.org/10.7146/math.scand.a-10442), *On groups with full Banach mean value*; [Grekos, Toma & Tomanová 2010](https://doi.org/10.5802/ambp.280), *A note on uniform or Banach density*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*


### One-Dimensional Interval Upper Banach Density and Fekete Convergence

`PaperLib.Dynamics.LatticeDensity.IntervalBanachDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LatticeDensity/IntervalBanachDensity.lean) · 91 public theorems · 7 definitions · 1,276 lines

One-dimensional interval upper Banach density on `ℕ` (`Dynamics.upperBanachDensityNat`) and on `ℤ` (`Dynamics.upperBanachDensityInt`) via Fekete subadditivity of maximal half-open interval counts, together with exact bridges to upper natural density (`Dynamics.upperNaturalDensity`) and multidimensional symmetric cube-window upper Banach density (`Dynamics.upperBanachDensityZN`) in dimension $1$, zero-density criteria for sequences with superlinear gaps and polynomials in `Polynomial ℕ` of degree at least $2$, and concrete separation witnesses.

**Main declarations**

- `Dynamics.natIntervalCount`, `Dynamics.natIntervalCount_def`, `Dynamics.natIntervalCount_zero`, `Dynamics.natIntervalCount_le`, `Dynamics.natIntervalCount_mono`, `Dynamics.natIntervalCount_eq_ncard`, `Dynamics.natIntervalCount_add`: decidability-free half-open interval counts $|S \cap [k, k + n)|$ on $\mathbb{N}$.
- `Dynamics.maxNatIntervalCount`, `Dynamics.posMaxNatIntervalCount`, `Dynamics.bddAbove_range_natIntervalCount`, `Dynamics.natIntervalCount_le_maxNatIntervalCount`, `Dynamics.maxNatIntervalCount_zero`, `Dynamics.maxNatIntervalCount_le`, `Dynamics.exists_natIntervalCount_eq_maxNatIntervalCount`, `Dynamics.maxNatIntervalCount_add_le`, `Dynamics.subadditive_maxNatIntervalCount`, `Dynamics.posMaxNatIntervalCount_le_maxNatIntervalCount`, `Dynamics.maxNatIntervalCount_le_posMaxNatIntervalCount_add_one`: maximal interval counts, discrete attainment, and Fekete subadditivity on $\mathbb{N}$.
- `Dynamics.upperBanachDensityNat`, `Dynamics.upperBanachDensityNat_def`, `Dynamics.upperBanachDensityNat_le_div`, `Dynamics.tendsto_maxNatIntervalCount_div`, `Dynamics.tendsto_posMaxNatIntervalCount_div`, `Dynamics.upperBanachDensityNat_nonneg`, `Dynamics.upperBanachDensityNat_le_one`, `Dynamics.upperBanachDensityNat_mono`, `Dynamics.upperBanachDensityNat_empty`, `Dynamics.upperBanachDensityNat_univ`, `Dynamics.upperBanachDensityNat_of_finite`, `Dynamics.upperBanachDensityNat_union_le`, `Dynamics.upperNaturalDensity_le_upperBanachDensityNat`, `Dynamics.upperBanachDensityNat_eq_zero_iff`, `Dynamics.exists_natIntervalCount_ge_mul_upperBanachDensityNat`: 1D upper Banach density on $\mathbb{N}$, Fekete limit convergence, comparison with $\overline{d}(S)$, and window characterizations.
- `Dynamics.intIntervalCount`, `Dynamics.maxIntIntervalCount`, `Dynamics.upperBanachDensityInt`, `Dynamics.exists_intIntervalCount_eq_maxIntIntervalCount`, `Dynamics.maxIntIntervalCount_add_le`, `Dynamics.subadditive_maxIntIntervalCount`, `Dynamics.tendsto_maxIntIntervalCount_div`, `Dynamics.upperBanachDensityInt_vadd`, `Dynamics.upperBanachDensityInt_neg`, `Dynamics.upperBanachDensityInt_eq_zero_iff`, `Dynamics.exists_intIntervalCount_ge_mul_upperBanachDensityInt`, `Dynamics.maxIntIntervalCount_natCast_image`, `Dynamics.upperBanachDensityInt_natCast_image`, `Dynamics.upperBanachDensityZN_one_eq_upperBanachDensityInt`, `Dynamics.upperBanachDensityZN_piSet_one`: two-sided interval upper Banach density on $\mathbb{Z}$ and exact bridges to $\mathbb{N}$ and $\mathbb{Z}^1$.
- `Dynamics.upperBanachDensityNat_range_eq_zero_of_tendsto_sub_atTop`, `Dynamics.upperBanachDensityNat_image_eq_zero_of_tendsto_sub_atTop`, `Dynamics.strictMono_eval_of_two_le_degree`, `Dynamics.tendsto_eval_succ_sub_atTop_of_two_le_degree`, `Dynamics.upperBanachDensityNat_range_eval_eq_zero_of_two_le_degree`, `Dynamics.upperBanachDensityNat_image_eval_eq_zero_of_two_le_degree`, `Dynamics.upperBanachDensityNat_even`, `Dynamics.upperBanachDensityNat_range_sq`, `Dynamics.exists_upperNaturalDensity_zero_and_upperBanachDensityNat_one`: superlinear-gap and polynomial zero-density theorems together with concrete separation witnesses.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Furstenberg 1977](https://doi.org/10.1007/bf02813304), *Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions*; [Grekos, Toma & Tomanová 2010](https://doi.org/10.5802/ambp.280), *A note on uniform or Banach density*; [Jin 2001](https://doi.org/10.1006/jnth.2001.2671), *Nonstandard Methods for Upper Banach Density Problems*


### Compact Dynamical Furstenberg Correspondence Principle on `ℤ^N`

`PaperLib.Dynamics.LatticeDensity.ShiftSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LatticeDensity/ShiftSpace.lean) · 34 public theorems · 11 definitions · 1,248 lines

Hitting-time sets $U_x = \{a \in \mathbb{Z}^N \mid a + x \in U\}$, the Følner property of the symmetric integer cubes $F_n = [-n, n]^N \subset \mathbb{Z}^N$, the compact $\mathbb{Z}^N$-action correspondence principle relating upper Banach density to ergodic $\mathbb{Z}^N$-invariant Borel probability measures, and the binary shift-space realization $2^{\mathbb{Z}^N}$ yielding Furstenberg's correspondence principle for arbitrary subsets $E \subseteq \mathbb{Z}^N$.

**Main declarations**

- `Dynamics.hittingSet`, `Dynamics.hittingSet_def`, `Dynamics.mem_hittingSet_iff`, `Dynamics.hittingSet_sub_singleton`, `Dynamics.hittingSet_vadd_eq`, `Dynamics.hittingSet_add_singleton`, `Dynamics.iInter_hittingSet_sub_singleton`, `Dynamics.iInter_hittingSet_vadd`, `Dynamics.iInter_hittingSet_add_singleton`: hitting-time sets and exact translation and finite-intersection identities for $\mathbb{Z}^N$-actions.
- `Dynamics.card_symmDiff_cubeWindow_add_le`, `Dynamics.tendsto_cubeWindow_folner`: quantitative and asymptotic Følner property of symmetric integer cubes $F_n = [-n, n]^N$.
- `Dynamics.open_measure_le_upperBanachDensityZN_hittingSet`, `Dynamics.iInter_neg_vadd_measure_le_upperBanachDensityZN`, `Dynamics.iInter_vadd_measure_le_upperBanachDensityZN`, `Dynamics.iInter_vadd_measure_le_upperBanachDensityZN_add_singleton`: dense-orbit lower bounds for open sets and their finite shifted intersections in both sign conventions.
- `Dynamics.exists_ergodic_vaddInvariant_measure_eq_upperBanachDensityZN`: existence of an ergodic $\mathbb{Z}^N$-invariant Borel probability measure attaining `upperBanachDensityZN (hittingSet U x₀)` under the invariant zero-boundary condition $\nu(\overline{U}) = \nu(U)$.
- `Dynamics.indicatorBool`, `Dynamics.indicatorBool_def`, `Dynamics.indicatorBool_apply_eq_true`, `Dynamics.orbitClosure`, `Dynamics.orbitClosure_def`, `Dynamics.originPoint`, `Dynamics.originPoint_def`, `Dynamics.originCylinder`, `Dynamics.originCylinder_def`, `Dynamics.isClopen_originCylinder`, `Dynamics.dense_orbit_originPoint`, `Dynamics.hittingSet_originCylinder_originPoint`: binary shift-space orbit closure $\overline{\mathcal{O}(\mathbf{1}_E)} \subseteq 2^{\mathbb{Z}^N}$ and origin cylinder.
- `Dynamics.furstenberg_correspondence_ZN`: Furstenberg's correspondence principle for arbitrary subsets $E \subseteq \mathbb{Z}^N$ in both finite-intersection sign conventions.
- `Dynamics.exists_furstenberg_witness_evenCoordSet`, `Dynamics.exists_furstenberg_witness_univ_and_empty`: `[Nontrivial]` separation witnesses.

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Furstenberg 1977](https://doi.org/10.1007/bf02813304), *Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions*; [Bergelson 2003](https://doi.org/10.1017/cbo9780511546716.004), *Minimal idempotents and ergodic Ramsey theory*


