# Phase 0 data audit — ICAR-CRIDA CropPest DSS

**Audit date:** 17 October 2026  
**Workspace:** `D:\Leave\EL\AIML`  
**Scope:** can weekly rice/cotton pest–disease–weather records be obtained in bulk for PhytoGuard? Provenance, access, labels, coordinates, licence.  
**Not in scope:** model training; scraping behind logins; bypassing access controls; editing the plan file.

**Incidence (this audit):** a geolocated (or station-level) count or severity of pest/disease actually recorded at a stated time. Trap counts and percent damage are observational; image class and helpline volume are not.

---

## Verdict (read this first)

| Question | Finding |
| --- | --- |
| Bulk export of the 34,472 weekly records? | **No.** Public UI is filter → HTML table / graph. No CSV/API/dump. |
| Record count claimed | **34,472** weekly pest records (portal text; **not independently counted** this audit) |
| Crops | **Rice and cotton only.** No coffee. |
| Locations | **12 named stations** (see below). **No lat/lon in the product.** |
| Dates | UI years **1959–2011** (gap 1970–72). Oldest **continuous** series claimed **1975** rice yellow stem borer. Live cascade for Cuttack `Yellowstemborer-LT` listed only **1996, 2007, 2010**. |
| Licence | **© CRIDA and NAIP, All Rights Reserved.** No CC / GODL / ICAR Data Use Licence on these pages. |
| Label type | Weekly **numeric `Pest Value`** (units **not printed** on the result table; upload template says “Specify units”). Mixed: light-trap (`-LT`), pheromone trap (`-PT`), stage counts, **damage**, named diseases. |
| Login? | **No login** on public Access Data pages checked. |
| Teacher / institute request needed? | **Yes**, for any research copy or redistribution. Do not scrape the servlet. |

**Go / no-go as PRIMARY crop vs coffee: NO-GO.**

Keep coffee (Chikkamagaluru / CCRI) as the candidate local disease series. CropPest DSS is a **rice–cotton station panel that is not openly downloadable**. Even if CRIDA later grants a file, it still cannot be the primary crop for a coffee-leaf-rust or Western Ghats story.

---

## 1. What it is (provenance)

**Official name:** CropPest DSS — Crop-Pest-Disease-Weather Database  
**Lead:** ICAR–Central Research Institute for Dryland Agriculture (CRIDA), Santoshnagar, Hyderabad  
**Funding:** ICAR National Agricultural Innovation Project (NAIP), Component 4  
**Project title:** *Research into Development of Decision Support Systems for Insect Pests of Major Rice and Cotton based Cropping Systems*  
**NAIP code (project literature):** Comp 4 / DSS / **C2046** (cited on `mealybug.jsp` Annual Report 2008–09)  
**Period of the NAIP sub-project (partner CVs):** about **2008–2013**  
**Consortium CPI:** Dr Y. G. Prasad, Principal Scientist (Agril. Entomology), CRIDA  

**Partners (from `home.jsp` / `naippartners.jsp`):**

- CRIDA (consortium lead)
- Directorate of Rice Research (DRR; now ICAR-IIRR), Rajendranagar
- Central Institute for Cotton Research (CICR), Nagpur
- Space Applications Centre (SAC)
- National Centre for Integrated Pest Management (NCIPM), New Delhi

**Public product text (Access Data and CD-release pages, identical claim):**

> The crop-pest-weather database for rice and cotton documents weekly pest records **(34,472)** for **11 insect pests and diseases in rice** and **13 insect pests and diseases in cotton** along with corresponding weather across **12 important locations** spread across India. The oldest continuous record up to date is from **1975** for rice yellow stem borer.

The CD-release page adds that tables/graphs **“can be saved for further analysis”** and that the database is intended for pest-forecast modelling groups and KVK / AMFU agro-advisories.

That is a **claim on a project website**, not a DOI dataset with a counted dump. This audit did **not** enumerate 34,472 rows.

---

## 2. URLs checked (public only)

