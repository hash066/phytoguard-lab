# Other Indian portals and image sets

**Audit date:** 2026-10-17

| Source | URL | Export? | Label type | Use |
| --- | --- | --- | --- | --- |
| ISRO Bhuvan Agriculture Pest/Disease | https://bhuvan-app1.nrsc.gov.in/pest/pest.php | Filters in UI; bulk dump not confirmed | Reports with severity/date if filled | Coverage scouting only |
| ICAR-NBAIR AICRP pest form | https://databases.nbair.res.in/AICRP/pest_report.php | Form schema, not a dump | Survey incidence/severity fields | Schema + contact path |
| KCC-Pulse | https://huggingface.co/datasets/judicialmind/KCC-Pulse | Yes (aggregated calls) | **Call counts**, not field incidence | Proxy only; **not** primary labels |
| data.gov.in Kisan Call Centre | Open Government Data | Varies | Helpline volume | Same as KCC |
| PlantVillage | github.com/spMohanty/PlantVillage-Dataset | Yes | Image class of **existing** symptoms | Optional vision module later |
| PlantDoc | github.com/pratikkayal/PlantDoc-Dataset | Yes | Wilder images, still not dated outbreaks | Optional vision stress test |

KCC and images **fail** the Phase 0 rule: we need dated farm/plot/station **observed incidence or severity**.

Follow-up notes: Bhuvan ToS is view-oriented; NBAIR `pest_report.php` returned HTTP 500 (no CSV) in the portal audit; KCC-Pulse compilation is CC BY-NC-SA and remains a **call-count proxy**. DATEM/CAPTEX is public-domain inert PMCH, not spores.

