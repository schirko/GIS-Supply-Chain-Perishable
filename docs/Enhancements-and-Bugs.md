# Perishable Inventory Optimizer – Enhancements and Bugs

The one task list for this project. IDs are never renumbered. An item that needs the owner starts with "Owner:". Feedback on the documents standard starts with "Desk:".

**Priority:** P1 = next, blocks the current milestone · P2 = needed before the project is finished · P3 = worth doing, not blocking · P4 = after the last milestone, if time allows.

Started 2026-12-21 from the milestones, the plan doc's open items and the "Limits" notes in the decision log. Earlier work was tracked in the plan doc's progress log and the decision log; it is summarized in the Closed table below.

## Open

| # | Type | Description | Priority |
|---|---|---|---|
| E01 | Feature | Milestone 5: Streamlit app. The user sets the cost of a stockout (or a service level) and sees the recommended stock per warehouse, expected waste and stockouts, the trade-off curve and the service-area map. | P1 |
| E02 | Feature | Milestone 6: deploy the app on the VPS (Coolify) and finish the write-up; fill in DISASTER_RECOVERY.md section 5. | P2 |
| E03 | Feature | Milestone 7: presentation (slides, PNG charts, an HTML version on the project page and a PowerPoint download), modeled on the meat-prices project. | P3 |
| E04 | Task | First test restore: clone into a scratch folder and follow DISASTER_RECOVERY.md sections 3.1 to 3.5, compare the check numbers, log the result. | P1 |
| E05 | Task | Owner: export the plan doc (Export → Markdown) to `docs/project_plan.md`, so the repository holds a copy of it. Repeat after each milestone. | P2 |
| E06 | Task | Owner: confirm the source and meaning of `data/raw/perishable food supply chain.xlsx` (not used; local only). | P3 |
| E07 | Task | Owner: check the Kaggle competition's data-use rules before anything derived from the data is published beyond the current page. | P2 |
| E08 | Task | Decide where the app's input files live for the VPS: `data/processed/` is git-ignored, so either commit small app-ready files (for example `data/app/stocking_multipliers.csv`) or build them during deployment. Part of E01. | P2 |
| E09 | Enhancement | Learn the stocking buffer from a rolling window of recent errors, so it shrinks when the forecast is doing well (on the test weeks the fixed 3.3% buffer over-protected; decision log entry 15). | P3 |
| E10 | Enhancement | Drive-time service areas from a routing service, to settle the four close-call cities (Riobamba, Guaranda, Machala, Ambato; decision log entry 7). | P4 |
| E11 | Enhancement | Per-warehouse forecast ranges once more history is available (the pooled range is tight for Santo Domingo and Cuenca; entry 13). | P4 |
| E12 | Enhancement | Second product family (MEATS, the runner-up in entry 9). | P4 |
| E13 | Bug | Cosmetic: the "validation" and "test" labels overlap on the notebook 04 split chart (cell 4c) and the front-page demand chart. | P3 |
| E14 | Task | Owner: confirm which version of the shared Claude instructions this project follows, so `**Instructions:** N` can be added to Site-Milestones.md (the Claude project has no instructions set). | P2 |
| E15 | Task | Docs standard 11, partial adoption: what's left is E14 (Instructions line) and E04 (a restore test, which the Fallback and Disaster-Recovery documents depend on). Close when both are done and drop "(partial, see E15)" from Site-Milestones.md. | P2 |
| E16 | Docs | Desk: standard rule 4 and the "Not found" list, match `DISASTER_RECOVERY.md` (underscore) as Disaster-Recovery.md, because older projects used underscores and the Desk currently only ignores case. | P3 |
| E17 | Docs | Desk: standard 3.7 and 3.8, allow one document to cover both the local rebuild and the outside services when a project has no server yet, because here DISASTER_RECOVERY.md already holds the full local rebuild and Fallback-Guide.md now mostly points to it. | P3 |
| E18 | Docs | Desk: standard 3.4, say how a project that publishes its milestone table on a public page should treat the "Target date" column (blank or "—" everywhere is allowed?), because this project has no target dates and shows the table to employers. | P4 |

## Closed

| # | Type | Description | Priority | Closed |
|---|---|---|---|---|
| C01 | Feature | Milestone 1: data audit and dataset choice (notebook 01). | P1 | 2026-10-07 |
| C02 | Feature | Milestone 2: GIS foundation, store locations, warehouse sites and service areas (notebook 02). | P1 | 2026-10-12 |
| C03 | Feature | Milestone 3: demand by warehouse and the bread and bakery forecast (notebooks 03 and 04). | P1 | 2026-11-16 |
| C04 | Feature | Public project page on the portfolio, built by `src/build_site.py` (decision log entry 11). | P2 | 2026-11-15 |
| C05 | Feature | Milestone 4, step 1: forecast ranges (notebook 05). | P1 | 2026-11-23 |
| C06 | Task | Update paths after the project folder moved to `B:\Development\Python`. | P1 | 2026-11-19 |
| C07 | Docs | Disaster recovery runbook, data checksums and version lock (decision log entry 14). | P2 | 2026-11-28 |
| C08 | Feature | Milestone 4, step 2: stocking rule (notebook 06). Milestone 4 complete. | P1 | 2026-11-28 |
| C09 | Feature | Project page status changed to Live (status line; card badge passed to the portfolio project). | P3 | 2026-12-08 |
| C10 | Feature | Project page: milestone progress line, milestones page and notebook index (decision log entry 16). | P2 | 2026-12-19 |
| C11 | Docs | Docs standard 11: Project Brief, Development Guide, this task list, Security, Fallback Guide, Training Guide, Learning Guide and Case Study written. | P2 | 2026-12-21 |
