# IEEE mini paper (LaTeX / IEEEtran)

- `main.tex` – paper source (IEEEtran conference class)
- `main.pdf` – compiled paper (5 pages)
- `make_figures.py` – regenerates every figure in `figs/` and `figs/stats.json` (all numbers in the paper) from `../data/openalex_with_topics.csv`
- `figs/` – vector PDF figures (single-column width)

## Build
```bash
python3 paper_ieee/make_figures.py          # from repo root
cd paper_ieee && tectonic main.tex          # or: pdflatex main.tex (x2)
```
Requires Python packages: pandas, numpy, matplotlib, scipy. Tectonic downloads the LaTeX packages (IEEEtran, newtx, TikZ) on first run.
