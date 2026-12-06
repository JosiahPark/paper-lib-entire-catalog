# Adic Space

Area `PaperLib.AlgebraicGeometry.AdicSpace` of DeepMind's PaperLib: 6 modules, 212 public theorems, 69 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Berkovich` | 20 | Closed-Disc Subspace Strictness and Banach Berkovich Spectrum Homeomorphisms |
| `Coproduct/Gluing` | 15 | Disjoint Empty-Overlap Gluing and Categorical Coproducts of Adic Spaces |
| `Coproduct/Product` | 31 | Product Decompositions of `Spv`, `cont`, and `spa` |
| `RankOne` | 48 | Maximal-Point Hausdorff Quotients, Rank-One Loci, and Calibrated Berkovich Embeddings |
| `RingedSpace/Basic` | 32 | Ringed-Space Forgetful Functors and Generic Scheme Support |
| `Specialization` | 66 | Specialization Geometry in Valuation and Adic Spectra |

### Closed-Disc Subspace Strictness and Banach Berkovich Spectrum Homeomorphisms

`PaperLib.AlgebraicGeometry.AdicSpace.Berkovich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicSpace/Berkovich.lean) · 20 public theorems · 5 definitions · 917 lines

This module completes the topological and Berkovich-analytic comparison theory of maximal-point Hausdorff quotients `SpaSep hAplus` (`Spa(A, A⁺)ₛₑₚ`) developed in `PaperLib.AlgebraicGeometry.AdicSpace.RankOne`:

1. **Strictness of the subspace topology on the closed unit disc (`exists_mem_and_notMem_spaRankLeOne_closedPolydisc`, `not_continuous_spaMaximalGen_closedPolydisc`, `not_isHomeomorph_spaRankLeOneToSpaSep_closedPolydisc`)**: over any complete nontrivially normed ultrametric field `K`, on the closed unit disc `closedPolydisc 1 K`, `spaRankLeOne` is a proper nonempty subset (containing the Gauss disc points `η_{0, ‖c‖}` while excluding the rank-two specializations `η_{0, ‖c‖⁺}`), and right-hand convergence of Gauss disc points `η_{0, s} → η_{0, ‖c‖⁺}` shows that `spaMaximalGen` is discontinuous for the subspace topology on `spaRankLeOne` and `spaRankLeOneToSpaSep` is not a homeomorphism.
2. **Comparison with the bounded Berkovich spectrum (`berkovichSpectrumToSpaRankLeOne`, `spaSepToBerkovichSpectrum`, `berkovichSpectrumToSpaSep`, `spaSepHomeomorphBerkovichSpectrum`, `spaSepHomeomorphBerkovichSpectrum_indep`, `spaSepHomeomorphBerkovichSpectrumOfNormedAlgebra`, `nonempty_berkovichSpectrum_padic`)**: for any ultrametric commutative seminormed ring `A` admitting a multiplicative pseudouniformizer `u : Aˣ` (`‖(u : A)‖ < 1` and `‖(u : A)‖ * ‖(↑u⁻¹ : A)‖ = 1`), normalizing at `(u, ‖u‖)` identifies `SpaSep (le_refl (Huber.powerBoundedSubring A))` homeomorphically with `BerkovichSpectrum A`, independently of the choice of `u`.

**Main declarations**

- `TauCeti.ValuationSpectrum.exists_mem_and_notMem_spaRankLeOne_closedPolydisc`: non-vacuity and properness witness for `spaRankLeOne` on the closed unit disc.
- `TauCeti.ValuationSpectrum.not_continuous_spaMaximalGen_closedPolydisc`, `TauCeti.ValuationSpectrum.not_isHomeomorph_spaRankLeOneToSpaSep_closedPolydisc`: failure of continuity of `spaMaximalGen` and failure of `spaRankLeOneToSpaSep` to be a homeomorphism on the closed unit disc.
- `TauCeti.ValuationSpectrum.berkovichSpectrumToSpaRankLeOne`, `TauCeti.ValuationSpectrum.spaSepToBerkovichSpectrum`, `TauCeti.ValuationSpectrum.berkovichSpectrumToSpaSep`, `TauCeti.ValuationSpectrum.spaSepHomeomorphBerkovichSpectrum`, `TauCeti.ValuationSpectrum.spaSepHomeomorphBerkovichSpectrum_indep`, `TauCeti.ValuationSpectrum.spaSepHomeomorphBerkovichSpectrumOfNormedAlgebra`: canonical homeomorphism `Spa(A, A°)ₛₑₚ ≃ₜ BerkovichSpectrum A` and its unit-independence and normed algebra specialization.
- `TauCeti.ValuationSpectrum.nonempty_berkovichSpectrum_padic`: concrete non-vacuity witness on `ℚ_[p]`.

**Sources**: [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*


### Disjoint Empty-Overlap Gluing and Categorical Coproducts of Adic Spaces

`PaperLib.AlgebraicGeometry.AdicSpace.Coproduct.Gluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicSpace/Coproduct/Gluing.lean) · 15 public theorems · 19 definitions · 458 lines

