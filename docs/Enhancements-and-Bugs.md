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
| E15 | Task | Docs standard 11, partial adoption: what's left is E04 (a restore test, which the Fallback and Disaster-Recovery documents depend on). Close when it is done and drop "(partial, see E15)" from Site-Milestones.md. | P2 |
| E16 | Docs | Desk: standard rule 4 and the "Not found" list, match `DISASTER_RECOVERY.md` (underscore) as Disaster-Recovery.md, because older projects used underscores and the Desk currently only ignores case. | P3 |
| E17 | Docs | Desk: standard 3.7 and 3.8, allow one document to cover both the local rebuild and the outside services when a project has no server yet, because here DISASTER_RECOVERY.md already holds the full local rebuild and Fallback-Guide.md now mostly points to it. | P3 |
| E18 | Docs | Desk: standard 3.4, say how a project that publishes its milestone table on a public page should treat the "Target date" column (blank or "—" everywhere is allowed?), because this project has no target dates and shows the table to employers. | P4 |
| E19 | Task | Security S24: the generated pages load some outside scripts that aren't pinned or don't carry Subresource Integrity. Self-host them with the page, or pin each one and add `integrity=` (the build sets them); check the notebooks still draw their charts. A strict Content Security Policy would also need the notebook exports' inline scripts moved out (S11). | P2 |
| E21 | Task | Security S20 and S21: do the first monthly package update (raise the pins, rerun notebooks 04 to 06, compare the check numbers, regenerate `requirements-lock.txt`), run `pip-audit` again, and raise the image library flagged on 2026-12-22 as soon as a fixed version exists. | P2 |
| E22 | Task | Owner: security S46, confirm in the GitHub repo's Settings → Security that secret scanning, push protection and Dependabot alerts are on; record the date. | P2 |
| E23 | Task | Owner: security S53, with a notebook running in PyCharm, check the Jupyter port listens on 127.0.0.1 only (`netstat -ano`), and record the date. | P3 |
| E24 | Task | Security S40: ask the Schirko project whether schirko.com's privacy notice lists the outside services the project page makes browsers contact (Google Fonts, cdnjs / Cloudflare, cdn.plot.ly). Self-hosting them (E19) would remove most of them. | P3 |
| E25 | Task | Security S36: before the app goes live (Milestone 6), run an OWASP ZAP baseline scan of the project pages and the app, and re-do the security checklist for the app (sign-in, input, server and AI rows may change). | P2 |
| E28 | Task | Add automated tests (pytest): the page build's milestone-table parser and notebook-status rules, `src/verify_data.py`, and a check that the saved results reproduce the headline numbers (test WAPE 3.74%, 80% range coverage 90.6%, stock multiplier 1.033). Until then the build's own checks stand in before each push: `python -m src.verify_data`, a `python -m src.build_site` run with no SKIPPED notebooks or missing-description warnings, and the notebook check numbers in DISASTER_RECOVERY.md section 3.5 (instructions 15). | P3 |
| E29 | Docs | Desk: instructions "Project folder" line, write it as `B:\Development\Python\gis-supply-chain-perishable` (lower case), because that is the folder's and the GitHub repo's real name; Windows ignores the case, but commands and docs copied from the instructions would differ from the rest of the project. | P4 |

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
| E14 | Task | Owner: confirm which version of the shared Claude instructions this project follows, so `**Instructions:** N` can be added to Site-Milestones.md. Answered: the Claude project now has Instructions version 11. | P2 | 2026-12-21 |
| C11 | Docs | Docs standard 11: Project Brief, Development Guide, this task list, Security, Fallback Guide, Training Guide, Learning Guide and Case Study written. | P2 | 2026-12-21 |
| C12 | Docs | Security checklist version 3 worked through and recorded in Security.md, with an incident plan. | P2 | 2026-12-22 |
| E26 | Docs | Desk: security checklist "Shared items", add a "Shared (portfolio)" case for a project whose pages are served by another project's site, because this project's transport, header, DNS and monitoring items (S1 to S3, S16, S22 to S23, S25 to S26, S28, S30, S32, S48) are set by the portfolio, not by the company server or a suite core. | P3 | 2026-12-22 |
| E27 | Docs | Desk: security checklist "How to check from here", add the secret-scan command (S35) to the PowerShell checks run from the owner's PC, because Claude's cloud workspace may not be allowed to download a scanner. | P3 | 2026-12-22 |
| E20 | Task | Owner: security S35, run IntelliDec Desk's git-based secret scan (Security-Checklist.md, "How to check from here") in the project folder from the PC: no download needed, it lists commits and files and never prints a key; record the date and result in Security.md (S35). | P1 | 2026-12-22 |
