---
name: assign-sales-territories
description: "Route accounts to the right sales owner. See which accounts belong to each rep, which keep their current owner and where two territory rules claim the same account."
---

# Route accounts to the right sales owner

See which accounts belong to each rep, which keep their current owner and where two territory rules claim the same account.

## Territory rules and exceptions

The account export, territory rules in priority order, active reps and protected assignments.

Decide which geography controls the assignment: headquarters, operating location or billing address. Capture the rule version, effective date, owner IDs, size boundaries, named-account exceptions, active-deal protections and any explicit precedence. Keep missing firmographics unknown. If a missing value can change the owner, request or source only that field and record its date.

## Ownership changes

Apply protections and precedence to each stable account ID. Compare employee counts at every boundary against the actual interval in the rule. Check rep availability on the effective date. Hold overlaps, unstaffed territories and uncertain parent-child rollups. For a round robin use its approved cursor and ordering only if available. Return account, current owner, proposed owner, reason, matched rule, evidence and open exception.

Reconcile total distinct accounts to retain, move and review. Preview workflow effects in HubSpot or Attio. With explicit write approval, compare the current owner with the exported owner, skip changed rows and verify account associations after applying the patch. Report actual changes separately from recommendations.

Every proposed reassignment names the winning rule. Two equally valid owners put the account in review.

[Try the sample and compare your result](examples/practice.md).

## Try it on your work

The account export, territory rules in priority order, active reps and protected assignments.

> Apply our territory rules and give sales ops a proposed owner-change file.
