# Mapping Class Group

Area `PaperLib.LowDimTopology.MappingClassGroup` of DeepMind's PaperLib: 18 modules, 677 public theorems, 174 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bordered/IvanovAut` | 12 | Ivanov Automorphism Theorem for Once-Punctured Mapping Class Groups |
| `Bordered/MannWolff` | 7 | Mann–Wolff Rigidity of Circle Actions of Oriented Punctured Mapping Class Groups |
| `Bordered/StandardAction` | 35 | Standard Boundary Action, Capping Pullback, and Fractional Dehn Twist Coefficients |
| `BridgeCurve` | 5 | Adjacent-Handle Bridge Curves and Transverse Axis Intersections |
| `DehnTwistSymplecticRep/SymplecticTransvectionLantern` | 82 | Symplectic Transvections, Artin Braid and Lantern Relations, and Torelli Exact Sequences |
| `DehnTwistTorelliBirman/DehnTorelliBirman` | 77 | Dehn Twists, Symplectic Generation, Torelli Congruence, and the Birman Exact Sequence |
| `EarthquakeBoundaryShear` | 11 | Ideal-Boundary Shear of Simple Earthquakes and the Kerckhoff–Wolpert Twist Theorem |
| `EarthquakeCocycle` | 61 | Earthquake Twist Cocycles Along Simple Closed Geodesics |
| `EarthquakeHomeomorph` | 17 | Collar-Smoothed Earthquake Homeomorphism and Twisted Fuchsian Representations |
| `FenchelNielsenCoordinates` | 50 | Fenchel–Nielsen Coordinates, Real-Analyticity, and Simple Geodesic Characterization |
| `NielsenThurstonPerronFrob/PseudoAnosovDilatation` | 67 | Nielsen–Thurston Algebraic Classification, Perron–Frobenius Stretch, and Symplectic Salem Units |
| `PantsSimpleConnectivity` | 22 | Hatcher–Lochak–Schneps Pants 2-Complex Simple Connectivity Theorem |
| `PunctureArcHomotopy` | 70 | Relative Puncture Arcs, Homotopy Classes, and Mapping-Class Actions |
| `SeamInnermostBigon` | 7 | Innermost Seam Bigon Disjointness |
| `SimpleCurveIntersection` | 1 | Filling Systems of Simple Closed Curves and Transverse Axis Intersections |
| `SurfaceMappingClass/BorderedEulerDouble` | 41 | Bordered and Punctured Surface Euler Invariants and Schottky Doubling |
| `SurfaceMappingClass/ProperArcGraph` | 55 | Proper Embedded Arcs, Essential Arc Classes, Arc Graphs, and Ideal Triangulations |
| `SurfaceMappingClass/TrainTrack` | 57 | Combinatorial Smooth Train Tracks, Transverse Weight Cones, and Elementary Splits |

### Ivanov Automorphism Theorem for Once-Punctured Mapping Class Groups

`PaperLib.LowDimTopology.MappingClassGroup.Bordered.IvanovAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/Bordered/IvanovAut.lean) · 12 public theorems · 5 definitions · 359 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module states the Ivanov automorphism theorem identifying the extended mapping class group $\mathrm{Mod}^\pm(\Sigma_{g,1})$ with $\mathrm{Aut}(\mathrm{Mod}^+(\Sigma_{g,1}))$ via conjugation for every genus $g \ge 2$, derives its standard corollaries, and establishes two companions proved under standard Lean axioms: the genus-$1$ sharpness counterexample on $\mathrm{SL}_2(\mathbb{Z}) \trianglelefteq \mathrm{GL}_2(\mathbb{Z})$ and the complete-group base case $\mathrm{Aut}(\mathfrak{S}_3) \cong \mathfrak{S}_3$.

**Megatheorems (literature results taken as axioms)**

- `ivanov_aut_orientedPuncturedMod` — Ivanov Automorphism Theorem for Once-Punctured Surfaces [Ivanov 1988; Ivanov 2002; Farb & Margalit 2011]

**Main definitions**

- `PaperLib.TopologicalSpace.conjPuncturedAutEquiv`: for `2 ≤ g`, the conjugation isomorphism `Homeomorph.MappingClassGroup (StandardSurface g 0 1) ≃* MulAut (orientedPuncturedMod g)`.
- `PaperLib.TopologicalSpace.conjGL2Aut`: conjugation homomorphism from `GL₂(ℤ)` to `MulAut (SL₂(ℤ))`.

**Main results**

- `PaperLib.TopologicalSpace.ivanov_aut_orientedPuncturedMod`: canonical megatheorem asserting that `conjPuncturedAut g` is bijective for `2 ≤ g`.
- `PaperLib.TopologicalSpace.conjPuncturedAut_injective`, `PaperLib.TopologicalSpace.conjPuncturedAut_surjective`, `PaperLib.TopologicalSpace.conjPuncturedAut_eq_one_iff`, `PaperLib.TopologicalSpace.conjPuncturedAutEquiv_apply`, `PaperLib.TopologicalSpace.aut_orientedPuncturedMod_eq_inner_or_conjRefl`, `PaperLib.TopologicalSpace.center_orientedPuncturedMod_eq_bot`, `PaperLib.TopologicalSpace.conjPuncturedAut_conjReflPunctured_not_inner`: `@[megatheorem_corollary]` consequences of `ivanov_aut_orientedPuncturedMod`.
- `PaperLib.TopologicalSpace.coe_conjGL2Aut_apply`, `PaperLib.TopologicalSpace.mem_ker_conjGL2Aut_iff`, `PaperLib.TopologicalSpace.conjGL2Aut_neg_one`, `PaperLib.TopologicalSpace.not_injective_conjGL2Aut_sl2`: genus-$1$ sharpness counterexample for `SL₂(ℤ) ◁ GL₂(ℤ)` proved under standard Lean axioms.
- `PaperLib.TopologicalSpace.bijective_conj_perm_fin3`: complete-group base case `Aut(Perm (Fin 3)) ≅ Perm (Fin 3)` proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Axiomatized as a megatheorem: Ivanov Automorphism Theorem identifying the extended once-punctured mapping class group Mod^±(Sigma_{g,1}) with Aut(Mod^+(Sigma_{g,1})) via conjugation for every genus g >= 2 (Ivanov 1988, LNM 1346; Ivanov 1997, Internat. Math. Res. Notices (1997), no. 14, 651-666, Theorem 2; Ivanov 2002; Farb-Margalit 2012, Chapter 8). (1 declaration; Ivanov 1988; Ivanov 2002; Farb & Margalit 2011)
- *theorem, close match* — Corollaries of the Ivanov Automorphism Theorem (Ivanov 1988; Ivanov 1997, Internat. Math. Res. Notices (1997), no. 14, 651-666, Theorem 2; Ivanov 2002; Farb-Margalit 2012, Chapter 8: centerlessness of Mod^+(Sigma_{g,1}), outer index-2 decomposition by reflection, non-innerness of orientation reversal) together with the genus-1 SL_2(Z) kernel counterexample and S_3 complete-group base case. (12 declarations; Ivanov 1988; Ivanov 2002; Farb & Margalit 2011)

**Sources**: [Ivanov 1988](https://doi.org/10.1007/bfb0082778), *Automorphisms of Teichmüller modular groups*; [Ivanov 2002](https://doi.org/10.1016/b978-044482432-5/50013-5), *Mapping Class Groups*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Ivanov 1992](https://doi.org/10.1090/mmono/115), *Subgroups of Teichmüller Modular Groups*; [McCarthy 1986](https://doi.org/10.1007/bf01388732), *Automorphisms of surface mapping class groups. A recent theorem of N. Ivanov*; [Korkmaz 1999](https://doi.org/10.1016/s0166-8641(97)00278-2), *Automorphisms of complexes of curves on punctured spheres and on punctured tori*


### Mann–Wolff Rigidity of Circle Actions of Oriented Punctured Mapping Class Groups

`PaperLib.LowDimTopology.MappingClassGroup.Bordered.MannWolff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/Bordered/MannWolff.lean) · 7 public theorems · 3 definitions · 336 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

Canonical megatheorem pillar leaf establishing the Mann–Wolff rigidity theorem for faithful orientation-preserving circle actions of the oriented punctured mapping class group $\mathrm{Mod}^+(\Sigma_{g,1})$ ($g \ge 2$), together with its bounded Euler class rigidity corollaries and base cases under standard Lean axioms and hypothesis-sharpness counterexamples.

**Megatheorems (literature results taken as axioms)**

- `mannWolff_circleAction_semiconj` — Mann–Wolff Circle Action Rigidity [Mann & Wolff 2020]

**Main declarations**

