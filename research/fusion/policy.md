# Fusion policy

Combine Module A (exposure) and Module B (disease risk) **only** when all are true:

1. Pathogen is identified by a measurement or a documented local inoculum assumption — not by wind direction.
2. Source and receptor coordinates and times are known and physically compatible with the pathogen’s dispersal mode (splash vs airborne).
3. The exposure feature is computed from training-time information only (no future weather in a forecast origin).
4. An ablation vs weather-only is reported with uncertainty.

Otherwise the product may show **two independent evidence cards** (environmental suitability; transport scenario) and must not multiply them into a fake posterior.

Code: `src/fusion/policy.py`.
