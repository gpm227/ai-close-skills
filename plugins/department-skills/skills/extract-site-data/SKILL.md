---
name: extract-site-data
description: "Extract a source-linked CSV from supplied public pages or snapshots and reconcile page coverage, duplicates and unknown values. Use for public directories, published prices, locations or listings."
---

# Extract a table from public pages

Confirm allowed domains/paths or supplied snapshots, the inclusion rule, fields, row identity and reporting date. If a page requires a login, record it as inaccessible and request an authorized export if it is needed. Do not infer a complete directory from the first visible page.

When the user asks what is published *now*, check the dated live page if access is available. With a saved capture, use it for the date it supports. Preserve its known original date in the exporter's optional `capture_date`; `observed_date` records the observation being logged. If only an August capture supports a price, label it as the August price and identify the live page needed to confirm today's price. Preserve that distinction in the handoff as well as the coverage file.

1. Inspect a representative page. Specify the row grain (e.g. one physical branch per location ID), field meanings and units, link/detail-page authority, and which attributes can legitimately be blank. Track discovered pages as pending, read, failed or excluded with a reason. Follow in-scope pagination until an endpoint, observed cycle or documented access limit. Record what fixes the scope; if discovery is partial, label coverage partial.
2. Extract each observation with its exact source URL and observation date, and retain a row locator such as a listing ID or heading. When processing supplied snapshots, identify the supplied file as evidence and distinguish its capture date from today's processing date. Keep conflicting observations linked to both sources. Prefer the agreed authoritative page, otherwise leave the disputed value blank and record the question.
3. Deduplicate by the agreed key across and within pages. An unavailable key or two similar names cannot justify merging. Keep an exception row or unresolved log. Count duplicate observations individually. Blank means “not published in the inspected sources”; record explicit zero, closure or “by appointment” as published.
4. Export UTF-8 CSV using a CSV writer with quoted text and escaped embedded quotes/newlines. For spreadsheet-safe text, detect a leading formula marker (`=`, `+`, `-`, `@`) after optional whitespace, or a leading tab/CR/LF, and prefix the original text with an apostrophe. Keep verified numeric fields typed, including genuine negatives. Record this export transformation when a literal value changes representation.
5. Deliver the CSV, a page-status log with failure reasons, a conflict/duplicate note and a short count reconciliation. Count **pages** and **records** independently: in-scope discovered pages = read + failed + pending; extracted observations = retained unique rows + repeated observations + unresolved/discarded observations. Give field-level missing counts. A readable page may contain zero, one or many records.

For a reproducible export, prepare the inspected observations using [the input example](examples/observations.json) and run `python3 scripts/export_rows.py observations.json NEW_DIRECTORY` from this skill directory. It writes `records.csv` and `coverage.json`. Supply observed values as strings or null and declare numeric columns explicitly. For saved captures, put the supplied filename in each page’s `snapshot_file`. To preserve the position in the original source, supply `row_locators` in the same order as `rows` (for example, table row labels or listing headings). The coverage log’s `retained_sources` points to the first observation for every key. The `observation` number indexes the input list, so use an explicit locator whenever rows were filtered or reordered. For repeated keys, the CSV points to the first observation. If that page omits a value that another source supplies, keep the published value and cite its page in the log under `duplicate_groups[].supplemental_fields`. Numeric values such as 20 and 20.00 agree. Declare identifiers as text when leading zeros matter. Two different published values remain a conflict. The log also lists missing identities and spreadsheet text escapes. Resolve source priority before export only when the brief establishes it. If Python is unavailable, apply the same rules and deliver the CSV and log directly.

[Practice on supplied directory snapshots](examples/practice.md).

## Research a field across company websites

For an account list, define the exact question and acceptable evidence: current open positions in a named function, published pricing terms, listed partners or a stated service area. Bind every observation to the input account ID and exact domain. Start with the relevant careers, pricing, partner or location page. Capture the supporting phrase or row, URL and date.

Return one answer per input account with its unit, evidence and coverage. Distinguish an explicit ‘no openings’ from a missing careers page or an inaccessible applicant system. URL redirects, parent-company pages and syndicated job boards require an account match. Reconcile accounted-for inputs even when they yield no observations.

## Try it on your work

The public pages or saved captures, the fields you need and what one output row should represent.

> Extract a CSV with sources. Reconcile repeated listings and missing fields, and say exactly which pages and records were covered.

**Get the download.** On GitHub, keep the branch or commit shown for this file. Open `CATALOG.md` in the repository’s file tree and download `extract-site-data.zip`. If someone sent you the ZIP, open its `SETUP.md` for the first run. For a company release, use `company/DEPLOY.md` in your private repository.