- `PaperLib.TopologicalSpace.mannWolff_circleAction_semiconj`: Mann–Wolff circle action rigidity for `orientedPuncturedMod g` ($g \ge 2$).
- `PaperLib.TopologicalSpace.boundedEulerClassInt_eq_or_eq_neg_of_injective`, `PaperLib.TopologicalSpace.boundedEulerClassReal_eq_or_eq_neg_of_injective`: bounded Euler class rigidity in $H_b^2(\mathrm{Mod}^+(\Sigma_{g,1}); \mathbb{Z})$ and $H_b^2(\mathrm{Mod}^+(\Sigma_{g,1}); \mathbb{R})$.
- `PaperLib.TopologicalSpace.isCircleActionSemiconj_trivial_group`: base case under standard Lean axioms on `Subsingleton` groups.
- `PaperLib.TopologicalSpace.not_isCircleActionSemiconj_one_unitsIntHalfTurnAction_comp`, `PaperLib.TopologicalSpace.exists_not_isCircleActionSemiconj_puncturedMappingClassGroup`, `PaperLib.TopologicalSpace.exists_not_isCircleActionSemiconj_zmodTen`: sharpness in Lean with standard axioms counterexamples showing that `Function.Injective` cannot be dropped (modeling the nontrivial finite abelian quotient at $g = 2$ and the orientation character on $\mathrm{Mod}^\pm(\Sigma_{g,1})$).
- `PaperLib.TopologicalSpace.exists_injective_not_isCircleActionSemiconj_reverseCircleAction`: sharpness in standard Lean axioms counterexample on `Multiplicative (ZMod 3)` showing that the orientation-reversal branch `Order.Circular.reverseCircleAction` cannot be omitted.

**Sources**: [Mann & Wolff 2020](https://doi.org/10.2140/gt.2020.24.1211), *Rigidity of mapping class group actions on S^1*; [Ghys 2001](https://doi.org/10.5169/seals-65441), *Groups acting on the circle*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Ivanov 1992](https://doi.org/10.1090/mmono/115), *Subgroups of Teichmüller Modular Groups*


### Standard Boundary Action, Capping Pullback, and Fractional Dehn Twist Coefficients

`PaperLib.LowDimTopology.MappingClassGroup.Bordered.StandardAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/Bordered/StandardAction.lean) · 35 public theorems · 9 definitions · 1,498 lines

Flags: **1 megatheorem** (stated, not proved) · 17 results depend on megatheorems

This module develops the boundary-parallel collar predicate, base-case and sharpness results on `CompactAnnulus`, an unconditional proof (under standard Lean axioms) that distinct boundary collars on hyperbolic bordered surfaces are not boundary-parallel, a general non-cofinality criterion for globally fixed-point-free actions on `ℝ`, and the consolidated canonical megatheorem `PaperLib.Topology.SurfaceMappingClass.exists_standardBoundaryAction_capping` providing the faithful standard boundary action `ρ_{C_i} : Mod(Σ_{g,n}^b) ↪ Homeo_+(S¹)~` (`Units CircleDeg1Lift`) together with its capping-equivariant Nielsen circle-action pullback for `(b, n) = (1, 0)`, fractional Dehn twist coefficient (FDTC) quasimorphism, left-orderability, finite generation, countability, low-genus abelianization, and cofinality/non-cofinality corollaries.

**Megatheorems (literature results taken as axioms)**

- `exists_standardBoundaryAction_capping` — Standard Boundary Action and Capping Pullback Theorem for Bordered Hyperbolic Surfaces [Nielsen 1927; Rourke & Wiest 2000; Malyutin 2005; Honda, Kazez & Matić 2007]

**Main definitions**

- `PaperLib.TopologicalSpace.IsBoundaryParallelCollar`: predicate that an annular collar has core circle freely homotopic into the `i`-th boundary component.
- `PaperLib.Topology.SurfaceMappingClass.IsCappingLiftAction`: predicate that a homomorphism `Mod(Σ_g^1) →* Units CircleDeg1Lift` is the capping-equivariant pullback of a faithful orientation-preserving Nielsen circle action of `Mod^+(Σ_{g,1})`.
- `PaperLib.TopologicalSpace.IsStandardBoundaryAction`: specification predicate for the standard boundary action at boundary component `i`.
- `PaperLib.TopologicalSpace.standardBoundaryAction`: chosen standard boundary action into `Units CircleDeg1Lift`.
- `PaperLib.TopologicalSpace.fdtc`: fractional Dehn twist coefficient at boundary component `i`.
- `PaperLib.TopologicalSpace.standardActionOne`, `PaperLib.TopologicalSpace.fdtcOne`: once-bordered specializations.

**Main results**

- Base cases, sharpness, boundary separation, and general non-cofinality (under standard Lean axioms): `PaperLib.TopologicalSpace.isBoundaryParallelCollar_boundaryCollar_self`, `PaperLib.TopologicalSpace.annulus_standardAction_faithful`, `PaperLib.TopologicalSpace.compactAnnulus_boundary_components_freely_homotopic`, `PaperLib.TopologicalSpace.not_isBoundaryParallelCollar_boundaryCollar_of_ne`, `PaperLib.Topology.SurfaceMappingClass.not_exists_intShift_hom_of_subsingleton`, `PaperLib.TopologicalSpace.not_isCofinal_of_exists_fixedPt_orderCompatible`.
- Canonical megatheorem: `PaperLib.Topology.SurfaceMappingClass.exists_standardBoundaryAction_capping`.
- `@[megatheorem_corollary]` consequences: `PaperLib.Topology.SurfaceMappingClass.exists_nielsenCircleAction_orientedPuncturedMod`, `PaperLib.TopologicalSpace.exists_standardBoundaryAction`, `standardBoundaryAction_injective`, `standardBoundaryAction_boundaryTwist`, `exists_fixedPt_standardBoundaryAction_dehnTwist`, `fdtc_boundaryTwist`, `fdtc_eq_zero_of_not_isBoundaryParallelCollar`, `fdtc_other_boundaryTwist_eq_zero`, `exists_rat_fdtc`, `fg_borderedMappingClassGroup_hyperbolic`, `countable_borderedMappingClassGroup_hyperbolic`, `isLeftOrderable_borderedMappingClassGroup`, `exists_low_genus_abelianization_twist`, `isCofinal_boundaryTwist_of_orderCompatible`, `not_isCofinal_dehnTwistClass_of_orderCompatible`, `not_isCofinal_other_boundaryTwist_of_orderCompatible`.

**Sources**: [Nielsen 1927](https://doi.org/10.1007/bf02421324), *Untersuchungen zur Topologie der geschlossenen zweiseitigen Flächen*; [Rourke & Wiest 2000](https://doi.org/10.2140/pjm.2000.194.209), *Order automatic mapping class groups*; [Malyutin 2005](https://doi.org/10.1090/s1061-0022-05-00879-4), *Twist number of (closed) braids*; [Honda, Kazez & Matić 2007](https://doi.org/10.1007/s00222-007-0051-4), *Right-veering diffeomorphisms of compact surfaces with boundary*; [Ito & Kawamuro 2017](https://doi.org/10.1007/s10711-016-0188-7), *Essential open book foliations and fractional Dehn twist coefficient*; [Korkmaz 2002](https://arxiv.org/abs/math/0307111), *Low-dimensional homology groups of mapping class groups: a survey*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Casson & Bleiler 1988](https://doi.org/10.1017/cbo9780511623912), *Automorphisms of Surfaces after Nielsen and Thurston*


### Adjacent-Handle Bridge Curves and Transverse Axis Intersections

`PaperLib.LowDimTopology.MappingClassGroup.BridgeCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/BridgeCurve.lean) · 5 public theorems · 14 definitions · 1,350 lines

Constructs adjacent-handle bridge elements `bridgeElt hg j hj = handleCuff j * handleCuff (j + 1)` on the regular hyperbolic `4g`-gon (`g ≥ 2`), proves their simplicity via equivariant two-chord curves, and establishes their transverse axis intersections with the adjacent handle duals.

**Main definitions and results**

- `PaperLib.Fuchsian.TeichmullerSpace.bridgeElt`: adjacent-handle bridge element `handleCuff j * handleCuff (j + 1)`.
- `PaperLib.Fuchsian.TeichmullerSpace.bridgeElt_ne_one`, `isSimpleElt_bridgeElt`, `axesIntersect_bridgeElt_handleDual_left`, `axesIntersect_conj_bridgeElt_handleDual_right`.
- * (`\label{sec:bridge-curve}`, `\label{subsec:bridge-curves}`).

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*


### Symplectic Transvections, Artin Braid and Lantern Relations, and Torelli Exact Sequences

