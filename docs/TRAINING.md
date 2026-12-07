# Where and how to train (and when not to)

## Short answer

Train **on your laptop CPU**. You do **not** need a GPU, Colab Pro, or a university cluster for the current models.

Coffee S1 is **44 weeks**. XGBoost / Random Forest / logistic regression finish in **seconds**. A GPU would sit idle.

Do **not** train a “final operational model” until `research/decisions/go_nogo.md` flips Paper A to GO.

## What to run today (exploratory only)

From `D:\Leave\EL\AIML` after `python -m pip install -r requirements.txt`:

```text
python -m pytest
python -m src.disease.train_baselines
python -m src.disease.train_baselines --coffee-s1
python -m src.disease.train_baselines --blast-wheat
python -m src.product
```

`--publication` must fail while the gate is NO-GO. That is correct.

## Weekly public refresh (Windows)

Keeps the Brazil BlastWheat stand-in current. Does **not** score India and does **not** set `publication_run`.

```text
python -m src.disease.refresh_public --install-task
```

That registers Task Scheduler job `PhytoGuard-public-blastwheat` (Sunday 03:30). Each run writes `data/interim/blastwheat_last_run.json`.

**Why weekly, not hourly:** the public table is a closed Brazil series (heading dates 2012–2020). NASA POWER for those years is historical. An hourly job would hit the same APIs 168 times a week and retrain the same 143 rows. Weekly is already frequent; monthly would also be enough. Switch to hourly only if a live Indian incidence feed appears.

```text
python -m src.disease.refresh_public
schtasks /Query /TN PhytoGuard-public-blastwheat
schtasks /Delete /TN PhytoGuard-public-blastwheat /F
```

## When extra CSV arrives (TNAU / CCRI / CRIDA)

1. Put the file under `data/raw/<source>/` with a README (licence, DOI, download date).
2. Add a row to `data/catalog.csv`.
3. Write a loader like `src/disease/coffee_s1.py` (do **not** concatenate coffee with rice).
4. Chronological or leave-one-site-out only.
5. Still CPU. If n grows to tens of thousands of weekly rows, still CPU. GPU only if you later add a **vision** module (PlantVillage/PlantDoc) — that is optional and is **not** the forecast.

## Colab / Kaggle

Use only if this PC cannot install `xgboost`. Copy the repo, install requirements, run the same commands. Do not upload unlicensed CRIDA extracts to a public notebook.

## Cloud GPUs (Lambda, AWS, etc.)

**Not for this project’s forecast models.** Waste of money until you have a documented image-diagnosis track **and** the supervisor agrees it is a separate paper.

## HYSPLIT / ERA5

Those are **not** “training.” HYSPLIT is a NOAA binary on your PC after registration. ERA5 0.25° is a CDS download (few GB for two years × one region), then pandas/xarray on CPU.