| Role | URL |
| --- | --- |
| Access Data (primary) | http://www.icar-crida.res.in:8080/naip/AccessData.jsp |
| Same app, no `www` | http://icar-crida.res.in:8080/naip/AccessData.jsp |
| Home / about | http://www.icar-crida.res.in:8080/naip/index.jsp , `home.jsp` |
| CD / database product blurb | http://www.icar-crida.res.in:8080/naip/cdrelease.jsp |
| Result servlet (form target) | `Servlet1.jsp` (POST/GET from Access Data) |
| Graph | `pestvalue.jsp?PestYear=…` |
| Agroclimatic graphs | http://www.icar-crida.res.in:8080/naip/Agroclimates.jsp |
| District weather **normals** (not the 34,472 panel) | http://www.icar-crida.res.in:8080/naip/genericweathermodule.jsp |
| CROPSAP GIS overlays (Maharashtra, separate) | http://www.icar-crida.res.in:8080/naip/gismaps.jsp |
| Contacts | http://www.icar-crida.res.in:8080/naip/contacts.jsp |
| Disclaimer / privacy | `disclaimer.jsp`, `privacy.jsp` |
| Upload template (empty format) | `downloads/example format of agroclimatedss.xlsx` (HTTP 200; last-modified **9 Oct 2013**) |
| Standard week chart | `downloads/Standard Week Chart.pdf` |
| KRISHI catalogue pointer (not a dump) | https://krishi.icar.gov.in/ lists “Crop Pest DSS (ICAR-CRIDA)” among tools |

**Mirrors / related, not a bulk dump of 34,472 rows:**