`PaperLib.LowDimTopology.MappingClassGroup.DehnTwistSymplecticRep.SymplecticTransvectionLantern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/DehnTwistSymplecticRep/SymplecticTransvectionLantern.lean) · 82 public theorems · 13 definitions · 1,343 lines

This module develops the algebraic core of the homological symplectic representation on `TauCeti.GLSymplecticFin g R` ($\mathrm{Sp}_{2g}(R)$) over any commutative ring $R$ and over $\mathbb{Z}$ under standard Lean axioms:

1. **Symplectic form & Picard–Lefschetz transvections**: `symplecticForm`, `symplecticBasisA`, `symplecticBasisB`, nondegeneracy, symplectic invariance, and `symplecticTransvection` $T_a(x) = x + \omega(x, a) a$ with exact uniqueness $T_a = T_b \iff a = \pm b$ over any domain.
2. **Commutation, Artin braid, and conjugation**: `symplecticTransvection_comm_iff`, `symplecticTransvection_braidRelation_iff_pairOne`, and `symplecticTransvection_conj`.
3. **2-chain & lantern relations**: `twoChain_relation_cube`, `twoChain_relation_fourth`, `twoChain_relation_sixth`, and `lantern_relation`.
4. **Lickorish & Burkhardt generation and $\mathrm{SL}_2(R) \simeq^* \mathrm{Sp}_2(R)$**: `IsPrimitiveLatticeVector`, `lickorishGeneratorSet`, `lickorishGeneratorFinset_card` ($3g - 1$), `lickorish_closure_eq_top`, `symplecticGroup_generated_by_transvections`, and `slTwoEquivGLSymplecticOne`.
5. **Torelli short exact sequence & witnesses**: `torelliQuotientEquiv`, `torelliKernel_exactSequence_genusG`, and concrete genus-$1$ and genus-$2$ witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`symplecticForm`, `symplecticForm_def`, `symplecticBasisA`, `symplecticBasisB`, `symplecticBasisA_def`, `symplecticBasisB_def`, `symplecticBasisA_apply_castAdd`, `symplecticBasisA_apply_addNat`, `symplecticBasisB_apply_castAdd`, `symplecticBasisB_apply_addNat`, `symplecticForm_self`, `symplecticForm_skew`, `symplecticForm_zero_left`, `symplecticForm_zero_right`, `symplecticForm_add_left`, `symplecticForm_add_right`, `symplecticForm_smul_left`, `symplecticForm_smul_right`, `symplecticForm_neg_left`, `symplecticForm_neg_right`, `symplecticForm_sub_left`, `symplecticForm_sub_right`, `symplecticForm_JFin_mulVec_single`, `symplecticForm_nondegenerate_left`, `symplecticForm_nondegenerate_right`, `symplecticForm_mulVec_of_mem`, `symplecticForm_basisA_basisA`, `symplecticForm_basisB_basisB`, `symplecticForm_basisA_basisB`, `symplecticForm_basisB_basisA`, `symplecticTransvection`, `symplecticTransvection_mulVec`, `symplecticTransvection_inv_mulVec`, `symplecticTransvection_zero`, `symplecticTransvection_neg`, `symplecticTransvection_self`, `symplecticTransvection_eq_self_of_symplecticForm_eq_zero`, `symplecticTransvection_mem_symplecticGroup`, `symplecticTransvection_eq_iff`, `symplecticTransvection_conj` …

**Literature-linked results**

- *theorem, close match* — Homological images in Sp_{2g}(R) of the 2-chain relations and the four-holed sphere lantern relation (originally discovered by Dehn 1938 and rediscovered by Johnson 1979). (5 declarations; Dehn 1938)
- *theorem, close match* — Homological symplectic form of Johnson's lantern relation in Sp_{2g}(R). (2 declarations; Johnson 1979)
- *theorem, close match* — Generation of Sp_{2g}(Z) by the homological images of Lickorish's 3g - 1 Dehn twist generators and by all primitive symplectic transvections (Burkhardt's theorem). (7 declarations; Lickorish 1964)
- *theorem, close match* — Genus-1 isomorphism SL_2(R) ≃* Sp_2(R), generation of SL_2(Z) by two elementary shears, and algebraic Torelli short exact sequence 1 → I → G → Sp_{2g}(Z) → 1. (8 declarations; Farb & Margalit 2011)
- *theorem, close match* — Exactness of the Torelli kernel sequence for any homomorphism onto Sp_{2g}(Z) containing the Lickorish transvections. (1 declaration; Johnson 1983)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Dehn 1938](https://doi.org/10.1007/bf02547712), *Die Gruppe der Abbildungsklassen: Das arithmetische Feld auf Flächen*; [Johnson 1979](https://doi.org/10.1090/s0002-9939-1979-0529227-4), *Homeomorphisms of a Surface which Act Trivially on Homology*; [Lickorish 1964](https://doi.org/10.1017/s030500410003824x), *A finite set of generators for the homeotopy group of a 2-manifold*; [Johnson 1983](https://doi.org/10.1090/conm/020/718141), *A survey of the Torelli group*


### Dehn Twists, Symplectic Generation, Torelli Congruence, and the Birman Exact Sequence

`PaperLib.LowDimTopology.MappingClassGroup.DehnTwistTorelliBirman.DehnTorelliBirman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/DehnTwistTorelliBirman/DehnTorelliBirman.lean) · 77 public theorems · 20 definitions · 1,255 lines

This module develops four interconnected algebraic foundations of surface mapping class groups under standard Lean axioms:

1. **Picard--Lefschetz symplectic transvections and mapping class relations**: disjoint commutativity, braid relations, 2-chain and 3-chain relations, and Johnson's lantern relation in $\mathrm{Sp}(2g, \mathbb{Z})$.
2. **Constructive Humphries--Lickorish generation**: generation of $\mathrm{Sp}(2g, \mathbb{Z})$ ($g \ge 2$) by $2g + 1$ Dehn transvections via the lantern relation and transvection conjugation shears.
3. **Minkowski congruence torsion-freeness, Serre rigidity, and Johnson's target**: torsion-freeness of $\Gamma_{2g}(m)$ for $m \ge 3$ (with sharpness at $m = 2$) and the $\mathrm{Sp}(2g, \mathbb{Z})$-equivariant embedding $H \hookrightarrow \bigwedge^3 H$ into Johnson's abelian quotient target $\bigwedge^3 H / H$.
4. **Algebraic Birman point-pushing exact sequence**: the short exact sequence $1 \to \Pi \to \mathrm{Aut}(\Pi) \to \mathrm{Out}(\Pi) \to 1$ for centerless groups, triviality on abelianization $H_1(\Pi; \mathbb{Z})$, and instantiation on $\pi_1(\Sigma_{g,1}) \cong F_{2g}$ for $g \ge 1$.

**Public declarations** (extracted from source; the module docstring lists none)

`sympPairing`, `sympPairing_def`, `sympPairing_self`, `sympPairing_skew`, `sympPairing_zero_left`, `sympPairing_zero_right`, `sympPairing_add_left`, `sympPairing_add_right`, `sympPairing_neg_left`, `sympPairing_neg_right`, `sympPairing_sub_left`, `sympPairing_sub_right`, `sympPairing_smul_left`, `sympPairing_smul_right`, `sympPairing_mulVec`, `sympPairing_mulVec_inv_right`, `sympBasisA`, `sympBasisB`, `sympBasisA_def`, `sympBasisB_def`, `sympPairing_sympBasisA_sympBasisA`, `sympPairing_sympBasisB_sympBasisB`, `sympPairing_sympBasisA_sympBasisB`, `sympPairing_sympBasisB_sympBasisA`, `eq_zero_of_sympPairing_sympBasis_eq_zero`, `dehnTransvection`, `dehnTransvection_mulVec`, `dehnTransvection_inv_mulVec`, `dehnTransvection_ext_mulVec`, `dehnTransvection_zero`, `dehnTransvection_neg`, `dehnTransvection_conj`, `dehnTransvection_comm_of_sympPairing_eq_zero`, `dehnTransvection_braid`, `dehnTransvection_twoChain`, `dehnTransvection_threeChain`, `dehnTransvection_lantern`, `dehnTwist_braidChainLantern_relations`, `dehnTransvection_noncomm_witness`, `humphriesGenerator` …

**Literature-linked results**

