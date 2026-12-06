# Q Matroid

Area `PaperLib.Combinatorics.QMatroid` of DeepMind's PaperLib: 11 modules, 683 public theorems, 134 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 150 | Q-Matroids: Axioms, Closure, Flats, Minors, Uniform Q-Matroids, and Equivalences |
| `CyclicFlat` | 67 | Cyclic Core, Cyclic Spaces, and Cyclic-Flat Lattice of Q-Matroids |
| `Decomposition` | 40 | Finite Direct Sums and Unique Irreducible Decomposition of Q-Matroids |
| `DirectSum` | 52 | Direct Sums of Q-Matroids: Flats, Duality, Cyclic Flats, and Associativity |
| `Duality` | 40 | Duality of Q-Matroids |
| `Irreducible` | 53 | Irreducible and Full Q-Matroids and Direct-Sum Decompositions |
| `PartialSpread` | 54 | Partial Spreads, Spreads, and Rank-2 Partial 2-Spread Q-Matroids |
| `Paving` | 40 | Paving Q-Matroids and the Subspace-Collection Construction |
| `Polymatroid` | 88 | Q-Polymatroids: Real Rank Axioms, Denominators, Closure, and Q-Matroid Embedding |
| `Representable` | 43 | Representable Q-Matroids |
| `Union` | 56 | Q-Matroid Union and Direct Sum |

### Q-Matroids: Axioms, Closure, Flats, Minors, Uniform Q-Matroids, and Equivalences

`PaperLib.Combinatorics.QMatroid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/Basic.lean) · 150 public theorems · 32 definitions · 1,460 lines

This module defines $q$-matroids (`QMatroid F E`) on the subspace lattice `Submodule F E` of a finite-dimensional left vector space `E` over a division ring `F` and develops their core combinatorial theory: rank inequalities, closure operator and Steinitz–Mac Lane vector exchange, independent/dependent spaces, bases and rank recovery, circuits, open spaces, flats, hyperplanes, the complete lattice `QMatroid.Flat`, uniform/trivial/free $q$-matroids, restriction and quotient contraction minors, linear and lattice equivalences, and concrete witnesses over `ZMod 2`.

**Main declarations**

- `QMatroid`, `QMatroid.rank`, `QMatroid.rk_bot`, `QMatroid.rk_top`, `QMatroid.isSubmodular_rk`, `QMatroid.rk_sup_eq_of_forall_mem`, `QMatroid.rk_sub_le_rk_sup_add_finrank`.
- `QMatroid.IsIndep`, `QMatroid.IsDep`, `QMatroid.IsBasis`, `QMatroid.IsIndep.exists_le_isBasis`, `QMatroid.rk_eq_sSup_finrank_isIndep`, `QMatroid.ext_of_isIndep_iff`.
- `QMatroid.IsCircuit`, `QMatroid.IsOpen`, `QMatroid.IsFlat`, `QMatroid.IsHyperplane`, `QMatroid.closure`, `QMatroid.closure_exchange`, `QMatroid.isFlat_eq_sInf_isHyperplane`.
- `QMatroid.Flat`, `QMatroid.Flat.ofClosure`, `QMatroid.Flat.instCompleteLattice`.
- `QMatroid.uniform`, `QMatroid.trivial`, `QMatroid.free`, `QMatroid.restrict`, `QMatroid.contract`.
- `QMatroid.comap`, `QMatroid.mapEquiv`, `QMatroid.Equiv`, `QMatroid.IsEquiv`, `QMatroid.LatticeEquiv`.

**Literature-linked results**

- *theorem, close match* — Proves subspace submodularity, basis-exchange and circuit-elimination properties, closure and flat-lattice laws, and cryptomorphic characterizations of q-matroids. (150 declarations; Jurrius & Pellikaan 2018; Shiromoto 2018)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Jurrius & Pellikaan 2018](https://doi.org/10.37236/6569), *Defining the q-Analogue of a Matroid*; [Shiromoto 2018](https://doi.org/10.1007/s10623-018-0576-0), *Codes with the rank metric and matroids*


### Cyclic Core, Cyclic Spaces, and Cyclic-Flat Lattice of Q-Matroids

`PaperLib.Combinatorics.QMatroid.CyclicFlat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/CyclicFlat.lean) · 67 public theorems · 5 definitions · 866 lines

This module develops the cyclic core operator `QMatroid.cyc`, cyclic subspaces `QMatroid.IsCyclic`, cyclic flats `QMatroid.IsCyclicFlat`, the complete lattice `QMatroid.CyclicFlat`, duality with the closure operator of the dual $q$-matroid, and reconstruction of a $q$-matroid from its cyclic flats and their rank values.

**Main declarations**

- `QMatroid.cyc`, `QMatroid.IsCyclic`, `QMatroid.IsCyclicFlat`, `QMatroid.CyclicFlat`, `QMatroid.CyclicFlat.instCompleteLattice`, `QMatroid.CyclicFlat.dualOrderIso`.
- `QMatroid.cyc_eq_sSup_isCircuit`, `QMatroid.orthogonal_cyc_eq_dual_closure`, `QMatroid.isOpen_iff_isCyclic`, `QMatroid.rk_add_finrank_cyc`, `QMatroid.IsFlat.isFlat_cyc`, `QMatroid.IsOpen.isOpen_closure`.
- `QMatroid.isIndep_iff_forall_isCyclicFlat`, `QMatroid.rk_eq_sInf_isCyclicFlat`, `QMatroid.ext_of_isCyclicFlat`, `QMatroid.uniform_isCyclicFlat_iff`.

