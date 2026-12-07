# Can you “change it to India later?”

**The code/pipeline: yes.**  
**The scientific claims: only if a new India table has the same kind of rows.**

Swap = replace the CSV, not rename `region` from Brazil to Karnataka.

Required columns (see `src/disease/schema.py`):

`date, season, site, crop, disease, rainfall, tmin, tmax, rh_min, rh_max, incidence`

Plus lat/lon if you want ERA5/POWER alignment.

| You cannot swap by… | Why |
| --- | --- |
| Keeping Brazil wheat-blast skill and writing “India coffee early warning” | Wrong crop, pathogen, climate |
| Using CAPTEX (Ohio, 1983, inert tracer) as Indian spore proof | Different continent and physics target |
| Retraining on n=44 CCRI and calling it done | Already failed 2019 transfer |

Public stand-in now: **r4pde BlastWheat (Brazil)** + **NASA POWER** weather. India letters still needed for an India paper.