This module constructs the empty pre-adic space and small and binary categorical coproducts by disjoint empty-overlap gluing in `PreAdicSpace.{u}`, `SheafyPreAdicSpace.{u}`, and `AdicSpace.{u}`, showing that coprojections are open immersions with clopen ranges and proving the canonical disjoint-union homeomorphism `(Σ i, U i) ≃ₜ ∐ i, U i`.

**Main declarations**

- `TauCeti.PreAdicSpace.zeroSectionRing`, `TauCeti.PreAdicSpace.empty`, `TauCeti.PreAdicSpace.emptyTo`, `TauCeti.PreAdicSpace.emptyIsInitial`, `TauCeti.PreAdicSpace.instHasInitial`, `TauCeti.PreAdicSpace.isOpenImmersion_emptyTo`, `TauCeti.PreAdicSpace.isSheafy.subsingleton_presheaf_bot`: the empty pre-adic space and its initiality and empty-open subsingleton properties.
- `TauCeti.PreAdicSpace.coproduct`, `TauCeti.PreAdicSpace.coproductι`, `TauCeti.PreAdicSpace.isColimitCofanCoproduct`, `TauCeti.PreAdicSpace.coproductSigmaHomeomorph`, `TauCeti.PreAdicSpace.isSheafy_coproduct_iff`, `TauCeti.PreAdicSpace.isLocallyAffinoid_coproduct_iff`, `TauCeti.PreAdicSpace.isAdic_coproduct_iff`, `TauCeti.PreAdicSpace.hasCoproduct_of_subsingleton_presheaf_bot`: disjoint gluing coproducts in `PreAdicSpace.{u}`.
- `TauCeti.SheafyPreAdicSpace.instHasCoproducts`, `TauCeti.SheafyPreAdicSpace.instHasFiniteCoproducts`, `TauCeti.SheafyPreAdicSpace.instHasBinaryCoproducts`: small, finite, and binary coproducts in `SheafyPreAdicSpace.{u}`.
- `TauCeti.AdicSpace.coproductCofan`, `TauCeti.AdicSpace.isColimitCoproductCofan`, `TauCeti.AdicSpace.coproductSigmaHomeomorph`, `TauCeti.AdicSpace.instHasCoproducts`, `TauCeti.AdicSpace.instHasFiniteCoproducts`, `TauCeti.AdicSpace.instHasBinaryCoproducts`: explicit colimit coproduct cofans and small, finite, and binary coproducts in `AdicSpace.{u}`.

