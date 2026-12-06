# Profinite Rigidity Lattices

Area `PaperLib.AlgebraicGeometry.ProfiniteRigidityLattices` of DeepMind's PaperLib: 8 modules, 403 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CongruenceKernel` | 63 | Arithmetic Congruence Topologies and the Congruence Kernel |
| `DiscreteLattice` | 71 | Discrete, Cocompact, and Finite-Covolume Lattices in Topological Groups |
| `GrothendieckPair` | 63 | Grothendieck's Problem, Profinite Equivalences, and Grothendieck Pairs |
| `ProfiniteGenus/Abelian` | 7 | Profinite Classification of Finitely Generated Abelian Groups and Abelianization Invariance |
| `ProfiniteGenus/Basic` | 44 | Profinite Equivalence, the Profinite Genus, and Finite-Group Rigidity |
| `ProfiniteGenus/Baumslag` | 29 | Baumslag's Virtually Infinite-Cyclic Profinite-Genus Counterexample |
| `ProfiniteGenus/DistinctQuotients` | 64 | Epimorphism Orbits, Distinct Finite Quotients, and Bounded-Order Abelianization Detection |
| `Rigidity` | 62 | Absolute and Relative Profinite Rigidity and Open-Subgroup Index Spectra |

### Arithmetic Congruence Topologies and the Congruence Kernel

