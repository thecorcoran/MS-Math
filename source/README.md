# Sources

Every plate is one LaTeX file. Each decad's folder holds its ten plates, `river.sty` (the shared layout and macros), and `check.py`.

## Build a plate

From inside a decad folder, with a TeX installation that has `mathpazo` and TikZ:

```
mkdir -p student key
pdflatex -output-directory student g8a_p01.tex
pdflatex -output-directory key -jobname g8a_p01 "\def\RiverKey{1}\input{g8a_p01.tex}"
```

The first line makes the student plate; the second makes the answer key from the same file.

## Check a plate

```
mkdir -p student key
python3 check.py g8a_p01.tex
```

`check.py` (needs `pdfplumber`, `pypdfium2`, `numpy`) builds both editions and confirms two pages, nothing smaller than 12 pt, and ink above the 0.85 in bottom margin.

## Layout

- `grade6/`, `grade7/`, `grade8/`: one folder per decad, `decad01` to `decad10`.
- `charter/`: the Foundational Charter.
- `STYLE.md`: the rules every plate follows.

Built PDFs are in `../plates/`.
