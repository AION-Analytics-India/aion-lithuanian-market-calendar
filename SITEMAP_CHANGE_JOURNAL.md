
2026-11-15: review scope: LT-UPDATE and LT-CI: isolated consent, distribution, signed-metadata, scheduler, native validation and runtime boundaries. LT-STORE and LT-VENUE remain separate domains.

2026-11-15: Add optional Lithuanian supervisor, notification and acceptance paths; correct source -> venue map and atomic data generation boundary. No public runtime enabled.

Added checked_session_bounds_utc as an optional strict interface for venue/year coverage; existing functions remain available.

2026-11-15: LT-STORE -> LT-VENUE proof added for exactly three reviewed 2026 MIC mappings in legacy-shaped data. All 16 fallback MICs retain their historical contract. Verification is local or review CI only.

2026-11-16: verified public shared 2026.11.15.1 generation -> cache -> API. LT-STORE rejects reused IDs and reordered generations. LT-PUBLISH replaces tag rebuild with immutable CI archive selection and a separate publisher identity preflight.


2026-11-16: CAL-PUBLIC-DOCS publication evidence added at docs/PUBLICATION_STATUS_20261116.md; current release status in SITE_MAP.md reconciled to live PyPI. Historical release/candidate evidence retained. No runtime component, API, data-flow edge or automatic installer activated.

2026-12-10: CITATION.cff added at the root (version 1.3.0, released 2026-11-16 per PyPI; MIT; author AION Analytics; validated with cffconvert 2.0.0 against schema 1.2.0). README.md now opens with what the package does and `pip install aion-lithuanian-market-calendar`; the machine-readable documentation line moved below it, all other text unchanged. Documentation only; no runtime component, API, data flow or release changed.

2026-11-23 - Verified the existing publisher-to-client boundary on Linux, including actual adoption of an older client's data into a verified cache. Updated SITE_MAP.md with the separate operational status of upstream source discovery. No runtime components or data dependencies changed.

2026-12-26 (1.3.1 prepared): bundled data gains the reviewed 2027 Baltic closures (shared data lt 2026.12.26.1); __init__ gains _REVIEWED_BALTIC_2027 and a per-year review table; publish.yml requires PyPI provenance; verify-review and the publication gate point at release/lt-1.3.1-20261226. New test file tests/test_calendar_2027.py. No new dependency or network path.
