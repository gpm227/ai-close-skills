---
name: cro
description: "Diagnose a landing page, pricing page or form when a team asks why conversions changed, whether to edit the page or which change to test first. Use page evidence and funnel data to separate a page problem from traffic mix, tracking or downstream qualification."
metadata:
  version: 0.3.0
---

# Diagnose a page conversion change

Give the operator one action this week and enough evidence to see why it comes first. The action can be fixing measurement, repairing a reproducible defect, or testing a page change.

## Try it on your work

Bring the page or capture, the intended conversion, and comparable traffic and outcome counts. Include booking or CRM receipts if a tracking issue is suspected.

> Investigate this conversion change. Reconcile recorded events to completed actions, identify which visitors can be compared and give the owner one next step.

## Bring

When a page URL or analytics property is supplied, inspect the accessible page, CTA destination and available funnel report before requesting an export. Check whether a successful action can be observed end to end with the available read-only evidence. Distinguish an analytics submit event from a server receipt or confirmed CRM item. A repeated event ID belongs to one submission. If a receipt proves completion while the analytics event is missing, repair measurement before proposing a page rewrite.

Read the supplied page or capture, traffic source, intended next step and business outcome. With only a page, provide design observations and a measurement plan. A conversion impact estimate requires data.

Agree what counts once, when an outcome belongs to a visitor or account, how long qualification takes, and the observation cutoff. Ask for missing counts or IDs only when they would change the decision. Form submits, booked demos, accepted leads and activated customers measure different outcomes.

## The trap, and the check

A blended rate can fall when more new-channel visitors arrive or when recent visitors have had less time to qualify.

1. Trace the actual route from traffic source and device to the page, CTA destination, submission and downstream outcome. Check the copy, destination, approved proof, accessibility or field errors where the evidence indicates a problem. State what the available capture lets you inspect.
2. For each period show counts and denominators for the supported transitions and the business outcome per eligible arrival. Use only linked records for sequential conversion. Hold attribution when the analytics tag, qualification rule or population changed and the series cannot be reconciled against CRM or booking records.
3. Compare cohorts with equal observation time. When sales has 14 days to qualify a lead, include entrants with a full 14 days in the primary comparison. Show pending or immature entrants separately, including any early wins. Give the next defensible read date. For outcomes defined at a fixed horizon, use outcomes inside that horizon in both periods.
4. Compare rates within like source × device groups. For groups observed in both periods, multiply each earlier rate by that group's current denominator, sum, and divide by the current denominator across those same groups. Compare with the actual current rate **on the same groups**. Use the appropriate denominator for the stage. Show a new, missing or zero-base group separately with its volume and any observable rate. A missing earlier rate prevents a full-population historical reweight unless an assumption is explicitly justified.
5. Select the action that follows from the numbers and observed page behavior. A reproducing submit failure can justify an immediate fix. A weaker matched segment may justify a focused investigation or test. Stable matched rates and a new low-converting source can justify a traffic or measurement action. Keep causal claims proportional to the evidence.

## What comes back

Lead with the action, owner or role, and timing. Give a compact funnel with both periods, the mix-adjusted comparison where available, unresolved evidence and a read date. For an experiment, specify one change, assignment unit, primary count and denominator, guardrail, and the agreed minimum sample or decision threshold. If sample or threshold is unknown, label the test exploratory. Preserve elements that would confound the read. Suggest additional tests only when they answer a supported question.

## Worked check

An unchanged landing page generates qualified leads. The sales team has 14 days from arrival to qualify each visitor. On November 26, the November 1–10 cohort is mature and the November 21–25 cohort is still pending. Counts below are qualified visitors / eligible visitors.

| Source and device | October, mature | November, mature | November, pending |
| --- | ---: | ---: | ---: |
| Search / desktop | 80/800 | 30/300 | 0 recorded / 300 |
| Partner / mobile | 10/200 | 25/500 | — |
| New agency / mobile | — | 4/200 | — |

October recorded 90/1,000 (9%) and mature November recorded 59/1,000 (5.9%). On common groups the old rates weighted by November traffic give (300 × 10% + 500 × 5%) / 800 = 6.875%, exactly the observed 55/800. Agency contributed 4/200; its earlier rate is unknown. Keep the page in place, have revenue operations break out the agency cohort, and read the pending group on December 10 after all November 25 arrivals have had 14 full days.

Change the case: If search qualified 8 of its 300 mature visitors, its rate fell from 10% to 2.67%. Inspect acquisition and CRM assignment within that group before selecting a page change.

[Practice with missing and duplicated conversion events](examples/practice.md).

## Company hooks

Apply approved claims, required fields, qualification rules and tool permissions from the supplied company context. Use `custom/_house.md`, `custom/cro.md` and `custom/tools.md` when present. Record how the company defines a qualified conversion.

## Related skills

Use **write-conversion-copy** when the diagnosis supports a page rewrite. Use **diagnose-campaign-results** for an outbound recipient or assigned-account funnel.