**Literature-linked results**

- *theorem, close match* — Proves that cyclic flats of a q-matroid form a finite lattice whose ranks uniquely determine and axiomatize the underlying q-matroid. (67 declarations; Byrne, Ceria & Jurrius 2021; Gluesing-Luerssen & Jany 2022)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Byrne, Ceria & Jurrius 2021](https://doi.org/10.1016/j.jctb.2021.12.001), *Constructions of new q-cryptomorphisms*; [Jurrius & Pellikaan 2018](https://doi.org/10.37236/6569), *Defining the q-Analogue of a Matroid*; [Gluesing-Luerssen & Jany 2022](https://doi.org/10.1007/s10801-022-01129-y), *q-polymatroids and their relation to rank-metric codes*


### Finite Direct Sums and Unique Irreducible Decomposition of Q-Matroids

`PaperLib.Combinatorics.QMatroid.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/Decomposition.lean) · 40 public theorems · 13 definitions · 1,474 lines

This module constructs finite multi-summand direct sums `QMatroid.piDirectSum` of $q$-matroids over a division ring or field `F`, proves their rank, restriction, fullness, cyclic-flat, congruence, and append/splitting properties, establishes the existence of finite irreducible direct-sum decompositions via strong induction on ambient dimension, and proves uniqueness of irreducible decompositions up to permutation and linear equivalence, together with concrete non-vacuity witnesses over `ZMod 2`.

**Main declarations**

- **Coordinate linear equivalences**: `QMatroid.piSnocLinearEquiv`, `QMatroid.piSnocLinearEquiv_apply`, `QMatroid.piSnocLinearEquiv_symm_apply`, `QMatroid.piFinOneLinearEquiv`, `QMatroid.piFinOneLinearEquiv_apply`, `QMatroid.piFinOneLinearEquiv_symm_apply`, `QMatroid.piAddLinearEquiv`, `QMatroid.piAddLinearEquiv_apply`, `QMatroid.piAddLinearEquiv_symm_apply`.
- **Finite multi-summand direct sum**: `QMatroid.piDirectSum`, `QMatroid.piDirectSum_zero`, `QMatroid.piDirectSum_succ`, `QMatroid.piDirectSumSuccEquiv`, `QMatroid.piDirectSumSuccEquiv_toLinearEquiv`, `QMatroid.piDirectSumFinOneEquiv`, `QMatroid.piDirectSumFinOneEquiv_toLinearEquiv`, `QMatroid.piDirectSum_finOne_isEquiv`, `QMatroid.piDirectSum_rk_pi`, `QMatroid.piDirectSum_rank`, `QMatroid.piDirectSum_rk_map_single`, `QMatroid.piDirectSumRestrictSingleEquiv`, `QMatroid.piDirectSum_restrict_single_isEquiv`, `QMatroid.piDirectSum_isFull_iff`, `QMatroid.piDirectSum_trivial_eq`, `QMatroid.piDirectSum_trivial_isEquiv`, `QMatroid.piDirectSum_free_eq`, `QMatroid.piDirectSum_free_isEquiv`.
- **Cyclic flats, congruence, and splitting**: `QMatroid.piDirectSum_isCyclicFlat_pi`, `QMatroid.piDirectSum_isCyclicFlat_pi_iff`, `QMatroid.piDirectSum_isCyclicFlat_iff`, `QMatroid.piDirectSumCongrEquiv`, `QMatroid.piDirectSum_congr_isEquiv`, `QMatroid.piDirectSumAppendEquiv`, `QMatroid.piDirectSum_append_isEquiv`, `QMatroid.piDirectSum_append_fun_isEquiv`.
- **Internal direct sums and existence of irreducible decomposition**: `QMatroid.piInternalLinearEquiv`, `QMatroid.piInternalLinearEquiv_apply`, `QMatroid.map_piInternalLinearEquiv_pi`, `QMatroid.IsEquiv.exists_isInternal_restrict_piDirectSum`, `QMatroid.exists_isIrreducible_piDirectSum`, `QMatroid.exists_isIrreducible_decomp`.
- **Uniqueness of irreducible decomposition**: `QMatroid.eq_trivial_or_free_of_finrank_eq_one`, `QMatroid.not_isFull_of_finrank_eq_one`, `QMatroid.unique_isIrreducible_internal_of_isFull`, `QMatroid.unique_isIrreducible_piDirectSum`, `QMatroid.unique_isIrreducible_piDirectSum_card`, `QMatroid.unique_isIrreducible_piDirectSum_perm`.
- **Concrete witnesses over `ZMod 2`**: `QMatroid.trivial_fin_two_zmod_two_isIrreducible_piDirectSum`, `QMatroid.trivial_fin_two_zmod_two_unique_decomp`, `QMatroid.uniform_zmod_two_swap_unique_decomp_perm`.

**Literature-linked results**

- *theorem, close match* — Proves rank formulas and commutativity of restriction and contraction together with direct-sum decomposition criteria for q-matroids. (40 declarations; Jurrius & Pellikaan 2018; Ceria & Jurrius 2024)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Jurrius & Pellikaan 2018](https://doi.org/10.37236/6569), *Defining the q-Analogue of a Matroid*; [Ceria & Jurrius 2024](https://doi.org/10.1007/s10801-023-01283-x), *The direct sum of q-matroids*


### Direct Sums of Q-Matroids: Flats, Duality, Cyclic Flats, and Associativity

`PaperLib.Combinatorics.QMatroid.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/DirectSum.lean) · 52 public theorems · 3 definitions · 991 lines

