---
name: assemble-prospect-list
description: "Builds a list of companies and contacts that match your rules, with a source for every row. Use for prospect lists, lead lists, \"find me companies like X,\" or contacts to reach at target accounts."
---

# Build a prospect list

Create a dated company and contact list from approved sources and an existing buyer profile. Use the user's allowed data sources, target roles, serviceability rules, suppressions and as-of date. Never construct an address or imply that sourcing a record grants permission to contact it.

If the user starts with a target and no list, use the available approved directory or public source to find candidate companies. Record the query, territory and coverage. Check each candidate against the eligibility rules before looking for a person. If the source is unavailable, ask for an export or a pasted entry with company name, URL or source locator, and the facts used to qualify it. Return the exact filter the user can run. Report how many qualifying rows the sources actually support against the number requested.

When a directory and CRM are available for approved read access, match the candidate company IDs to customer, open-deal and suppression records there before asking for an export. Cover the requested pages or label the list partial. Apply the owner’s account rule literally: a company can qualify while a contractor controls the buying decision. Record that split with the contact routing. Put a department mailbox on the company record unless the source explicitly assigns it to an individual.

## Qualify accounts, then identify people

1. Translate the eligibility rules into reproducible source filters. Record export date, columns, join key and manual checks. Keep a stable account ID and resolve ambiguous shared domains, franchises or parent-company matches before accepting a record.
2. Apply the campaign's rules for existing customers and open deals. A renewal list may require customer status. A new-logo list may exclude it. Honor company-level suppressions in either case. Keep account eligibility separate from who controls the purchase. When a contractor handles invoices, record that dependency and verify the buyer. Add an in-house purchasing requirement only if the campaign owner specified it. Separate confirmed exclusions from incomplete evidence. An unavailable exclusion source yields a research draft with the missing check identified.
3. For qualified accounts, match people by stable person ID or corroborated identity and employer. Check person-level suppressions and explicit departures before selecting any channel. Avoid attaching a namesake or a former employee to the company.
4. Record the source of each role and address, the actual evidence date and when it was checked. A research visit today does not refresh an old directory's underlying employment date. Mark unconfirmed roles older than 12 months as stale (or use the owner's stated freshness standard). Unknown dates or conflicting roles belong in the review queue. Do not assign an email to a different person, infer a deliverability status, or guess a naming pattern.
5. Keep an otherwise qualified company even if it has zero confirmed contacts. A confirmed contact may have a blank email. Distinguish a missing channel from a missing employment check.

## Deliver the two linked tables

Company columns: account ID, name, domain, hard-rule evidence, source locator, date checked, disposition. Contact columns: account ID, person ID if available, name, role, sourced address if available, role and address source/date, date checked and freshness. List exceptions separately with source IDs, reason and next verification. Report distinct companies, current contacts and held records separately; verify every contact joins to one eligible company and none matches a confirmed suppression. Keep filters and as-of date with the result so another rep can rebuild it.

[Practice with company and person suppressions, stale employment and an absent address](examples/practice.md).

## Find contacts from the identifiers you have

Start with the cheapest reliable key already supplied. For a profile list, deduplicate canonical profile URLs, then match exact employer. For names and companies, resolve the employer domain first and retain ambiguous names for review. For an email, distinguish a named business address from a shared mailbox and confirm that the returned person still works there. With only an offer, propose a market, buying roles and title variants from what the product does. Keep those filters provisional until supported by a qualifying account. Expand only through the requested accounts or approved search territory.

Offer email-only, phone-only or combined output. Keep each channel, verification grade, source and date in separate fields. Report missing channels and distinct people separately. For a paid lookup, check the provider’s balance, per-field price and batch limits before proceeding within the authorized budget. Reuse prior successful lookups. A candidate with an unverified or catch-all address stays in the appropriate risk group. Export the exact search and exclusions alongside the list.

## Try it on your work

The kinds of companies and roles you want, the intended use and a directory, account list or public research scope.

> Build linked company and contact tables. Keep qualified companies in the list even when a current contact cannot be verified.

**Get the download.** On GitHub, keep the branch or commit shown for this file. Open `CATALOG.md` in the repository’s file tree and download `assemble-prospect-list.zip`. If someone sent you the ZIP, open its `SETUP.md` for the first run. For a company release, use `company/DEPLOY.md` in your private repository.
