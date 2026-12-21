# Perishable Inventory Optimizer – Project Brief

*Written after the fact (2026-12-21): records the project as it is, not as it was planned. The original plan is the Claude doc "Perishable Inventory Optimizer: Project Plan" (https://claude.ai/code/artifact/15319a10-a679-4c1f-b9b9-c40583dd09da), sections Purpose, The decision problem, Data and Risks.*

**Kind:** Project (learning and portfolio work, no brand, no customers), under the Project Documents Standard section 2.

## Purpose

A grocery chain that sends perishable stock to its stores from regional warehouses faces the same question every day: how much to send. Too little and shelves go empty and sales are lost; too much and the extra spoils. This project answers that question for each regional warehouse, using real store sales and real geography, and shows every step of the reasoning so a reader can check it.

## Audience

- **Employers** reading the owner's portfolio (schirko.com/scott), who want to see how a data project is planned, checked and explained, not just its final number. They find it through the portfolio card and the public project page.
- **The owner,** for whom it is a learning project in GIS (spatial joins, service areas), demand forecasting and inventory optimization (the newsvendor model).
- **Later, users of the app** (Milestone 5): anyone who wants to try "what if a stockout cost twice as much as waste?" and see the stock per warehouse change.

## Goals and how we'll measure them

| Goal | Measure | Where it stands (2026-12-21) |
|---|---|---|
| A forecast that clearly beats a simple rule | Test-window WAPE against the best simple rule | Done: 3.74% against 6.92% (decision log entry 10) |
| Honest forecast ranges | Share of test days inside the 80% range (target 80%) | Done: 90.6% (entry 13) |
| A stocking rule with its trade-off shown | Waste and stockout days at several cost ratios | Done (entry 15) |
| A live app a visitor can use | App online with a public link | Not yet (Milestones 5 and 6) |
| Fully documented, so a stranger can follow and rebuild it | Every step in a notebook; a tested rebuild | Notebooks done; first restore test still to do (task E04) |
| After first use (3, 6, 12 months) | Portfolio visits to the page; employer questions about it | Not yet measured: the portfolio has no analytics by design (noindex, private domain) |

## Competitors and alternatives

This is a portfolio project, so these are the alternatives a planner would otherwise use, not commercial rivals:

1. **Restock what sold last week** (seasonal naive): the simplest rule. The model misses about half as much (7.80% against 3.74% WAPE).
2. **A moving median or average of recent weeks:** the best simple rule here (6.92% WAPE).
3. **Commercial demand-planning software** (for example the planning modules of large ERP systems): far more complete, but closed; it does not show its reasoning.
4. **The Kaggle competition notebooks** for the same dataset: built to win a score on hidden data, not to make a stocking decision, and they forecast every product, not warehouse stock.

What this project does differently: it goes past the forecast to the stocking decision, adds the geography (warehouse service areas), and documents every option tried and rejected.

## Scope

**In:**
- One product family first: BREAD/BAKERY (decision log entry 9).
- Four assumed regional warehouses in Ecuador (Quito, Guayaquil, Cuenca, Santo Domingo) serving 54 stores.
- One-day-ahead forecasts, forecast ranges, a stocking rule with an adjustable cost assumption.
- A Streamlit app (Milestone 5), deployed on the owner's VPS (Milestone 6), and a presentation (Milestone 7).

**Out (named so the scope stays small):**
- Store-level or item-level stocking (the data is by product family).
- The chain's real warehouse network (unknown; ours is assumed).
- Road or drive-time distance (stretch idea, task E10).
- Prices, margins and real spoilage costs (not in the data; the cost ratio is an assumption the user sets).
- Other perishable families until the first one is finished end to end.
- The Kaggle competition's own test file (decision log entry 2).

## Constraints

- **Cost:** free tools and data only; hosting on the owner's existing VPS.
- **Data:** the Kaggle data may not be redistributed, so only code, small reference tables and results are published.
- **Privacy:** no personal data is used. The public page is noindex and links back to the portfolio.
- **Portfolio rules:** the project page lives only in `Schirko/scott/gis-supply-chain/perishable/` and never edits the portfolio's own files (decision log entries 11 and 12).

## Assumptions and dependencies

- Kaggle keeps the "Store Sales – Time Series Forecasting" data available (a local backup and checksums cover the case where it doesn't).
- Natural Earth keeps version 5.1.1 of the province boundaries downloadable (same cover).
- The portfolio project (schirko.com/scott) keeps serving the project folder and the shared back bar.
- Owner: decide the cost ratio users see by default in the app (2× is the current assumption).
- Owner: confirm the source of `perishable food supply chain.xlsx` (task E06).

## Brand

None. A portfolio project shown on schirko.com/scott, listed on IntelliDec Desk as a Project.