- *theorem, close match* — Integral Picard–Lefschetz transvections in Sp(2g, Z) satisfying disjoint commutativity, Artin braid, 2-chain, 3-chain, and lantern relations. (7 declarations; Farb & Margalit 2011)
- *theorem, close match* — Constructive generation of Sp(2g, Z) (g ≥ 2) by the homological images of Humphries' 2g + 1 Dehn twists. (5 declarations; Humphries 1979)
- *theorem, exact match* — Torsion-freeness of principal congruence subgroups of GL_n(Z) and Sp_{2g}(Z) of level m ≥ 3, with order-2 sharpness witness -I at m = 2. (5 declarations; Minkowski 1887)
- *theorem, close match* — Algebraic Birman point-pushing exact sequence 1 → Π → Aut(Π) → Out(Π) → 1 for centerless groups, triviality on abelianization H_1(Π; Z), and instantiation on π_1(Σ_{g,1}) ≅ F_{2g}. (7 declarations; Birman 1969)
- *theorem, close match* — Monograph statement of the Birman exact sequence for punctured surface groups. (1 declaration; Birman 1974)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Humphries 1979](https://doi.org/10.1007/bfb0063188), *Generators for the mapping class group*; [Minkowski 1887](https://doi.org/10.1515/crll.1887.101.196), *Zur Theorie der positiven quadratischen Formen*; [Johnson 1980](https://doi.org/10.1007/bf01363897), *An abelian quotient of the mapping class group I_g*; [Birman 1969](https://doi.org/10.1002/cpa.3160220206), *Mapping class groups and their relationship to braid groups*; [Birman 1974](https://openalex.org/W1525312156), *Braids, Links, and Mapping Class Groups*


### Ideal-Boundary Shear of Simple Earthquakes and the Kerckhoff–Wolpert Twist Theorem

`PaperLib.LowDimTopology.MappingClassGroup.EarthquakeBoundaryShear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/EarthquakeBoundaryShear.lean) · 11 public theorems · 2 definitions · 1,025 lines

This module constructs the ideal-boundary homeomorphism `earthquakeBoundaryMap` induced by the simple-closed-geodesic earthquake quasi-isometry `earthquakeMap` and proves the full Kerckhoff–Wolpert Fenchel–Nielsen twist theorem under standard Lean axioms.

**Main declarations**

- `PaperLib.Fuchsian.TeichmullerSpace.earthquakeBoundaryMap`: ideal-boundary homeomorphism `OnePoint ℝ ≃ₜ OnePoint ℝ` of `earthquakeMap r ha hx₀ t`, together with equivariance (`earthquakeBoundaryMap_smul`) and boundary-edge endpoint fixation (`earthquakeBoundaryMap_boundaryEdge_endpoints`).
- `PaperLib.Fuchsian.TeichmullerSpace.earthquakeBoundaryMap_boundaryEdge_shear`: boundary shear monotonicity `0 ≤ t * (y - Real.exp t * x)` along every boundary edge `h_e` of the basepoint complementary region.
- `PaperLib.Fuchsian.TeichmullerSpace.isOrientationPreservingBoundary_earthquakeBoundaryMap` and `PaperLib.Fuchsian.TeichmullerSpace.isFuchsianSurfaceRep_earthquakeRep`: orientation preservation of the boundary map and membership of `earthquakeRep r ha hx₀ t` in marked Fuchsian surface representations.
- `PaperLib.Fuchsian.TeichmullerSpace.earthquakeRepSub`, `PaperLib.Fuchsian.TeichmullerSpace.continuous_mk_earthquakeRepSub`, `PaperLib.Fuchsian.TeichmullerSpace.mk_earthquakeRepSub_eq_of_mk_eq`, and `PaperLib.Fuchsian.TeichmullerSpace.kerckhoff_fenchelNielsenTwist_proof`: continuous twist paths in Teichmüller space satisfying all five Kerckhoff–Wolpert axioms.

**Literature-linked results**

- *theorem, exact match* — Ideal-boundary earthquake homeomorphism on OnePoint ℝ, equivariance, boundary-edge shear monotonicity, and continuous Fenchel–Nielsen twist paths in Teichmüller space. (10 declarations; Kerckhoff 1983)
- *theorem, close match* — Analytic/continuous Fenchel–Nielsen twist deformation paths along a simple closed geodesic. (2 declarations; Wolpert 1982)
- *theorem, close match* — Kerckhoff–Wolpert twist axioms for Fenchel–Nielsen deformations of hyperbolic surfaces. (1 declaration; Wolpert 1983)

**Sources**: [Imayoshi & Taniguchi 1992](https://doi.org/10.1007/978-4-431-68174-8), *An Introduction to Teichmüller Spaces*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Kerckhoff 1983](https://doi.org/10.2307/2007076), *The Nielsen Realization Problem*; [Wolpert 1982](https://doi.org/10.2307/2007011), *The Fenchel-Nielsen Deformation*; [Wolpert 1983](https://doi.org/10.2307/2007075), *On the Symplectic Geometry of Deformations of a Hyperbolic Surface*; [Thurston 2006](https://doi.org/10.1017/cbo9781139106986.016), *Earthquakes in 2-dimensional hyperbolic geometry*


### Earthquake Twist Cocycles Along Simple Closed Geodesics

`PaperLib.LowDimTopology.MappingClassGroup.EarthquakeCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/EarthquakeCocycle.lean) · 61 public theorems · 9 definitions · 1,317 lines

Flags: 1 formalization caveat

This module constructs the canonical `PSL(2, ℝ)`-valued earthquake cocycle and twisted Fuchsian surface representation associated with a simple closed geodesic on a closed hyperbolic surface of genus `g ≥ 2`, using only standard Lean axioms.

**Main definitions and results**

- `PaperLib.Fuchsian.TeichmullerSpace.collarRadius`: Buser collar half-width `arsinh (1 / sinh (ℓ(a) / 2))`, positive for `a ≠ 1` and invariant under `PSL(2, ℝ)`-conjugation.
- `PaperLib.Fuchsian.TeichmullerSpace.IsLiftAxis`: `r.1`-translates of the hyperbolic axis of `r.1 a`. Distinct lifts of a simple element have disjoint open `collarRadius`-collars and are separated by distance at least `2 * collarRadius r a`.
- `PaperLib.Fuchsian.TeichmullerSpace.liftShear`: canonical `PSL(2, ℝ)` shear along a lift axis oriented with a basepoint on its left half-plane.
- `PaperLib.Fuchsian.TeichmullerSpace.separatingLifts`, `PaperLib.Fuchsian.TeichmullerSpace.liftBefore`, and `PaperLib.Fuchsian.TeichmullerSpace.separatingLiftsList`: the finite set of lift axes separating two points of `ℍ`, totally ordered by nested left half-planes, its canonical sorted list, and its tripod decomposition.
- `PaperLib.Fuchsian.TeichmullerSpace.earthquakeCocycle` and `PaperLib.Fuchsian.TeichmullerSpace.earthquakeRep`: the continuous `r.1`-equivariant cocycle and the resulting continuous family of twisted surface-group representations `Orientable g 0 →* PSL(2, ℝ)`.

**Literature-linked results**

- *theorem, exact match* — Buser's sharp collar half-width w(a) = arsinh(1 / sinh(ℓ(a)/2)) and pairwise disjointness / 2w-separation of open collars around distinct lifts of a simple closed geodesic. (6 declarations; Buser 1978)
- *theorem, broader than source* — Existence of embedded collars around simple closed geodesics on Riemann surfaces (with sharp Buser width proved in Buser 1978). (1 declaration; Keen 1974)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Fenchel & Nielsen 2002](https://doi.org/10.1515/9783110891355), *Discontinuous Groups of Isometries in the Hyperbolic Plane*; [Buser 1978](https://doi.org/10.1007/bf01168048), *The collar theorem and examples*; [Keen 1974](https://doi.org/10.1515/9781400881642-021), *Collars on Riemann surfaces*; [Kerckhoff 1983](https://doi.org/10.2307/2007076), *The Nielsen Realization Problem*


### Collar-Smoothed Earthquake Homeomorphism and Twisted Fuchsian Representations

`PaperLib.LowDimTopology.MappingClassGroup.EarthquakeHomeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/EarthquakeHomeomorph.lean) · 17 public theorems · 2 definitions · 1,471 lines

This module constructs the collar-smoothed earthquake map on `ℍ` associated with a simple closed geodesic on a closed hyperbolic surface of genus `g ≥ 2`, proves that it is a bi-Lipschitz equivariant global homeomorphism and quasi-isometry, and deduces that the twisted surface-group representation `earthquakeRep` is injective, discrete, and cocompact, using only standard Lean axioms.

**Main definitions and results**

- `PaperLib.Fuchsian.TeichmullerSpace.earthquakeMap`: collar-smoothed earthquake map interpolating across each Buser collar via `PaperLib.UpperHalfPlane.fermiCollarShear` and agreeing with `earthquakeCocycle` outside all half-collars.
- `PaperLib.Fuchsian.TeichmullerSpace.earthquakeMap_smul`: `(r, earthquakeRep)`-equivariance of `earthquakeMap`.
- `PaperLib.Fuchsian.TeichmullerSpace.isLocalHomeomorph_earthquakeMap` and `PaperLib.Fuchsian.TeichmullerSpace.dist_earthquakeMap_le`: local homeomorphism and global Lipschitz bound for `earthquakeMap`.
- `PaperLib.Fuchsian.TeichmullerSpace.earthquakeMap_mem_rightHalfPlane_of_mem_separating`, `PaperLib.Fuchsian.TeichmullerSpace.dist_le_coercive_earthquakeMap`, and `PaperLib.Fuchsian.TeichmullerSpace.isProperMap_earthquakeMap`: nested half-plane separation, linear coercivity, and properness.
- `PaperLib.Fuchsian.TeichmullerSpace.earthquakeHomeomorph`, `PaperLib.Fuchsian.TeichmullerSpace.dist_earthquakeHomeomorph_symm_le`, and `PaperLib.Fuchsian.TeichmullerSpace.isQuasiIsometry_earthquakeMap`: global homeomorphism, inverse Lipschitz bound, and quasi-isometry.
- `PaperLib.Fuchsian.TeichmullerSpace.injective_earthquakeRep`, `PaperLib.Fuchsian.TeichmullerSpace.discreteTopology_earthquakeRep_range`, and `PaperLib.Fuchsian.TeichmullerSpace.compactSpace_quotient_earthquakeRep`: injectivity, discreteness, and cocompactness of `earthquakeRep`.

**Literature-linked results**

- *theorem, close match* — Collar-smoothed simple earthquake map on ℍ interpolating across Buser collars, proved to be a bi-Lipschitz, proper, equivariant global homeomorphism and quasi-isometry. (10 declarations; Kerckhoff 1983)
- *theorem, close match* — Injectivity, discreteness, and cocompactness of the twisted Fuchsian representation deduced from the equivariant earthquake homeomorphism. (3 declarations; Wolpert 1982)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Kerckhoff 1983](https://doi.org/10.2307/2007076), *The Nielsen Realization Problem*; [Wolpert 1982](https://doi.org/10.2307/2007011), *The Fenchel-Nielsen Deformation*


### Fenchel–Nielsen Coordinates, Real-Analyticity, and Simple Geodesic Characterization

`PaperLib.LowDimTopology.MappingClassGroup.FenchelNielsenCoordinates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/FenchelNielsenCoordinates.lean) · 50 public theorems · 5 definitions · 1,493 lines