`PaperLib.AlgebraicGeometry.ProfiniteRigidityLattices.CongruenceKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProfiniteRigidityLattices/CongruenceKernel.lean) · 63 public theorems · 12 definitions · 913 lines

For an abstract group $\Gamma$ and a collection $\mathcal{B}$ of finite-index normal subgroups of $\Gamma$, this module develops the profinite theory of congruence filter bases, congruence subgroups, congruence completions, and Serre's congruence kernel:

- Congruence subgroups (`Subgroup.IsCongruenceSubgroupFor`), downward-directed congruence filter bases (`Group.IsCongruenceFilterBase`), and the congruence subgroup property (`Group.HasCongruenceSubgroupProperty`), together with normal-core reduction to finite-index normal subgroups (`Group.hasCongruenceSubgroupProperty_iff_forall_finiteIndexNormalSubgroup`) and closure of $\mathcal{B}$-congruence subgroups under upward inclusion and finite intersections.
- The projective-limit diagram (`Group.congruenceDiagram`) and congruence completion $\overline{\Gamma}^{\mathcal{B}}$ (`Group.congruenceCompletion`) in `ProfiniteGrp`, coordinate projections (`Group.congruenceCoordinateHom`), the canonical group homomorphism $\eta_{\Gamma, \mathcal{B}} : \Gamma \to \overline{\Gamma}^{\mathcal{B}}$ (`Group.congruenceEta`), the continuous comparison homomorphism $\pi_{\mathcal{B}} : \widehat{\Gamma} \to \overline{\Gamma}^{\mathcal{B}}$ (`Group.congruenceComparisonHom`), and the closed normal congruence kernel $C(\Gamma, \mathcal{B}) = \ker(\pi_{\mathcal{B}}) \trianglelefteq \widehat{\Gamma}$ (`Group.congruenceKernel`).
- Density of $\eta_{\Gamma, \mathcal{B}}(\Gamma)$ in $\overline{\Gamma}^{\mathcal{B}}$ (`Group.denseRange_congruenceEta`), surjectivity of $\pi_{\mathcal{B}}$ (`Group.congruenceComparisonHom_surjective`), the separatedness criterion $\ker(\eta_{\Gamma, \mathcal{B}}) = \bigcap_{N \in \mathcal{B}} N$ (`Group.congruenceEta_injective_iff`), and the exact equivalence between the congruence subgroup property, vanishing of $C(\Gamma, \mathcal{B})$, and bijectivity of $\pi_{\mathcal{B}}$ (`Group.congruenceKernel_eq_bot_iff_hasCongruenceSubgroupProperty`, `Group.congruenceKernel_eq_bot_iff_bijective`, `Group.hasCongruenceSubgroupProperty_tfae`, `Group.congruenceCompletionEquivOfCSP`).
- Examples on the infinite cyclic group `Multiplicative ℤ`: the full family `Set.univ` of finite-index normal subgroups has trivial congruence kernel, whereas for every prime $p$ the $p$-adic congruence filter base `Group.padicCongruenceBase` is separated, fails the congruence subgroup property, and has nontrivial congruence kernel.

**Main declarations**

- `Subgroup.IsCongruenceSubgroupFor`: predicate that a subgroup $H \le \Gamma$ contains a member of $\mathcal{B}$.
- `Group.IsCongruenceFilterBase`: nonempty downward-directed family of finite-index normal subgroups of $\Gamma$.
- `Group.HasCongruenceSubgroupProperty`: every finite-index subgroup of $\Gamma$ is a $\mathcal{B}$-congruence subgroup.
- `Group.congruenceDiagram`, `Group.congruenceCompletion`, `Group.congruenceCoordinateHom`, `Group.congruenceEta`, `Group.congruenceComparisonHom`, `Group.congruenceKernel`: the congruence completion $\overline{\Gamma}^{\mathcal{B}}$, its canonical maps, and the congruence kernel $C(\Gamma, \mathcal{B})$.
- `Group.denseRange_congruenceEta`, `Group.congruenceComparisonHom_surjective`, `Group.congruenceEta_injective_iff`: density, surjectivity, and separatedness for congruence completions.
- `Group.congruenceKernel_eq_bot_iff_hasCongruenceSubgroupProperty`, `Group.congruenceKernel_eq_bot_iff_bijective`, `Group.hasCongruenceSubgroupProperty_tfae`, `Group.congruenceCompletionEquivOfCSP`: Serre's exact vanishing criterion for the congruence kernel and the induced topological group isomorphism.
- `Group.intModFiniteIndexNormalSubgroup`, `Group.padicCongruenceBase`, `Group.not_hasCongruenceSubgroupProperty_padicCongruenceBase`, `Group.congruenceKernel_padicCongruenceBase_ne_bot`, `Group.instNontrivialCongruenceKernelPadicCongruenceBase`: $p$-adic congruence filter bases and nontrivial congruence-kernel examples on `Multiplicative ℤ`.

**Sources**: [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Serre 1970](https://doi.org/10.2307/1970630), *Le problème des groupes de congruence pour SL2*; [Bass, Milnor & Serre 1967](https://doi.org/10.1007/bf02684586), *Solution of the congruence subgroup problem for SL_n (n >= 3) and Sp_2n (n >= 2)*


### Discrete, Cocompact, and Finite-Covolume Lattices in Topological Groups

`PaperLib.AlgebraicGeometry.ProfiniteRigidityLattices.DiscreteLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProfiniteRigidityLattices/DiscreteLattice.lean) · 71 public theorems · 3 definitions · 786 lines

Let $G$ be a topological group and $\Gamma \le G$ a subgroup. Building directly on the typeclasses `Subgroup.IsCocompact`, `Subgroup.IsUniformLattice`, and `Subgroup.IsLattice` from `PaperLib.GroupTheory.ArithmeticLattice`, this module provides the propositional lattice predicates and covolume-scaling API used across `ProfiniteRigidityLattices`:

1. **Cocompact (uniform) lattices** (`Subgroup.IsCocompactLattice`, `AddSubgroup.IsCocompactAddLattice`): discrete subgroups $\Gamma \le G$ whose coset space $G / \Gamma$ is compact, bridged to `Subgroup.IsUniformLattice` and `Subgroup.IsCocompact` via `Subgroup.isCocompactLattice_iff_isUniformLattice` and `Subgroup.isCocompactLattice_iff_isCocompact`.
2. **Finite-covolume measure lattices** (`Subgroup.IsMeasureLattice`, `AddSubgroup.IsMeasureAddLattice`): discrete countable subgroups $\Gamma \le G$ admitting a measurable fundamental domain for $\mu$ with $0 < \mathrm{covolume}(\Gamma, G, \mu) < \infty$, bridged to `Subgroup.IsLattice` via `Subgroup.isMeasureLattice_iff_isLattice` and `Subgroup.IsMeasureLattice.isLattice`. Requiring `MeasureTheory.HasFundamentalDomain Γ G μ`, `MeasureTheory.covolume Γ G μ ≠ 0`, and `MeasureTheory.covolume Γ G μ ≠ ⊤` guards against Mathlib's fallback `covolume = 0` when no measurable fundamental domain exists or $\mu = 0$, as well as infinite covolume $\top$.

