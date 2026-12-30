# PHY5410 exam references

Self-made study material. Course material itself lives in [`../lectures/`](../lectures/) and
[`../solutions/`](../solutions/).

## 期末复习，第 1 至 6 章

- [42 页复习宝典](../output/pdf/PHY5410_Final.pdf)按题型与作业组织，第 1–2 页提供导航。角动量相加在第 3–12 页，微扰论在第 13–20 页。第 41–42 页是四道自拟变式与答案。
- [4 页考场速查](../output/pdf/PHY5410_Quick.pdf)适合 A4 双面打印。末页将六章的 74 道章末题对应到主册页码。
- [第五章算符与量子数](../output/pdf/PHY5410_Ch5_Operators.pdf)共 4 页，讲解直积基、耦合基、轨道加自旋和 PS5 中的中间量子数。
- [排版源文件与复建说明](final/README.md)保留讲义与手写作业的题号差异。

## Equation quick lookup (earlier Chapters 1–2 sheet)

- `PHY5410_Cheat_Sheet.pdf`: five A4 pages, two columns, English; equation blocks A--F with lecture-page references, essential conditions, sign checks, and short method cues.
- `PHY5410_Cheat_Sheet.tex`: standalone source. Compile twice with pdfLaTeX.

Page index:

1. Basis metrics, measurement, spectral methods, BCH, Pauli matrices, density operators, partial traces, entropy.
2. Static oscillator/displacement algebra, metric shortcut, CHSH and the Landau spectrum; no time-evolution examples.
3. Exchange symmetry, occupation rules, fields, Slater and paired states, thermal statistics, interference.
4. Hamiltonian construction, dimers, pair coherence, static channels, and Hubbard symmetry.
5. The four QM postulates and all three spin-statistics formulations, following the lecture numbering. The evolution postulate is retained as a brief, explicitly excluded reference statement.

The earlier five-page sheet excludes time evolution. Propagators, pictures, trajectories, neutrino oscillations, Lorentz-force dynamics, Lindblad equations and time-dependent rates have been removed. Static unitary transformations, spectra, coherent states and channel maps remain. The previous four-page version is preserved as `archive/PHY5410_Cheat_Sheet_With_Time_Evolution.pdf` and `.tex`.

The longer explanations and duplicated special cases have been replaced by equation blocks and reusable master formulas. The original eight-page reference, including its longer definitions and discussions, is preserved as `archive/PHY5410_Cheat_Sheet_Full.pdf` and `.tex`.

Compile from this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error PHY5410_Cheat_Sheet.tex
pdflatex -interaction=nonstopmode -halt-on-error PHY5410_Cheat_Sheet.tex
```

## Logical roadmap

`PHY5410_Logical_Roadmap.pdf` and `.tex` contain the seven-page English/Chinese logical roadmap and knowledge-connection map. Compile this separate document twice with XeLaTeX; its font files are included in TeX Live.

## Sources and conventions

C1 and C2 refer to `../lectures/PHY5410_Chapter_1.pdf` and `../lectures/PHY5410_Chapter_2.pdf`. Page references identify pages in those lecture PDFs, including exercises. The March and October references identify the supplied 2025 midterm papers: `../solutions/exams/2025-03-Midterm-Solutions.pdf` and `../solutions/exams/2025-10-Midterm-Solutions.pdf`.

The equation sheet uses explicit hbar, natural logarithms, orthonormal bases unless stated, and a fixed fermionic mode order. It retains the corrections to the supplied nonorthogonal-basis normalization, CHSH rotation convention, and Landau annihilator sign. Optional reading/exercise material is labelled; inclusion does not establish exam scope.

Validation: compiled with pdfLaTeX; all five pages rendered and visually reviewed; final build checked for overflow, missing glyphs, correct pagination, and bookmarks. Key algebraic results have been independently checked.
