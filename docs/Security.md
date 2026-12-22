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

## Incident plan

*Added 2026-12-22 with the security checklist (item S37).* This project has no accounts, no payments and no personal data, so an incident here means one of three things: a secret or private file reached the public GitHub repo, the project page on the portfolio shows something it shouldn't (or was changed by someone else), or the downloaded data was published.

**Who to contact**

| Who | For what | How |
|---|---|---|
| The owner | Decides every step below | — |
| The portfolio project (schirko.com/scott) | The page has to come down, or the portfolio server is involved | Through the owner, in that Claude project |
| GitHub support | A secret in the repo's history that can't be removed by a normal commit | github.com/support, signed in as the owner |
| Kaggle | The competition data was published by mistake | The competition's discussion page or Kaggle support |

**Steps**

1. **Contain.** Take the page offline if needed: in `B:\Development\Python\Schirko`, remove `scott\gis-supply-chain\perishable\`, commit and push (the portfolio redeploys from git). To hide the code, make the GitHub repo private (Settings → General → Danger zone).
2. **Rotate.** Any secret that was exposed is treated as known: revoke it at its service and make a new one before anything else. (Today the project has none; the GitHub and Kaggle sign-ins live outside it.)
3. **Clean.** Remove the file in a new commit; for a secret in the history, rewrite the history (`git filter-repo`) and force-push, then ask GitHub to clear cached views. Rotation (step 2) still comes first, because a pushed secret may already be copied.
4. **Restore.** Rebuild from git and the local backup (`DISASTER_RECOVERY.md`), then rebuild and republish the page (`python -m src.build_site`).
5. **Tell.** No users and no personal data, so no notification duty is expected. If that changes (from the app in Milestone 5 onward), add who must be told and by when.
6. **Record.** Add a dated entry to the Development Guide's change log and a task in `Enhancements-and-Bugs.md` for whatever let it happen.

## Security checklist (checklist version 3)

From the IntelliDec security checklist, `B:\Development\Python\IntelliDec-Desk\docs\Security-Checklist.md`,
which says how to check each item. **Status:** Done, Partly, Not yet, Doesn't apply (with a short reason) or Shared
(the company server, the PC, or in a suite the suite core's Security.md). **Evidence:** where it's set and how it
was checked, with the date, or "see
Controls: <row>"; never a secret, a password, the admin path or the detail of an open weakness. **Task:** the
Enhancements-and-Bugs item for every Partly or Not yet. Not every item applies to every project.
Record `- **Security checklist:** 3` in the Current Status block of Site-Milestones.md when this is filled in
(until then: `- **Security checklist:** — (not yet, see <task ID>)`).

**What this project is, for this checklist (2026-12-22):** analysis code and notebooks in a public GitHub repo, run on the owner's PC, plus static pages built into the portfolio's folder and served by the schirko.com site (the Schirko project) on the company server; the portfolio project only builds the pages it lists. No sign-in, payments, uploads, email, database or AI features. Items marked **Shared (project: schirko.com)** are set once by that site for every page it serves and recorded in its Security.md (checklist guidance confirmed by IntelliDec Desk, 2026-12-22); this project records only what its own pages ship: their scripts and links, data and secrets. The Streamlit app (Milestone 5) will change many rows; this section is re-done before it goes live (E25).

**How it was checked:** files read in the project folder; the public repo cloned and its code searched (2026-12-22); `pip-audit` run on `requirements-lock.txt` (2026-12-22); the generated pages' outside scripts listed from a test build (2026-12-21). Outside checks of schirko.com (curl, SSL Labs, securityheaders.com) belong to the Schirko project.

### A. Transport and encryption

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S1 | HTTPS everywhere | Site, Server | Shared | Shared (project: schirko.com): redirects and HTTPS are set by the schirko.com site for every page under schirko.com/scott. This project's pages use only absolute `/scott/` and `https://` links (test build 2026-12-21), so they add no mixed content. | |
| S2 | TLS hardened | Site, Server | Shared | Shared (project: schirko.com): TLS is terminated by the company server's proxy for schirko.com. | |
| S3 | Certificates and HSTS | Site, Server | Shared | Shared (project: schirko.com): the certificate and HSTS header belong to schirko.com. | |

