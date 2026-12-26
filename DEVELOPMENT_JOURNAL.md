
2026-11-15: upstream controller is the MIT Indian 1.8.0 source 711447e; port binds Lithuanian project and module identities, scheduler label, OS-specific tzdata closure, and TARGET/business-day health checks. No live installation.

Reproduced the 1.2.1 wheel on December 31 and Riga November 18; corrected candidate-only data, bounded downloads, preserved a previous generation on rejection; native CI is tracked independently.

Native CI 43700243486 exposed Windows short-path comparison and missing test-only TLS dependencies. 43700598512 verified 15 corrected artifact jobs. CI explicitly labels ARM hardware with x64 Python. Final tree rebuild includes guide and independent hash readback.

2026-11-15: isolated cross-venue containment candidate from production data 4e398c72846e52b30d89abf1af99a621f7dff275. Dataset 2026.11.15.1 is not published. The production ingest verifier rejects venue overrides that omit a global fallback date; forced refresh in published 1.2.1 also accepts a downgrade. Normal refresh, offline retention and the legacy answer matrix are tested separately. The new candidate is not authorized for release while these gates remain open. Preserve the concurrent README on main during any later integration.

2026-11-16: release integration starts at public 2fe8d8b, incorporates the functional Baltic candidate 22b6eab, retains the long-form README and both language guides. Source-linked data generation was read back with the released 1.2.1 wheel. Tested an equal-version manifest with a newly stamped time; the prior candidate adopted it. Version identity is now checked before download and again inside the real adoption lock. The historical 1.2.1 explicit-force limitation remains documented.


## 2026-11-16 - public documentation closure

Verified the published 1.3.0 registry record and current canonical README. Corrected stale release/coverage wording in SITE_MAP.md and added docs/PUBLICATION_STATUS_20261116.md. Preserved original candidate journals and immutable release artifacts. Provider readback and remaining description-metadata limits are documented separately from code validation. NO_MAP_IMPACT runtime: no code, data, updater activation or deployment topology changed; documentation ownership and proof are mapped.


## 2026-12-06 - README: the first useful check comes before the release notes

Owner request to fix developer discovery. The two-line "First useful check" example was at line 77, below the release notes and the 1.2.1 correction notice; it is now the first section, before "Where this package lives". Pure move: no line was added, removed or reworded (checked by script), so no new Lithuanian text needs review. The example's two results were re-run against 1.3.0 from PyPI on 6 December 2026 (True, False). The PyPI page keeps the 1.3.0 README until the next release. NO_MAP_IMPACT: README and this journal only.

## 2026-11-23 - Linux checkout reconciliation

Integrated the 1.3.0 published history with the Mac maintainer changes. The earlier 1.2.2 documentation experiment is retained in local history. Checked the working source and the PyPI 1.3.0 wheel against the public dataset using fresh caches. Both adopted the November generation from a September baseline and retained it offline. Verified the bundle, each downloaded year, Riga/Vilnius differences, year-end closures and a TARGET settlement exception. The production publisher's manifest and venue validation passed. The daily source-discovery gap predates this checkout move. See SITE_MAP.md for the producer boundary and observed status.

Python 3.12 on Linux passed all 188 package tests, including the full-year 19-venue regression. The first run reached its five-minute wall-clock limit. The rerun completed in 506.61 seconds with the same CPU limit. The publisher also passed its four venue tests. First use of the released wheel fetched the manifest and both year files, selected the verified cache and suppressed a repeat fetch inside the daily interval.

## 2026-12-26 - 1.3.1 prepared: reviewed 2027 Baltic closures

Owner: fix the Lithuanian calendar's 2027 dates, then repeat the publishing workflow. The 2027 file was a September draft. Nasdaq Baltic's trading-holiday table now lists 2027 per venue; the same parser reproduces 36 of 39 rows of the November 2026 review (the 3 others, 25 December 2026, are missing from Nasdaq's own table today). The Linux checkout had diverged from GitHub (4 local commits, 3 remote); the release branch starts from GitHub main and ports the local-only records; the old branch is kept as archive/linux-local-main-20261123. Published clients 1.0.2 to 1.3.0 adopt the new data and answer the per-venue checks correctly.

## 2026-12-26 - 1.3.1 published

Owner approval in writing ("yes publish them... and update all public platforms along with model page on the website"), phrase GO LITHUANIA 1.3.1 2027 DATA. Verify run 51916536314 passed on its third attempt: the first and second attempts had macOS jobs cancelled for GitHub runner capacity, not failures. Preflight 51922229486's predecessor 51920869404 passed; publish run 51922229486 from tag v1.3.1 (annotated, on d163654) uploaded both files by Trusted Publishing. Read back from PyPI: wheel e7007f7af7465b2f8274cb8e3eea9eb7a6dc25bfd286033f6cf34b47d7b0ccf3, sdist 404ef7568ea7c8eebf7ea0b3f26d39dded5bbb6a7d09f597fd04783e39a471db, provenance present for both. GitHub release v1.3.1 with both files; main fast-forwarded to d163654. An installed 1.3.1 answers every 2027 day of the three venues as the Nasdaq table does (1095 checks).

Mistake: the first verify run (51914855922) failed in every artifact and lifecycle job because scripts/verify_artifacts.py and scripts/verify_managed_lifecycle.py still named 1.3.0; fixed in d163654. These two scripts run only in CI, so a version bump must grep scripts/ and .github/ for the old version, not rely on the local test suite.

Open: for a year without exchange data (2028 today) is_trading_day answers True, including on Lithuanian public holidays; the owner has been told.
