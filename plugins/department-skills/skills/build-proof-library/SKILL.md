---
name: build-proof-library
description: "Turns case studies, customer quotes and results into a list of claims your team can safely reuse, each tied to its source. Use for proof points, case study claims, testimonials, or \"what can we say in marketing.\""
---

# Build a proof library

Use for a reusable claim register from approved marketing material, case studies, quotes and internal measurements. Obtain source versions, dated evidence locators, measurement scope, permissions by channel and any expiry or review condition. Preserve paraphrases and exact approved quotes as different entries.

## Adjudicate each claim

1. Split compound claims into atomic statements and assign stable IDs. If an existing register is supplied, match against it by underlying source, metric or exact quote before issuing IDs. Append a new placement or permission to the matching entry. When the supported wording or measurement changes, version that entry and preserve its prior status. Give genuinely different claims new IDs. Classify each as capability, measured outcome, quote or illustrative example. Keep repeated mentions tied to one underlying observation.
2. Store exact wording, source excerpt and location, measurement unit, sample/denominator, method, period and customer scope when applicable. If calculating a percentage, preserve both original values and direction. Distinguish relative change from percentage-point difference. A description of a metric cannot stand in for its denominator.
3. Record public-use permission independently of truth: permitted name or anonymity, channel, wording constraints, expiry, approver and where permission was granted. Removing a client name does not widen a channel-limited grant. Unknown permission keeps the relevant claim internal.
4. If newer evidence, a withdrawn approval or conflicting measurements undermine a row, retain its ID and history, withdraw affected language and identify the downstream placements to review. Two independently valid segments may support two narrower claims. Record unresolved discrepancies explicitly.

Return an editable table or CSV, usable claims first. Include status, approved audience/channel, recheck date or event and one actionable reason for each withheld item. For each changed permission, compare the old and new grants by placement, audience and channel. Keep permissions that still apply, including any expiry. Give each affected owner a ticket with the claim ID, placement, exact requested change and condition for closing it. Mark the change pending until the placement has been checked. Never report a live removal from a register edit alone.

Keep three outputs distinct when needed: (1) paste-ready approved language for the requested destination, with conditions that must travel with the claim; (2) internal placement changes, including removal or replacement instructions; (3) the owner's register, evidence, permission history and holds. Keep the public handoff free of operational notes and private source excerpts.

[Practice with a scoped pilot and an expiring quotation](examples/practice.md).

## Try it on your work

Case notes, testimonials, results or an existing claims register. Include sources and reuse permissions where known.

> Build or update a claims register. Give me the exact wording we can use, its source, allowed uses and what still needs approval.

**Get the download.** On GitHub, keep the branch or commit shown for this file. Open `CATALOG.md` in the repository’s file tree and download `build-proof-library.zip`. If someone sent you the ZIP, open its `SETUP.md` for the first run. For a company release, use `company/DEPLOY.md` in your private repository.