### B. Accounts, sign-in and access

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S4 | MFA on every account that controls the project | All | Shared | Shared (company): the only account that controls the project is the owner's GitHub account, recorded once for every project. The Kaggle account only downloads the data and can't change the project; see Secrets. | |
| S5 | Passwords for the project's own users | Accounts | Doesn't apply | No user accounts. | |
| S6 | Sessions and cookies | Accounts | Doesn't apply | No sign-in; the pages set no cookies of their own. | |
| S7 | Authorization on every request | Accounts | Doesn't apply | No user accounts or records. | |
| S8 | Sign-in and recovery flows | Accounts | Doesn't apply | No sign-in. | |
| S9 | Admin pages | Site, Accounts | Doesn't apply | The pages are static; there is no admin page. | |

### C. Input handling and application defenses

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S10 | No injection | All with code that takes input | Doesn't apply | Nothing takes user input: the build reads only the project's own files, and the notebooks read fixed files. No database, and no `subprocess`, `shell=True`, `eval` or `exec` anywhere in `src/`, `modules/` or the notebooks (code search 2026-12-22). | |
| S11 | No cross-site scripting | Site | Shared | No user input reaches the pages; the build escapes its own text with `html.escape` (read 2026-12-22). The Content Security Policy is a header set by the schirko.com site (Shared (project: schirko.com)). The exported notebooks contain inline scripts, which a strict policy would block; noted in E19. | |
| S12 | CSRF protection | Accounts | Doesn't apply | No forms and nothing that changes state. | |
| S13 | Safe file uploads | Uploads | Doesn't apply | No uploads. | |
| S14 | Outbound requests are fenced (SSRF) | All that fetch URLs | Doesn't apply | Nothing fetches a URL because of user input. Notebook 02 asks OpenStreetMap for fixed city names, on the owner's PC. | |
| S15 | No open redirects | Site | Doesn't apply | No redirects or "next" addresses. | |
| S16 | CORS is narrow | Site, Server | Shared | Shared (project: schirko.com): CORS headers, if any, are set by the schirko.com site; the pages make no cross-origin requests that need them. | |
| S17 | Errors fail safe | All with code | Doesn't apply | No server code. The build stops with an error and writes nothing past it; it refuses a `SITE_DIR` that looks like the portfolio root (see Controls). | |
| S18 | Webhooks are verified | Payments | Doesn't apply | No payments. | |
| S19 | Card data never touches our server | Payments | Doesn't apply | No payments. | |

### D. Configuration, software and supply chain

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S20 | Kept up to date and minimal | All | Not yet | Versions are pinned in `requirements-lock.txt` (2026-11-28) and have not been raised since; the monthly update is in the Training Guide's Upkeep list but hasn't been done yet. | E21 |
| S21 | Dependency scanning | All | Partly | Versions pinned (lock file). `pip-audit -r requirements-lock.txt` on 2026-12-22: one known advisory in one image library, with no fixed version yet. It is used only to write the project's own charts. Dependabot status not yet confirmed (S46). | E21, E22 |
| S22 | Secure configuration, no defaults | All, Server | Shared | Shared (project: schirko.com): the server, error pages and directory listings belong to that site. This project has no server, accounts or debug settings of its own. | |
| S23 | Security headers | Site | Shared | Shared (project: schirko.com): headers are set by the schirko.com site. Each page also carries its own `noindex, nofollow` meta tag (see Controls). | |
| S24 | Outside scripts kept few and pinned | Site | Not yet | The generated pages load scripts from outside CDNs, and not all of them are pinned or carry Subresource Integrity (list made from a test build, 2026-12-21). | E19 |

### E. Network, infrastructure and perimeter

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S25 | Web Application Firewall | Site, Server | Shared | Shared (project: schirko.com). | |
| S26 | Rate limiting, bots and DDoS | Site, Server | Shared | Shared (project: schirko.com); the pages have no forms or API. | |
| S27 | Server hardened | Server (usually Shared) | Shared | Shared (server): to be recorded in the shared document. | |
| S28 | Containers | Server | Shared | Shared (project: schirko.com): the pages are served inside the schirko.com site's container; this project has no container of its own yet. | |
| S29 | Database protected | Server | Doesn't apply | No database. | |
| S30 | DNS and domain | Site | Shared | Shared (project: schirko.com): schirko.com's domain and DNS belong to that site. | |
| S31 | Email authentication | Email, Site | Doesn't apply | Sends no email and has no domain of its own (schirko.com's mail records belong to the Schirko project). | |