This module develops the structural theory of `QMatroid.directSum` over a division ring or field `F`: flat and cyclic-flat rank reductions (including quotient-dimension and integer forms), the orthogonal-sum bilinear form `QMatroid.directSumBilinForm` and duality of direct sums, strict rank gaps between comparable flats and open spaces, special-subspace permanence, characterization and lattice isomorphism of cyclic flats of a direct sum, associativity up to linear equivalence, and concrete non-degenerate witnesses over `ZMod 2`.

**Main declarations**

- Flat & cyclic-flat rank formulas: `QMatroid.directSum_rk_le_prod`, `QMatroid.directSum_rk_le_add_finrank_map_mkQ_prod`, `QMatroid.exists_isFlat_directSum_rk_eq`, `QMatroid.directSum_rk_eq_sInf_isFlat`, `QMatroid.directSum_rk_coe_int_eq_sInf_isFlat`, `QMatroid.exists_isCyclicFlat_directSum_rk_eq`, `QMatroid.directSum_rk_eq_sInf_isCyclicFlat`, `QMatroid.directSum_rk_coe_int_eq_sInf_isCyclicFlat`, `QMatroid.exists_isCyclicFlat_directSum_rk_eq_quot`, `QMatroid.directSum_rk_eq_sInf_isCyclicFlat_quot`.
- Orthogonal-sum bilinear form & duality: `QMatroid.directSumBilinForm`, `QMatroid.directSumBilinForm_def`, `QMatroid.directSumBilinForm_apply`, `QMatroid.directSumBilinForm_isSymm`, `QMatroid.directSumBilinForm_isSymm_iff`, `QMatroid.directSumBilinForm_nondegenerate`, `QMatroid.directSumBilinForm_nondegenerate_iff`, `QMatroid.directSumBilinForm_orthogonal_prod`, `QMatroid.directSum_dual`.
- Strict rank gaps: `QMatroid.rk_lt_of_isFlat_lt`, `QMatroid.rk_add_finrank_lt_of_lt_isOpen`, `QMatroid.rk_lt_and_add_finrank_lt_of_isFlat_lt_isOpen`, `QMatroid.rk_sub_pos_and_lt_finrank_sub_of_isFlat_lt_isOpen`, `QMatroid.directSum_rk_prod_lt_of_isFlat_lt`, `QMatroid.directSum_rk_add_finrank_prod_lt_of_lt_isOpen`, `QMatroid.directSum_rk_prod_lt_and_add_finrank_lt_of_isFlat_lt_isOpen`, `QMatroid.directSum_rk_prod_sub_pos_and_lt_finrank_sub_of_isFlat_lt_isOpen`.
- Special subspaces, cyclic flats & associativity: `QMatroid.directSum_isIndep_prod_iff`, `QMatroid.directSum_isIndep_prod`, `QMatroid.directSum_isCircuit_map_inl_iff`, `QMatroid.directSum_isCircuit_map_inl`, `QMatroid.directSum_isCircuit_map_inr_iff`, `QMatroid.directSum_isCircuit_map_inr`, `QMatroid.directSum_isFlat_prod_iff`, `QMatroid.directSum_isFlat_prod`, `QMatroid.directSum_isOpen_prod`, `QMatroid.directSum_isOpen_prod_iff`, `QMatroid.directSum_closure_bot`, `QMatroid.directSum_cyc_top`, `QMatroid.directSum_isCyclicFlat_prod`, `QMatroid.directSum_isCyclicFlat_prod_iff`, `QMatroid.directSum_isCyclicFlat_iff`, `QMatroid.CyclicFlat.directSumOrderIso`, `QMatroid.CyclicFlat.directSumOrderIso_apply_fst_carrier`, `QMatroid.CyclicFlat.directSumOrderIso_apply_snd_carrier`, `QMatroid.CyclicFlat.directSumOrderIso_symm_apply`, `QMatroid.directSum_assoc_comap`, `QMatroid.directSumAssocEquiv`, `QMatroid.directSumAssocEquiv_toLinearEquiv`, `QMatroid.directSum_assoc_isEquiv`.

**Literature-linked results**