- KRISHI is a **link directory**, not an open table of this database (portal fetch of krishi.icar.gov.in returned HTTP 500 this audit; search snippets still list the DSS).
- No data.gov.in / Zenodo / Harvard Dataverse dump of “Crop-Pest-Disease-Weather Database 34472” was found.
- NCIPM “Web enabled weather based prediction for insect pests of rice” (https://nriipm.res.in/NCIPMPDFs/Publication/InsectPestsRice_.pdf) describes **AICRIP / RTPD / NICRA** light-trap series aggregated to **standard meteorological week (SMW)** — same *genre* of labels, **not** a published extract of CropPest DSS.
- Later YSB–weather papers (e.g. Warangal AICRIP 2013–2021; Aduthurai; Pattambi) use **other centre archives**, not a CropPest dump.

Do not treat those papers as a licence to reconstruct the CRIDA database.

---

## 3. Exact UI path (view, not bulk download)

No account was required on the pages fetched.

1. Open **http://www.icar-crida.res.in:8080/naip/AccessData.jsp** (or Home → left menu **Pest & Weather Data**).
2. Cascading selects (JavaScript reloads `AccessData.jsp?combo0=…&combo1=…`):
   - **Crop:** Cotton | Rice  
   - **Centre** (crop-filtered)  
   - **Pest/disease** (centre-filtered; codes such as `Yellowstemborer-LT`)  
   - **From year** / **To year**
3. **Submit** posts the form to **`Servlet1.jsp`**.
4. Result page title: “Historical Data of Pest and Weather”. HTML table `id=datatable` with columns:

   | Observation Year | Standard Week | Pest Value | MaxT(°C) | MinT(°C) | RH1(%) | RH2(%) | RF(mm) | WS(kmph) | SSH(hrs) | EVP(mm) |

5. Optional **Display Graph** → `pestvalue.jsp`.
6. Below the query form: **upload** of *published* pest/weather files (`single_upload_page.jsp`) plus download of an **empty Excel format** and SMW PDF. That is contribution **into** CRIDA, not a dump **out**.

**What is missing:** CSV, Excel export of query results, “download all”, REST/JSON API, DOI, licence picker.

The CD-release phrase “tables which can be saved” is consistent with **browser Save / copy of a filtered HTML table**, not a research dump of 34,472 rows.

**Teacher request is required** for any bulk file, CD copy, or permission to republish. Public viewing of filtered tables is not a redistribution licence.

This audit did **not** scrape multi-year tables. One uncascaded query (`Rice` / `Cuttack` / `Yellowstemborer` / 2010–2010) returned **headers and an empty body** — the unfiltered pest list includes names that **do not exist** for that centre. After cascade, Cuttack rice pests were: Brownplanthopper, Gallmidge-Adult, Gallmidge-Damage, Greenleafhopper, LeafFolder, Yellowstemborer-LT, Yellowstemborer-PT. A later POST of the cascaded YSB-LT query got an **empty reply from the Tomcat host** (server flaky). Treat the live query engine as **unreliable in 2026**, another reason not to depend on it as a primary dataset.

---

## 4. Locations, dates, coordinates

### 12 Access Data centres (unfiltered dropdown)

Akola, Coimbatore, Cuttack, Lam, Ludhiana, Maruteru, Nagpur, Palampur, Pharbhani (Parbhani), Raipur, Rajendranagar, Sirsa.

**Rice (crop filter):** Cuttack, Ludhiana, Maruteru, Palampur, Raipur, Rajendranagar.  
**Cotton (crop filter):** Akola, Coimbatore, Lam, Nagpur, Pharbhani, Sirsa.

**About-DSS field sites (not identical to the dropdown):** rice also **Mohanpur** (BPH) and Coimbatore (leaf folder); cotton also **Warangal**. **Mohanpur and Warangal are not in the Access Data centre list.** Agroclimates.jsp lists Mohanpur and “Rainpur” (likely Raipur) for weather graphs.

**Coordinates:** **not present** in Access Data, Servlet table, or the upload template. Locations are **station / city names**. Any lat/lon would be an external geocode of the research farm, not a CRIDA-supplied field.

### Dates

- Marketing claim: oldest **continuous** rice yellow stem borer from **1975**.
- Year widgets include **1959–1969**, skip **1970–72**, then **1973–2011**.
- Cascaded **Cuttack × Yellowstemborer-LT** from-years: **1996, 2007, 2010** only. So “from 1975” is **not true of every station × pest**. Completeness must be checked **after** a licensed extract.
- Database looks **frozen around 2011** (NAIP end; Excel template last-modified 2013). Not a live 2026 surveillance feed.

Generic weather module: **long-term normals** (daily/weekly/monthly/annual Tmax, Tmin, rainfall) for **383 districts** — climatology, not the 34,472 incidence panel.

CROPSAP GIS: Maharashtra district weekly pest-vs-weather overlays described as **2010–2025** on `gismaps.jsp` — **different product**, still view maps, not the rice/cotton 34k table.

---

## 5. Label type

**Grain:** one row per **standard meteorological week** at one **centre**, one **named pest/disease (and often stage or trap type)**, with co-located weather.

**`Pest Value`:** numeric. Units are **not** in the Servlet column header. The contributor workbook (`example format of agroclimatedss.xlsx`) has column **“Pest Value(Specify units)”** plus weather columns matching the table. That implies **heterogeneous units** across series.

**Pest/disease vocabulary (unfiltered union on Access Data):**

- Rice-like: Yellowstemborer (+ `-LT`, `-PT`), Brownplanthopper, Whitebackedplanthopper, LeafFolder, Greenleafhopper, ZigZagleafhopper, Gallmidge (+ Adult/Damage), Caseworm, LeafBlast, NeckBlast, BacteriaLeafBlight, AlternariaLeafBlight/Spot.
- Cotton-like: Mealybug, Miridbug (+ Damage), Jassid (+ Nymph), Thrips, Aphid, Whitefly, PinkBollworm / AmericanBollworm / SpottedBollworm (Adult, Damage, Egg, Larva), Spodoptera (+ LT/PT).

**Interpretation for modelling:** this is an **observational weekly incidence / trap / damage panel**, not image class and not KCC call volume. It is **not a single homogeneous target**: light-trap moth counts are not the same as percent deadhearts or jassid nymphs. Do not pool `Pest Value` across codes without a codebook from CRIDA.

Related literature (AICRIP/NCIPM, not this dump) typically uses **weekly cumulative light-trap catches** plus weekly weather means — consistent with `-LT` series, not proof of CropPest units.

**Coffee:** not in the crop list. Cannot label coffee leaf rust.

---

## 6. Licence and access conditions

| Source | Text |
| --- | --- |
| Footer | “© Central Research Institute for Dryland Agriculture and NAIP, **All Rights Reserved**.” |
| Disclaimer | Hyperlink + content disclaimer (accuracy; not a statement of law). **No open-data grant.** |
| Privacy | Site does not collect personal data by default. **No dataset reuse clause.** |
| Upload blurb | Contributors of *published* data are credited after scrutiny. Inbound only. |

**No Creative Commons, GODL-India, or ICAR Data Use Licence PDF** was found on this Tomcat app.

**Implication:** viewing a public JSP does **not** allow vendoring 34k rows into git, training, or a paper supplement. Treat as **CRIDA/ICAR copyright**. A **supervisor letter on institute letterhead** to Director, CRIDA and/or Dr Y. G. Prasad (contacts page: `ygprasad@gmail.com`; Director `director.crida@icar.gov.in`) is the legitimate path — same pattern as `weather_request.md`.

Do **not** script `Servlet1.jsp` across all crop × centre × pest × year combinations.

---

## 7. Claims this source could support **IF** a licensed extract existed

Aligned with `research/lit/claim_matrix.md`: only after a named file, codebook, and chronological protocol.

| Claim class | Supportable with a licensed dump? |
| --- | --- |
| Weekly weather–pest association at **named rice/cotton stations** (SMW, 1959/1975–2011, incomplete) | **Possibly**, per pest code, with units from CRIDA |
| Weather-only **forecast skill** vs persistence/climatology at those stations | **Possibly**, chronological / rolling-origin only |
| India-wide operational warning | **No** (12 stations, two crops, frozen ~2011) |
| Coffee / Chikkamagaluru / CLR / Western Ghats | **No** |
| Transport / wind identifying a pathogen source | **No** (no spore trajectory labels) |
| Farmer spray advice | **No** |
| Coordinates as CRIDA fields | **No** unless they ship a station list with lat/lon |
| “We used 34,772 open weekly records” | **No** until CRIDA confirms count and licence |

Honest sentence today: *“CRIDA’s NAIP CropPest DSS **describes** a weekly rice–cotton pest–weather archive (claimed n = 34,472; 12 locations; YSB from 1975). The public site allows filtered viewing, not bulk open download. PhytoGuard does not hold this file.”*

---

## 8. Go / no-go vs coffee as PRIMARY crop

**NO-GO for CropPest DSS as the PRIMARY PhytoGuard crop/label set.**

Reasons, in order:

1. **Not obtainable in bulk** under a public licence; live query is filter-only and currently brittle.  
2. **Wrong crop** for the coffee / Chikkamagaluru line in `claim_matrix.md` (`n = 44` weekly coffee is a different, local problem). CropPest has **zero coffee**.  
3. **No coordinates** in the product; 12 stations ≠ spatial epidemic map.  
4. **Era and completeness:** UI stops **2011**; “1975 continuous” is not true of every series checked.  
5. **Heterogeneous `Pest Value`** without a public codebook.

**Coffee stays the primary crop candidate** for a local weather–disease story (CCRI fortnightly/weekly CLR literature; local imagery is still not a forecast target).

**Optional later track (not Phase 0 primary):** if a teacher obtains a **written CRIDA grant** and a file with units, CropPest could be a **secondary rice/cotton station benchmark** — never a substitute for coffee, never an open default in this repo.

---

## 9. Suggested request text (if the supervisor wants the file)

Ask CRIDA/NAIP CPI for: (i) the Crop-Pest-Weather database **as a table** (all 12 centres, rice + cotton, with pest code, SMW, year, pest value, weather columns); (ii) a **codebook of units** per pest code; (iii) **station lat/lon** if they exist internally; (iv) **licence for student research / thesis**, non-redistribution if required; (v) confirmation of **n** and date coverage. Until that arrives, **do not train** on this source.

---

## 10. Audit method (what was and was not done)

- Fetched public HTML on 17 Oct 2026 (`AccessData.jsp`, crop-filtered pages, `Servlet1.jsp` table chrome, disclaimer, privacy, contacts, CD release, home, journals index, Agroclimates via search snippets).  
- Downloaded the **empty** upload template to read column names only.  
- Searched papers and KRISHI / data.gov.in for a dump; none found.  
- **Did not** log in, **did not** scrape weekly pest numbers, **did not** train models.
