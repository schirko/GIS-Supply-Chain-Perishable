# Perishable Inventory Optimizer: A Case Study

**A portfolio project · IntelliDec LLC**
**Version:** 1.0 · **Updated:** 2026-12-21 · **Status:** Analysis complete (Milestone 4 of 7); the interactive app is next

---

## At a glance

| | |
|---|---|
| **The problem** | A grocery chain's regional warehouses must decide every day how much bread to send out. Too little empties shelves; too much is thrown away. |
| **The product** | A forecast of tomorrow's demand per warehouse, a range around it, and a stocking rule that weighs the cost of a stockout against the cost of waste, with every step shown in notebooks. |
| **Who it's for** | Employers judging how a data project is planned, checked and explained; later, anyone who wants to try the trade-off in an app. |
| **Where it stands** | Forecast, ranges and stocking rule built, tested and documented; public project page live; the app (Milestone 5) is next. |
| **Built with** | Python, pandas, GeoPandas, scikit-learn, Plotly, Jupyter notebooks; public data from Kaggle, OpenStreetMap and Natural Earth. |

---

## 1. The problem

Perishable food has a short window between too little and too much. Bread is the clearest case: it is bought every day, it goes stale in a day or two, and demand swings with the day of the week. In the chain studied here, a Sunday sells about 34% more bread than the average day and a Thursday about 20% less [1]. A warehouse that sends the same amount every day will run out on weekends and throw bread away midweek.

The usual answer is a simple rule: send what sold on the same day last week. It is easy and it is wrong in a predictable way, because it repeats last week's accidents (a holiday, a promotion, a sold-out shelf) into this week. On the data used here it misses by 7.8% of units sold on an average day [1]. And even a perfect forecast doesn't say how much to stock, because demand is never known exactly; that needs a view of how costly each kind of mistake is.