- *theorem, exact match* — Proves commutativity, associativity, duality compatibility, and cyclic-flat lattice decompositions for the direct sum of q-matroids. (52 declarations; Ceria & Jurrius 2024; Byrne, Ceria & Jurrius 2021)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ceria & Jurrius 2024](https://doi.org/10.1007/s10801-023-01283-x), *The direct sum of q-matroids*; [Gluesing-Luerssen & Jany 2022](https://doi.org/10.1007/s10801-022-01129-y), *q-polymatroids and their relation to rank-metric codes*; [Byrne, Ceria & Jurrius 2021](https://doi.org/10.1016/j.jctb.2021.12.001), *Constructions of new q-cryptomorphisms*


### Duality of Q-Matroids

`PaperLib.Combinatorics.QMatroid.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/Duality.lean) · 40 public theorems · 6 definitions · 697 lines

This module develops duality theory for $q$-matroids on a finite-dimensional vector space `E` over a field `F` equipped with a non-degenerate symmetric bilinear form `B : LinearMap.BilinForm F E`. It establishes the existence of such a form in every characteristic (including characteristic `2`), the dual $q$-matroid `QMatroid.dual`, biduality, independence of the bilinear form up to linear equivalence, duality of uniform/trivial/free $q$-matroids and of restriction/contraction minors, duality of bases, circuits, hyperplanes, open spaces, flats, and dual closure, together with concrete positive and negative witnesses over `ZMod 2`.

**Main declarations**

- `LinearMap.BilinForm.orthogonal_sup`, `LinearMap.BilinForm.orthogonal_sSup`, `LinearMap.BilinForm.orthogonal_sInf`, `LinearMap.BilinForm.orthogonal_le_orthogonal_iff`, `LinearMap.BilinForm.orthogonal_eq_orthogonal_iff`: orthogonal-complement lattice identities.
- `QMatroid.stdDotBilinForm`, `QMatroid.stdDotBilinForm_def`, `QMatroid.stdDotBilinForm_apply`, `QMatroid.stdDotBilinForm_nondegenerate`, `QMatroid.stdDotBilinForm_isSymm`, `QMatroid.exists_nondegenerate_isSymm_bilinForm`: canonical coordinate dot-product form and characteristic-free existence of non-degenerate symmetric bilinear forms.
- `QMatroid.dual`, `QMatroid.dual_def`, `QMatroid.dual_rk_apply`, `QMatroid.rank_le_finrank_add_rk_orthogonal`, `QMatroid.dual_rk_add_rank`, `QMatroid.dual_rank`, `QMatroid.dual_rank_add_rank`, `QMatroid.dual_dual`.
- `QMatroid.dualEquivDual`, `QMatroid.dual_isEquiv_dual`, `QMatroid.Equiv.dual`, `QMatroid.IsEquiv.dual`: equivalence independence of the chosen bilinear form and functoriality of duality under linear equivalence.
- `QMatroid.uniform_dual`, `QMatroid.trivial_dual`, `QMatroid.free_dual`, `QMatroid.restrictDualEquivDualContract`, `QMatroid.restrictDual_isEquiv_dualContract`, `QMatroid.contractDualEquivDualRestrict`, `QMatroid.contractDual_isEquiv_dualRestrict`.
- `QMatroid.isBasis_top_iff_dual_orthogonal`, `QMatroid.dual_isBasis_top_iff`, `QMatroid.isCircuit_iff_dual_isHyperplane`, `QMatroid.dual_isHyperplane_iff_isCircuit`, `QMatroid.isHyperplane_iff_dual_isCircuit`, `QMatroid.dual_closure_orthogonal_eq_sInf`, `QMatroid.dual_closure_orthogonal_eq_orthogonal_sSup`, `QMatroid.isOpen_iff_dual_isFlat`, `QMatroid.dual_isFlat_iff_isOpen`, `QMatroid.isFlat_iff_dual_isOpen`.

**Literature-linked results**

- *theorem, close match* — Proves involutive biduality, orthogonal-complement correspondences between bases, flats, hyperplanes, and circuits, and duality between restriction and contraction. (40 declarations; Jurrius & Pellikaan 2018; Shiromoto 2018; Byrne, Ceria & Jurrius 2021)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Jurrius & Pellikaan 2018](https://doi.org/10.37236/6569), *Defining the q-Analogue of a Matroid*; [Ravagnani 2015](https://doi.org/10.1007/s10623-015-0077-3), *Rank-metric codes and their duality theory*; [Shiromoto 2018](https://doi.org/10.1007/s10623-018-0576-0), *Codes with the rank metric and matroids*; [Byrne, Ceria & Jurrius 2021](https://doi.org/10.1016/j.jctb.2021.12.001), *Constructions of new q-cryptomorphisms*


### Irreducible and Full Q-Matroids and Direct-Sum Decompositions

`PaperLib.Combinatorics.QMatroid.Irreducible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/Irreducible.lean) · 53 public theorems · 10 definitions · 1,472 lines

Irreducibility, reducibility, fullness, cyclic-flat restriction, trivial/free factor splitting, and the cyclic-flat irreducibility criterion for $q$-matroids over a division ring or field `F`.

**Main declarations**

