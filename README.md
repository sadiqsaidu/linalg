# Exercises for *Immersive Linear Algebra*: A Companion Workbook

A university-level exercise workbook that accompanies all ten chapters of the online textbook [*Immersive Linear Algebra*](https://immersivemath.com/ila/index.html) by J. Ström, K. Åström and T. Akenine-Möller.
It contains **210 original exercises**, each with a full worked solution, plus Python starter code, tests, reference implementations and exploration notebooks.

The workbook is written for engineering students who have met linear algebra before and want to rebuild it from first principles. It develops five capabilities in every chapter:

- computational fluency;
- conceptual understanding;
- mathematical reasoning and proof;
- geometric intuition;
- computational implementation in Python.

> This project is an independent companion. It is not affiliated with or endorsed by the textbook's authors, and it does not reproduce the textbook's text or figures. See `LICENSE`.

## Deliverables at a glance

| What | Where |
|---|---|
| Student workbook (PDF) | [`build/workbook.pdf`](build/workbook.pdf) |
| Solutions manual (PDF) | [`build/solutions.pdf`](build/solutions.pdf) |
| LaTeX sources | [`book/`](book/) |
| Textbook research notes (one per chapter) | [`textbook-research/`](textbook-research/) |
| Master curriculum and exercise blueprint | [`curriculum/blueprint.md`](curriculum/blueprint.md) |
| Python starter code, tests, notebooks | [`python/`](python/) |
| Python reference implementations | [`solutions/python/`](solutions/python/) |
| Build, check and verification scripts | [`scripts/`](scripts/) |
| Final project report | [`PROJECT_REPORT.md`](PROJECT_REPORT.md) |

## Structure of each chapter

Each workbook chapter mirrors one chapter of the textbook and contains:

1. **Chapter overview**: the textbook sections covered, learning objectives and prerequisites.
2. **A. Mathematical Foundations** (`CHnn-EXkk`).
3. **B. Conceptual Understanding and Geometric Intuition** (`CHnn-CONkk`).
4. **C. Mathematical Reasoning and Proofs** (`CHnn-PROOFkk`).
5. **D. Python and Computational Linear Algebra** (`CHnn-PYkk`). Each exercise states its mathematical objective, programming objective, inputs, expected output, constraints, tests and extensions.
6. **E. Engineering and Real-World Applications** (`CHnn-APPkk`): robotics, mechanics, graphics, vision, control, signal processing, machine learning.
7. **F. Integrated Challenge** (`CHnn-CHAL01`).
8. **Looking ahead and connections**.

Every exercise has a permanent identifier and a difficulty level (1 Foundational, 2 Intermediate, 3 Advanced).
Tags mark *enrichment* beyond the textbook, *cumulative* exercises that combine chapters, and proofs that the textbook leaves "to the reader".

| Chapter | Exercises | Levels 1/2/3 |
|---|---|---|
| 1 Introduction (notation, trigonometry) | 17 | 6/9/2 |
| 2 Vectors | 21 | 7/12/2 |
| 3 The Dot Product | 22 | 7/12/3 |
| 4 The Vector Product | 21 | 7/12/2 |
| 5 Gaussian Elimination | 22 | 5/14/3 |
| 6 The Matrix | 22 | 6/14/2 |
| 7 Determinants | 21 | 4/15/2 |
| 8 Rank | 21 | 4/14/3 |
| 9 Linear Mappings | 21 | 5/13/3 |
| 10 Eigenvalues and Eigenvectors | 22 | 4/15/3 |
| **Total** | **210** | **55/130/25** |

## Repository layout

```
.
├── README.md                 this file
├── LICENSE                   CC BY-SA 4.0 (book) + MIT (code)
├── PROJECT_REPORT.md         final report: status, checks, limitations
├── textbook-research/        chapter_01_notes.md ... chapter_10_notes.md
├── curriculum/blueprint.md   learning objectives and the exercise plan for all chapters
├── book/
│   ├── main.tex              student workbook (root file)
│   ├── solutions_main.tex    solutions manual (root file)
│   ├── preamble.tex          shared packages, notation macros, exercise environments
│   ├── frontmatter/          title pages, copyright, preface, how to use
│   ├── chapters/             chapter_01.tex ... chapter_10.tex
│   ├── solutions/            solutions_01.tex ... solutions_10.tex
│   ├── appendices/           Python setup, notation reference
│   ├── figures/              (figures are drawn inline with TikZ/PGFPlots)
│   └── bibliography.bib
├── python/                   STUDENT code: chapter_NN/{chNN_exercises.py, test_chNN.py, chNN_explore.ipynb}
├── solutions/python/         REFERENCE code: chapter_NN/chNN_solutions.py
├── scripts/
│   ├── build_book.sh         builds build/workbook.pdf and build/solutions.pdf
│   ├── check_project.sh      runs every quality check
│   ├── make_starters.py      generates python/chapter_NN/chNN_exercises.py from the reference
│   ├── make_notebooks.py     generates and checks the notebooks
│   └── verify/verify_chNN.py checks every number quoted in the solutions manual
└── build/                    compiled PDFs (LaTeX auxiliaries go to build/tmp, git-ignored)
```

## Building the books

**Requirements:** a TeX Live installation with pdfLaTeX, BibTeX and `latexmk`, including the packages `tcolorbox`, `pgfplots`, `newpx`, `inconsolata`, `siunitx`, `cleveref`, `enumitem` and `cancel`.
On Debian or Ubuntu:

```bash
sudo apt-get install texlive-latex-recommended texlive-latex-extra texlive-pictures \
     texlive-fonts-recommended texlive-fonts-extra texlive-science latexmk
```

Then:

```bash
scripts/build_book.sh            # both PDFs -> build/workbook.pdf, build/solutions.pdf
scripts/build_book.sh workbook   # student workbook only
scripts/build_book.sh solutions  # solutions manual only
```

The engine is **pdfLaTeX** with BibTeX (`natbib`, `plainnat`). Fonts are New PX (Palatino) for text and mathematics, Helvetica for headings and Inconsolata for code.
To build by hand: `cd book && latexmk -pdf main.tex`.

## Running the Python exercises

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r python/requirements.txt
pytest python/chapter_03            # test your own implementation (unimplemented = skipped)
jupyter lab python/chapter_03/ch03_explore.ipynb
```

Instructors can run the same tests against the reference implementations:

```bash
LA_IMPL=solutions pytest python
```

See [`python/README.md`](python/README.md) for details.

## How students should navigate the repository

1. Read a chapter of *Immersive Linear Algebra* and play with its interactive figures.
2. Open `build/workbook.pdf` at the same chapter. Do the Level 1 exercises and the conceptual questions first.
3. Attempt the proofs and the Level 2 exercises. Write full sentences.
4. Implement the Python exercises in `python/chapter_NN/` and test them with `pytest`.
5. Tackle the integrated challenge.
6. Only then compare with `build/solutions.pdf`, and with `solutions/python/` for code.

## Quality control

```bash
scripts/check_project.sh
```

This script checks:

1. that all required files exist;
2. that exercise IDs correspond one-to-one between the workbook, the solutions and the blueprint;
3. that all Python files compile and the starter files are up to date;
4. that all tests pass against the reference implementations;
5. that the starter files run cleanly, with every test skipped;
6. that every number quoted in the solutions manual is independently re-computed by `scripts/verify/`;
7. that all notebooks execute;
8. that both books compile without undefined references.

## Faithfulness to the textbook

The ten research notes in `textbook-research/` were written by reading each textbook chapter in full (text and interactive-figure captions). They record the section outline, definitions, theorems, examples, notation and connections for each chapter, and the exercises were designed from them.
Where an exercise goes beyond the textbook, for example the SVD, Cayley–Hamilton or homogeneous coordinates, it is tagged **Enrichment**.
The notes also list a few small errors or imprecisions found in the textbook, such as the general solution of $\sin\theta=a$ (Ch. 1) and the eigenvalues of the PageRank matrix (Ch. 10). Some of these are turned into exercises.

## Licence

The text and figures are released under CC BY-SA 4.0 and the code under MIT. See [`LICENSE`](LICENSE).