### F. Monitoring, detection and recovery

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S32 | Malware and file integrity | Site, Server | Shared | Shared (project: schirko.com): the schirko.com site is deployed from its git repo. This project's pages reach that repo only by the build script and a commit, never by hand edits on the server (Training Guide). | |
| S33 | Security logging and alerts | Accounts, Server | Doesn't apply | No sign-in and no server of its own; the web server's logs belong to the schirko.com site. | |
| S34 | Backups tested | All with data | Partly | The owner backs up the project folder locally; data checksums prove a restored copy (`python -m src.verify_data`, all match 2026-11-28). A full restore has not yet been tested. | E04 |
| S35 | Secrets managed | All | Partly | The project holds no secrets (see Secrets); `.env` is git-ignored and holds only a local path (`.gitignore` read 2026-12-22; no `.env` in the public repo's files, clone 2026-12-22). The git history has not yet been scanned with a secret scanner. | E20 |
| S36 | Security testing | Site, Accounts | Partly | Code reviewed against the OWASP Top 10 for what applies (no input, no accounts; 2026-12-22). No scan of the live pages yet (ZAP baseline, headers, TLS); the header and TLS checks belong to the schirko.com site. | E25 |
| S37 | Incident plan | Site, Accounts | Done | Section *Incident plan* above, added 2026-12-22. | |
| S48 | Uptime and health monitoring | Site, Server | Shared | Shared (project: schirko.com): the pages are part of schirko.com, monitored by that site. | |

### G. Privacy and personal data

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S38 | Personal data inventory and minimization | Accounts, Site | Doesn't apply | The project collects no personal data: the Kaggle data has no people in it, and the pages have no forms, cookies or analytics of their own. Server logs belong to the schirko.com site. | |
| S39 | Deletion and export | Accounts | Doesn't apply | No user data. | |
| S40 | Policies match reality | Site | Partly | Outside services the pages make visitors' browsers contact (each receives the visitor's IP address and the page address): Google Fonts (fonts), cdnjs / Cloudflare (Plotly, require.js, MathJax), cdn.plot.ly (the service-area map). The privacy notice for schirko.com belongs to the Schirko project; whether it lists these is not yet confirmed. | E24 |

### H. AI, Claude and local models

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S41 | Outside text is data, never instructions | AI | Doesn't apply | The project's code uses no AI model, MCP server or AI service. Claude is used to help build it, which is covered by the owner's working rules, not by the project. | |
| S42 | Model output is checked before use | AI | Doesn't apply | No AI features. | |
| S43 | MCP servers and connectors are scoped | AI | Doesn't apply | The project has no MCP server. | |
| S44 | What goes into and comes out of AI services is controlled | AI | Doesn't apply | No AI features. | |
| S49 | A person approves high-impact actions | AI | Doesn't apply | No AI agent acts for the project. The owner runs every git push himself. | |
| S50 | AI supply chain | AI | Doesn't apply | No models or AI components. | |
| S51 | Training and retrieval data can be trusted (poisoning) | AI | Doesn't apply | No AI training or retrieval. (The forecasting data's source and checksums are in `data/CHECKSUMS.txt`.) | |
| S52 | Hidden context is assumed public | AI | Doesn't apply | No prompts or AI tools. | |
| S53 | Local AI and notebook servers aren't exposed | AI, Local | Partly | Jupyter runs inside PyCharm on the owner's PC while a notebook is open; PyCharm's managed server is meant to listen on 127.0.0.1 only, but this has not been checked on the PC. No Ollama or other local AI use. | E23 |

### I. Code, repository and the PC

| ID | Check | Applies to | Status | Evidence | Task |
|---|---|---|---|---|---|
| S45 | Before each push | All | Done | See *Checklist before each push* above (no `.env` or data staged; notebooks run; only the project's folder changed in the Schirko repo). Manual, done at each commit. | |
| S46 | Repository settings | All | Partly | Public on purpose (a portfolio repo; decision log entry 1 and the Brief). Secret scanning, push protection and Dependabot alerts not yet confirmed in the repo's settings. No deploy keys or tokens. | E22 |
| S47 | The PC | All (Shared) | Shared | Shared (PC): recorded once in IntelliDec Desk's Security.md. | |

