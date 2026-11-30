---
name: estimate-enrichment-cost
description: "Price an enrichment run before you spend. See what your list could cost, which lookups drive the bill and how many records fit the balance you have."
---

# Price an enrichment run before you spend

See what your list could cost, which lookups drive the bill and how many records fit the balance you have.

## Provider balance and list size

The provider account or usage export, the fields you want, distinct input records and any spending limit. A balance check needs only the account or statement.

Read the account plan, timestamped balance, current price per operation and recent usage from the approved provider or statement. For a balance-only request, return the balance with an as-of time and distinguish prepaid credits, plan allowance and renewal if shown. If a number is missing, name the missing billing field. Never substitute another provider’s pricing.

## Credit estimate and remaining balance

For a proposed run, remove duplicate keys and reusable successful results. Count requested fields and passes. Identify whether the provider bills on request, on success, per returned field or per batch. Multiply expected billed units by unit prices and show a ceiling under the stated assumptions. Include fallback attempts only when requested. Keep credits and currency separate unless the plan supplies a conversion. Compare against both spend cap and balance.

Return a line-item estimate, records affordable under the chosen lookup mix, and the projected balance. For completed runs reconcile actual usage by job ID, timestamps and fees, accounting separately for concurrent activity or top-ups. A cap is a ceiling, not authorization to buy more credits. Obtain explicit authorization before any paid operation.

The estimate uses the provider’s billing unit for each lookup. Actual charges and the closing balance come from the usage ledger.

[Try the sample and compare your result](examples/practice.md).

## Try it on your work

The provider account or usage export, the fields you want, distinct input records and any spending limit. A balance check needs only the account or statement.

> Show my remaining enrichment credits and estimate what this list would cost. Leave the run unstarted.
