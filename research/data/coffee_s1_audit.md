# Coffee Myrothecium S1 audit (Phase 0)

## Source

- **Paper:** Ranjini AP, Machenahalli S, Patil S, Giri MS, Naika R, Rajan S, Babou C, Senthilkumar M (2026). *Weather-driven epidemiology and forecasting of Myrothecium leaf spot in coffee seedlings: machine learning approach for predicting the disease.* *Frontiers in Climate* 8:1733203.
- **HTML:** https://www.frontiersin.org/journals/climate/articles/10.3389/fclim.2026.1733203/full
- **PDF:** https://www.frontiersin.org/articles/10.3389/fclim.2026.1733203/pdf (saved locally as `data/raw/coffee/paper.pdf`)
- **Journal / type:** *Front. Clim.*, original research; published 22 June 2026; received 27 Oct 2025; accepted 27 May 2026.
- **Corresponding author:** A. P. Ranjini (`ccpranju@gmail.com`).
- **Host / pathogen:** *Coffea arabica* L. cv. Chandragiri seedlings; *Myrothecium roridum* leaf spot (nursery, natural infection; no artificial inoculation).
- **Site:** Central Coffee Research Institute (CCRI), Balehonnur, Koppa taluk, Chikkamagaluru, Karnataka, India. Paper text: 13° 22″ N, 75° 28″ E, 848 m a.s.l. (the ″ symbol is almost certainly minutes, i.e. **13.22°N, 75.28°E**, matching the PhytoGuard Q1 location note).
- **Setting:** net-house observational nursery; 50 polybags (22.5 × 12.5 cm) of topee-stage seedlings; plot 3 × 12 ft. Single cohort, no treatment replicates. Weekly observations on the same plants (repeated time series, not independent replicates).

## DOI

- Article: **10.3389/fclim.2026.1733203**
- Crossref components (exist; numbering is inverted vs paper “Table S1–S3”):
  - `10.3389/fclim.2026.1733203.s001` → **Table 3.docx** (Granger/VAR coefficients; paper Supplementary Table S3)
  - `10.3389/fclim.2026.1733203.s002` → **Table 2.docx** (model RMSE/MAE/R² with 95% CI; paper Supplementary Table S2)
  - `10.3389/fclim.2026.1733203.s003` → **Table 1.docx** (weekly disease + weather; paper **Supplementary Table S1**)
- Crossref landing URLs resolve to HTML article pages, not the binary files. Working file API:
  - S1 / Table 1: `https://www.frontiersin.org/api/v4/articles/1733203/file/Table_1.docx/1733203_table_1/1`
  - S2 / Table 2: `https://www.frontiersin.org/api/v4/articles/1733203/file/Table_2.docx/1733203_table_2/1`
  - S3 / Table 3: `https://www.frontiersin.org/api/v4/articles/1733203/file/Table_3.docx/1733203_table_3/1`

## Licence

- **Creative Commons Attribution 4.0 (CC BY 4.0).**
- Confirmed in article PDF/XML (“Creative Commons Attribution License (CC BY)”) and Crossref `license.URL` = `https://creativecommons.org/licenses/by/4.0/` (VOR, delay-in-days 0, start 2026-06-22).
- Copyright 2026 Ranjini et al. / Frontiers Media SA. Reuse allowed with attribution of authors and citation of the original publication.

## Download date

**2026-10-17** (this audit).

## Whether bulk data was obtained

**Yes — the 44 weekly S1 rows were obtained.**

- Extracted from `Table_1.docx` (two 22-row year blocks, standard weeks 22–43 for 2018 and 2019).
- Saved: `D:\Leave\EL\AIML\data\raw\coffee\table_s1.csv` (comment header + 44 data rows).
- Source Word files also saved: `Table_1.docx`, `Table_2.docx`, `Table_3.docx`.
- Spot-checks match the paper narrative:
  - 2018 week 32: incidence 24.74%, severity 9.14%, rainfall 563.6 mm.
  - 2018 week 43: incidence 4.52%, severity 0.79%, rainfall 2.8 mm.
  - 2019 week 22: incidence 6.98%, severity 2.89%, rainfall 51.8 mm.
  - 2019 week 31: incidence 34.62%, severity 12.52%, rainfall 656.1 mm.
- **Sv is not in Table S1.** S1 has incidence, severity, Tmin, Tmax, morning RH, evening RH, weekly cumulative rainfall only.

## n, years, location

| Item | Value |
| --- | --- |
| n | **44 weekly observations** (22 per year) |
| Years | **2018 and 2019** |
| Phenology window | Standard weeks **22–43** (late May–late October monsoon); after week 43 seedlings went to the field |
| Location | CCRI Balehonnur, **13.22°N, 75.28°E**, 848 m |
| Experimental units | 50 polybag seedlings, one observational cohort |

Annual climate context in the paper (not row-level): rainfall 3073.6–3859.9 mm (mean 3466.75 mm, mainly May–Oct); Tmax 20.1–36.4 °C; Tmin 10–20 °C; RH 45–100%.

## Label definitions (DI, severity, Sv)

**Disease incidence (DI in the forecasting section)** — weekly mean leaf-spot incidence (%). Formula (paper §2.4):

