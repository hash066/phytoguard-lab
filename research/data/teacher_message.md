# Message to send your teacher (copy everything below the line)

---

Subject: PhytoGuard — requesting both coffee and rice/cotton labelled series, plus CDS/IMD/HYSPLIT access

Sir/Madam,

I am doing the India AIML early-warning study (PhytoGuard) as two tracks that share one method, not as two unrelated projects.

**What we already have (public)**  
- Coffee: Frontiers CC BY 4.0 weekly table from CCRI (44 weeks, 2018–2019, one nursery). Paper: https://www.frontiersin.org/journals/climate/articles/10.3389/fclim.2026.1733203/full (DOI 10.3389/fclim.2026.1733203). A leak-free 2018-train / 2019-test split at the same site gives negative R², so this table alone cannot support a Q1 forecast claim.  
- Transport: NOAA CAPTEX tracer (https://www.arl.noaa.gov/hysplit/datem/). Our Gaussian-puff holdout correlation is negative. CAPTEX is an inert North American tracer, not a plant pathogen.

**Join point (both tracks)**  
Same weather alignment (ERA5 + IMD), same leak-free ML protocol (logistic / RF / XGBoost, chronological split), and Module A validated only on CAPTEX. Coffee stays a weather-driven nursery case (splash-limited). Rice blast is the only place we would later test a transport feature, if labels exist. We will not mix coffee rows with rice rows or claim wind identifies a pathogen.

I request your help to write / forward institute letters for the following. Exact pages and emails:

**Track A — coffee (extra labels)**  
- Institute: Central Coffee Research Institute, Balehonnur (Coffee Board).  
  https://coffeeboard.gov.in/About_Us.aspx  
  https://coffeeboard.gov.in/directory.html  
- To: Director of Research, Dr M. Senthilkumar — drccri2022@gmail.com / dr.coffeeboard@nic.in  
  Copy: Joint Director Dr C. Babou — jdrcoffeeboard@gmail.com  
  Copy: Head, Plant Pathology, Dr S. Soundara Rajan — soundarpatho.cb@gov.in  
  Copy: corresponding author of the 2026 paper, A. P. Ranjini — ccpranju@gmail.com  
- Ask for: additional years and/or other coffee nurseries (Koppa, Mudigere, Chikkamagaluru, N.R. Pura) with weekly incidence and severity, cultivar, dates, on-site weather; written permission for a student paper (co-authorship welcome); Sv/spore sheet if it exists (it is not in Table S1).

**Track B — rice/cotton (larger weekly panel)**  
1. ICAR-CRIDA CropPest DSS (view-only publicly; All Rights Reserved — do not scrape).  
   Portal: http://www.icar-crida.res.in:8080/naip/AccessData.jsp  
   Contacts page: http://www.icar-crida.res.in:8080/naip/contacts.jsp  
   To: Director, CRIDA — director.crida@icar.gov.in  
   Copy: Dr Y. G. Prasad — ygprasad@gmail.com  
   Ask for: licensed weekly extract of **named diseases** (e.g. rice LeafBlast / NeckBlast / BLB, not only light-trap insects) + weather, several of the 12 stations, codebook for `Pest Value` units, station lat/lon if held internally.  
2. Strongest Track B candidate found in the public-discovery pass (data **not** in a public CSV; authors state “available upon reasonable request”):  
   Paper: *Climate-Based Prediction of Rice Blast Disease…* (MDPI Crops/AgriEngineering 2024)  
   https://doi.org/10.3390/crops6040246  or  https://www.mdpi.com/2624-7402/6/4/246  
   Weekly IRRI PDI + weather, **three sites** (Thanjavur, Tirunelveli, Coimbatore), **2015–2023**.  
   Corresponding author: Gopalakrishnan Chellappan, Dept of Plant Pathology, TNAU. Faculty listing: pcgopalagri@gmail.com  
   Copy: Dept of Rice — rice@tnau.ac.in  
   https://agritech.tnau.ac.in/expert_system/paddy/institutes.html  
   Copy: co-author Santosha Rathod / ICAR-IIRR — director.iirr@icar.gov.in (https://www.icar-iirr.org)  
   Ask for: the weekly PDI table used in that paper, station weather, and a written student-research licence. Do not mix with coffee S1.

**Weather (both tracks)**  
We already pulled **public WeatherBench 2 ERA5 at ~1.5°, 6-hourly**. Versus CCRI on-site weather (n=44 weeks; **not** used as disease labels): rainfall r=0.36 (ERA5 too dry by ~23 mm), Tmin r=0.07, Tmax r=−0.36. Dewpoint on that cube is **all NaN**, so RH cannot be compared. 0.25° ARCO chunks are global and were not downloaded.  
- Copernicus CDS / ERA5 **hourly 0.25°** is still required:  
  https://cds.climate.copernicus.eu/  
  Dataset: https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels  
  Variables: 10m_u_component_of_wind, 10m_v_component_of_wind, 2m_temperature, **2m_dewpoint_temperature**, total_precipitation, boundary_layer_height.  
  Student can register with institutional email; kindly permit use of the college email and, if needed, sign the CDS licence.  
- IMD historical observations / gridded rainfall:  
  Portal: https://dsp.imdpune.gov.in/  
  Observations: data.service@imd.gov.in  
  Gridded: cmagpune@gmail.com  
  First window: Chikkamagaluru / Balehonnur 2018–2019; later the CRIDA/TNAU stations. Purpose: compare fine ERA5 and IMD with nursery weather. Weather will not be used as disease labels.

**Transport comparison (Module A)**  
- NOAA HYSPLIT: https://www.arl.noaa.gov/hysplit/  
  READY: https://www.ready.noaa.gov/HYSPLIT.php  
  DATEM/CAPTEX: https://www.arl.noaa.gov/hysplit/datem/  
  We already compared a constant 60° puff with ERA5-steered winds on CAPTEX: log-correlation improved from −0.34 to −0.13 but RMSE and FAC2 did not; this is **not** HYSPLIT. Kindly allow student HYSPLIT registration for the same receptors/times. This does not validate Indian fungal outbreaks.

**Leads only (not bulk training sets)**  
- ISRO Bhuvan pest/disease: https://bhuvan-app1.nrsc.gov.in/pest/pest.php — please advise if NRSC/Bhuvan can export dated, coordinated reports.  
- ICAR-NBAIR survey form: https://databases.nbair.res.in/AICRP/pest_report.php — schema/contact path only.

We will keep using public coffee S1 and CAPTEX in the lab while these letters go out. We will not claim an operational India warning system until extra labelled series arrive.

I can attach a one-page methods note and the dataset register (`data/catalog.csv`) if helpful.

Thank you.

---