The data is the Kaggle "Store Sales – Time Series Forecasting" dataset: daily sales of 33 product families in 54 stores of Corporación Favorita, an Ecuadorian grocery chain, from 2013 to mid-2017 [2]. It has real geography (the stores' cities) but no warehouses, no prices and no record of when shelves ran empty. Those gaps shape everything below.

---

## 2. The approach

The project was built as a chain of small, checked steps, each one a notebook that shows its code, its result and a plain-language reading of it [3].

```mermaid
flowchart LR
    A[Daily sales<br/>54 stores] --> C[Demand per<br/>warehouse]
    B[Store cities<br/>on a map] --> W[Four assumed<br/>warehouses] --> C
    C --> F[Forecast<br/>tomorrow]
    F --> R[Range from<br/>past misses]
    R --> S[Stock = forecast<br/>× buffer]
    K[Assumed cost:<br/>stockout vs waste] --> S
```

*How to read it:* geography and sales meet in one table of daily demand per warehouse. The forecast, its range and the stocking rule build on it in turn; the cost assumption is an input the user controls, not a hidden guess.

Five decisions shaped it:

1. **Assume the warehouses, and say so.** The chain's real network isn't public, so four sites were chosen by comparing three setups on store-weighted distance; the best (Quito, Guayaquil, Cuenca, Santo Domingo) puts the farthest store 164.6 km away. Every page labels them as assumed. *(Development Guide, Decisions, 2026-10-08)*
2. **Start with one product and do it end to end.** Seven perishable families were compared on steadiness and data quality; bread and bakery won, and the history starts in 2015 to avoid an unexplained 25–30% jump in mid-2014. *(Decisions, 2026-10-17)*
3. **Never let the model see the future.** The data is split by date: the last 56 days were scored once, at the end, and every choice was made on the 56 days before. *(Decisions, 2026-11-12)*
4. **Beat a simple rule, or don't bother.** Two simple rules set the bar; a ridge model and two gradient boosting versions tried to clear it. The winner predicts units per open store, so one model fits a large warehouse and a small one. *(Decisions, 2026-11-12)*
5. **Make the cost assumption visible.** With no prices in the data, the stocking rule takes "a stockout costs N times a wasted unit" as an input and shows what happens across a range of N. *(Decisions, 2026-11-28)*

---

## 3. The solution in use

**What a planner sees about demand.**

![Weekly bread and bakery units per open store for each of the four warehouses, 2015 to 2017, with the validation and test periods shaded](images/demand_by_warehouse.png)

*How to read it:* each line is one warehouse's weekly average sales per open store; the shaded blocks at the right are the validation weeks (used for choices) and the test weeks (scored once). *What it means:* demand is steady from 2015, so a model trained on the white area has a fair chance on the shaded ones. Chart drawn by `src/build_site.py` from notebook 04's data.

**What the forecast achieves.** On the 56 test days the model's average miss is less than half that of restocking last week's sales:

![Bar chart of test-window forecast error: repeat last week 7.80%, median of the last 8 same weekdays 6.92%, gradient boosting model 3.74%](images/forecast_error_test.png)

*How to read it:* each bar is one way of forecasting tomorrow, scored on the same 224 warehouse-days; lower is better. *What it means:* the model cuts the best simple rule's error by 46% on test (about 31% on the validation weeks), and it wins in all four warehouses and on every weekday [1]. Chart drawn by `src/make_doc_charts.py`.

**How much to stock.** A planner who says "running out is twice as bad as throwing a loaf away" gets a rule: stock 3.3% above the forecast. The chart shows what every other answer to that question would cost:

![Line chart: as the assumed cost of a stockout rises from 0.5x to 8x, days with a stockout fall from 68% to 4.5% while waste rises from 1% to 8.9% of units stocked](images/stocking_tradeoff.png)

*How to read it:* each point is one assumed cost of a stockout; further right means more stock, fewer days running out and more waste. *What it means:* each doubling of the cost roughly halves the days with a stockout and adds 2 to 2.5 points of waste; protection gets more expensive the closer it gets to never running out. Chart drawn by `src/make_doc_charts.py`.

---

## 4. Results so far

All on the 56 test days (2017-06-21 to 2017-08-15), four warehouses, 224 warehouse-days, scored once.

| Measure | Result | Source |
|---|---|---|
| Forecast error (WAPE), model | 3.74% | Notebook 04; decision log entry 10 |
| Forecast error, best simple rule (median of last 8 same weekdays) | 6.92% | Same |
| Forecast error, repeat last week | 7.80% | Same |
| Forecast bias, model | +0.49% (slightly high) | Same |
| Test days inside the 80% range | 90.6% (target 80%) | Notebook 05; entry 13 |
| Stock multiplier at a 2× stockout cost | 1.033 | Notebook 06; entry 15 |
| Days with a stockout: plain forecast → rule | 44% → 24% | Same |
| Waste: plain forecast → rule | 2.1% → 4.3% of units stocked | Same |
| Total cost of the rule against "restock last week" | 48% lower | Same |
| Total cost of the rule against the plain forecast | about 8% higher on these weeks | Same |
| Rebuild from scratch | Data checksums match; restore test not yet done | DISASTER_RECOVERY.md; task E04 |
| Users of the app | Not yet measured (no app yet) | Milestones 5 and 6 |

The one result that didn't go the expected way is worth reading closely. On the test weeks the stocking rule cost more than simply stocking the forecast. The 3.3% buffer was learned from the validation weeks, when the model's errors were larger; the test weeks turned out easier (WAPE 3.74% against 5.88%), so they needed less protection. The rule was not re-tuned to the test days, because doing so would make the test meaningless. A buffer that adapts to recent errors is on the task list (E09).

---

## 5. Why it's worth building

- **It shows the whole job, not just the model.** Most forecasting examples stop at an error score. This one goes from raw files to a map, a forecast, a range and a decision, which is what a planner actually needs.
- **It is honest about what it doesn't know.** Assumed warehouses, sales that hide stockouts, an assumed cost of a stockout and a test window with no holidays are named on every page, and the one disappointing result is reported rather than tuned away.
- **It is reproducible.** Every number can be rebuilt from public data: the downloaded files are fingerprinted, package versions are locked, and the rebuild steps list the numbers each notebook should produce.
- **It combines GIS and supply chain,** the two fields the work is meant to demonstrate: service areas and distance on one side, demand forecasting and the newsvendor rule on the other.
- **Where it could lead:** an app that lets a planner set the cost ratio and see stock per warehouse on a map; then other product families (meats is next), drive-time service areas, and buffers that adapt to recent errors.

---

## 6. Lessons and what's next

**What worked:** doing one product end to end before widening; setting simple baselines first, so the model had a bar to clear; checking every map point by hand (two of 22 were wrong); and writing each notebook's explanation only after reading its results.

**What we'd do differently:** look at each family's whole history in charts before building comparison tables (the table alone missed two level shifts); and plan the app's data files from the start, since the processed data is kept out of git and a server will need its own copy.

**Next:** Milestone 5, the Streamlit app (task E01); Milestone 6, deployment and the final write-up; Milestone 7, a presentation.

---

## Sources

1. Project results: `notebooks/03_demand_by_warehouse.ipynb` (weekday pattern) and `notebooks/04_forecast_bread.ipynb` (forecast scores), summarized in `docs/decision_log.md` entries 9 and 10. Run on the project PC, November 2026.
2. Kaggle, "Store Sales – Time Series Forecasting" (Corporación Favorita), https://www.kaggle.com/competitions/store-sales-time-series-forecasting, downloaded 2026-10-06.
3. The project's notebooks, published at https://schirko.com/scott/gis-supply-chain/perishable/notebooks/.
4. OpenStreetMap (Nominatim) for city coordinates (ODbL); Natural Earth Admin 1 v5.1.1 for province boundaries (public domain).

*Built from:* Project-Brief.md, Beginning-End-Development-Guide.md (Decisions), decision_log.md, forecast_process_notes.md, Site-Milestones.md and notebooks 01 to 06. This document summarizes them and links back; it doesn't replace them.
