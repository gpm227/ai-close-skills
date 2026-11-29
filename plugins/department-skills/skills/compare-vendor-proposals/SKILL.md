---
name: compare-vendor-proposals
description: "Compare vendor quotes, bids and renewals on equivalent volume, service, term and currency; expose fees, binding commitments and missing must-haves. Use to choose or negotiate among documented proposals."
---

# Compare vendor proposals

Start with the quotes or pasted pricing clauses. Pull out the billing period, included units, minimum term and exclusions before asking the buyer for anything. Where usage or term is unknown, show the fixed commitment and the cost as a function of the missing quantity. For example, “$400/month including 100 orders, then $2 per extra order” becomes `400 + 2 × max(orders − 100, 0)` per month. Compare over any shared period the proposals support and ask for the usage, start date or requirement that would actually change the choice. With only one quote, give its exposure and the terms to request from the next bidder. Give proposals short identifiers and section or page locators. Separate vendor text, buyer assumptions and your calculations. If no priorities are supplied, avoid inventing preference weights.

1. Give each must-have a row with status *met*, *excluded* or *unconfirmed*, with the clause that supports it. A cheaper bid that has an unresolved mandatory feature stays conditional.
2. Normalize units, tier rules, billing cadence, service level, currency and taxes where the quotes allow it. Apply tiers to each relevant month when billed monthly; a yearly average can hide overages. Distinguish a marginal tier from an all-units repricing. When terms are ambiguous, calculate both readings or request clarification.
3. Show line-item formulas for committed minimums, included volume, true-ups, setup, mandatory add-ons, usage, credits and escalation where applicable. Show period cost, cash due during the period from the billing schedule, and the full non-cancellable commitment as different figures. If payment timing is unspecified label cash timing unknown. Keep unknown fees visible; show known subtotal and conditions on ranking.
4. Compare at expected volume and at a decision-changing volume or boundary. Solve for a tie only within the pricing tiers and term where the formula is valid. Check at least one quantity on each side. Show currency conversion only with a supplied dated rate.
5. Return a comparison table, calculations keyed to clauses, one recommendation the evidence allows and the smallest set of vendor questions whose answers can change it. Include owners for unanswered questions. Honor explicit hard requirements before preferences.

### If a renewal notice or switching date changes the winner

Build a small cash calendar with the notice deadline (including receipt rule and time zone), next unavoidable payment, service window and earliest effective exit. Price the **decisions still available today**. A renewal that has already bound the buyer is payable even if they switch vendors. Include it on both decision paths; disclose unused or overlapping coverage. Distinguish a request for a waiver from an agreed release. If delivery or acknowledgment evidence is missing, compute the choices on both sides of that fact. [Try the renewal decision with and without timely receipt](examples/renewal.md).

[Compare an annual prepayment and a monthly overage quote](examples/practice.md).

## Try it on your work

One or more quotes. Include expected usage and must-haves if known.

> Compare total cost, cash timing and commitments on the same assumptions. Which vendor qualifies, and what unanswered question could change the choice?

**Get the download.** On GitHub, keep the branch or commit shown for this file. Open `CATALOG.md` in the repository’s file tree and download `compare-vendor-proposals.zip`. If someone sent you the ZIP, open its `SETUP.md` for the first run. For a company release, use `company/DEPLOY.md` in your private repository.