**Main declarations**

- `Subgroup.IsCocompactLattice`, `AddSubgroup.IsCocompactAddLattice`, `Subgroup.isCocompactLattice_iff_isUniformLattice`, `AddSubgroup.isCocompactAddLattice_iff_isUniformLattice`, `Subgroup.isCocompactLattice_iff_isCocompact`, `AddSubgroup.isCocompactAddLattice_iff_isCocompact`: cocompact lattice predicates and bridges to `Subgroup.IsUniformLattice` and `Subgroup.IsCocompact`.
- `Subgroup.IsMeasureLattice`, `AddSubgroup.IsMeasureAddLattice`, `Subgroup.isMeasureLattice_iff_isLattice`, `AddSubgroup.isMeasureAddLattice_iff_isLattice`, `Subgroup.IsMeasureLattice.isLattice`, `AddSubgroup.IsMeasureAddLattice.isLattice`: finite-covolume measure lattice predicates and bridges to `Subgroup.IsLattice`.
- `Subgroup.compactSpace_quotient_iff_exists_isCompact_mul_eq_univ`, `Subgroup.compactSpace_quotient_iff_exists_isCompact_image_mk_eq_univ`, `Subgroup.isCocompactLattice_iff_of_isFiniteRelIndex`, `Subgroup.Commensurable.isCocompactLattice_iff`, `Subgroup.isCocompactLattice_conjAct_smul_iff`, `QuotientGroup.conjHomeomorph`: compact fundamental set characterizations and permanence of cocompact lattices.
- `Subgroup.IsMeasureLattice.of_isFiniteRelIndex`, `Subgroup.IsMeasureLattice.covolume_of_isFiniteRelIndex`, `Subgroup.IsMeasureLattice.covolume_toReal_of_isFiniteRelIndex`, `Subgroup.Commensurable.isMeasureLattice_inf_left`, `Subgroup.Commensurable.isMeasureLattice_inf_right`, `Subgroup.Commensurable.index_mul_covolume`, `Subgroup.Commensurable.index_mul_covolume_toReal`, `Subgroup.isMeasureLattice_conjAct_smul_iff`: finite-index inheritance, covolume scaling, commensurability proportionality, and conjugation invariance for measure lattices.
- `AddSubgroup.isCocompactAddLattice_zmultiples_one_real`, `AddSubgroup.isMeasureAddLattice_zmultiples_one_real`, `AddSubgroup.addCovolume_zmultiples_one_real`, `AddSubgroup.isCocompactAddLattice_zmultiples_natCast_real`, `AddSubgroup.isMeasureAddLattice_zmultiples_natCast_real`, `AddSubgroup.addCovolume_zmultiples_natCast_real`, `AddSubgroup.not_isCocompactAddLattice_bot_real`, `AddSubgroup.not_isMeasureAddLattice_bot_real`, `AddSubgroup.not_isCocompactAddLattice_top_real`, `AddSubgroup.not_isMeasureAddLattice_top_real`: positive and negative lattice witnesses on `ℝ`.

