# Megatheorems in PaperLib/Topology

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **18** in `PaperLib/Topology`, with **215** tagged corollaries across 29 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Algebra

- **Poór–Rinot ZFC Shelah-group existence theorem** — `exists_poor_rinot_shelah_group` in [`PaperLib.Topology.Algebra.IntrinsicTopology.Shelah`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Algebra/IntrinsicTopology/Shelah.lean). Sources: [Poór & Rinot 2025](https://doi.org/10.1017/fmp.2025.5)

## Borsuk Ulam

- **Equivariant Zero-Existence Theorem on Stiefel Manifolds via the Borel Ideal** — `stiefel_equivariant_zero_of_notMem_borelIdeal` in [`PaperLib.Topology.BorsukUlam.HyperoctahedralZero`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/HyperoctahedralZero.lean). Sources: [Blagojević & Karasev 2012](https://doi.org/10.48550/arxiv.1011.0869); [Borel 1953](https://doi.org/10.2307/1969728); [Quillen 1971](https://doi.org/10.2307/1970770); [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826)

## Cardinal

- **Unified Dow–Balogh Proper Two-Step Cover-Escaping $\omega_1$-Injection Theorem** — `dow_balogh_exists_proper_twoStep_continuousInj_omegaOne_escaping` in [`PaperLib.Topology.Cardinal.ForcedGroundTopology`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/ForcedGroundTopology.lean). Sources: [Dow 1988](https://zbmath.org/?q=an:0696.03024); [Balogh 1989](https://doi.org/10.1090/s0002-9939-1989-0930252-6)
- **Dow's Relative Consistency of a Dow Compactum** — `dow_exists_ma_continuum_aleph_two_dowCompactum` in [`PaperLib.Topology.Cardinal.ModelDowCompactum`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Cardinal/ModelDowCompactum.lean). Sources: [Dow 2016](https://doi.org/10.1016/j.topol.2015.10.016)

## Connected

- **Bing–Jones Existence of the Circle of Pseudo-Arcs** — `exists_circleOfPseudoArcs` in [`PaperLib.Topology.Connected.PseudoArcCircle`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Connected/PseudoArcCircle.lean). Sources: [Bing & Jones 1959](https://doi.org/10.1090/s0002-9947-1959-0100823-3)

## Locally Compact Group Lie

- **Global Iwasawa Decomposition for Connected Semisimple Lie Groups with Finite Center** — `knapp_iwasawa_semisimple_finite_center` in [`PaperLib.Topology.LocallyCompactGroupLie.MalcevIwasawa`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LocallyCompactGroupLie/MalcevIwasawa.lean). Sources: [Iwasawa 1949](https://doi.org/10.2307/1969548); [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0); [Hilgert & Neeb 2012](https://doi.org/10.1007/978-0-387-84794-8)

## Manifold

- **Smooth Euclidean stabilization of contractible manifolds (`n ≠ 3`)** — `mcmillan_stallings_contractible_stabilization` in [`PaperLib.Topology.Manifold.ContractibleStabilization`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/ContractibleStabilization.lean). Sources: [Stallings 1962](https://doi.org/10.1017/s0305004100036756); [Munkres 1960](https://doi.org/10.2307/1970228); [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6); [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5)
- **Furuta's `10/8` Theorem** — `furuta_ten_eighths_bound` in [`PaperLib.Topology.Manifold.FourManifoldBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/FourManifoldBounds.lean). Sources: [Furuta 2001](https://doi.org/10.4310/mrl.2001.v8.n3.a5)
- **Thurston–Perelman Geometrization Theorem (Prime–JSJ–Thurston-8-Geometries Decomposition)** — `perelman_prime_jsj_geometrization` in [`PaperLib.Topology.Manifold.GeometrizationDecomposition`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/GeometrizationDecomposition.lean). Sources: [Kneser 1929](https://zbmath.org/2570474); [Milnor 1962](https://doi.org/10.2307/2372800); [Jaco & Shalen 1979](https://doi.org/10.1090/memo/0220); [Johannson 1979](https://doi.org/10.1007/bfb0085406); [Cao & Zhu 2006](https://doi.org/10.4310/ajm.2006.v10.n2.a2)
- **Generalized Topological Poincaré Theorem in dimensions `n ≥ 5`** — `smale_newman_poincare_homeomorph` in [`PaperLib.Topology.Manifold.HighDimPoincare`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/HighDimPoincare.lean). Sources: [Smale 1961](https://doi.org/10.2307/1970239); [Newman 1966](https://doi.org/10.2307/1970460)
- **Koshino's Theorem on Uniformly Continuous Functions in $L^p$** — `koshino_unifContLp_homeomorph` in [`PaperLib.Topology.Manifold.KoshinoUniformContinuous`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/KoshinoUniformContinuous.lean). Sources: [Koshino 2020](https://doi.org/10.1016/j.topol.2020.107303); [Cauty 1991](https://doi.org/10.4064/fm-139-1-23-36)
- **Turaev--Perelman closed orientable `3`-manifold topological $h$-cobordism rigidity** — `turaev_perelman_hcobordism_rigidity` in [`PaperLib.Topology.Manifold.Stabilization.CobordismRigidity`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/Stabilization/CobordismRigidity.lean). Sources: [Perelman 2003](https://doi.org/10.48550/arxiv.math/0303109); [Kleiner & Lott 2008](https://doi.org/10.2140/gt.2008.12.2587); [Aschenbrenner, Friedl & Wilton 2015](https://doi.org/10.4171/154); [Scott 1983](https://doi.org/10.1112/blms/15.5.401)
- **Toruńczyk's unified characterization of Polish model absolute retracts** — `torunczyk_polish_ar_homeomorph` in [`PaperLib.Topology.Manifold.TorunczykCharacterization`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Manifold/TorunczykCharacterization.lean). Sources: [Toruńczyk 1980](https://doi.org/10.4064/fm-106-1-31-40); [Toruńczyk 1981](https://doi.org/10.4064/fm-111-3-247-262); [Sakai 2020](https://doi.org/10.1007/978-981-15-7575-4)

## Manifold Stabilization

- **Radó--Moise--Munkres low-dimensional smoothing and smooth structure uniqueness (`n ≤ 3`)** — `moise_munkres_smooth_uniqueness` in [`PaperLib.Topology.ManifoldStabilization.MoiseMunkresUniqueness`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ManifoldStabilization/MoiseMunkresUniqueness.lean). Sources: [Moise 1952](https://doi.org/10.2307/1969769); [Munkres 1960](https://doi.org/10.2307/1970228); [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6); [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505)

## Projective Configuration

- **Cerf wall-crossing completeness in `dim_ℝ W = 3`** — `wallCrossingHomotopic_of_toPath_homotopic` in [`PaperLib.Topology.ProjectiveConfiguration.Transversality`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ProjectiveConfiguration/Transversality.lean). Sources: [Manturov & Nikonov 2015](https://doi.org/10.1142/s0218216515410096); [Cerf 1970](https://doi.org/10.1007/bf02684687)

## Surface

- **Kerékjártó–Richards Classification of Orientable Surfaces** — `kerekjarto_richards_classification` in [`PaperLib.Topology.Surface.NoncompactClassification`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Surface/NoncompactClassification.lean). Sources: [Richards 1963](https://doi.org/10.1090/s0002-9947-1963-0143186-0); [von Kerékjártó 1923](https://doi.org/10.1007/978-3-642-50825-7)

## Surface Mapping Class

- **$2g$-Chain Relation, Normal Generation, Finite Generation, and Abelianization** — `chain_relation_and_abelianization` in [`PaperLib.Topology.SurfaceMappingClass.Bordered.Structure`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/Bordered/Structure.lean). Sources: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049); [Humphries 1979](https://doi.org/10.1007/bfb0063188); [Powell 1978](https://doi.org/10.1090/s0002-9939-1978-0494115-8); [Harer 1983](https://doi.org/10.1007/bf01389321); [Korkmaz 2002](https://arxiv.org/abs/math/0307111)

## Topological Group

- **Malcev--Iwasawa Structure Theorem for Connected Locally Compact Groups** — `malcev_iwasawa_connected_locallyCompact` in [`PaperLib.Topology.TopologicalGroup.MalcevIwasawaStructure`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/TopologicalGroup/MalcevIwasawaStructure.lean). Sources: [Malcev 1945](https://openalex.org/W2625933143); [Iwasawa 1949](https://doi.org/10.2307/1969548); [Montgomery & Zippin 1955](https://openalex.org/W2012588304); [Hilgert & Neeb 2012](https://doi.org/10.1007/978-0-387-84794-8); [Tao 2014](https://doi.org/10.1090/gsm/153)
