# Cube Category

Area `PaperLib.AlgebraicTopology.CubeCategory` of DeepMind's PaperLib: 7 modules, 96 public theorems, 134 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cobar` | 3 | Site-Indexed Cobar Modality and Presheaf Homotopies |
| `CobarModality` | 6 | Cobar Homotopy Coherence, Modality Idempotence, and Constant Diagrams |
| `CobarStrictify` | 1 | Kan Closure and Strictified Cobar Morphisms |
| `Defs` | 49 | The Cube Category and Eilenberg–Zilber Factorization |
| `Kan` | 12 | Cubical Sets, Kan Homotopy Sets, Path Combinators, and Setoid Nerves |
| `PathGroupoid` | 21 | Iterated Boundary and Open-Box Sections and Natural Path Combinators |
| `Reedy` | 4 | Eilenberg–Zilber Cell Decomposition and Reedy Natural Sections |

### Site-Indexed Cobar Modality and Presheaf Homotopies

`PaperLib.AlgebraicTopology.CubeCategory.Cobar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CubeCategory/Cobar.lean) · 3 public theorems · 22 definitions · 708 lines

This module constructs the site-indexed cobar endofunctor `CategoryTheory.CubeSet.cobar` on cubical diagrams `C ⥤ CubeSet.{u}` along any functor `ι : S ⥤ C` from a small category `S`, together with its natural unit `cobarUnit`, site and levelwise evaluations `cobarSiteEval` and `cobarEval`, natural diagram homotopies `PresheafHomotopy`, and the cobar modality predicate `IsCobarModal`.

**Main declarations**

- `CategoryTheory.CubeSet.CobarChain`, `CategoryTheory.CubeSet.CobarCut`, `CategoryTheory.CubeSet.CobarIndex`, `CategoryTheory.CubeSet.CobarCell`: composable site chains, chain cuts and contractions, cobar indices, and cobar cells.
- `CategoryTheory.CubeSet.cobar`, `CategoryTheory.CubeSet.cobarUnit`, `CategoryTheory.CubeSet.cobarSiteEval`, `CategoryTheory.CubeSet.cobarEval`: the site-indexed cobar endofunctor, its natural unit, and levelwise evaluations.
- `CategoryTheory.CubeSet.PresheafHomotopy`, `CategoryTheory.CubeSet.IsCobarModal`: natural homotopies of cubical diagrams and cobar-modal diagrams.

**Sources**: [Bousfield & Kan 1972](https://doi.org/10.1007/978-3-540-38117-4), *Homotopy Limits, Completions and Localizations*; [Grandis & Mauri 2003](https://doi.org/10.70930/tac/5mr9vkmm), *Cubical sets and their site*; [Jardine 2006](https://doi.org/10.4310/hha.2006.v8.n1.a3), *Categorical homotopy theory*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Cisinski 2018](https://doi.org/10.24033/ast.715), *Les préfaisceaux comme modèles des types d'homotopie*


### Cobar Homotopy Coherence, Modality Idempotence, and Constant Diagrams

`PaperLib.AlgebraicTopology.CubeCategory.CobarModality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CubeCategory/CobarModality.lean) · 6 public theorems · 21 definitions · 1,468 lines

This module proves that `cobarStrictifyMap` is levelwise homotopic to `v L ≫ (cobarUnit ι G).app L`, establishes `PresheafHomotopy` uniqueness for natural transformations into `(cobar ι).obj G`, proves that `(cobar ι).obj G` is `ι`-cobar modal when `ι` is full and essentially surjective, deduces strictification into arbitrary modal Kan homotopy `0`-types, and proves that `cobarUnit` is a natural isomorphism on constant diagrams `E ⋙ CubeSet.const`.

**Main declarations**

