---
name: diagnose-campaign-results
description: "Diagnose outbound campaign performance from send, delivery, reply and meeting records; reconcile recipients, compare equally mature cohorts and propose one measurable test. Use when interpreting reply rates or finding where booked meetings drop."
---

# Diagnose campaign results

Start with the export, pasted dashboard or figures the user has. Record what each column counts and the period it covers. If the only column is messages sent, show attempt volume by variant. Delivery requires confirmed delivered messages, or mutually exclusive final outcomes accounting for every sent message with none pending. Opens and clicks cannot supply the missing delivery count. Ask for just the fields that would unlock the next decision. For a recipient comparison, confirm the cutoff/timezone, response horizon, channel, assignment unit and meeting definition as applicable.

For a named campaign, inspect the campaign's available assignment, delivery and reply records plus the CRM meeting history before requesting exports. Preserve campaign IDs and report timezone. Reconcile reschedules by meeting series and original assignment. A replacement calendar event for the same appointment contributes one booking; show cancellations and the eventual held outcome separately. Where two campaigns touched the account, use the agreed attribution rule or show the meeting once as unattributed. State whether the proposed change would improve delivery, buyer response or sales handling.

1. Freeze the population and the cutoff. Register each input with its coverage period and fields. Join sends and events by stable recipient and campaign/variant ID, retaining event IDs. Separate retries, repeat touches, bounces, automated replies, human replies, positive replies, booked and held meetings. Deduplicate repeated event IDs. Preserve distinct genuine touches. Flag events that cannot be joined or whose clocks disagree.
2. Choose a horizon such as seven complete days after the first delivered touch per recipient. When using such an anchor, identify undelivered and unobserved recipients separately. Compare cohorts assigned under the same conditions and with the same follow-up opportunity. Report younger cohorts separately as immature. If mixed units, overlapping assignments or unknown tagging could change a ranking, withhold the ranking and report the supported counts.
3. Show counts and denominators explicitly. Deliverability can be delivered people / attempted people or delivered messages / sent messages; label the unit. Human reply is distinct responding recipients / distinct delivered recipients; count substantive responses once, after excluding automated messages and bounces. Separate positive replies from other human replies. Count booked and held under the stated attribution rule. A direct booking need not have a reply. If claiming a sequential stage conversion, count only records linked to both stages.
4. Report at most three observations with their exact count, denominator, window and evidence. Show a zero denominator as undefined. Explain when a sparse cohort, missing reply classification or unlinked calendar makes a rate provisional. Treat a cause as a hypothesis unless the assignment and evidence support it.
5. Deliver a funnel table and the decision it supports. Where missing delivery or attribution data blocks diagnosis, name the person or role to obtain it, the exact export fields and the check to rerun. Where a performance test is justified, change one variable and specify assignment unit, baseline/control, primary count and denominator, guardrail, decision date and the team's pre-agreed result needed to act. If volume/threshold is unknown, request it or call the result exploratory. Release no sends from an analysis request.

[Practice with duplicate replies, an immature cohort and a direct booking](examples/practice.md).

When assignment includes account signals, break out each primary signal type and arm using the tags frozen before outreach. Join by account and assignment IDs, keeping recipient, meeting and signal IDs for traceability. Show unknown tags separately and use the recorded no-signal category only when confirmed. Avoid counting the same account or meeting in several signal totals.

For each mature cohort show assigned and reached accounts, distinct delivered people and positive responders, then linked booked, held and qualified-held meetings. Report distinct accounts with a qualified-held meeting per assigned account when evaluating account outcomes. Count a meeting once even if two contacts attended. Record qualification only from an actual held meeting and the owner's agreed criteria. Show pending assessments and unavailable fields explicitly. If asked for contacts per positive reply, divide unique delivered people by unique positive responders; mark zero responders as undefined. Label comparisons of unmatched signal cohorts descriptive.

## Try it on your work

Campaign counts or an event export. Include dates and recipient or account IDs when available.

> Where do people drop out of this campaign? Show the counts and denominators we can support, then suggest one test that could explain the drop.

**Get the download.** On GitHub, keep the branch or commit shown for this file. Open `CATALOG.md` in the repository’s file tree and download `diagnose-campaign-results.zip`. If someone sent you the ZIP, open its `SETUP.md` for the first run. For a company release, use `company/DEPLOY.md` in your private repository.