Flags: **1 megatheorem** (stated, not proved) · 27 results depend on megatheorems · 1 formalization caveat

This module develops Fenchel–Nielsen global coordinates on `Fuchsian.TeichmullerSpace` for closed orientable hyperbolic surfaces of genus `g ≥ 2`, separating results proved unconditionally under standard Lean axioms (including the existence of transversely intersecting simple closed geodesics via `SimpleCurveIntersection.exists_simpleElt_axesIntersect_of_ne_one`, simple multicurve foundations, primitive power factorization, and length homogeneity) from the single unified real-analytic Fenchel–Nielsen coordinate theorem for arbitrary simple multicurves (`wolpert_abikoff_fenchelNielsen_multicurve`) and its `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `wolpert_abikoff_fenchelNielsen_multicurve` — Wolpert–Abikoff–Buser real-analytic Fenchel–Nielsen coordinates adapted to any simple multicurve [Wolpert 1982; Abikoff 1980; Buser 2010; Imayoshi & Taniguchi 1992]

**Main definitions**

- `PaperLib.Fuchsian.TeichmullerSpace.fnDomain`: the Fenchel–Nielsen parameter domain `(0, ∞)^{3g - 3} × ℝ^{3g - 3}` inside `EuclideanSpace ℝ (Fin (6 * g - 6))`.
- `PaperLib.Fuchsian.TeichmullerSpace.IsSimpleMulticurve`: a family of `m` primitive simple closed geodesic elements with pairwise disjoint lift-axis sets at `basepoint hg`.
- `PaperLib.Fuchsian.TeichmullerSpace.instMeasurableSpace`, `PaperLib.Fuchsian.TeichmullerSpace.instBorelSpace`: canonical Borel measurable space on `TeichmullerSpace hg`.
- `PaperLib.Fuchsian.TeichmullerSpace.fnChart`: global Fenchel–Nielsen homeomorphism chart `TeichmullerSpace hg ≃ₜ fnDomain g`.
- `PaperLib.Fuchsian.TeichmullerSpace.teichmullerMeasure`: canonical Fenchel–Nielsen Lebesgue measure on `TeichmullerSpace hg`.

**Main results**

- **Foundations (under standard Lean axioms)**:
- Openness, convexity, nonemptiness, preconnectedness, and connectedness of `fnDomain g`.
- Universal self-intersection collar lower bound for non-simple elements (`two_mul_arsinh_one_le_lengthFn_of_not_isSimpleElt`), `bddBelow_range_lengthFn`, and boundary sharpness witnesses for the identity (`not_isSimpleElt_one`, `range_lengthFn_one`).
- Orientation preservation and continuity of the oriented intersection angle (`angleFn_lt_pi_iff_basepoint`, `angleFn_eq_ite_unorientedAngleFn`, `continuous_angleFn`).
- Simple multicurve predicates, base cases, and sharpness counterexamples (`isSimpleMulticurve_empty`, `isSimpleMulticurve_singleton`, `isSimpleMulticurve_standardCuff`, `not_isSimpleMulticurve_singleton_one`, `not_isSimpleMulticurve_duplicate_standardCuff`, `not_exists_fnHomeomorph_length_one`, `not_exists_fnHomeomorph_length_of_not_isSimpleElt`, `not_exists_fnHomeomorph_length_duplicate_standardCuff`), power homogeneity (`lengthFn_pow`), primitive factorization (`exists_primitive_pow_eq`), and unconditional transverse simple-curve intersection (`buser_exists_simpleElt_axesIntersect_of_ne_one`).
- **Peer-reviewed published pillar (`megatheorem`)**:
- `wolpert_abikoff_fenchelNielsen_multicurve`: Wolpert–Abikoff–Buser real-analytic Fenchel–Nielsen homeomorphism `TeichmullerSpace hg ≃ₜ fnDomain g` adapted to any simple multicurve `c : Fin m → Orientable g 0` (`m ≤ 3 * g - 3`), recording the lengths of `c i` in the first `m` coordinates and making every squared trace `traceSq` real-analytic on `fnDomain g`.
- **Corollaries (`@[megatheorem_corollary]`)**:
- Standard-cuff Fenchel–Nielsen coordinates (`wolpert_fenchelNielsenHomeomorph`) and simple-curve length realization (`abikoff_exists_teichmuller_lengthFn_eq_of_isSimpleElt`).
- Real-analyticity of `traceSq`, `absTrace`, `lengthFn`, `commutatorTraceFn`, `unorientedAngleFn`, and `angleFn` in `fnChart` coordinates.
- Strict positivity on nonempty open sets (`instIsOpenPosMeasureTeichmullerMeasure`), nullity of proper real-analytic zero loci (`ae_ne_zero_of_analyticOnNhd_fnChart`, `ae_forall_ne_zero_of_analyticOnNhd_fnChart`), and Baire density (`dense_sdiff_iUnion_eq_zero_of_analyticOnNhd_fnChart`).
- Full characterization of simple elements via length ranges and infima (`range_lengthFn_eq_Ioi_of_isSimpleElt`, `tendsto_lengthFn_pinch_of_ne_one`, `exists_ne_lengthFn_of_ne_one`, `sInf_lengthFn_eq_zero_iff_isSimpleElt`, `range_lengthFn_eq_Ioi_iff_isSimpleElt`).

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Wolpert 1982](https://doi.org/10.2307/2007011), *The Fenchel-Nielsen Deformation*; [Abikoff 1980](https://doi.org/10.1007/bfb0093614), *The Real Analytic Theory of Teichmüller Space*; [Imayoshi & Taniguchi 1992](https://doi.org/10.1007/978-4-431-68174-8), *An Introduction to Teichmüller Spaces*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*


### Nielsen–Thurston Algebraic Classification, Perron–Frobenius Stretch, and Symplectic Salem Units

`PaperLib.LowDimTopology.MappingClassGroup.NielsenThurstonPerronFrob.PseudoAnosovDilatation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/NielsenThurstonPerronFrob/PseudoAnosovDilatation.lean) · 67 public theorems · 20 definitions · 1,265 lines

Algebraic and spectral theory of pseudo-Anosov train-track transitions under standard Lean axioms (`namespace PaperLib.LowDimTopology.JSJNielsenThurstonAlg`), reusing `Matrix.perronRoot` (`PaperLib.LinearAlgebra.Matrix.PerronReducible`) and `Matrix.symplecticTransvection` (`PaperLib.Algebra.OptimalFactorizationsSymplectic.TransvectionLength`).

**Main declarations**

- **Spectral stretch & algebraic units**: `perronRoot_eq_of_nonneg_mulVec`, `IsSimpleEigenvalue`, `IsDominantEigenvalue`, `IsSelfReciprocalPolynomial`, `IsAlgebraicUnit`, `IsSalem`, `IsSalemUnit`, and `IsPisotUnit`.
- **Nielsen–Thurston classification**: `NielsenThurstonAlgebraicType`, `IsPeriodicTransitionMatrix`, `IsReducibleTransitionMatrix`, `IsPseudoAnosovTrainTrackTransition`, and `NielsenThurstonCertificate`.
- **Perron–Frobenius dilatation**: `one_le_perronRoot_of_isIrreducible_int`, `one_lt_perronRoot_of_isPrimitive_int`, `isPositiveWeight_perron_eigenvector_of_isIrreducible`, and `primitiveTransitionMatrix_perronFrobenius_stretch`.
- **Symplectic self-reciprocity & Salem criteria**: `symplecticGroup_charpoly_isSelfReciprocal`, `isAlgebraicUnit_of_mem_symplecticGroup`, `isSalemUnit_of_isSelfReciprocal_minpoly`, `isPisotUnit_of_mem_symplecticGroup_fin_one`, and `pseudoAnosovDilatation_salemReciprocal_degreeBound`.
- **Positive & negative examples**: `arnoldCatMatrix`, `arnoldCatStretch_pisotUnit_and_inv`, `isPseudoAnosov_arnoldCat_figureEight`, `isPseudoAnosov_threeBranchTrainTrack`, `not_isPseudoAnosov_identity`, `not_isPseudoAnosov_reducible_block`, `pennerGenusTwoMatrix`, and `pennerGenusTwoDilatation_isSalemUnit_and_charpoly`.

**Literature-linked results**

