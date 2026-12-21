# Perishable Inventory Optimizer – Fallback Guide

*Written 2026-12-21.* How to get from a new PC to a running project. The full, step-by-step rebuild, with the data checksums and the numbers each notebook should reproduce, is in `DISASTER_RECOVERY.md` section 3. This guide is the short version and adds the folder-move steps.

## From a new PC

1. **Install:** Python (the version in `.python-version`), Git and PyCharm.
2. **Clone:**
   ```powershell
   cd B:\Development\Python
   git clone https://github.com/schirko/gis-supply-chain-perishable.git
   cd B:\Development\Python\gis-supply-chain-perishable
   ```
3. **Virtual environment and packages:**
   ```powershell
   cd B:\Development\Python\gis-supply-chain-perishable
   py -3.14 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   pip install -r requirements-lock.txt
   ```
   If the lock file won't install on a newer Python, use `requirements.txt` and expect small differences in the results.
4. **Data:** restore `data/raw/` and `data/external/` from the local backup, or download them (steps in `data/raw/README.md` and `data/external/README.md`). Then check them:
   ```powershell
   cd B:\Development\Python\gis-supply-chain-perishable
   .\.venv\Scripts\Activate.ps1
   python -m src.verify_data
   ```
   It should print `All files match.`
5. **Settings:** copy `.env.example` to `.env`. It holds one setting, `SITE_DIR`, the folder the project page is built into (inside the Schirko project). No secrets.
6. **PyCharm:** open the folder, then Settings → Project → Python Interpreter → `.venv\Scripts\python.exe`. Use the same interpreter as the notebook kernel.
7. **Run it:** open each notebook in `notebooks/` in order (01 to 06), Run All, save. Compare with the check numbers in `DISASTER_RECOVERY.md` section 3.5.
8. **Tests:** there is no automated test suite. The checks are the data checksums (step 4) and the expected notebook numbers (step 7).

## Renaming or moving the project folder

This happened once, on 2026-11-19 (`B:\_Dev\Python` to `B:\Development\Python`). Each time:

1. **Rebuild `.venv`:** its launchers keep the old path, so delete and recreate it (step 3 above).
2. **PyCharm:** point the interpreter and the notebook kernel at the new `.venv`.
3. **`.env`:** update `SITE_DIR` if the Schirko folder moved too (`Copy-Item .env.example .env -Force` if it matches the example).
4. **Search the project for the old path** (README, docs, `src/`, `.env.example`) and update it.
5. **Outside the project:** IntelliDec Desk's `projects.json`, the backup job, the connected folders in the Claude desktop app, and any Claude project instructions that name the path.
6. **Git:** nothing to do; the repository moves with the folder.

## Outside the PC

The project page (in the Schirko repo) and, from Milestone 6, the app on the VPS: see `DISASTER_RECOVERY.md` sections 3.6 and 5.