- `CategoryTheory.CubeSet.cobarStrictifyMapHomotopy`, `CategoryTheory.CubeSet.cobar_strictify`: levelwise homotopy `v L ≫ (cobarUnit ι G).app L ≃ (cobarStrictifyMap ι v hv).app L` and existential strictification theorem.
- `CategoryTheory.CubeSet.cobarPresheafHomotopyOfSiteEval`, `CategoryTheory.CubeSet.cobarEvalCobarUnitHomotopy`, `CategoryTheory.CubeSet.isCobarModal_cobar`, `CategoryTheory.CubeSet.strictify_into_modal`, `CategoryTheory.CubeSet.presheafHomotopyOfStrictRetraction`: presheaf-homotopy uniqueness, levelwise homotopy equivalence of `cobarUnit`, modality of `(cobar ι).obj G`, and strictification into modal diagrams.
- `CategoryTheory.CubeSet.constPresheafCobarIso`, `CategoryTheory.CubeSet.constPresheafCobarIso_hom`, `CategoryTheory.CubeSet.constPresheafCobarIso_inv_app`, `CategoryTheory.CubeSet.isCobarModal_constPresheaf`, `CategoryTheory.CubeSet.presheafHomotopyIntoConstPresheaf`: natural isomorphism `E ⋙ const ≅ (cobar ι).obj (E ⋙ const)` and modality of constant diagrams.

**Sources**: [Bousfield & Kan 1972](https://doi.org/10.1007/978-3-540-38117-4), *Homotopy Limits, Completions and Localizations*; [Jardine 2006](https://doi.org/10.4310/hha.2006.v8.n1.a3), *Categorical homotopy theory*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Cisinski 2018](https://doi.org/10.24033/ast.715), *Les préfaisceaux comme modèles des types d'homotopie*


### Kan Closure and Strictified Cobar Morphisms

`PaperLib.AlgebraicTopology.CubeCategory.CobarStrictify` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CubeCategory/CobarStrictify.lean) · 1 public theorems · 15 definitions · 1,475 lines

This module proves that the site-indexed cobar endofunctor `CategoryTheory.CubeSet.cobar` preserves Kan and homotopy `0`-type levels, and constructs the canonical strictified natural transformation `cobarStrictifyMap : F ⟶ (cobar ι).obj G` associated to any homotopy-coherent family of cubical morphisms into a levelwise Kan homotopy `0`-type diagram `G`.

**Main declarations**

- `CategoryTheory.CubeSet.instIsKanCobar`, `CategoryTheory.CubeSet.instIsHSetCobar`: closure of levelwise Kan and homotopy `0`-type diagrams under `cobar ι`.
- `CategoryTheory.CubeSet.cobarStrictifyMap`, `CategoryTheory.CubeSet.cobarStrictifyMap_siteEval`: strictification of homotopy-coherent levelwise morphisms into `(cobar ι).obj G` and its strict site-evaluation recovery law.

**Sources**: [Bousfield & Kan 1972](https://doi.org/10.1007/978-3-540-38117-4), *Homotopy Limits, Completions and Localizations*; [Jardine 2006](https://doi.org/10.4310/hha.2006.v8.n1.a3), *Categorical homotopy theory*; [Cisinski 2018](https://doi.org/10.24033/ast.715), *Les préfaisceaux comme modèles des types d'homotopie*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### The Cube Category and Eilenberg–Zilber Factorization

`PaperLib.AlgebraicTopology.CubeCategory.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CubeCategory/Defs.lean) · 49 public theorems · 18 definitions · 826 lines

This module develops the category `CategoryTheory.Cube` of combinatorial cubes (with faces and degeneracies, without connections) and proves its strict unique Eilenberg–Zilber degeneracy–face factorization.

**Main declarations**

- `CategoryTheory.Cube`, `CategoryTheory.Cube.Hom`, `CategoryTheory.Cube.instSmallCategory`: the cube category and its category structure.
- `CategoryTheory.Cube.pt`, `CategoryTheory.Cube.interval`, `CategoryTheory.Cube.add`, `CategoryTheory.Cube.isTerminalPt`: point, interval, dimension addition, and terminality.
- `CategoryTheory.Cube.face`, `CategoryTheory.Cube.degen`, `CategoryTheory.Cube.proj`, `CategoryTheory.Cube.sumHom`: elementary face/degeneracy maps, cubical identities, terminal projections, and monoidal sum morphisms.
- `CategoryTheory.Cube.IsDegen`, `CategoryTheory.Cube.IsFace`, `CategoryTheory.Cube.degenPart`, `CategoryTheory.Cube.facePart`, `CategoryTheory.Cube.existsUnique_degen_comp_face`, `CategoryTheory.Cube.IsDegen.exists_section`: Eilenberg–Zilber factorization and sections.

**Sources**: [Kan 1955](https://doi.org/10.1073/pnas.41.12.1092), *Abstract homotopy. I*; [Brown & Higgins 1981](https://doi.org/10.1016/0022-4049(81)90018-9), *On the algebra of cubes*; [Grandis & Mauri 2003](https://doi.org/10.70930/tac/5mr9vkmm), *Cubical sets and their site*; [Jardine 2006](https://doi.org/10.4310/hha.2006.v8.n1.a3), *Categorical homotopy theory*; [Cisinski 2018](https://doi.org/10.24033/ast.715), *Les préfaisceaux comme modèles des types d'homotopie*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Cubical Sets, Kan Homotopy Sets, Path Combinators, and Setoid Nerves

`PaperLib.AlgebraicTopology.CubeCategory.Kan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CubeCategory/Kan.lean) · 12 public theorems · 35 definitions · 1,161 lines

