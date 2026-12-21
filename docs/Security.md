# Perishable Inventory Optimizer – Security

*Written 2026-12-21. A project (no brand, no users, no personal data), so this covers secrets and data only. Privacy and legal sections are added if the project becomes a business or the app starts collecting anything.*

## Threat model

What could go wrong, roughly from most to least likely:

1. **Something private gets pushed to the public GitHub repo:** a `.env` file, a key added later for the app, or the owner's personal details in a document.
2. **The Kaggle data gets redistributed** by committing `data/raw/` or a large derived file, which the competition's rules may not allow.
3. **The page build damages the portfolio:** a wrong `SITE_DIR` makes `build_site.py` clean or overwrite the portfolio's own files.
4. **A CDN script is changed or goes away:** the exported notebook pages load Plotly from cdnjs.
5. **From Milestone 6, the app on the VPS:** someone overloads it or finds a way to run code through it. Streamlit apps accept user input; this one will only take sliders and choices, no uploads or free text.

Nobody is expected to target the project on purpose. The risks are mistakes, not attackers.

## Controls

| Control | Where it's set | How it was tested |
|---|---|---|
| `.env`, `data/raw/`, `data/external/`, `data/processed/` and `site/` are git-ignored | `.gitignore` | `git status` after builds and notebook runs shows none of them (checked at every commit, 2026-11 and 2026-12) |
| Data files are fingerprinted, not committed | `data/CHECKSUMS.txt`, `src/verify_data.py` | `python -m src.verify_data` printed "All files match." (2026-11-28) |
| The build refuses a `SITE_DIR` that looks like the portfolio root (a folder named `scott`, or one holding `styles.css` or `backbar.css`) | `src/build_site.py`, `main()` | Logic checked when written (2026-11-16); not yet run against a wrong `.env` on purpose (see checklist) |
| The build only cleans the files it generates (`index.html`, `milestones.html`, `images`, `notebooks`, `docs`, `figures`) | `GENERATED` in `src/build_site.py` | Every build since 2026-11-15; the portfolio's files were untouched |
| Every public page carries `noindex, nofollow`, and the server adds the same header | `NOINDEX` in `src/build_site.py`; the portfolio's server | Test build 2026-12-19: every page contains the tag |
| The portfolio's own files are never written | Decision log entry 12 | Rule followed since 2026-11-16 |
| No person is named in the documents | Docs standard rule 13 | Searched all documents and the README for the owner's name (2026-12-21) |
| The CDN script is pinned to one version (Plotly 2.35.2 on cdnjs) | `PLOTLY_JS` in `src/build_site.py` | Charts render on the live pages |

## Secrets

There are none today.

| Name | Where it lives | What it is |
|---|---|---|
| `SITE_DIR` | `.env` (git-ignored) | The folder the page is built into. Not a secret, but kept out of git because it's a local path. |
| Kaggle sign-in | Kaggle's site, the owner's password manager | Only used to download the data by hand. No API key is stored. |
| GitHub sign-in | The owner's Git credential manager | Not stored in the project. |
| App settings (from Milestone 6) | Coolify environment variables, on the VPS | Names to be listed here and in DISASTER_RECOVERY.md section 5 when the app is deployed. |

## Checklist before each push

- [ ] `git status` shows no `.env`, nothing under `data/raw/`, `data/external/` or `data/processed/`, and no `site/`.
- [ ] No passwords, keys, IP addresses or personal email in any changed file.
- [ ] Notebooks were run in full (Run All) and saved, with no error outputs.
- [ ] If the page was rebuilt, only `Schirko\scott\gis-supply-chain\perishable\` changed in the Schirko repo (`git status` there).
