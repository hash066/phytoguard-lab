# Reproducibility pack

## Commands

```text
python -m pip install -r requirements.txt
python -m pytest
python -m src.disease.train_baselines
python -m src.disease.train_baselines --coffee-s1
python -m src.transport.captex_eval
python -m src.product
```

Publication scoring of disease models:

```text
python -m src.disease.train_baselines --publication
```

This command **exits non-zero** while `research/decisions/go_nogo.md` marks Paper A as NO-GO, and it refuses the synthetic fixture.

## Frozen artefacts

- CAPTEX SHA-256 is written into `research/transport/captex_baseline_results.json` on each eval run.
- Dataset register: `data/catalog.csv`
- Gate: `research/decisions/go_nogo.md`
- Vendored phytoguard report: `third_party/phytoguard/benchmarks/report.json`

## Journal quartile

Check https://www.scimagojr.com/ for the target journal and subject category in the submission year. Do not paste an unofficial Q1 badge into the cover letter.
