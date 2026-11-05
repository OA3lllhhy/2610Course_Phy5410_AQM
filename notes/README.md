# PHY5410 exam references

Self-made study material. Course material itself lives in [`../lectures/`](../lectures/) and
[`../solutions/`](../solutions/).

## Equation quick lookup (current cheat sheet)

- `PHY5410_Cheat_Sheet.pdf`: five A4 pages, two columns, English; equation blocks A--F with lecture-page references, essential conditions, sign checks, and short method cues.
- `PHY5410_Cheat_Sheet.tex`: standalone source. Compile twice with pdfLaTeX.

Page index:

1. Basis metrics, measurement, spectral methods, BCH, Pauli matrices, density operators, partial traces, entropy.
2. Static oscillator/displacement algebra, metric shortcut, CHSH and the Landau spectrum; no time-evolution examples.
3. Exchange symmetry, occupation rules, fields, Slater and paired states, thermal statistics, interference.
4. Hamiltonian construction, dimers, pair coherence, static channels, and Hubbard symmetry.
5. The four QM postulates and all three spin-statistics formulations, following the lecture numbering. The evolution postulate is retained as a brief, explicitly excluded reference statement.

Time evolution is excluded from the current exam. Propagators, pictures, trajectories, neutrino oscillations, Lorentz-force dynamics, Lindblad equations and time-dependent rates have been removed. Static unitary transformations, spectra, coherent states and channel maps remain. The previous four-page version is preserved as `archive/PHY5410_Cheat_Sheet_With_Time_Evolution.pdf` and `.tex`.

The longer explanations and duplicated special cases have been replaced by equation blocks and reusable master formulas. The original eight-page reference, including its longer definitions and discussions, is preserved as `archive/PHY5410_Cheat_Sheet_Full.pdf` and `.tex`.

Compile from this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error PHY5410_Cheat_Sheet.tex
pdflatex -interaction=nonstopmode -halt-on-error PHY5410_Cheat_Sheet.tex
```

## Logical roadmap

`PHY5410_Logical_Roadmap.pdf` and `.tex` contain the seven-page English/Chinese logical roadmap and knowledge-connection map. Compile this separate document twice with XeLaTeX; its font files are included in TeX Live.

## Sources and conventions

C1 and C2 refer to `../lectures/PHY5410_Chapter_1.pdf` and `../lectures/PHY5410_Chapter_2.pdf`. Page references identify pages in those lecture PDFs, including exercises. The March and October references identify the supplied 2025 midterm papers: `../solutions/exams/Midterm Exam Solutions.pdf` and `../solutions/exams/Midterm Exam Solution-AY2526T1.pdf`.

The equation sheet uses explicit hbar, natural logarithms, orthonormal bases unless stated, and a fixed fermionic mode order. It retains the corrections to the supplied nonorthogonal-basis normalization, CHSH rotation convention, and Landau annihilator sign. Optional reading/exercise material is labelled; inclusion does not establish exam scope.

Validation: compiled with pdfLaTeX; all five pages rendered and visually reviewed; final build checked for overflow, missing glyphs, correct pagination, and bookmarks. Key algebraic results have been independently checked.