- **Fullness, reducibility, and irreducibility**: `QMatroid.IsFull`, `QMatroid.isFull_def`, `QMatroid.isFull_iff_closure_bot_and_cyc_top`, `QMatroid.IsFull.closure_bot`, `QMatroid.IsFull.cyc_top`, `QMatroid.IsFull.isCyclicFlat_bot`, `QMatroid.IsFull.isCyclicFlat_top`, `QMatroid.isFull_iff_isCyclicFlat_bot_and_top`, `QMatroid.IsFull.rk_eq_zero_iff`, `QMatroid.Equiv.map_closure`, `QMatroid.Equiv.map_isFull_iff`, `QMatroid.IsEquiv.isFull_iff`, `QMatroid.directSum_isFull_iff`, `QMatroid.isFull_dual_iff`, `QMatroid.IsReducible`, `QMatroid.isReducible_def`, `QMatroid.Equiv.map_isReducible_iff`, `QMatroid.IsEquiv.isReducible_iff`, `QMatroid.IsIrreducible`, `QMatroid.isIrreducible_def`, `QMatroid.IsIrreducible.nontrivial`, `QMatroid.IsIrreducible.not_isReducible`, `QMatroid.isIrreducible_of_finrank_eq_one`, `QMatroid.IsEquiv.isIrreducible_iff`, `QMatroid.isReducible_dual_iff`, `QMatroid.isIrreducible_dual_iff`.
- **Equivalence transport and cyclic-flat restriction**: `QMatroid.IsEquiv.exists_isCompl_restrict_directSum`, `QMatroid.IsReducible.of_directSum_isEquiv`, `QMatroid.isReducible_iff_exists_directSum`, `QMatroid.restrict_isCyclicFlat_iff`, `QMatroid.restrict_isCyclicFlat_comap_iff`.
- **Splitting off free and trivial factors**: `QMatroid.restrict_compl_cyc_top_eq_free`, `QMatroid.restrict_cyc_top_isCyclicFlat_iff`, `QMatroid.restrictCycTopDirectSumEquiv`, `QMatroid.restrict_cyc_top_directSum_isEquiv`, `QMatroid.mem_closure_bot_iff_rk_span_singleton`, `QMatroid.restrict_closure_bot_eq_trivial`, `QMatroid.rk_eq_restrict_compl_closure_bot`, `QMatroid.restrictClosureBotDirectSumEquiv`, `QMatroid.restrict_closure_bot_directSum_isEquiv`, `QMatroid.exists_splitOff_full`, `QMatroid.splitOff_full_unique`, `QMatroid.single_cyclicFlat_iff_closure_bot_eq_cyc_top`, `QMatroid.single_cyclicFlat_props`, `QMatroid.closure_bot_eq_cyc_top_iff_isEquiv_trivial_directSum_free`.
- **Sum of flats and irreducibility criterion**: `QMatroid.isBasis_sup_of_isFlat_inf_eq_bot`, `QMatroid.rk_sup_eq_add_of_le_isFlat`, `QMatroid.IsFull.isCyclicFlat_of_isCompl`, `QMatroid.IsFull.isFull_of_directSum`, `QMatroid.isIrreducible_iff_isFull_and_not_exists_splitting`, `QMatroid.trivial_isIrreducible_iff`, `QMatroid.free_isIrreducible_iff`, `QMatroid.uniform_isIrreducible`, `QMatroid.eq_uniform_of_cyclicFlat_eq_bot_top`.

**Literature-linked results**

- *theorem, close match* — Proves loop-coloop reductions to full q-matroids and existence and uniqueness of decompositions into irreducible direct summands. (53 declarations; Ceria & Jurrius 2024; Gluesing-Luerssen & Jany 2022)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ceria & Jurrius 2024](https://doi.org/10.1007/s10801-023-01283-x), *The direct sum of q-matroids*; [Gluesing-Luerssen & Jany 2022](https://doi.org/10.1007/s10801-022-01129-y), *q-polymatroids and their relation to rank-metric codes*


### Partial Spreads, Spreads, and Rank-2 Partial 2-Spread Q-Matroids

`PaperLib.Combinatorics.QMatroid.PartialSpread` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/PartialSpread.lean) · 54 public theorems · 7 definitions · 1,184 lines

This module develops partial $k$-spreads (`QMatroid.IsPartialSpread`) and $k$-spreads (`QMatroid.IsSpread`) over a division ring `F`, proves their cardinality bounds and spread characterization over finite division rings, constructs the rank-`2` partial 2-spread $q$-matroid `QMatroid.ofPartialTwoSpread` on a 4-dimensional space, characterizes its flats, open spaces, cyclic flats, and cyclic-flat lattice operations, proves the converse characterization, establishes bijective equivalence and cyclic-flat / flat order isomorphisms, and gives witnesses over `ZMod 2`.

**Main declarations**