This module develops the presheaf category `CategoryTheory.CubeSet := Cubeᵒᵖ ⥤ Type u` of cubical sets, path spaces, Kan and homotopy-set (`0`-type) conditions, fundamental groupoid combinators, and setoid nerves.

**Main declarations**

- `CategoryTheory.CubeSet`, `CategoryTheory.CubeSet.const`, `CategoryTheory.CubeSet.pt`, `CategoryTheory.CubeSet.isTerminalPt`, `CategoryTheory.CubeSet.power`, `CategoryTheory.CubeSet.powerProj`, `CategoryTheory.CubeSet.powerLift`: cubical sets, constant cubical sets, terminal object, and finite Cartesian powers.
- `CategoryTheory.CubeSet.iterPathSpace`, `CategoryTheory.CubeSet.pathSpace`, `CategoryTheory.CubeSet.d₀`, `CategoryTheory.CubeSet.d₁`, `CategoryTheory.CubeSet.reflMap`: iterated path spaces, endpoint projections, and constant path inclusions.
- `CategoryTheory.CubeSet.Path`, `CategoryTheory.CubeSet.Homotopy`, `CategoryTheory.CubeSet.IsHomotopyEquiv`: cubical paths, homotopies, and homotopy equivalences.
- `CategoryTheory.CubeSet.Boundary`, `CategoryTheory.CubeSet.OpenBox`, `CategoryTheory.CubeSet.IsKan`, `CategoryTheory.CubeSet.IsHSet`: boundaries, open boxes, Kan cubical sets, and Kan homotopy sets (`0`-types), together with closure instances under `const`, `power`, and `iterPathSpace`.
- `CategoryTheory.CubeSet.Path.refl`, `Path.symm`, `Path.trans`, `Path.map`, `CategoryTheory.CubeSet.Homotopy.refl`, `Homotopy.whiskerLeft`, `Homotopy.whiskerRight`, `Homotopy.ofEq`: fundamental groupoid operations on paths and homotopies in cubical sets.
- `CategoryTheory.CubeSet.setoidNerve`, `CategoryTheory.CubeSet.instIsKanSetoidNerve`, `CategoryTheory.CubeSet.instIsHSetSetoidNerve`, `CategoryTheory.CubeSet.setoidNerve_path_iff`: setoid nerve functorial Kan `0`-type realization and path classification.

