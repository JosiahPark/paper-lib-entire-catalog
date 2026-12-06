# Megatheorems in PaperLib/Optimization

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **4** in `PaperLib/Optimization`, with **6** tagged corollaries across 4 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Combinatorial

- **Jansen–Prädel 3D Strip Packing Asymptotic Approximation Theorem** — `jansenPradel_stripPacking3D` in [`PaperLib.Optimization.Combinatorial.StripPacking3D.Pillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/StripPacking3D/Pillar.lean). Sources: [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7); [Schrijver 2003](https://openalex.org/W2988480584); [Jansen & Solis-Oba 2009](https://doi.org/10.1016/j.disopt.2009.04.001)

## Control

- **Sufficiency of the geometric rank criterion together with existence of a state-only forward-flat output `y = \varphi(x)`: under constant-rank regularity of the ** — `exists_state_forwardFlatRepresentation_of_algorithmSequence` in [`PaperLib.Optimization.Control.DiscreteTimeFlatness.AlgorithmTest`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/DiscreteTimeFlatness/AlgorithmTest.lean). Sources: [Kolar, Schöberl & Diwold 2021](https://doi.org/10.1016/j.automatica.2021.109828); [Kolar, Diwold & Schoberl 2023](https://doi.org/10.1109/tac.2022.3151615)

## Linear Programming

- **Deterministic Box-Constrained Linear Program Solving in Matrix Multiplication Time** — `matrixMultTime_boxLP_solver` in [`PaperLib.Optimization.LinearProgramming.MatrixMultPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/MatrixMultPillar.lean). Sources: [Lee & Sidford 2014](https://doi.org/10.1109/focs.2014.52); [Wright 1997](https://doi.org/10.1137/1.9781611971453)
- **Width-Independent Sparse Covering Linear Program Solver on a Two-Bank Real-RAM** — `widthIndependentSparseCoveringSolver` in [`PaperLib.Optimization.LinearProgramming.SparseCoveringSolver.SolverPillar`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/SparseCoveringSolver/SolverPillar.lean). Sources: [Schrijver 2003](https://openalex.org/W2988480584); [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7); [Preparata & Shamos 1985](https://doi.org/10.1007/978-1-4612-1098-6)