- *theorem, exact match* — Perron–Frobenius spectral radius bounds (ρ ≥ 1 for irreducible, ρ > 1 for primitive integer matrices) and strictly positive Perron eigenvectors. (5 declarations; Seneta 2006)
- *theorem, close match* — Primitive train-track transition matrices induce strictly positive Perron–Frobenius eigenweights and pseudo-Anosov stretch factors > 1. (5 declarations; Penner & Harer 1992)
- *theorem, exact match* — Self-reciprocal characteristic polynomials of symplectic matrices, algebraic unit property, and Pisot/Salem unit criteria for pseudo-Anosov dilatations. (10 declarations; Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992)
- *theorem, close match* — Reciprocal algebraic unit and degree bounds for homological pseudo-Anosov stretch factors. (1 declaration; Fried 1985)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Fathi, Laudenbach & Poénaru 2012](https://doi.org/10.1515/9781400839032), *Thurston's Work on Surfaces*; Seneta 2006, *Non-negative Matrices and Markov Chains*; [Thurston 1988](https://doi.org/10.1090/s0273-0979-1988-15685-6), *On the geometry and dynamics of diffeomorphisms of surfaces*; [Penner & Harer 1992](https://doi.org/10.1515/9781400882458), *Combinatorics of Train Tracks*; [Bertin, Decomps-Guilloux, Grandet-Hugot et al. 1992](https://doi.org/10.1007/978-3-0348-8632-1), *Pisot and Salem Numbers*; [Fried 1985](https://doi.org/10.1017/s0143385700003151), *Growth rate of surface homeomorphisms and flow equivalence*; [Penner 1988](https://doi.org/10.1090/s0002-9947-1988-0930079-9), *A Construction of Pseudo-Anosov Homeomorphisms*


### Hatcher–Lochak–Schneps Pants 2-Complex Simple Connectivity Theorem

`PaperLib.LowDimTopology.MappingClassGroup.PantsSimpleConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/PantsSimpleConnectivity.lean) · 22 public theorems · 6 definitions · 573 lines

Flags: **1 megatheorem** (stated, not proved) · 9 results depend on megatheorems

Establishes the five canonical $2$-cell families (`3S`, `3A`, `5A`, `6AS`, `DC`) of the Hatcher–Thurston pants $2$-complex on a topological space, proves their homeomorphism and mapping-class-group invariance together with the $S^2$ base case and non-compactness sharpness counterexample under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), states the Hatcher–Thurston / Hatcher–Lochak–Schneps simple connectivity theorem for closed orientable topological surfaces as a literature `megatheorem`, and derives standard `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `hatcher_lochak_schneps_simplyConnected_pantsComplex` — Hatcher–Thurston / Hatcher–Lochak–Schneps Pants 2-Complex Simple Connectivity Theorem [Hatcher, Lochak & Schneps 2000; Hatcher & Thurston 1980]

**Main definitions**

- `PaperLib.TopologicalSpace.IsPants3SCell`, `PaperLib.TopologicalSpace.IsPants3ACell`, `PaperLib.TopologicalSpace.IsPants5ACell`, `PaperLib.TopologicalSpace.IsPants6ASCell`, `PaperLib.TopologicalSpace.IsPantsDCCell`: the five elementary $2$-cell boundary walk families (`3S`, `3A`, `5A`, `6AS`, `DC`) in `pantsGraph X`.
- `PaperLib.TopologicalSpace.IsHatcherPantsCell`: the union of the five elementary $2$-cell families on `pantsGraph X`.

**Main results**

- `PaperLib.TopologicalSpace.isPants3SCell_iff`, `PaperLib.TopologicalSpace.isPants3ACell_iff`, `PaperLib.TopologicalSpace.isPants5ACell_iff`, `PaperLib.TopologicalSpace.isPants6ASCell_iff`, `PaperLib.TopologicalSpace.isPantsDCCell_iff`, `PaperLib.TopologicalSpace.isHatcherPantsCell_iff`: defining characterizations of the five cell families and `IsHatcherPantsCell`.
- `PaperLib.TopologicalSpace.isHatcherPantsCell_map_congrIso`, `PaperLib.TopologicalSpace.isHatcherPantsCell_map_congrIso_iff`, `PaperLib.TopologicalSpace.isHatcherPantsCell_map_smulIso`, `PaperLib.TopologicalSpace.isHatcherPantsCell_map_smulIso_iff`, `PaperLib.TopologicalSpace.isRelSimplyConnected_pantsGraph_of_homeomorph_iff`: homeomorphism and mapping-class-group invariance of `IsHatcherPantsCell` and of pants $2$-complex simple connectivity.
- `PaperLib.TopologicalSpace.isRelSimplyConnected_pantsGraph_sphere_two`, `PaperLib.TopologicalSpace.not_isRelSimplyConnected_pantsGraph_sigma_torus`: base case $g = 0$ ($S^2$) and non-compactness sharpness counterexample ($\bigsqcup_{n \in \mathbb{N}} T^2$) under standard Lean axioms.
- `PaperLib.TopologicalSpace.hatcher_lochak_schneps_simplyConnected_pantsComplex`: Hatcher–Thurston / Hatcher–Lochak–Schneps simple connectivity of the pants $2$-complex (`megatheorem`).
- `PaperLib.TopologicalSpace.relHomotopic_nil_pantsGraph`, `PaperLib.TopologicalSpace.relHomotopic_pantsGraph_of_same_endpoints`, `PaperLib.TopologicalSpace.subsingleton_relHomotopyClass_pantsGraph`, `PaperLib.TopologicalSpace.nonempty_relHomotopyClass_pantsGraph`, `PaperLib.TopologicalSpace.unique_relHomotopyClass_pantsGraph`, `PaperLib.TopologicalSpace.subsingleton_relFundamentalGroup_pantsGraph`, `PaperLib.TopologicalSpace.isRelSimplyConnected_pantsGraph_of_homeomorph`, `PaperLib.TopologicalSpace.isRelSimplyConnected_pantsGraph_torus`, `PaperLib.TopologicalSpace.relHomotopic_nil_pantsGraph_torus`: `@[megatheorem_corollary]` consequences.

**Literature-linked results**

- *theorem, exact match* — Literature megatheorem stating Hatcher–Thurston (1980, Appendix) / Hatcher–Lochak–Schneps (2000) simple connectivity of the pants 2-complex on any closed orientable topological surface. (1 declaration; Hatcher, Lochak & Schneps 2000; Hatcher & Thurston 1980)
- *theorem, close match* — Proves 2-cell characterizations, homeomorphism and mapping-class-group invariance, S^2 base case, non-compactness sharpness, and corollaries of Hatcher–Lochak–Schneps simple connectivity. (22 declarations; Hatcher, Lochak & Schneps 2000; Hatcher & Thurston 1980)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Fathi, Laudenbach & Poénaru 2012](https://doi.org/10.1515/9781400839032), *Thurston's Work on Surfaces*; [Margalit 2004](https://doi.org/10.1215/s0012-7094-04-12133-5), *Automorphisms of the pants complex*; [Hatcher, Lochak & Schneps 2000](https://doi.org/10.1515/crll.2000.028), *On the Teichmüller tower of mapping class groups*; [Hatcher & Thurston 1980](https://doi.org/10.1016/0040-9383(80)90009-9), *A presentation for the mapping class group of a closed orientable surface*


### Relative Puncture Arcs, Homotopy Classes, and Mapping-Class Actions

`PaperLib.LowDimTopology.MappingClassGroup.PunctureArcHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/PunctureArcHomotopy.lean) · 70 public theorems · 22 definitions · 1,161 lines

General point-set-topological theory of relative puncture arcs, their relative homotopy classes, actions of the relative mapping class group `Homeomorph.RelMappingClassGroup X Y` on fundamental groups and puncture-arc classes, loop–arc concatenation with equivariance, and a concrete non-homotopic half-plane separation witness on `OnePoint ℂ`:

1. **Relative puncture arcs and homotopy classes** (`PunctureArc`, `AreRelHomotopicPunctureArcs`, `punctureArcSetoid`, `RelPathHomotopyClass`): paths in a topological space `X` whose interiors avoid a puncture locus `S : Set X`, functorial under homeomorphisms `X ≃ₜ Y`, closed under reversal, and receiving a canonical map `puncturedLoopClass` from `FundamentalGroup (↥Sᶜ) ⟨a, ha⟩`.
2. **Puncture-arc classes, mapping-class actions, and loop–arc concatenation** (`PunctureArcClass`, `loopClass`, `mcgActLoopHom`, `mcgActLoop`, `mcgActArc`, `concatLoopArc`): actions of `Homeomorph.RelMappingClassGroup X Y` on `FundamentalGroup (↥Sᶜ) ⟨x₀, hx₀⟩` and `PunctureArcClass S x₀` when `S ⊆ Y` and `x₀ ∈ Y`, together with associative and equivariant concatenation of loops with puncture arcs.
3. **Concrete non-homotopic witness on `OnePoint ℂ`** (`extendedRealAxis`, `upperHalfPunctureArc`, `lowerHalfPunctureArc`, `not_areRelHomotopicPunctureArcs_upper_lower`, `relPathHomotopyClass_upper_ne_lower`): upper and lower half-plane arcs from `0` to `0` avoiding `extendedRealAxis` represent distinct relative homotopy classes.

**Main definitions**

- `PaperLib.LowDimTopology.MappingClassGroup.PunctureArc`, `PaperLib.LowDimTopology.MappingClassGroup.PunctureArc.refl`, `PaperLib.LowDimTopology.MappingClassGroup.PunctureArc.symm`, `PaperLib.LowDimTopology.MappingClassGroup.PunctureArc.map`
- `PaperLib.LowDimTopology.MappingClassGroup.AreRelHomotopicPunctureArcs`, `PaperLib.LowDimTopology.MappingClassGroup.punctureArcSetoid`, `PaperLib.LowDimTopology.MappingClassGroup.RelPathHomotopyClass`, `PaperLib.LowDimTopology.MappingClassGroup.puncturedLoopClass`
- `PaperLib.LowDimTopology.MappingClassGroup.PunctureArcClass`, `PaperLib.LowDimTopology.MappingClassGroup.PunctureArcClass.ofArc`, `PaperLib.LowDimTopology.MappingClassGroup.loopClass`, `PaperLib.LowDimTopology.MappingClassGroup.mcgActLoopHom`, `PaperLib.LowDimTopology.MappingClassGroup.mcgActLoop`, `PaperLib.LowDimTopology.MappingClassGroup.mcgActArc`, `PaperLib.LowDimTopology.MappingClassGroup.concatLoopArc`
- `PaperLib.LowDimTopology.MappingClassGroup.extendedRealAxis`, `PaperLib.LowDimTopology.MappingClassGroup.upperHalfPunctureArc`, `PaperLib.LowDimTopology.MappingClassGroup.lowerHalfPunctureArc`

**Main results**

- `PaperLib.LowDimTopology.MappingClassGroup.AreRelHomotopicPunctureArcs.refl`, `PaperLib.LowDimTopology.MappingClassGroup.AreRelHomotopicPunctureArcs.symm`, `PaperLib.LowDimTopology.MappingClassGroup.AreRelHomotopicPunctureArcs.trans`, `PaperLib.LowDimTopology.MappingClassGroup.AreRelHomotopicPunctureArcs.map`, `PaperLib.LowDimTopology.MappingClassGroup.AreRelHomotopicPunctureArcs.symm_arc`
- `PaperLib.LowDimTopology.MappingClassGroup.RelPathHomotopyClass.symm_symm`, `PaperLib.LowDimTopology.MappingClassGroup.RelPathHomotopyClass.mk_eq_of_pathHomotopic`, `PaperLib.LowDimTopology.MappingClassGroup.puncturedLoopClass_one`
- `PaperLib.LowDimTopology.MappingClassGroup.mcgActLoop_one`, `PaperLib.LowDimTopology.MappingClassGroup.mcgActLoop_mul`, `PaperLib.LowDimTopology.MappingClassGroup.mcgActLoop_map_mul`, `PaperLib.LowDimTopology.MappingClassGroup.mcgActArc_one`, `PaperLib.LowDimTopology.MappingClassGroup.mcgActArc_mul`, `PaperLib.LowDimTopology.MappingClassGroup.concatLoopArc_one`, `PaperLib.LowDimTopology.MappingClassGroup.concatLoopArc_mul`, `PaperLib.LowDimTopology.MappingClassGroup.mcgActArc_concatLoopArc`
- `PaperLib.LowDimTopology.MappingClassGroup.not_areRelHomotopicPunctureArcs_upper_lower`, `PaperLib.LowDimTopology.MappingClassGroup.relPathHomotopyClass_upper_ne_lower`

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*


### Innermost Seam Bigon Disjointness

`PaperLib.LowDimTopology.MappingClassGroup.SeamInnermostBigon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/SeamInnermostBigon.lean) · 7 public theorems · 2 definitions · 1,391 lines

