---
name: repair-crm-records
description: "Fill the gaps in your CRM. Give sales a list of records with a current employer, buying role and usable contact channel. Review exactly which fields would change before anything reaches the CRM."
---

# Fill the gaps in your CRM

Give sales a list of records with a current employer, buying role and usable contact channel. Review exactly which fields would change before anything reaches the CRM.

## Fields to repair

A HubSpot or Attio list, signup export, or one name, profile or email. Include the fields you need and the enrichment budget.

Start with the CRM object type, stable record ID and requested fields. For a signup, retain its originating form and submitted values. For a company, resolve its exact domain and parent or subsidiary. Check existing values before looking anything up. A business email, profile URL or name plus employer can be a starting point. Match ambiguous identities against a second independent detail. A shared inbox identifies an account only.

## Proposed field changes

Use the approved source or connected enrichment provider. In MoltSets inspect available tools, current balance, endpoint prices, batch limits and accepted email grades. Estimate a ceiling for the deduplicated requests. Use the approved spend cap or obtain approval for the amount. Work in resumable batches keyed by source ID and requested fields. Recheck status before retrying a timed-out paid job. Preserve provider grade, verification date and carrier status as returned. Keep work email, personal email, mobile and unknown phone type distinct. Use a personal fallback only when in scope. Preserve raw titles beside the normalized function and seniority. Record the source and date for industry, headcount and revenue range.

Deliver a field-level patch with object ID, field, old value, proposed value, evidence, checked date and disposition. Keep current owner-confirmed values unless the owner’s precedence rule allows replacement. Preserve consent, opt-outs and original signup attribution. Check any downstream scoring or automation triggered by changing an email. For an approved write, re-read the current value, skip changes made since export, write by record ID and verify a readback. Reconcile requested, matched, held and unresolved records, billed lookups and remaining credits. On export-only runs return the patch and label cost unknown if the provider supplies no ledger.

Each change shows the original value, its replacement and the source. A record with an uncertain identity stays in review.

[Try the sample and compare your result](examples/practice.md).

## Try it on your work

A HubSpot or Attio list, signup export, or one name, profile or email. Include the fields you need and the enrichment budget.

> Repair the missing fields in this list and show me the changes I can safely import.