- `QMatroid.IsPartialSpread`, `QMatroid.isPartialSpread_def`, `QMatroid.isPartialSpread_iff`, `QMatroid.IsPartialSpread.mono`, `QMatroid.IsPartialSpread.map`, `QMatroid.isPartialSpread_map_iff`, `QMatroid.IsSpread`, `QMatroid.isSpread_def`, `QMatroid.IsSpread.map`, `QMatroid.isSpread_map_iff`.
- `QMatroid.IsPartialSpread.ncard_mul_le`, `QMatroid.IsPartialSpread.ncard_le_div`, `QMatroid.IsPartialSpread.ncard_le_sq_add_one`, `QMatroid.isSpread_iff_ncard_mul_eq`, `QMatroid.isSpread_two_iff_ncard_eq`, `QMatroid.IsSpread.ncard_eq_sq_add_one`, `QMatroid.IsSpread.exists_le_of_finrank_three`.
- `QMatroid.ofPartialTwoSpread`, `QMatroid.ofPartialTwoSpread_def`, `QMatroid.ofPartialTwoSpread_rk_apply`, `QMatroid.ofPartialTwoSpread_rk_of_mem`, `QMatroid.ofPartialTwoSpread_rk_of_not_mem`, `QMatroid.ofPartialTwoSpread_rank`, `QMatroid.ofPartialTwoSpread_empty`, `QMatroid.ofPartialTwoSpread_closure_bot`, `QMatroid.ofPartialTwoSpread_cyc_top`, `QMatroid.ofPartialTwoSpread_isFlat_iff`, `QMatroid.ofPartialTwoSpread_isOpen_iff`, `QMatroid.ofPartialTwoSpread_isCyclicFlat_iff`, `QMatroid.ofPartialTwoSpread_isFlat_iff_of_isSpread`, `QMatroid.ofPartialTwoSpread_isOpen_iff_of_isSpread`, `QMatroid.ofPartialTwoSpread_cyc_inf_eq`, `QMatroid.ofPartialTwoSpread_closure_sup_eq`, `QMatroid.ofPartialTwoSpread_cyclicFlat_carrier_bot`, `QMatroid.ofPartialTwoSpread_cyclicFlat_carrier_top`, `QMatroid.ofPartialTwoSpread_cyclicFlat_carrier_inf`, `QMatroid.ofPartialTwoSpread_cyclicFlat_carrier_sup`.
- `QMatroid.closure_bot_eq_bot_iff`, `QMatroid.cyc_top_eq_top_iff`, `QMatroid.isPartialSpread_finrank_two_rk_one`, `QMatroid.eq_ofPartialTwoSpread_of_finrank_one_three`, `QMatroid.isPartialSpread_finrank_two_rk_one_of_closure_cyc`, `QMatroid.eq_ofPartialTwoSpread_of_closure_bot_cyc_top`, `QMatroid.ofPartialTwoSpread_exists_equiv_rk`, `QMatroid.ofPartialTwoSpread_exists_cyclicFlat_orderIso`, `QMatroid.ofPartialTwoSpread_exists_flat_orderIso`.
- `QMatroid.zmod_two_pair_isPartialSpread`, `QMatroid.ofPartialTwoSpread_zmod_two_pair_witness`, `QMatroid.exists_isSpread_two_zmod_two_fin_four`.

**Literature-linked results**

- *theorem, close match* — Establishes rank formulas, cyclic flats, and structural properties of q-matroids arising from subspace partial spreads. (54 declarations; Byrne, Ceria & Jurrius 2021; Jurrius & Pellikaan 2018)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Byrne, Ceria & Jurrius 2021](https://doi.org/10.1016/j.jctb.2021.12.001), *Constructions of new q-cryptomorphisms*; [Gluesing-Luerssen & Jany 2022](https://doi.org/10.1007/s10801-022-01129-y), *q-polymatroids and their relation to rank-metric codes*; [Jurrius & Pellikaan 2018](https://doi.org/10.37236/6569), *Defining the q-Analogue of a Matroid*


### Paving Q-Matroids and the Subspace-Collection Construction

`PaperLib.Combinatorics.QMatroid.Paving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/Paving.lean) · 40 public theorems · 5 definitions · 758 lines

This module develops paving $q$-matroids (`QMatroid.IsPaving`) over an arbitrary division ring `F` and formalizes the subspace-collection construction `QMatroid.ofPavingCollection` of Gluesing-Luerssen and Jany (*J. Algebr. Comb.* 56 (2022), Proposition 4.6; see also Jany, *SIAM J. Appl. Algebra Geom.* 7 (2023)), together with complete characterizations of independent spaces, circuits, flats, cyclic spaces, open spaces, cyclic flats, circuit-hyperplane paving $q$-matroids, and concrete non-uniform witnesses over `ZMod 2`.

**Main declarations**

- `QMatroid.IsPaving`, `QMatroid.isPaving_iff_forall_isIndep_of_lt_rank`, `QMatroid.uniform_isPaving`, `QMatroid.IsPaving.no_loops_of_two_le_rank`, `QMatroid.IsPaving.closure_bot_eq_bot_of_two_le_rank`, `QMatroid.Equiv.isPaving_iff`.
- `QMatroid.IsPavingCollection`, `QMatroid.isPavingCollection_iff_int`, `QMatroid.IsPavingCollection.subsingleton_one`, `QMatroid.ofPavingCollection`.
- `QMatroid.ofPavingCollection_isIndep_iff`, `QMatroid.ofPavingCollection_isCircuit_iff`, `QMatroid.ofPavingCollection_isFlat_iff`, `QMatroid.ofPavingCollection_isCyclic_iff`, `QMatroid.ofPavingCollection_isOpen_iff`, `QMatroid.ofPavingCollection_isCyclicFlat_iff`, `QMatroid.eq_ofPavingCollection_of_isFlat_isCircuit`.
- `QMatroid.ofPavingCollection_zmod_two_plane_isPaving`, `QMatroid.ofPavingCollection_zmod_two_plane_not_isEquiv_uniform`.

**Literature-linked results**

- *theorem, close match* — Proves circuit, hyperplane, and cyclic-flat characterizations of paving q-matroids together with closure under truncation and minors. (40 declarations; Byrne, Ceria & Jurrius 2021; Gluesing-Luerssen & Jany 2022)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Jurrius & Pellikaan 2018](https://doi.org/10.37236/6569), *Defining the q-Analogue of a Matroid*; [Byrne, Ceria & Jurrius 2021](https://doi.org/10.1016/j.jctb.2021.12.001), *Constructions of new q-cryptomorphisms*; [Gluesing-Luerssen & Jany 2022](https://doi.org/10.1007/s10801-022-01129-y), *q-polymatroids and their relation to rank-metric codes*


### Q-Polymatroids: Real Rank Axioms, Denominators, Closure, and Q-Matroid Embedding

`PaperLib.Combinatorics.QMatroid.Polymatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/Polymatroid.lean) · 88 public theorems · 33 definitions · 871 lines