This module upgrades a `≺`-minimal weak seam bigon `(g₀, t₁, t₂)` (from `SeamWeakBigon`) to a completely innermost seam bigon and proves existence under standard Lean axioms.

**Main definitions**

- `PaperLib.LowDimTopology.MappingClassGroup.IsEquivariantSeamDomain`: bundles the equivariance, Klein-interior convexity, obstacle-escape, open-seam, endpoint-exit, and `G`-disjointness hypotheses on `(G, P_ext, M, m, L_m, w₀, η)`.
- `PaperLib.LowDimTopology.MappingClassGroup.isEquivariantSeamDomain_iff`: 12-conjunct characterization of `IsEquivariantSeamDomain`.
- `PaperLib.LowDimTopology.MappingClassGroup.IsInnermostSeamBigon`: bundles all nine ambient separation, half-plane orientation, and disjointness conditions for an innermost seam bigon `(g₀, t₁, t₂, flip)`.
- `PaperLib.LowDimTopology.MappingClassGroup.isInnermostSeamBigon_iff`: 9-conjunct characterization of `IsInnermostSeamBigon`.

**Main results**

- `PaperLib.LowDimTopology.MappingClassGroup.minimal_seamBigon_disjoint_geodesic_interior`: the interior of a minimal weak seam bigon misses every `G`-translate of `geodesicLine m`.
- `minimal_seamBigon_openArc_disjoint_geodesic_and_halfPlane` (in `PaperLib.LowDimTopology.MappingClassGroup`): the open seam arc misses every `G`-translate of `geodesicLine m` and enters a single open half-plane of `chordToVertical (g₀ * m) flip`.
- `PaperLib.LowDimTopology.MappingClassGroup.minimal_seamBigon_disjoint_curve_interior`: the interior of a minimal weak seam bigon misses every `G`-translate of the image seam curve.
- `PaperLib.LowDimTopology.MappingClassGroup.isInnermostSeamBigon_of_minimal`: every minimal weak seam bigon admits a flag `flip : Bool` satisfying `IsInnermostSeamBigon`.
- `PaperLib.LowDimTopology.MappingClassGroup.exists_innermost_seam_bigon`: whenever `seamCrossings G m L_m w₀ η f` is nonempty and `G` is discrete, produces an innermost seam bigon `(g₀, t₁, t₂, flip)`.

**Literature-linked results**

- *theorem, close match* — Equivariant seam domains, innermost weak-bigon extraction, ambient separation, and disjointness for orthogeodesic seams on hyperbolic surfaces. (9 declarations; Epstein 1966; Baer 1928; Farb & Margalit 2011; Moise 1977)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Epstein 1966](https://doi.org/10.1007/bf02392203), *Curves on 2-manifolds and isotopies*; [Baer 1928](https://doi.org/10.1515/crll.1928.159.101), *Isotopie von Kurven auf orientierbaren, geschlossenen Flächen und ihr Zusammenhang mit der topologischen Deformation der Flächen.*


### Filling Systems of Simple Closed Curves and Transverse Axis Intersections

`PaperLib.LowDimTopology.MappingClassGroup.SimpleCurveIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/SimpleCurveIntersection.lean) · 1 public theorems · 3 definitions · 351 lines

Unconditional standard-Lean-axioms proof that every nontrivial `a : Orientable g 0` (`g ≥ 2`) on a closed orientable hyperbolic surface transversely intersects some essential simple closed curve (`exists_simpleElt_axesIntersect_of_ne_one`).

**Main results**

- `PaperLib.Fuchsian.TeichmullerSpace.exists_simpleElt_axesIntersect_of_ne_one`: filling-network intersection theorem at any marked hyperbolic structure `X : TeichmullerSpace hg`.
- * (`\label{sec:simple-curve-intersection}`, `\label{subsec:filling-network}`).

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*


### Bordered and Punctured Surface Euler Invariants and Schottky Doubling

`PaperLib.LowDimTopology.MappingClassGroup.SurfaceMappingClass.BorderedEulerDouble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/SurfaceMappingClass/BorderedEulerDouble.lean) · 41 public theorems · 5 definitions · 431 lines

This module develops bordered and punctured surface Euler invariants, pair-of-pants Euler additivity, and topological Schottky doubling on top of `TopologicalSpace.surfaceComplexity` (`PaperLib.GroupTheory.HyperbolicProjectionHierarchy.SurfaceTopology.Defs`), `TauCeti.SurfaceGroup.Orientable.eulerChar` (`TauCeti.GroupTheory.SurfaceGroup.Basic`), and `TauCeti.UpperHalfPlane.HyperbolicSurface` (`PaperLib.Topology.SurfaceMappingClass.HyperbolicRealization`), under standard Lean axioms (`namespace PaperLib.LowDimTopology`):

- **Bordered and punctured Euler invariants**: `borderedEulerChar` ($\chi(\Sigma_{g,b}) = 2 - 2g - b$) and `puncturedBorderedEulerChar` ($\chi(S_{g,n,b}) = 2 - 2g - n - b$), monotonicity and upper bound $\chi \le 2$, specialization at $n = 0$ and $b = 0$, and bridges to `TauCeti.SurfaceGroup.Orientable.eulerChar`.
- **Negative Euler type and modular complexity**: `IsNegativeEulerType`, `IsNegativePuncturedEulerType`, non-abelianness of the orientable surface group (`IsNegativeEulerType.not_isMulCommutative_orientable`), exhaustive classification of non-hyperbolic types (`not_isNegativeEulerType_iff`, `isNegativeEulerType_iff_cases`), pair-of-pants Euler decomposition (`pants_count_mul_borderedEulerChar`), and bridges to `TopologicalSpace.surfaceComplexity` (`puncturedBorderedEulerChar_add_surfaceComplexity`, `isNegativePuncturedEulerType_of_two_le_surfaceComplexity`).
- **Schottky doubling**: `schottkyDoubleGenus` ($g_{\mathrm{double}}(g, b) = 2g + b - 1$), Euler doubling identities (`borderedEulerChar_schottkyDouble`, `puncturedBorderedEulerChar_schottkyDouble`), genus threshold `two_le_schottkyDoubleGenus_iff`, and closed hyperbolic Riemann surface realization `eulerChar_schottkyDoubleSurface`.

**Main definitions**

- `PaperLib.LowDimTopology.borderedEulerChar`
- `PaperLib.LowDimTopology.puncturedBorderedEulerChar`
- `PaperLib.LowDimTopology.IsNegativeEulerType`
- `PaperLib.LowDimTopology.IsNegativePuncturedEulerType`
- `PaperLib.LowDimTopology.schottkyDoubleGenus`

