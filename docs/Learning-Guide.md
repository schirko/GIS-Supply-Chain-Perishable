# Perishable Inventory Optimizer – Learning Guide

*Written 2026-12-21.* A plain-language account of what was built and why, for the next developer or Claude session. The decisions themselves, with dates and options, are in the Development Guide's *Decisions* table and in full in `decision_log.md`.

## What was built, in one page

**The question:** how much bread should each regional warehouse send out tomorrow? Too little and customers leave empty-handed; too much and bread is thrown away.

**The pieces, in order:**

```mermaid
flowchart LR
    A[Kaggle sales<br/>54 stores, 2013-2017] --> B[Store cities on a map<br/>notebook 02]
    B --> C[Four assumed warehouses<br/>nearest store assignment]
    A --> D[Daily demand per warehouse<br/>notebook 03]
    C --> D
    D --> E[Forecast tomorrow<br/>notebook 04]
    E --> F[Forecast range<br/>notebook 05]
    F --> G[Stocking rule<br/>notebook 06]
    G --> H[App<br/>Milestone 5]
```

*How to read it:* each box is one stage, with the notebook that does it. Geography (top) and sales (bottom) meet in the daily demand table; everything after that builds on the forecast.

1. **Geography.** The 54 stores sit in 22 cities. Each city was located with OpenStreetMap and checked against its province (Natural Earth boundaries). Four warehouse sites were assumed (the chain's real ones aren't public) and each store goes to the nearest one.
2. **Demand.** Daily units sold per warehouse, counting only open stores. Bread and bakery was chosen first: it's the steadiest family and goes stale fastest.
3. **Forecast.** A gradient boosting model predicts tomorrow's units per open store from recent days and the weekday. It misses by 3.74% on 56 days it never saw, against 6.92% for the best simple rule.
4. **Range.** The model's past misses (as a ratio, actual ÷ forecast) turn one number into a range: an 80% range held 90.6% of test days.
5. **Stocking rule.** If a stockout costs Cu and a wasted unit Co, stock at the Cu ÷ (Cu + Co) point of that range (the newsvendor rule). With a stockout assumed twice as costly, stock = forecast × 1.033.

## Why it was done this way (the ideas worth knowing)

- **Never let the model see the future.** Data is split by date, never shuffled, and the last 56 days were scored exactly once. Choices were made on the 56 days before. This is why the test numbers can be trusted.
- **Beat a simple rule first.** Every model was compared with "repeat last week" and "median of recent weeks". A complex model that doesn't beat them isn't worth keeping.
- **Work in ratios, not units.** Quito sells about ten times what Santo Domingo does. Predicting units per open store, and errors as ratios, lets one model and one range work for all four.
- **Sales are not demand.** A sold-out shelf hides how much more could have sold, so stockouts are undercounted. Every result says so.
- **The cost of a stockout is an assumption.** The data has no prices. So the rule takes the cost ratio as an input and shows the trade-off, rather than hiding a guess.
- **Honest results beat good-looking ones.** On the test weeks the stocking rule cost about 8% more than the plain forecast, because those weeks were easier than the weeks the buffer was learned from. That's written up, not tuned away.

## What was learned

- Straight-line distance crosses the Andes: four cities are close calls between two warehouses, and only road distance could settle them.
- Geocoders make quiet mistakes (Libertad matched a Guayaquil neighbourhood; Ibarra returned a point in the wrong province). Every point has to be checked.
- Level shifts in the history (dairy and poultry doubling in one week of 2013, bread rising 25–30% in 2014) are easy to miss in summary tables and obvious in charts. Look at the whole history before choosing.
- Forecast ranges learned on one period can be too wide or too narrow on the next; checking coverage on held-out days is the only way to know.

## Rules for working on this project

One line each, with why. This is the one place they live.

- **Never use the Kaggle contest's `test.csv` or `sample_submission.csv`;** the test set is the last 56 days of `train.csv`. Why: a portfolio project, not a contest; keeps the test honest.
- **Never score the test days more than once per decision, and never tune on them.** Why: the test numbers stop meaning anything.
- **Never commit `data/raw/`, `data/external/`, `data/processed/` or `.env`.** Why: the Kaggle data may not be redistributed, and `.env` holds a local path.
- **Never write the portfolio's `scott/index.html`, `styles.css` or `backbar.css`;** publish only into `scott/gis-supply-chain/perishable/` and the card screenshot in `scott/images/screenshots/`. Why: other projects' card edits were lost this way (decision log entry 12).
- **Every generated page keeps noindex, the shared back bar, the portfolio favicons and absolute `/scott/` links.** Why: the portfolio's ADD-A-PROJECT.md requires it.
- **Every analysis step is documented in its notebook as code, result, then explanation,** under "What we are looking for", "How we got here (the process)", "How to read it", "What it means", "What's next and why" and "Assumptions and limits". Explanations are written after the owner and Claude read the results together. Why: documentation is the main point of the project for the owner and employers.
- **The owner runs the notebooks in PyCharm;** Claude reads the saved outputs and doesn't rely on its own runs for the record. If a notebook's saved results come from anywhere else, it says so at the top (standard 3.14).
- **Give Git and Python commands as one or two PowerShell blocks,** each starting with `cd` to the project's full path, with the `.venv` activated on the next line. Why: the owner copies them once.
- **Primary Claude does the thinking;** helper agents only when the owner says so.
- **Update `docs/Site-Milestones.md` whenever a milestone starts or finishes, then rebuild the page.** Why: the page's milestone line and the Desk read it.
- **Keep the decision log, process notes, README, plan doc, Development Guide and DISASTER_RECOVERY.md up to date in the same change.** Why: the project has to be rebuildable and explainable from its documents.
- **Until there are automated tests (E28), the build's own checks stand in before each push:** `python -m src.verify_data` prints "All files match.", `python -m src.build_site` reports no SKIPPED notebook and no missing description, and changed notebooks still match DISASTER_RECOVERY.md section 3.5. Why: instructions 15 ask for the full suite before each push, and these are what the project has today.
- **Anything made as an artifact or a Claude Doc is also saved as a file here, and the file is the master;** the plan doc, for example, is exported to `docs/project_plan.md` (E05). Why: instructions 15; a Claude Doc isn't part of the project folder.
- **Refer to people by role ("the owner"), never by name, in the documents.** Why: Docs standard rule 13.

## Other files a new session should know about

- `docs/decision_log.md`: the full decision record (16 entries).
- `docs/forecast_process_notes.md`: every number and option tried in the forecast work.
- `docs/DISASTER_RECOVERY.md`: the full rebuild, with check numbers (this project's Disaster-Recovery document).
- `data/CHECKSUMS.txt` and `src/verify_data.py`: prove the data is the original.
- `src/build_site.py`, `src/site_template.html`, `src/site_facts.json`: build the public page.
- `src/make_doc_charts.py`: the charts in the documents.
- The plan doc (Claude doc), linked from the Development Guide's Overview.
- There is no `CLAUDE.md`.
