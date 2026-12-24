# Perishable Inventory Optimizer – Beginning-End Development Guide

*Written after the fact (2026-12-21): the project's history until now was kept in the decision log, the forecast process notes, the notebooks and the plan doc's progress log. This guide pulls it together and links to them; it does not replace them.*

## Overview

A learning and portfolio project that recommends how much of a perishable product (bread and bakery first) each of four regional warehouses in Ecuador should stock, balancing stockouts against waste. It uses the Kaggle "Store Sales – Time Series Forecasting" data (Corporación Favorita) and real geography.

| | |
|---|---|
| Local folder | `B:\Development\Python\gis-supply-chain-perishable` (moved from `B:\_Dev\Python` on 2026-11-19) |
| GitHub | https://github.com/schirko/gis-supply-chain-perishable (public), branch `master` |
| Public page | https://schirko.com/scott/gis-supply-chain/perishable/ (built into the Schirko repo; noindex) |
| Plan | Claude doc "Perishable Inventory Optimizer: Project Plan", https://claude.ai/code/artifact/15319a10-a679-4c1f-b9b9-c40583dd09da |
| Status | Milestone 5 of 7 (the app) is next; see `Site-Milestones.md` |

**The other documents:**
- `Project-Brief.md`: why the project exists, goals, scope.
- `Site-Milestones.md`: the milestone table (also read by the page build).
- `Enhancements-and-Bugs.md`: the task list.
- `decision_log.md`: every decision in full (16 entries), the detailed source for the Decisions table below.
- `forecast_process_notes.md`: every number and option tried in the forecasting work, step by step.
- `DISASTER_RECOVERY.md`: the full rebuild from nothing (this project's Disaster-Recovery document, kept under its original name).
- `Fallback-Guide.md`, `Training-Guide.md`, `Learning-Guide.md`, `Security.md`, `Case-Study.md`.
- `../notebooks/`: the analysis, one notebook per step (01 to 06).
- `../README.md`: the short version, with findings so far.
- `../data/raw/README.md`, `../data/external/README.md`, `../data/reference/README.md`: where each data file comes from.

## Tech stack and outside services

- **Language:** Python 3.14 (exact version in `.python-version`); packages in `requirements.txt`, exact versions in `requirements-lock.txt`.
- **Main libraries:** pandas, GeoPandas and Shapely (maps and distances), scikit-learn (HistGradientBoostingRegressor, ridge), Plotly and matplotlib (charts), nbconvert and markdown (the project page), Jupyter notebooks run in PyCharm.
- **Hosting:** none of its own yet. The project page is static files inside the Schirko repo, which the portfolio project deploys on the owner's VPS through Coolify. The app (Milestone 6) will run on the same VPS.
- **Outside services:**

| Service | What for | Limits | Key |
|---|---|---|---|
| Kaggle | Download of the sales data (once, by hand) | Needs a free account and accepting the competition rules | Kaggle sign-in only; no key is stored in the project |
| Natural Earth (naciscdn.org) | Province boundaries, v5.1.1 (once, by hand) | Public domain | None |
| OpenStreetMap Nominatim | City coordinates (notebook 02) | About one request a second; results can change | None |
| cdnjs (Plotly 2.35.2) | Interactive charts on the exported notebook pages | Public CDN | None |
| GitHub | Code hosting | Free public repo | The owner's GitHub sign-in, not stored here |

- **Local AI models:** none.

## Decisions

The full reasoning, evidence and limits for each are in `decision_log.md` (entry number in brackets).

| Date | Decision | Options considered | Why | Revisit if |
|---|---|---|---|---|
| 2026-10-06 | Kaggle Store Sales (Favorita, Ecuador) as the dataset (1) | Favorita's larger item-level dataset; a synthetic US network; US Census, NOAA and USDA data as companions | Real sales and real geography, small enough for a laptop and a web app | A dataset with real warehouse locations or prices becomes available |
| 2026-10-06 | Never use the contest's test file; hold out the last 56 days of `train.csv` (2) | Using `test.csv` / `sample_submission.csv` | A portfolio project, not a contest entry; keeps a clean, honest test | — (permanent rule) |
| 2026-10-06 | Nine perishable families on the shortlist (3) | Including FROZEN FOODS and GROCERY I | Short shelf life is what makes the stocking problem interesting | A second product family is added |
| 2026-10-08 | City coordinates from OpenStreetMap, each checked by hand (4) | Not recorded | Free; every point checked on a map; one wrong match (Libertad) fixed | A routing service is added (E10) |
| 2026-10-08 | Province boundaries from Natural Earth v5.1.1 (5) | Not recorded | Public domain; used to check every city's province (Ibarra fixed) | Natural Earth changes the file |
| 2026-10-08 | Four assumed warehouses: Quito, Guayaquil, Cuenca, Santo Domingo (6) | Three sites; three sites plus Manta | Shortest store-weighted distance (42.6 km) and longest (164.6 km) | Real warehouse sites are known |
| 2026-10-12 | Each store goes to its nearest warehouse by straight line (7) | Road or drive-time distance; weighting by sales | Simple and checkable; four close calls named | Drive-time areas are built (E10) |
| 2026-10-13 | Count only open stores; flag outliers, don't delete them (8) | A fixed percentile cut-off; dropping zero rows | Families differ too much for one cut-off; zero rows include real quiet days | — |
| 2026-10-17 | BREAD/BAKERY first, trained from 2015 (9) | MEATS (runner-up), DAIRY, POULTRY, DELI, EGGS, PREPARED FOODS | Steadiest, cleanest, strong weekly rhythm, short shelf life | The app is extended to a second family (E12) |
| 2026-11-12 | Time-ordered split, one-day-ahead forecasts, WAPE as the headline score, test scored once (10) | Random split; total units as the target; promotions as a feature | Matches how the forecast would be used; avoids looking ahead | Forecasts are needed several days ahead |
| 2026-11-15 | Publish a project page on the portfolio, built by script (11) | A hand-written page | Rebuilt from the notebooks every time, so it can't drift | The portfolio changes its rules |
| 2026-11-16 | Never write the portfolio's `scott/index.html` (12) | — | Two card edits elsewhere had been lost to stale copies | — (standing rule) |
| 2026-11-23 | Forecast ranges from pooled validation error ratios (13) | Per warehouse; per weekday; per warehouse and weekday | Simplest that held up, with the most data per percentile | More history allows per-warehouse ranges (E11) |
| 2026-11-28 | Disaster recovery runbook, data checksums and a version lock (14) | Relying on the README and backups | Makes a rebuild provable, not hoped for | Hosting is added (Milestone 6) |
| 2026-11-28 | Stocking rule: forecast × a newsvendor multiplier, cost ratio 2× by assumption (15) | Plain forecast; per-warehouse buffers; retuning on test | Sizes protection to known errors; the cost ratio stays adjustable | A rolling buffer is tried (E09) or real costs are known |
| 2026-12-19 | Project page shows milestone progress and a notebook index (16) | — | Asked for by the portfolio project | The portfolio changes its rules |
| 2026-12-21 | Adopt the Project Documents Standard, version 11, as a Project (no brand) | — | Asked for by IntelliDec Desk; makes the project easier to hand on, rebuild and show | The project gets a brand (then adopt the business set) |

## Steps

Each milestone's work, what was built and how it was checked. The full detail of every step is in the notebooks (code, result, explanation), `decision_log.md` and `forecast_process_notes.md`; the dated history is the plan doc's progress log.

1. **Milestone 1: data audit (2026-10-06 to 2026-10-07).** Notebook 01 checked the files, structure, dates, product families, missing values and duplicates. *Checked:* 33 families, 1,688 calendar days with 4 Christmas Days missing, clean sales data, 43 blank oil prices.
2. **Milestone 2: GIS foundation (2026-10-08 to 2026-10-12).** Notebook 02 located the 22 store cities, checked each against its province, chose the warehouse setup and assigned the 54 stores. *Checked:* every point viewed on a map; two wrong points fixed; 25 / 16 / 7 / 6 stores per warehouse; farthest store 164.6 km.
3. **Milestone 3: demand and forecast (2026-10-13 to 2026-11-16).** Notebook 03 built daily demand per warehouse, found closed store-days and unreliable families, and chose BREAD/BAKERY. Notebook 04 split the data by time, built simple baselines and three models, and scored the test window once. *Checked:* 60,624 daily rows; 7,330 closed or not-yet-open store-days excluded; test WAPE 7.80% (naive), 6.92% (median of 8), 3.74% (model).
4. **Project page (2026-11-15).** `src/build_site.py` exports the notebooks and docs into the portfolio folder. *Checked:* page opened live; back bar and noindex present.
5. **Milestone 4: ranges and stocking rule (2026-11-23 to 2026-11-28).** Notebook 05 built forecast ranges; notebook 06 the stocking rule. *Checked:* the 80% range held 90.6% of test days; the rule's multiplier is 1.033 and stockout days fell from 44% to 24%; the owner's run matched an independent run in Claude's workspace.
6. **Recovery and documents (2026-11-28 to 2026-12-21).** Disaster recovery runbook with data checksums (`python -m src.verify_data`), then the documents in this standard. *Checked:* all downloaded files match their checksums.
7. **Next: Milestone 5, the app** (task E01).

## Change log

| Date | What changed | How it was checked |
|---|---|---|
| 2026-10-06 | Project folder, public GitHub repo, notebook 01 started | Repo opened on GitHub |
| 2026-10-07 | Milestone 1 complete | Notebook 01 run end to end, conclusion written |
| 2026-10-12 | Milestone 2 complete; service-area map saved | Every city point checked on the map |
| 2026-10-17 | First product family chosen | Comparison table and weekly charts in notebook 03 |
| 2026-11-12 | Notebook 04 built; test scored once | Numbers recorded in decision log entry 10 |
| 2026-11-15 | Project page published on the portfolio | Page opened at schirko.com/scott/gis-supply-chain/perishable/ |
| 2026-11-16 | Milestone 3 complete | Notebook 04 explanations read through with the owner |
| 2026-11-19 | Paths updated after the folder move to `B:\Development\Python` | Searched every file for the old path |
| 2026-11-23 | Notebook 05 (forecast ranges) | Outputs read; coverage numbers recorded |
| 2026-11-28 | Disaster recovery runbook, `data/CHECKSUMS.txt`, `src/verify_data.py`, version lock | `python -m src.verify_data`: all files match |
| 2026-11-28 | Notebook 06 (stocking rule); Milestone 4 complete | Owner's saved outputs matched an independent run |
| 2026-12-08 | Project page status changed to Live | Page rebuilt and pushed |
| 2026-12-19 | Milestone line, `milestones.html`, `notebooks/index.html`, favicons, absolute links | Test build checked for back bar, favicons, milestone line and `id="notebooks"` |
| 2026-12-24 | Adopted instructions version 15: Instructions 15 in Site-Milestones.md; build checks named as the stand-in for tests (Learning Guide rules; task E28 to add tests); DISASTER_RECOVERY.md section 5 links to the shared infrastructure document; Desk feedback E29 (folder-name case) | Docs standard (11) and security checklist (3) versions re-read on disk: unchanged |
| 2026-12-22 | Git history secret scan (security S35, task E20) run by the owner with IntelliDec Desk's git-based scan: no matches; S35 marked Done (now 3 Done, 6 Partly, 2 Not yet, 26 Doesn't apply, 16 Shared) | Both scan commands printed nothing (all branches) |
| 2026-12-22 | Security.md: items served by schirko.com relabelled "Shared (project: schirko.com)" as IntelliDec Desk advised; E26 and E27 closed; E20 now uses the Desk's git-based scan. Adopted instructions version 13. | Labels checked row by row; Site-Milestones.md reads Instructions 13 |
| 2026-12-22 | Security checklist version 3 worked through in Security.md (53 items: 2 Done, 7 Partly, 2 Not yet, 26 Doesn't apply, 16 Shared), plus an Incident plan section; tasks E19 to E25, Desk feedback E26 and E27; `**Security checklist:** 3` in Site-Milestones.md | Code search of the cloned public repo, `pip-audit` on the lock file, `.gitignore` read, outside scripts listed from a test build (all 2026-12-22 except the build, 2026-12-21) |
| 2026-12-21 | Adopted shared Claude instructions version 11 (`**Instructions:** 11` in Site-Milestones.md; E14 closed) | Instructions read from the Claude project; Site-Milestones format checked against them |
| 2026-12-21 | Adopted Project Documents Standard 11 (Project): Project-Brief, this guide, Enhancements-and-Bugs, Security, Fallback-Guide, Training-Guide, Learning-Guide, Case-Study; `src/make_doc_charts.py`; Site-Milestones gains Status, Docs standard and Target date; the owner's name replaced by "the owner" in DISASTER_RECOVERY.md | Test page build with the new milestone table; chart numbers matched decision log entries 10 and 15 |

## Sections added beyond the standard

None yet.
