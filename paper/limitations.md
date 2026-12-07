# Limitations that must appear in any submission

1. Existing PhytoGuard CAPTEX chronological holdout has **negative correlation**; RMSE vs a zero baseline is not skill.
2. CAPTEX is an inert North American tracer, not *Myrothecium* or rice blast spores.
3. ERA5 is not farm-scale weather (~0.25°).
4. The CCRI coffee series has 44 weekly points at one nursery without independent validation.
5. No public bulk Indian incidence table was obtained in Phase 0; CropPest DSS is a lead, not a dataset in this repo.
6. Kisan Call Centre volumes are not disease labels.
7. Leaf image datasets do not provide forecast labels.
8. Fusion of transport and disease is a **framework** until pathogen–source–receptor–time data exist.
9. Farmer text must not convert a probability into a pesticide prescription.
10. Q1 publication is not implied by implementing this repository.