Real-valued $q$-rank functions (`Combinatorics.IsQRankFunction`) and $q$-polymatroids (`Combinatorics.QPolymatroid`) on `Submodule F E` over a division ring `F`: convex combinations, rationality and principal denominators, strong and $\mu$-independence, flats, closure, cyclic spaces, cyclic flats, fullness, equivalences, `QMatroid.toQPolymatroid`, and binary witnesses.

**Main declarations**

- `Combinatorics.IsQRankFunction`, `Combinatorics.QPolymatroid`, `Combinatorics.QPolymatroid.rank`, `Combinatorics.QPolymatroid.convComb`, `Combinatorics.QPolymatroid.finConvComb`.
- `Combinatorics.QPolymatroid.IsRational`, `Combinatorics.QPolymatroid.IsDenominator`, `Combinatorics.QPolymatroid.IsPrincipalDenominator`, `Combinatorics.QPolymatroid.IsStrongIndep`, `Combinatorics.QPolymatroid.IsMuIndep`, `Combinatorics.QPolymatroid.IsMuCircuit`, `Combinatorics.QPolymatroid.IsMuLoop`.
- `Combinatorics.QPolymatroid.IsFlat`, `Combinatorics.QPolymatroid.closure`, `Combinatorics.QPolymatroid.closureOperator`, `Combinatorics.QPolymatroid.IsCyclic`, `Combinatorics.QPolymatroid.IsCyclicFlat`, `Combinatorics.QPolymatroid.IsFull`, `Combinatorics.QPolymatroid.Equiv`, `Combinatorics.QPolymatroid.LatticeEquiv`.
- `QMatroid.toQPolymatroid`, `QMatroid.existsUnique_toQPolymatroid_eq`, `QMatroid.halfUniformFreeZMod2`.

**Literature-linked results**