**Sources**: [Margulis 1991](https://doi.org/10.1007/978-3-642-51445-6), *Discrete Subgroups of Semisimple Lie Groups*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Bass, Milnor & Serre 1967](https://doi.org/10.1007/bf02684586), *Solution of the congruence subgroup problem for SL_n (n >= 3) and Sp_2n (n >= 2)*


### Grothendieck's Problem, Profinite Equivalences, and Grothendieck Pairs

`PaperLib.AlgebraicGeometry.ProfiniteRigidityLattices.GrothendieckPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProfiniteRigidityLattices/GrothendieckPair.lean) · 63 public theorems · 6 definitions · 875 lines

In 1970 Grothendieck asked whether an injective homomorphism $f : G \to H$ of finitely presented residually finite groups whose induced continuous homomorphism $\widehat{f} : \widehat{G} \to \widehat{H}$ on profinite completions is an isomorphism must itself be an isomorphism. A homomorphism $f : G \to H$ that is injective, induces a bijection on profinite completions, and fails to be surjective is called a *Grothendieck pair*, and its image in $H$ is a *Grothendieck subgroup*; a group $G$ admitting no Grothendieck pair with codomain $G$ (equivalently, no proper Grothendieck subgroup) is *Grothendieck rigid*.

**Main declarations**

- `MonoidHom.profiniteCompletionMap`: the continuous homomorphism $\widehat{f} : \widehat{G} \to \widehat{H}$ induced by $f : G \to H$.
- `Group.IsProfiniteEquivalence`, `Group.IsProfiniteEquivalence.continuousMulEquiv`: homomorphisms inducing a bijection (hence a topological group isomorphism) on profinite completions.
- `Group.IsGrothendieckPair`, `Subgroup.IsGrothendieckSubgroup`, `Group.IsGrothendieckRigid`: Grothendieck pairs, Grothendieck subgroups, and Grothendieck rigidity.
- `MonoidHom.profiniteCompletionMap_surjective_iff`, `MonoidHom.profiniteCompletionMap_surjective_iff_forall_surjective`, `MonoidHom.profiniteCompletionMap_injective_iff`: finite-index normal subgroup criteria for surjectivity and injectivity of $\widehat{f}$.
- `MonoidHom.injective_of_profiniteCompletionMap_injective`, `CommGroup.residuallyFinite_of_fg`: transfer of injectivity across profinite equivalences, and residual finiteness of finitely generated commutative groups.
- `Group.isGrothendieckRigid_of_finite`, `Group.not_isGrothendieckPair_of_finite_right`, `Group.not_isGrothendieckPair_of_finite_left_of_residuallyFinite`, `CommGroup.isGrothendieckRigid_of_fg`: Grothendieck rigidity of finite groups and finitely generated commutative groups.
- `Group.isGrothendieckRigid_multiplicative_int`, `Group.isGrothendieckPair_inl_multiplicative_int_rat`, `Group.isGrothendieckSubgroup_range_inl_multiplicative_int_rat`, `Group.not_isGrothendieckRigid_multiplicative_int_prod_rat`: domain-authentic `[Nontrivial]` positive and negative witnesses.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Grothendieck 1970](https://doi.org/10.1007/bf01719593), *Représentations linéaires et compactification profinie des groupes discrets*; [Bridson & Grunewald 2004](https://doi.org/10.4007/annals.2004.160.359), *Grothendieck's problems concerning profinite completions and representations of groups*


### Profinite Classification of Finitely Generated Abelian Groups and Abelianization Invariance

`PaperLib.AlgebraicGeometry.ProfiniteRigidityLattices.ProfiniteGenus.Abelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProfiniteRigidityLattices/ProfiniteGenus/Abelian.lean) · 7 public theorems · 4 definitions · 375 lines

This module proves that finitely generated commutative groups are classified up to abstract group isomorphism by their profinite completions (via homomorphism counts into cyclic prime-power groups `ZMod (ℓ ^ k)`), and deduces that the abelianization `Abelianization G` of a finitely generated group is a complete profinite invariant.

**Main declarations**

- `CommGroup.nonempty_mulEquiv_of_profinitelyIsomorphic`, `CommGroup.profinitelyIsomorphic_iff_nonempty_mulEquiv`, `CommGroup.inProfiniteGenus_iff_nonempty_mulEquiv`: profinite classification of finitely generated commutative groups.
- `Group.SameFiniteQuotients.abelianization`, `Group.ProfinitelyIsomorphic.abelianization`, `Group.ProfinitelyIsomorphic.nonempty_abelianization_mulEquiv`, `Group.InProfiniteGenus.nonempty_abelianization_mulEquiv`: profinite invariance of abelianization.

