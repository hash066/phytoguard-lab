# PhytoGuard research lab (India AIML)

This repository is **not** an operational forecast product and is **not** a finished Q1 paper.

**Question:** Does adding independently validated transport/exposure evidence improve short-horizon crop-disease risk prediction versus weather and crop information alone?

## How complete is it?

| Slice | About |
| ---: | --- |
| Q1 *disease-forecast* paper | **~25%** — pipeline exists; India labels do not |
| Methods / CAPTEX transport paper | **~45%** — HYSPLIT and 0.25° ERA5 still missing |
| Supervisor demo (honest lab) | **~65%** |

Details: [`research/STATUS.md`](research/STATUS.md). Roadmap: [`research/roadmap.md`](research/roadmap.md).

## Where to train the model

**On this laptop, CPU, minutes at most.** No GPU. Coffee n=44. See [`docs/TRAINING.md`](docs/TRAINING.md).

```text
python -m pip install -r requirements.txt
python -m pytest
python -m src.disease.train_baselines --coffee-s1
python -m src.disease.train_baselines --blast-wheat
python -m src.product
```

Open the mock farmer page: [`app/index.html`](app/index.html) (labelled illustrative only).

Do not run `--publication` until `research/decisions/go_nogo.md` says GO.

## What you still cannot finish in code

Extra CCRI nurseries, TNAU blast CSV, CRIDA extract, CDS 0.25° + dewpoint, IMD, HYSPLIT binaries. Send [`research/data/teacher_message.md`](research/data/teacher_message.md).

## Layout

- `research/` audits, gate, STATUS, roadmap
- `src/disease` `src/transport` `src/weather` `src/fusion`
- `app/index.html` mock alert
- `paper/` IMRAD outline
- `third_party/phytoguard` reference clone