- *theorem, close match* — Proves submodular rank inequalities, closure and cyclic-flat properties, scaling-denominator characterizations, and bridges between q-matroids and q-polymatroids. (88 declarations; Shiromoto 2018; Gluesing-Luerssen & Jany 2022; Ravagnani 2015)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Shiromoto 2018](https://doi.org/10.1007/s10623-018-0576-0), *Codes with the rank metric and matroids*; [Gluesing-Luerssen & Jany 2022](https://doi.org/10.1007/s10801-022-01129-y), *q-polymatroids and their relation to rank-metric codes*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Ravagnani 2015](https://doi.org/10.1007/s10623-015-0077-3), *Rank-metric codes and their duality theory*


### Representable Q-Matroids

`PaperLib.Combinatorics.QMatroid.Representable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/Representable.lean) · 43 public theorems · 7 definitions · 1,211 lines

This module develops the theory of representable $q$-matroids over an arbitrary field extension `K / F`: linear-map representations (`QMatroid.ofLinearMap`), matrix representations (`QMatroid.ofMatrix`) and their row-space rank formula, the universe-clean representability predicate `QMatroid.IsRepresentable`, matrix/Galois/duality/minor invariance and permanence, block-diagonal and product-map rank/flat/open-subspace preservation, and a concrete loop witness over `ZMod 2`.

**Main declarations**

- `QMatroid.ofLinearMap`, `QMatroid.ofLinearMap_def`, `QMatroid.ofLinearMap_rk_apply`, `QMatroid.ofLinearMap_rank`, `QMatroid.ofLinearMap_comp_linearEquiv`, `QMatroid.ofLinearMap_comp_injective`, `QMatroid.ofLinearMap_postcomp_linearEquiv`.
- `QMatroid.matrixToLinearMap`, `QMatroid.matrixToLinearMap_def`, `QMatroid.matrixToLinearMap_apply`, `QMatroid.ofMatrix`, `QMatroid.ofMatrix_def`, `QMatroid.ofMatrix_rk_apply`, `QMatroid.ofMatrix_rk_rowSpace`, `QMatroid.ofMatrix_rank`, `QMatroid.ofMatrix_rank_eq_card`.
- `QMatroid.IsRepresentable`, `QMatroid.isRepresentable_def`, `QMatroid.IsRepresentable.of_isEquiv`, `QMatroid.IsEquiv.isRepresentable_iff`, `QMatroid.isRepresentable_ofMatrix`, `QMatroid.isRepresentable_ofLinearMap`, `QMatroid.IsRepresentable.exists_ofLinearMap`.
- `QMatroid.ofMatrix_mul_left_of_isUnit`, `QMatroid.ofMatrixMulRightEquiv`, `QMatroid.ofMatrix_mul_right_isEquiv`, `QMatroid.ofMatrix_map_algHom`, `QMatroid.ofMatrix_map_algEquiv`, `QMatroid.ofMatrix_dual_eq_ofMatrix`, `QMatroid.IsRepresentable.dual`, `QMatroid.ofLinearMap_restrict`, `QMatroid.ofLinearMap_contract`, `QMatroid.IsRepresentable.restrict`, `QMatroid.IsRepresentable.contract`.
- `QMatroid.ofLinearMap_prodMap_rk_prod`, `QMatroid.ofLinearMap_prodMap_isFlat_prod`, `QMatroid.ofLinearMap_prodMap_rk_codim_one_of_isOpen`, `QMatroid.ofMatrixFromBlocksEquiv`, `QMatroid.ofMatrix_fromBlocks_eq_comap`, `QMatroid.ofMatrix_fromBlocks_equiv_prodMap`.
- `QMatroid.zmod_two_witness_rank`, `QMatroid.zmod_two_witness_rk_loop`, `QMatroid.zmod_two_witness_not_isIndep_loop`, `QMatroid.zmod_two_witness_rk_e1`.

**Literature-linked results**

- *theorem, close match* — Proves rank formulas for matrix-represented q-matroids, duality compatibility with dual rank-metric codes, minor preservation, and non-representability witnesses. (43 declarations; Jurrius & Pellikaan 2018; Shiromoto 2018; Ravagnani 2015)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Jurrius & Pellikaan 2018](https://doi.org/10.37236/6569), *Defining the q-Analogue of a Matroid*; [Shiromoto 2018](https://doi.org/10.1007/s10623-018-0576-0), *Codes with the rank metric and matroids*; [Delsarte 1978](https://doi.org/10.1016/0097-3165(78)90015-8), *Bilinear forms over a finite field, with applications to coding theory*; [Ravagnani 2015](https://doi.org/10.1007/s10623-015-0077-3), *Rank-metric codes and their duality theory*


### Q-Matroid Union and Direct Sum

`PaperLib.Combinatorics.QMatroid.Union` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/QMatroid/Union.lean) · 56 public theorems · 13 definitions · 1,004 lines

This module constructs the union `QMatroid.union` of two $q$-matroids on the same ground space, the coordinate lifts `QMatroid.liftFst` and `QMatroid.liftSnd` to a product vector space `E₁ × E₂`, and the direct sum `QMatroid.directSum` over an arbitrary division ring `F`. It develops the full-lattice, split-subspace, projected split-subspace, and excess-set rank formulas, characterizes independence and circuits of a direct sum via `QMatroid.directSumExcessSet`, establishes split-subspace rank additivity and restriction/contraction minor equivalences, proves symmetry, equivalence congruence, and the coproduct universal property, and includes concrete witnesses over `ZMod 2`.

**Main declarations**

- `QMatroid.union`, `QMatroid.union_def`, `QMatroid.union_rk_apply`, `QMatroid.union_rk_le`, `QMatroid.exists_le_union_rk_eq`, `QMatroid.union_rk_coe_int`, `QMatroid.union_comm`, `QMatroid.union_trivial_right`, `QMatroid.union_trivial_left`.
- `QMatroid.liftFst`, `QMatroid.liftSnd`, `QMatroid.directSum`, `QMatroid.directSum_def`.
- `QMatroid.directSum_rk_eq_sInf_univ`, `QMatroid.directSum_rk_eq_sInf_prod`, `QMatroid.exists_prod_directSum_rk_eq`, `QMatroid.directSum_rk_coe_int_eq_sInf_prod`, `QMatroid.directSum_rk_eq_sInf_prod_le_map`, `QMatroid.exists_prod_le_map_directSum_rk_eq`.
- `QMatroid.directSumExcessSet`, `QMatroid.mem_directSumExcessSet_iff`, `QMatroid.directSum_rk_eq_sInf_excessSet`, `QMatroid.directSum_isIndep_iff_disjoint_excessSet`, `QMatroid.directSum_isCircuit_iff_minimal_excessSet`.
- `QMatroid.directSum_rk_prod`, `QMatroid.directSum_rank`, `QMatroid.directSum_rk_map_inl`, `QMatroid.directSum_rk_map_inr`, `QMatroid.directSumRestrictFstEquiv`, `QMatroid.directSumRestrictSndEquiv`, `QMatroid.liftFstRestrictFstEquiv`, `QMatroid.liftFst_restrict_snd`, `QMatroid.liftSndRestrictSndEquiv`, `QMatroid.liftSnd_restrict_fst`, `QMatroid.directSumContractFstEquiv`, `QMatroid.directSumContractSndEquiv`, `QMatroid.directSumCommEquiv`, `QMatroid.Equiv.directSum`, `QMatroid.IsEquiv.directSum`, `QMatroid.trivial_directSum_trivial`, `QMatroid.free_directSum_free`.
- `QMatroid.directSum_rk_ge_of_le`, `QMatroid.isIndep_directSum_of_le`.

**Literature-linked results**

- *theorem, close match* — Proves rank axioms, submodularity, excess-set infimum reductions, and independent-space properties for unions and direct sums of q-matroids. (56 declarations; Ceria & Jurrius 2024; Byrne, Ceria & Jurrius 2021)

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ceria & Jurrius 2024](https://doi.org/10.1007/s10801-023-01283-x), *The direct sum of q-matroids*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*; [Byrne, Ceria & Jurrius 2021](https://doi.org/10.1016/j.jctb.2021.12.001), *Constructions of new q-cryptomorphisms*