**Sources**: [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Dixon, Formanek, Poland & Ribes 1982](https://doi.org/10.1016/0022-4049(82)90098-6), *Profinite completions and isomorphic finite quotients*


### Profinite Equivalence, the Profinite Genus, and Finite-Group Rigidity

`PaperLib.AlgebraicGeometry.ProfiniteRigidityLattices.ProfiniteGenus.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProfiniteRigidityLattices/ProfiniteGenus/Basic.lean) · 44 public theorems · 6 definitions · 495 lines

This module develops profinite isomorphism (`Group.ProfinitelyIsomorphic`), equality of finite quotient spectra (`Group.SameFiniteQuotients`), and the profinite genus (`Group.InProfiniteGenus`) of abstract groups on top of `ProfiniteGrp.ProfiniteCompletion` and `TauCeti.Topology.Algebra.Group.Profinite.Completion`.

**Main declarations**

- `Group.SameFiniteQuotients`, `Group.ProfinitelyIsomorphic`, `Group.InProfiniteGenus`: finite quotient equivalence, profinite isomorphism, and membership in the profinite genus.
- `Group.ProfinitelyIsomorphic.sameFiniteQuotients`, `Group.profinitelyIsomorphic_iff_sameFiniteQuotients`: Dixon–Formanek–Poland–Ribes equivalence.
- `Group.homFiniteEquivOfCompletionEquiv`, `Group.ProfinitelyIsomorphic.natCard_monoidHom_eq`: bijection `(G →* Q) ≃ (H →* Q)` into finite groups `Q` and equality of homomorphism counts.
- `Group.ProfinitelyIsomorphic.finite_of_residuallyFinite`, `Group.ProfinitelyIsomorphic.nonempty_mulEquiv_of_finite`: profinite rigidity of finite groups.

**Sources**: [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Dixon, Formanek, Poland & Ribes 1982](https://doi.org/10.1016/0022-4049(82)90098-6), *Profinite completions and isomorphic finite quotients*


### Baumslag's Virtually Infinite-Cyclic Profinite-Genus Counterexample

`PaperLib.AlgebraicGeometry.ProfiniteRigidityLattices.ProfiniteGenus.Baumslag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProfiniteRigidityLattices/ProfiniteGenus/Baumslag.lean) · 29 public theorems · 9 definitions · 583 lines

This module constructs Baumslag's 1974 pair of non-isomorphic finitely generated, residually finite, virtually infinite-cyclic groups `Group.BaumslagGroupOne` ($\mathbb{Z}/11\mathbb{Z} \rtimes_3 \mathbb{Z}$) and `Group.BaumslagGroupTwo` ($\mathbb{Z}/11\mathbb{Z} \rtimes_9 \mathbb{Z}$) lying in the same profinite genus, together with non-tautology separation witnesses on `Multiplicative ℤ` and `Multiplicative (ZMod 2)`.

**Main declarations**

- `Group.baumslagAction`, `Group.baumslagUnitOne`, `Group.baumslagUnitTwo`, `Group.BaumslagGroupOne`, `Group.BaumslagGroupTwo`: Baumslag's semidirect products.
- `Group.sameFiniteQuotients_baumslagGroupOne_baumslagGroupTwo`, `Group.profinitelyIsomorphic_baumslagGroupOne_baumslagGroupTwo`, `Group.inProfiniteGenus_baumslagGroupOne_baumslagGroupTwo`, `Group.not_nonempty_mulEquiv_baumslagGroupOne_baumslagGroupTwo`, `Group.exists_inProfiniteGenus_and_not_nonempty_mulEquiv`: Baumslag's 1974 virtually cyclic genus counterexample.
- `Group.not_sameFiniteQuotients_multiplicative_int_zmod_two`, `Group.not_profinitelyIsomorphic_multiplicative_int_zmod_two`, `Group.not_inProfiniteGenus_multiplicative_int_zmod_two`: non-tautology witnesses on `Multiplicative ℤ` and `Multiplicative (ZMod 2)`.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Pickel 1971](https://doi.org/10.1090/s0002-9947-1971-0291287-3), *Finitely generated nilpotent groups with isomorphic finite quotients*; [Grunewald, Pickel & Segal 1980](https://doi.org/10.2307/1971220), *Polycyclic groups with isomorphic finite quotients*; [Dixon, Formanek, Poland & Ribes 1982](https://doi.org/10.1016/0022-4049(82)90098-6), *Profinite completions and isomorphic finite quotients*


### Epimorphism Orbits, Distinct Finite Quotients, and Bounded-Order Abelianization Detection

`PaperLib.AlgebraicGeometry.ProfiniteRigidityLattices.ProfiniteGenus.DistinctQuotients` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProfiniteRigidityLattices/ProfiniteGenus/DistinctQuotients.lean) · 64 public theorems · 15 definitions · 785 lines

