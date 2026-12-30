# PHY5410 — Advanced Quantum Mechanics

Course archive for 2026–27, Term 1. The final review covers Chapters 1–6. The [complete lecture notes](lectures/PHY5410-Lecture-Note.pdf) also include Chapters 7–8.

## Review materials

| Use | PDF | Pages |
| --- | --- | ---: |
| Study by problem type | [中文期末复习宝典](output/pdf/PHY5410_Final.pdf) | 42 |
| Locate chapter exercises in the guide | [考场速查与习题索引](output/pdf/PHY5410_Quick.pdf) | 4 |
| Print a double-sided reference | [开卷快查](output/pdf/PHY5410_Desk.pdf) | 8 |
| Follow links into the guide, lectures and two exams | [离线合订版](output/pdf/PHY5410_OpenBook.pdf) | 368 |
| Review angular momentum and parity | [第五章专题与宇称练习目录](notes/final/README.md) | — |
| Review Chapters 1–2 | [Equation sheet](notes/PHY5410_Cheat_Sheet.pdf) · [Logical roadmap](notes/PHY5410_Logical_Roadmap.pdf) | 5 · 7 |

The earlier equation sheet excludes time evolution. [Notes and archived versions](notes/README.md) document its scope and build instructions.

## Course files

- [Lectures](lectures/) include individual PDFs for Chapters 1–5. The [page concordance](notes/final/README.md#材料定位) maps them to the combined edition.
- [Handwritten assignments](assignments/) cover PS1–PS6.
- Worked solutions cover [Chapter 1](solutions/chapter1_problems_1_10_solutions.pdf), [Chapter 2](solutions/Chapter_2_Questions_and_Solutions.pdf), [HW3](solutions/HW3_Solutions_CN_Checked.pdf), [Chapter 4](solutions/PHY5410_Chapter_4_Worked_Solutions.pdf) and [Chapter 5](solutions/PHY5410_Chapter_5_Solutions.pdf).
- Midterm solutions are dated [March 2025](solutions/exams/2025-03-Midterm-Solutions.pdf), [October 2025](solutions/exams/2025-10-Midterm-Solutions.pdf) and [October 2026](solutions/exams/2026-10-Midterm-Solutions.pdf). The [final exam solutions](solutions/exams/2025-12-Final-Solutions.pdf) are from December 2025.

## Rebuild the final references

Run from the repository root with XeLaTeX, latexmk and PyMuPDF installed. The reader uses the review guide built in the first step.

```sh
sh notes/final/build.sh
sh notes/final/build.sh supplements
sh formula_sheet/build.sh --reader
```

The scripts write PDFs to [output/pdf](output/pdf/) and keep temporary files in `.build/`. See the [review guide sources](notes/final/) and [open-book reference instructions](formula_sheet/) for individual builds.