\[
\text{Disease incidence \%} = \frac{\text{Number of infected leaves}}{\text{Total number of leaves observed}} \times 100
\]

S1 column header is “Weekly mean leaf spot incidence (%)”. Paper extrema for “incidence” match this S1 column, so **DI = incidence_pct**, not a composite index.

**Severity** — Mayee and Datar (1986) 0–9 leaf-area scale; percent severity via Wheeler (1969):

| Grade | Percent leaf area infected |
| --- | --- |
| 0 | 0 |
| 1 | 1–10 |
| 3 | 11–25 |
| 5 | 26–50 |
| 7 | 51–75 |
| 9 | >75 |

\[
\text{Disease severity \%} = \frac{\text{Sum of all numerical disease ratings}}{\text{Total no. of samples observed} \times \text{Maximum disease rating grade}} \times 100
\]

S1 column: “Weekly mean leaf spot severity (%)”.

**Sv (spore dissemination / spore spread potential)** — ordinal score of visible sporulation intensity on infected leaves, recorded with severity (Santoshreddy et al. 2019; Singh et al. 2003). **No numeric formula, no S1 column, no raw weekly Sv series in the supplements.** Used in Pearson correlations and Granger tests, not as the 1-week-ahead forecast target.

## Weather fields

Recorded on site with a thermo-hygro-clock (T and RH morning/evening); rainfall from a nearby IMD-approved station. Weekly means and **weekly cumulative rainfall** computed.

| S1 column | Paper modelling aliases |
| --- | --- |
| `temp_min_c` | Temp_Min / T-Min |
| `temp_max_c` | Temp_Max |
| `rh_morning_pct` | treated as **Max_RH** in heatmap/Granger (morning RH is the higher of the two daily values) |
| `rh_evening_pct` | treated as **Min_RH** |
| `rainfall_weekly_mm` | Rainfall |

Paper also mentions “mean temperature and relative humidity of the week”; S1 stores the four raw weekly means, not extra derived means. **Leaf wetness, soil moisture, inoculum load, and irrigation are not in S1.**

## Validation protocol

- Target: **one-week-ahead DI** (incidence).
- Six models: XGBoost, HMM, FDA-FPCA, DTW-KNN, DLNM, VAR.
- Metrics: RMSE, MAE, R² (95% CIs in Supplementary Table S2).
- XGBoost best: RMSE ≈ 5.85 (4.92–6.78), MAE ≈ 4.70 (3.95–5.45), R² ≈ 0.63 (0.48–0.74). VAR failed (R² ≈ −4.40).
- Training: sequential historical weeks evaluated on subsequent unseen weeks.
- **No k-fold CV, no rolling-origin CV, no held-out year protocol, no independent site/season.** Authors state these were infeasible at n = 44.
- Granger: VAR lag p = 2 (AIC); rainfall Granger-causes DI; Max RH Granger-causes Sv (Supplementary Table S3).
- Pearson on weekly series is labelled **exploratory** because of temporal autocorrelation.

## Limitations (paper + S1 audit)

- n = 44, two seasons, **one nursery**, repeated measures on the same 50 seedlings.
- Autocorrelation; no independent external validation.
- Moderate XGBoost R² (~0.63); ~37% of DI variance unexplained.
- Authors: models are **exploratory / proof-of-concept, not operational forecasting tools**.
- Sv weekly values not released; RH morning/evening vs Max/Min RH mapping is implicit.
- No leaf wetness / inoculum / management covariates.
- Coordinates written with ″ rather than ′.

## Can this support Q1 forecasting claims?

**No, not alone.**

S1 is a useful **single-site, two-year weekly epidemiology table** (n = 44) under CC BY, and it can support **descriptive weather–disease association** and a **small exploratory 1-week-ahead DI exercise**. It cannot, by itself, support PhytoGuard Q1 claims of a general, operational, or cross-location forecasting system: too few years, one location, no independent validation, no Sv series, and the paper itself rejects operational use.

### Claims this paper/S1 *can* support (with the caveats above)

- Nursery Myrothecium on Chandragiri at CCRI Balehonnur is weather-sensitive in 2018–2019; 2019 was wetter/more humid/cooler nights and had higher incidence/severity.
- Positive associations of DI with rainfall (r = 0.76) and min RH (r = 0.74); Sv with rainfall (r = 0.72) and DI (r = 0.84); negative association of Tmin with DI/Sv (paper correlations; Sv not in S1 so those Sv r values cannot be recomputed from S1).
- Rainfall as a lagged predictor of DI, and Max RH of Sv, in a n = 44 VAR/Granger analysis.
- On this same series, XGBoost beat VAR/DLNM/DTW-KNN for 1-week-ahead DI with **moderate** accuracy (R² ~ 0.63).
- Motivation for weather-based nursery monitoring — **not** a validated early-warning product.

### Claims it cannot support

- Operational or climate-resilient **early warning** for coffee nurseries.
- Transfer to other sites, cultivars, years, or field (vs nursery) plantings.
- Q1-scale forecasting performance, calibration, or decision-threshold claims.
- Any result that requires weekly **Sv** or multi-location replication.