Two surjective homomorphisms `f₁, f₂ : G →* Q` have the same kernel in `G` iff they differ by post-composition with `σ : MulAut Q`. This module develops `Group.Epimorphisms G Q`, the free (`IsCancelSMul`) post-composition action of `MulAut Q`, and its orbit quotient `Group.DistinctQuotients G Q`: normal-subgroup correspondence (`Group.distinctQuotientsEquivNormalSubgroup`), `MulAut Q`-equivariant transport across profinite completion isomorphisms (`Group.epiFiniteEquivOfCompletionEquiv`, `Group.distinctQuotientsEquivOfCompletionEquiv`), the orbit-stabilizer counting formula `Nat.card (Epimorphisms G Q) = Nat.card (DistinctQuotients G Q) * Nat.card (MulAut Q)`, bounded-order finite abelianization detection, and non-FG sharpness counterexamples (`Multiplicative ℚ` vs `PUnit`, `Multiplicative ℤ` vs `Multiplicative ℤ × Multiplicative ℚ`).

**Main declarations**

- `Group.Epimorphisms`, `Group.DistinctQuotients`, `Group.Epimorphisms.instMulActionMulAut`, `Group.Epimorphisms.instIsCancelSMulMulAut`, `Group.distinctQuotientsEquivNormalSubgroup`, `Group.epimorphismsEquivDistinctQuotientsProdMulAut`.
- `Group.epiFiniteEquivOfCompletionEquiv`, `Group.epiFiniteEquivOfCompletionEquiv_smul`, `Group.distinctQuotientsEquivOfCompletionEquiv`, `Group.ProfinitelyIsomorphic.natCard_epimorphisms_eq`, `Group.ProfinitelyIsomorphic.natCard_distinctQuotients_eq`, `Group.natCard_epimorphisms_eq_natCard_distinctQuotients_mul`.
- `Group.nonempty_abelianization_mulEquiv_of_surjective`, `Group.nonempty_abelianization_mulEquiv_of_natCard_distinctQuotients_eq`, `Group.nonempty_abelianization_mulEquiv_of_commGroup_distinctQuotients_eq`, `Group.nonempty_abelianization_mulEquiv_of_forall_natCard_distinctQuotients_eq`.
- `Group.profinitelyIsomorphic_multiplicative_rat_punit`, `Group.not_nonempty_abelianization_mulEquiv_of_profinitelyIsomorphic_without_fg`, `Group.exists_nontrivial_profinitelyIsomorphic_not_abelianization_mulEquiv`, `Group.natCard_distinctQuotients_zmod_two_ne_zmod_three`, `Group.natCard_distinctQuotients_perm_fin_three_self`, `Group.natCard_epimorphisms_perm_fin_three_self`.

