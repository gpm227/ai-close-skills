---
name: product-marketing
description: "Creates or updates the shared company context that other writers and sales reps work from. Use for a new company brief, a change to approved positioning or pricing, or conflicting copies of an existing context."
metadata:
  version: 0.3.0
---

# Maintain company context

A new writer should be able to answer three questions from the handoff: who qualifies, what they can say to that buyer, and which source or owner settles an exception. Keep this job focused on the shared record. A new positioning decision, an untested offer design or a new claims audit may need its own work before the result enters the record.

## Try it on your work

Bring the current positioning, the approved change and the downstream materials that still use the old guidance.

> Update the reusable market brief, show what changes for each affected audience, and identify the old messages that need an owner before release.

## Bring

| Starting point | Read first |
| --- | --- |
| New company brief | Current buyer-facing material, buyer language, approved service terms and permission to reuse evidence. Draft the supported sections with gaps visible. |
| Update | The current approved version, requested change, effective date and owner or approval. Inspect only the underlying records needed to resolve the change. |
| Multiple copies | Product, geography, audience, owner, version, approval state and predecessor for each. A newer file date or a filename containing “final” does not resolve conflicting authority. |

In a working project, look for `.agents/close-context.md` and the existing `product-marketing.md` or `close-context.md` under `.agents/` and `.claude/`. In chat, use supplied attachments. When a canonical predecessor is clear, edit it once. If competing copies claim the same scope and neither supersedes the other, return the supported lines as a proposed patch and ask which source governs before incrementing a version or saving over either. Keep genuinely different products, regions or audiences distinct.

## What comes back

For a **new brief**, return a usable Markdown document. Include only sections that apply:

- Version or draft status, scope, audience, owner, effective date and last change.
- Category and buying trigger. A repeatable one-line description with the delivery mechanism and its limits.
- Qualification rule with in/out evidence; separate purchaser, user and other decision-makers.
- Actual alternatives, a sourced reason a buyer chose or rejected the offer, and where that evidence stops.
- Offer terms: unit, included work, exclusions, eligibility, prerequisites, price, timing and actual next step.
- Approved proof and language by channel. Exact quotes need source and permission. Record a pattern as a pattern only when independent observations support it.
- House positions and voice decisions illustrated by cleared examples. Preserve decisions that constrain future drafts. Attach a dated learning only when its scope, evidence and owner approval are known.
- Open decisions with the one source or person that could settle each; one changelog line.

For an **update**, return the requested section or patch plus the version, effective date and changelog. Preserve the rest of the approved record and its history. Distinguish an approved future change from today's active state; retain units and any grandfathered population. If only a draft was requested or approval is outstanding, label it proposed. If approval and destination are already supplied, make the authorized edit once. In chat with no file access, return the Markdown itself.

## Replace the old instruction where it will be reused

When a change makes approved wording obsolete, identify the smallest affected unit (market, offer, buyer cohort, date, channel) and what would still be true outside it. Record the old wording, replacement, owner/source and effective date. If a specific known handoff or template still carries the old line, list its owner or destination, the affected passage, and what would confirm the update. Keep that tracking note off the contractor-facing patch when it contains private names or details.

Keep the canonical edit, distribution and recipient adoption distinct. An approved patch can be ready while a previously exported brief still contains the old rule. Change a downstream copy only when that destination and action were authorized; otherwise identify it for the owner. When there is no inventory, state that distribution is unknown rather than implying every recipient has the change.

## The trap, and the check

Internal evidence and externally usable language have different audiences. Choose the handoff audience before drafting. Keep private floors, names, call excerpts and rights documents in the private source record. Give a contractor only cleared wording, applicable restrictions and source references they may see. An undocumented floor, date or percentage remains unknown.

Read the output as the next writer. Apply the qualification or pricing rule to one case inside its scope and one at its boundary. Check whether a rule would accidentally publish an internal number, apply tomorrow's price today, or promote an inference into a product promise. For a scoped update, check the diff against the authorized fields.

[Practice resolving a dated change and two competing copies](examples/practice.md).

## Company hooks

Use any available project house rules or approved context relevant to the requested product and audience. Record whether each consequential item is a fact with a source, a decision with an owner, or an open question. A missing house-rule file need not block work from supplied terms. Put a proposed change to a company decision in front of its owner; an already authorized edit can proceed within that scope.

## Related skills

Use positioning to decide the category and buying argument, offer substantiation to settle delivery or pricing promises, and a proof library to establish claim wording and permission. Bring only the resulting approved facts into the context. Page writing, sales preparation and brief writing can then reuse the shared record.
