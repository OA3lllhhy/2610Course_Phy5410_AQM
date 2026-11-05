# PHY5410 — Advanced Quantum Mechanics (AQM)

Course materials and study notes for **PHY5410 Advanced Quantum Mechanics**, 2026 Term 1.

## Contents

| Folder | Description |
| --- | --- |
| [`lectures/`](lectures/) | Lecture notes: Chapter 1 and Chapter 2 |
| [`assignments/`](assignments/) | Submitted problem set: `AQM_PS1_LiuHaoyun.pdf` |
| [`solutions/`](solutions/) | Problem solutions and midterm exam solutions |
| [`notes/`](notes/) | Self-made exam references — equation cheat sheet and logical roadmap (LaTeX sources + PDFs) |

### Solutions

- [`solutions/chapter1_problems_1_10_solutions.pdf`](solutions/chapter1_problems_1_10_solutions.pdf) — Chapter 1, Problems 1–10 with detailed solutions
- [`solutions/Chapter_2_Questions_and_Solutions.pdf`](solutions/Chapter_2_Questions_and_Solutions.pdf) — Chapter 2 selected solutions
- [`solutions/exams/`](solutions/exams/) — Midterm exam solutions (2025 March and AY2526T1)

### Notes

- **Cheat sheet** — five A4 pages, two columns: basis and measurement, oscillator algebra,
  exchange symmetry and second quantisation, Hamiltonian construction and channels, postulates.
- **Logical roadmap** — seven-page English/Chinese knowledge-connection map.

Both are LaTeX sources; see [`notes/README.md`](notes/README.md) for build instructions
and page indices.

## Building the notes

```sh
cd notes
# Cheat sheet (pdfLaTeX, run twice)
pdflatex -interaction=nonstopmode -halt-on-error PHY5410_Cheat_Sheet.tex
pdflatex -interaction=nonstopmode -halt-on-error PHY5410_Cheat_Sheet.tex

# Roadmap (XeLaTeX, run twice)
xelatex -interaction=nonstopmode -halt-on-error PHY5410_Logical_Roadmap.tex
xelatex -interaction=nonstopmode -halt-on-error PHY5410_Logical_Roadmap.tex
```

## Notes on scope

The cheat sheet is written for the closed-book exam without time evolution: propagators,
pictures, trajectories and Lindblad dynamics are deliberately excluded. See
[`notes/README.md`](notes/README.md) for details and the archived longer versions.