**Sources**: [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*


### Product Decompositions of `Spv`, `cont`, and `spa`

`PaperLib.AlgebraicGeometry.AdicSpace.Coproduct.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicSpace/Coproduct/Product.lean) · 31 public theorems · 5 definitions · 311 lines

This module establishes the clopen binary-product decompositions of valuation spectra `Spv`, continuous valuation loci `cont`, adic spectra `spa`, and Huber pair products `S.prod T`.

**Main declarations**

- `TauCeti.ValuationSpectrum.isEmbedding_comap_of_surjective`, `TauCeti.ValuationSpectrum.isEmbedding_comap_fst`, `TauCeti.ValuationSpectrum.isEmbedding_comap_snd`, `TauCeti.ValuationSpectrum.isOpenEmbedding_comap_fst`, `TauCeti.ValuationSpectrum.isOpenEmbedding_comap_snd`: open topological embeddings induced by surjective ring homomorphisms and product projections on `Spv`.
- `TauCeti.ValuationSpectrum.range_comap_fst`, `TauCeti.ValuationSpectrum.range_comap_snd`, `TauCeti.ValuationSpectrum.isClopen_basicOpen_fst_idem`, `TauCeti.ValuationSpectrum.isClopen_basicOpen_snd_idem`: clopen basic-open partition of `Spv (A × B)`.
- `TauCeti.ValuationSpectrum.prodHomeomorph`, `TauCeti.ValuationSpectrum.contProdHomeomorph`, `TauCeti.ValuationSpectrum.spaProdHomeomorph`, `TauCeti.ValuationSpectrum.spaPairProdHomeomorph`: canonical clopen disjoint-union homeomorphisms on `Spv`, `cont`, `spa`, and `Huber.Pair.prod`.

**Sources**: [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*


### Maximal-Point Hausdorff Quotients, Rank-One Loci, and Calibrated Berkovich Embeddings

`PaperLib.AlgebraicGeometry.AdicSpace.RankOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicSpace/RankOne.lean) · 48 public theorems · 14 definitions · 975 lines

This module develops the topological and seminorm-theoretic structure of the rank-at-most-one locus and the maximal-point Hausdorff quotient of an adic spectrum `spa Aplus` (`Spa(A, A⁺)`), culminating in its closed Gel'fand embedding into `BerkovichSeminorm A` and its universal Hausdorff reflection property:

1. **Rank-at-most-one locus, maximal-point retraction, and co-generization quotient (`spaRankLeOne`, `spaMaximalGen`, `spaSepSetoid`, `SpaSep`, `toSpaSep`, `spaRankLeOneToSpaSep`, `spaSepToRankLeOne`)**: `spaRankLeOne Aplus` consists of points of `spa Aplus` with archimedean value group (`ValuativeRel.IsRankLeOne`), forming a Hausdorff subspace whenever `A` admits a pseudouniformizer (in particular over any Tate ring). Over a Tate ring `A` with `Aplus ≤ Huber.powerBoundedSubring A`, `spaMaximalGen hAplus` maps each `x : spa Aplus` to its unique rank-at-most-one generization in `spa Aplus`, inducing the co-generization equivalence relation `spaSepSetoid hAplus` (`x ≈ y ↔ gen x = gen y`) and the compact topological quotient `SpaSep hAplus`.
2. **Calibrated Berkovich seminorms, Gel'fand closed embedding, and universal Hausdorff reflection (`spaNormalizedSeminorm`, `spaSepToBerkovichSeminorm`, `spaSepLift`, `spaSepContinuousMapEquiv`, `spaMaximalGen_eq_tfae`)**: for any pseudouniformizer `ϖ` and `r ∈ (0, 1)`, Hölder exponentiation constructs the unique `BerkovichSeminorm A` representing `spaMaximalGen hAplus x` with `|ϖ| = r` (matching the rational-power infimum formula), proving continuity of `spaNormalizedSeminorm` into the Gel'fand space `BerkovichSeminorm A` and descending to a closed topological embedding `spaSepToBerkovichSeminorm`. Consequently `SpaSep hAplus` is compact and Hausdorff (`T2Space`) and realizes the universal Hausdorff reflection of `spa Aplus`.

**Main declarations**

