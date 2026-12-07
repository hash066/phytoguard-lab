# What to ask your supervisor (PhytoGuard) — 2026-10-17

**Student one-liner:** We have the CCRI coffee weekly table (n = 44, CC BY 4.0). A leak-free 2018→2019 holdout at the *same* nursery gives **negative R²**. CAPTEX tracer skill is also **negative correlation**. We cannot honestly claim a Q1 disease-forecast paper on public data alone.

**Both tracks are in play.** Shared backbone and join: `research/decisions/dual_track_join.md`. Sendable letter: `research/data/teacher_message.md`.

## Track A — stay with coffee (Western Ghats story)

**Ask CCRI / paper authors (Ranjini et al., Front. Clim. 2026):**

- Extra nursery years beyond 2018–2019 with the **same** weekly incidence/severity protocol.
- At least **one other nursery/taluk** (Koppa, Mudigere, Chikkamagaluru, N.R. Pura) with dates, cultivar, and weather.
- Licence to use it in a student paper (co-authorship is reasonable).
- Sv / spore scores if they exist as a separate sheet (they are **not** in Table S1).

Without this, coffee stays a methods/reproducibility note, not a Q1 forecast paper.

## Track B — pivot to rice or cotton (more likely to clear the n/sites bar)

**Ask ICAR-CRIDA (CropPest DSS; Director / Y. G. Prasad historically):**

- Research extract of weekly `Pest Value` + weather for **named diseases** (not only light-trap insects), several stations, several years.
- Units, survey protocol, and permission/licence for a student AIML paper.
- Station coordinates if they exist internally (the public UI has names only).

Do **not** scrape the servlet. The public site is © CRIDA/NAIP, All Rights Reserved.

**Alternate if you have TNAU/SAU contacts:** weekly rice blast PDI (e.g. Coimbatore / Thanjavur / Tirunelveli series cited in the literature), with weather from the same station.

## Accounts (needed on either track)

1. **Copernicus CDS** — ERA5 hourly single-levels: `10m_u`, `10m_v`, `2m_temperature`, `2m_dewpoint_temperature`, `total_precipitation`, `boundary_layer_height`. Student can register; often needs institutional email.
2. **IMD** — station or gridded rainfall/T/RH overlapping the chosen sites and years (for coffee: Balehonnur / Chikkamagaluru 2018–2019 first).
3. **HYSPLIT** (lower priority than labels) — NOAA ARL registration to compare against our failed CAPTEX puff, *not* to “prove” fungal outbreaks.

## Do not request as the main training set

Kisan Call Centre / KCC-Pulse (call volume ≠ incidence). PlantVillage / PlantDoc (images of existing symptoms ≠ forecasts).

## Email you can copy

Subject: Data access for a student AIML crop-disease study (PhytoGuard) — labels first

Sir/Madam,

We completed a public-data audit. We have the Frontiers CC BY coffee weekly table (44 weeks, one CCRI nursery). A chronological 2018-train / 2019-test split does not generalise (negative R²). Our atmospheric puff model also fails NOAA CAPTEX holdout correlation. We will not claim operational warnings or India-wide skill on this.

To make a defensible paper we need **dated observed incidence/severity at more than one site or extra seasons**, with a written licence.

Could you please: (1) decide coffee (CCRI extra nurseries/years) vs rice/cotton (CRIDA CropPest extract or TNAU blast PDI); (2) support CDS + IMD access; (3) HYSPLIT only after labels are in hand.

We will keep transport validation (CAPTEX) separate from disease claims.

Thank you.