**Main results**

- `PaperLib.LowDimTopology.borderedEulerChar_eq_orientable_eulerChar`, `PaperLib.LowDimTopology.puncturedBorderedEulerChar_eq_orientable_eulerChar`, `PaperLib.LowDimTopology.borderedEulerChar_le_borderedEulerChar`, `PaperLib.LowDimTopology.puncturedBorderedEulerChar_le_puncturedBorderedEulerChar`
- `PaperLib.LowDimTopology.not_isNegativeEulerType_iff`, `PaperLib.LowDimTopology.isNegativeEulerType_iff_cases`, `PaperLib.LowDimTopology.IsNegativeEulerType.not_isMulCommutative_orientable`, `PaperLib.LowDimTopology.pants_count_mul_borderedEulerChar`, `PaperLib.LowDimTopology.puncturedBorderedEulerChar_add_surfaceComplexity`, `PaperLib.LowDimTopology.isNegativePuncturedEulerType_of_two_le_surfaceComplexity`
- `PaperLib.LowDimTopology.borderedEulerChar_schottkyDouble`, `PaperLib.LowDimTopology.puncturedBorderedEulerChar_schottkyDouble`, `PaperLib.LowDimTopology.two_le_schottkyDoubleGenus_iff`, `PaperLib.LowDimTopology.eulerChar_schottkyDoubleSurface`

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Proper Embedded Arcs, Essential Arc Classes, Arc Graphs, and Ideal Triangulations

`PaperLib.LowDimTopology.MappingClassGroup.SurfaceMappingClass.ProperArcGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/SurfaceMappingClass/ProperArcGraph.lean) · 55 public theorems · 21 definitions · 1,125 lines

Combinatorial and topological proper-arc infrastructure for bordered and punctured surfaces, proved under standard Lean axioms:

- **Proper and essential arcs** (`TopologicalSpace.IsProperArc`, `TopologicalSpace.IsBoundaryParallelArc`, `TopologicalSpace.IsEssentialProperArc`, `TopologicalSpace.IsEssentialProperArcSet`), with homeomorphism transport and invariance.
- **Essential arc classes and relative mapping class action** (`TopologicalSpace.IsRelAmbientlyIsotopicSet`, `TopologicalSpace.essentialArcSetoid`, `TopologicalSpace.EssentialArcClass`, `TopologicalSpace.EssentialArcClass.congr`, `TopologicalSpace.EssentialArcClass.instMulActionRelMappingClassGroup`).
- **Interior geometric intersection numbers, arc graphs, and ideal triangulations** (`TopologicalSpace.arcIntersectionNum`, `TopologicalSpace.arcGraph`, `TopologicalSpace.arcGraphCongrIso`, `TopologicalSpace.arcGraphSmulIso`, `TopologicalSpace.IsIdealTriangulation`).
- **Compact annulus witnesses** (`TopologicalSpace.annulusBoundaryUTurnArc`, `TopologicalSpace.annulusArcClass`, `TopologicalSpace.annulusArcClass_injective`, `TopologicalSpace.annulusTwistHom_smul_annulusArcClass_ne`, `TopologicalSpace.annulusArcGraphHom`, `TopologicalSpace.annulusArcGraphEmb`): proper U-turn boundary-parallelism, fixed-point-free Dehn-twist action, and a genuine simple-graph embedding of the annular spanning-arc tree into the annular arc graph.

**Main declarations**

- `TopologicalSpace.IsProperArc`, `TopologicalSpace.IsBoundaryParallelArc`, `TopologicalSpace.IsEssentialProperArc`, `TopologicalSpace.EssentialArcClass`, `TopologicalSpace.arcIntersectionNum`, `TopologicalSpace.arcGraph`, `TopologicalSpace.IsIdealTriangulation`
- `TopologicalSpace.annulusBoundaryUTurnArc`, `TopologicalSpace.isProperArc_and_not_isEssentialProperArc_annulusBoundaryUTurnArc`, `TopologicalSpace.annulusArcClass`, `TopologicalSpace.annulusArcClass_injective`, `TopologicalSpace.annulusTwistHom_smul_annulusArcClass_ne`, `TopologicalSpace.annulusArcGraphHom`, `TopologicalSpace.annulusArcGraphEmb`

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Harer 1985](https://doi.org/10.2307/1971172), *Stability of the Homology of the Mapping Class Groups of Orientable Surfaces*; [Hatcher 1991](https://doi.org/10.1016/0166-8641(91)90050-v), *On triangulations of surfaces*; [Fomin, Shapiro & Thurston 2008](https://doi.org/10.1007/s11511-008-0030-7), *Cluster algebras and triangulated surfaces. Part I: Cluster complexes*; [Masur & Schleimer 2012](https://doi.org/10.1090/s0894-0347-2012-00742-5), *The geometry of the disk complex*


### Combinatorial Smooth Train Tracks, Transverse Weight Cones, and Elementary Splits

`PaperLib.LowDimTopology.MappingClassGroup.SurfaceMappingClass.TrainTrack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/SurfaceMappingClass/TrainTrack.lean) · 57 public theorems · 13 definitions · 581 lines

Combinatorial smooth train tracks, transverse weight cones $\mathcal{W}(\tau)$, and elementary splits under standard Lean axioms (`namespace PaperLib.LowDimTopology`):

- **Train tracks and smoothness**: `PaperLib.LowDimTopology.TrainTrack` on switch type `V` and branch type `B`, non-degenerate smoothness `PaperLib.LowDimTopology.TrainTrack.IsSmooth`, and elementary splits `PaperLib.LowDimTopology.TrainTrack.split` with induced weight map `PaperLib.LowDimTopology.TrainTrack.splitWeightLinearMap`.
- **Switch conservation and pointed weight cones**: `PaperLib.LowDimTopology.TrainTrack.switchBalanceLinearMap`, `PaperLib.LowDimTopology.TrainTrack.switchSubspace`, pointed transverse weight cone `PaperLib.LowDimTopology.TrainTrack.weightCone` (convexity `convex_weightCone`, closedness `isClosed_weightCone`, salience `eq_zero_of_mem_weightCone_of_neg_mem`), strictly positive weights `PaperLib.LowDimTopology.TrainTrack.IsPositiveWeight`, recurrence `PaperLib.LowDimTopology.TrainTrack.IsRecurrent`, and split conservation `PaperLib.LowDimTopology.TrainTrack.switchBalanceLinearMap_split`, `PaperLib.LowDimTopology.TrainTrack.splitWeightLinearMap_mem_weightCone`.
- **Canonical recurrence dichotomy examples**: smooth recurrent `PaperLib.LowDimTopology.figureEightTrainTrack` (`isSmooth_figureEightTrainTrack`, `finrank_switchSubspace_figureEightTrainTrack`, `isRecurrent_figureEightTrainTrack`) and smooth non-recurrent `PaperLib.LowDimTopology.tadpoleTrainTrack` (`isSmooth_tadpoleTrainTrack`, `not_isRecurrent_tadpoleTrainTrack`).

**Main definitions**

- `PaperLib.LowDimTopology.TrainTrack`, `PaperLib.LowDimTopology.TrainTrack.IsSmooth`, `PaperLib.LowDimTopology.TrainTrack.split`, `PaperLib.LowDimTopology.TrainTrack.splitWeightLinearMap`, `PaperLib.LowDimTopology.TrainTrack.incomingWeight`, `PaperLib.LowDimTopology.TrainTrack.outgoingWeight`, `PaperLib.LowDimTopology.TrainTrack.switchBalanceLinearMap`, `PaperLib.LowDimTopology.TrainTrack.switchSubspace`, `PaperLib.LowDimTopology.TrainTrack.weightCone`, `PaperLib.LowDimTopology.TrainTrack.IsPositiveWeight`, `PaperLib.LowDimTopology.TrainTrack.IsRecurrent`
- `PaperLib.LowDimTopology.figureEightTrainTrack`, `PaperLib.LowDimTopology.tadpoleTrainTrack`

**Main results**

- `PaperLib.LowDimTopology.TrainTrack.convex_weightCone`, `PaperLib.LowDimTopology.TrainTrack.isClosed_weightCone`, `PaperLib.LowDimTopology.TrainTrack.eq_zero_of_mem_weightCone_of_neg_mem`, `PaperLib.LowDimTopology.TrainTrack.switchBalanceLinearMap_split`, `PaperLib.LowDimTopology.TrainTrack.splitWeightLinearMap_mem_weightCone`
- `PaperLib.LowDimTopology.isSmooth_figureEightTrainTrack`, `PaperLib.LowDimTopology.finrank_switchSubspace_figureEightTrainTrack`, `PaperLib.LowDimTopology.isRecurrent_figureEightTrainTrack`, `PaperLib.LowDimTopology.isSmooth_tadpoleTrainTrack`, `PaperLib.LowDimTopology.not_isRecurrent_tadpoleTrainTrack`

**Sources**: [Penner & Harer 1992](https://doi.org/10.1515/9781400882458), *Combinatorics of Train Tracks*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Thurston 1988](https://doi.org/10.1090/s0273-0979-1988-15685-6), *On the geometry and dynamics of diffeomorphisms of surfaces*


