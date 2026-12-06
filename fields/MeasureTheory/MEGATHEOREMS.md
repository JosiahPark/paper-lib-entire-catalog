# Megatheorems in PaperLib/MeasureTheory

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **7** in `PaperLib/MeasureTheory`, with **25** tagged corollaries across 6 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Euclidean Configuration

- **Ou–Taylor pinned tree edge-length Hausdorff-dimension threshold theorem** — `ou_taylor_pinned_tree_positive_measure` in [`PaperLib.MeasureTheory.EuclideanConfiguration.OuTaylorTree`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/EuclideanConfiguration/OuTaylorTree.lean). Sources: [Ou & Taylor 2022](https://doi.org/10.1512/iumj.2022.71.9054)

## Geometric

- **Esmayli–Hajłasz Qualitative Tree Factorization Theorem** — `esmayliHajlasz_tree_factorization` in [`PaperLib.MeasureTheory.Geometric.MappingContent.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Geometric/MappingContent/Pillars.lean). Sources: [Esmayli & Hajłasz 2022](https://doi.org/10.1112/jlms.12644)
- **David–Schul Projected Hard Sard Decomposition Theorem** — `davidSchul_projected_hardSard_decomposition` in [`PaperLib.MeasureTheory.Geometric.MappingContent.Pillars`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Geometric/MappingContent/Pillars.lean). Sources: [David & Schul 2023](https://doi.org/10.1090/tran/8930)
- **Shen's Theorem on the Weierstrass Cosine Graph** — `shen_dimH_graph_weierstrassCos` in [`PaperLib.MeasureTheory.Geometric.WeierstrassGraphDimension`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Geometric/WeierstrassGraphDimension.lean). Sources: [Shen 2017](https://doi.org/10.1007/s00209-017-1949-1)

## Integral

- **Local sharp Young inequality on connected Lie groups (interior exponents)** — `bbbf_local_young_connected_interior` in [`PaperLib.MeasureTheory.Integral.LocalYoungLie`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/LocalYoungLie.lean). Sources: [Bennett, Bez, Buschenhenke et al. 2020](https://doi.org/10.1215/00127094-2020-0027)

## Measure

- **Ziegler's large-scale Euclidean configuration theorem** — `ziegler_large_scale_configurations` in [`PaperLib.MeasureTheory.Measure.EuclideanConfiguration.Ziegler`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Measure/EuclideanConfiguration/Ziegler.lean). Sources: [Ziegler 2006](https://doi.org/10.1007/bf02789447)

## Radial Projection

- **Orponen–Shmerkin–Wang two-set higher-dimensional radial projection theorem** — `orponen_shmerkin_wang_radialProj_twoSet` in [`PaperLib.MeasureTheory.RadialProjection.OrponenShmerkinWang`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/RadialProjection/OrponenShmerkinWang.lean). Sources: [Orponen, Shmerkin & Wang 2024](https://doi.org/10.1007/s00039-024-00660-3); [Mattila 1995](https://doi.org/10.1017/cbo9780511623813)