**Sources**: [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Dixon, Formanek, Poland & Ribes 1982](https://doi.org/10.1016/0022-4049(82)90098-6), *Profinite completions and isomorphic finite quotients*; [Grunewald, Pickel & Segal 1980](https://doi.org/10.2307/1971220), *Polycyclic groups with isomorphic finite quotients*


### Absolute and Relative Profinite Rigidity and Open-Subgroup Index Spectra

`PaperLib.AlgebraicGeometry.ProfiniteRigidityLattices.Rigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProfiniteRigidityLattices/Rigidity.lean) · 62 public theorems · 15 definitions · 965 lines

Given a group $\Gamma$ and a class (predicate) $\mathcal{C}$ of groups in the same universe, $\Gamma$ is *profinitely rigid relative to $\mathcal{C}$* (`Group.IsProfinitelyRigidIn`) if every group $\Lambda \in \mathcal{C}$ profinitely isomorphic to $\Gamma$ is isomorphic to $\Gamma$ as an abstract group. A group $\Gamma$ is *absolutely profinitely rigid* (`Group.IsProfinitelyRigid`) if it is finitely generated, residually finite, and profinitely rigid relative to all finitely generated residually finite groups in its universe—equivalently, if every group in the profinite genus $\mathcal{G}(\Gamma)$ is isomorphic to $\Gamma$.

**Main declarations**

- `Group.IsProfinitelyRigidIn`, `Group.IsProfinitelyRigid`: relative and absolute profinite rigidity.
- `Group.IsProfinitelyRigidIn.mono`, `Group.IsProfinitelyRigid.isProfinitelyRigidIn`, `MulEquiv.isProfinitelyRigidIn_iff`, `MulEquiv.isProfinitelyRigid_iff`: monotonicity in the ambient class and invariance under group isomorphism.
- `Group.IsProfinitelyRigid.bijective_of_surjective`, `Group.IsProfinitelyRigid.mulEquivOfSurjective`, `Group.isProfinitelyRigid_iff_inProfiniteGenus`: Malcev's Hopf property and profinite-genus singleton characterization.
- `ContinuousMulEquiv.openSubgroupOrderIso`, `ContinuousMulEquiv.openNormalSubgroupOrderIso`, `ContinuousMulEquiv.quotientOpenNormalSubgroupMulEquiv`: index-preserving order isomorphisms of open and open normal subgroup lattices and induced quotient group isomorphisms.
- `Group.openSubgroupCompletionOrderIso`, `Group.openNormalSubgroupCompletionOrderIso`: index-preserving Galois correspondence between open (normal) subgroups of $\widehat{G}$ and finite-index (normal) subgroups of $G$.
- `Subgroup.completionContinuousMulEquivOpenSubgroup`: topological group isomorphism $\widehat{H} \simeq_{\mathrm{top}} U_H$ for a finite-index subgroup $H \le G$.
- `Group.subgroupIndexEquivOfCompletionEquiv`, `Group.finiteIndexNormalSubgroupIndexEquivOfCompletionEquiv`, `Group.ProfinitelyIsomorphic.natCard_subgroup_index_eq`, `Group.ProfinitelyIsomorphic.natCard_finiteIndexNormalSubgroup_index_eq`, `Group.finite_subgroup_index_eq`, `Group.finite_finiteIndexNormalSubgroup_index_eq`: profinite invariance and finiteness of index-$n$ subgroup and normal-subgroup counts.
- `Group.isProfinitelyRigid_of_finite`, `CommGroup.isProfinitelyRigid_of_fg`, `Group.isProfinitelyRigid_multiplicative_int`, `Group.not_isProfinitelyRigidIn_virtuallyCyclic_baumslagGroupOne`, `Group.not_isProfinitelyRigid_baumslagGroupOne`, `Group.not_isProfinitelyRigid_baumslagGroupTwo`: rigidity of finite and finitely generated commutative groups, contrasted with Baumslag's virtually cyclic groups.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Margulis 1991](https://doi.org/10.1007/978-3-642-51445-6), *Discrete Subgroups of Semisimple Lie Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Bridson, McReynolds, Reid & Spitler 2020](https://doi.org/10.4007/annals.2020.192.3.1), *Absolute profinite rigidity and hyperbolic geometry*; [Wilkes 2016](https://doi.org/10.1007/s10711-016-0209-6), *Profinite rigidity for Seifert fibre spaces*; [Bridson & Grunewald 2004](https://doi.org/10.4007/annals.2004.160.359), *Grothendieck's problems concerning profinite completions and representations of groups*