**Sources**: [Kan 1955](https://doi.org/10.1073/pnas.41.12.1092), *Abstract homotopy. I*; [Grandis & Mauri 2003](https://doi.org/10.70930/tac/5mr9vkmm), *Cubical sets and their site*; [Jardine 2006](https://doi.org/10.4310/hha.2006.v8.n1.a3), *Categorical homotopy theory*; [Cisinski 2018](https://doi.org/10.24033/ast.715), *Les préfaisceaux comme modèles des types d'homotopie*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Iterated Boundary and Open-Box Sections and Natural Path Combinators

`PaperLib.AlgebraicTopology.CubeCategory.PathGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CubeCategory/PathGroupoid.lean) · 21 public theorems · 20 definitions · 1,284 lines

This module constructs iterated boundary and open-box presheaves `IterBoundary` and `IterOpenBox` on `CategoryTheory.CubeSet`, proves natural section theorems in dimensions `k ≥ 2` for Kan homotopy sets and `k ≥ 1` for Kan cubical sets, and establishes natural path inversion, normalized path concatenation, and Kan homotopy `0`-type `2`-cell filling.

**Main declarations**

- `CategoryTheory.CubeSet.IterBoundaryObj`, `CategoryTheory.CubeSet.IterBoundary`, `CategoryTheory.CubeSet.iterBoundaryMap`, `CategoryTheory.CubeSet.exists_section_iterBoundary`: iterated boundary presheaves and natural boundary sections in dimensions `k ≥ 2` for Kan homotopy sets.
- `CategoryTheory.CubeSet.IterOpenBoxObj`, `CategoryTheory.CubeSet.IterOpenBox`, `CategoryTheory.CubeSet.iterOpenBoxMap`, `CategoryTheory.CubeSet.exists_section_iterOpenBox_rel`, `CategoryTheory.CubeSet.exists_section_iterOpenBox`: iterated open-box presheaves and natural open-box sections in dimensions `k ≥ 1` for Kan cubical sets.
- `CategoryTheory.CubeSet.PathPullback`, `CategoryTheory.CubeSet.pathSymmMap`, `CategoryTheory.CubeSet.pathConcatMap`, `CategoryTheory.CubeSet.Homotopy.symm`, `CategoryTheory.CubeSet.Homotopy.trans`, `CategoryTheory.CubeSet.Homotopy.trans_refl_right`, `CategoryTheory.CubeSet.Homotopy.sqOfEqEndpoints`: composable path pullbacks, natural path symmetry, normalized natural path concatenation, and natural `2`-cell fillers for parallel homotopies in Kan homotopy sets.

**Sources**: [Kan 1955](https://doi.org/10.1073/pnas.41.12.1092), *Abstract homotopy. I*; [Jardine 2006](https://doi.org/10.4310/hha.2006.v8.n1.a3), *Categorical homotopy theory*; [Grandis & Mauri 2003](https://doi.org/10.70930/tac/5mr9vkmm), *Cubical sets and their site*; [Cisinski 2018](https://doi.org/10.24033/ast.715), *Les préfaisceaux comme modèles des types d'homotopie*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Eilenberg–Zilber Cell Decomposition and Reedy Natural Sections

`PaperLib.AlgebraicTopology.CubeCategory.Reedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CubeCategory/Reedy.lean) · 4 public theorems · 3 definitions · 541 lines

This module develops Eilenberg–Zilber skeletal cell decomposition in `CategoryTheory.CubeSet` and the Reedy trivial-fibration natural section theorem (including its relative normalized form extending prescribed natural sections on morphism-closed subcollections).

**Main declarations**

- `CategoryTheory.CubeSet.IsNonDegen`, `CategoryTheory.CubeSet.exists_ezDecomp`, `CategoryTheory.CubeSet.ezDecomp_unique`: unique Eilenberg–Zilber decomposition of cells into non-degenerate cells and degeneracies.
- `CategoryTheory.CubeSet.exists_section_of_reedyLift_rel`, `CategoryTheory.CubeSet.exists_section_of_reedyLift`: Reedy trivial-fibration natural section theorem and relative normalized section theorem.

**Sources**: [Cisinski 2018](https://doi.org/10.24033/ast.715), *Les préfaisceaux comme modèles des types d'homotopie*; [Riehl & Verity 2014](https://doi.org/10.70930/tac/2q3vx1tg), *The theory and practice of Reedy categories*; [Grandis & Mauri 2003](https://doi.org/10.70930/tac/5mr9vkmm), *Cubical sets and their site*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


