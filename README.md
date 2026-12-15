# Marathi Nominalisation Corpus Analysis

This project extracts nominalisations from news and non-news Marathi corpora, compares suffix distributions and base-POS patterns, and performs statistical association analyses.

## Project structure

```text
project-root/
├── README.md
├── code/
│   ├── news_extract.ipynb
│   ├── non_news_extract.ipynb
│   ├── nominalisation_comparison.ipynb
│   └── udpipe.py
├── data/
│   ├── news_corpus.csv
│   └── non_news.csv
├── results/
│   ├── figures/
│   └── tables/
├── paper/
└── docs/
```

For compatibility with existing notebook paths, `output/` is linked to `results/tables/`. Notebooks are intended to be run from the project root or with their notebook working directory set to `414_term_project`.

## Data workflow

1. Run `code/news_extract.ipynb` to extract and clean Marathi news nominalisations.
2. Run `code/non_news_extract.ipynb` to extract and clean Marathi non-news nominalisations.
3. Run `code/nominalisation_comparison.ipynb` to compare corpus distributions, POS patterns, syntactic roles, and Fisher-test results.

The UDPipe Python script in `code/udpipe.py` is a preprocessing template for querying the UDPipe API and converting CoNLL-U output to a CSV. Update its corpus-loading section before running it.

## Preprocessed data

The preprocessed Marathi corpora and related resources can be accessed at:

<https://github.com/l3cube-pune/MarathiNLP>

Place the required parsed corpus CSV files in `data/`:

- `news_corpus.csv`: news corpus
- `non_news.csv`: non-news corpus

Do not overwrite input files during extraction or comparison. Generated files are written under `results/tables/`, and derived plots may be stored under `results/figures/`.

## R dependencies

The notebooks use R with:

- `tidyverse`
- `stringi`

Install missing packages with:

```r
install.packages(c("tidyverse", "stringi"))
```

## Python dependencies

`code/udpipe.py` uses:

- `pandas`
- `requests`

```bash
pip install pandas requests
```

## Compatibility

Existing paths such as `data/` and `output/` are retained as project-level compatibility links so previously written notebook code continues to work after organisation. New work should prefer `data/` and `results/tables/`.

## AI Use Disclosure

AI-assisted tools were used during the preparation of this project for coding, research, and documentation support.

- **Claude (Anthropic):** Assisted with the initial screening of candidate nominalizations extracted from the corpus. Both retained and discarded candidates were subsequently checked manually.
- **Gemini (Google):** Assisted with preparing LaTeX tables and visualizations, as well as coding-related tasks.
- **Github Co-pilot:** Assisted with code development, debugging, and refinement of scripts used for data processing and analysis.