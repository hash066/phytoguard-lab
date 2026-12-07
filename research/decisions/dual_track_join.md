# Dual track and the join point

We run **both** disease tracks. They share one backbone. They do **not** get fused into one fake dataset.

```text
                    Module A (crop-agnostic)
         ERA5 winds + puff vs wind-vector vs HYSPLIT
                    validated on CAPTEX only
                              |
         +--------------------+--------------------+
         |                                         |
   Track A coffee                            Track B rice/cotton
   CCRI weekly DI/severity                   CRIDA CropPest / TNAU blast PDI
   splash-led nursery                        airborne blast is the fusion candidate
         |                                         |
         +--------------------+--------------------+
                              |
              Shared Module B protocol
     SMW alignment, chronological split, LR/RF/XGBoost,
     calibration, no leakage, weather is not a label
                              |
              Join (only if data exist)
     Weather-only skill on each crop (required)
     Transport feature ablation ONLY on Track B
     if spore/airborne assumptions are defensible
```

**Join that is allowed in one paper:** same methods, two Indian case studies, Module A independently validated, fusion attempted only for rice blast (or another airborne pathogen), coffee reported as weather-only plus a splash limitation.

**Public stand-in while India letters wait:** Brazil wheat blast (`--blast-wheat`) uses the *same Module B protocol*. It is not Track A, not Indian Track B, and must not be concatenated with coffee S1. India swap later = new CSV with `CANONICAL` columns.

**Join that is forbidden:** concatenating coffee DI with rice Pest Value; using CAPTEX skill as infection skill; putting ERA5 wind into the coffee model and calling it pathogen arrival; reporting Brazil wheat-blast skill as an India result.