- `TauCeti.ValuationSpectrum.spaRankLeOne`: the rank-at-most-one locus of `spa Aplus`.
- `TauCeti.ValuationSpectrum.spaMaximalGen`: the maximal-point map `spa Aplus → spaRankLeOne Aplus` over a Tate ring `A` with `Aplus ≤ Huber.powerBoundedSubring A`.
- `TauCeti.ValuationSpectrum.spaSepSetoid`, `TauCeti.ValuationSpectrum.SpaSep`, `TauCeti.ValuationSpectrum.toSpaSep`, `TauCeti.ValuationSpectrum.spaRankLeOneToSpaSep`, `TauCeti.ValuationSpectrum.spaSepToRankLeOne`: the co-generization `Setoid`, maximal-point Hausdorff quotient space, quotient projection, and canonical continuous bijection from `spaRankLeOne Aplus`.
- `TauCeti.ValuationSpectrum.spaNormalizedSeminorm`, `TauCeti.ValuationSpectrum.spaNormalizedSeminorm_apply_units_zpow`, `TauCeti.ValuationSpectrum.spaSepToBerkovichSeminorm`: the `(ϖ, r)`-normalized Berkovich seminorm on `spa Aplus`, its integer-power rule on units, and its closed topological embedding from `SpaSep hAplus` into `BerkovichSeminorm A`.
- `TauCeti.ValuationSpectrum.spaSepLift`, `TauCeti.ValuationSpectrum.spaSepContinuousMapEquiv`, `TauCeti.ValuationSpectrum.spaMaximalGen_eq_tfae`: universal Hausdorff reflection and 3-way point-separation TFAE on `spa Aplus`.

**Sources**: [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*


### Ringed-Space Forgetful Functors and Generic Scheme Support

`PaperLib.AlgebraicGeometry.AdicSpace.RingedSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicSpace/RingedSpace/Basic.lean) · 32 public theorems · 9 definitions · 350 lines

This module bridges sheafy pre-adic spaces (`TauCeti.SheafyPreAdicSpace`) and adic spaces (`TauCeti.AdicSpace`) to Grothendieck's category of locally ringed spaces (`AlgebraicGeometry.LocallyRingedSpace`), establishing the generic global-section scheme support morphism into `Spec`.

**Main declarations**

- `TauCeti.SheafyPreAdicSpace.toLocallyRingedSpace`, `TauCeti.SheafyPreAdicSpace.toLocallyRingedSpaceHom`, `TauCeti.SheafyPreAdicSpace.forgetToLocallyRingedSpace`: faithful forgetful functor from sheafy pre-adic spaces to locally ringed spaces.
- `TauCeti.SheafyPreAdicSpace.toSpecΓ`, `TauCeti.SheafyPreAdicSpace.toSpecHomEquiv`: canonical scheme support morphism `X^{\mathrm{LRS}} ⟶ Spec Γ(X, 𝒪_X)` and universal `Spec R` bijection.
- `TauCeti.AdicSpace.toLocallyRingedSpace`, `TauCeti.AdicSpace.forgetToLocallyRingedSpace`, `TauCeti.AdicSpace.toSpecΓ`, `TauCeti.AdicSpace.toSpecΓ_def`, `TauCeti.AdicSpace.toSpecHomEquiv`: locally ringed space bridge and canonical scheme support morphism on `AdicSpace`.

**Sources**: [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*


### Specialization Geometry in Valuation and Adic Spectra

`PaperLib.AlgebraicGeometry.AdicSpace.Specialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AdicSpace/Specialization.lean) · 66 public theorems · 17 definitions · 1,148 lines

This module develops the vertical and horizontal specialization geometry of valuation spectra `Spv A`, continuous valuation loci `cont A`, and adic spectra `spa Aplus` (`Spa(A, A⁺)`), building on `TauCeti`'s valuation-spectrum, residue-field, coarsening, and analytic-point foundations:

1. **Field valuation-subring correspondence (`toValuationSubring`, `ofValuationSubring`, `equivValuationSubring`)**: over a field `K`, points of `Spv K` correspond bijectively to valuation subrings of `K`, exchanging specialization `v ⤳ w` anti-monotonically with subring inclusion and monotonically with maximal-ideal inclusion.
2. **Support monotonicity, residue-field embeddings, and vertical coarsening (`IsVerticalSpecializes`, `coarsen`, `toResidueFieldSpv`, `convexSubgroupEquivVerticalGenerizations`)**: on `Spv A`, specialization enlarges prime supports (`supp_le_of_specializes`), pullback along `A → κ(𝔭)` is a topological embedding onto the support fiber (`isEmbedding_comap_algebraMap_residueField`), and vertical coarsening `w.coarsen H` parametrizes vertical generizations `{v : Spv A // IsVerticalSpecializes v w}` (and field generizations via `convexSubgroupEquivGenerizations`) by order-convex subgroups of `(w.valuation.ValueGroup₀)ˣ`, proving that vertical generizations form a chain.
3. **Pure verticality of analytic generizations and unique rank-one generizations (`supp_eq_of_specializes_of_isAnalyticPoint`, `rankLeOneGenerization`)**: over a Huber ring `A`, continuous generizations of an analytic point `w` are analytic and purely vertical (`v.supp = w.supp`). When `Aplus ≤ Huber.powerBoundedSubring A`, every `w ∈ spaAnalytic Aplus` admits a unique rank-at-most-one generization `rankLeOneGenerization hAplus hw` in `spaAnalytic Aplus`, which is nontrivial and is the maximal generization of `w` in `cont A`.
4. **Sharpness and non-vacuity witnesses on `ℤ_[p]`**: on `Spa(ℤ_[p], ℤ_[p])`, the analytic `p`-adic generic point `η` specializes horizontally to the non-analytic closed trivial point `s = trivialSection ⊤` (`η.supp = ⊥ ≠ s.supp`), while `η.coarsen ⊤` exhibits a strict vertical generization of `η` in `Spv ℤ_[p]`.

**Main declarations**

- `TauCeti.ValuationSpectrum.toValuationSubring`, `TauCeti.ValuationSpectrum.ofValuationSubring`, `TauCeti.ValuationSpectrum.equivValuationSubring`, `TauCeti.ValuationSpectrum.specializes_iff_toValuationSubring_le`, `TauCeti.ValuationSpectrum.specializes_iff_nonunits_le`, `TauCeti.ValuationSpectrum.specializes_iff_maximalIdeal_le`, `TauCeti.ValuationSpectrum.ofValuationSubring_specializes_iff`: field valuation-subring bijection and specialization dictionary on `Spv K`.
- `TauCeti.ValuationSpectrum.IsVerticalSpecializes`, `TauCeti.ValuationSpectrum.coarsen`, `TauCeti.ValuationSpectrum.supp_le_of_specializes`, `TauCeti.ValuationSpectrum.suppFun_specializes`, `TauCeti.ValuationSpectrum.isEmbedding_comap_algebraMap_residueField`, `TauCeti.ValuationSpectrum.range_comap_algebraMap_residueField`, `TauCeti.ValuationSpectrum.toResidueFieldSpv`: vertical specialization, coarsening, support monotonicity, and residue-field fiber embedding on `Spv A`.
- `TauCeti.ValuationSpectrum.coarsen_specializes_coarsen_iff`, `TauCeti.ValuationSpectrum.coarsen_injective`, `TauCeti.ValuationSpectrum.existsUnique_coarsen_eq_of_isVerticalSpecializes`, `TauCeti.ValuationSpectrum.convexSubgroupEquivVerticalGenerizations`, `TauCeti.ValuationSpectrum.convexSubgroupEquivGenerizations`, `TauCeti.ValuationSpectrum.specializes_or_specializes_of_isVerticalSpecializes`, `TauCeti.ValuationSpectrum.specializes_or_specializes_of_specializes`: convex-subgroup parametrization and chain property of vertical and field generizations.
- `TauCeti.ValuationSpectrum.IsAnalyticPoint.of_specializes`, `TauCeti.ValuationSpectrum.supp_eq_of_specializes_of_isAnalyticPoint`, `TauCeti.ValuationSpectrum.specializes_or_specializes_of_mem_cont_of_isAnalyticPoint`, `TauCeti.ValuationSpectrum.existsUnique_rankLeOne_specializes_of_mem_spaAnalytic`, `TauCeti.ValuationSpectrum.rankLeOneGenerization`, `TauCeti.ValuationSpectrum.padicInt_horizontal_specializes_sharpness`, `TauCeti.ValuationSpectrum.exists_padicInt_strict_isVerticalSpecializes`: pure verticality, unique rank-one generizations in `spaAnalytic Aplus`, and sharpness witnesses on `ℤ_[p]`.

**Sources**: [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Fujiwara & Kato 2018](https://doi.org/10.4171/135), *Foundations of Rigid Geometry I*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


