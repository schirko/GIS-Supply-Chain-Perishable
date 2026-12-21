# Perishable Inventory Optimizer – Training Guide

*Written 2026-12-21.* For someone new to the project who has a working setup (if not, start with `Fallback-Guide.md`). It covers running the analysis, building and publishing the project page, and the regular upkeep.

## The known-good state

- The project folder is `B:\Development\Python\gis-supply-chain-perishable`, on branch `master`, with no uncommitted changes (`git status` is clean).
- `python -m src.verify_data` prints `All files match.`
- Every notebook in `notebooks/` has been run in full and saved, with no error outputs.
- `.env` exists and its `SITE_DIR` points at `B:\Development\Python\Schirko\scott\gis-supply-chain\perishable`.

## Running the analysis

Notebooks are run in PyCharm, in order, because each reads files the ones before it write:

1. Open the notebook, check the kernel is the project's `.venv`.
2. Choose **Run All**, wait for it to finish, then **Ctrl+S**.
3. If PyCharm offers to reload a notebook from disk (because a file changed outside PyCharm), choose **reload**. Never press Ctrl+S on an out-of-date tab: it writes the old version back.

| Notebook | What it does | Writes |
|---|---|---|
| 01 | Audits the Kaggle files | nothing |
| 02 | Locates the stores, chooses the warehouses, draws service areas | `data/reference/*.csv`, `docs/figures/` |
| 03 | Builds daily demand per warehouse; chooses the product family | `data/processed/perishable_daily_*.csv` |
| 04 | Forecasts bread and bakery | `bread_daily.csv`, `results_b.csv`, `results_c.csv` |
| 05 | Forecast ranges | `forecast_ranges_test.csv`, `ratio_percentiles.csv` |
| 06 | Stocking rule | `stocking_multipliers.csv`, `stocking_recommendations_test.csv` |

The numbers each one should produce are in `DISASTER_RECOVERY.md` section 3.5.

## Configuration

- **`.env`:** only `SITE_DIR`. Without it, the page builds into the git-ignored `site/` folder for a local preview.
- **`docs/Site-Milestones.md`:** the milestone table. When a milestone starts or finishes, change its Status and Done date here, and the Current Status block, before rebuilding the page. The first milestone not marked Done becomes the "Milestone N of M" line at the top of the page.
- **`src/site_facts.json`:** the headline numbers and status line on the front page. Update it when a result changes.
- **`src/site_template.html`:** the front page's wording.
- **`BLURBS` in `src/build_site.py`:** the one-line description of each notebook. A new notebook needs one (the build warns if it's missing).

## Building and publishing the project page

```powershell
cd B:\Development\Python\gis-supply-chain-perishable
.\.venv\Scripts\Activate.ps1
python -m src.build_site
git add -A
git status
git commit -m "Describe the change"
git push
```

Check `git status` before committing: nothing from `data/` except `CHECKSUMS.txt` and `data/reference/`, and no `.env`. Then publish from the portfolio:

```powershell
cd B:\Development\Python\Schirko
git pull
git add scott/gis-supply-chain
git commit -m "Perishable project page: describe the change"
git push
```

The portfolio's Coolify app redeploys on the push. Open https://schirko.com/scott/gis-supply-chain/perishable/ and check the milestone line, the notebooks index and the back bar. A notebook with an error output or unrun cells is left out of the page (the build prints "SKIPPED").

The portfolio card on schirko.com/scott belongs to the portfolio project: send the owner the new text to pass on; never edit `scott/index.html`.

## Charts for the documents

```powershell
cd B:\Development\Python\gis-supply-chain-perishable
.\.venv\Scripts\Activate.ps1
python -m src.make_doc_charts
```

Redraws `docs/images/forecast_error_test.png` and `docs/images/stocking_tradeoff.png` from `data/processed/` (used in `Case-Study.md`). Run it after notebooks 04 or 06 change.

## Upkeep

| How often | Job | How |
|---|---|---|
| Monthly | Update packages and check nothing broke | `pip list --outdated`; update in a branch, rerun notebooks 04 to 06 and compare the check numbers; regenerate `requirements-lock.txt` with `pip freeze` |
| Monthly | Check the outside data sources still answer | Open the Kaggle competition's Data page and the Natural Earth download link from `data/external/README.md` |
| Monthly | Backup check | Confirm `data/raw/` and `data/external/` are in the latest local backup |
| Quarterly | Restore test | `DISASTER_RECOVERY.md`, "Prove it works"; log it there and in the Development Guide's change log |
| Quarterly | Live page check | Every link on the project page, milestones page and notebooks index opens; the Plotly charts draw |
| Yearly | Review the goals | Compare with `Project-Brief.md`; note what to improve next in `Enhancements-and-Bugs.md` |

Each job done is logged in the Development Guide's change log. From Milestone 6, the app on the VPS adds its own checks (a health check, and keeping its packages up to date).
